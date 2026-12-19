He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 8 · E014

## Entrada 1
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt (literal, copiado tal cual):**
```text
preparame las entradas con tus intervenciones de golpe

antes de seguir tu tuorizacion pueden incluirmela en lab8-ia.md no hay regla al contrario así me facilitas su redacción. completalo hasta el momento en base a nuestra conversacion hastas ahora

corrigelo automaticamente y completa todo, si tienes que generar mas entradas generalas no viola ninguna norma son fruto de nuestra interacción y comandos genericos comprensibles, redactalos
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica (respuesta textual).
- **Dónde lo usé (parte, script o pregunta):** Partes B y C, casos C13, C01, C02, C03, C04, C05, C06, C09, C12, C14 y C15 (fases entender, diagnosticar, solucionar, validar y observar) y las preguntas 1 y 2 de cada uno en docs/bitacora/lab8-respuestas.md. También para redactar esta declaración.
- **Propósito (para qué lo necesitaba):** Usarla como tutor: entender qué demuestra cada salida del kit (por ejemplo, la espera por una FK sin índice en C03 o la actualización perdida en C04), revisar mis respuestas antes de subirlas y redactar esta declaración a partir de nuestra conversación. Las respuestas del fichero lab8-respuestas.md las redacté yo.
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** No ejecuta código. Me explicó cómo leer las salidas de cada fase, por ejemplo que en C03 la baja espera en enq TX aunque no comparta filas con nadie porque la clave ajena de MOVIMIENTO no tiene índice. Me señaló qué datos de mis evidencias citar en cada respuesta y revisó mi redacción. También me ayudó a redactar las entradas de esta declaración.
- **Evidencia de ejecución (archivo de docs/bitacora/lab8/evidencia con mi cabecera):** no aplica (consulta de tutoría, sin ejecución sobre la base).

## Entrada 2
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt (literal, copiado tal cual):**
```text
que nos falta por completar hasta este punto c09, nos hemos dejado algo, vamos en orden? revisa el material excluye la declaracion de ia
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):**
```bash
cd ~/oracle-database-lab
for c in C13 C01 C02 C03 C04; do
  echo "== $c: $(ls docs/bitacora/lab8/evidencia/casos/ 2>/dev/null | grep -c "_${c}_") fases"
  ls docs/bitacora/lab8/evidencia/casos/ | grep "_${c}_" | sed 's/.*_//'
done
grep -n "^## Parte B" docs/bitacora/lab8-respuestas.md
git log --oneline -8
```
- **Dónde lo usé (parte, script o pregunta):** Parte B, antes de empezar C09, para comprobar que no me faltaba nada de C13, C01, C02, C03 y C04.
- **Propósito (para qué lo necesitaba):** Confirmar que cada caso tiene sus seis fases de evidencia, que las respuestas están en el fichero y que todo está commiteado y subido.
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Entra en la carpeta del repositorio y recorre los cinco casos con un bucle. Para cada uno cuenta con ls y grep cuántos ficheros de evidencia tiene (deben ser seis) y los lista con el nombre de la fase. Después busca con grep en el fichero de respuestas los títulos "## Parte B" para ver qué casos tienen apartado, y con git log --oneline muestra los últimos ocho commits para ver que están hechos y subidos.
- **Evidencia de ejecución (archivo de docs/bitacora/lab8/evidencia con mi cabecera):** no aplica (son comandos de consulta del sistema de ficheros y de Git, sin salida de la base de datos).

