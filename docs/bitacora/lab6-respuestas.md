# Respuestas · Lab 6 · E014

## Partes A-C: rol operativo, parámetros y estados

### 1. ¿Cuántos errores ORA- tenía tu alert log en 24 h (Parte B) y a qué se debían? ¿Por qué ese número no es una alarma por sí solo?
Evidencia: docs/bitacora/lab6/evidencia/script/20261206T235832Z_01-turno.script.log, ERRORES_ORA_24H = 4
Respuesta: En la Parte B salieron 4 errores ORA en las últimas 24 h y los 4 eran ORA-00800 ("soft external error, Set Priority Failed" de LGWR, traza FREE_lgwr_116.trc). Es ruido conocido de los contenedores Linux: Oracle no puede subir la prioridad de LGWR. El número solo no es una alarma porque hay que compararlo con una línea base y con la causa: 4 errores del mismo tipo conocido es lo normal en este entorno, pero si mañana fueran 40 o apareciera otro código, ahí sí habría que mirar. La lista de turno solo devuelve el recuento; soy yo quien lo compara con mi línea base.

### 2. ¿A qué hora empieza y cuánto dura la ventana de mantenimiento de un miércoles? ¿Qué tareas automáticas corren en ella?
Evidencia: docs/bitacora/lab6/evidencia/spool/*_01-automatizacion.spool.log, WEDNESDAY_WINDOW: freq=daily;byday=WED;byhour=22;byminute=0 (4 horas, TRUE)
Tareas AutoTask (STATUS ENABLED): auto optimizer stats collection, auto space advisor, sql tuning advisor
Respuesta: La ventana del miércoles empieza a las 22:00 y dura 4 horas, así que termina a las 02:00 del jueves. En ella corren las tres tareas de AutoTask que están habilitadas: la recolección automática de estadísticas del optimizador, el asesor de espacio (auto space advisor) y el asesor de tuning de SQL (sql tuning advisor). La ventana está marcada como TRUE, o sea que está activa y se repite todos los miércoles a esa hora. Oracle lanza estas tareas solo dentro de la ventana, sin que tenga que programarlas a mano.

### 3. Diferencia entre V$SPPARAMETER y V$PARAMETER tras el SCOPE=SPFILE. ¿Qué habría pasado en el siguiente reinicio sin el RESET?
Evidencia: docs/bitacora/lab6/evidencia/script/20261207T000531Z_02-parametros.script.log, paso 5 (SPFILE 250, MEMORIA 200)
Respuesta: Tras ALTER SYSTEM SET db_files = 250 SCOPE=SPFILE, V$SPPARAMETER (el archivo) mostraba 250 con ISSPECIFIED=TRUE, mientras que V$PARAMETER (lo que usa la instancia en marcha) seguía en 200. Es así porque db_files es un parámetro estático y SCOPE=SPFILE solo escribe en el archivo, no toca la memoria. Sin el RESET, en el siguiente reinicio la instancia habría arrancado con db_files=250 sin que yo lo hubiera decidido en ese momento. El RESET quita la línea del SPFILE: en el paso 6 el valor volvió a "(sin fijar)" con ISSPECIFIED=FALSE, y la memoria no se tocó.

### 4. ¿Por qué RESET fue la vuelta atrás correcta para db_files y no lo habría sido para processes? Cita la línea de tu PFILE.
Evidencia: docs/bitacora/lab6/evidencia/config/20261207T000533Z_02-init_desde_spfile.ora
Respuesta: RESET no deshace al valor anterior: elimina la línea del SPFILE y el parámetro vuelve a su valor por defecto. Para db_files fue correcto porque no estaba fijado antes (en mi PFILE desde el SPFILE no hay ninguna línea db_files), así que quitar la línea lo deja exactamente como estaba. Con processes no habría sido correcto porque sí estaba fijado a mano: mi PFILE tiene la línea `*.processes=200`. Un RESET la quitaría y en el siguiente arranque Oracle usaría el valor por defecto, que no tiene por qué ser 200. La vuelta atrás correcta para processes es volver a poner el valor 200 que guarda la copia de seguridad del paso 2.

### 5. Tras el reinicio sin estado guardado, ¿qué error obtuvo C##OPS_RO y por qué la instancia decía Database opened?
Evidencia: docs/bitacora/lab6/evidencia/script/20261207T000710Z_02-estados-pdb.script.log, paso 4 (ORA-01109; FREEPDB1 MOUNTED, sin estado guardado)
Respuesta: Tras el reinicio sin SAVE STATE, C##OPS_RO se encontró con un ORA-01109 ("database not open"), porque la PDB no se había abierto sola: la instancia estaba arriba y decía "Database opened" porque el CDB sí estaba abierto, pero FREEPDB1 se quedó en MOUNTED (sin estado guardado) y el servicio de la aplicación no estaba disponible. Es decir, "Database opened" a nivel de instancia no garantiza que mi PDB esté READ WRITE y lista para que se conecten los usuarios. Por eso hay que abrir la PDB a mano o usar SAVE STATE para que se abra sola en el siguiente arranque.

### 6.
En mi ejecución la sesión de la aplicación fue SID 210, SERIAL# 40167, SPID 151845 y evento PL/SQL lock timer, en el contenedor 3 (20261208T172508Z_03-sesiones.script.log). El SPID es un proceso de Linux dentro del contenedor, en estado S (sleeping), con 187 312 kB de memoria residente. USERNAME solo dice APP_ACADEMIA, igual para todas sus sesiones. MODULE (matriculas), ACTION (cierre-periodo) y CLIENT_IDENTIFIER (ana.garcia@ucam) añaden qué parte de la aplicación trabaja, qué tarea ejecuta y para quién; además el servicio academia_app dice por dónde entró.

### 7.
Antes de intervenir, la sesión 210 tenía una transacción con 1 bloque y 1 registro de undo, iniciada a las 17:25:08. Tras CANCEL SQL '210,40167' la consulta TRANSACCIONES_ABIERTAS_DE_LA_APP dio 1: se canceló la llamada en curso (ORA-01013 en la sesión) pero la transacción siguió abierta. Tras KILL SESSION '210,40167' IMMEDIATE (con ORA-00031, sesión marcada para terminar) el log muestra SESIONES_APP_VIVAS = 0, es decir, no queda sesión ni transacción de la aplicación. La fila 101 quedó ACTIVO porque el UPDATE sin confirmar se deshizo al terminar la sesión; terminar una sesión nunca confirma su trabajo.

### 8.
En mi imagen common_user_prefix es C##. Una cuenta común debe llevar ese prefijo (C##OPS_RO); APP_ACADEMIA es local (COMMON=NO) y por eso no lo lleva.

### 9.
Mis cifras (20261208T172738Z_04-tres-miradas.script.log):
- ALL_USERS: 37 (C##OPS_RO en raíz), 47 (C##OPS_RO en FREEPDB1), 47 (APP_ACADEMIA).
- ALL_TABLES de ADMIN_ACADEMIA: 0, 0 y 1.
- DBA_USERS: 37, 47 y ORA-00942.
- CDB_USERS: 37 (con_id 1) y 47 (con_id 3) en la raíz; solo 47 (con_id 3) en FREEPDB1; ORA-00942 para la aplicación.
- V$DATAFILE: 17, 10 y ORA-00942.
Diferencia: C##OPS_RO ve 37 usuarios en la raíz y 47 dentro de FREEPDB1 porque DBA_USERS muestra solo el contenedor actual; CDB_USERS desde la raíz suma ambos. La aplicación no tiene rol de catálogo, por eso las vistas DBA, CDB y V$ le dan ORA-00942, pero ve 1 tabla de ADMIN_ACADEMIA porque tiene permiso sobre ella.

### 10.
Según 20261208T172806Z_04-deltas.script.log, la carga costó 53 724 lecturas lógicas, 5 372 por recorrido, con 1,53 s de DB time, 1,56 s de DB CPU y 1,46 s de reloj (146 ejecuciones). DB time casi igual a DB CPU significa que la carga fue CPU y no esperó; la diferencia de 0,03 s es de medición. El acumulado (239,4 s de DB time en 2 480 minutos de arranque) no habría dicho esto sin restar dos fotos.

### 11.
TBS_ACADEMIA_HIST antes de la carga: asignado 10 MB, libre 3,9 MB, máximo 40 MB (20261208T172954Z_05-almacenamiento.script.log). Para alertar usaría el porcentaje sobre el máximo (15,16 %, 776 de 5 120 bloques), porque el asignado crece solo con AUTOEXTEND y el libre no cuenta lo que aún puede crecer. Es lo que miden los umbrales de MMON que dejé en 80 y 95.

### 12.
El INSERT lo ejecuté como SYS (script SYSDBA), pero el segmento es de CARGA_HIST, que no tenía cuota (ORA-01950); con 2 MB (MAX_BYTES 2097152) dio ORA-01536. Pagó la cuota el dueño. Ampliar el tablespace no habría resuelto el ORA-01536: tenía 3,9 MB libres y techo de 40 MB; faltaba permiso para usarlos.

### 13.
20261208T173007Z_05-resumable.script.log: la sentencia quedó SUSPENDED a las 17:30:08 por ORA-01536 (evento "statement suspended, wait error to be cleared") y se reanudó al ampliar la cuota a 30 MB unos 12 s después del lanzamiento (el script espera 12 s). La carga completa fue de 17:30:09 a 17:30:41 con 20 000 filas. El alert log dejó dos líneas de FREEPDB1(3): "statement in resumable session 'carga-historico' was suspended" y "...was resumed". No traen hora, por eso la duración exacta de la pausa es aproximada.

### 14.
Antes del DELETE: 20 000 filas, 2 944 bloques, 23 MB. Tras el DELETE de 18 000: 2 000 filas, 2 944 bloques, 23 MB. Tras SHRINK SPACE: 2 000 filas, 304 bloques, 2,4 MB, y cuota consumida de 2,4 MB (20261208T173041Z_05-hwm-shrink.script.log). El DELETE no devolvió espacio porque los bloques siguen por debajo de la marca de agua alta (HWM); SHRINK, con ROW MOVEMENT, movió las filas y bajó la HWM.

### 15.
Mi perfil DEFAULT: FAILED_LOGIN_ATTEMPTS 10, PASSWORD_LIFE_TIME 180, PASSWORD_GRACE_TIME 7, PASSWORD_LOCK_TIME 1, INACTIVE_ACCOUNT_TIME 365, reutilización UNLIMITED y PASSWORD_VERIFY_FUNCTION NULL (20261208T173250Z_06-gobierno-acceso.script.log). En PRF_PERSONAS: 3 intentos fallidos en vez de 10, porque una persona que se equivoca tres veces es raro y a partir de ahí puede ser alguien probando contraseñas; y función de verificación ora12c, porque DEFAULT no exige complejidad y con ella "corta" dio ORA-28003.

### 16.
Ana lee ACA_MATRICULAS (60 000 filas) y ACA_ESTUDIANTES (20 000) por el privilegio de esquema SELECT ANY TABLE ON SCHEMA ADMIN_ACADEMIA que tiene ROL_LECTURA_ACADEMIA, incluido en ROL_SECRETARIA_ACADEMIA. Al cambiar el nombre de un alumno obtuvo ORA-41900: missing UPDATE privilege on ADMIN_ACADEMIA.ACA_ESTUDIANTES, porque solo tiene UPDATE sobre la columna ESTADO.

### 17.
Con la columna nueva TELEFONO no se invalidó nada: Oracle guarda dependencias por columna y nadie la usaba. Al ampliar EMAIL_INSTITUCIONAL se invalidó solo V_CONTACTO_LAB6. Al ampliar NOMBRES se invalidaron V_ACTIVOS_LAB6 y F_TOTAL_ACTIVOS_LAB6, además de V_CONTACTO_LAB6, que ya estaba inválida. La cadena es la función sobre V_ACTIVOS_LAB6 y esta sobre ACA_EST_LAB6 (20261208T173535Z_07-objetos.script.log).

### 18.
No mejoraría: con la SGA al doble (3 072 MB) el DB time estimado es 0,9942 (menos de un 1 %) y las lecturas físicas bajan de 65 122 a 63 227; reducirla a la mitad sube el DB time a 1,0652 y las lecturas a 200 953. La PGA actual (512 MB) tiene 0 sobreasignaciones; por debajo, con 384 MB hay 25 y con 256 y 128 MB hay 47 (20261208T173541Z_07-memoria.script.log).

### 19.
247 lecturas lógicas para devolver 1 fila. Lo dice la línea FETCH de la traza (cr=247) y la columna query del tkprof (20261208T173552Z_07-adr-trazas.script.log).

### 20.
- INC-601: evidencia, SID 43 en enq: TX esperando al SID 18 (APP_ACADEMIA, cierre-periodo, 1 registro de undo); intervención, KILL SESSION '18,49214'; validación, diagnóstico sin esperas y alumno 101 ACTIVO.
- INC-602: evidencia, academia_app con ARRANCADO = NO con la base sana; intervención, DBMS_SERVICE.START_SERVICE; validación, app.sh por el servicio y paso 6 en SI.
- INC-603: evidencia, APP_ACADEMIA en LOCKED (manual, perfil con 10 intentos) y la nota del script de bajas; intervención, ALTER USER app_academia ACCOUNT UNLOCK; validación, app.sh y paso 7 vacío.

### 6.
En mi ejecución la sesión de la aplicación fue SID 210, SERIAL# 40167, SPID 151845 y evento PL/SQL lock timer, en el contenedor 3 (20261208T172508Z_03-sesiones.script.log). El SPID es un proceso de Linux dentro del contenedor, en estado S (sleeping), con 187 312 kB de memoria residente. USERNAME solo dice APP_ACADEMIA, igual para todas sus sesiones. MODULE (matriculas), ACTION (cierre-periodo) y CLIENT_IDENTIFIER (ana.garcia@ucam) añaden qué parte de la aplicación trabaja, qué tarea ejecuta y para quién; además el servicio academia_app dice por dónde entró.

### 7.
Antes de intervenir, la sesión 210 tenía una transacción con 1 bloque y 1 registro de undo, iniciada a las 17:25:08. Tras CANCEL SQL '210,40167' la consulta TRANSACCIONES_ABIERTAS_DE_LA_APP dio 1: se canceló la llamada en curso (ORA-01013 en la sesión) pero la transacción siguió abierta. Tras KILL SESSION '210,40167' IMMEDIATE (con ORA-00031, sesión marcada para terminar) el log muestra SESIONES_APP_VIVAS = 0, es decir, no queda sesión ni transacción de la aplicación. La fila 101 quedó ACTIVO porque el UPDATE sin confirmar se deshizo al terminar la sesión; terminar una sesión nunca confirma su trabajo.

### 8.
En mi imagen common_user_prefix es C##. Una cuenta común debe llevar ese prefijo (C##OPS_RO); APP_ACADEMIA es local (COMMON=NO) y por eso no lo lleva.

### 9.
Mis cifras (20261208T172738Z_04-tres-miradas.script.log):
- ALL_USERS: 37 (C##OPS_RO en raíz), 47 (C##OPS_RO en FREEPDB1), 47 (APP_ACADEMIA).
- ALL_TABLES de ADMIN_ACADEMIA: 0, 0 y 1.
- DBA_USERS: 37, 47 y ORA-00942.
- CDB_USERS: 37 (con_id 1) y 47 (con_id 3) en la raíz; solo 47 (con_id 3) en FREEPDB1; ORA-00942 para la aplicación.
- V$DATAFILE: 17, 10 y ORA-00942.
Diferencia: C##OPS_RO ve 37 usuarios en la raíz y 47 dentro de FREEPDB1 porque DBA_USERS muestra solo el contenedor actual; CDB_USERS desde la raíz suma ambos. La aplicación no tiene rol de catálogo, por eso las vistas DBA, CDB y V$ le dan ORA-00942, pero ve 1 tabla de ADMIN_ACADEMIA porque tiene permiso sobre ella.

### 10.
Según 20261208T172806Z_04-deltas.script.log, la carga costó 53 724 lecturas lógicas, 5 372 por recorrido, con 1,53 s de DB time, 1,56 s de DB CPU y 1,46 s de reloj (146 ejecuciones). DB time casi igual a DB CPU significa que la carga fue CPU y no esperó; la diferencia de 0,03 s es de medición. El acumulado (239,4 s de DB time en 2 480 minutos de arranque) no habría dicho esto sin restar dos fotos.

### 11.
TBS_ACADEMIA_HIST antes de la carga: asignado 10 MB, libre 3,9 MB, máximo 40 MB (20261208T172954Z_05-almacenamiento.script.log). Para alertar usaría el porcentaje sobre el máximo (15,16 %, 776 de 5 120 bloques), porque el asignado crece solo con AUTOEXTEND y el libre no cuenta lo que aún puede crecer. Es lo que miden los umbrales de MMON que dejé en 80 y 95.

### 12.
El INSERT lo ejecuté como SYS (script SYSDBA), pero el segmento es de CARGA_HIST, que no tenía cuota (ORA-01950); con 2 MB (MAX_BYTES 2097152) dio ORA-01536. Pagó la cuota el dueño. Ampliar el tablespace no habría resuelto el ORA-01536: tenía 3,9 MB libres y techo de 40 MB; faltaba permiso para usarlos.

### 13.
20261208T173007Z_05-resumable.script.log: la sentencia quedó SUSPENDED a las 17:30:08 por ORA-01536 (evento "statement suspended, wait error to be cleared") y se reanudó al ampliar la cuota a 30 MB unos 12 s después del lanzamiento (el script espera 12 s). La carga completa fue de 17:30:09 a 17:30:41 con 20 000 filas. El alert log dejó dos líneas de FREEPDB1(3): "statement in resumable session 'carga-historico' was suspended" y "...was resumed". No traen hora, por eso la duración exacta de la pausa es aproximada.

### 14.
Antes del DELETE: 20 000 filas, 2 944 bloques, 23 MB. Tras el DELETE de 18 000: 2 000 filas, 2 944 bloques, 23 MB. Tras SHRINK SPACE: 2 000 filas, 304 bloques, 2,4 MB, y cuota consumida de 2,4 MB (20261208T173041Z_05-hwm-shrink.script.log). El DELETE no devolvió espacio porque los bloques siguen por debajo de la marca de agua alta (HWM); SHRINK, con ROW MOVEMENT, movió las filas y bajó la HWM.

### 15.
Mi perfil DEFAULT: FAILED_LOGIN_ATTEMPTS 10, PASSWORD_LIFE_TIME 180, PASSWORD_GRACE_TIME 7, PASSWORD_LOCK_TIME 1, INACTIVE_ACCOUNT_TIME 365, reutilización UNLIMITED y PASSWORD_VERIFY_FUNCTION NULL (20261208T173250Z_06-gobierno-acceso.script.log). En PRF_PERSONAS: 3 intentos fallidos en vez de 10, porque una persona que se equivoca tres veces es raro y a partir de ahí puede ser alguien probando contraseñas; y función de verificación ora12c, porque DEFAULT no exige complejidad y con ella "corta" dio ORA-28003.

### 16.
Ana lee ACA_MATRICULAS (60 000 filas) y ACA_ESTUDIANTES (20 000) por el privilegio de esquema SELECT ANY TABLE ON SCHEMA ADMIN_ACADEMIA que tiene ROL_LECTURA_ACADEMIA, incluido en ROL_SECRETARIA_ACADEMIA. Al cambiar el nombre de un alumno obtuvo ORA-41900: missing UPDATE privilege on ADMIN_ACADEMIA.ACA_ESTUDIANTES, porque solo tiene UPDATE sobre la columna ESTADO.

### 17.
Con la columna nueva TELEFONO no se invalidó nada: Oracle guarda dependencias por columna y nadie la usaba. Al ampliar EMAIL_INSTITUCIONAL se invalidó solo V_CONTACTO_LAB6. Al ampliar NOMBRES se invalidaron V_ACTIVOS_LAB6 y F_TOTAL_ACTIVOS_LAB6, además de V_CONTACTO_LAB6, que ya estaba inválida. La cadena es la función sobre V_ACTIVOS_LAB6 y esta sobre ACA_EST_LAB6 (20261208T173535Z_07-objetos.script.log).

### 18.
No mejoraría: con la SGA al doble (3 072 MB) el DB time estimado es 0,9942 (menos de un 1 %) y las lecturas físicas bajan de 65 122 a 63 227; reducirla a la mitad sube el DB time a 1,0652 y las lecturas a 200 953. La PGA actual (512 MB) tiene 0 sobreasignaciones; por debajo, con 384 MB hay 25 y con 256 y 128 MB hay 47 (20261208T173541Z_07-memoria.script.log).

### 19.
247 lecturas lógicas para devolver 1 fila. Lo dice la línea FETCH de la traza (cr=247) y la columna query del tkprof (20261208T173552Z_07-adr-trazas.script.log).

### 20.
- INC-601: evidencia, SID 43 en enq: TX esperando al SID 18 (APP_ACADEMIA, cierre-periodo, 1 registro de undo); intervención, KILL SESSION '18,49214'; validación, diagnóstico sin esperas y alumno 101 ACTIVO.
- INC-602: evidencia, academia_app con ARRANCADO = NO con la base sana; intervención, DBMS_SERVICE.START_SERVICE; validación, app.sh por el servicio y paso 6 en SI.
- INC-603: evidencia, APP_ACADEMIA en LOCKED (manual, perfil con 10 intentos) y la nota del script de bajas; intervención, ALTER USER app_academia ACCOUNT UNLOCK; validación, app.sh y paso 7 vacío.

## Simulacro 1Z0-182
S1 B (Parte F) · S2 C (C) · S3 B (C) · S4 B y C (C) · S5 C (C) · S6 B (C) · S7 A (D) · S8 B (D) · S9 C (D) · S10 C (D) · S11 B (E) · S12 A y C (E) · S13 B (F) · S14 A y C (F) · S15 A y C (F) · S16 B (F) · S17 B (G) · S18 B (G) · S19 A y B (H) · S20 B (H) · S21 C (H) · S22 C (I)
