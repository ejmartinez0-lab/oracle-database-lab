# Laboratorio 7 · Respuestas · E014

<!--
CÓMO SE RELLENA
- Copia este archivo como docs/bitacora/lab7-respuestas.md y pon tu código en el título.
- Responde con TUS números: cada respuesta cita el archivo de evidencia de donde sale (docs/bitacora/lab7/evidencia/...).
  Una cifra sin evidencia no puntúa. Las cifras del PPTX son de referencia: las tuyas serán parecidas, no iguales.
- 3 a 6 líneas por pregunta. No pegues salidas enteras: el archivo de evidencia ya las tiene.
- No borres los títulos: scripts/lab7/09-verificacion-final.sh comprueba que están todos.
-->

## Parte B · C01 · Más sesiones no es más rendimiento
1. ¿Cuántas llamadas por segundo y qué p95 tuviste con 1, 2 y 8 sesiones? ¿Qué número de sesiones recomiendas y por qué?

Con 1 sesión se midieron 2,8 llam/s y un p95 de 396,9 ms; con 2 sesiones, 5,0 llam/s y 448 ms; y con 8, 3,9 llam/s y un p95 de 2625,1 ms. La p95 más baja es la de 1 sesión, pero el mayor throughput está en 2 sesiones, con una p95 unas 5,9 veces menor que con 8. Recomiendo 2 sesiones (CPU_COUNT = 2): es el mejor equilibrio entre throughput y latencia.

Evidencia: `20261212T181713Z_C01_entender.txt`, `20261212T182423Z_C01_validar.txt`

2. ¿Qué evento domina con 8 sesiones y qué significa en Oracle Free?

Con 8 sesiones domina resmgr:cpu quantum (219 muestras, 71,8%), seguido de ON CPU (84, 27,5%). Significa que las sesiones esperan turno de CPU porque el Resource Manager de Oracle Free limita la instancia a 2 CPUs (CPU_COUNT = 2): el trabajo no va más rápido, hace cola.

Evidencia: `20261212T182039Z_C01_diagnosticar.txt`

3. Comprueba la ley de Little (N = X · R) con tus tres medidas.

Little N = X × R: N1 da 2,8 × 0,342 ≈ 0,9 (real 1) y N2 da 5,0 × 0,389 ≈ 2,0 (real 2), ambos coherentes. En N8 sale 3,9 × 1,632 ≈ 6,4 frente a 8 sesiones; esa desviación encaja con el AAS de 6 medido por ASH, señal de que no todas las sesiones están activas a la vez por la cola de CPU.

Evidencia: `20261212T182453Z_C01_observar.txt`

## Parte C · C03 · Literales y análisis completos
1. Análisis completos y tiempo con literales, con variables de enlace y con CURSOR_SHARING = FORCE (tus cifras).

Con literales: 5000 llamadas, 6850 ms totales (1,37 ms/ficha) y 5053 hard parses. Con variables de enlace: 330 ms (0,066 ms/ficha) y 28 hard parses. Con CURSOR_SHARING = FORCE: 530 ms (0,106 ms/ficha) y 31 hard parses; alivia mucho pero no iguala a la solución real, que es usar binds en la aplicación.

Evidencia: `20261212T183541Z_C03_solucionar.txt`, `20261212T183640Z_C03_observar.txt`

2. ¿Por qué FORCE es un puente y no la solución? ¿Qué ve el DBA en V$SQL que lo delata (FORCE_MATCHING_SIGNATURE)?

FORCE es un puente porque sustituye los literales por :"SYS_B_0" sin tocar el código, pero cambia también los literales que dan selectividad al optimizador y oculta el defecto; se pone por sesión, servicio o PDB y se retira después. El DBA lo delata en V$SQL por FORCE_MATCHING_SIGNATURE: una firma (14573098645096361820) agrupa 1895 SQL_ID ejecutados una sola vez, señal de que la aplicación no usa binds.

Evidencia: `20261212T183506Z_C03_diagnosticar.txt`

## Parte C · C04 · El informe que se desborda a TEMP
1. Bloques de TEMP, tipo de pasada y tiempo del informe antes y después. ¿Qué hacía el disparador de logon?

