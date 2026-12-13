He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 7 · E014

Los commits, las respuestas, los postmortems y la reflexión los he redactado y lanzado yo. La IA se usó como tutor, para obtener comandos, para organizar los datos de mis evidencias y para scripts auxiliares que he ejecutado en mi entorno.

## Entrada 1 — Tutoría y comandos de las fases (Partes B a F)
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  dame toda la seccion de comandos de golpe y te pego todas las salidas de golpe, asi avanzamos mas rapido
  hechos c17 y c18, cuales son las preguntas?
  cerremos la parte e
  obvia la declaracion, parte F
  ```
- **Código recibido:** no aplica (cadenas `caso Cnn fase && ...` y comandos `git add` / `git commit` que lancé yo)
- **Dónde lo usé:** Partes E y F (C14, C17, C18)
- **Propósito:** encadenar las seis fases de un caso en un solo comando y localizar las preguntas de cada apartado de la guía
- **Qué hace:** uso `caso Cnn provocar && caso Cnn entender && ...` para ejecutar las seis fases de un caso de una sola vez y guardar cada salida en su fichero. Con `git add` y `git commit` subo los cambios. La IA solo me dio las cadenas y los comandos; yo los ejecuté y comprobé la salida.
- **Evidencia de ejecución:** `docs/bitacora/lab7/evidencia/casos/20261213T100657Z_C17_provocar.txt`, `20261213T100658Z_C17_entender.txt`, `20261213T100704Z_C17_diagnosticar.txt`, `20261213T100706Z_C17_solucionar.txt`, `20261213T100913Z_C17_validar.txt`, `20261213T100915Z_C17_observar.txt`, `20261213T100938Z_C18_provocar.txt`, `20261213T100940Z_C18_entender.txt`, `20261213T100943Z_C18_diagnosticar.txt`, `20261213T100947Z_C18_solucionar.txt`, `20261213T100949Z_C18_validar.txt`, `20261213T100952Z_C18_observar.txt`

## Entrada 2 — Tutoría: organizar datos de mis evidencias por pregunta
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  dame tus datos de c14 con las ficheros concretos de las evidencias
  ```
- **Código recibido:** no aplica (tablas con valores sacados de mis propias salidas y el nombre del fichero de evidencia)
- **Dónde lo usé:** respuestas de C14, C17 y C18 en `lab7-respuestas.md`
- **Propósito:** localizar en qué fichero está cada cifra antes de redactar. Las respuestas las escribí yo.
- **Qué hace:** la IA me devolvió una tabla con los valores clave (p95, lecturas, planes, etc.) y el nombre del fichero de evidencia donde aparece cada uno. Yo verifiqué que esos datos coincidían con mis salidas y luego redacté las respuestas con mis palabras.
- **Evidencia de ejecución:** no aplica (no es código); cifras verificables en los ficheros de evidencia citados en cada respuesta

## Entrada 3 — `scripts/ops/estado_lab7.sh`
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  dame script para comprobar estado commits y lo que falta
  ```
- **Código recibido:** `scripts/ops/estado_lab7.sh`
- **Dónde lo usé:** control de progreso de las Partes B a H
- **Propósito:** ver de un vistazo qué evidencias faltan, cuáles no están en Git y qué marcadores quedan en las respuestas y en la declaración
- **Qué hace:** el script ejecuta `git status` para ver cambios pendientes, `git log --oneline` para el historial, `ls` de las carpetas de evidencias para comprobar qué ficheros existen y `grep` de marcadores pendientes (`TODO`, `PEGA AQU`, `ESTUDIANTE`, `E0NN`) en `lab7-respuestas.md` y de `PEGA AQU` en `lab7-ia.md`, `git ls-files` para saber qué evidencias están en Git y un recuento de las seis fases por caso. Solo lee, no modifica nada.
- **Evidencia de ejecución:** salida ejecutada el 2026-12-13 en mi terminal; spool guardado en `docs/bitacora/lab7/evidencia/herramientas/20261213T180819Z_estado_lab7.txt`

## Entrada 4 — `scripts/ops/montar_c14.py`
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  dame un script en python que inserte mis respuestas de C14 debajo de cada pregunta en lab7-respuestas.md, con la línea Evidencia: al final
  ```
- **Código recibido:** `scripts/ops/montar_c14.py`
- **Dónde lo usé:** `lab7-respuestas.md`, apartado C14
- **Propósito:** colocar mis dos respuestas de C14 bajo sus preguntas con la línea `Evidencia:` en el mismo formato que el resto
- **Qué hace:** el script lee un fichero de texto con las respuestas, localiza en `lab7-respuestas.md` las marcas de la sección C14 y inserta cada respuesta debajo de su pregunta, añadiendo la línea `Evidencia: <ruta>`. No genera texto nuevo: solo copia el que yo le paso.
- **Evidencia de ejecución:** diff mostrado en terminal y commit `cf14802`

