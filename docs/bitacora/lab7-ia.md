He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 7 · E014

## Entrada 1
- **Herramienta:** Perplexity
- **Prompt (literal, copiado tal cual):**
```text
examina los dos ficheros en busca de diferencias en el texto
cual seguirías para realizar la práctica?
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, script o pregunta):** Preparación, elección de la versión del PDF
- **Propósito (para qué lo necesitaba):** saber en qué se diferencian los dos PDF del Lab 7 y cuál seguir
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Comparó el texto de los dos PDF y encontró diferencias en el umbral de aviso de la FRA (50 % en uno y 80 % en el otro), en la descripción de `t6 fra --liberar` y en la salida de ejemplo de `t6 salud`. Elegí el PDF de 117 páginas porque da el 80 % de forma coherente.
- **Evidencia de ejecución:** no aplica

## Entrada 2
- **Herramienta:** Perplexity
- **Prompt (literal, copiado tal cual):**
```text
sesion preparatoria, comprueba que el repositorio esta listo para proceder con el laboratorio
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, script o pregunta):** Parte A, antes de A.1
- **Propósito (para qué lo necesitaba):** comprobar que el repositorio y el entorno cumplían los prerrequisitos
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Revisó mi repositorio en GitHub: `main` coincide con la etiqueta `lab6-final`, el código E014 está en `login.sql` y no hay archivos de agente. Detectó que faltaban `scripts/t6`, `scripts/lab7` y la plantilla de respuestas. Después comprobé en mi equipo el árbol limpio, la etiqueta, `ESTUDIANTE`, el contenedor healthy y el espacio en disco.
- **Evidencia de ejecución:** no aplica

## Entrada 3
- **Herramienta:** Perplexity
- **Prompt (literal, copiado tal cual):**
```text
adaptame los comandos y comprueba antes de copiar sabiendo que el repo-kit esta en la ruta absoluta: C:\Users\ESTEBAN\Desktop\UCAM\ABD\practica7\P2_Lab7_v1.0_Estudiante\repo-kit
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, script o pregunta):** Parte A, A.1
- **Propósito (para qué lo necesitaba):** pasar la ruta de Windows a WSL y comprobar el kit antes de copiarlo
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Convirtió la ruta de Windows a `/mnt/c/Users/...` para WSL y propuso comprobar el contenido del kit con `ls` y ver con `diff -rq` qué archivos pisaría el `cp -r` (solo `autoria.py` e `IA.md`). Después copié el kit con `cp -r`.
- **Evidencia de ejecución:** no aplica

## Entrada 4
- **Herramienta:** Perplexity
- **Prompt (literal, copiado tal cual):**
```text
dame las cosas paso a paso, no des dos pasos hasta que no te de la salida. ahora mismo estamos con la copia del repo-kit
ciñete al guion pdf y a sus instrucciones de preparacion
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, script o pregunta):** Parte A (A.2 a A.6) y Parte B (C01, las seis fases)
- **Propósito (para qué lo necesitaba):** seguir el orden del PDF un comando cada vez e interpretar cada salida
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Me fue indicando los pasos del PDF en orden: `instalar.sh`, los alias, la copia `lab7-inicio` con `backup-estado.sh` y `alumno.sh`. En A.5 ejecuté `caso --preparar` (crea los usuarios T6 y T6_APP, las tablas, los índices y el paquete T6.APP en FREEPDB1), `caso --lista` (muestra los 23 casos y marca los 10 evaluables) y `t6 salud` (mide el AAS frente a CPU_COUNT y dio semáforo VERDE). En C01 ejecuté `caso C01` con las fases provocar (carga de 1 y de 8 sesiones), entender (llamadas/s y p95 de cada tanda), diagnosticar (AAS frente a CPU_COUNT y esperas en ASH), solucionar (pool de 2 sesiones y línea base del panel con `t6 base registrar`), validar (comprueba con las mismas métricas que mejoró) y observar (ley de Little). En cada paso me explicó qué debía salir y si mi salida era correcta.
- **Evidencia de ejecución:** docs/bitacora/lab7/evidencia/casos/20261212T180428Z_00_preparar.txt y los archivos *_C01_*.txt de la misma carpeta