Antes: LEGADO con 1.000.000 de filas, 4850 ms, 5456 bloques de TEMP escritos y leídos, pasada 1 PASS (43 MB de TEMP) y política MANUAL. Después: AUTO_COMPLETO en 1310 ms, 0 TEMP y OPTIMAL; AUTO_TOP100 en 180 ms, 0 TEMP y OPTIMAL. El disparador de logon t6.c04_legado forzaba MANUAL y sort_area_size = 1 MB, anulando la PGA automática.

Evidencia: `20261212T184455Z_C04_provocar.txt`, `20261212T184840Z_C04_diagnosticar.txt`, `20261212T184931Z_C04_solucionar.txt`

2. ¿Por qué el TOP 100 cabe en memoria y el informe completo no?

El TOP 100 cabe en memoria porque un SORT ORDER BY STOPKEY solo retiene 100 filas y necesita KB (MB_OPTIMO = 0,0, OPTIMAL). El informe completo debe ordenar el millón de filas y necesita 48 MB, pero con MANUAL solo tenía 1 MB: hacía 1 PASS a TEMP (43 MB). Al quitar el disparador y con la PGA automática, el completo también pasó a OPTIMAL (63,7 MB).

Evidencia: `20261212T184840Z_C04_diagnosticar.txt`, `20261212T185046Z_C04_observar.txt`

## Parte D · C07 · EXPLAIN PLAN frente al plan real
1. Copia el predicado que delata el problema en el plan real y explica de dónde sale.

El predicado es filter(TO_NUMBER("CODIGO_POSTAL")=:B1). Sale de que CODIGO_POSTAL es texto y el bind :B1 es NUMBER (el plan muestra Peeked Binds :B1 (NUMBER): 30038); Oracle convierte la columna a número y eso invalida el índice IX_T6_PED_CP, forzando un TABLE ACCESS FULL en cada búsqueda.

Evidencia: `20261212T190302Z_C07_diagnosticar.txt`

2. Lecturas y p95 de V1 y V2. ¿Por qué EXPLAIN PLAN no lo vio?

V1: 40 búsquedas, p50 de 105,3 ms, p95 de 126,8 ms y 5227 gets por ejecución (full scan). V2 con índice: la p95 baja a 1,6 ms y las lecturas a 95 por búsqueda. EXPLAIN PLAN no lo vio porque no ejecuta ni conoce el tipo real del bind (lo trata como texto y predice INDEX RANGE SCAN); solo DISPLAY_CURSOR con peeked binds revela la conversión TO_NUMBER y el full scan.

Evidencia: `20261212T190142Z_C07_entender.txt`, `20261212T190359Z_C07_validar.txt`

## Parte D · C08 · E-Rows frente a A-Rows
1. Estimación y filas reales antes y después del grupo de columnas. ¿En qué línea del plan se separan por primera vez?

Antes: E-Rows 3 en CLIENTE (filtro ciudad + comunidad) frente a 56 reales; arriba estima 28/30 frente a 599 reales. Después del grupo de columnas: E-Rows 50 frente a 56 reales y, arriba, 496/500 frente a 599. La primera línea donde se separan es el TABLE ACCESS BY INDEX ROWID sobre CLIENTE con el filter de COMUNIDAD (Id 3), donde nace el error.

Evidencia: `20261212T194111Z_C08_diagnosticar.txt`, `20261212T194156Z_C08_solucionar.txt`

2. ¿Por qué el optimizador multiplicaba mal las dos selectividades?

El optimizador asumía independencia entre CIUDAD y COMUNIDAD: 100.000 × 1/2000 × 1/17 ≈ 2,9 clientes. Pero están correlacionadas (MAX_COMUNIDADES_POR_CIUDAD = 1, cada ciudad pertenece a una sola comunidad), así que la selectividad conjunta real es mucho mayor: 56 clientes. El grupo de columnas da estadística de la combinación y corrige la estimación a 50.

Evidencia: `20261212T194037Z_C08_entender.txt`

## Parte E · C12 · Estadísticas obsoletas
1. Filas según las estadísticas y reales; método de unión y lecturas antes y después.

