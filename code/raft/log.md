s for 'app':
  app/migrations/0005_alter_user_email_alter_user_id.py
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
  Applying app.0005_alter_user_email_alter_user_id... OK
  Applying sessions.0001_initial... OK
INFO:raft:Inicializando nodo 10.0.1.18 en 10.0.1.18:5000
INFO:LeaderManager:LeaderManager inicializado
[Node 10.0.1.18] Inicializando servidor Raft en 10.0.1.18:5000
[Node 10.0.1.18] Servidor iniciado en 10.0.1.18:5000
INFO:raft:Nodo Raft y LeaderManager iniciados correctamente.
Watching for file changes with StatReloader
INFO:django.utils.autoreload:Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
INFO:raft:Inicializando nodo 10.0.1.18 en 10.0.1.18:5000
INFO:raft:Nodo Raft y LeaderManager iniciados correctamente.
December 28, 2025 - 21:40:20
Django version 5.2.9, using settings 'backend.settings'
Starting development server at http://0.0.0.0:8000/
Quit the server with CONTROL-C.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/5.2/howto/deployment/
INFO:root:[DB SYNC ON BECOME LEADER] Iniciando sincronización de base de datos para nuevo líder '10.0.1.18'
INFO:root:[DB SYNC ON BECOME LEADER] Primer nodo DB detectado, inicializando estructuras
INFO:root:[DB SYNC ON BECOME LEADER] Nodo líder inicializado como primer nodo de base de datos
INFO:LeaderManager:Iniciando thread de monitoreo del LeaderManager
INFO:LeaderManager:Monitoring loop iniciado.
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 0]Sending heartbeat on term 3
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 1 -> 2
INFO:root:[UPDATE INDEX] Resumen: 1 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18
INFO:root:[DETECT STATES] Primera detección: marcando todos los nodos activos como ALIVE
INFO:root:[DETECT STATES] Detección inicial completada: 1 nodos marcados como ALIVE
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 1 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 1]Sending heartbeat on term 4
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.19', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Creada entrada en node_versions para nodo 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 3 -> 4
INFO:root:[UPDATE INDEX] Resumen: 2 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.18
INFO:root:[DETECT STATES] Nodos nuevos o revividos detectados: 10.0.1.19
INFO:root:[DETECT STATES] Nodo 10.0.1.19 marcado como NEW
INFO:root:[DETECT STATES] Detección completada: 1 nodos ALIVE, 1 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[NEW NODE] Procesando nodo NEW: 10.0.1.19
INFO:root:[NEW NODE] Restaurando factor de replicación para nodo 10.0.1.19
INFO:root:[PROCESS NODE] Iniciando procesamiento de nodo NEW: 10.0.1.19
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
INFO:root:[RESTORE REPLICATION] No hay archivos que restaurar
INFO:root:[NEW NODE] Nodos vivos detectados: {'10.0.1.19', '10.0.1.18'}
INFO:root:[NEW NODE] No se realiza balanceo: solo hay 2 nodos vivos (se requieren más de 3)
INFO:root:[NEW NODE] Nodo NEW 10.0.1.19 procesado y marcado como ALIVE
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.19', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): [] (total: 0)
INFO:root:[MANAGE DB NODES] Faltan 2 nodos DB. Candidatos: ['10.0.1.19']
INFO:root:[MANAGE DB NODES] Nodos seleccionados para promoción: ['10.0.1.19']
INFO:root:[MANAGE DB NODES] Promoviendo nodo 10.0.1.19 a nodo DB...
INFO:root:[MANAGE DB NODES] Sincronizando 10.0.1.19 desde 10.0.1.18 (db_version: 0)
INFO:root:[MANAGE DB NODES] JSON obtenido de 10.0.1.18, tamaño del log: 0
INFO:root:[MANAGE DB NODES] Restaurando JSON remotamente en 10.0.1.19
INFO:root:[MANAGE DB NODES] JSON restaurado en 10.0.1.19, ejecutando operaciones pending...
INFO:root:[MANAGE DB NODES] Operaciones pending ejecutadas en 10.0.1.19
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19 sincronizado exitosamente con db_version=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19 promovido a nodo de base de datos
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 2]Sending heartbeat on term 5
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.19', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 5 -> 6
INFO:root:[UPDATE INDEX] Resumen: 2 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 2 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.19', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19'] (total: 1)
INFO:root:[MANAGE DB NODES] Faltan 1 nodos DB. Candidatos: []
WARNING:root:[MANAGE DB NODES] No hay candidatos disponibles para promoción
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 3]Sending heartbeat on term 6
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Creada entrada en node_versions para nodo 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 7 -> 8
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.19, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] Nodos nuevos o revividos detectados: 10.0.1.20
INFO:root:[DETECT STATES] Nodo 10.0.1.20 marcado como NEW
INFO:root:[DETECT STATES] Detección completada: 2 nodos ALIVE, 1 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[NEW NODE] Procesando nodo NEW: 10.0.1.20
INFO:root:[NEW NODE] Restaurando factor de replicación para nodo 10.0.1.20
INFO:root:[PROCESS NODE] Iniciando procesamiento de nodo NEW: 10.0.1.20
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
INFO:root:[RESTORE REPLICATION] No hay archivos que restaurar
INFO:root:[NEW NODE] Nodos vivos detectados: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[NEW NODE] No se realiza balanceo: solo hay 3 nodos vivos (se requieren más de 3)
INFO:root:[NEW NODE] Nodo NEW 10.0.1.20 procesado y marcado como ALIVE
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19'] (total: 1)
INFO:root:[MANAGE DB NODES] Faltan 1 nodos DB. Candidatos: ['10.0.1.20']
INFO:root:[MANAGE DB NODES] Nodos seleccionados para promoción: ['10.0.1.20']
INFO:root:[MANAGE DB NODES] Promoviendo nodo 10.0.1.20 a nodo DB...
INFO:root:[MANAGE DB NODES] Sincronizando 10.0.1.20 desde 10.0.1.19 (db_version: 0)
INFO:root:[MANAGE DB NODES] JSON obtenido de 10.0.1.19, tamaño del log: 0
INFO:root:[MANAGE DB NODES] Restaurando JSON remotamente en 10.0.1.20
INFO:root:[MANAGE DB NODES] JSON restaurado en 10.0.1.20, ejecutando operaciones pending...
INFO:root:[MANAGE DB NODES] Operaciones pending ejecutadas en 10.0.1.20
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20 sincronizado exitosamente con db_version=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20 promovido a nodo de base de datos
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 4]Sending heartbeat on term 7
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 9 -> 10
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.19, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.19, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 5]Sending heartbeat on term 8
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.19', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Creada entrada en node_versions para nodo 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 11 -> 12
INFO:root:[UPDATE INDEX] Resumen: 4 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.19, 10.0.1.21, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.19, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] Nodos nuevos o revividos detectados: 10.0.1.21
INFO:root:[DETECT STATES] Nodo 10.0.1.21 marcado como NEW
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 1 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[NEW NODE] Procesando nodo NEW: 10.0.1.21
INFO:root:[NEW NODE] Restaurando factor de replicación para nodo 10.0.1.21
INFO:root:[PROCESS NODE] Iniciando procesamiento de nodo NEW: 10.0.1.21
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
INFO:root:[RESTORE REPLICATION] No hay archivos que restaurar
INFO:root:[NEW NODE] Nodos vivos detectados: {'10.0.1.19', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[NEW NODE] Iniciando balanceo de shards para nodo 10.0.1.21
INFO:root:[BALANCE SHARDS] Iniciando algoritmo mejorado de balanceo para nodo: 10.0.1.21
INFO:root:[BALANCE SHARDS] Nodos vivos detectados: {'10.0.1.19', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[BALANCE SHARDS] Inicializado nodo 10.0.1.21 en simulación (0 chunks)
INFO:root:[BALANCE SHARDS] Estado actual - Target: 10.0.1.21 (0), Máximo: 10.0.1.19 (0), 2do Máximo: 10.0.1.21 (0)
INFO:root:[BALANCE SHARDS] No hay shards candidatos para mover desde 10.0.1.19. Reintentando con 10.0.1.21
INFO:root:[BALANCE SHARDS] No hay shards candidatos para mover desde 10.0.1.21. Terminando.
INFO:root:[BALANCE SHARDS] No se generaron tareas de balanceo
INFO:root:[NEW NODE] Balanceo completado para nodo 10.0.1.21
INFO:root:[NEW NODE] Nodo NEW 10.0.1.21 procesado y marcado como ALIVE
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.19', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 6]Sending heartbeat on term 9
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.19', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 13 -> 14
INFO:root:[UPDATE INDEX] Resumen: 4 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.19, 10.0.1.21, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.19, 10.0.1.21, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 4 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.19', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 7]Sending heartbeat on term 10
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.19', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 15 -> 16
INFO:root:[UPDATE INDEX] Resumen: 4 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.19, 10.0.1.21, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.19, 10.0.1.21, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 4 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.19', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 8]Sending heartbeat on term 11
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.19', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 17 -> 18
INFO:root:[UPDATE INDEX] Resumen: 4 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.19, 10.0.1.21, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.19, 10.0.1.21, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 4 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.19', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 9]Sending heartbeat on term 12
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Creada entrada en node_versions para nodo 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 19 -> 20
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.19, 10.0.1.21, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] Nodos nuevos o revividos detectados: 10.0.1.22
INFO:root:[DETECT STATES] Nodo 10.0.1.22 marcado como NEW
INFO:root:[DETECT STATES] Detección completada: 4 nodos ALIVE, 1 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[NEW NODE] Procesando nodo NEW: 10.0.1.22
INFO:root:[NEW NODE] Restaurando factor de replicación para nodo 10.0.1.22
INFO:root:[PROCESS NODE] Iniciando procesamiento de nodo NEW: 10.0.1.22
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
INFO:root:[RESTORE REPLICATION] No hay archivos que restaurar
INFO:root:[NEW NODE] Nodos vivos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[NEW NODE] Iniciando balanceo de shards para nodo 10.0.1.22
INFO:root:[BALANCE SHARDS] Iniciando algoritmo mejorado de balanceo para nodo: 10.0.1.22
INFO:root:[BALANCE SHARDS] Nodos vivos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[BALANCE SHARDS] Inicializado nodo 10.0.1.22 en simulación (0 chunks)
INFO:root:[BALANCE SHARDS] Estado actual - Target: 10.0.1.22 (0), Máximo: 10.0.1.18 (0), 2do Máximo: 10.0.1.21 (0)
INFO:root:[BALANCE SHARDS] No hay shards candidatos para mover desde 10.0.1.18. Reintentando con 10.0.1.21
INFO:root:[BALANCE SHARDS] No hay shards candidatos para mover desde 10.0.1.21. Terminando.
INFO:root:[BALANCE SHARDS] No se generaron tareas de balanceo
INFO:root:[NEW NODE] Balanceo completado para nodo 10.0.1.22
INFO:root:[NEW NODE] Nodo NEW 10.0.1.22 procesado y marcado como ALIVE
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 10]Sending heartbeat on term 13
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 21 -> 22
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 11]Sending heartbeat on term 14
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 23 -> 24
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 12]Sending heartbeat on term 15
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 25 -> 26
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 13]Sending heartbeat on term 16
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 27 -> 28
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 14]Sending heartbeat on term 17
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 29 -> 30
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 15]Sending heartbeat on term 18
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 31 -> 32
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 16]Sending heartbeat on term 19
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 33 -> 34
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=0, last_op_term=0, task_id=0
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:app.views:[REGISTER] Datos validados: a
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 42655527-0d93-4f0a-adb5-df1d26fd0d96, term: 19
INFO:DB_Manager:[DB PREPARE] Creando nuevo usuario 'a'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:DB_Manager:[DB PREPARE] Se creó nuevo usuario 'a'
INFO:DB_Manager:[DB PREPARE] Preparó creación de usuario 'a' (task_id: 42655527-0d93-4f0a-adb5-df1d26fd0d96)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 42655527-0d93-4f0a-adb5-df1d26fd0d96, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] creó usuario 'a'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:DB_Manager:[DB COMMIT] Task 42655527-0d93-4f0a-adb5-df1d26fd0d96 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 1
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Se creó al usuario 'a' (task_id: 42655527-0d93-4f0a-adb5-df1d26fd0d96)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:41:02] "POST /api/auth/register/ HTTP/1.1" 201 863
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 0), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:41:02] "GET /api/tracks/ HTTP/1.1" 200 2
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 17]Sending heartbeat on term 20
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 35 -> 36
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 18]Sending heartbeat on term 21
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 37 -> 38
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 1), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 1), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
[28/Dec/2025 21:41:06] "GET /api/artists/ HTTP/1.1" 200 2
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:41:06] "GET /api/albums/ HTTP/1.1" 200 2
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 19]Sending heartbeat on term 22
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 39 -> 40
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 20]Sending heartbeat on term 23
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 41 -> 42
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 21]Sending heartbeat on term 24
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 43 -> 44
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 22]Sending heartbeat on term 25
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 45 -> 46
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 23]Sending heartbeat on term 26
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 47 -> 48
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 24]Sending heartbeat on term 27
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 49 -> 50
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=1, last_op_term=19, task_id=42655527-0d93-4f0a-adb5-df1d26fd0d96
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 3954bb68-511d-432a-a625-1a9cfca44794, term: 27
INFO:DB_Manager:[DB PREPARE] Usuario 'a' está creando un nuevo artista con nombre 'Ada Max'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 3954bb68-511d-432a-a625-1a9cfca44794
INFO:DB_Manager:[DB PREPARE] Usuario 'a' creó nuevo artista 'Ada Max'
INFO:DB_Manager:[DB PREPARE] Usuario 'a' preparó creación de artista 'Ada Max' (task_id: 3954bb68-511d-432a-a625-1a9cfca44794)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 3954bb68-511d-432a-a625-1a9cfca44794, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'a' creó artista 'Ada Max'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 3954bb68-511d-432a-a625-1a9cfca44794
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 3954bb68-511d-432a-a625-1a9cfca44794
INFO:DB_Manager:[DB COMMIT] Task 3954bb68-511d-432a-a625-1a9cfca44794 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 2
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'a' creó artista 'Ada Max' (task_id: 3954bb68-511d-432a-a625-1a9cfca44794)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:41:20] "POST /api/artists/ HTTP/1.1" 201 148
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 2c1769bf-2c82-4511-90c4-bc38fa2075e7, term: 27
INFO:DB_Manager:[DB PREPARE] Usuario 'a' está creando un nuevo álbum 'BARBIE' del autor 'Ada Max'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 2c1769bf-2c82-4511-90c4-bc38fa2075e7
INFO:DB_Manager:[DB PREPARE] Usuario 'a' creó nuevo álbum 'BARBIE' del autor 'Ada Max'
INFO:DB_Manager:[DB PREPARE] Usuario 'a' preparó creación de álbum 'BARBIE' del autor 'Ada Max' (task_id: 2c1769bf-2c82-4511-90c4-bc38fa2075e7)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 2c1769bf-2c82-4511-90c4-bc38fa2075e7, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'a' creó álbum 'BARBIE' del autor 'Ada Max'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 2c1769bf-2c82-4511-90c4-bc38fa2075e7
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 2c1769bf-2c82-4511-90c4-bc38fa2075e7
INFO:DB_Manager:[DB COMMIT] Task 2c1769bf-2c82-4511-90c4-bc38fa2075e7 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 3
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'a' creó álbum 'BARBIE' del autor 'Ada Max' (task_id: 2c1769bf-2c82-4511-90c4-bc38fa2075e7)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:41:21] "POST /api/albums/ HTTP/1.1" 201 215
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 25]Sending heartbeat on term 28
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 0 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 51 -> 52
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'id': 'def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9', 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 3), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[MANAGE FILE] Iniciando operación 'create' para archivo de track 'Choose Your Fighter' con nombre combinación de ID + Username: def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9
INFO:root:[MANAGE FILE] === INICIO _create_file def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 ===
INFO:root:[MANAGE FILE] Nodos en global_index: ['10.0.1.18', '10.0.1.19', '10.0.1.20', '10.0.1.21', '10.0.1.22']
INFO:root:[MANAGE FILE] Versiones iniciales write: {'10.0.1.18': 0, '10.0.1.19': 0, '10.0.1.20': 0, '10.0.1.21': 0, '10.0.1.22': 0}
INFO:root:[MANAGE FILE] --- Rango 0 (0-24) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.18       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:    Node: 10.0.1.21       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:    Node: 10.0.1.20       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:    Node: 10.0.1.22       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:    Node: 10.0.1.19       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.18', '10.0.1.19', '10.0.1.20', '10.0.1.21', '10.0.1.22']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.18', '10.0.1.19', '10.0.1.20']
INFO:LeaderManager:  Already_selected actual: {}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.18', '10.0.1.19', '10.0.1.20']
INFO:root:[MANAGE FILE] --- Rango 1 (24-48) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {'10.0.1.18': 1, '10.0.1.19': 1, '10.0.1.20': 1}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.21       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:    Node: 10.0.1.22       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:    Node: 10.0.1.18       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:    Node: 10.0.1.20       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:    Node: 10.0.1.19       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.21', '10.0.1.22', '10.0.1.18', '10.0.1.19', '10.0.1.20']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.21', '10.0.1.22', '10.0.1.18']
INFO:LeaderManager:  Already_selected actual: {'10.0.1.18': 1, '10.0.1.19': 1, '10.0.1.20': 1}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.21', '10.0.1.22', '10.0.1.18']
INFO:root:[MANAGE FILE] --- Rango 2 (48-71) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {'10.0.1.18': 2, '10.0.1.19': 1, '10.0.1.20': 1, '10.0.1.21': 1, '10.0.1.22': 1}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.21       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:    Node: 10.0.1.20       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:    Node: 10.0.1.22       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:    Node: 10.0.1.19       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:    Node: 10.0.1.18       | Base:   0 | Times selected:  2 | Adjusted:   2
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.19', '10.0.1.20', '10.0.1.21', '10.0.1.22', '10.0.1.18']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.19', '10.0.1.20', '10.0.1.21']
INFO:LeaderManager:  Already_selected actual: {'10.0.1.18': 2, '10.0.1.19': 1, '10.0.1.20': 1, '10.0.1.21': 1, '10.0.1.22': 1}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.19', '10.0.1.20', '10.0.1.21']
INFO:root:[MANAGE FILE] Distribución final: {'0-24': ['10.0.1.18', '10.0.1.19', '10.0.1.20'], '24-48': ['10.0.1.21', '10.0.1.22', '10.0.1.18'], '48-71': ['10.0.1.19', '10.0.1.20', '10.0.1.21']}
INFO:root:[MANAGE FILE] Contador de selecciones: {'10.0.1.18': 2, '10.0.1.19': 2, '10.0.1.20': 2, '10.0.1.21': 2, '10.0.1.22': 1}
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 con el range_id: 0-24
INFO:root:[MANAGE FILE] Rango 0-24 escrito en nodo 10.0.1.18
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[MANAGE FILE] Rango 24-48 escrito en nodo 10.0.1.21
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 con el range_id: 24-48
INFO:root:[MANAGE FILE] Rango 24-48 escrito en nodo 10.0.1.18
INFO:root:[MANAGE FILE] Rango 24-48 escrito en nodo 10.0.1.22
INFO:root:[MANAGE FILE] Rango 0-24 escrito en nodo 10.0.1.19
INFO:root:[MANAGE FILE] Rango 48-71 escrito en nodo 10.0.1.19
INFO:root:[MANAGE FILE] Rango 0-24 escrito en nodo 10.0.1.20
INFO:root:[MANAGE FILE] Rango 48-71 escrito en nodo 10.0.1.21
INFO:root:[MANAGE FILE] Rango 48-71 escrito en nodo 10.0.1.20
INFO:root:[MANAGE FILE] Índice actualizado para def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 (v53)
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=3, last_op_term=27, task_id=2c1769bf-2c82-4511-90c4-bc38fa2075e7
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=3, last_op_term=27, task_id=2c1769bf-2c82-4511-90c4-bc38fa2075e7
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=3, last_op_term=27, task_id=2c1769bf-2c82-4511-90c4-bc38fa2075e7
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 584658f2-cabd-42bf-928b-4c89e6f96b5d, term: 28
INFO:DB_Manager:[DB PREPARE] Usuario 'a' está creando una nueva canción con título 'Choose Your Fighter'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:DB_Manager:[DB PREPARE] Usuario 'a' creó nueva canción 'Choose Your Fighter'
INFO:DB_Manager:[DB PREPARE] Canción 'Choose Your Fighter' asociada con artista(s): Ada Max
INFO:DB_Manager:[DB PREPARE] Usuario 'a' preparó creación de canción 'Choose Your Fighter' con artista(s) 'Ada Max' y álbum 'BARBIE' (task_id: 584658f2-cabd-42bf-928b-4c89e6f96b5d)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 584658f2-cabd-42bf-928b-4c89e6f96b5d, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'a' creó canción 'Choose Your Fighter' con artista(s) 'Ada Max' y álbum 'BARBIE'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:DB_Manager:[DB COMMIT] Task 584658f2-cabd-42bf-928b-4c89e6f96b5d marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 4
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'a' creó canción 'Choose Your Fighter' con artista(s) 'Ada Max' y álbum 'BARBIE' (task_id: 584658f2-cabd-42bf-928b-4c89e6f96b5d)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:41:22] "POST /api/tracks/ HTTP/1.1" 201 573
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 4), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'id__in': ['f8aafe3f-6717-4f4f-a1f3-8d27cc08f0fe'], 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 5), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'id': '8cf3981a-c2d1-46d4-bd9d-0d1a7179062a', 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 6), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:41:22] "GET /api/tracks/ HTTP/1.1" 200 357
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 26]Sending heartbeat on term 29
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 54 -> 55
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 27]Sending heartbeat on term 30
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 56 -> 57
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 28]Sending heartbeat on term 31
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 58 -> 59
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 29]Sending heartbeat on term 32
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 60 -> 61
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 30]Sending heartbeat on term 33
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 62 -> 63
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 7), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 7), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:41:33] "GET /api/artists/ HTTP/1.1" 200 110
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:41:33] "GET /api/albums/ HTTP/1.1" 200 177
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 31]Sending heartbeat on term 34
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 64 -> 65
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=4, last_op_term=28, task_id=584658f2-cabd-42bf-928b-4c89e6f96b5d
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: ec48e4bc-dd33-4821-b3d2-2b4400c2c74e, term: 34
INFO:DB_Manager:[DB PREPARE] Usuario 'a' está creando un nuevo álbum 'ART' del autor 'Autor desconocido'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: ec48e4bc-dd33-4821-b3d2-2b4400c2c74e
INFO:DB_Manager:[DB PREPARE] Usuario 'a' creó nuevo álbum 'ART' del autor 'Autor desconocido'
INFO:DB_Manager:[DB PREPARE] Usuario 'a' preparó creación de álbum 'ART' del autor 'Autor desconocido' (task_id: ec48e4bc-dd33-4821-b3d2-2b4400c2c74e)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: ec48e4bc-dd33-4821-b3d2-2b4400c2c74e, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'a' creó álbum 'ART' del autor 'Autor desconocido'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id ec48e4bc-dd33-4821-b3d2-2b4400c2c74e
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id ec48e4bc-dd33-4821-b3d2-2b4400c2c74e
INFO:DB_Manager:[DB COMMIT] Task ec48e4bc-dd33-4821-b3d2-2b4400c2c74e marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 5
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'a' creó álbum 'ART' del autor 'Autor desconocido' (task_id: ec48e4bc-dd33-4821-b3d2-2b4400c2c74e)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:41:37] "POST /api/albums/ HTTP/1.1" 201 178
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 9), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:41:37] "GET /api/albums/ HTTP/1.1" 200 316
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 32]Sending heartbeat on term 35
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 66 -> 67
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=5, last_op_term=34, task_id=ec48e4bc-dd33-4821-b3d2-2b4400c2c74e
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=5, last_op_term=34, task_id=ec48e4bc-dd33-4821-b3d2-2b4400c2c74e
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=5, last_op_term=34, task_id=ec48e4bc-dd33-4821-b3d2-2b4400c2c74e
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 33]Sending heartbeat on term 36
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 68 -> 69
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=5, last_op_term=34, task_id=ec48e4bc-dd33-4821-b3d2-2b4400c2c74e
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=5, last_op_term=34, task_id=ec48e4bc-dd33-4821-b3d2-2b4400c2c74e
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=5, last_op_term=34, task_id=ec48e4bc-dd33-4821-b3d2-2b4400c2c74e
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 34]Sending heartbeat on term 37
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'id': '851e8810-a13c-4e39-80e1-610c00a3b3af', 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 10), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 70 -> 71
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_delete con task_id: 0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc, term: 37
INFO:DB_Manager:[DB PREPARE] Usuario 'a' está eliminando álbum 'Sin nombre'
INFO:DB_Manager:[DB PREPARE] Operación DELETE agregada al JSON con task_id: 0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:DB_Manager:[DB PREPARE] Álbum encontrado para eliminar: 'ART' del autor 'Autor desconocido' del usuario 'a'
INFO:DB_Manager:[DB PREPARE] Álbum 'ART' del usuario 'a' marcado para eliminación
INFO:DB_Manager:[DB PREPARE] Usuario 'a' preparó eliminación de álbum '' del autor 'Autor desconocido' (task_id: 0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'a' eliminó álbum 'ART' del autor 'Autor desconocido'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:DB_Manager:[DB COMMIT] Task 0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 6
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'a' eliminó álbum 'ART' del autor 'Autor desconocido' (task_id: 0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:41:42] "DELETE /api/albums/851e8810-a13c-4e39-80e1-610c00a3b3af/ HTTP/1.1" 200 71
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 11), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:41:42] "GET /api/albums/ HTTP/1.1" 200 177
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 35]Sending heartbeat on term 38
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 72 -> 73
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 36]Sending heartbeat on term 39
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 74 -> 75
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 12), 10.0.1.20 (read: 0), 10.0.1.18 (read: 0)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ CHUNKS] Iniciando lectura de 1 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 0
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [0:1] al nodo 10.0.1.18
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.18
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 0-0
INFO:root:[READ DELEGATED] Lectura delegada local completada: 1 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 1 chunks obtenidos del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde nodo 10.0.1.18
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:41:48] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=0&chunk_count=1&include_metadata=true&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=0&chunk_count=1&include_metadata=true HTTP/1.1" 200 43992
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'id__in': ['f8aafe3f-6717-4f4f-a1f3-8d27cc08f0fe'], 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 13), 10.0.1.20 (read: 0), 10.0.1.18 (read: 1)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 0
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [0:10] al nodo 10.0.1.20
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.20
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.20 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 0-9
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.20
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'id': '8cf3981a-c2d1-46d4-bd9d-0d1a7179062a', 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 14), 10.0.1.20 (read: 0), 10.0.1.18 (read: 1)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ DELEGATED] Intento 1/3 exitoso: 10 chunks obtenidos de nodo 10.0.1.20
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde nodo 10.0.1.20
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:41:49] "GET /api/tracks/ HTTP/1.1" 200 357
[28/Dec/2025 21:41:49] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=0&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=0&chunk_count=10&include_metadata=false HTTP/1.1" 200 436995
[28/Dec/2025 21:41:49] "OPTIONS /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 200 0
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 10
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [10:20] al nodo 10.0.1.21
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.21
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.21 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 10-19
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.21
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.21 (intento 1/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 37]Sending heartbeat on term 40
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 76 -> 77
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ DELEGATED] Intento 2/3: delegando lectura a nodo 10.0.1.21
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.21 (intento 2/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:root:[READ DELEGATED] Intento 3/3: delegando lectura a nodo 10.0.1.21
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.21 (intento 3/3): No se pudieron obtener todos los chunks
ERROR:root:[READ DELEGATED] Error delegando lectura a nodo 10.0.1.21 después de 3 intentos
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:41:51] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=10&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 500 75
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 10
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [10:20] al nodo 10.0.1.22
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.22
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.22 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 10-19
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 1/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 38]Sending heartbeat on term 41
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 78 -> 79
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ DELEGATED] Intento 2/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 2/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:root:[READ DELEGATED] Intento 3/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 3/3): No se pudieron obtener todos los chunks
ERROR:root:[READ DELEGATED] Error delegando lectura a nodo 10.0.1.22 después de 3 intentos
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:41:53] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=10&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 500 75
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 10
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [10:20] al nodo 10.0.1.18
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.18
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 10-19
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde nodo 10.0.1.18
[28/Dec/2025 21:41:53] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=10&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=10&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 20
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [20:30] al nodo 10.0.1.20
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.20
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.20 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 20-29
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.20
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.20 (intento 1/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 39]Sending heartbeat on term 42
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 80 -> 81
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ DELEGATED] Intento 2/3: delegando lectura a nodo 10.0.1.20
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.20 (intento 2/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:root:[READ DELEGATED] Intento 3/3: delegando lectura a nodo 10.0.1.20
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.20 (intento 3/3): No se pudieron obtener todos los chunks
ERROR:root:[READ DELEGATED] Error delegando lectura a nodo 10.0.1.20 después de 3 intentos
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:41:55] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 500 75
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 20
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [20:30] al nodo 10.0.1.21
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.21
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.21 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 20-29
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.21
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.21 (intento 1/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 40]Sending heartbeat on term 43
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 82 -> 83
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ DELEGATED] Intento 2/3: delegando lectura a nodo 10.0.1.21
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.21 (intento 2/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:root:[READ DELEGATED] Intento 3/3: delegando lectura a nodo 10.0.1.21
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.21 (intento 3/3): No se pudieron obtener todos los chunks
ERROR:root:[READ DELEGATED] Error delegando lectura a nodo 10.0.1.21 después de 3 intentos
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:41:57] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=20&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 500 75
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 20
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [20:30] al nodo 10.0.1.22
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.22
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.22 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 20-29
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 1/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 41]Sending heartbeat on term 44
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 84 -> 85
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ DELEGATED] Intento 2/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 2/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:root:[READ DELEGATED] Intento 3/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 3/3): No se pudieron obtener todos los chunks
ERROR:root:[READ DELEGATED] Error delegando lectura a nodo 10.0.1.22 después de 3 intentos
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:41:59] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=20&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 500 75
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 20
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [20:30] al nodo 10.0.1.18
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.18
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 20-29
INFO:root:[READ DELEGATED] Lectura delegada local completada: 10 chunks obtenidos
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde nodo 10.0.1.18
[28/Dec/2025 21:41:59] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=20&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=20&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 30
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [30:40] al nodo 10.0.1.20
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.20
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.20 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 30-39
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.20
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.20 (intento 1/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 42]Sending heartbeat on term 45
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 86 -> 87
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ DELEGATED] Intento 2/3: delegando lectura a nodo 10.0.1.20
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.20 (intento 2/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:root:[READ DELEGATED] Intento 3/3: delegando lectura a nodo 10.0.1.20
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.20 (intento 3/3): No se pudieron obtener todos los chunks
ERROR:root:[READ DELEGATED] Error delegando lectura a nodo 10.0.1.20 después de 3 intentos
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:42:02] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=30&chunk_count=10&include_metadata=false HTTP/1.1" 500 75
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 30
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [30:40] al nodo 10.0.1.21
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.21
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.21 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 30-39
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.21
INFO:root:[READ DELEGATED] Intento 1/3 exitoso: 10 chunks obtenidos de nodo 10.0.1.21
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde nodo 10.0.1.21
[28/Dec/2025 21:42:02] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=30&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=30&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 40
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [40:50] al nodo 10.0.1.22
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.22
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.22 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 40-49
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 1/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 43]Sending heartbeat on term 46
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 88 -> 89
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[READ DELEGATED] Intento 2/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 2/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ DELEGATED] Intento 3/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 3/3): No se pudieron obtener todos los chunks
ERROR:root:[READ DELEGATED] Error delegando lectura a nodo 10.0.1.22 después de 3 intentos
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:42:04] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=40&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 500 75
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 40
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [40:50] al nodo 10.0.1.18
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.18
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 40-49
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:42:04] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=40&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 500 51
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 40
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [40:50] al nodo 10.0.1.20
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.20
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.20 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 40-49
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.20
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.20 (intento 1/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 44]Sending heartbeat on term 47
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 90 -> 91
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[READ DELEGATED] Intento 2/3: delegando lectura a nodo 10.0.1.20
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.20 (intento 2/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ DELEGATED] Intento 3/3: delegando lectura a nodo 10.0.1.20
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.20 (intento 3/3): No se pudieron obtener todos los chunks
ERROR:root:[READ DELEGATED] Error delegando lectura a nodo 10.0.1.20 después de 3 intentos
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:42:06] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 500 75
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 40
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [40:50] al nodo 10.0.1.21
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.21
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.21 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 40-49
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.21
INFO:root:[READ DELEGATED] Intento 1/3 exitoso: 10 chunks obtenidos de nodo 10.0.1.21
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde nodo 10.0.1.21
[28/Dec/2025 21:42:06] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=40&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=40&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 50
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [50:60] al nodo 10.0.1.22
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.22
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.22 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 50-59
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 1/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 45]Sending heartbeat on term 48
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[READ DELEGATED] Intento 2/3: delegando lectura a nodo 10.0.1.22
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 2/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 92 -> 93
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ DELEGATED] Intento 3/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 3/3): No se pudieron obtener todos los chunks
ERROR:root:[READ DELEGATED] Error delegando lectura a nodo 10.0.1.22 después de 3 intentos
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:42:08] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=50&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 500 75
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 50
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [50:60] al nodo 10.0.1.18
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.18
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 50-59
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:42:08] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=50&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 500 51
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 50
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [50:60] al nodo 10.0.1.20
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.20
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.20 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 50-59
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.20
INFO:root:[READ DELEGATED] Intento 1/3 exitoso: 10 chunks obtenidos de nodo 10.0.1.20
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde nodo 10.0.1.20
[28/Dec/2025 21:42:08] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=50&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:root:[READ CHUNKS] Iniciando lectura de 10 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 60
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [60:70] al nodo 10.0.1.21
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.21
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.21 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 60-69
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.21
INFO:root:[READ DELEGATED] Intento 1/3 exitoso: 10 chunks obtenidos de nodo 10.0.1.21
INFO:root:[READ CHUNKS] Lectura completada: 10 chunks obtenidos del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde nodo 10.0.1.21
[28/Dec/2025 21:42:08] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=60&chunk_count=10&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=60&chunk_count=10&include_metadata=false HTTP/1.1" 200 436996
INFO:root:[READ CHUNKS] Iniciando lectura de 1 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 70
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [70:71] al nodo 10.0.1.22
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.22
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.22 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 70-70
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 1/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 46]Sending heartbeat on term 49
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 94 -> 95
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[READ DELEGATED] Intento 2/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 2/3): No se pudieron obtener todos los chunks
INFO:root:[READ DELEGATED] Reintentando en 1 segundo...
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ DELEGATED] Intento 3/3: delegando lectura a nodo 10.0.1.22
WARNING:root:[READ DELEGATED] Error delegando lectura a 10.0.1.22 (intento 3/3): No se pudieron obtener todos los chunks
ERROR:root:[READ DELEGATED] Error delegando lectura a nodo 10.0.1.22 después de 3 intentos
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:42:11] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=70&chunk_count=1&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=70&chunk_count=1&include_metadata=false HTTP/1.1" 500 75
INFO:root:[READ CHUNKS] Iniciando lectura de 1 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 70
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [70:71] al nodo 10.0.1.18
INFO:root:[READ CHUNKS] Ejecutando lectura delegada localmente en nodo 10.0.1.18
INFO:root:[READ DELEGATED] Ejecutando lectura delegada local para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 70-70
Internal Server Error: /api/streamer/
ERROR:django.request:Internal Server Error: /api/streamer/
[28/Dec/2025 21:42:11] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=70&chunk_count=1&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=70&chunk_count=1&include_metadata=false HTTP/1.1" 500 51
INFO:root:[READ CHUNKS] Iniciando lectura de 1 chunks del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde chunk 70
INFO:root:[READ CHUNKS] Delegando lectura de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 chunks [70:71] al nodo 10.0.1.20
INFO:root:[READ CHUNKS] Ejecutando lectura delegada remotamente en nodo 10.0.1.20
INFO:root:[READ DELEGATED] Iniciando lectura delegada remota en nodo 10.0.1.20 para archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9, chunks 70-70
INFO:root:[READ DELEGATED] Intento 1/3: delegando lectura a nodo 10.0.1.20
INFO:root:[READ DELEGATED] Intento 1/3 exitoso: 1 chunks obtenidos de nodo 10.0.1.20
INFO:root:[READ CHUNKS] Lectura completada: 1 chunks obtenidos del archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde nodo 10.0.1.20
[28/Dec/2025 21:42:11] "GET /api/streamer/?audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=70&chunk_count=1&include_metadata=false&audio_id=def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9&chunk_index=70&chunk_count=1&include_metadata=false HTTP/1.1" 200 6820
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 47]Sending heartbeat on term 50
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 96 -> 97
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 48]Sending heartbeat on term 51
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 98 -> 99
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 49]Sending heartbeat on term 52
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 100 -> 101
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 50]Sending heartbeat on term 53
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 102 -> 103
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 51]Sending heartbeat on term 54
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 104 -> 105
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 52]Sending heartbeat on term 55
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 106 -> 107
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 53]Sending heartbeat on term 56
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 108 -> 109
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 54]Sending heartbeat on term 57
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 110 -> 111
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 55]Sending heartbeat on term 58
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 112 -> 113
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 56]Sending heartbeat on term 59
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 114 -> 115
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 57]Sending heartbeat on term 60
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 116 -> 117
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 58]Sending heartbeat on term 61
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 118 -> 119
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 59]Sending heartbeat on term 62
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 120 -> 121
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 60]Sending heartbeat on term 63
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 122 -> 123
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 61]Sending heartbeat on term 64
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 124 -> 125
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 62]Sending heartbeat on term 65
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 126 -> 127
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 63]Sending heartbeat on term 66
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 128 -> 129
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 64]Sending heartbeat on term 67
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 130 -> 131
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 65]Sending heartbeat on term 68
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 132 -> 133
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 66]Sending heartbeat on term 69
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 134 -> 135
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 67]Sending heartbeat on term 70
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 136 -> 137
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 68]Sending heartbeat on term 71
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 138 -> 139
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 69]Sending heartbeat on term 72
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 140 -> 141
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 70]Sending heartbeat on term 73
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 142 -> 143
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 71]Sending heartbeat on term 74
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 144 -> 145
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 72]Sending heartbeat on term 75
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 146 -> 147
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 73]Sending heartbeat on term 76
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 148 -> 149
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 74]Sending heartbeat on term 77
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 150 -> 151
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 75]Sending heartbeat on term 78
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 152 -> 153
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 76]Sending heartbeat on term 79
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 154 -> 155
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 77]Sending heartbeat on term 80
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 156 -> 157
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 78]Sending heartbeat on term 81
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 158 -> 159
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 79]Sending heartbeat on term 82
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 160 -> 161
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 80]Sending heartbeat on term 83
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 162 -> 163
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 81]Sending heartbeat on term 84
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 164 -> 165
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 82]Sending heartbeat on term 85
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 166 -> 167
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 83]Sending heartbeat on term 86
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 168 -> 169
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 84]Sending heartbeat on term 87
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 170 -> 171
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 85]Sending heartbeat on term 88
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 172 -> 173
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 86]Sending heartbeat on term 89
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 174 -> 175
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 87]Sending heartbeat on term 90
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 176 -> 177
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 15), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:43:44] "GET /api/artists/ HTTP/1.1" 200 110
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 88]Sending heartbeat on term 91
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 178 -> 179
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=37, task_id=0f48a95e-10d3-4c7c-9dc9-8c30ec3227fc
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 89]Sending heartbeat on term 92
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 180 -> 181
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: dc59a716-73bf-441f-aecc-a8f93ec03300, term: 92
INFO:DB_Manager:[DB PREPARE] Usuario 'a' está creando un nuevo artista con nombre 'Artista 1'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=6, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=6, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=6, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:DB_Manager:[DB PREPARE] Usuario 'a' creó nuevo artista 'Artista 1'
INFO:DB_Manager:[DB PREPARE] Usuario 'a' preparó creación de artista 'Artista 1' (task_id: dc59a716-73bf-441f-aecc-a8f93ec03300)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: dc59a716-73bf-441f-aecc-a8f93ec03300, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'a' creó artista 'Artista 1'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:DB_Manager:[DB COMMIT] Task dc59a716-73bf-441f-aecc-a8f93ec03300 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 7
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'a' creó artista 'Artista 1' (task_id: dc59a716-73bf-441f-aecc-a8f93ec03300)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:43:48] "POST /api/artists/ HTTP/1.1" 201 150
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 16), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:43:48] "GET /api/artists/ HTTP/1.1" 200 221
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 90]Sending heartbeat on term 93
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 182 -> 183
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 91]Sending heartbeat on term 94
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 184 -> 185
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 92]Sending heartbeat on term 95
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 186 -> 187
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 17), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:43:54] "GET /api/albums/ HTTP/1.1" 200 177
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 18), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:43:54] "GET /api/artists/ HTTP/1.1" 200 221
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 93]Sending heartbeat on term 96
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 188 -> 189
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=7, last_op_term=92, task_id=dc59a716-73bf-441f-aecc-a8f93ec03300
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'id': 'def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9', 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 19), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_update con task_id: 650e4c7d-afa2-4d61-8d87-9e7110e2c89f, term: 96
INFO:DB_Manager:[DB PREPARE] Usuario 'a' está actualizando canción 'Choose Your Fighter'
INFO:DB_Manager:[DB PREPARE] Operación UPDATE agregada al JSON con task_id: 650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:DB_Manager:[DB PREPARE] Campo 'id' removido de data_dict (no se puede actualizar)
INFO:DB_Manager:[DB PREPARE] Canción encontrada para actualizar: 'Choose Your Fighter' del usuario 'a'
INFO:DB_Manager:[DB PREPARE] Campos actualizados: title, album, duration_seconds, bitrate, extension, user
INFO:DB_Manager:[DB PREPARE] Canción 'Choose Your Fighter' ahora tiene artista(s): Artista 1, Ada Max
INFO:DB_Manager:[DB PREPARE] Usuario 'a' preparó actualización de canción 'Choose Your Fighter' con artista(s) 'Artista 1, Ada Max' y álbum 'BARBIE' (task_id: 650e4c7d-afa2-4d61-8d87-9e7110e2c89f)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 650e4c7d-afa2-4d61-8d87-9e7110e2c89f, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'a' actualizó canción 'Choose Your Fighter' con artista(s) 'Artista 1, Ada Max' y álbum 'BARBIE'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:DB_Manager:[DB COMMIT] Task 650e4c7d-afa2-4d61-8d87-9e7110e2c89f marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 8
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'a' actualizó canción 'Choose Your Fighter' con artista(s) 'Artista 1, Ada Max' y álbum 'BARBIE' (task_id: 650e4c7d-afa2-4d61-8d87-9e7110e2c89f)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:43:58] "PATCH /api/tracks/def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9/ HTTP/1.1" 200 371
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 94]Sending heartbeat on term 97
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 190 -> 191
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 20), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'id__in': ['892509cb-03e0-4824-b2bc-b7e28698a4c8', 'f8aafe3f-6717-4f4f-a1f3-8d27cc08f0fe'], 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 21), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'id': '8cf3981a-c2d1-46d4-bd9d-0d1a7179062a', 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 22), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:43:59] "GET /api/tracks/ HTTP/1.1" 200 407
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 95]Sending heartbeat on term 98
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 192 -> 193
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 96]Sending heartbeat on term 99
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 194 -> 195
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 97]Sending heartbeat on term 100
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 196 -> 197
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 23), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 23), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:44:08] "GET /api/albums/ HTTP/1.1" 200 177
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:44:08] "GET /api/artists/ HTTP/1.1" 200 221
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 98]Sending heartbeat on term 101
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 198 -> 199
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 99]Sending heartbeat on term 102
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 200 -> 201
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 100]Sending heartbeat on term 103
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 202 -> 203
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 101]Sending heartbeat on term 104
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 204 -> 205
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 102]Sending heartbeat on term 105
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 206 -> 207
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 103]Sending heartbeat on term 106
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 208 -> 209
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 104]Sending heartbeat on term 107
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 210 -> 211
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=8, last_op_term=96, task_id=650e4c7d-afa2-4d61-8d87-9e7110e2c89f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'id': 'afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef', 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 25), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[MANAGE FILE] Iniciando operación 'create' para archivo de track 'Gravity' con nombre combinación de ID + Username: afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef
INFO:root:[MANAGE FILE] === INICIO _create_file afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef ===
INFO:root:[MANAGE FILE] Nodos en global_index: ['10.0.1.18', '10.0.1.19', '10.0.1.20', '10.0.1.21', '10.0.1.22']
INFO:root:[MANAGE FILE] Versiones iniciales write: {'10.0.1.18': 2, '10.0.1.19': 2, '10.0.1.20': 2, '10.0.1.21': 0, '10.0.1.22': 0}
INFO:root:[MANAGE FILE] --- Rango 0 (0-23) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.21       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:    Node: 10.0.1.22       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:    Node: 10.0.1.18       | Base:   2 | Times selected:  0 | Adjusted:   2
INFO:LeaderManager:    Node: 10.0.1.20       | Base:   2 | Times selected:  0 | Adjusted:   2
INFO:LeaderManager:    Node: 10.0.1.19       | Base:   2 | Times selected:  0 | Adjusted:   2
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.21', '10.0.1.22', '10.0.1.18', '10.0.1.19', '10.0.1.20']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.21', '10.0.1.22', '10.0.1.18']
INFO:LeaderManager:  Already_selected actual: {}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.21', '10.0.1.22', '10.0.1.18']
INFO:root:[MANAGE FILE] --- Rango 1 (23-45) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {'10.0.1.21': 1, '10.0.1.22': 1, '10.0.1.18': 1}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.21       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:    Node: 10.0.1.22       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:    Node: 10.0.1.20       | Base:   2 | Times selected:  0 | Adjusted:   2
INFO:LeaderManager:    Node: 10.0.1.19       | Base:   2 | Times selected:  0 | Adjusted:   2
INFO:LeaderManager:    Node: 10.0.1.18       | Base:   2 | Times selected:  1 | Adjusted:   3
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.21', '10.0.1.22', '10.0.1.19', '10.0.1.20', '10.0.1.18']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.21', '10.0.1.22', '10.0.1.19']
INFO:LeaderManager:  Already_selected actual: {'10.0.1.21': 1, '10.0.1.22': 1, '10.0.1.18': 1}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.21', '10.0.1.22', '10.0.1.19']
INFO:root:[MANAGE FILE] --- Rango 2 (45-67) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {'10.0.1.21': 2, '10.0.1.22': 2, '10.0.1.18': 1, '10.0.1.19': 1}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.21       | Base:   0 | Times selected:  2 | Adjusted:   2
INFO:LeaderManager:    Node: 10.0.1.20       | Base:   2 | Times selected:  0 | Adjusted:   2
INFO:LeaderManager:    Node: 10.0.1.22       | Base:   0 | Times selected:  2 | Adjusted:   2
INFO:LeaderManager:    Node: 10.0.1.18       | Base:   2 | Times selected:  1 | Adjusted:   3
INFO:LeaderManager:    Node: 10.0.1.19       | Base:   2 | Times selected:  1 | Adjusted:   3
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.20', '10.0.1.21', '10.0.1.22', '10.0.1.18', '10.0.1.19']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.20', '10.0.1.21', '10.0.1.22']
INFO:LeaderManager:  Already_selected actual: {'10.0.1.21': 2, '10.0.1.22': 2, '10.0.1.18': 1, '10.0.1.19': 1}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.20', '10.0.1.21', '10.0.1.22']
INFO:root:[MANAGE FILE] Distribución final: {'0-23': ['10.0.1.21', '10.0.1.22', '10.0.1.18'], '23-45': ['10.0.1.21', '10.0.1.22', '10.0.1.19'], '45-67': ['10.0.1.20', '10.0.1.21', '10.0.1.22']}
INFO:root:[MANAGE FILE] Contador de selecciones: {'10.0.1.21': 3, '10.0.1.22': 3, '10.0.1.18': 1, '10.0.1.19': 1, '10.0.1.20': 1}
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef con el range_id: 0-23
INFO:root:[MANAGE FILE] Rango 0-23 escrito en nodo 10.0.1.18
INFO:root:[MANAGE FILE] Rango 0-23 escrito en nodo 10.0.1.21
INFO:root:[MANAGE FILE] Rango 23-45 escrito en nodo 10.0.1.22
INFO:root:[MANAGE FILE] Rango 23-45 escrito en nodo 10.0.1.21
INFO:root:[MANAGE FILE] Rango 23-45 escrito en nodo 10.0.1.19
INFO:root:[MANAGE FILE] Rango 0-23 escrito en nodo 10.0.1.22
INFO:root:[MANAGE FILE] Rango 45-67 escrito en nodo 10.0.1.20
INFO:root:[MANAGE FILE] Rango 45-67 escrito en nodo 10.0.1.21
INFO:root:[MANAGE FILE] Rango 45-67 escrito en nodo 10.0.1.22
INFO:root:[MANAGE FILE] Índice actualizado para afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef (v213)
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: eb6bfe13-0cbb-423d-8aad-2797931a7e86, term: 107
INFO:DB_Manager:[DB PREPARE] Usuario 'a' está creando una nueva canción con título 'Gravity'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: eb6bfe13-0cbb-423d-8aad-2797931a7e86
INFO:DB_Manager:[DB PREPARE] Usuario 'a' creó nueva canción 'Gravity'
INFO:DB_Manager:[DB PREPARE] Usuario 'a' preparó creación de canción 'Gravity' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido' (task_id: eb6bfe13-0cbb-423d-8aad-2797931a7e86)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: eb6bfe13-0cbb-423d-8aad-2797931a7e86, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'a' creó canción 'Gravity' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id eb6bfe13-0cbb-423d-8aad-2797931a7e86
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id eb6bfe13-0cbb-423d-8aad-2797931a7e86
INFO:DB_Manager:[DB COMMIT] Task eb6bfe13-0cbb-423d-8aad-2797931a7e86 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 9
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'a' creó canción 'Gravity' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido' (task_id: eb6bfe13-0cbb-423d-8aad-2797931a7e86)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:44:24] "POST /api/tracks/ HTTP/1.1" 201 489
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 26), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'id__in': ['892509cb-03e0-4824-b2bc-b7e28698a4c8', 'f8aafe3f-6717-4f4f-a1f3-8d27cc08f0fe'], 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 27), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'id': '8cf3981a-c2d1-46d4-bd9d-0d1a7179062a', 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 28), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:44:24] "GET /api/tracks/ HTTP/1.1" 200 666
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 105]Sending heartbeat on term 108
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 213 -> 214
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=9, last_op_term=107, task_id=eb6bfe13-0cbb-423d-8aad-2797931a7e86
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=9, last_op_term=107, task_id=eb6bfe13-0cbb-423d-8aad-2797931a7e86
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=9, last_op_term=107, task_id=eb6bfe13-0cbb-423d-8aad-2797931a7e86
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 106]Sending heartbeat on term 109
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 215 -> 216
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 29), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:44:26] "GET /api/albums/ HTTP/1.1" 200 177
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 30), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:44:26] "GET /api/artists/ HTTP/1.1" 200 221
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=9, last_op_term=107, task_id=eb6bfe13-0cbb-423d-8aad-2797931a7e86
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=9, last_op_term=107, task_id=eb6bfe13-0cbb-423d-8aad-2797931a7e86
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=9, last_op_term=107, task_id=eb6bfe13-0cbb-423d-8aad-2797931a7e86
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
[28/Dec/2025 21:44:27] "OPTIONS /api/tracks/afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef/ HTTP/1.1" 200 0
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'id': 'afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef', 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 31), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[MANAGE FILE] Iniciando operación 'delete' para archivo de track 'None' con nombre combinación de ID + Username: afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef
INFO:root:[MANAGE FILE] === INICIO _delete_file: afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef ===
INFO:root:[MANAGE FILE] Nodos con archivo: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE FILE] Rangos a eliminar: ['0-23', '23-45', '45-67']
INFO:root:[MANAGE FILE] Rango 0-23 eliminado de nodo 10.0.1.18
INFO:root:[MANAGE FILE] Rango 0-23 eliminado de nodo 10.0.1.22
INFO:root:[MANAGE FILE] Rango 23-45 eliminado de nodo 10.0.1.21
INFO:root:[MANAGE FILE] Rango 0-23 eliminado de nodo 10.0.1.21
INFO:root:[MANAGE FILE] Rango 23-45 eliminado de nodo 10.0.1.19
INFO:root:[MANAGE FILE] Rango 45-67 eliminado de nodo 10.0.1.20
INFO:root:[MANAGE FILE] Rango 45-67 eliminado de nodo 10.0.1.22
INFO:root:[MANAGE FILE] Rango 23-45 eliminado de nodo 10.0.1.22
INFO:root:[MANAGE FILE] Rango 45-67 eliminado de nodo 10.0.1.21
INFO:root:[MANAGE FILE] Índice actualizado - archivo afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef eliminado (v218)
INFO:root:[MANAGE FILE] === FIN _delete_file: afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef ===

INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_delete con task_id: d744713d-c526-4d13-90cf-bfe80948a598, term: 109
INFO:DB_Manager:[DB PREPARE] Usuario 'a' está eliminando canción 'Sin título'
INFO:DB_Manager:[DB PREPARE] Operación DELETE agregada al JSON con task_id: d744713d-c526-4d13-90cf-bfe80948a598
INFO:DB_Manager:[DB PREPARE] Canción encontrada para eliminar: 'Gravity' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido' del usuario 'a'
INFO:DB_Manager:[DB PREPARE] Canción 'Gravity' del usuario 'a' marcada para eliminación
INFO:DB_Manager:[DB PREPARE] Usuario 'a' preparó eliminación de canción 'None' con artista(s) 'Artista desconocido' y álbum 'Álbum desconocido' (task_id: d744713d-c526-4d13-90cf-bfe80948a598)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
WARNING:root:[MANAGE METADATA] Commit falló definitivamente en 10.0.1.19 después de 3 intentos
WARNING:root:[MANAGE METADATA] Commit falló definitivamente en 10.0.1.20 después de 3 intentos
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: d744713d-c526-4d13-90cf-bfe80948a598, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'a' eliminó canción 'Gravity' del álbum 'Álbum desconocido'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id d744713d-c526-4d13-90cf-bfe80948a598
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id d744713d-c526-4d13-90cf-bfe80948a598
INFO:DB_Manager:[DB COMMIT] Task d744713d-c526-4d13-90cf-bfe80948a598 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 10
ERROR:DB_Manager:[DB COMMIT] Error al hacer commit a la operación con task_id d744713d-c526-4d13-90cf-bfe80948a598: local variable 'artist_str' referenced before assignment
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: d744713d-c526-4d13-90cf-bfe80948a598, node_id: 10.0.1.18
ERROR:DB_Manager:[DB COMMIT] Task d744713d-c526-4d13-90cf-bfe80948a598 no encontrada en operaciones pendientes
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: d744713d-c526-4d13-90cf-bfe80948a598, node_id: 10.0.1.18
ERROR:DB_Manager:[DB COMMIT] Task d744713d-c526-4d13-90cf-bfe80948a598 no encontrada en operaciones pendientes
WARNING:root:[MANAGE METADATA] Commit falló definitivamente en 10.0.1.18 después de 3 intentos
WARNING:root:[MANAGE METADATA] Nodos con commit exitoso: , Total: 0
[28/Dec/2025 21:44:28] "DELETE /api/tracks/afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef/ HTTP/1.1" 200 269
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 32), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'id__in': ['892509cb-03e0-4824-b2bc-b7e28698a4c8', 'f8aafe3f-6717-4f4f-a1f3-8d27cc08f0fe'], 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 33), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'id': '8cf3981a-c2d1-46d4-bd9d-0d1a7179062a', 'user_id': '9ed9343d-6913-4dd8-aaaa-1a9afc3affc9'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 34), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:44:28] "GET /api/tracks/ HTTP/1.1" 200 407
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 107]Sending heartbeat on term 110
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 218 -> 219
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=10, last_op_term=109, task_id=d744713d-c526-4d13-90cf-bfe80948a598
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=10, last_op_term=109, task_id=d744713d-c526-4d13-90cf-bfe80948a598
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=10, last_op_term=109, task_id=d744713d-c526-4d13-90cf-bfe80948a598
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 108]Sending heartbeat on term 111
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 220 -> 221
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=10, last_op_term=109, task_id=d744713d-c526-4d13-90cf-bfe80948a598
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=10, last_op_term=109, task_id=d744713d-c526-4d13-90cf-bfe80948a598
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=10, last_op_term=109, task_id=d744713d-c526-4d13-90cf-bfe80948a598
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_update con task_id: 28eec82c-3ed4-41dc-89ef-59d2d8b90fc5, term: 111
INFO:DB_Manager:[DB PREPARE] Actualizando usuario 'a'
INFO:DB_Manager:[DB PREPARE] Operación UPDATE agregada al JSON con task_id: 28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:DB_Manager:[DB PREPARE] Campo 'id' removido de data_dict (no se puede actualizar)
INFO:DB_Manager:[DB PREPARE] Campos actualizados: password, is_superuser, username, email, first_name, last_name, is_active, is_staff, is_verified, date_joined, last_login, verification_token, verification_token_expires, refresh_token_version, preferences
INFO:DB_Manager:[DB PREPARE] Preparó actualización de usuario 'a' (task_id: 28eec82c-3ed4-41dc-89ef-59d2d8b90fc5)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 28eec82c-3ed4-41dc-89ef-59d2d8b90fc5, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] actualizó usuario 'a'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:DB_Manager:[DB COMMIT] Task 28eec82c-3ed4-41dc-89ef-59d2d8b90fc5 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 11
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Se actualizó al usuario 'a' (task_id: 28eec82c-3ed4-41dc-89ef-59d2d8b90fc5)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:44:31] "POST /api/auth/logout/ HTTP/1.1" 200 42
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 109]Sending heartbeat on term 112
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 222 -> 223
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 110]Sending heartbeat on term 113
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 224 -> 225
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 111]Sending heartbeat on term 114
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 226 -> 227
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 112]Sending heartbeat on term 115
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 228 -> 229
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 113]Sending heartbeat on term 116
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 230 -> 231
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=11, last_op_term=111, task_id=28eec82c-3ed4-41dc-89ef-59d2d8b90fc5
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:app.views:[REGISTER] Datos validados: pepe
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 9889bc57-9de8-4a75-a5a5-6fccb80c8545, term: 116
INFO:DB_Manager:[DB PREPARE] Creando nuevo usuario 'pepe'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:DB_Manager:[DB PREPARE] Se creó nuevo usuario 'pepe'
INFO:DB_Manager:[DB PREPARE] Preparó creación de usuario 'pepe' (task_id: 9889bc57-9de8-4a75-a5a5-6fccb80c8545)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 9889bc57-9de8-4a75-a5a5-6fccb80c8545, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] creó usuario 'pepe'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:DB_Manager:[DB COMMIT] Task 9889bc57-9de8-4a75-a5a5-6fccb80c8545 marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 12
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Se creó al usuario 'pepe' (task_id: 9889bc57-9de8-4a75-a5a5-6fccb80c8545)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:44:44] "POST /api/auth/register/ HTTP/1.1" 201 880
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'user_id': '00d3f9a4-69e3-43de-acb5-b5d418650bbb'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 35), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:44:44] "GET /api/tracks/ HTTP/1.1" 200 2
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 114]Sending heartbeat on term 117
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 232 -> 233
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 115]Sending heartbeat on term 118
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 234 -> 235
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'user_id': '00d3f9a4-69e3-43de-acb5-b5d418650bbb'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 36), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'album', 'filters': {'user_id': '00d3f9a4-69e3-43de-acb5-b5d418650bbb'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 36), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:44:48] "GET /api/albums/ HTTP/1.1" 200 2
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:44:48] "GET /api/artists/ HTTP/1.1" 200 2
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 116]Sending heartbeat on term 119
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 236 -> 237
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 117]Sending heartbeat on term 120
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 238 -> 239
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 118]Sending heartbeat on term 121
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 240 -> 241
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 119]Sending heartbeat on term 122
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 242 -> 243
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 120]Sending heartbeat on term 123
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 244 -> 245
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 121]Sending heartbeat on term 124
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 246 -> 247
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=12, last_op_term=116, task_id=9889bc57-9de8-4a75-a5a5-6fccb80c8545
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: 793c8544-097b-4f82-a57f-8aef317f7f5f, term: 124
INFO:DB_Manager:[DB PREPARE] Usuario 'pepe' está creando un nuevo artista con nombre 'Adam Levine'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: 793c8544-097b-4f82-a57f-8aef317f7f5f
INFO:DB_Manager:[DB PREPARE] Usuario 'pepe' creó nuevo artista 'Adam Levine'
INFO:DB_Manager:[DB PREPARE] Usuario 'pepe' preparó creación de artista 'Adam Levine' (task_id: 793c8544-097b-4f82-a57f-8aef317f7f5f)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: 793c8544-097b-4f82-a57f-8aef317f7f5f, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'pepe' creó artista 'Adam Levine'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id 793c8544-097b-4f82-a57f-8aef317f7f5f
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id 793c8544-097b-4f82-a57f-8aef317f7f5f
INFO:DB_Manager:[DB COMMIT] Task 793c8544-097b-4f82-a57f-8aef317f7f5f marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 13
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'pepe' creó artista 'Adam Levine' (task_id: 793c8544-097b-4f82-a57f-8aef317f7f5f)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:45:02] "POST /api/artists/ HTTP/1.1" 201 152
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 122]Sending heartbeat on term 125
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 1 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 248 -> 249
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=13, last_op_term=124, task_id=793c8544-097b-4f82-a57f-8aef317f7f5f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=13, last_op_term=124, task_id=793c8544-097b-4f82-a57f-8aef317f7f5f
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=13, last_op_term=124, task_id=793c8544-097b-4f82-a57f-8aef317f7f5f
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'id': '19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7', 'user_id': '00d3f9a4-69e3-43de-acb5-b5d418650bbb'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 38), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[MANAGE FILE] Iniciando operación 'create' para archivo de track 'Locked Away' con nombre combinación de ID + Username: 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7
INFO:root:[MANAGE FILE] === INICIO _create_file 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 ===
INFO:root:[MANAGE FILE] Nodos en global_index: ['10.0.1.18', '10.0.1.19', '10.0.1.20', '10.0.1.21', '10.0.1.22']
INFO:root:[MANAGE FILE] Versiones iniciales write: {'10.0.1.18': 3, '10.0.1.19': 3, '10.0.1.20': 3, '10.0.1.21': 0, '10.0.1.22': 0}
INFO:root:[MANAGE FILE] --- Rango 0 (0-44) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.21       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:    Node: 10.0.1.22       | Base:   0 | Times selected:  0 | Adjusted:   0
INFO:LeaderManager:    Node: 10.0.1.18       | Base:   3 | Times selected:  0 | Adjusted:   3
INFO:LeaderManager:    Node: 10.0.1.20       | Base:   3 | Times selected:  0 | Adjusted:   3
INFO:LeaderManager:    Node: 10.0.1.19       | Base:   3 | Times selected:  0 | Adjusted:   3
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.21', '10.0.1.22', '10.0.1.18', '10.0.1.19', '10.0.1.20']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.21', '10.0.1.22', '10.0.1.18']
INFO:LeaderManager:  Already_selected actual: {}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.21', '10.0.1.22', '10.0.1.18']
INFO:root:[MANAGE FILE] --- Rango 1 (44-88) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {'10.0.1.21': 1, '10.0.1.22': 1, '10.0.1.18': 1}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.21       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:    Node: 10.0.1.22       | Base:   0 | Times selected:  1 | Adjusted:   1
INFO:LeaderManager:    Node: 10.0.1.20       | Base:   3 | Times selected:  0 | Adjusted:   3
INFO:LeaderManager:    Node: 10.0.1.19       | Base:   3 | Times selected:  0 | Adjusted:   3
INFO:LeaderManager:    Node: 10.0.1.18       | Base:   3 | Times selected:  1 | Adjusted:   4
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.21', '10.0.1.22', '10.0.1.19', '10.0.1.20', '10.0.1.18']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.21', '10.0.1.22', '10.0.1.19']
INFO:LeaderManager:  Already_selected actual: {'10.0.1.21': 1, '10.0.1.22': 1, '10.0.1.18': 1}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.21', '10.0.1.22', '10.0.1.19']
INFO:root:[MANAGE FILE] --- Rango 2 (88-131) ---
INFO:root:[MANAGE FILE] Nodos disponibles: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE FILE] Ya seleccionados en esta operación: {'10.0.1.21': 2, '10.0.1.22': 2, '10.0.1.18': 1, '10.0.1.19': 1}
INFO:LeaderManager:  _select_k_nodes_by_version - Detalles:
INFO:LeaderManager:    Node: 10.0.1.21       | Base:   0 | Times selected:  2 | Adjusted:   2
INFO:LeaderManager:    Node: 10.0.1.22       | Base:   0 | Times selected:  2 | Adjusted:   2
INFO:LeaderManager:    Node: 10.0.1.20       | Base:   3 | Times selected:  0 | Adjusted:   3
INFO:LeaderManager:    Node: 10.0.1.18       | Base:   3 | Times selected:  1 | Adjusted:   4
INFO:LeaderManager:    Node: 10.0.1.19       | Base:   3 | Times selected:  1 | Adjusted:   4
INFO:LeaderManager:  Nodos ordenados por versión ajustada: ['10.0.1.21', '10.0.1.22', '10.0.1.20', '10.0.1.18', '10.0.1.19']
INFO:LeaderManager:  Seleccionados (k=3): ['10.0.1.21', '10.0.1.22', '10.0.1.20']
INFO:LeaderManager:  Already_selected actual: {'10.0.1.21': 2, '10.0.1.22': 2, '10.0.1.18': 1, '10.0.1.19': 1}
INFO:root:[MANAGE FILE] Nodos seleccionados para este rango: ['10.0.1.21', '10.0.1.22', '10.0.1.20']
INFO:root:[MANAGE FILE] Distribución final: {'0-44': ['10.0.1.21', '10.0.1.22', '10.0.1.18'], '44-88': ['10.0.1.21', '10.0.1.22', '10.0.1.19'], '88-131': ['10.0.1.21', '10.0.1.22', '10.0.1.20']}
INFO:root:[MANAGE FILE] Contador de selecciones: {'10.0.1.21': 3, '10.0.1.22': 3, '10.0.1.18': 1, '10.0.1.19': 1, '10.0.1.20': 1}
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 con el range_id: 0-44
INFO:root:[MANAGE FILE] Rango 0-44 escrito en nodo 10.0.1.18
INFO:root:[MANAGE FILE] Rango 0-44 escrito en nodo 10.0.1.21
INFO:root:[MANAGE FILE] Rango 44-88 escrito en nodo 10.0.1.21
INFO:root:[MANAGE FILE] Rango 44-88 escrito en nodo 10.0.1.22
INFO:root:[MANAGE FILE] Rango 0-44 escrito en nodo 10.0.1.22
INFO:root:[MANAGE FILE] Rango 88-131 escrito en nodo 10.0.1.21
INFO:root:[MANAGE FILE] Rango 44-88 escrito en nodo 10.0.1.19
INFO:root:[MANAGE FILE] Rango 88-131 escrito en nodo 10.0.1.20
INFO:root:[MANAGE FILE] Rango 88-131 escrito en nodo 10.0.1.22
INFO:root:[MANAGE FILE] Índice actualizado para 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 (v251)
INFO:root:[MANAGE METADATA] Nodos DB vivos {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:DB_Manager:[DB PREPARE] Iniciando prepare_create con task_id: d807acf6-9fd3-481e-a62d-7984bf85bfdb, term: 125
INFO:DB_Manager:[DB PREPARE] Usuario 'pepe' está creando una nueva canción con título 'Locked Away'
INFO:DB_Manager:[DB PREPARE] Operación agregada al JSON con task_id: d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:DB_Manager:[DB PREPARE] Usuario 'pepe' creó nueva canción 'Locked Away'
INFO:DB_Manager:[DB PREPARE] Canción 'Locked Away' asociada con artista(s): Adam Levine
INFO:DB_Manager:[DB PREPARE] Usuario 'pepe' preparó creación de canción 'Locked Away' con artista(s) 'Adam Levine' y álbum 'Álbum desconocido' (task_id: d807acf6-9fd3-481e-a62d-7984bf85bfdb)
INFO:root:[MANAGE METADATA] Nodos con prepare exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
INFO:DB_Manager:[DB COMMIT] Iniciando commit para task_id: d807acf6-9fd3-481e-a62d-7984bf85bfdb, node_id: 10.0.1.18
INFO:DB_Manager:[DB COMMIT] Usuario 'pepe' creó canción 'Locked Away' con artista(s) 'Adam Levine' y álbum 'Álbum desconocido'
INFO:DB_Manager:[DB COMMIT] Savepoint commit para task_id d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:DB_Manager:[DB COMMIT] Transaction committed para task_id d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:DB_Manager:[DB COMMIT] Task d807acf6-9fd3-481e-a62d-7984bf85bfdb marcada como completada en JSON
INFO:DB_Manager:[DB COMMIT] Versión DB actualizada a: 14
INFO:DB_Manager:[DB COMMIT] Commit exitoso: Usuario 'pepe' creó canción 'Locked Away' con artista(s) 'Adam Levine' y álbum 'Álbum desconocido' (task_id: d807acf6-9fd3-481e-a62d-7984bf85bfdb)
INFO:root:[MANAGE METADATA] Nodos con commit exitoso: 10.0.1.19, 10.0.1.20, 10.0.1.18, Total: 3
[28/Dec/2025 21:45:04] "POST /api/tracks/ HTTP/1.1" 201 531
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'track', 'filters': {'user_id': '00d3f9a4-69e3-43de-acb5-b5d418650bbb'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 39), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
INFO:root:[READ METADATA] Iniciando lectura de metadata con query: {'model': 'artist', 'filters': {'id__in': ['9eb3f439-c943-41ef-876c-0ae4300342b9'], 'user_id': '00d3f9a4-69e3-43de-acb5-b5d418650bbb'}}
INFO:root:[READ METADATA] Escogiendo nodo DB para lectura de metadata, opciones (ordenadas por menor read): 10.0.1.19 (read: 40), 10.0.1.20 (read: 6), 10.0.1.18 (read: 6)
INFO:root:[READ METADATA] Intentando leer metadata desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Leyendo metadata remotamente desde nodo DB 10.0.1.19
INFO:root:[READ METADATA] Lectura de metadata exitosa desde nodo 10.0.1.19
[28/Dec/2025 21:45:04] "GET /api/tracks/ HTTP/1.1" 200 312
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 123]Sending heartbeat on term 126
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 251 -> 252
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 124]Sending heartbeat on term 127
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 253 -> 254
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 125]Sending heartbeat on term 128
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 255 -> 256
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 126]Sending heartbeat on term 129
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 257 -> 258
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 127]Sending heartbeat on term 130
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.19
INFO:root:[UPDATE INDEX] Nodo 10.0.1.19 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 259 -> 260
INFO:root:[UPDATE INDEX] Resumen: 5 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.18, 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 5 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.19', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.18', '10.0.1.21', '10.0.1.20', '10.0.1.22', '10.0.1.19'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.19', '10.0.1.20'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.19: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.20: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 128]Sending heartbeat on term 131
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.20
INFO:root:[UPDATE INDEX] Nodo 10.0.1.20 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Shard def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 rango 0-24: 2/3 réplicas activas. Total en índice: 3 (nodos muertos: ['10.0.1.19'])
INFO:root:[UPDATE INDEX] Shard def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 rango 48-71: 2/3 réplicas activas. Total en índice: 3 (nodos muertos: ['10.0.1.19'])
INFO:root:[UPDATE INDEX] Shard 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 rango 44-88: 2/3 réplicas activas. Total en índice: 3 (nodos muertos: ['10.0.1.19'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
INFO:root:[RESTORE REPLICATION] Archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 rango 0-24: 2/3 réplicas activas (faltan 1)
INFO:root:[RESTORE REPLICATION] Archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 rango 48-71: 2/3 réplicas activas (faltan 1)
INFO:root:[RESTORE REPLICATION] Archivo 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 rango 44-88: 2/3 réplicas activas (faltan 1)
INFO:root:[RESTORE REPLICATION] Se necesita replicar 3 shards
INFO:root:[EXECUTE REPLICATION] Iniciando ejecución de 3 cambios de replicación
INFO:root:[EXECUTE REPLICATION] Replicando shard 0-24 de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde 10.0.1.18 a 10.0.1.22
INFO:root:[EXECUTE REPLICATION] Se copió el índice global para tareas de replicación
INFO:root:[EXECUTE REPLICATION] Se actualizó el índice global con las tareas de replicación exitosa
INFO:root:[EXECUTE REPLICATION] Shard replicado exitosamente a 10.0.1.22
INFO:root:[EXECUTE REPLICATION] Replicando shard 48-71 de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde 10.0.1.20 a 10.0.1.22
INFO:root:[EXECUTE REPLICATION] Se copió el índice global para tareas de replicación
INFO:root:[EXECUTE REPLICATION] Se actualizó el índice global con las tareas de replicación exitosa
INFO:root:[EXECUTE REPLICATION] Shard replicado exitosamente a 10.0.1.22
INFO:root:[EXECUTE REPLICATION] Replicando shard 44-88 de 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 desde 10.0.1.21 a 10.0.1.20
INFO:root:[EXECUTE REPLICATION] Se copió el índice global para tareas de replicación
INFO:root:[EXECUTE REPLICATION] Se actualizó el índice global con las tareas de replicación exitosa
INFO:root:[EXECUTE REPLICATION] Shard replicado exitosamente a 10.0.1.20
INFO:root:[EXECUTE REPLICATION] Ejecución de replicación completada
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 261 -> 262
INFO:root:[UPDATE INDEX] Resumen: 4 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.20, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Nodo DB 10.0.1.19 removido de db_nodes
WARNING:root:[DETECT STATES] Nodo 10.0.1.19 detectado como DEAD
INFO:root:[DETECT STATES] Total de nodos muertos detectados: 1
INFO:root:[DETECT STATES] Detección completada: 4 nodos ALIVE, 0 nuevos/RE-SPAWN, 1 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.20', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.20'] (total: 1)
INFO:root:[MANAGE DB NODES] Faltan 1 nodos DB. Candidatos: ['10.0.1.22', '10.0.1.21']
INFO:root:[MANAGE DB NODES] Nodos seleccionados para promoción: ['10.0.1.21']
INFO:root:[MANAGE DB NODES] Promoviendo nodo 10.0.1.21 a nodo DB...
INFO:root:[MANAGE DB NODES] Sincronizando 10.0.1.21 desde 10.0.1.20 (db_version: 0)
INFO:root:[MANAGE DB NODES] JSON obtenido de 10.0.1.20, tamaño del log: 14
INFO:root:[MANAGE DB NODES] Restaurando JSON remotamente en 10.0.1.21
INFO:root:[MANAGE DB NODES] JSON restaurado en 10.0.1.21, ejecutando operaciones pending...
INFO:root:[MANAGE DB NODES] Operaciones pending ejecutadas en 10.0.1.21
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21 sincronizado exitosamente con db_version=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21 promovido a nodo de base de datos
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 129]Sending heartbeat on term 132
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Shard def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 rango 0-24: 2/3 réplicas activas. Total en índice: 4 (nodos muertos: ['10.0.1.19', '10.0.1.20'])
INFO:root:[UPDATE INDEX] Shard def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 rango 48-71: 2/3 réplicas activas. Total en índice: 4 (nodos muertos: ['10.0.1.19', '10.0.1.20'])
INFO:root:[UPDATE INDEX] Shard 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 rango 44-88: 2/3 réplicas activas. Total en índice: 4 (nodos muertos: ['10.0.1.19', '10.0.1.20'])
INFO:root:[UPDATE INDEX] Shard 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 rango 88-131: 2/3 réplicas activas. Total en índice: 3 (nodos muertos: ['10.0.1.20'])
INFO:root:[UPDATE INDEX] Se detectaron shards con réplicas faltantes; iniciando restauración.
INFO:root:[RESTORE REPLICATION] Iniciando restauración de factor de replicación (k=3)
INFO:root:[RESTORE REPLICATION] Archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 rango 0-24: 2/3 réplicas activas (faltan 1)
INFO:root:[RESTORE REPLICATION] Archivo def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 rango 48-71: 2/3 réplicas activas (faltan 1)
INFO:root:[RESTORE REPLICATION] Archivo 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 rango 44-88: 2/3 réplicas activas (faltan 1)
INFO:root:[RESTORE REPLICATION] Archivo 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 rango 88-131: 2/3 réplicas activas (faltan 1)
INFO:root:[RESTORE REPLICATION] Se necesita replicar 4 shards
INFO:root:[EXECUTE REPLICATION] Iniciando ejecución de 4 cambios de replicación
INFO:root:[EXECUTE REPLICATION] Replicando shard 0-24 de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde 10.0.1.18 a 10.0.1.21
INFO:root:[EXECUTE REPLICATION] Se copió el índice global para tareas de replicación
INFO:root:[EXECUTE REPLICATION] Se actualizó el índice global con las tareas de replicación exitosa
INFO:root:[EXECUTE REPLICATION] Shard replicado exitosamente a 10.0.1.21
INFO:root:[EXECUTE REPLICATION] Replicando shard 48-71 de def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 desde 10.0.1.21 a 10.0.1.18
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre def09258c1e3a12a116ca85dc4477e11413167d9a062e370d8f2b921377e4ef9 con el range_id: 48-71
INFO:root:[EXECUTE REPLICATION] Se copió el índice global para tareas de replicación
INFO:root:[EXECUTE REPLICATION] Se actualizó el índice global con las tareas de replicación exitosa
INFO:root:[EXECUTE REPLICATION] Shard replicado exitosamente a 10.0.1.18
INFO:root:[EXECUTE REPLICATION] Replicando shard 44-88 de 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 desde 10.0.1.21 a 10.0.1.18
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 con el range_id: 44-88
INFO:root:[EXECUTE REPLICATION] Se copió el índice global para tareas de replicación
INFO:root:[EXECUTE REPLICATION] Se actualizó el índice global con las tareas de replicación exitosa
INFO:root:[EXECUTE REPLICATION] Shard replicado exitosamente a 10.0.1.18
INFO:root:[EXECUTE REPLICATION] Replicando shard 88-131 de 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 desde 10.0.1.21 a 10.0.1.18
INFO:root:[STORAGE MANAGER] Se va a escribir el shard...
INFO:root:[STORAGE MANAGER] Se creo el shard de nombre 19a7f1ef88853593938a7068a110a0cb0486514a3720296cf13dc966c5839fb7 con el range_id: 88-131
INFO:root:[EXECUTE REPLICATION] Se copió el índice global para tareas de replicación
INFO:root:[EXECUTE REPLICATION] Se actualizó el índice global con las tareas de replicación exitosa
INFO:root:[EXECUTE REPLICATION] Shard replicado exitosamente a 10.0.1.18
INFO:root:[EXECUTE REPLICATION] Ejecución de replicación completada
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 263 -> 264
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Nodo DB 10.0.1.20 removido de db_nodes
WARNING:root:[DETECT STATES] Nodo 10.0.1.20 detectado como DEAD
INFO:root:[DETECT STATES] Total de nodos muertos detectados: 1
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 1 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21'] (total: 1)
INFO:root:[MANAGE DB NODES] Faltan 1 nodos DB. Candidatos: ['10.0.1.22']
INFO:root:[MANAGE DB NODES] Nodos seleccionados para promoción: ['10.0.1.22']
INFO:root:[MANAGE DB NODES] Promoviendo nodo 10.0.1.22 a nodo DB...
INFO:root:[MANAGE DB NODES] Sincronizando 10.0.1.22 desde 10.0.1.21 (db_version: 0)
INFO:root:[MANAGE DB NODES] JSON obtenido de 10.0.1.21, tamaño del log: 14
INFO:root:[MANAGE DB NODES] Restaurando JSON remotamente en 10.0.1.22
INFO:root:[MANAGE DB NODES] JSON restaurado en 10.0.1.22, ejecutando operaciones pending...
INFO:root:[MANAGE DB NODES] Operaciones pending ejecutadas en 10.0.1.22
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22 sincronizado exitosamente con db_version=0
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22 promovido a nodo de base de datos
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 130]Sending heartbeat on term 133
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 265 -> 266
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=0, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
WARNING:root:[MANAGE DB NODES] Nodo 10.0.1.21 y líder 10.0.1.18 están desincronizados. 
db_version del nodo: 0 vs db_version del líder: 14 
task_id: d807acf6-9fd3-481e-a62d-7984bf85bfdb vs d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Sincronizando nodo 10.0.1.21 con 10.0.1.18...
INFO:root:[SYNC DB NODE] Sincronizando nodo DB 10.0.1.21 incrementalmente
INFO:root:[SYNC DB NODE] Se completaron todas las operaciones de sync en el nodo remoto
INFO:root:[SYNC DB NODE] Nodo DB 10.0.1.21 y lider 10.0.1.18 sincronizados exitosamente
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=0, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
WARNING:root:[MANAGE DB NODES] Nodo 10.0.1.22 y líder 10.0.1.18 están desincronizados. 
db_version del nodo: 0 vs db_version del líder: 14 
task_id: d807acf6-9fd3-481e-a62d-7984bf85bfdb vs d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Sincronizando nodo 10.0.1.22 con 10.0.1.18...
INFO:root:[SYNC DB NODE] Sincronizando nodo DB 10.0.1.22 incrementalmente
INFO:root:[SYNC DB NODE] Se completaron todas las operaciones de sync en el nodo remoto
INFO:root:[SYNC DB NODE] Nodo DB 10.0.1.22 y lider 10.0.1.18 sincronizados exitosamente
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 131]Sending heartbeat on term 134
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 267 -> 268
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 132]Sending heartbeat on term 135
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 269 -> 270
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 133]Sending heartbeat on term 136
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 271 -> 272
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 134]Sending heartbeat on term 137
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 273 -> 274
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 135]Sending heartbeat on term 138
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 275 -> 276
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 136]Sending heartbeat on term 139
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 277 -> 278
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 137]Sending heartbeat on term 140
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 279 -> 280
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 138]Sending heartbeat on term 141
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 281 -> 282
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 139]Sending heartbeat on term 142
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 283 -> 284
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 140]Sending heartbeat on term 143
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 285 -> 286
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 141]Sending heartbeat on term 144
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 287 -> 288
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 142]Sending heartbeat on term 145
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 289 -> 290
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 143]Sending heartbeat on term 146
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 291 -> 292
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 144]Sending heartbeat on term 147
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 293 -> 294
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 145]Sending heartbeat on term 148
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 295 -> 296
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 146]Sending heartbeat on term 149
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 297 -> 298
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 147]Sending heartbeat on term 150
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 299 -> 300
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 148]Sending heartbeat on term 151
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 301 -> 302
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 149]Sending heartbeat on term 152
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 303 -> 304
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 150]Sending heartbeat on term 153
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 305 -> 306
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 151]Sending heartbeat on term 154
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 307 -> 308
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 152]Sending heartbeat on term 155
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 309 -> 310
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 153]Sending heartbeat on term 156
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 311 -> 312
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 154]Sending heartbeat on term 157
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 313 -> 314
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 155]Sending heartbeat on term 158
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 315 -> 316
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 156]Sending heartbeat on term 159
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 317 -> 318
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 157]Sending heartbeat on term 160
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 319 -> 320
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 158]Sending heartbeat on term 161
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 321 -> 322
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 159]Sending heartbeat on term 162
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 323 -> 324
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 160]Sending heartbeat on term 163
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 325 -> 326
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 161]Sending heartbeat on term 164
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 327 -> 328
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 162]Sending heartbeat on term 165
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 329 -> 330
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 163]Sending heartbeat on term 166
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 331 -> 332
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 164]Sending heartbeat on term 167
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 333 -> 334
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 165]Sending heartbeat on term 168
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 335 -> 336
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 166]Sending heartbeat on term 169
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 337 -> 338
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 167]Sending heartbeat on term 170
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 339 -> 340
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 168]Sending heartbeat on term 171
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 341 -> 342
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 169]Sending heartbeat on term 172
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 343 -> 344
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 170]Sending heartbeat on term 173
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 345 -> 346
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 171]Sending heartbeat on term 174
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 347 -> 348
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 172]Sending heartbeat on term 175
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 349 -> 350
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 173]Sending heartbeat on term 176
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 351 -> 352
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 174]Sending heartbeat on term 177
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 353 -> 354
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 175]Sending heartbeat on term 178
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 355 -> 356
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 176]Sending heartbeat on term 179
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 357 -> 358
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 177]Sending heartbeat on term 180
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 359 -> 360
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 178]Sending heartbeat on term 181
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 361 -> 362
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 179]Sending heartbeat on term 182
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 363 -> 364
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 180]Sending heartbeat on term 183
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 365 -> 366
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 181]Sending heartbeat on term 184
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 367 -> 368
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 182]Sending heartbeat on term 185
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 369 -> 370
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 183]Sending heartbeat on term 186
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 371 -> 372
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 184]Sending heartbeat on term 187
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 373 -> 374
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 185]Sending heartbeat on term 188
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 375 -> 376
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 186]Sending heartbeat on term 189
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 377 -> 378
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 187]Sending heartbeat on term 190
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 379 -> 380
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 188]Sending heartbeat on term 191
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 381 -> 382
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 189]Sending heartbeat on term 192
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 383 -> 384
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 190]Sending heartbeat on term 193
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 385 -> 386
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 191]Sending heartbeat on term 194
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 387 -> 388
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 192]Sending heartbeat on term 195
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 389 -> 390
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 193]Sending heartbeat on term 196
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 391 -> 392
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 194]Sending heartbeat on term 197
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 393 -> 394
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 195]Sending heartbeat on term 198
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 395 -> 396
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 196]Sending heartbeat on term 199
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 397 -> 398
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 197]Sending heartbeat on term 200
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 399 -> 400
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 198]Sending heartbeat on term 201
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 401 -> 402
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 199]Sending heartbeat on term 202
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 403 -> 404
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 200]Sending heartbeat on term 203
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 405 -> 406
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 201]Sending heartbeat on term 204
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 407 -> 408
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 202]Sending heartbeat on term 205
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 409 -> 410
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 203]Sending heartbeat on term 206
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 411 -> 412
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 204]Sending heartbeat on term 207
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 413 -> 414
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 205]Sending heartbeat on term 208
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 415 -> 416
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 206]Sending heartbeat on term 209
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 417 -> 418
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 207]Sending heartbeat on term 210
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 419 -> 420
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 208]Sending heartbeat on term 211
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 421 -> 422
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 209]Sending heartbeat on term 212
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 423 -> 424
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 210]Sending heartbeat on term 213
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 425 -> 426
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 211]Sending heartbeat on term 214
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 427 -> 428
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 212]Sending heartbeat on term 215
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 429 -> 430
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 213]Sending heartbeat on term 216
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 431 -> 432
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 214]Sending heartbeat on term 217
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 433 -> 434
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 215]Sending heartbeat on term 218
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 435 -> 436
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 216]Sending heartbeat on term 219
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 437 -> 438
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 217]Sending heartbeat on term 220
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 439 -> 440
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 218]Sending heartbeat on term 221
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 441 -> 442
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 219]Sending heartbeat on term 222
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 443 -> 444
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 220]Sending heartbeat on term 223
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 445 -> 446
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 221]Sending heartbeat on term 224
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 447 -> 448
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 222]Sending heartbeat on term 225
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 449 -> 450
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 223]Sending heartbeat on term 226
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 451 -> 452
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 224]Sending heartbeat on term 227
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 453 -> 454
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 225]Sending heartbeat on term 228
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 455 -> 456
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 226]Sending heartbeat on term 229
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 457 -> 458
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 227]Sending heartbeat on term 230
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 459 -> 460
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 228]Sending heartbeat on term 231
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 461 -> 462
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 229]Sending heartbeat on term 232
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 463 -> 464
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 230]Sending heartbeat on term 233
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 465 -> 466
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 231]Sending heartbeat on term 234
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 467 -> 468
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 232]Sending heartbeat on term 235
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 469 -> 470
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 233]Sending heartbeat on term 236
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 471 -> 472
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 234]Sending heartbeat on term 237
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 473 -> 474
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 235]Sending heartbeat on term 238
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 475 -> 476
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 236]Sending heartbeat on term 239
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 477 -> 478
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 237]Sending heartbeat on term 240
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 479 -> 480
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 238]Sending heartbeat on term 241
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 481 -> 482
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 239]Sending heartbeat on term 242
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 483 -> 484
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 240]Sending heartbeat on term 243
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 485 -> 486
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 241]Sending heartbeat on term 244
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 487 -> 488
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 242]Sending heartbeat on term 245
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 489 -> 490
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 243]Sending heartbeat on term 246
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 491 -> 492
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 244]Sending heartbeat on term 247
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 493 -> 494
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 245]Sending heartbeat on term 248
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 495 -> 496
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 246]Sending heartbeat on term 249
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 497 -> 498
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 247]Sending heartbeat on term 250
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 499 -> 500
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 248]Sending heartbeat on term 251
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 501 -> 502
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
INFO:root:[MANAGE DB NODES] Líder 10.0.1.18: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.21: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Nodo 10.0.1.22: db_version=14, last_op_term=125, task_id=d807acf6-9fd3-481e-a62d-7984bf85bfdb
INFO:root:[MANAGE DB NODES] Gestión de nodos DB completada exitosamente
INFO:LeaderManager:[LEADER ON 10.0.1.18 MONITORING LOOP 249]Sending heartbeat on term 252
INFO:root:[UPDATE INDEX] Iniciando actualización del índice global
INFO:root:[UPDATE INDEX] Nodos activos detectados: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.22
INFO:root:[UPDATE INDEX] Nodo 10.0.1.22 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo remoto 10.0.1.21
INFO:root:[UPDATE INDEX] Nodo 10.0.1.21 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Obteniendo archivos del nodo local 10.0.1.18
INFO:root:[UPDATE INDEX] Nodo 10.0.1.18 procesado: 2 archivos
INFO:root:[UPDATE INDEX] Canciones eliminadas detectadas: ['afa46666a7a2a025147abc620fabe827d9194490059855d75a854b47847bc3ef']
INFO:root:[UPDATE INDEX] Índice global actualizado exitosamente. Versión: 503 -> 504
INFO:root:[UPDATE INDEX] Resumen: 3 nodos procesados, 0 errores
INFO:root:[DETECT STATES] Iniciando detección de cambios en estados de nodos
INFO:root:[DETECT STATES] Nodos activos actuales: 10.0.1.22, 10.0.1.21, 10.0.1.18
INFO:root:[DETECT STATES] Nodos conocidos anteriormente: 10.0.1.21, 10.0.1.20, 10.0.1.22, 10.0.1.19, 10.0.1.18
INFO:root:[DETECT STATES] No hay nodos nuevos o revividos
INFO:root:[DETECT STATES] Detección completada: 3 nodos ALIVE, 0 nuevos/RE-SPAWN, 0 DEAD
INFO:root:[MANAGE DB NODES] Iniciando gestión de nodos DB (k=3)
INFO:root:[MANAGE DB NODES] Nodos DB actuales: {'10.0.1.18', '10.0.1.21', '10.0.1.22'}
INFO:root:[MANAGE DB NODES] Nodos activos totales: {'10.0.1.22', '10.0.1.21', '10.0.1.18'}
INFO:root:[MANAGE DB NODES] Nodos DB activos (sin líder): ['10.0.1.21', '10.0.1.22'] (total: 2)
INFO:root:[MANAGE DB NODES] Nodos DB correctos: 3 de 3
INFO:root:[MANAGE DB NODES] Verificando sincronización de nodos DB
^Cadrian@yesi-VirtualBox:~/Escritorio/Spotify_Clone/code$ 
