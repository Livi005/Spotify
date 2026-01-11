Al eliminar una cancion en back no se hace bien, el flujo que ahora mismo no existe debe ser:
Llega la peticion al view de Track con el id del track a eliminar, falta el metodo delete en este view:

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
                return Response({"error": "Track not found"}, status=status.HTTP_404_NOT_FOUND)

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
                # track_data["artist_names"] =  #TODO: Obtener el nombre de los artistas y del album
                # track_data["album_name"] = 

            return Response(track_data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        import base64
        
        try:
            user = request.user
            if not user.is_authenticated:
                return Response(
                    {"error": "Usuario no autenticado"},
                    status=status.HTTP_401_UNAUTHORIZED
                )
            
            file_base64 = request.data.get("file_base64")
            if not file_base64:
                return Response({"error": "file_base64 es campo requerido"}, status=status.HTTP_400_BAD_REQUEST)
            
            file_data = base64.b64decode(file_base64)
            
            # Obtener metadata del audio
            temp_serializer = TrackSerializer()
            meta = temp_serializer.get_audio_info(file_data)
            
            # Obtener datos validados
            track_data = serializer.validated_data
            
            # EXTRAER file_base64 si está en validated_data
            track_data.pop('file_base64', None)
            
            # EXTRAER album_name y artist_names si están
            track_data.pop('album_name', None)
            track_data.pop('artist_names', None)
            
            # EXTRAER LOS ARTISTAS ANTES de crear el objeto Track
            artists_data = track_data.pop('artist', [])
            
            # Convertir a lista de IDs
            artist_ids = [artist.id for artist in artists_data]
            
            # Agregar metadata del audio
            track_data["duration_seconds"] = meta.duration_seconds
            track_data["bitrate"] = meta.bitrate
            track_data["extension"] = meta.extension
            
            # ASIGNAR USUARIO
            track_data["user"] = user
            
            # **NUEVO: Generar ID como hash(archivo + user_id)**
            # Calcular hash SHA256 del archivo
            file_hash = hashlib.sha256(file_data).hexdigest()
            
            # Combinar hash del archivo con user_id
            combined_string = f"{file_hash}_{str(user.id)}"
            track_id = hashlib.sha256(combined_string.encode()).hexdigest()

            # Comprobar si ya existe una canción con ese id (se subió el mismo archivo)
            exist = self.leader_manager.read_metadata({
                "model": "track",
                "filters": {"id": track_id, "user_id": str(user.id)}
            }) 

            if exist:
                return Response({"error": "Ese archivo de audio ya fue subido."}, status=status.HTTP_201_CREATED)
            
            # Asignar ID generado
            track_data["id"] = track_id
            
            # Crear el Track SIN el campo artist (ManyToMany)
            track = Track(**track_data)
            
            # Agregar los artist_ids como atributo temporal
            track._artist_ids = artist_ids
            
            # 1. Primero escribir el archivo distribuido
            import logging 
            logging.info(f"\nTrackView - create - Antes de llamar a manage_file con ID generado: {track.id}")
            manage_file = self.leader_manager.manage_file(track.id, file_data)
            
            # 2. Luego escribir metadata con 2PC
            write_meta = self.leader_manager.manage_metadata(track, "create")
            
            return Response(
                {
                    "success": True,
                    "data": write_meta.get("data"),
                    "file_distribution": manage_file.get("distribution"),
                    "track_id": track.id  # Retornar ID generado
                },
                status=status.HTTP_201_CREATED
            )
            
        except Exception as e:
            import traceback
            return Response(
                {
                    "error": str(e),
                    "traceback": traceback.format_exc()
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def update(self, request, *args, **kwargs):
        """
        Actualiza un track usando LeaderManager. Funciona para PUT y PATCH.
        """
        (...)

    # Para soportar PATCH explícitamente
    def partial_update(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

Como puedes ver todos usan al leader_manager manage_metadata, esta funcion tal que el lider recibe el objeto en cuestion, si el tiene que hacer algo con este (crear, editar) lo hace directamente con el objeto llamando al db_manager. Y a los nodos remotos que les toca eso se les manda por RPC el objeto convertido a un dict, ellos lo reciben y lo devuelven a objeto en local y le realizan la operacion. El db_manager si le llega el objeto lo usa, si le pasan el dict lo normaliza al objeto, por eso la misma funcion sirve para la llamada local del lider y la remota de los nodos.

Ahora el manage_metadata lo voy a cambiar de nombre a manage_metadata, entonces llamando al manage_metadata con la operacion 'delete' ese se encarga de mandar a los nodos que tienen los metadatos (los nodos base de datos) a eliminar los metadatos de esa cancion, mira el manage_metadata:

    # ============================================================================
    # COORDINACIÓN DE ESCRITURA DE METADATA (K-1 PC)
    # ============================================================================

    def manage_metadata(self, metadata_obj, operation: str):
        """
        Escribe metadatos en k nodos DB con commit en dos fases.
        operation: 'create', 'update', 'delete'
        """        
        if self.raft.state != "leader":
            raise Exception("Solo el líder puede coordinar operaciones")


        task_id = str(uuid.uuid4())
        
        try:
            db_nodes = list(self.raft.global_index["db_nodes"])
            db_nodes = self._filter_alive_nodes(db_nodes)
            prepare_results = {}

            logging.info("Nodos DB vivos %s", db_nodes)
            # FASE 1: PREPARE
            for node_id in db_nodes:
                try:
                    if node_id == self.raft_server.host:
                        if operation == "create":
                            result = self.raft_server.db_instance.prepare_create(metadata_obj=metadata_obj, task_id=task_id, term=self.raft.current_term)
                        elif operation == "update":
                            result = self.raft_server.db_instance.prepare_update(metadata_obj=metadata_obj, task_id=task_id, term=self.raft.current_term)
                        else:
                            result = self.raft_server.db_instance.prepare_delete(metadata_obj=metadata_obj, task_id=task_id, term=self.raft.current_term)
                    else:
                        remote_db = RemoteDBManager()
                        safe_metadata_dict = self.raft_server.db_instance.serialize_for_transfer(metadata_obj)
                        result = remote_db.prepare_operation(node_id, safe_metadata_dict, operation, task_id, term=self.raft.current_term)
                    
                    prepare_results[node_id] = result
                
                except Exception as e:
                    logger.error(f"Error en prepare en {node_id}: {e}")
                    prepare_results[node_id] = {"success": False, "error": str(e)}
            
            # Verificar que todos los nodos DB respondieron OK
            success_nodes = [
                node_id for node_id, result in prepare_results.items() 
                if result.get("success")
            ]

            logging.info(f"Nodos con prepare exitoso: {', '.join(success_nodes)}, Total: {len(success_nodes)}")
            
            # FASE 2: COMMIT
            commit_success_count, commit_success_nodes = self._commit_metadata_write(success_nodes, task_id)

            if commit_success_count < len(success_nodes):
                logger.warning(f"Nodos con commit exitoso: {', '.join(commit_success_nodes)}, Total: {commit_success_count}")
            elif commit_success_count == len(success_nodes):
                logger.info(f"Nodos con commit exitoso: {', '.join(commit_success_nodes)}, Total: {len(commit_success_nodes)}")

            # Marcar tarea como completada
            # result = prepare_results[self.raft_server.host]
            # self.raft.update_task_status(task_id, "completed", result)
            
            return result
        
        except Exception as e:
            # self.raft.update_task_status(task_id, "failed", str(e))
            logger.error(f"[Write Metadata] Error: {e}")

    def _commit_metadata_write(self, nodes: List[str], task_id: str, max_retries: int = 3) -> tuple:
        """Hace commit en todos los nodos con reintentos"""
        success_count = 0
        success_commit = []
        
        for node_id in nodes:
            committed = False
            
            for attempt in range(max_retries):
                try:
                    if node_id == self.raft_server.host:
                        result = self.raft_server.db_instance.commit_operation(task_id, node_id)
                    else:
                        remote_db = RemoteDBManager()
                        result = remote_db.commit_operation(node_id, task_id)
                    
                    if result.get("success"):
                        success_count += 1
                        success_commit.append(node_id)
                        committed = True
                        break
                
                except Exception as e:
                    logger.info(f"Error en commit en {node_id} (intento {attempt + 1}/{max_retries}): {e}")
                    if attempt < max_retries - 1:
                        time.sleep(1)
            
            if not committed:
                logger.info(f"Commit falló definitivamente en {node_id} después de {max_retries} intentos")
        
        return success_count, success_commit

    def _rollback_metadata_write(self, nodes: List[str], task_id: str):
        """Hace rollback en todos los nodos con reintentos"""
        for node_id in nodes:
            rolled_back = False
            
            for attempt in range(3):
                try:
                    if node_id == self.raft_server.host:
                        self.raft_server.db_instance.rollback_operation(task_id)
                    else:
                        remote_db = RemoteDBManager()
                        remote_db.rollback_operation(node_id, task_id)
                    
                    rolled_back = True
                    break
                
                except Exception as e:
                    logger.error(f"Error en rollback en {node_id} (intento {attempt + 1}/3): {e}")
                    if attempt < 2:
                        time.sleep(1)
            
            if not rolled_back:
                logger.error(f"Rollback falló definitivamente en {node_id}")
    
    Como puedes ver ahi se llama a prepare_delete del db_manager que es este:

    def prepare_delete(self, task_id: str, metadata_obj=None, data: dict = None, model_name: str = None, term: int = 0):
        """
        Fase 1: Prepara una eliminación sin hacer commit.
        """
        # from app.models import Artist, Album, Track
        import logging

        # Normalizar entrada a objeto
        obj_to_process = self._normalize_to_object(
            metadata_obj=metadata_obj,
            data_dict=data,
            model_name=model_name
        )
        
        if obj_to_process is None:
            return {"success": False, "error": "No metadata provided"}

        model_cls = obj_to_process.__class__
        serialized = self._serialize(obj_to_process)

        # Guardar operation_info en JSON
        operation_info = {
            "operation": "delete",
            "function": "delete_data",
            "model": model_cls.__name__,
            "params": {
                "metadata_dict": serialized
            }
        }

        self.json_manager.add_operation(
            term=term,
            task_id=task_id,
            sql_operation=json.dumps(operation_info)
        )

        try:
            obj_id = obj_to_process.id

            if not obj_id:
                return {"success": False, "error": "ID missing in metadata"}

            # Fase 1: PREPARE
            with transaction.atomic():

                # Verificar que el objeto existe
                if not model_cls.objects.filter(id=obj_id).exists():
                    return {"success": False, "error": "Object not found"}

                obj = model_cls.objects.get(id=obj_id)

                # Crear savepoint y agregar a pending_operations
                with self.pending_lock:
                    self.pending_operations[task_id] = {
                        "operation": "delete",
                        "model": model_cls.__name__.lower(),
                        "object_id": obj.id,
                        "backup_data": self._serialize(obj),
                        "savepoint": transaction.savepoint()    
                    } 
                logging.info("[DB_MANAGER] Prepare Delete - OK")
                # Realizar la eliminación (aún no confirmada)
                obj.delete()

                return {"success": True, "prepared": True}

        except Exception as e:
            return {"success": False, "error": str(e)}

    Y usa esta funcion:
    # DELETE
    def delete_data(self, metadata) -> bool:
        from app.models import Artist, Album, Track
        
        try:
            # Normalizar metadata a objeto si es necesario
            metadata_obj = self._normalize_to_object(metadata_obj=metadata)
            if metadata_obj is None:
                return False
                
            model_cls = metadata_obj.__class__
            if metadata_obj.id:
                deleted_count, _ = model_cls.objects.filter(id=metadata_obj.id).delete()
                return deleted_count > 0
            return False
        except Exception:
            return False

Solo falta poder eliminar el archivo de audio en cuestion, para lo cual hay que modificar manage_file para que se llame manage_file y reciba la operacion si es create o delete, y manejar correctamente el caso del delete. Mira como se crea y se guarda con el manage_file, todo es con el indice global, con el puedes ver quienes tienen el archivo y mandarlos a eliminar:


    def manage_file(self, filename: str, file_data: bytes):
        """
        Escribe un archivo dividiéndolo en p rangos de chunks,
        replicado en k nodos por cada rango.
        """

        from backend.settings import CHUNK_SIZE, CHUNK_RANGES

        if self.raft.state != "leader":
            raise Exception("Solo el líder puede coordinar operaciones")
        
        # Dividir archivo en chunks
        total_size = len(file_data)
        total_chunks = ceil(total_size / CHUNK_SIZE)
        
        # Dividir en p rangos
        chunk_ranges = self._divide_into_ranges(0, total_chunks, CHUNK_RANGES)
        
        # Para cada rango, seleccionar k nodos con menor write_version
        distribution = {}
        write_tasks = []
        already_selected = {}  # Diccionario para contar selecciones por nodo

        import logging
        logger = logging.getLogger("LeaderManager")
        logger.info("\n=== INICIO manage_file ===")
        logger.info(f"Nodos en global_index: {list(self.raft.global_index['node_versions'].keys())}")

        # Convertir el diccionario a string
        versiones_iniciales = {node: info.get('write_version', 0) for node, info in self.raft.global_index['node_versions'].items()}
        logger.info(f"Versiones iniciales write: {str(versiones_iniciales)}")

        for i, chunk_range in enumerate(chunk_ranges):
            # Obtener nodos disponibles
            all_nodes = list(self.raft.global_index["node_versions"].keys())
            all_nodes = self._filter_alive_nodes(all_nodes)

            available_nodes = all_nodes
            
            logger.info(f"\n--- Rango {i} ({chunk_range[0]}-{chunk_range[1]}) ---")
            logger.info(f"Nodos disponibles: {available_nodes}")
            # Convertir el diccionario a string
            logger.info(f"Ya seleccionados en esta operación: {str(already_selected)}")
            
            # Seleccionar k nodos con menor write_version, considerando ya seleccionados
            selected_nodes = self._select_k_nodes_by_version(
                available_nodes,
                "write",
                self.raft.db_replication_factor,
                already_selected=already_selected
            )
            
            logger.info(f"Nodos seleccionados para este rango: {selected_nodes}")
            
            # Actualizar contador de selecciones
            for node_id in selected_nodes:
                already_selected[node_id] = already_selected.get(node_id, 0) + 1
            
            range_key = f"{chunk_range[0]}-{chunk_range[1]}"
            distribution[range_key] = selected_nodes
            
            # Extraer datos del rango
            start_byte = chunk_range[0] * CHUNK_SIZE
            end_byte = min(chunk_range[1] * CHUNK_SIZE, total_size)
            range_data = file_data[start_byte:end_byte]
            
            # Crear tareas de escritura
            for node_id in selected_nodes:
                write_tasks.append({
                    "node_id": node_id,
                    "filename": filename,
                    "range_key": range_key,
                    "data": range_data
                })

        logger.info("\n=== FIN manage_file ===")
        # Convertir diccionarios a string
        logger.info(f"Distribución final: {str(distribution)}")
        logger.info(f"Contador de selecciones: {str(already_selected)}")
        
        # Ejecutar escrituras en paralelo
        self._execute_write_tasks_parallel(write_tasks)
        
        # Actualizar índice global
        self._update_file_index(filename, total_chunks, distribution)
        
        return {
            "success": True,
            "distribution": distribution,
            "total_chunks": total_chunks
        }

    def _execute_write_tasks_parallel(self, tasks: List[dict]):
        """Ejecuta tareas de escritura en paralelo"""
        threads = []
        errors = []
        
        def write_task(task):
            try:
                node_id = task["node_id"]
                filename = task["filename"]
                range_key = task["range_key"]
                data = task["data"]

                if isinstance(data, dict):
                    logger.info(f"\n\n[FILE] Error: data es un dict, no bytes. Task:")
                    logger.info(f"Data: {data.keys()}")
                    
                if node_id == self.raft_server.host:
                    self.raft_server.storage_instance.create_file_range(filename, data, range_key)
                else:
                    remote_storage = RemoteStorageManager()
                    remote_storage.create_file_range(filename, data, range_key, node_id)
                
                self.raft.update_node_version("write", node_id)
                logger.info(f"Rango {range_key} escrito en nodo {node_id}")
            
            except Exception as e:
                errors.append({"task": task, "error": str(e)})
                logger.error(f"Error escribiendo en {node_id}: {e}")
                raise e
        
        for task in tasks:
            t = threading.Thread(target=write_task, args=(task,))
            t.start()
            threads.append(t)
        
        from backend.settings import RPC_TIMEOUT
        for t in threads:
            t.join(timeout=RPC_TIMEOUT * 2)
        
        if errors:
            logger.warning(f"Errores en escritura en {len(tasks)} tareas: Intentando continuar...")

    def _update_file_index(self, filename: str, total_chunks: int, distribution: dict):
        """Actualiza el índice global con información del archivo"""
        with self.raft._lock:
            if "files_metadata" not in self.raft.global_index:
                self.raft.global_index["files_metadata"] = {}
            
            self.raft.global_index["files_metadata"][filename] = {
                "total_chunks": total_chunks,
                "chunk_distribution": distribution,
                "created_at": time.time()
            }
            
            # Actualizar node_shards
            if "node_shards" not in self.raft.global_index:
                self.raft.global_index["node_shards"] = {}
            
            # Actualizar lista de archivos por nodo y conteo de shards
            for range_key, nodes in distribution.items():
                range_start, range_end = map(int, range_key.split("-"))
                chunks_in_range = range_end - range_start
                
                for node_id in nodes:
                    # Actualizar files
                    if node_id not in self.raft.global_index["files"]:
                        self.raft.global_index["files"][node_id] = []
                    
                    if filename not in self.raft.global_index["files"][node_id]:
                        self.raft.global_index["files"][node_id].append(filename)
                    
                    # Actualizar node_shards
                    if node_id not in self.raft.global_index["node_shards"]:
                        self.raft.global_index["node_shards"][node_id] = {
                            "total_chunks": 0,
                            "shards": {}
                        }
                    
                    if filename not in self.raft.global_index["node_shards"][node_id]["shards"]:
                        self.raft.global_index["node_shards"][node_id]["shards"][filename] = []
                    
                    if range_key not in self.raft.global_index["node_shards"][node_id]["shards"][filename]:
                        self.raft.global_index["node_shards"][node_id]["shards"][filename].append(range_key)
                        self.raft.global_index["node_shards"][node_id]["total_chunks"] += chunks_in_range
            
            self.raft.global_index["version"] += 1
            
        logger.info(f"Índice actualizado para {filename} (v{self.raft.global_index['version']})")


Mira el storage_manager que es a quien se llama para crear y ahora para eliminar archivos:
#storage_manager.py
import os
from math import ceil
from venv import logger
import Pyro5.api as rpc

from backend.settings import CHUNK_SIZE, STORAGE_ROOT, CHUNK_RANGES, RPC_TIMEOUT, CHUNK_SIZE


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
        
        logging.info("Se va a escribir el shard...")
        # Guardar el rango
        range_path = os.path.join(file_dir, f"range_{range_id}")
        with open(range_path, "wb") as f:
            f.write(data)
        
        logging.info(f"Se creo el shard de nombre {filename} con el range_id: {range_id}")
        
        return True

    def get_chunk_range(self, filename: str, range_id: str) -> bytes:
        """
        Obtiene todos los chunks de un rango específico.
        """
        import logging
        file_dir = os.path.join(self.storage_path, filename)
        range_path = os.path.join(file_dir, f"range_{range_id}")
        
        if not os.path.isfile(range_path):
            logging.error(f"Rango {range_id} no encontrado para {filename}")
            raise FileNotFoundError(f"Rango {range_id} no encontrado para {filename}")
        
        with open(range_path, "rb") as f:
            return f.read()

    def delete_file_range(self, filename: str, range_id: str) -> bool:
        """
        Elimina un rango específico de chunks de un archivo.
        """
        file_dir = os.path.join(self.storage_path, filename)
        range_path = os.path.join(file_dir, f"range_{range_id}")
        
        if os.path.isfile(range_path):
            os.remove(range_path)
            
            # Si no quedan más rangos, eliminar el directorio
            if not os.listdir(file_dir):
                os.rmdir(file_dir)
            
            return True
        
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

Y el remoto porque hay que especificar cuando es delete file:
class RemoteStorageManager:
    def __init__(self):
        self.raft_server: RaftServer = get_raft_server()
        self.storage_manager: StorageManager = self.raft_server.storage_instance

    def list_files(self, node_id: str):
        if node_id == self.raft_server.node_id:
            return self.storage_manager.list_files()

        client = self._get_client_server(node_id)
        if client is None:
            logger.error(f"No se pudo obtener cliente para nodo {node_id}. ")
        return client.list_files()

    def exists(self, filename: str, node_id: str) -> bool:
        if node_id == self.raft_server.node_id:
            return self.storage_manager.exists(filename)

        client = self._get_client_server(node_id)
        return client.exists(filename)

    def create_file(self, filename: str, data: bytes, node_id: str):
        if node_id == self.raft_server.node_id:
            return self.storage_manager.create_file(filename)

        client = self._get_client_server(node_id)
        return client.create_file(filename)

    def delete_file(self, filename: str, node_id: str) -> bool:
        if node_id == self.raft_server.node_id:
            return self.storage_manager.delete_file(filename)

        client = self._get_client_server(node_id)
        return client.delete_file(filename)

    def get_file_info(self, filename: str, node_id: str) -> dict:
        if node_id == self.raft_server.node_id:
            return self.storage_manager.get_file_info(filename)

        client = self._get_client_server(node_id)
        return client.get_file_info(filename)

    def get_chunk(self, filename: str, chunk_index: int, node_id: str) -> bytes:
        if node_id == self.raft_server.node_id:
            return self.storage_manager.get_chunk(filename, chunk_index)

        client = self._get_client_server(node_id)
        return client.get_chunk(filename, chunk_index)
    
    def get_chunk_range(self, filename: str, range_id: str, node_id: str) -> bytes:
        if node_id == self.raft_server.node_id:
            return self.storage_manager.get_chunk_range(filename, range_id)

        client = self._get_client_server(node_id)
        return client.get_chunk_range(filename, range_id)
    
    def create_file_range(self, filename: str, data: bytes, range_id: str, node_id: str):
        if node_id == self.raft_server.node_id:
            return self.storage_manager.create_file_range(filename, data, range_id)

        client = self._get_client_server(node_id)
        return client.create_file_range(filename, data, range_id)
    
    def read_chunks_delegated(self, filename: str, start_chunk: int, chunk_count: int, 
                          node_id: str, global_index: dict) -> list:
        if node_id == self.raft_server.node_id:
            return self.storage_manager.read_chunks_delegated(
                filename, start_chunk, chunk_count, global_index
            )

        client = self._get_client_server(node_id)
        return client.read_chunks_delegated(filename, start_chunk, chunk_count, global_index)
    
    def get_file_ranges(self, filename: str, node_id: str) -> list:
        if node_id == self.raft_server.node_id:
            return self.storage_manager.get_file_ranges(filename)

        client = self._get_client_server(node_id)
        return client.get_file_ranges(filename)

    def delete_file_range(self, filename: str, range_id: str, node_id: str) -> bool:
        if node_id == self.raft_server.node_id:
            return self.storage_manager.delete_file_range(filename, range_id)

        client = self._get_client_server(node_id)
        return client.delete_file_range(filename, range_id)
    
    def _get_client_server(self, node_id: str):
        from .discovery import get_service_tasks

        nodes = get_service_tasks()

        for node in nodes:
            # logger.info(f"Buscando almacenamiento remoto en nodo {node_id}, comparando con {node.ip}")
            if node_id == node.ip:
                start = time.time()
                retries = 0
                while(True):
                    # logger.info(f"Nodo de almacenamiento remoto encontrado: {node_id} ({node.ip}) Retrie: {retries}")

                    client = self.raft_server._get_client_server(
                        node_id, node.ip, self.raft_server.port, "storage"
                    )

                    if client is not None:
                        return client
                    retries += 1
                    now = time.time()
                    if abs(start - now) > 0.1 or retries > 100:
                        break 

        raise Exception("Error al buscar almacenamiento remoto")

Asegurate el manage_metadata maneje ademas el eliminado de metadatos de artista, album y cualquier otra cosa que no sea cancion, que es la que tiene un archivo y por tanto da mas trabajo.

Entonces dame solo los fragmentos de codigo a modificar, indicando donde van, encima y debajo de que lineas de codigo. En caso de que deba sustituir una funcion solo dame la funcion nueva y dime que la sustituya por la vieja. No repitas codigo que se mantenga igual.