Según las estadísticas CARRITO tenía 100 filas y en realidad 200.100 (error de 2000 veces). Antes: NESTED LOOPS con 212K buffers (200K visitas al índice PK y a la tabla). Después de recoger estadísticas: HASH JOIN con TABLE ACCESS FULL en ambas tablas y solo 5907 buffers. La causa era STALE = YES con 200.000 inserts sin recoger.

Evidencia: `20261213T083144Z_C12_entender.txt`, `20261213T083208Z_C12_diagnosticar.txt`, `20261213T083308Z_C12_validar.txt`

2. ¿Por qué la tarea automática no lo habría arreglado a tiempo? ¿Quién debe recoger y cuándo?

La tarea automática recoge en la ventana de mantenimiento (SATURDAY_WINDOW y SUNDAY_WINDOW desde las 06:00, 20 h de duración) y con STALE_PERCENT = 10; mi carga fue a las 08:31 y el informe se lanza después, así que el plan malo ya está en uso. Debe recoger el proceso que carga, al terminar el job (GATHER_TABLE_STATS en el propio job, runbook RB-2), sin esperar al automático.

Evidencia: `20261213T083336Z_C12_observar.txt`

## Parte E · C13 · El ciclo de estadísticas con red
1. Describe el ciclo que seguiste (pendientes, probar, publicar, restaurar, bloquear) con la vista que comprueba cada paso.

Ciclo: 1) pendientes con PUBLISH = FALSE y GATHER_TABLE_STATS, que se comprueba en DBA_TAB_PENDING_STATS (1.000.000) frente a DBA_TAB_STATISTICS. 2) Probar en sesión con optimizer_use_pending_statistics = TRUE y EXPLAIN PLAN, que se ve en PLAN_TABLE (185277). 3) PUBLISH_PENDING_STATS y PUBLISH = TRUE, con DBA_TAB_STATISTICS en STALE = NO. 4) Ensayo de restaurar con RESTORE_TABLE_STATS a un instante (ESTADO seguía en FREQUENCY), que se consulta en DBA_TAB_STATS_HISTORY. 5) LOCK_TABLE_STATS, con STATTYPE_LOCKED = ALL.

Evidencia: `20261213T083711Z_C13_solucionar.txt`, `20261213T083826Z_C13_observar.txt`, `20261213T184624Z_t6-estad.txt`

2. ¿Qué error obtuviste al recoger sobre estadísticas bloqueadas y cómo se recoge si de verdad hace falta?

Al recoger sobre estadísticas bloqueadas se obtiene ORA-20005: object statistics are locked (stattype = ALL), un aviso intencionado de que la tabla está protegida (típico de las tablas de trabajo). En mi evidencia ejecuté UNLOCK_TABLE_STATS para devolverla a su estado; la otra vía, si de verdad hace falta recoger sin desbloquear, es GATHER_TABLE_STATS(..., force => TRUE), una decisión consciente y documentada.

Evidencia: `20261213T083826Z_C13_observar.txt`

## Parte E · C14 · El índice invisible
1. Lecturas por apertura del panel antes y después. ¿Cómo probaste el índice sin que lo viera nadie más?

Antes: 34,9 ms y 5.266 lecturas lógicas por apertura (30 aperturas), con TABLE ACCESS FULL en PEDIDO (hash 2571571058, coste 1449) y E-Rows 24.886 frente a 2.056 reales; de los 5 índices existentes, ninguno combina estado, canal y fecha. Creé ix_t6_c14_pend (estado, canal, fecha_pedido) INVISIBLE ONLINE (VALID, 3.206 bloques hoja); con el índice invisible el plan seguía en TABLE ACCESS FULL, y probándolo solo en mi sesión con optimizer_use_invisible_indexes = TRUE pasó a hash 2691093566 con INDEX RANGE SCAN y 116 buffers (10 en el índice, A-Rows 2.056). Tras ALTER INDEX ... VISIBLE, el panel baja a 0,69 ms y 118 lecturas, y la validación confirma índice VISIBLE/VALID usado por el panel publicado (118 frente a 5.266).

