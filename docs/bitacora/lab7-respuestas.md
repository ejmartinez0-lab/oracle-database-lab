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

Con 1 sesión se midieron 2,8 llam/s y un p95 de 397 ms; con 2 sesiones, 5,0 llam/s y 448 ms; y con 8, 3,9 llam/s y un p95 de 2.625 ms. Como CPU_COUNT = 2, me quedo con 2 sesiones: se gana casi el doble de throughput respecto a 1 y el p95 solo sube un poco, mientras que con 8 el sistema rinde menos y la latencia se dispara. Subir a 8 no compensa.

Evidencia: `20261212T181713Z_C01_entender.txt`, `20261212T182423Z_C01_validar.txt`

2. ¿Qué evento domina con 8 sesiones y qué significa en Oracle Free?

Con 8 sesiones manda resmgr:cpu quantum, con 219 de 305 muestras (71,8%), lo que viene a decir que el proceso se pasa la mayor parte del tiempo esperando cuántum de CPU del Resource Manager. En Oracle Free eso encaja con el límite de CPU del entorno, que hace de cuello de botella. Con 1 sesión, en cambio, el 95,2% del tiempo está ON CPU, ejecutando sin esas esperas.

Evidencia: `20261212T182039Z_C01_diagnosticar.txt`

3. Comprueba la ley de Little (N = X · R) con tus tres medidas.

Los productos X·R salen 0,96 para 1 sesión (R = 342,3 ms), 1,95 para 2 sesiones (R = 389,4 ms) y 6,36 para 8 sesiones (R = 1.631,9 ms), frente a N = 1, 2 y 8. Con una y dos sesiones la igualdad se sostiene casi exacta; con ocho el resultado se queda por debajo de lo esperado. Mi lectura es que la ley sigue siendo válida (es una relación general, aplicable aunque haya esperas), y que la diferencia viene de que X y R no se capturaron en el mismo intervalo, de redondeos o de tiempo que queda fuera de la llamada medida. Las cifras de X y R proceden de T182453Z_C01_observar; la explicación de la desviación es mía, no algo que ese fichero demuestre.

Evidencia: `20261212T182453Z_C01_observar.txt`

## Parte C · C03 · Literales y análisis completos
1. Análisis completos y tiempo con literales, con variables de enlace y con CURSOR_SHARING = FORCE (tus cifras).

Con literales: 5.053 hard parses y 6.850 ms, de los que 6.060 ms (el 88%) se van en analizar, a 1,37 ms por ficha. Con variables de enlace: 28 hard parses y 330 ms (0,066 ms por ficha). Con CURSOR_SHARING = FORCE: 31 hard parses y 530 ms (0,106 ms por ficha). Reutilizar cursores se lleva por delante casi todo el coste de parseo.

Evidencia: `20261212T183640Z_C03_observar.txt`

2. ¿Por qué FORCE es un puente y no la solución? ¿Qué ve el DBA en V$SQL que lo delata (FORCE_MATCHING_SIGNATURE)?

FORCE es un parche porque no ataca el origen: persisten 1.895 SQL_ID con la misma firma y una única ejecución cada uno. Además, al convertir los literales en binds se pierden los valores concretos que ayudan al optimizador a calcular selectividades, con el riesgo de planes peores. El cursor bba34k3qhx6j7 de V$SQL (5.000 ejecuciones, texto con :"SYS_B_0") es la pista de que Oracle está reemplazando literales por su cuenta. Sirve para evitar el parseo, pero deja claro que el código no usa variables de enlace de verdad.

Evidencia: `20261212T183506Z_C03_diagnosticar.txt`, `20261212T183640Z_C03_observar.txt`

## Parte C · C04 · El informe que se desborda a TEMP
1. Bloques de TEMP, tipo de pasada y tiempo del informe antes y después. ¿Qué hacía el disparador de logon?

Con el disparador: 5.456 bloques escritos y leídos (42,6 MB), pasada ONE PASS, 4.850 ms. Sin disparador: 1.310 ms y 0 bloques; el TOP 100, 180 ms y 0 bloques, y en T185046Z_C04_observar tanto el informe completo como el TOP 100 aparecen como OPTIMAL. El causante es el trigger T6.C04_LEGADO, que fija workarea_size_policy = MANUAL y sort_area_size = 1048576 y empuja la ordenación a disco (ONE PASS); al quitarlo, la pasada pasa a OPTIMAL y no se escribe TEMP.

