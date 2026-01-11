olivia3@olivia3-Ubuntu:~/Spotify-Clone/code$ sudo docker logs -f backend_B_1
[sudo] contraseña para olivia3: 
Migrations for 'app':
  app/migrations/0005_alter_album_author_alter_track_album_and_more.py
    ~ Alter field author on album
    ~ Alter field album on track
    ~ Alter field email on user
    ~ Alter field id on user
Operations to perform:
  Apply all migrations: admin, app, auth, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying contenttypes.0002_remove_content_type_name... OK
  Applying auth.0001_initial... OK
  Applying auth.0002_alter_permission_name_max_length... OK
  Applying auth.0003_alter_user_email_max_length... OK
  Applying auth.0004_alter_user_username_opts... OK
  Applying auth.0005_alter_user_last_login_null... OK
  Applying auth.0006_require_contenttypes_0002... OK
  Applying auth.0007_alter_validators_add_error_messages... OK
  Applying auth.0008_alter_user_username_max_length... OK
  Applying auth.0009_alter_user_last_name_max_length... OK
  Applying auth.0010_alter_group_name_max_length... OK
  Applying auth.0011_update_proxy_permissions... OK
  Applying auth.0012_alter_user_first_name_max_length... OK
  Applying app.0001_initial... OK
  Applying admin.0001_initial... OK
  Applying admin.0002_logentry_remove_auto_add... OK
  Applying admin.0003_logentry_add_action_flag_choices... OK
  Applying app.0002_alter_album_author_alter_track_album... OK
  Applying app.0003_alter_track_artist... OK
  Applying app.0004_alter_track_artist... OK
  Applying app.0005_alter_album_author_alter_track_album_and_more... OK
  Applying sessions.0001_initial... OK