Evidencia: `20261213T090844Z_C14_provocar.txt`, `20261213T090846Z_C14_entender.txt`, `20261213T090848Z_C14_diagnosticar.txt`, `20261213T090853Z_C14_solucionar.txt`, `20261213T090855Z_C14_validar.txt`

2. Redo con el índice INVISIBLE y VISIBLE: ¿qué demuestra?

El redo de cambiar el canal de 20.000 pedidos es 9.007 KB sin mantener el índice, 10.403 KB con el índice INVISIBLE y 10.403 KB con el índice VISIBLE, y el índice queda final en VISIBLE y VALID. Eso demuestra que el coste de escritura lo paga el índice por existir y mantenerse, no por ser visible: invisible y visible generan el mismo redo (~1.400 KB más, ~15 %), así que la invisibilidad sirve para probar el plan sin comprometer a los demás usuarios, no para ahorrar escrituras.

Evidencia: `20261213T090859Z_C14_observar.txt`

## Parte F · C17 · INC-604 con AWR, ASH y ADDM
1. SLI y SLO; p95 antes y después; instantáneas AWR que usaste.

El SLI es el p95 de la búsqueda por código postal y el SLO exige p95 < 20 ms. Antes (V1) hubo 1.801 llamadas con p95 = 530 ms, incumpliendo el SLO; la línea base registró el SQL_ID 0dbx7196jdajy, plan 2571571058, 1.795 ejecuciones, 146,97 ms y 5.244 gets. Usé las instantáneas AWR 103 (10:04:51) y 104 (10:06:55), que cubren la carga V1. Después (V2) el p95 bajó a 0,73 ms (SLO OK), la capacidad subió a 30.437 búsquedas (16,9 veces más) y las lecturas por ejecución cayeron a 97 frente a 5.244.

Evidencia: `20261213T100657Z_C17_provocar.txt`, `20261213T100658Z_C17_entender.txt`, `20261213T100913Z_C17_validar.txt`

2. ¿Qué dijeron ASH, AWR y ADDM, y qué no podían decirte? ¿Cuál fue el ÚNICO cambio?

ASH mostró 198 muestras ON CPU y 63 resmgr:cpu quantum para 0dbx7196jdajy (y 44 para 4hyvggxmf6usw). AWR (103→104) cuantificó 1.795 ejecuciones, 263,8 s y 5.244 gets/ejec. ADDM reportó 316 s de DB time, AAS 2,57, y recomendó SQL Tuning Advisor sobre el mismo SQL (impacto 100%), además de señalar Resource Manager (32,88%) y PL/SQL (17,24%). Ninguna de las tres reveló la causa raíz: el plan real mostró TABLE ACCESS FULL con filter(TO_NUMBER("CODIGO_POSTAL")=:B1), que inutiliza el índice IX_T6_PED_CP. El único cambio fue desplegar buscar_cp_v2(TO_CHAR(:cp)) (parámetro VARCHAR2 en vez de NUMBER), logrando el plan 2982358210 con INDEX RANGE SCAN.

Evidencia: `20261213T100704Z_C17_diagnosticar.txt`, `20261213T100706Z_C17_solucionar.txt`

## Parte F · C18 · SQL Plan Management
1. PLAN_HASH_VALUE y lecturas del lunes, del martes y con la línea base.

El SQL afectado es 8hn59jfgw00y7 (20 ejecuciones el lunes y 20 el martes). El lunes el plan fue 1767728868 con 195 lecturas/ejec y 10,1 ms. El martes cambió a 2571571058 con 5.227 lecturas/ejec y 41,5 ms. Tras cargar la línea base desde AWR (SPM), volvió al plan 1767728868 con 193 lecturas/ejec y 15,7 ms, confirmando la mejora sin tocar las estadísticas (ESTADO sigue sin histograma).

Evidencia: `20261213T100938Z_C18_provocar.txt`, `20261213T100940Z_C18_entender.txt`, `20261213T100947Z_C18_solucionar.txt`, `20261213T100949Z_C18_validar.txt`

2. ¿Qué hizo la evolución con el plan nuevo y por qué? ¿Qué queda pendiente para que no vuelva a pasar?

