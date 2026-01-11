Leader manager indice relacionado a cuando se cayeron 2 nodos y se replico:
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

(...)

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

