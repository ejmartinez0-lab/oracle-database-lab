# Laboratorio 8 · Respuestas · E014

<!--
CÓMO SE RELLENA
- Copia este archivo como docs/bitacora/lab8-respuestas.md y pon tu código en el título.
- Responde con TUS números: cada respuesta cita el archivo de evidencia de donde sale (docs/bitacora/lab8/evidencia/...).
  Una cifra sin evidencia no puntúa. Las cifras del PPTX son de referencia: las tuyas serán parecidas, no iguales.
- 3 a 6 líneas por pregunta. No pegues salidas enteras: el archivo de evidencia ya las tiene.
- No borres los títulos: scripts/lab8/09-verificacion-final.sh comprueba que están todos.
-->

## Parte B · C01 · La sesión bloqueadora
1. En el árbol de `t8 bloqueos`, ¿quién bloqueaba, en qué estado (STATUS) y cuántos segundos llevaba así? ¿Cuántas sesiones esperaban y qué evento?

   Bloqueaba SID 216 (SERIAL# 48340), acción pantalla-ana, en estado INACTIVE y con 70 s de inactividad; las tres sesiones que esperaban (SID 18, 211 y 50) llevaban 63, 64 y 65 s en "enq: TX - row lock contention" (evidencia: 20261219T181207Z_C01_diagnosticar.txt).
   El recurso es TX 393223/1276 en X(6) con BLOCK=1 sobre la fila cuenta 1 (Ana), con la transacción iniciada a las 18:10:56 y 1 registro de undo (misma evidencia).
   Sé que está abandonado porque el bloqueador está INACTIVE y su última sentencia ya terminó: no está trabajando, solo retiene el bloqueo (misma evidencia).
2. ¿Por qué no se arregla subiendo el aislamiento ni reiniciando la base? ¿Qué hace MAX_IDLE_BLOCKER_TIME y qué valor pusiste?

   Subir el aislamiento no arregla nada porque el bloqueo TX en X(6) dura hasta el final de la transacción, y el aislamiento de las sesiones que esperan no cambia eso; reiniciar la base solo desharía la transacción de Ana (síntoma), no la causa (evidencia: 20261219T181207Z_C01_diagnosticar.txt).
   MAX_IDLE_BLOCKER_TIME afecta a sesiones bloqueadoras inactivas y, al cumplirse el plazo, las mata y deshace su transacción; puse max_idle_blocker_time = 5 (minutos) (evidencia: 20261219T181517Z_C01_solucionar.txt).
   Tras observar se devuelve a 0 en el aula (evidencia: 20261219T181619Z_C01_observar.txt).
   El KILL lo ejecuté a mano en TERMINAL 2 con ALTER SYSTEM KILL SESSION '216,48340' IMMEDIATE, así que no está en ningún archivo; con eso las tres transferencias avanzaron, la cuenta 1 acabó en 1015 (evidencia: 20261219T181601Z_C01_validar.txt y la salida de observar) y el -10 de Ana se deshizo con la sesión.

## Parte B · C02 · El interbloqueo (ORA-00060)
1. Copia las dos filas del grafo (*deadlock graph*) y explica qué tenía y qué pedía cada sesión.

   TX-00040011-0000044C-CE1992F3-00000000: bloqueador proceso 84, sesión 44, holds X, serial 28944. Esperador proceso 85, sesión 222, waits X, serial 52971.
   TX-0008001F-000004F9-CE1992F3-00000000: bloqueador proceso 85, sesión 222, holds X, serial 52971. Esperador proceso 84, sesión 44, waits X, serial 28944.
   En la primera fila, la sesión 44 tiene el recurso en X y la sesión 222 lo espera en X; en la segunda, la 222 tiene el recurso en X y la 44 lo espera en X (evidencia: 20261219T182557Z_C02_diagnosticar.txt).
   Las dos filas se cruzan: cada sesión tiene una cosa y espera la otra, y eso es el ciclo del deadlock; el alert log lo registra a las 18:24:21 con la traza FREE_ora_5185.trc (misma evidencia).
   Del grafo no asigno L1 ni L2: solo puedo afirmar lo de las sesiones 44 y 222, no cuál era cada lote (misma evidencia).
2. ¿Qué deshizo Oracle exactamente (la sentencia o la transacción)? ¿Por qué el orden fijo de bloqueo lo evita?

   Ojo: Oracle con ORA-00060 hace rollback de la sentencia víctima, no de toda la transacción; la transacción sigue abierta y luego el manejador WHEN OTHERS del lote (código en 20261219T182422Z_C02_provocar.txt) hace ROLLBACK explícito, INSERT, COMMIT y RAISE.
   En provocar, L1 recibe ORA-00060 a los 7,3 s y L2 termina a la vez; en entender (20261219T182533Z_C02_entender.txt) L1 queda con ORA-00060 y L2 con OK, con saldos 201=1020 y 202=980 y suma 2000.
   El orden fijo lo evita porque el cursor hace SELECT ... WHERE id_cuenta IN (p_origen, p_destino) ORDER BY id_cuenta FOR UPDATE, con el comentario "orden fijo: menor id primero": ambas transferencias piden primero la cuenta menor, así que una espera a la otra y no se quedan cada una con una fila esperando la otra (evidencia: 20261219T182825Z_C02_solucionar.txt).
   En validar salen 0 ORA-00060, 2 transferencias OK y 201=1010, 202=990 (evidencia: 20261219T182858Z_C02_validar.txt); en observar, L1 OK a las 18:28:55 y L2 OK a las 18:28:57, unos 2 s después porque L2 espera a que L1 confirme (evidencia: 20261219T182925Z_C02_observar.txt).

## Parte B · C03 · La clave ajena sin índice
1. ¿Qué evento y qué petición (REQUEST) tenía el DELETE en 26ai, y sobre qué tabla apuntaba ROW_WAIT_OBJ#?

   En 26ai el DELETE de bajas estaba ACTIVE en enq: TX - row lock contention desde hacía 87 s, y cafeteria estaba INACTIVE en SQL*Net message from client desde hacía 89 s (evidencia: 20261219T183437Z_C03_entender.txt).
   En diagnosticar, la sesión 176 (bajas) esperaba a la 53 (cafeteria); la 176 tiene su TX en X(6) y una segunda fila TX con REQUEST S(4), y la 53 tenía TM de CUENTA y de MOVIMIENTO en RX(3) y un TX en X(6), con ROW_WAIT_OBJ# apuntando a MOVIMIENTO y la cuenta 10003 con 0 movimientos (evidencia: 20261219T183501Z_C03_diagnosticar.txt).
   Sin índice en FK_MOV_CUENTA (MOVIMIENTO.ID_CUENTA → PK_CUENTA), el DELETE de la padre no puede comprobar si hay hijos sin esperar a toda transacción abierta en la hija; el TM RX(3) de cafeteria sobre MOVIMIENTO es solo la pista de que tiene un INSERT abierto en la hija (misma evidencia).
   En 26ai eso se ve como una petición S(4) sobre el TX de esa transacción, y en versiones anteriores la misma causa se veía como enq: TM - contention (misma evidencia).
2. Tiempo del DELETE antes y después del índice. ¿Por qué creaste el índice ONLINE?

   Antes, la baja llevaba 87 s esperando en entender y seguía esperando en diagnosticar, sin terminar (evidencia: 20261219T183437Z_C03_entender.txt y 20261219T183501Z_C03_diagnosticar.txt).
   Después, con el INSERT de la cafetería todavía abierto, Elapsed: 00:00:00.00 y 0 sesiones esperando (evidencia: 20261219T183622Z_C03_validar.txt).
   Creé el índice ONLINE (CREATE INDEX u8.ix_mov_cuenta ON u8.movimiento (id_cuenta) ONLINE, Elapsed: 00:00:01.27, COLUMN_POSITION 1) para no bloquear el DML mientras se construye (evidencia: 20261219T183540Z_C03_solucionar.txt).
   ONLINE no bloquea el DML mientras se construye, pero espera a que terminen las transacciones que ya estaban abiertas (evidencia: 20261219T183642Z_C03_observar.txt); por eso el kit terminó las dos sesiones antes de crearlo (evidencia: 20261219T183540Z_C03_solucionar.txt).
   La segunda FK sin índice SYS_C009167 (CUENTA.ID_CLIENTE) no causó este bloqueo, pero conviene indexarla si CLIENTE recibe DELETE o cambios de clave (evidencia: 20261219T183501Z_C03_diagnosticar.txt).

## Parte B · C04 · La actualización perdida
1. Saldo esperado y saldo obtenido. Dibuja (en texto) la secuencia de lecturas y escrituras que pierde el ingreso.

   El saldo esperado era 1300 y el obtenido 1200: se perdió un ingreso de 100, sin error ni espera (evidencia: 20261219T184234Z_C04_entender.txt).
   Secuencia en texto: I1 empieza a 0,7 s y lee 1000; I2 empieza a 1,3 s y lee 1000 (I1 aún no ha confirmado); I1 termina a 1,7 s; I3 empieza a 1,8 s y lee 1100 (ya ve lo de I1, no lo de I2); I2 termina a 2,3 s y escribe 1100 (1000 + 100), el mismo valor que ya había, por eso su ingreso no suma; I3 termina a 2,9 s y escribe 1200.
   Por eso el final es 1200 y no 1300: I2 leyó antes de que I1 confirmara y luego sobrescribió con v_saldo + p_importe calculado sobre 1000 (evidencia: 20261219T184308Z_C04_diagnosticar.txt).
   El diagnóstico lo confirma: ESPERANDO_TX = 0, el código lee sin FOR UPDATE y escribe v_saldo + p_importe; ORA_ROWSCN es 7392535 con cambio a las 18:42:31, que corresponde al último cambio, el de I3 (misma evidencia).
2. Compara SELECT ... FOR UPDATE, UPDATE atómico y control optimista con versión: qué ganas y qué pierdes con cada uno.

   FOR UPDATE (pesimista): serializa la fila y evita el lost update, pero hace esperar; en tu validar los tres ingresos tardan 4 s porque se serializan, y vale cuando hay que leer para decidir antes de escribir (evidencia: 20261219T184400Z_C04_solucionar.txt y 20261219T184425Z_C04_validar.txt).
   UPDATE atómico (SET saldo = saldo + x sin lectura previa): no pierde actualizaciones porque bloquea la fila solo durante la sentencia, así que la espera es mínima; solo vale si no hay que decidir con el valor leído, por ejemplo validar un límite antes de sumar (evidencia: 20261219T184446Z_C04_observar.txt, que lista las tres curas).
   Control optimista con VERSION (WHERE version = :v_leida): no mantiene bloqueos largos y detecta el conflicto cuando 0 filas se actualizan, pero la aplicación tiene que reintentar y añadir la columna VERSION (evidencia: 20261219T184446Z_C04_observar.txt, para la lista de curas y la condición WHERE version = :v_leida).

## Parte B · C09 · ORA-00054 y la cola de pagos
1. ¿Qué sesión, MODULE/ACTION y modo (LOCKED_MODE) tenía la tabla cuando falló el ALTER TABLE? ¿Cuánto valía DDL_LOCK_TIMEOUT?

El ALTER TABLE falló con ORA-00054 sobre un bloqueo TM (recurso 76888, "Table"), porque el DDL necesita la tabla en exclusiva y no pudo esperar: ddl_lock_timeout valía 0, así que no espera ni un segundo (evidencia: 20261219T191107Z_C09_entender.txt y 20261219T191109Z_C09_diagnosticar.txt).
La tabla la tenía el SID 176, MODULE L8-C09, ACTION cobros, en estado INACTIVE desde hacía 7 s y con PAGO_PENDIENTE en modo RX(3); ese RX(3) es lo que impide el TM exclusivo del ALTER (evidencia: 20261219T191109Z_C09_diagnosticar.txt).
El SELECT ... FOR UPDATE NOWAIT también falló al instante, con ORA-00054 y ORA-40097 y el XID 7.11.1096 (evidencia: 20261219T191107Z_C09_entender.txt).
Para encontrar al bloqueador, el propio mensaje de ORA-00054 da el recurso (aquí 458763 y 1096 para el TX, y 76888 y 0 para la tabla) y con eso se cruza con GV$LOCK y GV$SESSION (misma evidencia).
2. ¿Qué filas cogió el segundo cobrador con SKIP LOCKED y cuántos segundos esperó el ALTER TABLE con DDL_LOCK_TIMEOUT = 60? ¿Qué diferencia hay entre NOWAIT, WAIT n y SKIP LOCKED?

El segundo cobrador con SKIP LOCKED cogió los pagos 3, 4, 5 y 6 (importes 30, 40, 50 y 60), y se saltó el 1 y el 2 que tenía reservados la sesión de cobros (evidencia: 20261219T191119Z_C09_solucionar.txt).
El ALTER TABLE con ddl_lock_timeout = 60 esperó 5,25 s (Elapsed: 00:00:05.25) hasta que el cobro cerró su sesión, y entonces terminó con "Table altered" (misma evidencia).
Con mis palabras: NOWAIT falla al instante si la fila está ocupada; WAIT n espera hasta n segundos y si no la consigue falla; SKIP LOCKED no espera, simplemente salta las filas ocupadas y sigue con las libres, que es lo que quiere una cola de trabajo (evidencia: 20261219T191124Z_C09_observar.txt).
Ojo con no mezclarlos: NOWAIT, WAIT n y SKIP LOCKED son cláusulas de SELECT ... FOR UPDATE; el tiempo de espera del DDL es otro parámetro aparte, ddl_lock_timeout, que se pone en la sesión del script de mantenimiento (evidencia: 20261219T191124Z_C09_observar.txt).

## Parte B · C13 · SAVEPOINT y LOCK TABLE
1. Saldos de 501, 502 y 503 antes y después del arreglo. ¿Qué deshace ROLLBACK TO SAVEPOINT, qué deja y por qué la transacción sigue abierta?

   Antes del arreglo, tras el fallo, los saldos quedan 501=1000, 502=1000 y 503=0; después del arreglo quedan 501=900, 502=1100 y 503=0, con la comisión pendiente registrada (evidencia: 20261219T174608Z_C13_entender.txt y 20261219T174830Z_C13_validar.txt).
   En el diagnóstico, ROLLBACK TO SAVEPOINT antes_destino deshace el UPDATE posterior al savepoint (el +100 a 502) y conserva el -100 de 501: 501=900 y 502=1000 (evidencia: 20261219T174702Z_C13_diagnosticar.txt, bloque 1).
   La transacción sigue abierta porque ROLLBACK TO solo rebobina hasta el savepoint, no cierra la transacción; LOCAL_TRANSACTION_ID devuelve 9.6.1303 y no "(ninguna)", lo que demuestra que sigue activa (misma evidencia).
   La transacción termina de verdad con COMMIT o con ROLLBACK sin TO; en el procedimiento corregido se hace ROLLBACK TO antes_comision, se inserta en pago_pendiente y luego COMMIT, dando PAGO OK (evidencia: 20261219T174738Z_C13_solucionar.txt).
2. ¿Por qué S2, que ya esperaba la fila 502, siguió esperando tras el ROLLBACK TO, y S3 sí la obtuvo? ¿Qué modo TM tenía la tabla y por qué SHARE NOWAIT dio ORA-00054 y ROW SHARE no?

   S2 es SID 44 y S1 es SID 176; S2 aparece esperando "enq: TX - row lock contention" con blocking_session 176 (evidencia: 20261219T174702Z_C13_diagnosticar.txt, bloque 2).
   El matiz técnico: tras ROLLBACK TO SAVEPOINT antes_destino, la fila 502 ya no tiene el bloqueo de S1, pero S2 sigue en la cola de espera de la transacción de S1, no de la fila; por eso no avanza hasta el ROLLBACK de S1 en el segundo 11,3 (misma evidencia y teoría de 20261219T174856Z_C13_observar.txt).
   S3 sí obtiene la fila 502 al instante con SELECT ... FOR UPDATE NOWAIT porque llega cuando la fila ya está libre; no es solo "por ser sesión nueva", sino porque S2 espera a la transacción de S1 y S3 pide la fila directamente (misma evidencia).
   Durante el UPDATE, V$LOCK muestra para CUENTA un TM en LMODE=RX(3) de SID 176; RX convive con RS(2) ROW SHARE pero choca con S(4) SHARE, por eso SHARE NOWAIT da ORA-00054 y ROW SHARE NOWAIT funciona (evidencia: 20261219T174702Z_C13_diagnosticar.txt, bloque 3 y 20261219T174856Z_C13_observar.txt).

## Parte B · C14 · Lectura consistente del cuadre
1. DIFERENCIA con READ COMMITTED, con SERIALIZABLE y con READ ONLY. ¿Por qué cambia, si cada consulta es consistente por sí sola?

Con READ COMMITTED, DIFERENCIA=500 (evidencia: 20261219T191919Z_C14_entender.txt); con SERIALIZABLE, DIFERENCIA=0 (evidencia: 20261219T191925Z_C14_diagnosticar.txt); con READ ONLY, DIFERENCIA=0 en el informe corregido (evidencia: 20261219T191932Z_C14_validar.txt; en diagnosticar solo se prueba que prohíbe escribir y ahí no sale la DIFERENCIA).
Cambia porque READ COMMITTED da una foto por sentencia: cada SELECT ve lo confirmado al empezar esa sentencia, así que dos consultas de la misma transacción pueden ver cosas distintas y la DIFERENCIA sale 500 (evidencia: 20261219T191919Z_C14_entender.txt).
SERIALIZABLE y READ ONLY dan una foto de toda la transacción: todas las consultas ven lo confirmado al inicio, así que la DIFERENCIA es 0 (evidencia: 20261219T191925Z_C14_diagnosticar.txt y 20261219T191932Z_C14_validar.txt).
Cada consulta es consistente por sí sola en los tres niveles; lo que cambia es si la foto es por sentencia o por transacción (misma evidencia).
2. ¿Qué error dio el UPDATE dentro de READ ONLY? ¿Qué precio tiene alargar una transacción de solo lectura (piensa en el undo y en ORA-01555)?

El UPDATE dentro de READ ONLY dio ORA-01456: may not perform insert, delete, update operation inside a READ ONLY transaction (evidencia: 20261219T191925Z_C14_diagnosticar.txt).
El precio de alargar la transacción es el undo: la foto del inicio se reconstruye con undo, y en mi caso undo_tablespace = UNDOTBS1 y undo_retention = 900 (misma evidencia).
Si la transacción es muy larga y ese undo ya se reutilizó, la foto antigua ya no se puede reconstruir y da ORA-01555, como en C05 (evidencia: 20261219T191934Z_C14_observar.txt).
En mi caso el ingreso de 500 se mantuvo y la cuenta 1 queda en 1500 con 0 sesiones esperando, lo que demuestra que el informe no bloqueó al escritor (evidencia: 20261219T191932Z_C14_validar.txt).

## Parte C · C05 · ORA-01555
1. Tamaño del undo, AUTOEXTENSIBLE, UNDO_RETENTION y a qué segundo falló el informe. ¿Qué dicen MAXQUERYLEN y SSOLDERRCNT de V$UNDOSTAT?
2. ¿Quién sufre el error y quién lo provoca? ¿Por qué RETENTION GUARANTEE no es gratis?

PREGUNTA 1
En mi caso el undo es UNDO_L8 de 10 MB, con AUT NO y MAX_MB 0, y undo_retention está en 900 s (evidencia: 20261219T194848Z_C05_diagnosticar.txt). Ese 900 s es un objetivo que Oracle intenta respetar, pero con 10 MB que no pueden crecer no se puede sostener: en cuanto el escritor necesita reutilizar undo para seguir trabajando lo hace, y la imagen vieja que el lector necesitaba se pierde.
El informe falló con ORA-01555, con Elapsed 00:00:20.30 y tras leer 1 fila, sobre el segmento `_SYSSMU16_1491473392$` (evidencia: 20261219T194846Z_C05_entender.txt); la hora del alert log, las 19:48:46, sale de mi consulta al alert log en 20261219T194848Z_C05_diagnosticar.txt.
En mi consulta a V$UNDOSTAT, franja 19:44–19:48, SSOLDERRCNT vale 1, NOSPACEERRCNT vale 0 y UNDOBLKS vale 6368 (evidencia: 20261219T194848Z_C05_diagnosticar.txt); SSOLDERRCNT cuenta los ORA-01555 del lector y NOSPACEERRCNT los del escritor, que aquí no saltó.
MAXQUERYLEN vale 0 en mi salida, así que no sirvió para medir esos 20 s, y TUNED_UNDORETENTION marca 24 s en esa franja (evidencia: 20261219T194928Z_C05_observar.txt).

PREGUNTA 2
En mi caso el que sufre es el lector, el informe, que falló con ORA-01555; los que lo provocan son los escritores, los lotes, que terminaron bien en 4,21 s (evidencia: 20261219T194846Z_C05_entender.txt).
La razón es que sus commits liberan el undo, y la lectura consistente del informe necesitaba justo ese undo; por eso confirmar más a menudo, lejos de ayudar, lo empeora.
En mi diagnóstico el undo estaba casi todo UNEXPIRED, unos 9 MB de 10 (evidencia: 20261219T194848Z_C05_diagnosticar.txt).
Sobre RETENTION GUARANTEE: no es gratis porque con GUARANTEE Oracle no reutiliza el undo UNEXPIRED, el lector gana, pero al escritor le puede faltar espacio y recibir ORA-30036, que es el caso C06; en mi caso el fichero es fijo, así que la retención es un objetivo que Oracle no asegura (esto es razonamiento mío, no lo saco de la columna RETENTION de mi diagnóstico).
Con el arreglo de 200 MB con autoextensión y undo_retention de 1800 s, validar dio INFORME OK con 200000 filas leídas y tres OK (evidencia: 20261219T194854Z_C05_solucionar.txt y 20261219T194919Z_C05_validar.txt).

## Parte C · C06 · ORA-30036
1. Bloques y MB de undo que necesitaba la carga (USED_UBLK) y tamaño del undo cuando falló.
2. ¿Qué pasaría con la atomicidad si partieras la carga en lotes con COMMIT? ¿Cuándo lo aceptarías?

PREGUNTA 1
En mi caso la carga necesitaba 5651 bloques y 44.1 MB de undo, con 200000 rows updated, y esa cifra sale ya con el undo ampliado (evidencia: 20261219T195627Z_C06_validar.txt).
Cuando falló, el undo era UNDO_L8 de 10 MB y AUT NO (evidencia: 20261219T195610Z_C06_provocar.txt y 20261219T195614Z_C06_diagnosticar.txt), así que necesitaba más de cuatro veces el espacio disponible.
El fallo fue ORA-30036: unable to extend segment by 8 in undo tablespace 'UNDO_L8', con Elapsed 00:00:01.29 (evidencia: 20261219T195613Z_C06_entender.txt).
Ese error quiere decir que el tablespace de undo se quedó sin sitio para crecer y la sentencia no pudo reservar más; lo que haría es darle más espacio al tablespace o esperar a que las transacciones abiertas confirmen para liberar (fuente: [docs.oracle.com/error-help/db/ora-30036/](https://docs.oracle.com/error-help/db/ora-30036/)).
En diagnosticar vi UNEXPIRED 8.4 MB y EXPIRED 0.6 MB, y en V$UNDOSTAT franja 19:54: UNDOBLKS 1006, ORA_01555 0 y SIN_ESPACIO 1 (evidencia: 20261219T195614Z_C06_diagnosticar.txt); la fila de las 19:44 que sale en la misma consulta (10931 bloques y un ORA_01555) la descarto porque corresponde a la franja del caso C05, no a esta carga.

PREGUNTA 2
En mi caso la sentencia falló y se deshizo entera con ROLLBACK y Rollback complete, así que no quedó nada a medias (evidencia: 20261219T195613Z_C06_entender.txt).
Si partiera la carga en lotes con COMMIT, cada lote sería una transacción distinta: si uno falla, los anteriores ya están confirmados y la carga queda a medias, perdiendo la atomicidad.
Un ejemplo de cuándo lo aceptaría: trocear mi carga de 200000 filas por rangos de ID_MOV (por ejemplo de 10000 en 10000), llevando en una tabla de control el último rango confirmado, de forma que si un lote falla sé exactamente por dónde iba y puedo reanudar sin duplicar; solo tendría sentido si no necesito que toda la carga cambie a la vez.
Además, UNDO_L8 figura como NOGUARANTEE (evidencia: 20261219T195614Z_C06_diagnosticar.txt), y como retiene observar, el COMMIT por lotes traslada el problema a los lectores con ORA-01555 (evidencia: 20261219T195630Z_C06_observar.txt); es lo mismo que vimos en C05: confirmar más a menudo libera undo antes y perjudica a quien está leyendo.

## Parte C · C12 · Recuperación de la instancia
1. ¿Qué valores tenían las cuentas 1 y 2 tras la caída y por qué una sobrevive y la otra no? Copia las líneas del alert log que lo prueban.
2. ¿Qué parte hace el roll forward (redo) y qué parte el rollback (undo)? ¿Por qué no hubo que restaurar nada?

**Respuesta 1.** Tras la caída, la cuenta 1 quedó en 1111 y la cuenta 2 en 1000 (evidencia: `20261219T200441Z_C12_validar.txt`). La cuenta 1 sobrevive porque su cambio se confirmó con COMMIT antes de la caída: el log writer fuerza el redo a disco aunque los bloques de datos todavía no se hayan escrito. La cuenta 2 no sobrevive porque el cambio a 2222 no tenía COMMIT y, al abrir, la instancia lo trata como una transacción activa y lo revierte (evidencia: `20261219T200443Z_C12_observar.txt`). El alert log lo prueba con estas líneas del 2026-12-19 (evidencia: `20261219T200437Z_C12_solucionar.txt`):

- `20:04:29 Started redo application at`
- `20:04:29 Completed redo application of 9.12MB`
- `20:04:30 Completed crash recovery at`

Demuestran que la instancia se recuperó sola al abrir, sin intervención mía.

**Respuesta 2.** El roll forward es la fase de «redo application»: reaplicó 9.12 MB de redo, rehaciendo todos los cambios, también los no confirmados, para dejar los ficheros de datos en el estado del momento de la caída (evidencia: `20261219T200437Z_C12_solucionar.txt`). El rollback es el undo: después deshace lo que no tenía COMMIT, en mi caso el 2222 de la cuenta 2 (evidencia: `20261219T200443Z_C12_observar.txt`). No hubo que restaurar nada porque los ficheros de datos, los redo logs y el undo estaban intactos, y los redo logs en línea contenían todo lo necesario. Fue una recuperación de instancia, automática al abrir, y no una recuperación de medios con copias de seguridad.

## Parte C · C15 · Flashback, undo temporal y cambio de undo
1. SCN anotado, filas de la cuenta 77 antes del borrado, después y recuperadas con AS OF SCN. ¿Hasta cuándo habrías podido recuperarlas?
2. Redo generado por la carga en la tabla temporal con TEMP_UNDO_ENABLED = FALSE y = TRUE. Al cambiar UNDO_TABLESPACE, ¿qué estado tenían los segmentos del undo antiguo y del nuevo?

**Respuesta 1.** Anoté el SCN 8405665, con 20 filas en la cuenta 77 antes del borrado, 0 después y 20 recuperadas al consultar con `AS OF SCN 8405665` (evidencia: `20261219T201745Z_C15_provocar.txt`, `20261219T201747Z_C15_entender.txt` y `20261219T201812Z_C15_diagnosticar.txt`). La recuperación fue una consulta flashback que lee el undo: no restauré copias, y además la base está en NOARCHIVELOG y no había copia que restaurar (evidencia: `20261219T201747Z_C15_entender.txt`). El plazo para haber podido recuperarlas lo marca `undo_retention`, 900 s (15 minutos), pero es un objetivo y no una garantía: si el undo se sobrescribe antes de ese plazo, la consulta falla con ORA-01555, y solo `GUARANTEE` lo protege (evidencia: `20261219T201812Z_C15_diagnosticar.txt` y `20261219T201841Z_C15_observar.txt`). Tras recuperar, `validar` confirmó las 20 filas (evidencia: `20261219T201837Z_C15_solucionar.txt` y `20261219T201839Z_C15_validar.txt`).

**Respuesta 2.** Con `TEMP_UNDO_ENABLED = FALSE` la carga de 20 000 filas en la tabla temporal generó 124 748 bytes de redo, y con `TRUE` solo 280 bytes (evidencia: `20261219T201812Z_C15_diagnosticar.txt`). La razón es que con `TRUE` el undo de la tabla temporal va a TEMP y casi no pasa por el redo, así que la diferencia es enorme. Al cambiar `UNDO_TABLESPACE`, `UNDOTBS1` quedó en `OFFLINE` con 10 segmentos y `UNDO_L8B` en `ONLINE` con 10 segmentos (evidencia: `20261219T201812Z_C15_diagnosticar.txt`). El estado era `OFFLINE` y no `PENDING OFFLINE` porque no había transacciones activas en el undo antiguo; si las hubiera habido, el antiguo se habría quedado en `PENDING OFFLINE` hasta que terminaran. Solo hay un undo activo por instancia o PDB.

## Parte D · Incidente 1 · INC-801
- **Síntoma (con números):** Las transferencias de la cuenta 114 no terminaban. Había 3 sesiones (51, 56 y 222) esperando `enq: TX - row lock contention` sobre `CUENTA`, y el saldo seguía en 1000 en lugar de 1015 (evidencia: `20261219T213705Z_INC-801_romper.txt` y `20261219T213818Z_INC-801_diagnosticar.txt`).
- **Pasos del PB-8 seguidos (herramientas y vistas):** Ejecuté `t8 bloqueos`, que muestra el árbol de bloqueos con las vistas de sesiones. La raíz era la sesión 211,29976, `INACTIVE` desde hacía 78 s, con la acción `pantalla`, y le esperaban las 3 sesiones. Después ejecuté `t8 parametros` y vi `max_idle_blocker_time = 0` (evidencia: `20261219T213819Z_INC-801_parametros.txt`).
- **Causa raíz:** Una sesión de pantalla abrió una transacción con un UPDATE sobre la cuenta 114 y se quedó inactiva sin COMMIT ni ROLLBACK. Mantenía el bloqueo de fila y las tres transferencias esperaban. Nada la terminaba, porque `max_idle_blocker_time` estaba en 0, es decir, desactivado.
- **Arreglo aplicado (órdenes exactas) y por qué ese:** Primero terminé al bloqueador con `t8 matar 211` (evidencia: `20261219T213854Z_INC-801_matar.txt`; su transacción se deshace y las tres transferencias se confirman). Después, en la PDB, ejecuté `ALTER SESSION SET CONTAINER = FREEPDB1;` y `ALTER SYSTEM SET max_idle_blocker_time = 5 SCOPE=BOTH;`. Matar la sesión resuelve este caso, pero el parámetro evita el siguiente. En una ejecución anterior del mismo incidente, la sesión inactiva ya había desaparecido al fijar el límite, es decir, Oracle la terminó por su cuenta. No tengo capturado el alert log que lo demuestre.
- **Verificación (archivo de evidencia con todo OK):** `20261219T213915Z_INC-801_verificar.txt`: 0 sesiones esperando, saldo 1015 y `MAX_IDLE_BLOCKER_TIME` = 5 minutos. El árbol de bloqueos quedó vacío (evidencia: `20261219T213912Z_INC-801_despues.txt`).
- **Prevención (qué evitaría que se repita) y qué precio aceptas:** Dejar `max_idle_blocker_time = 5` de forma permanente en la PDB. El precio es que una sesión legítima que se quede más de 5 minutos inactiva con filas bloqueadas será terminada y perderá su transacción, así que la aplicación debe saber reconectar y repetir.

## Parte D · Incidente 2 · INC-804
- **Síntoma (con números):** Los informes de cierre tardaban hasta 34 minutos (unos 2040 s) con una retención del undo de solo 300 s, así que corrían el riesgo de fallar con ORA-01555 (evidencia: `20261219T214005Z_INC-804_romper.txt`).
- **Pasos del PB-8 seguidos (herramientas y vistas):** Ejecuté `t8 undo`, que combina `V$PARAMETER`, `DBA_TABLESPACES`, `DBA_DATA_FILES`, `DBA_UNDO_EXTENTS` y `V$UNDOSTAT`. Vi `undo_retention = 300`, `undo_tablespace = UNDO_L8` con 10 MB, no autoextensible (`MAX_MB` 0) y `NOGUARANTEE`. En `V$UNDOSTAT`, la retención ajustada llegó a bajar a 109 s en la ventana 21:14-21:24, con 0 errores ORA-01555 y ORA-30036 (evidencia: `20261219T214005Z_INC-804_diagnosticar.txt`).
- **Causa raíz:** Alguien «optimizó» el undo de la PDB: un tablespace de 10 MB fijos y una retención de 300 s, muy por debajo de los 2040 s del informe. Con un undo tan pequeño, el undo necesario para la lectura consistente se reutiliza antes de que el informe termine.
- **Arreglo aplicado (órdenes exactas) y por qué ese:** En FREEPDB1 ejecuté `ALTER DATABASE DATAFILE '/opt/oracle/product/26ai/dbhomeFree/dbs/undo_l8_01.dbf' AUTOEXTEND ON NEXT 10M MAXSIZE 1G;`, luego el mismo fichero con `RESIZE 200M;` y por último `ALTER SYSTEM SET undo_retention = 2400 SCOPE=BOTH;`. Fijé 2400 s porque cubre los 34 min (2040 s) con margen, y el undo autoextensible deja que el tablespace crezca cuando haga falta.
- **Verificación (archivo de evidencia con todo OK):** `20261219T214100Z_INC-804_verificar.txt`: el informe de cierre termina leyendo 200000 filas con los lotes en marcha, `UNDO_RETENTION` = 2400 s y el undo es autoextensible. `UNDO_L8` queda en 200 MB con máximo de 1024 MB (evidencia: `20261219T214032Z_INC-804_despues.txt`).
- **Prevención (qué evitaría que se repita) y qué precio aceptas:** Mantener `undo_retention` por encima del informe más largo y el undo autoextensible con un tope, no fijo y pequeño. El precio es más espacio en disco, hasta 1 GB, y no usé `GUARANTEE` porque podría hacer fallar a los DML si el undo se llena.

## Parte E · Reflexión
1. De los once casos ★, ¿cuál se parece más a algo que hayas visto en una aplicación real o en tus prácticas? ¿Qué harías distinto ahora?
2. Un caso sin ★ (C07, C08, C10 o C11) que hayas hecho y qué aprendiste de él (opcional, cuenta para la certificación).

### Parte E · Pregunta 1 (obligatoria)

De los once casos ★, el que más reconozco de mis prácticas es C01, y su incidente INC-801. En C01_diagnosticar, las tres sesiones de transferencia (18, 50 y 211) estaban ACTIVE esperando enq: TX - row lock contention contra el bloqueador 216, que estaba INACTIVE desde hacía 70 s con el módulo pantalla-ana y su última sentencia un UPDATE sobre cuenta. Es el patrón de una pantalla olvidada con una transacción abierta. Aquí lo importante es que un SELECT normal no espera y ve el dato confirmado; solo esperan los escritores (C01_observar). Por eso el problema no era un saldo incorrecto: el saldo confirmado era 1000 y las transferencias no podían confirmar. Al terminar la sesión de Ana, su -10 se deshizo y el verificador dio 1015 = 1000 + 3 transferencias de 5 (C01_validar). En INC-801 el árbol de bloqueos es el mismo patrón: raíz 211,29976 INACTIVE 78 s, y debajo 51,19392, 56,56383 y 222,55820 ACTIVE esperando enq: TX sobre CUENTA; tras el kill, 0 esperas y saldo 1015 = 1000 + 15 (INC-801_verificar). El SID 211 aparece en C01 y en INC-801; son ejecuciones distintas.

Ahora haría distinto dos cosas. Primera: separar prevención de vigilancia. La prevención es max_idle_blocker_time: en INC-801 estaba en 0 (INC-801_parametros) y lo puse en 5 (INC-801_verificar), lo que dejó 0 esperas y el saldo en 1015; pero una sesión legítima inactiva más de 5 minutos pierde su transacción, así que lo documentaría antes de aplicarlo. La vigilancia es otra cosa: revisar periódicamente el árbol de bloqueos y las sesiones inactivas con transacción abierta, en lugar de enterarme cuando llegan las quejas. Segunda: atacar la causa, no solo el síntoma. El KILL arregla las esperas, pero la causa es una transacción abierta mientras el usuario piensa (C01_observar); el parámetro debería actuar como red de seguridad: terminaría un bloqueador inactivo pasado el límite, pero no sustituye a vigilar.