La causa fue la desaparición del histograma de ESTADO (HISTOGRAM = NONE, METHOD_OPT = FOR ALL COLUMNS SIZE 1), recogido a las 10:09:29. El plan del martes era TABLE ACCESS FULL (250K filas, coste 1450), frente al del lunes con INDEX RANGE SCAN (20.000 filas, coste 241). Se creó la línea base SQL_PLAN_0a27u7nan424ba00b9863 (ENABLED, ACCEPTED, no FIXED, origen MANUAL-LOAD-FROM-AWR, snapshots 107-108). La evolución (TASK_216/EXEC_197) rechazó el plan nuevo SQL_PLAN_0a27u7nan424b95a18d93 (AUTO-CAPTURE, no aceptado) porque fue 0,11898 veces peor que la línea base. Queda pendiente corregir las preferencias SIZE 1 que eliminan el histograma (C13, RB-2).

Evidencia: `20261213T100943Z_C18_diagnosticar.txt`, `20261213T100952Z_C18_observar.txt`

## Parte G · Incidente 1 · INC-608 — El informe de pedidos por estado ya no es el de ayer
- **Síntoma (con números):** el informe de pedidos por estado de la mañana ya no coincide con el de ayer: hay una regresión de plan. Para `estado = 'P'` el optimizador estimaba 250.000 filas cuando las reales eran 20.000. Semilla 14, SCN 6170982 (`incidentes/20261213T181708Z_INC-608_romper.txt`).
- **Playbook y pasos seguidos (herramientas y vistas):** verificación inicial con `incidente INC-608 verificar` (3 fallos, `incidentes/20261213T182416Z_INC-608_verificar.txt`) y `t6 estad` sobre `T6.PEDIDO` (`herramientas/20261213T184311Z_t6-estad.txt`). Se comprobó que `ESTADO` tenía `HISTOGRAM = NONE` y que la tabla (1.000.000 de filas) mantenía `METHOD_OPT = FOR ALL COLUMNS SIZE 1`.
- **Causa raíz:** la preferencia de estadísticas `METHOD_OPT = FOR ALL COLUMNS SIZE 1` impedía conservar el histograma de `ESTADO`, y cada recogida lo eliminaba.
- **Arreglo aplicado (órdenes exactas) y por qué ese:** único cambio: modificar la preferencia `METHOD_OPT` de `T6.PEDIDO` para incluir `FOR COLUMNS ESTADO SIZE 254`, quedando `FOR ALL COLUMNS SIZE 1 FOR COLUMNS ESTADO SIZE 254`, y recoger estadísticas (`herramientas/20261213T184624Z_t6-estad.txt`). Así la próxima recogida conserva el histograma y no se toca el código del informe.
- **Verificación (archivo de evidencia con todo OK):** `incidentes/20261213T184642Z_INC-608_verificar.txt` (todo OK): estimación para `'P'` de 20.000 filas, igual que las reales, histograma `FREQUENCY` y `METHOD_OPT` con `FOR COLUMNS ESTADO SIZE 254`. El plan del informe vuelve a usar el índice.
- **Prevención (qué evitaría que se repita):** documentar esta preferencia en el runbook RB-2 para que no se pierda en futuras recogidas y, si se quiere más protección, bloquear las estadísticas de `ESTADO` una vez estabilizadas.