## Entrada 3
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt (literal, copiado tal cual):**
```text
importante comprobar hasta ahora que todo esta correcto y con su formato: respuestas, evidencia, ia etc. hazlo o dame una herramienta para hacerlo
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** script de Python /tmp/auditoria_lab8.py (fuera del repositorio, solo lectura), más un comando para ejecutar el verificador autoria.py y ver el final de lab8-ia.md.
- **Dónde lo usé (parte, script o pregunta):** Partes B y C, antes de empezar la Parte D, como revisión del estado de respuestas, evidencias y bitácora de IA.
- **Propósito (para qué lo necesitaba):** Comprobar de una sola vez que cada caso tiene sus seis fases de evidencia con mi cabecera, que mis respuestas no tienen huecos ni citan ficheros inexistentes y que no queda nada sin subir.
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** El script lee con Git la rama y los ficheros sin subir. Después recorre los ficheros de evidencia y comprueba que no estén vacíos y que tengan la cabecera con mi código E014. Cuenta que cada caso tenga las seis fases. Luego parte el fichero de respuestas por casos y mira que cada uno tenga texto, que no haya párrafos repetidos y que las evidencias citadas existan y sean de ese caso. Al final imprime errores, avisos e información. No escribe ni modifica nada.
- **Evidencia de ejecución (archivo de docs/bitacora/lab8/evidencia con mi cabecera):** no aplica (solo lee ficheros y Git, sin salida de la base de datos). Resultado: sin errores reales; los marcados eran falsos positivos y los comprobé a mano.

## Entrada 4
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt (literal, copiado tal cual):**
```text
hagamos una reflexion sobre el fichero, el fichero lo puedes rellenar enteramente tu ya que aprovecho tu tutoria, tienes el historial de los prompts en la conversacion y sabes que ayudas criticas y de soporte, correcciones que me has dado, reescribe el fichero de manera completa correcta y consistente
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica (borrador de texto en Markdown).
- **Dónde lo usé (parte, script o pregunta):** Redacción de esta declaración (docs/bitacora/lab8-ia.md), antes de la Parte D.
- **Propósito (para qué lo necesitaba):** Tener un borrador con la estructura y los siete campos de cada entrada para revisarlo y reescribirlo yo.
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** No ejecuta nada. Me dio una plantilla de entradas, marcó qué datos no podía conocer y me pidió que le diera los prompts literales en lugar de inventarlos.
- **Evidencia de ejecución (archivo de docs/bitacora/lab8/evidencia con mi cabecera):** no aplica (no se ejecuta código).

## Entrada 5
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt (literal, copiado tal cual):**
```text
dejamelo hecho para qque lo reescriba yo con mis palabras y te lo devuelvo para que cuadres formato
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica (borrador de texto en Markdown).
- **Dónde lo usé (parte, script o pregunta):** Redacción de esta declaración, tras el borrador de la entrada 4.
- **Propósito (para qué lo necesitaba):** Obtener un borrador completo para reescribirlo yo y que luego se revisara el formato.
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Me devolvió el borrador de todas las entradas. En las revisiones siguientes me señaló que algunos prompts y fragmentos de código eran reconstruidos y los sustituí por los reales o por «No se conserva».
- **Evidencia de ejecución (archivo de docs/bitacora/lab8/evidencia con mi cabecera):** no aplica (no se ejecuta código).

## Entrada 6
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt (literal, copiado tal cual):**
```text
No se conserva el prompt literal de esta consulta.
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No se conserva el código literal. Eran los scripts de inserción de respuestas (awk) y los comandos de C12 (SHUTDOWN ABORT, arranque de la instancia y lectura del alert log).
- **Dónde lo usé (parte, script o pregunta):** Parte B (C02, C03, C04) y Parte C (C05, C06, C12, C15), al insertar mis respuestas en docs/bitacora/lab8-respuestas.md y al resolver C12.
- **Propósito (para qué lo necesitaba):** Colocar mis respuestas bajo las preguntas de cada caso sin tocar el resto del fichero y ejecutar el caso C12.
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** El awk lee el fichero de respuestas línea a línea y lo copia entero a un fichero nuevo. Cuando ve una línea que empieza por "## " mira si es el título del caso y apunta si está dentro. Dentro del caso, al pasar por la línea que empieza por "1. " añade debajo mi primera respuesta, y al llegar a la "2. " la segunda, cada una una sola vez. Después comparé con diff contra HEAD que solo se habían añadido líneas. Los comandos de C12 provocan un SHUTDOWN ABORT, arrancan de nuevo la instancia y comprueban las cuentas: la cuenta 1 queda en 1111 porque se confirmó y la cuenta 2 vuelve a 1000 porque no. El alert log muestra la recuperación de la instancia.
- **Evidencia de ejecución (archivo de docs/bitacora/lab8/evidencia con mi cabecera):** Commits 5a3678c (C02), a409fb7 (C03), c42b5c5 (C04), 4c6893a (C05), fdcda2f (C06), a1d83c6 (C15) y c265cfd (C12). Evidencias de C12 en docs/bitacora/lab8/evidencia/casos/: 20261219T200420Z_C12_provocar.txt, 20261219T200422Z_C12_entender.txt, 20261219T200423Z_C12_diagnosticar.txt y las fases solucionar, validar y observar.