## Entrada 5
- **Herramienta:** Perplexity
- **Prompt (literal, copiado tal cual):**
```text
me tienes que ir preparando las entradas de lab7-ia, es una instruccion formal del profesor dada la extension del repositorio
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, script o pregunta):** Parte A, A.4, redacción de este archivo
- **Propósito (para qué lo necesitaba):** preparar la declaración de uso de IA de este laboratorio
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Me preparó un borrador de las entradas de este archivo con los prompts literales y los campos de la plantilla, que he revisado antes de guardarlo.
- **Evidencia de ejecución:** no aplica

## Entrada 6
- **Herramienta:** Perplexity
- **Prompt (literal, copiado tal cual):**
```text
damelo todo mascado para pegar
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, script o pregunta):** Parte A, A.6, Issue #15
- **Propósito (para qué lo necesitaba):** tener el texto del Issue (título, descripción y criterios de aceptación) listo para pegar en GitHub
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Me dio el texto del Issue siguiendo el modelo del PDF, con el título, la descripción y la lista de criterios de aceptación (copia de seguridad, kit, declaración de IA, partes B a G, respuestas y verificación final). Yo lo pegué en GitHub y creé el Issue #15 con las labels performance y documentation.
- **Evidencia de ejecución:** no aplica

## Entrada 7
- **Herramienta:** Perplexity
- **Prompt (literal, copiado tal cual):**
```text
te paso mis respuestas, a partir de ellas metelas en la plantilla y devuelvemela para hacer cat echo y dejarla bien
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** docs/bitacora/lab7-respuestas.md
- **Dónde lo usé (parte, script o pregunta):** Parte B, C01, redacción de lab7-respuestas.md
- **Propósito (para qué lo necesitaba):** colocar mis respuestas de C01 dentro de la plantilla sin tener que editarla con nano
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Las respuestas de C01 las escribí yo con mis cifras y mis palabras, y el archivo se limitó a colocarlas debajo de cada pregunta, sin cambiarles el texto, y a dejar intacto el resto de la plantilla con sus títulos. Escribí el archivo con un `cat > ... <<'EOF'` y comprobé con `grep -c "^## "` que están todos los títulos.
- **Evidencia de ejecución:** docs/bitacora/lab7/evidencia/casos/20261212T182453Z_C01_observar.txt

## Entrada 8 · 2026-12-12 · Parte C · C03 (literales y análisis completos)
- **Herramienta:** Perplexity (asistente de IA).
- **Qué le pedí:** que me guiara por las seis fases del caso C03 y me ayudara a interpretar la salida de cada una (hard parses, FORCE_MATCHING_SIGNATURE, comparación literal / FORCE / bind). También le pedí un borrador de las dos respuestas de la bitácora.
- **Qué obtuve:** la explicación de que el 88 % del tiempo se iba en análisis, de que la firma única con 1.895 SQL_ID delata los literales, y de por qué CURSOR_SHARING = FORCE es un parche. Me dio además un borrador de las respuestas con mis cifras.
- **Qué hice yo:** ejecuté las seis fases en mi contenedor, comprobé que `validar` daba OK y que las cifras del borrador coincidían con la evidencia (20261212T183640Z_C03_observar.txt). Revisé las respuestas y las pegué en `lab7-respuestas.md`.

## Entrada 9 · 2026-12-12 · Parte C · C04 (informe que se desborda a TEMP)
- **Herramienta:** Perplexity (asistente de IA).
- **Qué le pedí:** que me guiara por las seis fases de C04 y me ayudara a interpretar la salida (TEMP, tipo de pasada, disparador de logon, PGA automática) y a redactar las respuestas.
- **Qué obtuve:** la explicación de que el disparador forzaba la política MANUAL con 1 MB de sort_area_size, de por qué el TOP 100 no necesita TEMP y un borrador de las respuestas con mis cifras.
- **Qué hice yo:** ejecuté las seis fases en mi contenedor, comprobé que `validar` daba OK y que las cifras coincidían con la evidencia (20261212T185046Z_C04_observar.txt). Revisé las respuestas antes de pegarlas en `lab7-respuestas.md`.

## Entrada 10 · 2026-12-12 · Parte D · C07 (EXPLAIN PLAN frente al plan real)
- **Herramienta:** Perplexity (asistente de IA).
- **Qué le pedí:** que me guiara por las seis fases de C07 y me ayudara a interpretar la salida de cada una (EXPLAIN PLAN frente a DISPLAY_CURSOR, el predicado con TO_NUMBER, el cambio de tipo del bind) y a redactar las dos respuestas de la bitácora.
- **Qué obtuve:** la explicación de que EXPLAIN PLAN no ejecuta ni mira el tipo de la variable, de que el filter(TO_NUMBER("CODIGO_POSTAL")=:B1) obliga a recorrer la tabla, y un borrador de las respuestas con mis cifras.
- **Qué hice yo:** ejecuté las seis fases en mi contenedor, comprobé que `validar` daba OK y que las cifras (coste 1449, 5.227 frente a 95 lecturas, p95 126,8 frente a 1,6 ms) coincidían con la evidencia (20261212T190302Z_C07_diagnosticar.txt, 20261212T190359Z_C07_validar.txt). Revisé las respuestas antes de pegarlas en `lab7-respuestas.md`.