## Parte G · Incidente 2 · INC-609 — Los informes de la aplicación (cuenta T6_APP) ya no son los de ayer
- **Síntoma (con números):** los informes de la aplicación, ejecutados con la cuenta `T6_APP`, ya no coinciden con los de ayer. Las ordenaciones se desbordaban a TEMP con `sort_area_size = 64 KB`. Semilla 14, SCN 6175129 (`incidentes/20261213T184708Z_INC-609_romper.txt`).
- **Playbook y pasos seguidos (herramientas y vistas):** `t6 memoria` (`herramientas/20261213T184744Z_t6-memoria.txt`): `pga_aggregate_target` = 512 MB y `sga_target` = 1536 MB. El asesor de PGA daba a 512 MB un 99 % de acierto con 16 sobreasignaciones, y a 614 MB un 100 % con 0. La sesión de `T6_APP` tenía `sort_area_size` fijo en 64 KB, y el origen era un trigger de logon.
- **Causa raíz:** el trigger `T6.TRG_SESION_APLICACION` imponía a las sesiones de `T6_APP` `workarea_size_policy = MANUAL`, `sort_area_size = 64 KB` y `hash_area_size = 128 KB`. Con áreas fijas y pequeñas, las ordenaciones y los hash se desbordan a TEMP.
- **Arreglo aplicado (órdenes exactas) y por qué ese:** se desactivó `T6.TRG_SESION_APLICACION`, y así las sesiones nuevas de `T6_APP` vuelven a `workarea_size_policy = AUTO`. Subir `pga_aggregate_target` no habría arreglado el incidente: en modo manual esas sesiones ignoran el objetivo de PGA y siguen usando 64 KB y 128 KB.
- **Verificación (archivo de evidencia con todo OK):** `incidentes/20261213T184923Z_INC-609_verificar.txt` (todo OK): una sesión nueva de `T6_APP` en `AUTO`, cero desbordamientos a TEMP (una pasada: 0, varias: 0) y ningún trigger de logon activo que cambie la memoria. Los informes vuelven a comportarse como ayer.
- **Prevención (qué evitaría que se repita):** documentar en el runbook RB-2 que no se fijen `sort_area_size`/`hash_area_size` ni `workarea_size_policy` por trigger de logon, y revisar los triggers de logon al tocar la memoria. Las 16 sobreasignaciones del asesor a 512 MB afectan a las sesiones automáticas y son un ajuste de PGA aparte (614 MB las eliminaría).
- **Por qué subir `pga_aggregate_target` no lo arreglaba:** `pga_aggregate_target` solo se tiene en cuenta cuando la sesión está en `workarea_size_policy = AUTO`. En `MANUAL` Oracle ignora el objetivo y dimensiona las áreas de trabajo con `sort_area_size` y `hash_area_size`. Se podía subir el objetivo de 512 MB a 1 GB o a 4 GB y las sesiones de `T6_APP` seguirían ordenando con 64 KB y desbordándose a TEMP. El asesor de PGA de `t6 memoria` (512 MB → 99 % con 16 sobreasignaciones; 614 MB → 100 % con 0) solo vale para sesiones en `AUTO`, así que no aplicaba al problema real. El arreglo fue desactivar el trigger de logon que forzaba `MANUAL` y `sort_area_size = 64 KB`. La verificación lo confirma: una sesión nueva de `T6_APP` en `AUTO`, informe sin desbordar a TEMP (una pasada: 0, varias: 0) y ningún trigger de logon activo que cambie la memoria. Lección: antes de tocar `pga_aggregate_target`, hay que comprobar en qué modo están las sesiones.

## Parte G · Incidente 3 · INC-610 — Varias pantallas de la web van lentas a la vez desde esta mañana
- **Síntoma (con números):** varias pantallas de la web van lentas a la vez desde esta mañana, así que no es una sola consulta sino un problema sistémico. Semilla 14, SCN 6175313. El incidente se rompió dejando `optimizer_index_cost_adj = 3800` en `FREEPDB1` (`incidentes/20261213T184946Z_INC-610_romper.txt`).
- **Playbook y pasos seguidos (herramientas y vistas):** al afectar a varias pantallas, se buscó una causa común y no una consulta concreta. Se revisaron los parámetros del optimizador de la PDB (`con_id=3`) y se encontró `optimizer_index_cost_adj = 3800` especificado en el spfile.
- **Causa raíz:** con `optimizer_index_cost_adj = 3800` el optimizador ve los accesos por índice 38 veces más caros de lo normal (el valor neutro es 100) y elige `TABLE ACCESS FULL` en muchas consultas, lo que ralentiza varias pantallas a la vez.
- **Arreglo aplicado (órdenes exactas) y por qué ese:** `ALTER SESSION SET CONTAINER=FREEPDB1;` y `ALTER SYSTEM RESET optimizer_index_cost_adj SCOPE=BOTH;`. Con RESET se vuelve al valor por defecto (100) y se elimina el valor guardado en el spfile de la PDB, para que no reaparezca tras un reinicio. No se toca el código de la aplicación.
- **Verificación (archivo de evidencia con todo OK):** `incidentes/20261213T185159Z_INC-610_verificar.txt` (todo OK): `optimizer_index_cost_adj` de `FREEPDB1` = 100 (por defecto), ya no queda el valor en el spfile de la PDB y la V2 de la búsqueda vuelve a usar `IX_T6_PED_CP`.
- **Prevención (qué evitaría que se repita):** revisar cómo se introdujo ese valor (cambio manual, script o plantilla) y documentarlo en el runbook para que no se vuelva a fijar en el spfile. Los parámetros del optimizador también son cambios de entorno que pueden provocar regresiones masivas.