## Entrada 5 — `scripts/ops/montar_cf.py`
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  dame un script como montar_c14.py pero para insertar las respuestas de C17 y C18 en lab7-respuestas.md
  ```
- **Código recibido:** `scripts/ops/montar_cf.py`
- **Dónde lo usé:** `lab7-respuestas.md`, apartados C17 y C18
- **Propósito:** igual que la entrada 4, para las cuatro respuestas de C17 y C18
- **Qué hace:** el script recorre las secciones C17 y C18 de `lab7-respuestas.md`, busca las preguntas y debajo de cada una inserta la respuesta correspondiente que yo le paso en un fichero, añadiendo la línea `Evidencia:`. Es una variante del anterior adaptada a dos casos.
- **Evidencia de ejecución:** diff mostrado en terminal y commit `0c0ba02`

## Entrada 6 — `scripts/ops/datos_respuestas.py`
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  dame un script que extraiga de los ficheros de evidencia los datos que necesito para las respuestas de C01 a C13: p95, lecturas, planes, etc.
  ```
- **Código recibido:** `scripts/ops/datos_respuestas.py`
- **Dónde lo usé:** preparación de las respuestas de C01 a C13
- **Propósito:** extraer de los ficheros de evidencia los datos que cito en las respuestas
- **Qué hace:** el script recorre los ficheros `.txt` de `docs/bitacora/lab7/evidencia/casos/`, busca patrones como `p95`, `PLAN_HASH_VALUE`, `lecturas` o `SLO` y los imprime en una tabla. Así localizo rápido las cifras que luego redacto en las respuestas. Solo lee y muestra; no escribe en el repositorio.
- **Evidencia de ejecución:** spool guardado en `docs/bitacora/lab7/evidencia/herramientas/20261213T180820Z_datos_respuestas.txt`

## Entrada 7 — Montaje de las respuestas de C01 a C13
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  dame un script que inserte mis respuestas de C01 a C13 en lab7-respuestas.md debajo de cada pregunta, con la línea Evidencia:
  ```
- **Código recibido:** `scripts/ops/montar_respuestas.py` (guardado en el repositorio)
- **Dónde lo usé:** `lab7-respuestas.md`, apartados C01 a C13
- **Propósito:** insertar mis respuestas bajo cada pregunta con su línea de evidencia
- **Qué hace:** el script lee un fichero con las respuestas separadas por marcadores, localiza las preguntas en `lab7-respuestas.md` y pega cada respuesta debajo de su pregunta, añadiendo la línea `Evidencia:`. Es el mismo enfoque que las entradas 4 y 5, pero para todos los casos de C01 a C13.
- **Evidencia de ejecución:** commits `93d223a` y `cf14802`

## Entrada 8 — Prompt de C03
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  para C03, ¿qué vistas de Oracle debo consultar para ver la tormenta de hard parses por literales? dame las consultas y explícame qué mirar
  ```
- **Código recibido:** fragmento de consultas SQL sobre `V$SQL` y `V$SQLSTATS` para contar hard parses y cursores con literales distintos
- **Dónde lo usé:** Parte C, C03
- **Propósito:** localizar la causa de la tormenta de análisis y preparar el diagnóstico
- **Qué hace:** la IA me dio consultas para agrupar por `SQL_TEXT` y ver cuántas sentencias solo cambian en literales, y para contar `PARSE_CALLS` y `HARD_PARSES`. Yo las ejecuté, comprobé que los números cuadraban con el síntoma y redacté el diagnóstico.
- **Evidencia de ejecución:** `docs/bitacora/lab7/evidencia/casos/20261212T183506Z_C03_diagnosticar.txt`

## Entrada 9 — Prompt de C04
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  para C04, ¿cómo veo en Oracle si un área de trabajo se está desbordando a TEMP? dame la consulta sobre V$TEMPSEG_USAGE o V$SQL_WORKAREA
  ```
- **Código recibido:** consulta SQL para ver el uso de TEMP por sesión y por SQL, y el workarea que se desborda
- **Dónde lo usé:** Parte C, C04
- **Propósito:** diagnosticar el desbordamiento a TEMP del informe mensual
- **Qué hace:** la IA me dio una consulta que une `V$TEMPSEG_USAGE` con `V$SQL` para ver qué sentencia está consumiendo TEMP y cuánto. La ejecuté, identifiqué la ordenación grande y usé ese dato en la fase de diagnóstico.
- **Evidencia de ejecución:** `docs/bitacora/lab7/evidencia/casos/20261212T184840Z_C04_diagnosticar.txt`

## Entrada 10 — Prompt de C07
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  para C07, ¿cómo comparo el plan de EXPLAIN PLAN con el plan real de DISPLAY_CURSOR y detecto una conversión implícita en los predicados?
  ```