Evidencia: `20261212T184455Z_C04_provocar.txt`, `20261212T184812Z_C04_entender.txt`, `20261212T184840Z_C04_diagnosticar.txt`, `20261212T184931Z_C04_solucionar.txt`, `20261212T185046Z_C04_observar.txt`

2. ¿Por qué el TOP 100 cabe en memoria y el informe completo no?

La diferencia está en cuántas filas hay que ordenar: el TOP 100 ordena 100 filas y el informe completo 1.000.000. El informe necesitaba 48 MB y solo tenía 1 MB por el sort_area_size del trigger, así que hizo ONE PASS sobre TEMP. El TOP 100 usa SORT ORDER BY STOPKEY, sale OPTIMAL y con MB_OPTIMO 0,0, porque con 100 filas la ordenación cabe en memoria.

Evidencia: `20261212T184840Z_C04_diagnosticar.txt`, `20261212T185046Z_C04_observar.txt`

## Parte D · C07 · EXPLAIN PLAN frente al plan real
1. Copia el predicado que delata el problema en el plan real y explica de dónde sale.

El predicado es filter(TO_NUMBER("CODIGO_POSTAL")=:B1) sobre un TABLE ACCESS FULL con coste 1449. CODIGO_POSTAL es de texto y se compara contra un bind :B1 de tipo NUMBER (30038, peeked), así que Oracle aplica TO_NUMBER a la columna y deja sin efecto el índice IX_T6_PED_CP. El peeked hace que el optimizador asuma ese valor concreto, pero la conversión implícita impide usar el índice.

Evidencia: `20261212T190302Z_C07_diagnosticar.txt`

2. Lecturas y p95 de V1 y V2. ¿Por qué EXPLAIN PLAN no lo vio?

V1: 5.227 lecturas y p95 126,8 ms; V2: 95 lecturas y p95 1,6 ms. En términos relativos, V2 hace del orden de 55 veces menos lecturas y su p95 es unas 79 veces menor. EXPLAIN PLAN no detectó el problema porque predijo un INDEX RANGE SCAN (plan hash 2982358210) sin tener en cuenta la conversión implícita ni el valor real del bind; con EXPLAIN no hay peeked y el plan se genera a ciegas. El plan real sí refleja el TO_NUMBER y el full scan.

Evidencia: `20261212T190142Z_C07_entender.txt`, `20261212T190302Z_C07_diagnosticar.txt`, `20261212T190359Z_C07_validar.txt`

## Parte D · C08 · E-Rows frente a A-Rows
1. Estimación y filas reales antes y después del grupo de columnas. ¿En qué línea del plan se separan por primera vez?

Clientes: 3 estimados antes y 50 después, frente a 56 reales. Pedidos (línea 1): 28 estimados antes y 496 después, frente a 599 reales. La primera línea donde se separan es el Id 3, TABLE ACCESS BY INDEX ROWID BATCHED CLIENTE, con el filtro COMUNIDAD = 'COM09', que es donde la estimación se desvía de la realidad.

Evidencia: `20261212T194111Z_C08_diagnosticar.txt`, `20261212T194156Z_C08_solucionar.txt`, `20261212T194236Z_C08_validar.txt`

2. ¿Por qué el optimizador multiplicaba mal las dos selectividades?

El optimizador trataba CIUDAD y COMUNIDAD como independientes: con 100.000 filas, 2.000 valores de CIUDAD y 18 de COMUNIDAD, la estimación con independencia daba 2,9. Pero hay correlación (cada ciudad tiene como mucho una comunidad) y el dato real son 56 clientes. Al crear la extensión (CIUDAD, COMUNIDAD) con 2.000 combinaciones distintas, Oracle ya conoce esa correlación y estima mucho mejor.

Evidencia: `20261212T194037Z_C08_entender.txt`, `20261212T194306Z_C08_observar.txt`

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
