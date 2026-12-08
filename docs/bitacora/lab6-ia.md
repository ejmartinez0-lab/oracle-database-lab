He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 6 · E014

<!--
CÓMO SE RELLENA (léelo y borra este comentario si quieres; el script de evaluación lo ignora)
- La PRIMERA línea es obligatoria y no se toca: «He leído la política de uso de IA de la asignatura.»
- Copia este archivo como docs/bitacora/lab6-ia.md (junto a lab6-respuestas.md) y pon tu código en el título.
  Cada laboratorio tiene el suyo: en el Lab 7 será docs/bitacora/lab7-ia.md.
  Un campo vacío es una entrada incompleta (D3: −0,5 por entrada).
- Preguntar a la IA como tutor o corregir la ortografía de un texto propio está permitido: decláralo también.
  Si no copiaste código, escribe «no aplica» en «Código recibido» y en «Evidencia de ejecución» (no cuentan como vacíos).
  Los demás campos son siempre obligatorios.
- Una entrada con TODOS los campos vacíos (la de ejemplo sin tocar) no cuenta: se ignora.
- El código copiado de una IA puntúa si lo EJECUTAS en tu contenedor, lo EXPLICAS con tus palabras,
  dices para qué lo usaste y adjuntas aquí el código y el prompt LITERAL.
-->

## Entrada 1: alias de compatibilidad de variables en 00-config.sh
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt:** "tengo un script 00-config.sh que antes usaba CONTNAME, VOLNAME, PORTDB y PORTORDS pero ahora el kit nuevo los llama CONT_NAME, VOL_NAME, PORT_DB y PORT_ORDS. El problema es que esperar-healthy.sh y otros scripts viejos usan set -u y petan porque no encuentran las variables. ¿cómo puedo hacer un apaño rápido para que sigan funcionando sin tocar todos los scripts viejos?"
- **Código recibido:** export CONTNAME="$CONT_NAME" VOLNAME="$VOL_NAME" PORTDB="$PORT_DB" PORTORDS="$PORT_ORDS"
- **Dónde lo usé:** Parte A.2, scripts/deployment/env/00-config.sh
- **Propósito:** que esperar-healthy.sh (con set -u) y otros scripts del Lab 5 encuentren los nombres antiguos de variables tras renombrarlos el kit
- **Qué hace:** Lo que hace es crear variables "alias" con los nombres viejos (CONTNAME, VOLNAME, PORTDB, PORTORDS) a partir de las nuevas que trae el kit (CONT_NAME, VOL_NAME, PORT_DB, PORT_ORDS). Así los scripts del Lab 5 que todavía usan los nombres antiguos no petan cuando se ejecutan con set -u, porque las variables existen y tienen valor. Es un parche de compatibilidad para no tener que tocar todos los scripts viejos.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261206T225635Z_00-backup-lab6-inicio.script.log

## Entrada 2: generación de las dos contraseñas de config/.env
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt:** "necesito generar dos contraseñas aleatorias de 16 caracteres para APP_ACADEMIA_PWD y ANA_GARCIA_PWD que cumplan los requisitos del lab (mayúsculas, minúsculas, números y un símbolo de !%+-_=@) y meterlas en config/.env junto con ESTUDIANTE=E014 si no existen. ¿me pasas un script de python usando secrets que lo haga y que no tenga que escribir las contraseñas a mano en ningún sitio?"
- **Código recibido:** script Python con el módulo secrets, ejecutado en la terminal; la función gen(n=16) genera una cadena de 16 caracteres con mayúsculas, minúsculas, dígitos y un símbolo de !%+-_=@, y añade APP_ACADEMIA_PWD, ANA_GARCIA_PWD y ESTUDIANTE="E014" a config/.env si no existen. Los valores no se versionan.
- **Dónde lo usé:** Parte A.3
- **Propósito:** obtener contraseñas aleatorias que cumplan los requisitos del enunciado sin escribirlas en el chat ni en el repositorio
- **Qué hace:** El script usa el módulo secrets de Python para generar dos contraseñas aleatorias de 16 caracteres, mezclando mayúsculas, minúsculas, números y un símbolo permitido. Luego las mete en config/.env junto con mi código de alumno (E014) si no estaban ya. Lo ejecuté en la terminal y no se versiona porque config/.env está en .gitignore, así que las contraseñas no acaban en el repo. La idea era no tener que inventarme contraseñas a mano ni escribirlas en ningún sitio público.
- **Evidencia de ejecución:** salida enmascarada en terminal (config/.env no se versiona por política); el resultado se ve en login.sql y en la cabecera alumno=E014 de la evidencia 00