## Parte H · Reflexión
1. De todo el laboratorio, ¿qué cambio dio más mejora por menos riesgo? Justifícalo con tus números.

   **Pregunta 1 (obligatoria) — ¿Qué cambio dio más mejora por menos riesgo?** El cambio con mejor relación mejora/riesgo fue el de C17: sustituir `APP.BUSCAR_CP_V1` (parámetro `P_CP NUMBER`) por `APP.BUSCAR_CP_V2` (parámetro `P_CP VARCHAR2`), de modo que la web pasó a invocar `buscar_cp_v2(TO_CHAR(:cp))`. Así desapareció la conversión implícita `TO_NUMBER("CODIGO_POSTAL")` que inutilizaba el índice `IX_T6_PED_CP`.

   - **p95 de la búsqueda:** 530 ms → 0,73 ms, con la misma carga (3 sesiones, 120 s). El SLO de p95 < 20 ms pasa de incumplirse a cumplirse con holgura.
   - **Capacidad:** 1.801 → 30.437 búsquedas en el mismo intervalo (unas 16,9 veces más).
   - **Lecturas por ejecución (deltas AWR 103→104):** 5.244 → 97 (unas 54 veces menos).
   - **Plan:** de `TABLE ACCESS FULL` (coste 1449, plan hash 2571571058) a `INDEX RANGE SCAN` sobre `IX_T6_PED_CP` (plan hash 2982358210).

   **Por qué fue el de menos riesgo:**
   - Solo cambió el tipo del parámetro de un procedimiento y su llamada desde la aplicación. No se tocaron tablas, índices, estadísticas ni parámetros de instancia.
   - Es reversible en un minuto: basta con volver a llamar a `BUSCAR_CP_V1`.
   - No afecta a otras consultas, porque el cambio está aislado en un procedimiento de la aplicación.
   - El plan nuevo se verificó antes de la carga con la prueba de humo de 20 búsquedas: `DISPLAY_CURSOR` mostró el `INDEX RANGE SCAN` con el predicado `access("CODIGO_POSTAL"=:B1)`.

   **Comparación con los otros cambios:**
   - **C18 (SPM):** la mejora también fue grande (5.227 → 193 lecturas por ejecución, 41,5 ms → 15,7 ms), pero tiene más riesgo: hay que cargar la línea base desde AWR y convive con la causa raíz, las preferencias `SIZE 1`.
   - **INC-608 (`METHOD_OPT`):** la mejora es real (estimación de 250.000 → 20.000 filas), pero toca una preferencia que afecta a futuras recogidas de estadísticas y hay que documentarla y vigilarla.
   - **INC-609 (trigger de logon):** desactivarlo devolvió las sesiones de `T6_APP` a modo `AUTO`, pero toca la configuración de memoria de una cuenta y exige conocer qué más dependía de él.
   - **INC-610 (`optimizer_index_cost_adj`):** el `RESET` vuelve al valor por defecto y la mejora es amplia, pero es un parámetro del optimizador de toda la PDB: afecta a todas las consultas y exige entender bien el cambio.

   En conjunto, C17 es el cambio con mejor relación mejora/riesgo: la causa era un solo tipo de dato mal puesto y la solución fue igual de pequeña.
2. Un caso no evaluable (sin ★) que hayas hecho y qué aprendiste de él (opcional, cuenta para la certificación).
