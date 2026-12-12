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

Con 1 sesión: 2,8 llam/s y p95 397 ms; con 2: 5,0 llam/s (p95 no se midió en esa tanda, pero el p95 con el pool de 2 sale en la validación en 448 ms); con 8: 3,9 llam/s y p95 2.625 ms (20261212T181713Z_C01_entender.txt, 20261212T182423Z_C01_validar.txt). Recomiendo 2 sesiones: dan el mayor rendimiento (5,0 llam/s frente a 2,8 y 3,9) con una latencia cercana a la de 1 sesión (p95 de 448 ms frente a 397 ms) y sin colas, y coinciden con CPU_COUNT=2. Con 8 sesiones el rendimiento baja a 3,9 llam/s y el p95 sube a 2.625 ms.

2. ¿Qué evento domina con 8 sesiones y qué significa en Oracle Free?

Domina resmgr:cpu quantum con 219 de 305 muestras (71,8 %) (20261212T182039Z_C01_diagnosticar.txt). Significa que las sesiones no esperan a un lock ni a disco: esperan turno de CPU porque el Resource Manager de Oracle Free topa la instancia a 2 CPUs (CPU_COUNT=2). Es cola de CPU pura; por eso el throughput apenas sube y la latencia se dispara. Con 1 sesión, en cambio, el 95,2 % está ON CPU y esta espera ni aparece.

3. Comprueba la ley de Little (N = X · R) con tus tres medidas.

La ley se cumple razonablemente en las tres tandas (20261212T182453Z_C01_observar.txt): N1 → 2,8 llam/s × 342,3 ms ≈ 0,9 (≈1 sesión); N2 → 5,0 × 389,4 ≈ 2,0 (≈2); N8 → 3,9 × 1.631,9 ≈ 6,4 (≈8, algo por debajo por el redondeo de X y porque las medias no proceden de la misma ventana de medida). En N8 la concurrencia de Little (6,4) supera las 2 CPUs → confirma que las sesiones extra están esperando, no trabajando. Con 2 sesiones la ley cuadra casi perfecta (2,0), que es justo lo que quieres: demanda = capacidad.
Nota: el p95 de la tanda de 2 sesiones (448 ms) sale de la validación con el pool de 2; la tanda de observar solo da la media (389,4 ms).

## Parte C · C03 · Literales y análisis completos
1. Análisis completos y tiempo con literales, con variables de enlace y con CURSOR_SHARING = FORCE (tus cifras).
Con literales hice 5.053 hard parses y tardé 6.850 ms (1,37 ms por ficha); el 88 % del tiempo (6.060 ms) se fue en analizar. Con variables de enlace fueron 28 hard parses y 330 ms (0,066 ms por ficha), unas 21 veces más rápido. Con CURSOR_SHARING = FORCE fueron 31 hard parses y 530 ms (0,106 ms por ficha): alivia casi todo, pero no llega a la versión con variables de enlace. (evidencia: 20261212T183640Z_C03_observar.txt)
2. ¿Por qué FORCE es un puente y no la solución? ¿Qué ve el DBA en V$SQL que lo delata (FORCE_MATCHING_SIGNATURE)?
FORCE es un puente porque solo trata el síntoma: Oracle sustituye cada literal por :SYS_B_0, y eso afecta también a los literales que dan selectividad al optimizador, así que puede empeorar planes. Además oculta el defecto de la aplicación, que sigue concatenando valores, y hay que documentarlo y retirarlo cuando llegue la cura. El DBA lo delata en V$SQL con FORCE_MATCHING_SIGNATURE: una misma firma con miles de SQL_ID distintos y una sola ejecución cada uno indica literales (en mi caso 1.895 SQL_ID con una firma); con FORCE aparece un solo cursor (bba34k3qhx6j7) con 5.000 ejecuciones y el texto con :"SYS_B_0". (evidencia: 20261212T183506Z_C03_diagnosticar.txt para la firma y los 1.895 SQL_ID; 20261212T183640Z_C03_observar.txt para FORCE)

## Parte C · C04 · El informe que se desborda a TEMP
1. Bloques de TEMP, tipo de pasada y tiempo del informe antes y después. ¿Qué hacía el disparador de logon?
Con el disparador, el informe completo de 1.000.000 de filas escribió y releyó 5.456 bloques de TEMP (42,6 MB), con pasada ONE PASS y 4.850 ms (20261212T184455Z_C04_provocar.txt, 20261212T184812Z_C04_entender.txt, 20261212T184840Z_C04_diagnosticar.txt). Sin el disparador, el mismo informe tardó 1.310 ms con 0 bloques de TEMP, y el TOP 100 tardó 180 ms con 0 bloques (20261212T184931Z_C04_solucionar.txt, 20261212T185046Z_C04_observar.txt). El disparador T6.C04_LEGADO ejecutaba en cada logon ALTER SESSION SET workarea_size_policy = MANUAL y sort_area_size = 1048576: forzaba la ordenación a 1 MB cuando necesitaba 48 MB, pese a que la instancia tenía global memory bound de 100 MB (20261212T184840Z_C04_diagnosticar.txt).
2. ¿Por qué el TOP 100 cabe en memoria y el informe completo no?
El TOP 100 cabe porque no ordena el millón de filas: con SORT ORDER BY STOPKEY solo mantiene las 100 mejores y se resolvió OPTIMAL con MB_OPTIMO 0,0 (20261212T185046Z_C04_observar.txt), o sea, KB y no MB. El informe completo debe ordenar todas las filas: necesita 48 MB y con 1 MB no cabía, por eso caía en ONE PASS y volcaba a TEMP. La diferencia no es cuánto lee, sino cuánto tiene que ordenar: TOP-N acotado frente a ORDER BY completo.

