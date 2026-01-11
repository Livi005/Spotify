Cuando un track de track list en front es seleccionado se llama a esta funcion:
async handleTrackSelection(track) {
      if (track.isDummy) {
        console.log('Mostrando toast...')
        this.requireAuth({
        title: 'Reproducir canciones',
        message: 'Necesitas iniciar sesión para subir tus propias canciones y reproducirlas.',
        reasons: [
          '¡Estos ejemplos son solo texto!',
          '¡No son canciones reales!',
          'Perdona la inconveniencia... 🙇🏻‍♀️🙇🏿‍♀️'
        ]
        })
        
        return
      }
      
      try {
        if (!this.$store.getters['player/isAudioServiceReady']) {
          await this.initializeAudioService()
        }
        await this.selectTrack(track)
      } catch (error) {
        console.error('Error selecting track:', error)
        alert('Error al reproducir la canción')
      }
    },

Y ese select track esta mapeado de player asi:
methods: {
    ...mapActions('player', ['selectTrack', 'initializeAudioService']),
    (...)

player.js:
(...)
initializePlaylistManager({ commit, state, rootState }) {
    if (state.playlistManager) {
      return state.playlistManager
    }

    const playlistManager = new PlaylistManager()
    
    if (rootState.tracks && rootState.tracks.tracks) {
      playlistManager.setSongs(rootState.tracks.tracks)
      commit('SET_ORIGINAL_TRACK_ORDER', rootState.tracks.tracks)
    }

    commit('SET_PLAYLIST_MANAGER', playlistManager)
    return playlistManager
  },

async selectTrack({ commit, state, dispatch }, track) {
  console.log('[selectTrack] === SELECCIONANDO CANCIÓN ===', {
    trackId: track?.id,
    trackTitle: track?.title,
    currentTrackId: state.currentSong?.id,
    isCurrentlyPlaying: state.isPlaying,
    isLoading: state.loadingTrack,
    repeatMode: state.repeatMode
  })

  // Validación básica de la canción
  if (!track || !track.id) {
    console.error('[selectTrack] CANCIÓN NO VÁLIDA proporcionada:', track)
    return
  }

  /*
   * CASO 1: La misma canción ya está cargada en el servicio.
   * No se vuelve a cargar audio ni se toca el estado de loading.
   * El store decide explícitamente si debe reproducirse.
   */
  if (
    state.currentSong.id === track.id &&
    state.audioService &&
    state.audioService.currentTrackId === track.id &&
    state.audioService.howl &&
    !state.loadingTrack
  ) {
    console.log('[selectTrack] Misma canción ya cargada - reutilizando audio existente', {
      isPlaying: state.isPlaying,
      repeatMode: state.repeatMode
    })

    // Asegurar que la UI refleje la canción actual
    commit('SET_CURRENT_SONG', track)

    // Reiniciar la posición al inicio
    setTimeout(() => {
      if (state.audioService && state.audioService.howl) {
        console.log('[selectTrack] Reiniciando canción desde el inicio')
        state.audioService.howl.seek(0)

        // El store ordena reproducir si no estaba sonando
        if (!state.isPlaying) {
          state.audioService.play()
          commit('SET_PLAYING_STATE', true)
        }

        console.log('[selectTrack] Canción reiniciada correctamente')
      }
    }, 100)

    return
  }

  try {
    console.log('[selectTrack] Iniciando proceso de carga de canción', {
      isDifferentTrack: state.currentSong.id !== track.id
    })

    /*
     * Solo se muestra estado de carga si realmente es una canción distinta.
     * Esto evita parpadeos de loading cuando se reutiliza caché.
     */
    if (state.currentSong.id !== track.id) {
      commit('SET_LOADING_TRACK', true)
      commit('SET_CHUNKS_PROGRESS', { loaded: 0, total: 0, progress: 0 })
    }

    // Actualizar canción actual en el store (UI)
    commit('SET_CURRENT_SONG', track)

    // Inicializar servicios si aún no existen
    if (!state.audioService) {
      console.log('[selectTrack] Inicializando AudioPlayerService')
      await dispatch('initializeAudioService')
    }

    if (!state.playlistManager) {
      console.log('[selectTrack] Inicializando PlaylistManager')
      await dispatch('initializePlaylistManager')
    }

    console.log('[selectTrack] Estableciendo canción actual en el playlist manager')
    state.playlistManager.setCurrentSong(track.id)

    /*
     * start() únicamente carga y prepara el audio.
     * No reproduce automáticamente.
     */
    console.log('[selectTrack] Cargando audio a través del AudioPlayerService')
    const success = await state.audioService.start(track.id, state.volume)

    if (success) {
      console.log('[selectTrack] Audio cargado correctamente, iniciando reproducción')

      // El store decide explícitamente reproducir
      state.audioService.play()
      commit('SET_PLAYING_STATE', true)

      // Si se reutilizó caché, el loading se desactiva inmediatamente
      if (state.audioService.howl) {
        commit('SET_LOADING_TRACK', false)
      }
    } else {
      console.warn('[selectTrack] El AudioPlayerService no pudo iniciar la canción')
      commit('SET_PLAYING_STATE', false)
      commit('SET_LOADING_TRACK', false)
    }

  } catch (error) {
    console.error('[selectTrack] ERROR durante la selección de canción:', error)
    commit('SET_PLAYING_STATE', false)
    commit('SET_LOADING_TRACK', false)

  } finally {
    console.log('[selectTrack] Proceso de selección finalizado', {
      currentTrackId: state.currentSong.id,
      isLoading: state.loadingTrack
    })
  }
},
(...)

Ya audio player service te lo pegue.

En view.py las relacionadas son:
# @leader_only
class TrackViewSet(viewsets.ModelViewSet):
    queryset = Track.objects.all()
    serializer_class = TrackSerializer
    lookup_field = "id"
    permission_classes = [IsAuthenticated]  # Cambiado a IsAuthenticated

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from raft.utils import get_leader_manager
        from raft.leader_manager import LeaderManager
        self.leader_manager: LeaderManager = get_leader_manager()

    def get_queryset(self):
        """Filtrar tracks por usuario actual"""
        user = self.request.user
        if user.is_authenticated:
            queryset = Track.objects.filter(user=user)

            title = self.request.query_params.get("title")
            if title:
                queryset = queryset.filter(title__icontains=title)

            artist_ids = self.request.query_params.getlist("artist[]")
            if artist_ids:
                queryset = queryset.filter(artist__id__in=artist_ids)

            album_id = self.request.query_params.get("album")
            if album_id:
                queryset = queryset.filter(album__id=album_id)

            return queryset
        return Track.objects.none()

    def list(self, request, *args, **kwargs):
        try:
            user = request.user
            if not user.is_authenticated:
                return Response(
                    {"error": "Usuario no autenticado"},
                    status=status.HTTP_401_UNAUTHORIZED
                )
            
            filters = {"user_id": str(user.id)}

            if "title" in request.query_params:
                filters["title__icontains"] = request.query_params["title"]

            artist_ids = request.query_params.getlist("artist[]")
            if artist_ids:
                filters["artist__id__in"] = artist_ids

            album_id = request.query_params.get("album")
            if album_id:
                filters["album__id"] = album_id

            data = self.leader_manager.read_metadata({
                "model": "track",
                "filters": filters
            })

            complete_data = []
            for track_data in data:
                artist_names_arr = []
                artist_names = ""

                artist_ids = track_data.get("artist", [])
                if artist_ids:
                    artists = self.leader_manager.read_metadata({
                        "model": "artist",
                        "filters": {
                            "id__in": artist_ids,
                            "user_id": str(user.id)
                        }
                    })
                    artist_names_arr = [a["name"] for a in artists]
                    artist_names = ", ".join(artist_names_arr)

                track_data["artist_names"] = artist_names

                album_name = ""
                album_id = track_data.get("album")

                if album_id:
                    album_data = self.leader_manager.read_metadata({
                        "model": "album",
                        "filters": {
                            "id": album_id,
                            "user_id": str(user.id)
                        }
                    })
                    if album_data:
                        album_name = album_data[0]["name"]

                track_data["album_name"] = album_name
                complete_data.append(track_data)


            return Response(data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def retrieve(self, request, *args, **kwargs):
        try:
            user = request.user
            if not user.is_authenticated:
                return Response(
                    {"error": "Usuario no autenticado"},
                    status=status.HTTP_401_UNAUTHORIZED
                )
            
            track_id = kwargs["id"]

            data = self.leader_manager.read_metadata({
                "model": "track",
                "filters": {"id": track_id, "user_id": str(user.id)}
            })

            if not data:
                return Response({"error": "Audio no encontrado"}, status=status.HTTP_404_NOT_FOUND)

            track_data = data[0]

            artist_names_arr = []
            artist_names = ""

            artist_ids = track_data.get("artist", [])
            if artist_ids:
                artists = self.leader_manager.read_metadata({
                    "model": "artist",
                    "filters": {
                        "id__in": artist_ids,
                        "user_id": str(user.id)
                    }
                })
                artist_names_arr = [a["name"] for a in artists]
                artist_names = ", ".join(artist_names_arr)

            track_data["artist_names"] = artist_names

            album_name = ""
            album_id = track_data.get("album")

            if album_id:
                album_data = self.leader_manager.read_metadata({
                    "model": "album",
                    "filters": {
                        "id": album_id,
                        "user_id": str(user.id)
                    }
                })
                if album_data:
                    album_name = album_data[0]["name"]

            track_data["album_name"] = album_name

            # include_audio
            include_audio = request.query_params.get("include_audio", "false").lower() == "true"

            if include_audio:
                chunk_index = int(request.query_params.get("chunk_index", 0))
                chunk_count = int(request.query_params.get("chunk_count", 10))

                chunks = self.leader_manager.read_file_chunks(track_id, chunk_index, chunk_count)

                import base64
                track_data["audio_chunks"] = [base64.b64encode(c).decode() for c in chunks]
                track_data["chunk_index"] = chunk_index
                track_data["chunk_count"] = len(chunks)
                # track_data["artist_names"] =  
                # track_data["album_name"] = 

            return Response(track_data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
(...)

# @leader_only
class AudioStreamerView(APIView):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from raft.utils import get_leader_manager
        self.leader_manager = get_leader_manager()

    def get(self, request):
        try:
            user = request.user
            if not user.is_authenticated:
                return Response(
                    {"error": "Usuario no autenticado"},
                    status=status.HTTP_401_UNAUTHORIZED
                )
            
            query_params = {
                "chunk_index": int(request.GET.get("chunk_index", 0)),
                "chunk_count": int(request.GET.get("chunk_count", 1)),
                "audio_id": request.GET.get("audio_id", ""),
                "include_metadata": request.GET.get("include_metadata", "false").lower() == "true",
            }

            # Verificar que el track pertenezca al usuario
            try:
                track = Track.objects.get(id=query_params["audio_id"], user=user)
            except Track.DoesNotExist:
                return Response(
                    {"error": "Track no encontrado o no tienes permisos"},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = AudioStreamerSerializer(data=query_params)
            serializer.is_valid(raise_exception=True)

            response = serializer.handle_request(
                self.leader_manager,
                serializer.validated_data,
            )

            return Response(response, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

serielizers.py:

class AudioStreamerSerializer(serializers.Serializer):
    chunk_index = serializers.IntegerField()
    chunk_count = serializers.IntegerField()
    audio_id = serializers.CharField(max_length=100)
    include_metadata = serializers.BooleanField(default=False)

    def handle_request(self, leader_manager, data):
        import base64

        chunk_index = data["chunk_index"]
        chunk_count = data["chunk_count"]
        audio_id = data["audio_id"]
        include_metadata = data["include_metadata"]

        # LECTURA DISTRIBUIDA DE CHUNKS 
        raw_chunks = leader_manager.read_file_chunks(
            audio_id,
            chunk_index,
            chunk_count,
        )

        encoded_chunks = [base64.b64encode(c).decode() for c in raw_chunks]

        response = {
            "chunk_index": chunk_index,
            "chunk_count": len(encoded_chunks),
            "chunks": encoded_chunks,
        }

        # METADATOS
        if include_metadata:
            try:
                track = Track.objects.get(id=audio_id)

                # Archivo en nodos (info del índice)
                total_chunks = leader_manager._get_file_info_from_index(audio_id) or 0

                response["metadata"] = {
                    "id": track.id,
                    "title": track.title,
                    "album": track.album.name if track.album else None,
                    "artists": list(track.artist.values_list("name", flat=True)),
                    "extension": track.extension,

                    # del modelo
                    "duration_seconds": track.duration_seconds,
                    "bitrate": track.bitrate,

                    # del índice distribuido (si están)
                    "total_chunks": total_chunks,

                    # fijo del sistema
                    "chunk_size": CHUNK_SIZE,
                }

            except Track.DoesNotExist:
                pass

        return response


class TrackSerializer(serializers.ModelSerializer):
    file_base64 = serializers.CharField(write_only=True, required=False)
    album_name = serializers.SerializerMethodField(required=False)
    artist_names = serializers.SerializerMethodField(required=False)
    
    # Cambiar artist para aceptar lista de IDs en lugar de objetos
    artist = serializers.PrimaryKeyRelatedField(
        many=True, 
        queryset=Artist.objects.all(),
        required=False,
        allow_empty=True
    )
    
    class Meta:
        model = Track
        fields = [
            "id",
            "title",
            "album",
            "artist",
            "album_name",
            "artist_names",
            "file_base64",
            "duration_seconds",
            "bitrate",
            "extension",
        ]
        extra_kwargs = {
            "title": {"required": False, "allow_null": True, "allow_blank": True},
            "artist": {"required": False},
            "album": {"required": False, "allow_null": True},
            "id": {"required": False, "allow_null": True},  
            "duration_seconds": {"required": False},
            "bitrate": {"required": False},
            "extension": {"required": False},
        }
    
    def get_audio_info(self, audio_bytes: bytes):
        audio = AudioSegment.from_file(io.BytesIO(audio_bytes))
        duration_seconds = len(audio) / 1000.0
        bitrate = audio.frame_rate * audio.frame_width * audio.channels
        extension = "unknown"
        channels = audio.channels
        frame_rate = audio.frame_rate
        sample_width = audio.sample_width
        
        @dataclass
        class AudioMetadata:
            duration_seconds: int
            bitrate: int
            extension: str
            channels: int
            frame_rate: int
            sample_width: int
        
        metadata = AudioMetadata(
            duration_seconds, bitrate, extension, channels, frame_rate, sample_width
        )
        return metadata
    
    def get_album_name(self, obj):
        return obj.album.name if obj.album else None
    
    def get_artist_names(self, obj):
        return [artist.name for artist in obj.artist.all()]

Y en leader_manager.py:
(...)
# ============================================================================
    # COORDINACIÓN DE LECTURA DE METADATA
    # ============================================================================

    def read_metadata(self, query_data: dict):
        """
        Lee metadatos del nodo DB con menor read_version.
        Solo puede llamarse desde el líder.
        """
        raft = get_raft_instance()

        if raft.state != "leader":
            raise Exception("Solo el líder puede coordinar operaciones")
        
        db_nodes = self._filter_active_nodes(db_nodes)
        db_nodes, read_versions = self._get_sorted_db_nodes_by_read(db_nodes)
        
        if not db_nodes:
            raise Exception("No hay nodos de base de datos disponibles")

        # Info - gray_light para lectura de metadata
        log_info("READ METADATA", f"Iniciando lectura de metadata con query: {query_data}", 
                colorize_full=True, color="gray_light")
        
        # Intentar con nodos en orden de menor read_version
        # Preparamos un string con la lista de nodos y sus reads en orden
        node_list_str = ", ".join([f"{node} (read: {read_versions[node]})" for node in db_nodes])
        log_info("READ METADATA", f"Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): {node_list_str}", 
                colorize_full=True, color="gray_light")
        
        for node_id in db_nodes:
            try:
                log_info("READ METADATA", f"Intentando leer metadata desde nodo DB {node_id}", 
                        colorize_full=True, color="gray_light")
                
                if node_id == self.raft_server.host:
                    log_info("READ METADATA", f"Leyendo metadata localmente desde nodo DB {node_id}", 
                            colorize_full=True, color="gray_light")
                    result = self.raft_server.db_instance.get_data(query_data)
                else:
                    log_info("READ METADATA", f"Leyendo metadata remotamente desde nodo DB {node_id}", 
                            colorize_full=True, color="gray_light")
                    remote_db = RemoteDBManager()
                    result = remote_db.get_data(query_data, node_id)
                
                log_success("READ METADATA", f"Lectura de metadata exitosa desde nodo {node_id}", 
                            colorize_full=True, color="gray_light")
                self.raft.update_node_version("read", node_id)
                return result
            
            except Exception as e:
                # Warning - amarillo
                log_warning("READ METADATA", f"Error leyendo de nodo DB {node_id}: {e}", 
                        colorize_full=True, color="yellow")
                continue
        
        # Error - rojo
        log_error("READ METADATA", "No se pudo leer de ningún nodo DB", 
                colorize_full=True, color="red")
        raise Exception("No se pudo leer de ningún nodo DB")

(...)
# ============================================================================
    # COORDINACIÓN DE LECTURA DE ARCHIVOS (DISTRIBUCIÓN DE CARGA)
    # ============================================================================

    def read_file_chunks(self, filename: str, start_chunk: int, chunk_count: int):
        """
        Coordina la lectura de chunks de un archivo.
        Selecciona UN nodo (menor read_version) y le delega toda la operación.
        """
        if self.raft.state != "leader":
            raise Exception("Solo el líder puede coordinar operaciones")
        
        # Info - light_green para lectura de chunks
        log_info("READ CHUNKS", f"Iniciando lectura de {chunk_count} chunks del archivo {filename} desde chunk {start_chunk}", 
                colorize_full=True, color="light_green")
        
        # Verificar que el archivo existe en el índice
        if filename not in self.raft.global_index.get("files_metadata", {}):
            log_info("READ CHUNKS", f"Índice global: {self.raft.global_index}", 
                    colorize_full=True, color="light_green")
            # Error - rojo
            log_error("READ CHUNKS", f"Archivo {filename} no encontrado en el índice global", 
                    colorize_full=True, color="red")
            raise FileNotFoundError(f"Archivo {filename} no encontrado en el índice global")
        
        # Obtener TODOS los nodos disponibles
        all_nodes = list(self.raft.global_index["node_versions"].keys())
        all_nodes = self._filter_active_nodes(all_nodes)
        
        if not all_nodes:
            # Error - rojo
            log_error("READ CHUNKS", "No hay nodos disponibles", 
                    colorize_full=True, color="red")
            raise Exception("No hay nodos disponibles")
        
        # Seleccionar el nodo con menor read_version
        selected_node = self._select_node_by_version(all_nodes, "read")
        
        # Actualizar read_version ANTES de delegar
        self.raft.update_node_version("read", selected_node)
        
        log_info("READ CHUNKS", 
                f"Delegando lectura de {filename} chunks [{start_chunk}:{start_chunk + chunk_count}] al nodo {selected_node}", 
                colorize_full=True, color="light_green")
        
        # Delegar la lectura completa
        if selected_node == self.raft_server.host:
            log_info("READ CHUNKS", f"Ejecutando lectura delegada localmente en nodo {selected_node}", 
                    colorize_full=True, color="light_green")
            chunks = self._read_chunks_delegated_local(filename, start_chunk, chunk_count)
        else:
            log_info("READ CHUNKS", f"Ejecutando lectura delegada remotamente en nodo {selected_node}", 
                    colorize_full=True, color="light_green")
            chunks = self._read_chunks_delegated_remote(selected_node, filename, start_chunk, chunk_count)
        
        log_success("READ CHUNKS", 
                    f"Lectura completada: {len(chunks)} chunks obtenidos del archivo {filename} desde nodo {selected_node}", 
                    colorize_full=True, color="light_green")
        return chunks

    def _read_chunks_delegated_local(self, filename: str, start_chunk: int, chunk_count: int) -> list:
        """
        Lectura delegada cuando el nodo seleccionado es el líder.
        El líder busca chunks locales y pide faltantes a otros nodos.
        """
        # Info - light_green para lectura delegada local
        log_info("READ DELEGATED", 
                f"Ejecutando lectura delegada local para archivo {filename}, chunks {start_chunk}-{start_chunk + chunk_count - 1}", 
                colorize_full=True, color="light_green")
        
        # Llamar al método del storage_instance que hace toda la lógica
        result = self.raft_server.storage_instance.read_chunks_delegated(
            filename,
            start_chunk,
            chunk_count,
            self.raft.global_index
        )
        
        log_success("READ DELEGATED", 
                    f"Lectura delegada local completada: {len(result)} chunks obtenidos", 
                    colorize_full=True, color="light_green")
        return result

    def _read_chunks_delegated_remote(
        self, node_id: str, filename: str, start_chunk: int, chunk_count: int
    ) -> list:
        """
        Delega la lectura completa a un nodo remoto con reintentos.
        """
        # Info - light_green para lectura delegada remota
        log_info("READ DELEGATED", 
                f"Iniciando lectura delegada remota en nodo {node_id} para archivo {filename}, chunks {start_chunk}-{start_chunk + chunk_count - 1}", 
                colorize_full=True, color="light_green")
        
        for attempt in range(3):
            try:
                log_info("READ DELEGATED", 
                        f"Intento {attempt + 1}/3: delegando lectura a nodo {node_id}", 
                        colorize_full=True, color="light_green")
                
                remote_storage = RemoteStorageManager()
                chunks = remote_storage.read_chunks_delegated(
                    filename,
                    start_chunk,
                    chunk_count,
                    node_id,
                    self.raft.global_index
                )
                
                log_success("READ DELEGATED", 
                            f"Intento {attempt + 1}/3 exitoso: {len(chunks)} chunks obtenidos de nodo {node_id}", 
                            colorize_full=True, color="light_green")
                return chunks
            
            except Exception as e:
                # Warning - amarillo para intentos fallidos
                log_warning("READ DELEGATED", 
                        f"Error delegando lectura a {node_id} (intento {attempt + 1}/3): {e}", 
                        colorize_full=True, color="yellow")
                if attempt < 2:
                    log_info("READ DELEGATED", f"Reintentando en 1 segundo...", 
                            colorize_full=True, color="light_green")
                    time.sleep(1)
        
        # Error - rojo para fallo completo
        log_error("READ DELEGATED", 
                f"Error delegando lectura a nodo {node_id} después de 3 intentos", 
                colorize_full=True, color="red")
        raise Exception(f"Error delegando lectura a nodo {node_id} después de 3 intentos")

(...)


RemoteDbManager:
(...)
  # GET
    def get_data(self, query_data: dict, node_id: str):
        if node_id == self.raft_server.node_id:
            return self.db_manager.get_data(query_data)

        client = self._get_client_server(node_id)
        return client.get_data(query_data)
(...)

DbManager:
  # GET
    def get_data(self, query_data: dict):
        """
        query_data:
            {
                "model": "user" | "artist" | "album" | "track",
                "filters": { field: value }
            }
        """
        from app.models import Artist, Album
        model = query_data.get("model")
        filters = query_data.get("filters", {})

        model_cls = self._select_model(model)
        if model_cls is None:
            return None

        try:
            objs = model_cls.objects.filter(**filters)
            return [self._serialize(obj) for obj in objs]
        except Exception as e:
            return {"error": str(e)}


StorageManager:
#storage_manager.py
import os
from math import ceil
from venv import logger
import Pyro5.api as rpc

from backend.settings import CHUNK_SIZE, STORAGE_ROOT, CHUNK_RANGES, RPC_TIMEOUT, CHUNK_SIZE
from raft.log_utils import log_info, log_error, log_warning, log_success

@rpc.expose
class StorageManager:
    """
    Clase que maneja archivos de audio en el almacenamiento local.
    Se usará como objeto remoto en un servidor Pyro5.
    """

    def __init__(self, storage_path: str = STORAGE_ROOT):
        self.storage_path = storage_path
        os.makedirs(self.storage_path, exist_ok=True)

    def list_files(self):
        """Devuelve la lista de archivos almacenados."""
        return sorted(os.listdir(self.storage_path))

    def exists(self, filename: str) -> bool:
        """Verifica si un archivo existe."""
        return os.path.isfile(self._file_path(filename))

    def create_file(self, filename: str, data: bytes):
        """Crea o sobrescribe un archivo con los datos binarios dados."""
        filepath = self._file_path(filename)
        with open(filepath, "wb") as f:
            f.write(data)
        return True

    def delete_file(self, filename: str) -> bool:
        """Elimina un archivo del almacenamiento local."""
        filepath = self._file_path(filename)
        if os.path.isfile(filepath):
            os.remove(filepath)
            return True
        return False

    def get_file_info(self, filename: str) -> dict:
        """Devuelve tamaño total y cantidad de chunks del archivo."""
        filepath = self._file_path(filename)
        if not os.path.isfile(filepath):
            raise FileNotFoundError(f"Archivo no encontrado: {filename}")
        size = os.path.getsize(filepath)
        chunks = ceil(size / CHUNK_SIZE)
        return {"filename": filename, "size": size, "chunks": chunks}

    def get_chunk(self, filename: str, chunk_index: int) -> bytes:
        """
        Devuelve un chunk específico del archivo (comienza en 0).
        """
        filepath = self._file_path(filename)
        if not os.path.isfile(filepath):
            raise FileNotFoundError(f"Archivo no encontrado: {filename}")

        with open(filepath, "rb") as f:
            f.seek(chunk_index * CHUNK_SIZE)
            chunk = f.read(CHUNK_SIZE)
        return chunk

    def _file_path(self, filename: str) -> str:
        """Devuelve la ruta absoluta del archivo dentro del storage."""
        return os.path.join(self.storage_path, filename)
    
    # HELPERS PARA CHUNK RANGE LOGIC
    
    def create_file_range(self, filename: str, data: bytes, range_id: str):
        """
        Crea un archivo con un rango específico de chunks.
        range_id: identificador del rango, ej: "0-78"
        """
        import logging
        # Crear subdirectorio para el archivo si no existe
        if isinstance(data, dict):
            logger.info(data.keys())
        file_dir = os.path.join(self.storage_path, filename)
        os.makedirs(file_dir, exist_ok=True)
        
        log_info("STORAGE MANAGER","Se va a escribir el shard...", color="green")
        # Guardar el rango
        range_path = os.path.join(file_dir, f"range_{range_id}")
        with open(range_path, "wb") as f:
            f.write(data)
        
        log_info("STORAGE MANAGER", f"Se creo el shard de nombre {filename} con el range_id: {range_id}", color="green")
        
        return True

    def get_chunk_range(self, filename: str, range_id: str) -> bytes:
        """
        Obtiene todos los chunks de un rango específico.
        """
        import logging
        file_dir = os.path.join(self.storage_path, filename)
        range_path = os.path.join(file_dir, f"range_{range_id}")
        
        if not os.path.isfile(range_path):
            log_error("STORAGE MANAGER", f"Rango {range_id} no encontrado para {filename}")
            raise FileNotFoundError(f"Rango {range_id} no encontrado para {filename}")
        
        with open(range_path, "rb") as f:
            return f.read()

    def delete_file_range(self, filename: str, range_id: str) -> bool:
        """
        Elimina un rango específico de chunks de un archivo.
        """
        from raft.log_utils import log_info, log_warning
        file_dir = os.path.join(self.storage_path, filename)
        range_path = os.path.join(file_dir, f"range_{range_id}")
        
        log_info("STORAGE MANAGER", f"Intentando eliminar shard {range_id} de {filename}...")
        if os.path.isfile(range_path):
            os.remove(range_path)
            
            # Si no quedan más rangos, eliminar el directorio
            if not os.listdir(file_dir):
                os.rmdir(file_dir)
            
            log_info("STORAGE MANAGER", f"Se eliminó con éxito el shard {range_id} de {filename}.")

            return True
        
        log_warning("STORAGE MANAGER", f"No se encontro el shard {range_id} de {filename}")
        return False

    def has_file_range(self, filename: str, range_id: str) -> bool:
        """
        Verifica si existe un rango específico de un archivo.
        """
        file_dir = os.path.join(self.storage_path, filename)
        range_path = os.path.join(file_dir, f"range_{range_id}")
        return os.path.isfile(range_path)

    def get_file_ranges(self, filename: str) -> list:
        """
        Retorna la lista de rangos disponibles para un archivo.
        """
        file_dir = os.path.join(self.storage_path, filename)
        
        if not os.path.isdir(file_dir):
            return []
        
        ranges = []
        for file in os.listdir(file_dir):
            if file.startswith("range_"):
                range_id = file.replace("range_", "")
                ranges.append(range_id)
        
        return sorted(ranges)
    
    def read_chunks_delegated(
        self, filename: str, start_chunk: int, chunk_count: int, global_index: dict
    ) -> list:
        """
        Método expuesto para que el líder delegue lectura completa.
        Este nodo busca chunks locales y pide faltantes a otros nodos.
        """
        end_chunk = start_chunk + chunk_count
        all_chunks = [None] * chunk_count
        
        # Obtener info del archivo del índice global
        file_metadata = global_index.get("files_metadata", {}).get(filename)
        if not file_metadata:
            raise FileNotFoundError(f"Archivo {filename} no encontrado en índice")
        
        chunk_distribution = file_metadata.get("chunk_distribution", {})
        
        # 1. BUSCAR CHUNKS LOCALES
        from .utils import get_raft_server
        raft_server = get_raft_server()
        current_node_id = raft_server.host
        
        for range_key, nodes_with_range in chunk_distribution.items():
            if current_node_id not in nodes_with_range:
                continue
            
            range_start, range_end = map(int, range_key.split("-"))
            intersection_start = max(start_chunk, range_start)
            intersection_end = min(end_chunk, range_end)
            
            if intersection_start >= intersection_end:
                continue
            
            try:
                range_data = self.get_chunk_range(filename, range_key)
                
                for chunk_idx in range(intersection_start, intersection_end):
                    offset_in_range = chunk_idx - range_start
                    start_byte = offset_in_range * CHUNK_SIZE
                    end_byte = start_byte + CHUNK_SIZE
                    
                    chunk_data = range_data[start_byte:end_byte]
                    relative_idx = chunk_idx - start_chunk
                    all_chunks[relative_idx] = chunk_data
            
            except Exception:
                pass
        
        # 2. IDENTIFICAR Y PEDIR CHUNKS FALTANTES
        missing_chunks = [
            start_chunk + i 
            for i in range(chunk_count) 
            if all_chunks[i] is None
        ]
        
        if missing_chunks:
            # Agrupar por rango y pedir a otros nodos
            chunks_by_range = {}
            
            for chunk_idx in missing_chunks:
                for range_key, nodes_with_range in chunk_distribution.items():
                    range_start, range_end = map(int, range_key.split("-"))
                    
                    if range_start <= chunk_idx < range_end:
                        if range_key not in chunks_by_range:
                            chunks_by_range[range_key] = {
                                "chunks": [],
                                "nodes": [n for n in nodes_with_range if n != current_node_id]
                            }
                        chunks_by_range[range_key]["chunks"].append(chunk_idx)
                        break
            
            # Pedir rangos a otros nodos
            import Pyro5.api as rpc
            
            for range_key, info in chunks_by_range.items():
                chunks_needed = info["chunks"]
                remote_nodes = info["nodes"]
                
                if not remote_nodes:
                    continue
                
                # Seleccionar primer nodo disponible (ya optimizado por líder)
                selected_node = remote_nodes[0]
                
                try:
                    uri = f"PYRO:raft.storage.{selected_node}@{selected_node}:{raft_server.port}"
                    proxy = rpc.Proxy(uri)
                    proxy._pyroTimeout = 5.0
                    
                    range_data = proxy.get_chunk_range(filename, range_key)
                    range_start, range_end = map(int, range_key.split("-"))
                    
                    for chunk_idx in chunks_needed:
                        offset_in_range = chunk_idx - range_start
                        start_byte = offset_in_range * CHUNK_SIZE
                        end_byte = start_byte + CHUNK_SIZE
                        
                        chunk_data = range_data[start_byte:end_byte]
                        relative_idx = chunk_idx - start_chunk
                        all_chunks[relative_idx] = chunk_data
                
                except Exception:
                    pass
        
        # Verificar integridad
        if None in all_chunks:
            raise Exception(f"No se pudieron obtener todos los chunks")
        
        return all_chunks