- **Código recibido:** ejemplo de `DBMS_XPLAN.DISPLAY_CURSOR` con formato `TYPICAL` y consulta a `V$SQL` para ver el plan real
- **Dónde lo usé:** Parte D, C07
- **Propósito:** ver la diferencia entre el plan predicho y el real, y localizar la conversión implícita
- **Qué hace:** la IA me mostró cómo llamar a `DISPLAY_CURSOR` para obtener el plan real y cómo leer la sección `Predicate Information` para ver si hay `TO_NUMBER` o `TO_CHAR` sobre la columna. Lo ejecuté y confirmé que el plan real era un `TABLE ACCESS FULL` por la conversión.
- **Evidencia de ejecución:** `docs/bitacora/lab7/evidencia/casos/20261212T190302Z_C07_diagnosticar.txt`

## Entrada 11 — `scripts/ops/consolidar_lab7.sh`
- **Herramienta:** Perplexity
- **Prompt literal:**
  ```text
  hazme un script consolidador que los busque los prepare corrija y lo deje todo ok
  ```
- **Código recibido:** `scripts/ops/consolidar_lab7.sh`
- **Dónde lo usé:** cierre de las Partes A a F: scripts de apoyo, rutas de `lab7-ia.md` y comprobaciones de evidencias
- **Propósito:** copiar a `scripts/ops/` los scripts de apoyo, sustituir rutas de evidencia abreviadas por los ficheros reales y comprobar fases, cabeceras, respuestas y Git antes de entregar
- **Qué hace:** Comprobar la corrección de la práctica hasta los incidentes
- **Evidencia de ejecución:** `docs/bitacora/lab7/evidencia/herramientas/20261213T181130Z_consolidar_lab7.txt`

## Entrada 12 — `docs/bitacora/lab7-respuestas.md` (Parte G, incidentes INC-608, INC-609 e INC-610)
- **Prompt:**
  ```text
  como te he dado las respuestas de los tres incidentes, ajusta al formato del fichero y dame las instrucciones para insertarlo
  ```
- **Texto recibido:** las secciones de la Parte G reordenadas en los seis campos de la plantilla, y la orden `sed` para sustituir las líneas 148 a 170 del fichero
- **Dónde lo usé:** Parte G de `docs/bitacora/lab7-respuestas.md`
- **Propósito:** pasar a la plantilla de seis campos las respuestas que yo había redactado de cada incidente y completar la explicación de INC-609
- **Qué hace:** el contenido técnico (síntomas, causas, arreglos, cifras y evidencias) es mío y sale de las evidencias de `incidentes/` y `herramientas/`. La IA solo reordenó mi texto en los campos de la plantilla, añadió las órdenes exactas del arreglo de INC-610 y corrigió la redacción de INC-609 (el trigger se desactivó, no se cambió una política) para que coincida con lo que hice
- **Evidencia de ejecución:** incidentes verificados con `incidentes/20261213T184642Z_INC-608_verificar.txt`, `incidentes/20261213T184923Z_INC-609_verificar.txt` e `incidentes/20261213T185159Z_INC-610_verificar.txt`, y `scripts/lab7/09-verificacion-final.sh` en TODO OK el 2026-12-13

## Entrada 13 — `docs/bitacora/lab7-respuestas.md` (Parte H, reflexión)
- **Prompt:**
  ```text
  la otra pregunta, respuesta mia: Pregunta 1 (obligatoria) — ¿Qué cambio dio más mejora por menos riesgo? [respuesta propia sobre C17]
  ```
- **Texto recibido:** mi respuesta de la pregunta 1 ajustada al formato del fichero, con la orden `sed` para insertarla bajo la línea `1.` de la reflexión, y tres correcciones de redacción: C18 pasó a C13 (los 5.227 → 193 lecturas son del caso del SPM), y se ajustó la descripción de INC-609 e INC-610 a lo que hice
- **Dónde lo usé:** apartado «Parte H · Reflexión» de `docs/bitacora/lab7-respuestas.md`
- **Propósito:** dar formato a mi reflexión y comprobar que las cifras citadas coincidieran con las evidencias de los casos
- **Qué hace:** la elección de C17 y las cifras (p95 530 ms → 0,73 ms, 1.801 → 30.437 búsquedas, 5.244 → 97 lecturas) son mías y salen de las evidencias de C17. Comprobé el plan hash `2571571058` → `2982358210` con `grep` en `evidencia/casos/*C17*`
- **Evidencia de ejecución:** `docs/bitacora/lab7/evidencia/casos/20261213T100657Z_C17_provocar.txt`, `20261213T100706Z_C17_solucionar.txt` y `scripts/lab7/09-verificacion-final.sh` en TODO OK el 2026-12-13