## Parte D · C07 · EXPLAIN PLAN frente al plan real
1. Copia el predicado que delata el problema en el plan real y explica de dónde sale.
El plan real de V1 muestra filter(TO_NUMBER("CODIGO_POSTAL")=:B1) con TABLE ACCESS FULL sobre PEDIDO, coste 1449 (20261212T190302Z_C07_diagnosticar.txt). Sale de que la web envía :B1 como NUMBER (30038, peeked bind) y CODIGO_POSTAL es texto: Oracle convierte la columna, no el bind. Con una función sobre la columna, el índice IX_T6_PED_CP no sirve como clave y se recorre la tabla entera. El propio SQL Analysis Report lo avisa: los predicados sobre CODIGO_POSTAL impiden usarla en un index range scan.
2. Lecturas y p95 de V1 y V2. ¿Por qué EXPLAIN PLAN no lo vio?
V1 hacía 5.227 lecturas por búsqueda y tenía p95 de 126,8 ms; V2 hace 95 lecturas y p95 de 1,6 ms: unas 55 veces menos lecturas y unas 79 veces menos latencia (20261212T190302Z_C07_diagnosticar.txt, 20261212T190359Z_C07_validar.txt, 20261212T190142Z_C07_entender.txt). EXPLAIN PLAN no lo vio porque no ejecuta la consulta ni mira el tipo de la variable, y la trata como texto. Por eso predijo INDEX RANGE SCAN (plan hash 2982358210), el mismo plan que V2 usa de verdad. Solo el plan real, con DISPLAY_CURSOR y sus predicados, muestra lo que pasó. La cura fue corregir el tipo del bind en la aplicación, no tapar el defecto con un índice basado en función.

## Parte D · C08 · E-Rows frente a A-Rows
1. Estimación y filas reales antes y después del grupo de columnas. ¿En qué línea del plan se separan por primera vez?
2. ¿Por qué el optimizador multiplicaba mal las dos selectividades?

## Parte E · C12 · Estadísticas obsoletas
1. Filas según las estadísticas y reales; método de unión y lecturas antes y después.
2. ¿Por qué la tarea automática no lo habría arreglado a tiempo? ¿Quién debe recoger y cuándo?

## Parte E · C13 · El ciclo de estadísticas con red
1. Describe el ciclo que seguiste (pendientes, probar, publicar, restaurar, bloquear) con la vista que comprueba cada paso.
2. ¿Qué error obtuviste al recoger sobre estadísticas bloqueadas y cómo se recoge si de verdad hace falta?

## Parte E · C14 · El índice invisible
1. Lecturas por apertura del panel antes y después. ¿Cómo probaste el índice sin que lo viera nadie más?
2. Redo con el índice INVISIBLE y VISIBLE: ¿qué demuestra?

## Parte F · C17 · INC-604 con AWR, ASH y ADDM
1. SLI y SLO; p95 antes y después; instantáneas AWR que usaste.
2. ¿Qué dijeron ASH, AWR y ADDM, y qué no podían decirte? ¿Cuál fue el ÚNICO cambio?

## Parte F · C18 · SQL Plan Management
1. PLAN_HASH_VALUE y lecturas del lunes, del martes y con la línea base.
2. ¿Qué hizo la evolución con el plan nuevo y por qué? ¿Qué queda pendiente para que no vuelva a pasar?

## Parte G · Incidente 1 · INC-6NN
- **Síntoma (con números):**
- **Playbook y pasos seguidos (herramientas y vistas):**
- **Causa raíz:**
- **Arreglo aplicado (órdenes exactas) y por qué ese:**
- **Verificación (archivo de evidencia con todo OK):**
- **Prevención (qué evitaría que se repita):**

## Parte G · Incidente 2 · INC-6NN
- **Síntoma (con números):**
- **Playbook y pasos seguidos (herramientas y vistas):**
- **Causa raíz:**
- **Arreglo aplicado (órdenes exactas) y por qué ese:**
- **Verificación (archivo de evidencia con todo OK):**
- **Prevención (qué evitaría que se repita):**

## Parte G · Incidente 3 · INC-6NN
- **Síntoma (con números):**
- **Playbook y pasos seguidos (herramientas y vistas):**
- **Causa raíz:**
- **Arreglo aplicado (órdenes exactas) y por qué ese:**
- **Verificación (archivo de evidencia con todo OK):**
- **Prevención (qué evitaría que se repita):**

## Parte H · Reflexión
1. De todo el laboratorio, ¿qué cambio dio más mejora por menos riesgo? Justifícalo con tus números.
2. Un caso no evaluable (sin ★) que hayas hecho y qué aprendiste de él (opcional, cuenta para la certificación).
