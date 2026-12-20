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
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Aquí no se ejecuta nada. Me fue explicando cómo interpretar las salidas de cada fase: por ejemplo, que en C03 la baja se queda esperando en enq TX aunque no comparta filas con nadie, y que eso pasa porque la clave ajena de MOVIMIENTO no tiene índice. También me iba diciendo qué datos de mis evidencias convenía citar en cada respuesta y me revisó la redacción. Y me ayudó a montar las entradas de esta declaración.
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
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** El bloque entra en la carpeta del repositorio y va recorriendo los cinco casos con un bucle. Para cada caso cuenta con ls y grep cuántos ficheros de evidencia hay (tienen que ser seis) y los saca por pantalla con el nombre de la fase. Luego busca con grep en el fichero de respuestas los títulos "## Parte B" para ver qué casos tienen ya su apartado, y con git log --oneline saca los últimos ocho commits para comprobar que están hechos y subidos.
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
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Primero mira con Git en qué rama estoy y qué ficheros tengo sin subir. Después va pasando por los ficheros de evidencia y comprueba que no estén vacíos y que lleven la cabecera con mi código E014. Cuenta que cada caso tenga las seis fases. Luego parte el fichero de respuestas por casos y mira que cada uno tenga texto, que no haya párrafos repetidos y que las evidencias citadas existan y sean de ese caso. Al final imprime errores, avisos e información. No escribe ni modifica nada.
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
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** Me devolvió el borrador con todas las entradas. En las revisiones que hicimos después me fue avisando de que algunos prompts y trozos de código eran reconstruidos, y los fui sustituyendo por los reales o por «No se conserva».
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
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** El awk se lee el fichero de respuestas línea a línea y lo va copiando entero a un fichero nuevo. Cada vez que ve una línea que empieza por "## " comprueba si es el título del caso y se apunta si está dentro. Dentro del caso, al pasar por la línea que empieza por "1. " añade debajo mi primera respuesta, y al llegar a la "2. " la segunda, cada una una sola vez. Después pasé un diff contra HEAD para confirmar que solo se habían añadido líneas. Los comandos de C12 lo que hacen es un SHUTDOWN ABORT, volver a arrancar la instancia y mirar cómo quedan las cuentas: la 1 queda en 1111 porque se confirmó y la 2 vuelve a 1000 porque no. En el alert log se ve la recuperación de la instancia.
- **Evidencia de ejecución (archivo de docs/bitacora/lab8/evidencia con mi cabecera):** Commits 5a3678c (C02), a409fb7 (C03), c42b5c5 (C04), 4c6893a (C05), fdcda2f (C06), a1d83c6 (C15) y c265cfd (C12). Evidencias de C12 en docs/bitacora/lab8/evidencia/casos/: 20261219T200420Z_C12_provocar.txt, 20261219T200422Z_C12_entender.txt, 20261219T200423Z_C12_diagnosticar.txt y las fases solucionar, validar y observar.

