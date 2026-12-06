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



## Entrada 1: tutor durante el laboratorio
- Herramienta: Perplexity (asistente de IA)
- Prompt: "preparame el lab6-ia.md a falta de rellenar mi comentario"; "rellanamelo tu cumpliendo la norma y solo para las cuestiones realmente importantes en las que has intervenido"; "lo del que hace lo puedo rellenar despues del commit?"; "dejalo en blanco lo pendiete para que no haya problemas, regenera"; "debes incluir los prompts que te hice!"; "imprime 4"; "dame el documento de nuevo y asi me ahorro editarlo"
- Código recibido: no aplica (los comandos concretos se declaran en las entradas 2 y 3; también recibí un script de comprobación previa al commit, ~/precheck-lab6.sh, que no se entrega ni está en el repositorio)
- Dónde lo usé: Parte A, redacción de esta declaración y revisión de la política de IA
- Propósito: entender las reglas del laboratorio y comprobar que mis salidas eran las esperadas
- Qué hace:
- Evidencia de ejecución: no aplica

## Entrada 2: alias de compatibilidad de variables en 00-config.sh
- Herramienta: Perplexity (asistente de IA)
- Prompt:
- Código recibido: export CONTNAME="$CONT_NAME" VOLNAME="$VOL_NAME" PORTDB="$PORT_DB" PORTORDS="$PORT_ORDS"
- Dónde lo usé: Parte A.2, scripts/deployment/env/00-config.sh
- Propósito: que esperar-healthy.sh (con set -u) y otros scripts del Lab 5 encuentren los nombres antiguos de variables tras renombrarlos el kit
- Qué hace:
- Evidencia de ejecución: docs/bitacora/lab6/evidencia/script/00-backup-lab6-inicio.script.log

## Entrada 3: generación de las dos contraseñas de config/.env
- Herramienta: Perplexity (asistente de IA)
- Prompt:
- Código recibido: script Python con el módulo secrets, ejecutado en la terminal; la función gen(n=16) genera una cadena de 16 caracteres con mayúsculas, minúsculas, dígitos y un símbolo de !%+-_=@, y añade APP_ACADEMIA_PWD, ANA_GARCIA_PWD y ESTUDIANTE="E014" a config/.env si no existen. Los valores no se versionan.
- Dónde lo usé: Parte A.3
- Propósito: obtener contraseñas aleatorias que cumplan los requisitos del enunciado sin escribirlas en el chat ni en el repositorio
- Qué hace:
- Evidencia de ejecución: salida enmascarada en terminal (config/.env no se versiona por política); el resultado se ve en login.sql y en la cabecera alumno=E014 de la evidencia 00