INFO:raft:Inicializando nodo 10.0.1.8 en 10.0.1.8:5000
INFO:LeaderManager:LeaderManager inicializado
[Node 10.0.1.8] Inicializando servidor Raft en 10.0.1.8:5000
[Node 10.0.1.8] Servidor iniciado en 10.0.1.8:5000
INFO:raft:Nodo Raft y LeaderManager iniciados correctamente.
Watching for file changes with StatReloader
INFO:django.utils.autoreload:Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
INFO:raft:Inicializando nodo 10.0.1.8 en 10.0.1.8:5000
INFO:raft:Nodo Raft y LeaderManager iniciados correctamente.
January 07, 2026 - 23:31:22
Django version 5.2.10, using settings 'backend.settings'
Starting development server at http://0.0.0.0:8000/
Quit the server with CONTROL-C.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/5.2/howto/deployment/
INFO:root:[DB MANAGER - RESTORE JSON] Se ha restaurado el json con éxito
INFO:DB_Manager:[DB RECOVER] Iniciando recuperación de 0 operaciones pendientes
INFO:DB_Manager:[DB RECOVER] Recuperación completada de 0 operaciones
INFO:DB_Manager:[DB_MANAGER] Se actualizo la db version correctamente
INFO:DB_Manager:[DB_MANAGER] Se actualizo el term correctamente
[07/Jan/2026 23:31:59] "OPTIONS /api/auth/register/ HTTP/1.1" 200 0
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: be94abd3-0e76-4230-a8eb-d9569d2f39c6, term: 18
INFO:DB_Manager:[DB PREPARE] Creando nuevo usuario 'yesi'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: be94abd3-0e76-4230-a8eb-d9569d2f39c6
INFO:DB_Manager:[DB PREPARE] Se creó nuevo usuario 'yesi'
INFO:DB_Manager:[DB PREPARE] Preparó creación de usuario 'yesi' (task_id: be94abd3-0e76-4230-a8eb-d9569d2f39c6)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: be94abd3-0e76-4230-a8eb-d9569d2f39c6, node_id: local
INFO:DB_Manager:[DB COMMIT] creó usuario 'yesi'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id be94abd3-0e76-4230-a8eb-d9569d2f39c6
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id be94abd3-0e76-4230-a8eb-d9569d2f39c6
INFO:DB_Manager:[DB COMMIT] Task be94abd3-0e76-4230-a8eb-d9569d2f39c6 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 1
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Se creó al usuario 'yesi' (task_id: be94abd3-0e76-4230-a8eb-d9569d2f39c6)
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/tracks/
[07/Jan/2026 23:32:00] "GET /api/tracks/ HTTP/1.1" 200 2
[07/Jan/2026 23:32:05] "OPTIONS /api/albums/ HTTP/1.1" 200 0
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/albums/
[07/Jan/2026 23:32:05] "GET /api/albums/ HTTP/1.1" 200 2
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/artists/
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 8b4ea372-d7a9-4827-8f6d-3a7540b46d76, term: 31
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' está creando un nuevo artista con nombre 'Ada Max'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 8b4ea372-d7a9-4827-8f6d-3a7540b46d76
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' creó nuevo artista 'Ada Max'
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' preparó creación de artista 'Ada Max' (task_id: 8b4ea372-d7a9-4827-8f6d-3a7540b46d76)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 8b4ea372-d7a9-4827-8f6d-3a7540b46d76, node_id: local
INFO:DB_Manager:[DB COMMIT] Usuario 'yesi' creó artista 'Ada Max'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 8b4ea372-d7a9-4827-8f6d-3a7540b46d76
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 8b4ea372-d7a9-4827-8f6d-3a7540b46d76
INFO:DB_Manager:[DB COMMIT] Task 8b4ea372-d7a9-4827-8f6d-3a7540b46d76 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 2
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'yesi' creó artista 'Ada Max' (task_id: 8b4ea372-d7a9-4827-8f6d-3a7540b46d76)
[07/Jan/2026 23:32:36] "POST /api/artists/ HTTP/1.1" 201 148
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 1af3a197-9a27-4c8f-a538-587f59c6cdaf, term: 31
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' está creando un nuevo álbum 'Barbie' del autor 'Ada Max'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 1af3a197-9a27-4c8f-a538-587f59c6cdaf
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' creó nuevo álbum 'Barbie' del autor 'Ada Max'
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' preparó creación de álbum 'Barbie' del autor 'Ada Max' (task_id: 1af3a197-9a27-4c8f-a538-587f59c6cdaf)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 1af3a197-9a27-4c8f-a538-587f59c6cdaf, node_id: local
INFO:DB_Manager:[DB COMMIT] Usuario 'yesi' creó álbum 'Barbie' del autor 'Ada Max'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 1af3a197-9a27-4c8f-a538-587f59c6cdaf
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 1af3a197-9a27-4c8f-a538-587f59c6cdaf
INFO:DB_Manager:[DB COMMIT] Task 1af3a197-9a27-4c8f-a538-587f59c6cdaf marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 3
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'yesi' creó álbum 'Barbie' del autor 'Ada Max' (task_id: 1af3a197-9a27-4c8f-a538-587f59c6cdaf)
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/tracks/
[07/Jan/2026 23:32:38] "OPTIONS /api/auth/login/ HTTP/1.1" 200 0
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 con el range_id: 0-24
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 con el range_id: 48-71
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 con el range_id: 24-48
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 3373eaa9-473c-43e4-b92e-6aaa6aa07987, term: 33
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' está creando una nueva canción con título 'Choose Your Fighter'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 3373eaa9-473c-43e4-b92e-6aaa6aa07987
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' creó nueva canción 'Choose Your Fighter'
INFO:DB_Manager:[DB PREPARE] Canción 'Choose Your Fighter' asociada con artista(s): Ada Max
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' preparó creación de canción 'Choose Your Fighter' con artista(s) 'Ada Max' y álbum 'Barbie' (task_id: 3373eaa9-473c-43e4-b92e-6aaa6aa07987)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 3373eaa9-473c-43e4-b92e-6aaa6aa07987, node_id: local
INFO:DB_Manager:[DB COMMIT] Usuario 'yesi' creó canción 'Choose Your Fighter' con artista(s) 'Ada Max' y álbum 'Barbie'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 3373eaa9-473c-43e4-b92e-6aaa6aa07987
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 3373eaa9-473c-43e4-b92e-6aaa6aa07987
INFO:DB_Manager:[DB COMMIT] Task 3373eaa9-473c-43e4-b92e-6aaa6aa07987 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 4
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'yesi' creó canción 'Choose Your Fighter' con artista(s) 'Ada Max' y álbum 'Barbie' (task_id: 3373eaa9-473c-43e4-b92e-6aaa6aa07987)
[07/Jan/2026 23:32:43] "POST /api/tracks/ HTTP/1.1" 201 531
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/tracks/
[07/Jan/2026 23:32:43] "GET /api/tracks/ HTTP/1.1" 200 357
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/auth/register/
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: c1e867a8-d1e0-4ef7-94ed-c1c90ecbc9f3, term: 35
INFO:DB_Manager:[DB PREPARE] Creando nuevo usuario 'Andrea'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: c1e867a8-d1e0-4ef7-94ed-c1c90ecbc9f3
INFO:DB_Manager:[DB PREPARE] Se creó nuevo usuario 'Andrea'
INFO:DB_Manager:[DB PREPARE] Preparó creación de usuario 'Andrea' (task_id: c1e867a8-d1e0-4ef7-94ed-c1c90ecbc9f3)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: c1e867a8-d1e0-4ef7-94ed-c1c90ecbc9f3, node_id: local
INFO:DB_Manager:[DB COMMIT] creó usuario 'Andrea'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id c1e867a8-d1e0-4ef7-94ed-c1c90ecbc9f3
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id c1e867a8-d1e0-4ef7-94ed-c1c90ecbc9f3
INFO:DB_Manager:[DB COMMIT] Task c1e867a8-d1e0-4ef7-94ed-c1c90ecbc9f3 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 5
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Se creó al usuario 'Andrea' (task_id: c1e867a8-d1e0-4ef7-94ed-c1c90ecbc9f3)
[07/Jan/2026 23:32:48] "POST /api/auth/register/ HTTP/1.1" 201 868
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/tracks/
[07/Jan/2026 23:32:48] "GET /api/tracks/ HTTP/1.1" 200 2
[07/Jan/2026 23:32:51] "OPTIONS /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 1/1
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:32:51] "OPTIONS /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=0&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:32:51] "OPTIONS /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:32:52] "OPTIONS /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:32:52] "OPTIONS /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=30&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:32:52] "OPTIONS /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:32:53] "OPTIONS /api/artists/ HTTP/1.1" 200 0
[07/Jan/2026 23:32:53] "OPTIONS /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/albums/
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:32:53] "GET /api/albums/ HTTP/1.1" 200 2
[07/Jan/2026 23:32:53] "OPTIONS /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=60&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:32:54] "OPTIONS /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=70&chunk_count=1&include_metadata=false HTTP/1.1" 200 0
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 61a4d637-7843-4518-8c53-fc71e1fc5d1b, term: 47
INFO:DB_Manager:[DB PREPARE] Usuario 'Andrea' está creando un nuevo artista con nombre 'Cher'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 61a4d637-7843-4518-8c53-fc71e1fc5d1b
INFO:DB_Manager:[DB PREPARE] Usuario 'Andrea' creó nuevo artista 'Cher'
INFO:DB_Manager:[DB PREPARE] Usuario 'Andrea' preparó creación de artista 'Cher' (task_id: 61a4d637-7843-4518-8c53-fc71e1fc5d1b)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 61a4d637-7843-4518-8c53-fc71e1fc5d1b, node_id: local
INFO:DB_Manager:[DB COMMIT] Usuario 'Andrea' creó artista 'Cher'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 61a4d637-7843-4518-8c53-fc71e1fc5d1b
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 61a4d637-7843-4518-8c53-fc71e1fc5d1b
INFO:DB_Manager:[DB COMMIT] Task 61a4d637-7843-4518-8c53-fc71e1fc5d1b marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 6
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'Andrea' creó artista 'Cher' (task_id: 61a4d637-7843-4518-8c53-fc71e1fc5d1b)
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/tracks/
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 con el range_id: 40-80
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 con el range_id: 80-119
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 con el range_id: 0-40
ERROR:app.middleware:[LeaderMiddleware] Timeout connecting to leader
Gateway Timeout: /api/tracks/
ERROR:django.request:Gateway Timeout: /api/tracks/
[07/Jan/2026 23:33:30] "POST /api/tracks/ HTTP/1.1" 504 14
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 193a1267-3f9a-489f-bcf5-0b3c7a33d7f8, term: 49
INFO:DB_Manager:[DB PREPARE] Usuario 'Andrea' está creando una nueva canción con título 'Believe'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 193a1267-3f9a-489f-bcf5-0b3c7a33d7f8
INFO:DB_Manager:[DB PREPARE] Usuario 'Andrea' creó nueva canción 'Believe'
INFO:DB_Manager:[DB PREPARE] Canción 'Believe' asociada con artista(s): Cher
INFO:DB_Manager:[DB PREPARE] Usuario 'Andrea' preparó creación de canción 'Believe' con artista(s) 'Cher' y álbum 'Álbum desconocido' (task_id: 193a1267-3f9a-489f-bcf5-0b3c7a33d7f8)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 193a1267-3f9a-489f-bcf5-0b3c7a33d7f8, node_id: local
INFO:DB_Manager:[DB COMMIT] Usuario 'Andrea' creó canción 'Believe' con artista(s) 'Cher' y álbum 'Álbum desconocido'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 193a1267-3f9a-489f-bcf5-0b3c7a33d7f8
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 193a1267-3f9a-489f-bcf5-0b3c7a33d7f8
INFO:DB_Manager:[DB COMMIT] Task 193a1267-3f9a-489f-bcf5-0b3c7a33d7f8 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 7
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'Andrea' creó canción 'Believe' con artista(s) 'Cher' y álbum 'Álbum desconocido' (task_id: 193a1267-3f9a-489f-bcf5-0b3c7a33d7f8)
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/tracks/
[07/Jan/2026 23:33:34] "GET /api/tracks/ HTTP/1.1" 200 302
[07/Jan/2026 23:33:41] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 200 0
[07/Jan/2026 23:33:41] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=0&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:33:41] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:33:42] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:33:42] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=30&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:33:42] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:33:43] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:33:43] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=60&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:33:43] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=70&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:33:44] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=80&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:33:44] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=90&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:33:44] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=100&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:33:45] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=110&chunk_count=9&include_metadata=false HTTP/1.1" 200 0
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_update con task_id: 465a83ca-a7d9-4995-ac37-3f8d8a86129a, term: 57
INFO:DB_Manager:[DB PREPARE] Actualizando usuario 'yesi'
INFO:DB_Manager:[DB PREPARE] Operación UPDATE agregada al JSON con task_id: 465a83ca-a7d9-4995-ac37-3f8d8a86129a
INFO:DB_Manager:[DB PREPARE] Campo 'id' removido de data_dict (no se puede actualizar)
INFO:DB_Manager:[DB PREPARE] Campos actualizados: password, is_superuser, username, email, first_name, last_name, is_active, is_staff, is_verified, date_joined, last_login, verification_token, verification_token_expires, refresh_token_version, preferences
INFO:DB_Manager:[DB PREPARE] Preparó actualización de usuario 'yesi' (task_id: 465a83ca-a7d9-4995-ac37-3f8d8a86129a)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 465a83ca-a7d9-4995-ac37-3f8d8a86129a, node_id: local
INFO:DB_Manager:[DB COMMIT] actualizó usuario 'yesi'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 465a83ca-a7d9-4995-ac37-3f8d8a86129a
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 465a83ca-a7d9-4995-ac37-3f8d8a86129a
INFO:DB_Manager:[DB COMMIT] Task 465a83ca-a7d9-4995-ac37-3f8d8a86129a marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 8
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Se actualizó al usuario 'yesi' (task_id: 465a83ca-a7d9-4995-ac37-3f8d8a86129a)
[07/Jan/2026 23:33:56] "OPTIONS /api/auth/logout/ HTTP/1.1" 200 0
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_update con task_id: 8a76b72e-522f-4573-bf32-5b2cf8710b37, term: 58
INFO:DB_Manager:[DB PREPARE] Actualizando usuario 'Andrea'
INFO:DB_Manager:[DB PREPARE] Operación UPDATE agregada al JSON con task_id: 8a76b72e-522f-4573-bf32-5b2cf8710b37
INFO:DB_Manager:[DB PREPARE] Campo 'id' removido de data_dict (no se puede actualizar)
INFO:DB_Manager:[DB PREPARE] Campos actualizados: password, is_superuser, username, email, first_name, last_name, is_active, is_staff, is_verified, date_joined, last_login, verification_token, verification_token_expires, refresh_token_version, preferences
INFO:DB_Manager:[DB PREPARE] Preparó actualización de usuario 'Andrea' (task_id: 8a76b72e-522f-4573-bf32-5b2cf8710b37)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 8a76b72e-522f-4573-bf32-5b2cf8710b37, node_id: local
INFO:DB_Manager:[DB COMMIT] actualizó usuario 'Andrea'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 8a76b72e-522f-4573-bf32-5b2cf8710b37
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 8a76b72e-522f-4573-bf32-5b2cf8710b37
INFO:DB_Manager:[DB COMMIT] Task 8a76b72e-522f-4573-bf32-5b2cf8710b37 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 9
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Se actualizó al usuario 'Andrea' (task_id: 8a76b72e-522f-4573-bf32-5b2cf8710b37)
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/auth/login/
[07/Jan/2026 23:34:16] "POST /api/auth/login/ HTTP/1.1" 200 775
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/tracks/
[07/Jan/2026 23:34:20] "GET /api/tracks/ HTTP/1.1" 200 357
[07/Jan/2026 23:34:20] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 200 0
[07/Jan/2026 23:34:21] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=0&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=0&chunk_count=1&include_metadata=true
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 1/1
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:34:22] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 200 43992
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=0&chunk_count=10&include_metadata=false
[07/Jan/2026 23:34:22] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:34:23] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:34:23] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=0&chunk_count=10&include_metadata=false HTTP/1.1" 200 436995
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=10&chunk_count=10&include_metadata=false
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:34:24] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=30&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:34:24] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=20&chunk_count=10&include_metadata=false
[07/Jan/2026 23:34:25] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=30&chunk_count=10&include_metadata=false
[07/Jan/2026 23:34:25] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:34:27] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:34:27] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=30&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=40&chunk_count=10&include_metadata=false
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:34:28] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=60&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:34:28] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=50&chunk_count=10&include_metadata=false
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:34:29] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=70&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:34:29] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=60&chunk_count=10&include_metadata=false
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:34:30] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=80&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:34:30] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=60&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=70&chunk_count=1&include_metadata=false
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:34:30] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=70&chunk_count=1&include_metadata=false HTTP/1.1" 200 6820
[07/Jan/2026 23:34:31] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=90&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:34:31] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=100&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:34:32] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=110&chunk_count=9&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 9/9
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:36:03] "OPTIONS /api/albums/ HTTP/1.1" 200 0
[07/Jan/2026 23:36:03] "OPTIONS /api/artists/ HTTP/1.1" 200 0
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/albums/
ERROR:django.request:Service Unavailable: /api/albums/
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/artists/
ERROR:django.request:Service Unavailable: /api/artists/
[07/Jan/2026 23:36:03] "GET /api/albums/ HTTP/1.1" 503 19
[07/Jan/2026 23:36:03] "GET /api/artists/ HTTP/1.1" 503 19
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/albums/
ERROR:django.request:Service Unavailable: /api/albums/
[07/Jan/2026 23:36:03] "GET /api/albums/ HTTP/1.1" 503 19
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/artists/
ERROR:django.request:Service Unavailable: /api/artists/
[07/Jan/2026 23:36:03] "GET /api/artists/ HTTP/1.1" 503 19
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/albums/
ERROR:django.request:Service Unavailable: /api/albums/
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/artists/
[07/Jan/2026 23:36:03] "GET /api/albums/ HTTP/1.1" 503 19
ERROR:django.request:Service Unavailable: /api/artists/
[07/Jan/2026 23:36:03] "GET /api/artists/ HTTP/1.1" 503 19
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/albums/
ERROR:django.request:Service Unavailable: /api/albums/
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/artists/
ERROR:django.request:Service Unavailable: /api/artists/
[07/Jan/2026 23:36:04] "GET /api/albums/ HTTP/1.1" 503 19
[07/Jan/2026 23:36:04] "GET /api/artists/ HTTP/1.1" 503 19
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/albums/
ERROR:django.request:Service Unavailable: /api/albums/
ERROR:app.middleware:[LeaderMiddleware] No leader available
[07/Jan/2026 23:36:04] "GET /api/albums/ HTTP/1.1" 503 19
Service Unavailable: /api/artists/
ERROR:django.request:Service Unavailable: /api/artists/
[07/Jan/2026 23:36:04] "GET /api/artists/ HTTP/1.1" 503 19
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/albums/
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/artists/
ERROR:django.request:Service Unavailable: /api/albums/
ERROR:django.request:Service Unavailable: /api/artists/
[07/Jan/2026 23:36:04] "GET /api/albums/ HTTP/1.1" 503 19
[07/Jan/2026 23:36:04] "GET /api/artists/ HTTP/1.1" 503 19
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/albums/
ERROR:django.request:Service Unavailable: /api/albums/
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/artists/
ERROR:django.request:Service Unavailable: /api/artists/
[07/Jan/2026 23:36:05] "GET /api/albums/ HTTP/1.1" 503 19
[07/Jan/2026 23:36:05] "GET /api/artists/ HTTP/1.1" 503 19
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/artists/
ERROR:django.request:Service Unavailable: /api/artists/
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/albums/
ERROR:django.request:Service Unavailable: /api/albums/
[07/Jan/2026 23:36:05] "GET /api/artists/ HTTP/1.1" 503 19
[07/Jan/2026 23:36:05] "GET /api/albums/ HTTP/1.1" 503 19
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/artists/
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/albums/
ERROR:django.request:Service Unavailable: /api/artists/
ERROR:django.request:Service Unavailable: /api/albums/
[07/Jan/2026 23:36:06] "GET /api/artists/ HTTP/1.1" 503 19
[07/Jan/2026 23:36:06] "GET /api/albums/ HTTP/1.1" 503 19
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/artists/
ERROR:django.request:Service Unavailable: /api/artists/
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/albums/
ERROR:django.request:Service Unavailable: /api/albums/
[07/Jan/2026 23:36:06] "GET /api/artists/ HTTP/1.1" 503 19
[07/Jan/2026 23:36:06] "GET /api/albums/ HTTP/1.1" 503 19
[07/Jan/2026 23:36:29] "OPTIONS /api/tracks/ HTTP/1.1" 200 0
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/tracks/
ERROR:django.request:Service Unavailable: /api/tracks/
[07/Jan/2026 23:36:29] "POST /api/tracks/ HTTP/1.1" 503 19
[07/Jan/2026 23:36:59] "OPTIONS /api/tracks/ HTTP/1.1" 200 0
ERROR:app.middleware:[LeaderMiddleware] No leader available
Service Unavailable: /api/tracks/
ERROR:django.request:Service Unavailable: /api/tracks/
[07/Jan/2026 23:36:59] "POST /api/tracks/ HTTP/1.1" 503 19
INFO:root:[DB SYNC ON BECOME LEADER] Iniciando sincronización de base de datos para nuevo líder '10.0.1.8'
INFO:root:[DB SYNC ON BECOME LEADER] Nuevo líder detectado como nodo DB, se deja la sincronización al LeaderManager
INFO:LeaderManager:Iniciando thread de monitoreo del LeaderManager
INFO:LeaderManager:Monitoring loop iniciado.
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 0]Sending heartbeat on term 78
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 149 -> 150
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Nodo DB 10.0.1.7 removido de db_nodes
WARNING:root:[DETECT STATES] Nodo 10.0.1.7 detectado como DEAD
INFO:root:[DETECT STATES] Total de nodos muertos detectados: 1
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 1 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=9, last_op_term=58, task_id=8a76b72e-522f-4573-bf32-5b2cf8710b37
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'user_id': 'a7220bb9-aafc-4cb2-9bbc-9c176ae35b88'}}
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'user_id': 'a7220bb9-aafc-4cb2-9bbc-9c176ae35b88'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.8 (read: 34)
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.8 (read: 34)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Leyendo metadata localmente desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Leyendo metadata localmente desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.8
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.8
[07/Jan/2026 23:37:10] "GET /api/artists/ HTTP/1.1" 200 110
[07/Jan/2026 23:37:10] "GET /api/albums/ HTTP/1.1" 200 177
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 1]Sending heartbeat on term 79
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 151 -> 152
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=9, last_op_term=58, task_id=8a76b72e-522f-4573-bf32-5b2cf8710b37
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 2]Sending heartbeat on term 80
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 153 -> 154
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=9, last_op_term=58, task_id=8a76b72e-522f-4573-bf32-5b2cf8710b37
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 3]Sending heartbeat on term 81
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 155 -> 156
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=9, last_op_term=58, task_id=8a76b72e-522f-4573-bf32-5b2cf8710b37
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'id': '3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6', 'user_id': 'a7220bb9-aafc-4cb2-9bbc-9c176ae35b88'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.8 (read: 36)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Leyendo metadata localmente desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.8
INFO:root:[MANAGE FILE] Iniciando operación 'create' para archivo de track 'd' con nombre combinación de ID + Username: 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6
INFO:root:[MANAGE FILE] === INICIO _create_file 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 ===
INFO:root:[MANAGE FILE] Nodos en global_index: ['10.0.1.7', '10.0.1.8']
INFO:root:[MANAGE FILE] Versiones iniciales write: {'10.0.1.7': 6, '10.0.1.8': 6}
INFO:root:[MANAGE FILE] --- Rango 0 (0-63) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.8'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.8        | Base:   6 | Times selected:  0 | Adjusted:   6
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.8']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.8']
INFO:LeaderManager:  Already_selected actual: {}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.8']
INFO:root:[MANAGE FILE] --- Rango 1 (63-126) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.8'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {'10.0.1.8': 1}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.8        | Base:   6 | Times selected:  1 | Adjusted:   7
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.8']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.8']
INFO:LeaderManager:  Already_selected actual: {'10.0.1.8': 1}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.8']
INFO:root:[MANAGE FILE] --- Rango 2 (126-189) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.8'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {'10.0.1.8': 2}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.8        | Base:   6 | Times selected:  2 | Adjusted:   8
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.8']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.8']
INFO:LeaderManager:  Already_selected actual: {'10.0.1.8': 2}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.8']
INFO:root:[MANAGE FILE] Distribución final: {'0-63': ['10.0.1.8'], '63-126': ['10.0.1.8'], '126-189': ['10.0.1.8']}
INFO:root:[MANAGE FILE] Contador de selecciones: {'10.0.1.8': 3}
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 con el range_id: 0-63
INFO:root:[MANAGE FILE] Rango 0-63 escrito en nodo 10.0.1.8
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 con el range_id: 126-189
INFO:root:[MANAGE FILE] Rango 126-189 escrito en nodo 10.0.1.8
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 con el range_id: 63-126
INFO:root:[MANAGE FILE] Rango 63-126 escrito en nodo 10.0.1.8
INFO:root:[MANAGE FILE] Índice actualizado para 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 (v158)
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.8'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: c59a03b7-2d45-4968-abd3-89c77e02cb22, term: 81
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' está creando una nueva canción con título 'd'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: c59a03b7-2d45-4968-abd3-89c77e02cb22
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' creó nueva canción 'd'
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' preparó creación de canción 'd' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido' (task_id: c59a03b7-2d45-4968-abd3-89c77e02cb22)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.8, Total: 1
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: c59a03b7-2d45-4968-abd3-89c77e02cb22, node_id: 10.0.1.8
INFO:DB_Manager:[DB COMMIT] Usuario 'yesi' creó canción 'd' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id c59a03b7-2d45-4968-abd3-89c77e02cb22
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id c59a03b7-2d45-4968-abd3-89c77e02cb22
INFO:DB_Manager:[DB COMMIT] Task c59a03b7-2d45-4968-abd3-89c77e02cb22 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 10
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'yesi' creó canción 'd' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido' (task_id: c59a03b7-2d45-4968-abd3-89c77e02cb22)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.8, Total: 1
[07/Jan/2026 23:37:20] "POST /api/tracks/ HTTP/1.1" 201 410
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'user_id': 'a7220bb9-aafc-4cb2-9bbc-9c176ae35b88'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.8 (read: 37)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Leyendo metadata localmente desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.8
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'id__in': ['372af10f-a70f-44e8-ad3d-4d44a21c01c1'], 'user_id': 'a7220bb9-aafc-4cb2-9bbc-9c176ae35b88'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.8 (read: 38)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Leyendo metadata localmente desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.8
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'id': 'b67ce0e1-aa2e-4160-bbf3-1bdc9d150cdf', 'user_id': 'a7220bb9-aafc-4cb2-9bbc-9c176ae35b88'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.8 (read: 39)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Leyendo metadata localmente desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.8
[07/Jan/2026 23:37:20] "GET /api/tracks/ HTTP/1.1" 200 610
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 4]Sending heartbeat on term 82
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 3 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 158 -> 159
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=10, last_op_term=81, task_id=c59a03b7-2d45-4968-abd3-89c77e02cb22
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 5]Sending heartbeat on term 83
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 3 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 160 -> 161
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=10, last_op_term=81, task_id=c59a03b7-2d45-4968-abd3-89c77e02cb22
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
[07/Jan/2026 23:37:24] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 1 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 0
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [0:1] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 0-1
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 1/1
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 1 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 1 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:24] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 200 43962
[07/Jan/2026 23:37:24] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=0&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 0
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [0:10] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 0-1
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:24] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=0&chunk_count=10&include_metadata=false HTTP/1.1" 200 436995
[07/Jan/2026 23:37:24] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 10
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [10:20] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 10-19
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:24] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 20
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [20:30] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 20-29
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=30&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 30
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [30:40] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 30-39
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=30&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 40
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [40:50] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 40-49
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 50
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [50:60] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 50-59
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=60&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 60
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [60:70] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 60-69
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=60&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=70&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 70
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [70:80] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 70-79
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=70&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=80&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 80
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [80:90] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 80-89
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=80&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=90&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 90
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [90:100] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 90-99
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=90&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=100&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 100
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [100:110] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 100-109
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=100&chunk_count=10&include_metadata=false HTTP/1.1" 200 436997
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=110&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 110
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [110:120] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 110-119
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=110&chunk_count=10&include_metadata=false HTTP/1.1" 200 436997
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=120&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 120
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [120:130] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 120-129
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=120&chunk_count=10&include_metadata=false HTTP/1.1" 200 436997
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=130&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 130
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [130:140] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 130-139
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=130&chunk_count=10&include_metadata=false HTTP/1.1" 200 436997
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=140&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 140
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [140:150] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 140-149
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=140&chunk_count=10&include_metadata=false HTTP/1.1" 200 436997
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=150&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 150
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [150:160] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 150-159
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=150&chunk_count=10&include_metadata=false HTTP/1.1" 200 436997
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=160&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 160
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [160:170] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 160-169
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=160&chunk_count=10&include_metadata=false HTTP/1.1" 200 436997
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=170&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 170
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [170:180] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 170-179
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=170&chunk_count=10&include_metadata=false HTTP/1.1" 200 436997
[07/Jan/2026 23:37:25] "OPTIONS /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=180&chunk_count=9&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 9 chunks del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde chunk 180
INFO:root:[READ CHUNKS] Delegando lectura de 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 chunks [180:189] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6, chunks 180-188
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 9/9
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 9 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 9 chunks obtenidos del archivo 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 desde nodo 10.0.1.8
[07/Jan/2026 23:37:25] "GET /api/streamer/?audio_id=3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6&chunk_index=180&chunk_count=9&include_metadata=false HTTP/1.1" 200 375381
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 6]Sending heartbeat on term 84
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 3 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 162 -> 163
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=10, last_op_term=81, task_id=c59a03b7-2d45-4968-abd3-89c77e02cb22
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 7]Sending heartbeat on term 85
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 3 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 164 -> 165
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=10, last_op_term=81, task_id=c59a03b7-2d45-4968-abd3-89c77e02cb22
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
[07/Jan/2026 23:37:30] "OPTIONS /api/tracks/ HTTP/1.1" 200 0
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 8]Sending heartbeat on term 86
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 3 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 166 -> 167
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=10, last_op_term=81, task_id=c59a03b7-2d45-4968-abd3-89c77e02cb22
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'id': '2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2', 'user_id': 'a7220bb9-aafc-4cb2-9bbc-9c176ae35b88'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.8 (read: 60)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Leyendo metadata localmente desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.8
INFO:root:[MANAGE FILE] Iniciando operación 'create' para archivo de track 'cama de rosas' con nombre combinación de ID + Username: 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2
INFO:root:[MANAGE FILE] === INICIO _create_file 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 ===
INFO:root:[MANAGE FILE] Nodos en global_index: ['10.0.1.7', '10.0.1.8']
INFO:root:[MANAGE FILE] Versiones iniciales write: {'10.0.1.7': 6, '10.0.1.8': 9}
INFO:root:[MANAGE FILE] --- Rango 0 (0-65) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.8'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.8        | Base:   9 | Times selected:  0 | Adjusted:   9
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.8']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.8']
INFO:LeaderManager:  Already_selected actual: {}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.8']
INFO:root:[MANAGE FILE] --- Rango 1 (65-130) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.8'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {'10.0.1.8': 1}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.8        | Base:   9 | Times selected:  1 | Adjusted:  10
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.8']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.8']
INFO:LeaderManager:  Already_selected actual: {'10.0.1.8': 1}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.8']
INFO:root:[MANAGE FILE] --- Rango 2 (130-195) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.8'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {'10.0.1.8': 2}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.8        | Base:   9 | Times selected:  2 | Adjusted:  11
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.8']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.8']
INFO:LeaderManager:  Already_selected actual: {'10.0.1.8': 2}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.8']
INFO:root:[MANAGE FILE] Distribución final: {'0-65': ['10.0.1.8'], '65-130': ['10.0.1.8'], '130-195': ['10.0.1.8']}
INFO:root:[MANAGE FILE] Contador de selecciones: {'10.0.1.8': 3}
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 con el range_id: 65-130
INFO:root:[MANAGE FILE] Rango 65-130 escrito en nodo 10.0.1.8
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 con el range_id: 130-195
INFO:root:[MANAGE FILE] Rango 130-195 escrito en nodo 10.0.1.8
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 con el range_id: 0-65
INFO:root:[MANAGE FILE] Rango 0-65 escrito en nodo 10.0.1.8
INFO:root:[MANAGE FILE] Índice actualizado para 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 (v169)
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.8'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: e75ddf11-573c-44a4-afa4-091ae8ef3a44, term: 86
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' está creando una nueva canción con título 'cama de rosas'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' creó nueva canción 'cama de rosas'
INFO:DB_Manager:[DB PREPARE] Usuario 'yesi' preparó creación de canción 'cama de rosas' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido' (task_id: e75ddf11-573c-44a4-afa4-091ae8ef3a44)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.8, Total: 1
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: e75ddf11-573c-44a4-afa4-091ae8ef3a44, node_id: 10.0.1.8
INFO:DB_Manager:[DB COMMIT] Usuario 'yesi' creó canción 'cama de rosas' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:DB_Manager:[DB COMMIT] Task e75ddf11-573c-44a4-afa4-091ae8ef3a44 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 11
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'yesi' creó canción 'cama de rosas' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido' (task_id: e75ddf11-573c-44a4-afa4-091ae8ef3a44)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.8, Total: 1
[07/Jan/2026 23:37:32] "POST /api/tracks/ HTTP/1.1" 201 423
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'user_id': 'a7220bb9-aafc-4cb2-9bbc-9c176ae35b88'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.8 (read: 61)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Leyendo metadata localmente desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.8
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'id__in': ['372af10f-a70f-44e8-ad3d-4d44a21c01c1'], 'user_id': 'a7220bb9-aafc-4cb2-9bbc-9c176ae35b88'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.8 (read: 62)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Leyendo metadata localmente desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.8
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'id': 'b67ce0e1-aa2e-4160-bbf3-1bdc9d150cdf', 'user_id': 'a7220bb9-aafc-4cb2-9bbc-9c176ae35b88'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.8 (read: 63)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Leyendo metadata localmente desde nodo DB 10.0.1.8
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.8
[07/Jan/2026 23:37:32] "GET /api/tracks/ HTTP/1.1" 200 875
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 9]Sending heartbeat on term 87
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 4 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 169 -> 170
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=11, last_op_term=86, task_id=e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 10]Sending heartbeat on term 88
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 4 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 171 -> 172
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=11, last_op_term=86, task_id=e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 11]Sending heartbeat on term 89
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 4 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 173 -> 174
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=11, last_op_term=86, task_id=e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 12]Sending heartbeat on term 90
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 4 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 175 -> 176
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=11, last_op_term=86, task_id=e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 13]Sending heartbeat on term 91
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 4 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 177 -> 178
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=11, last_op_term=86, task_id=e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 14]Sending heartbeat on term 92
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 4 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 179 -> 180
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=11, last_op_term=86, task_id=e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 15]Sending heartbeat on term 93
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 4 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 181 -> 182
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=11, last_op_term=86, task_id=e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 16]Sending heartbeat on term 94
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 4 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 1 (nodos muertos: [])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 183 -> 184
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=11, last_op_term=86, task_id=e75ddf11-573c-44a4-afa4-091ae8ef3a44
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:Monitoring loop finalizado.
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 con el range_id: 0-23
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 con el range_id: 23-45
INFO:LeaderManager:Thread detenido
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 con el range_id: 45-67
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_update con task_id: 146edabb-a098-4a86-a335-20a0aa42f493, term: 99
INFO:DB_Manager:[DB PREPARE] Actualizando usuario 'Andrea'
INFO:DB_Manager:[DB PREPARE] Operación UPDATE agregada al JSON con task_id: 146edabb-a098-4a86-a335-20a0aa42f493
INFO:DB_Manager:[DB PREPARE] Campo 'id' removido de data_dict (no se puede actualizar)
INFO:DB_Manager:[DB PREPARE] Campos actualizados: password, is_superuser, username, email, first_name, last_name, is_active, is_staff, is_verified, date_joined, last_login, verification_token, verification_token_expires, refresh_token_version, preferences
INFO:DB_Manager:[DB PREPARE] Preparó actualización de usuario 'Andrea' (task_id: 146edabb-a098-4a86-a335-20a0aa42f493)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 146edabb-a098-4a86-a335-20a0aa42f493, node_id: local
INFO:DB_Manager:[DB COMMIT] actualizó usuario 'Andrea'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 146edabb-a098-4a86-a335-20a0aa42f493
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 146edabb-a098-4a86-a335-20a0aa42f493
INFO:DB_Manager:[DB COMMIT] Task 146edabb-a098-4a86-a335-20a0aa42f493 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 12
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Se actualizó al usuario 'Andrea' (task_id: 146edabb-a098-4a86-a335-20a0aa42f493)
INFO:LeaderManager:Thread detenido
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/auth/login/
INFO:LeaderManager:Thread detenido
[07/Jan/2026 23:38:27] "POST /api/auth/login/ HTTP/1.1" 200 798
INFO:LeaderManager:Thread detenido
[07/Jan/2026 23:38:31] "OPTIONS /api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 200 0
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true
Not Found: /api/streamer/
WARNING:django.request:Not Found: /api/streamer/
[07/Jan/2026 23:38:32] "GET /api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 404 52
INFO:LeaderManager:Thread detenido
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true
Not Found: /api/streamer/
WARNING:django.request:Not Found: /api/streamer/
[07/Jan/2026 23:38:32] "GET /api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 404 52
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true
Not Found: /api/streamer/
WARNING:django.request:Not Found: /api/streamer/
[07/Jan/2026 23:38:33] "GET /api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 404 52
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true
Not Found: /api/streamer/
WARNING:django.request:Not Found: /api/streamer/
[07/Jan/2026 23:38:35] "GET /api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 404 52
INFO:LeaderManager:Thread detenido
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true
Not Found: /api/streamer/
WARNING:django.request:Not Found: /api/streamer/
[07/Jan/2026 23:38:36] "GET /api/streamer/?audio_id=2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 404 52
INFO:LeaderManager:Thread detenido
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/auth/logout/
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_update con task_id: 3b118777-bbd5-4679-88ef-5fb460ba819a, term: 104
INFO:DB_Manager:[DB PREPARE] Actualizando usuario 'yesi'
INFO:DB_Manager:[DB PREPARE] Operación UPDATE agregada al JSON con task_id: 3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:DB_Manager:[DB PREPARE] Campo 'id' removido de data_dict (no se puede actualizar)
INFO:DB_Manager:[DB PREPARE] Campos actualizados: password, is_superuser, username, email, first_name, last_name, is_active, is_staff, is_verified, date_joined, last_login, verification_token, verification_token_expires, refresh_token_version, preferences
INFO:DB_Manager:[DB PREPARE] Preparó actualización de usuario 'yesi' (task_id: 3b118777-bbd5-4679-88ef-5fb460ba819a)
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 3b118777-bbd5-4679-88ef-5fb460ba819a, node_id: local
INFO:DB_Manager:[DB COMMIT] actualizó usuario 'yesi'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:DB_Manager:[DB COMMIT] Task 3b118777-bbd5-4679-88ef-5fb460ba819a marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 13
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Se actualizó al usuario 'yesi' (task_id: 3b118777-bbd5-4679-88ef-5fb460ba819a)
[07/Jan/2026 23:38:39] "POST /api/auth/logout/ HTTP/1.1" 200 42
INFO:LeaderManager:Thread detenido
INFO:LeaderManager:Thread detenido
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=0&chunk_count=1&include_metadata=true
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 1/1
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:38:43] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 200 43992
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/auth/login/
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:LeaderManager:Thread detenido
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=10&chunk_count=10&include_metadata=false
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:38:45] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:LeaderManager:Thread detenido
[07/Jan/2026 23:38:45] "POST /api/auth/login/ HTTP/1.1" 200 800
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/tracks/
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:38:46] "GET /api/tracks/ HTTP/1.1" 200 302
INFO:LeaderManager:Thread detenido
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=30&chunk_count=10&include_metadata=false
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:38:47] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=30&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:LeaderManager:Thread detenido
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=50&chunk_count=10&include_metadata=false
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:38:49] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:38:49] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 200 0
INFO:app.middleware:[LeaderMiddleware] Redirecting to leader at http://10.0.1.7:8000/api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=70&chunk_count=1&include_metadata=false
[07/Jan/2026 23:38:50] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=0&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 1/1
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:38:50] "GET /api/streamer/?audio_id=366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249&chunk_index=70&chunk_count=1&include_metadata=false HTTP/1.1" 200 6820
[07/Jan/2026 23:38:50] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:LeaderManager:Thread detenido
[07/Jan/2026 23:38:51] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:38:52] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=30&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:38:53] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
[07/Jan/2026 23:38:53] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:38:53] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=60&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:LeaderManager:Thread detenido
[07/Jan/2026 23:38:54] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=70&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
[07/Jan/2026 23:38:54] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=80&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:LeaderManager:Thread detenido
INFO:root:[DB SYNC ON BECOME LEADER] Iniciando sincronización de base de datos para nuevo líder '10.0.1.8'
INFO:root:[DB SYNC ON BECOME LEADER] Nuevo líder detectado como nodo DB, se deja la sincronización al LeaderManager
INFO:LeaderManager:Iniciando thread de monitoreo del LeaderManager
INFO:LeaderManager:Monitoring loop iniciado.
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 17]Sending heartbeat on term 111
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 216 -> 217
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Nodo DB 10.0.1.7 removido de db_nodes
WARNING:root:[DETECT STATES] Nodo 10.0.1.7 detectado como DEAD
INFO:root:[DETECT STATES] Total de nodos muertos detectados: 1
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 1 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 18]Sending heartbeat on term 112
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 218 -> 219
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 19]Sending heartbeat on term 113
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 220 -> 221
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 20]Sending heartbeat on term 114
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 222 -> 223
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 21]Sending heartbeat on term 115
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 224 -> 225
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 22]Sending heartbeat on term 116
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 226 -> 227
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 23]Sending heartbeat on term 117
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 228 -> 229
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 24]Sending heartbeat on term 118
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 230 -> 231
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 25]Sending heartbeat on term 119
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 232 -> 233
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 26]Sending heartbeat on term 120
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 234 -> 235
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
[07/Jan/2026 23:39:25] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=80&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 desde chunk 80
INFO:root:[READ CHUNKS] Delegando lectura de 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 chunks [80:90] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00, chunks 80-89
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 desde nodo 10.0.1.8
[07/Jan/2026 23:39:25] "GET /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=80&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:39:25] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=90&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 desde chunk 90
INFO:root:[READ CHUNKS] Delegando lectura de 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 chunks [90:100] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00, chunks 90-99
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 desde nodo 10.0.1.8
[07/Jan/2026 23:39:25] "GET /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=90&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
[07/Jan/2026 23:39:25] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=100&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 desde chunk 100
INFO:root:[READ CHUNKS] Delegando lectura de 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 chunks [100:110] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00, chunks 100-109
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 10/10
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 desde nodo 10.0.1.8
[07/Jan/2026 23:39:25] "GET /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=100&chunk_count=10&include_metadata=false HTTP/1.1" 200 436997
[07/Jan/2026 23:39:25] "OPTIONS /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=110&chunk_count=9&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 9 chunks del archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 desde chunk 110
INFO:root:[READ CHUNKS] Delegando lectura de 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 chunks [110:119] al nodo 10.0.1.8
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.8
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00, chunks 110-118
INFO:root:[STORAGE DELEGATED] [10.0.1.8] Chunks locales: 9/9
INFO:root:[STORAGE DELEGATED] Todos los chunks disponibles localmente
INFO:root:[READ DELEGATED] Lectura delegada local completada: 9 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 9 chunks obtenidos del archivo 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 desde nodo 10.0.1.8
[07/Jan/2026 23:39:25] "GET /api/streamer/?audio_id=4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00&chunk_index=110&chunk_count=9&include_metadata=false HTTP/1.1" 200 351709
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 27]Sending heartbeat on term 121
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 236 -> 237
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 28]Sending heartbeat on term 122
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 238 -> 239
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 29]Sending heartbeat on term 123
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 240 -> 241
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 30]Sending heartbeat on term 124
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 242 -> 243
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 31]Sending heartbeat on term 125
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 244 -> 245
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 32]Sending heartbeat on term 126
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 246 -> 247
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 33]Sending heartbeat on term 127
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 248 -> 249
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 34]Sending heartbeat on term 128
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 250 -> 251
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 35]Sending heartbeat on term 129
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 252 -> 253
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 36]Sending heartbeat on term 130
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 254 -> 255
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 37]Sending heartbeat on term 131
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 256 -> 257
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 38]Sending heartbeat on term 132
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 258 -> 259
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 39]Sending heartbeat on term 133
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 260 -> 261
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 40]Sending heartbeat on term 134
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 262 -> 263
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 41]Sending heartbeat on term 135
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 264 -> 265
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 42]Sending heartbeat on term 136
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 266 -> 267
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 43]Sending heartbeat on term 137
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 268 -> 269
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 44]Sending heartbeat on term 138
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 270 -> 271
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 45]Sending heartbeat on term 139
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 272 -> 273
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 46]Sending heartbeat on term 140
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 274 -> 275
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 47]Sending heartbeat on term 141
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 276 -> 277
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 48]Sending heartbeat on term 142
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 278 -> 279
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 49]Sending heartbeat on term 143
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 280 -> 281
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 50]Sending heartbeat on term 144
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 282 -> 283
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 51]Sending heartbeat on term 145
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 284 -> 285
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 52]Sending heartbeat on term 146
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 286 -> 287
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.8 MONITORING LOOP 53]Sending heartbeat on term 147
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.8'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.8
INFO:root:[UPDATE INDEX] Nodo 10.0.1.8 procesado: 5 archivos
INFO:root:[UPDATE INDEX] Nodos vivos no indexados: set(), Nodos indexados pero muertos: {'10.0.1.7'}
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 0-24: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 24-48: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 366133e55576f95f7834f968b4f9b8c16c8304f0e9a3a11e5d42928fc0692249 rango 48-71: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 0-40: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 40-80: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 4ccc4349e47f02e4b9dc51112d183e14fa6fb5d41fc4225a5fcbe80aeb2d0a00 rango 80-119: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 0-23: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 23-45: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard c76c0945c84919c03b2c4a12572b19dad7bca2d2133866e11964eb9a872bebc5 rango 45-67: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 0-63: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 63-126: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 3bcedfe08ee05da4b36191b4d1d5ebe3558fdda236cb018ed2f843b07d705ef6 rango 126-189: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 0-65: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 65-130: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Shard 2fd61e9ea022d15631d3117b13c0db3d44d97b5535c2472d4f0bb47d70d8cbc2 rango 130-195: 1/3 réplicas activas. Total en índice: 2 (nodos muertos: ['10.0.1.7'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
WARNING:root:[RESTORE REPLICATION] Reduciendo k de 3 a 1 (solo 1 nodos activos)
INFO:root:[RESTORE REPLICATION] Factor de replicación ya está satisfecho
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 288 -> 289
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.8
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.8, 10.0.1.7
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.8'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.8: db_version=13, last_op_term=104, task_id=3b118777-bbd5-4679-88ef-5fb460ba819a
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