## Entrada 7
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt (literal, copiado tal cual):**
```text
valora mi respuesta: Parte E · Pregunta 1 (obligatoria) (seguido de mi borrador de la respuesta)

preparame un script que saque de las evidencias los datos clave

damelo directamente en bash para no guarrear el repositorio

ajusta esto: (seguido de la salida de mi terminal)

toma: (seguido de mi texto reescrito)

dame el grep necesario

incluyela en el fichero de respuestas

muestrame la declaracion actual

la parte e la razone yo y tu me ayudaste a revisar la correccion y el mapeo del planteamiento con la evidencia, ya que me revisión fue generalista

te falta la repeticion de los inc porque no habia capturado bien la evidencia

dame de nuevo esa tabla completa

como corolario de ia, resume las preguntas capitales han requerido tu intervención de tutorizacion, problema planteado, solucion o aporte

valora esta version: (seguido de la declaración)
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Un script de Python de solo lectura, ejecutado por la entrada estándar con un heredoc (sin crear ficheros en el repositorio), que resume la última versión de cada fase de cada caso e incidente y escribe el resultado fuera del repositorio; la IA lo probó solo con ficheros de ejemplo y no llegué a ejecutarlo sobre mis ficheros (usé find y grep). Varios comandos find y grep para localizar mis ficheros y comprobar mis cifras; un bloque de grep con el que contrasté cada dato; un cat con heredoc que añadió mi respuesta al final de docs/bitacora/lab8-respuestas.md; y git status y git diff --stat para comprobar el cambio. No se conservan los comandos literales completos.
- **Dónde lo usé (parte, script o pregunta):** Parte E, pregunta 1 (C01 e INC-801), en docs/bitacora/lab8-respuestas.md.
- **Propósito (para qué lo necesitaba):** La reflexión de la Parte E la pensé y la escribí yo. Usé la IA como tutor para revisar si estaba bien y para comprobar que cada dato que citaba cuadraba con mis evidencias, porque mi primera revisión había sido demasiado general. También para localizar los ficheros correctos y distinguir las evidencias válidas de INC-801 de los intentos descartados.
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** La respuesta no la escribió la IA. Me señaló varios errores de contenido: que el saldo 1000 estaba citado en un fichero que mostraba 1015, que un SELECT no espera en un bloqueo de fila (solo los escritores), que «Diagnosticar antes de matar» ya estaba hecho y no era un cambio real, que «Oracle terminó solo la sesión» no tenía evidencia y se quitó, y que la nota de verificación y la declaración de IA no iban dentro de la respuesta. También me pidió repartir mejor las citas (_parametros, _verificar, _matar) y separar prevención (max_idle_blocker_time) de vigilancia. Sobre los ficheros, me dio las rutas reales (casos/ e incidentes/) y me avisó de que un C01_diagnosticar de lab7 no valía. En INC-801 me ayudó a distinguir los intentos descartados de la serie válida: hubo varias rondas (romper a las 20:52, 21:13 y 21:37; verificar a las 20:58, 21:14, 21:22 y 21:39), y la serie final es la de las 21:37 a las 21:39 (romper, diagnosticar, parametros, matar, despues, verificar); repetí el incidente porque mis primeras capturas no tenían bien la cabecera de autoría. Después me dio un bloque de grep; con mi salida contrasté cada dato (18/50/211 contra 216, 70 s, pantalla-ana, 1015, 211,29976 a 78 s, los tres waiters y el parámetro de 0 a 5) y solo ajusté «matar» a «terminar la sesión de Ana». El cat >> añade el texto al final del fichero sin tocar lo anterior, y git diff --stat confirmó que solo había 6 líneas nuevas.
- **Evidencia de ejecución (archivo de docs/bitacora/lab8/evidencia con mi cabecera):** no aplica (solo lectura de ficheros y Git, sin salida de la base de datos). Las cifras comprobadas están en casos/20261219T181207Z_C01_diagnosticar.txt, la última versión de C01_validar e incidentes/20261219T213818Z_INC-801_diagnosticar.txt, 20261219T213819Z_INC-801_parametros.txt y 20261219T213915Z_INC-801_verificar.txt; la serie válida de INC-801 es la de las 21:37 a las 21:39.

## Entrada 8
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt (literal, copiado tal cual):**
```text
examina el estado del repositorio

pero no he hecho el pull request

no, revisa que no haya error con el #

no hay manera de arreglar eso?
```
- **Código recibido (el fragmento, o la ruta del archivo donde está):**
```bash
git tag -d lab8-final
git push origin :refs/tags/lab8-final
git branch backup-conc8
git filter-branch -f --msg-filter 'sed "s/^Refs #8$/Refs #17/"' lab7-final..HEAD
git log lab7-final..HEAD --format=%B | grep -c "Refs #8"
git push --force-with-lease origin conc8-concurrencia
```
- **Dónde lo usé (parte, script o pregunta):** Parte E.3, antes de abrir el Pull Request, para corregir dos incidencias de entrega en la rama conc8-concurrencia.
- **Propósito (para qué lo necesitaba):** Dos cosas. La primera, dos commits (Part B y Part E) llevaban «Refs #8", pero mi Issue del Lab 8 es el #17 y el #8 es el PR del Lab 4. La segunda, creé la etiqueta lab8-final desde main antes de fusionar el PR, así que apuntaba a un commit sin el trabajo del Lab 8.
- **Qué hace (con mis palabras; línea a línea si es SQL corto):** La IA consultó en solo lectura mi repositorio de GitHub (PR, Issues, etiquetas y commits) y me señaló los dos errores. No escribió nada en el repositorio, y los commits y los pushes los hice yo. git tag -d y el push con los dos puntos borran la etiqueta equivocada en local y en el remoto. git branch crea una copia de seguridad de la rama. git filter-branch recorre los commits entre lab7-final y HEAD y, con sed, cambia «Refs #8» por «Refs #17» en el mensaje de cada uno, sin tocar el contenido. El grep -c comprueba que ya no queda ninguno, y push --force-with-lease sube la rama reescrita solo si nadie más la había cambiado. Lo hice antes de abrir el PR, porque la política prohíbe reescribir el historial una vez abierto.
- **Evidencia de ejecución (archivo de docs/bitacora/lab8/evidencia con mi cabecera):** no aplica (son comandos de Git, sin salida de la base de datos). Resultado en mi terminal: el grep dio 0, la rama se actualizó con «forced update» (15ed5c0...efc8884) y 09-verificacion-final.txt volvió a dar TODO OK.
