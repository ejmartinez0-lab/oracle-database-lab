He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 7 · E014

Nivel de uso declarado: bajo. La IA se usó como apoyo de preparación, formato y tutoría; el contenido técnico y las decisiones son míos, a partir de la ejecución real y de las evidencias citadas.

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
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Me fue indicando los pasos del PDF en orden: `instalar.sh`, los alias, la copia `lab7-inicio` con `backup-estado.sh` y `alumno.sh`. En A.5 ejecuté `caso --preparar` (crea los usuarios T6 y T6_APP, las tablas, los índices y el paquete T6.APP en FREEPDB1), `caso --lista` (muestra los 23 casos y marca los 10 evaluables) y `t6 salud` (mide el AAS frente a CPU_COUNT y dio semáforo VERDE). En C01 ejecuté `caso C01` con las fases provocar, entender, diagnosticar, solucionar, validar y observar. En cada paso me explicó qué debía salir y si mi salida era correcta.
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
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Me dio el texto del Issue siguiendo el modelo del PDF, con el título, la descripción y la lista de criterios de aceptación. Yo lo pegué en GitHub y creé el Issue #15 con las labels performance y documentation.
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

## Entrada 8
- **Herramienta:** Perplexity
- **Prompt (literal, copiado tal cual):**
```text
PEGA AQUÍ tu mensaje literal de C03
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica (solo tutoría)
- **Dónde lo usé (parte, script o pregunta):** Parte C, C03, preguntas 4 y 5 de lab7-respuestas.md
- **Propósito (para qué lo necesitaba):** entender la salida de `caso C03 diagnosticar`: hard parses, tiempo de análisis y FORCE_MATCHING_SIGNATURE
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Me explicó qué significa cada cifra: los 5053 hard parses con literales frente a 28 con binds, el 88 % de tiempo analizando y la firma FORCE_MATCHING_SIGNATURE que agrupa 1895 SQL_ID ejecutados una vez. Yo redacté la respuesta con mis palabras.
- **Evidencia de ejecución:** docs/bitacora/lab7/evidencia/casos/20261212T183506Z_C03_diagnosticar.txt

## Entrada 9
- **Herramienta:** Perplexity
- **Prompt (literal, copiado tal cual):**
```text
PEGA AQUÍ tu mensaje literal de C04
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica (solo tutoría)
- **Dónde lo usé (parte, script o pregunta):** Parte C, C04, preguntas 6 y 7 de lab7-respuestas.md
- **Propósito (para qué lo necesitaba):** entender por qué el informe escribe en TEMP, el tipo de pasada y el efecto del disparador de logon
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Me explicó los conceptos OPTIMAL / ONE PASS / MULTI-PASS, que MANUAL con `sort_area_size=1MB` fuerza ir a disco aunque la instancia tenga PGA de sobra, y que un TOP-N (SORT ORDER BY STOPKEY) solo necesita KB. Yo redacté la respuesta con mis palabras.
- **Evidencia de ejecución:** docs/bitacora/lab7/evidencia/casos/20261212T184840Z_C04_diagnosticar.txt

## Entrada 10
- **Herramienta:** Perplexity
- **Prompt (literal, copiado tal cual):**
```text
PEGA AQUÍ tu mensaje literal de C07
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica (solo tutoría)
- **Dónde lo usé (parte, script o pregunta):** Parte D, C07, preguntas 8 y 9 de lab7-respuestas.md
- **Propósito (para qué lo necesitaba):** entender por qué EXPLAIN PLAN prometía índice y el plan real hacía TABLE ACCESS FULL con TO_NUMBER sobre la columna
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Me explicó el papel del bind NUMBER contra la columna VARCHAR2: Oracle convierte la columna a número, invalida el índice y EXPLAIN PLAN no lo ve porque no ejecuta ni conoce el tipo del bind. Yo redacté la respuesta con mis palabras.
- **Evidencia de ejecución:** docs/bitacora/lab7/evidencia/casos/20261212T190506Z_C07_observar.txt
