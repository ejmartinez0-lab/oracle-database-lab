# Respuestas · Lab 6 · E014

## Partes A-C: rol operativo, parámetros y estados

### 1. ¿Cuántos errores ORA- tenía tu alert log en 24 h (Parte B) y a qué se debían? ¿Por qué ese número no es una alarma por sí solo?
Evidencia: docs/bitacora/lab6/evidencia/script/01-turno.script.log, ERRORES_ORA_24H = 4
Respuesta: En la Parte B salieron 4 errores ORA en las últimas 24 h y los 4 eran ORA-00800 ("soft external error, Set Priority Failed" de LGWR, traza FREE_lgwr_116.trc). Es ruido conocido de los contenedores Linux: Oracle no puede subir la prioridad de LGWR. El número solo no es una alarma porque hay que compararlo con una línea base y con la causa: 4 errores del mismo tipo conocido es lo normal en este entorno, pero si mañana fueran 40 o apareciera otro código, ahí sí habría que mirar. La lista de turno solo devuelve el recuento; soy yo quien lo compara con mi línea base.

### 2. ¿A qué hora empieza y cuánto dura la ventana de mantenimiento de un miércoles? ¿Qué tareas automáticas corren en ella?
Evidencia: docs/bitacora/lab6/evidencia/spool/*_01-automatizacion.spool.log, WEDNESDAY_WINDOW: freq=daily;byday=WED;byhour=22;byminute=0 (4 horas, TRUE)
Tareas AutoTask (STATUS ENABLED): auto optimizer stats collection, auto space advisor, sql tuning advisor
Respuesta: La ventana del miércoles empieza a las 22:00 y dura 4 horas, así que termina a las 02:00 del jueves. En ella corren las tres tareas de AutoTask que están habilitadas: la recolección automática de estadísticas del optimizador, el asesor de espacio (auto space advisor) y el asesor de tuning de SQL (sql tuning advisor). La ventana está marcada como TRUE, o sea que está activa y se repite todos los miércoles a esa hora. Oracle lanza estas tareas solo dentro de la ventana, sin que tenga que programarlas a mano.

### 3. Diferencia entre V$SPPARAMETER y V$PARAMETER tras el SCOPE=SPFILE. ¿Qué habría pasado en el siguiente reinicio sin el RESET?
Evidencia: docs/bitacora/lab6/evidencia/script/02-parametros.script.log, paso 5 (SPFILE 250, MEMORIA 200)
Respuesta: Tras ALTER SYSTEM SET db_files = 250 SCOPE=SPFILE, V$SPPARAMETER (el archivo) mostraba 250 con ISSPECIFIED=TRUE, mientras que V$PARAMETER (lo que usa la instancia en marcha) seguía en 200. Es así porque db_files es un parámetro estático y SCOPE=SPFILE solo escribe en el archivo, no toca la memoria. Sin el RESET, en el siguiente reinicio la instancia habría arrancado con db_files=250 sin que yo lo hubiera decidido en ese momento. El RESET quita la línea del SPFILE: en el paso 6 el valor volvió a "(sin fijar)" con ISSPECIFIED=FALSE, y la memoria no se tocó.

### 4. ¿Por qué RESET fue la vuelta atrás correcta para db_files y no lo habría sido para processes? Cita la línea de tu PFILE.
Evidencia: docs/bitacora/lab6/evidencia/config/20261207T000533Z_02-init_desde_spfile.ora
Respuesta: RESET no deshace al valor anterior: elimina la línea del SPFILE y el parámetro vuelve a su valor por defecto. Para db_files fue correcto porque no estaba fijado antes (en mi PFILE desde el SPFILE no hay ninguna línea db_files), así que quitar la línea lo deja exactamente como estaba. Con processes no habría sido correcto porque sí estaba fijado a mano: mi PFILE tiene la línea `*.processes=200`. Un RESET la quitaría y en el siguiente arranque Oracle usaría el valor por defecto, que no tiene por qué ser 200. La vuelta atrás correcta para processes es volver a poner el valor 200 que guarda la copia de seguridad del paso 2.

### 5. Tras el reinicio sin estado guardado, ¿qué error obtuvo C##OPS_RO y por qué la instancia decía Database opened?
Evidencia: docs/bitacora/lab6/evidencia/script/02-estados-pdb.script.log, paso 4 (ORA-01109; FREEPDB1 MOUNTED, sin estado guardado)
Respuesta: Tras el reinicio sin SAVE STATE, C##OPS_RO se encontró con un ORA-01109 ("database not open"), porque la PDB no se había abierto sola: la instancia estaba arriba y decía "Database opened" porque el CDB sí estaba abierto, pero FREEPDB1 se quedó en MOUNTED (sin estado guardado) y el servicio de la aplicación no estaba disponible. Es decir, "Database opened" a nivel de instancia no garantiza que mi PDB esté READ WRITE y lista para que se conecten los usuarios. Por eso hay que abrir la PDB a mano o usar SAVE STATE para que se abra sola en el siguiente arranque.