## Entrada 3: revisión de la salida de la Parte C (C.1 y C.2)
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt:** pegué en el chat, sin texto adicional, los comandos de los bloques C.1 y C.2 del enunciado junto con su salida completa en mi terminal; después pegué también la salida de: grep -i "ORA-" docs/bitacora/lab6/evidencia/script/20261207T000710Z_02-estados-pdb.script.log | head
- **Código recibido:** no aplica
- **Dónde lo usé:** Parte C, evidencias 02-parametros y 02-estados-pdb
- **Propósito:** comprobar que la salida de C.1 y C.2 era la esperada antes de hacer commit y localizar la línea de evidencia que debía citar en la respuesta 5
- **Qué hace:** Me confirmó que los errores ORA-02095, ORA-65040, ORA-16000, ORA-65019, ORA-01035 y ORA-01109 eran los esperados y que la PDB terminaba en READ WRITE con estado guardado OPEN, y me señaló en el log la línea con el ORA-01109 para citarla. Los comandos los ejecuté yo.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261207T000531Z_02-parametros.script.log y docs/bitacora/lab6/evidencia/script/20261207T000710Z_02-estados-pdb.script.log

## Entrada 4
- **Herramienta:** Perplexity
- **Prompt literal:** en las Partes E a I mi mensaje era la salida de mi terminal pegada tal cual, que conservan los logs de evidencia; los mensajes de texto fueron: "que falta hasta este punto?"; "hecho esto que nos queda?"; "dame los comandos necesarios"; "Ayúdame a rellenar los huecos [COMPLETAR] con las trazas".
- **Código recibido:** bloques bash de ejecución con comprobación de parada (r1=${PIPESTATUS[0]}, if [ "$r1" = "0" ]); en la Parte I, ALTER SYSTEM KILL SESSION '18,49214' IMMEDIATE, EXEC DBMS_SERVICE.START_SERVICE('academia_app'), ALTER USER app_academia ACCOUNT UNLOCK y SELECT estudiante_id, estado FROM admin_academia.aca_estudiantes WHERE estudiante_id=101; el script Python que sustituye las respuestas 6 y 7; y los comandos de git y del precheck para preparar los commits.
- **Dónde lo usé:** ejecución de las Partes E a H; intervención y validación de INC-601, INC-602 e INC-603 en la Parte I; respuestas 6 y 7; commits de las Partes E a I.
- **Propósito:** encadenar los pasos y parar si uno falla; aplicar la intervención más pequeña en cada incidente y validarla por el camino del consumidor; completar las respuestas con las cifras del log 03; revisar con el precheck antes de cada commit.
- **Qué hace con mis palabras:** KILL SESSION termina la sesión 18 y deshace su único registro de undo; START_SERVICE arranca el servicio academia_app para que el listener lo anuncie; ACCOUNT UNLOCK abre solo la cuenta de la aplicación; el SELECT confirma que el alumno 101 quedó ACTIVO; PIPESTATUS[0] guarda el código de salida del script y no el de tee, y el if evita seguir si un paso falla; git add, git commit y git push preparan y suben cada Parte, y el precheck comprueba cabeceras, secretos y esta declaración antes de subir.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261208T172738Z_04-tres-miradas.script.log, 20261208T172806Z_04-deltas.script.log, 20261208T172954Z_05-almacenamiento.script.log, 20261208T173007Z_05-resumable.script.log, 20261208T173041Z_05-hwm-shrink.script.log, 20261208T173250Z_06-gobierno-acceso.script.log, 20261208T173251Z_06-probar-acceso.script.log, 20261208T173535Z_07-objetos.script.log, 20261208T173541Z_07-memoria.script.log, 20261208T173552Z_07-adr-trazas.script.log, 20261208T174234Z_08-validacion-inc2.script.log, 20261208T174445Z_08-validacion-inc3.script.log y los diagnósticos *_08-diagnostico*.script.log, antes y después de cada intervención. Las sentencias KILL, START_SERVICE y UNLOCK se lanzaron desde la terminal; su efecto consta en esos diagnósticos.
