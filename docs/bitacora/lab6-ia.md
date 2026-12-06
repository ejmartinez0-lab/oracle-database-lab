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
- Herramienta: Perplexity (asistente de IA)
- Prompt: "tengo un script 00-config.sh que antes usaba CONTNAME, VOLNAME, PORTDB y PORTORDS pero ahora el kit nuevo los llama CONT_NAME, VOL_NAME, PORT_DB y PORT_ORDS. El problema es que esperar-healthy.sh y otros scripts viejos usan set -u y petan porque no encuentran las variables. ¿cómo puedo hacer un apaño rápido para que sigan funcionando sin tocar todos los scripts viejos?"
- Código recibido: export CONTNAME="$CONT_NAME" VOLNAME="$VOL_NAME" PORTDB="$PORT_DB" PORTORDS="$PORT_ORDS"
- Dónde lo usé: Parte A.2, scripts/deployment/env/00-config.sh
- Propósito: que esperar-healthy.sh (con set -u) y otros scripts del Lab 5 encuentren los nombres antiguos de variables tras renombrarlos el kit
- Qué hace: Lo que hace es crear variables "alias" con los nombres viejos (CONTNAME, VOLNAME, PORTDB, PORTORDS) a partir de las nuevas que trae el kit (CONT_NAME, VOL_NAME, PORT_DB, PORT_ORDS). Así los scripts del Lab 5 que todavía usan los nombres antiguos no petan cuando se ejecutan con set -u, porque las variables existen y tienen valor. Es un parche de compatibilidad para no tener que tocar todos los scripts viejos.
- Evidencia de ejecución: docs/bitacora/lab6/evidencia/script/00-backup-lab6-inicio.script.log

## Entrada 2: generación de las dos contraseñas de config/.env
- Herramienta: Perplexity (asistente de IA)
- Prompt: "necesito generar dos contraseñas aleatorias de 16 caracteres para APP_ACADEMIA_PWD y ANA_GARCIA_PWD que cumplan los requisitos del lab (mayúsculas, minúsculas, números y un símbolo de !%+-_=@) y meterlas en config/.env junto con ESTUDIANTE=E014 si no existen. ¿me pasas un script de python usando secrets que lo haga y que no tenga que escribir las contraseñas a mano en ningún sitio?"
- Código recibido: script Python con el módulo secrets, ejecutado en la terminal; la función gen(n=16) genera una cadena de 16 caracteres con mayúsculas, minúsculas, dígitos y un símbolo de !%+-_=@, y añade APP_ACADEMIA_PWD, ANA_GARCIA_PWD y ESTUDIANTE="E014" a config/.env si no existen. Los valores no se versionan.
- Dónde lo usé: Parte A.3
- Propósito: obtener contraseñas aleatorias que cumplan los requisitos del enunciado sin escribirlas en el chat ni en el repositorio
- Qué hace: El script usa el módulo secrets de Python para generar dos contraseñas aleatorias de 16 caracteres, mezclando mayúsculas, minúsculas, números y un símbolo permitido. Luego las mete en config/.env junto con mi código de alumno (E014) si no estaban ya. Lo ejecuté en la terminal y no se versiona porque config/.env está en .gitignore, así que las contraseñas no acaban en el repo. La idea era no tener que inventarme contraseñas a mano ni escribirlas en ningún sitio público.
- Evidencia de ejecución: salida enmascarada en terminal (config/.env no se versiona por política); el resultado se ve en login.sql y en la cabecera alumno=E014 de la evidencia 00
