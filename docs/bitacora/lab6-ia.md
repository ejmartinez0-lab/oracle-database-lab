He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 6 · E014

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

## Entrada 4: ejecución encadenada de las Partes E a I y comandos de git
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt literal:** en las Partes E a I mi mensaje era la salida de mi terminal pegada tal cual, que conservan los logs de evidencia; los mensajes de texto fueron: "que falta hasta este punto?"; "hecho esto que nos queda?"; "dame los comandos necesarios"; "Ayúdame a rellenar los huecos [COMPLETAR] con las trazas".
- **Código recibido:** bloques bash de ejecución con comprobación de parada (r1=${PIPESTATUS[0]}, if [ "$r1" = "0" ]); en la Parte I, ALTER SYSTEM KILL SESSION '18,49214' IMMEDIATE, EXEC DBMS_SERVICE.START_SERVICE('academia_app'), ALTER USER app_academia ACCOUNT UNLOCK y SELECT estudiante_id, estado FROM admin_academia.aca_estudiantes WHERE estudiante_id=101; el script Python que sustituye las respuestas 6 y 7; y los comandos de git y del precheck para preparar los commits.
- **Dónde lo usé:** ejecución de las Partes E a H; intervención y validación de INC-601, INC-602 e INC-603 en la Parte I; respuestas 6 y 7; commits de las Partes E a I.
- **Propósito:** encadenar los pasos y parar si uno falla; aplicar la intervención más pequeña en cada incidente y validarla por el camino del consumidor; completar las respuestas con las cifras del log 03; revisar con el precheck antes de cada commit.
- **Qué hace con mis palabras:** KILL SESSION termina la sesión 18 y deshace su único registro de undo; START_SERVICE arranca el servicio academia_app para que el listener lo anuncie; ACCOUNT UNLOCK abre solo la cuenta de la aplicación; el SELECT confirma que el alumno 101 quedó ACTIVO; PIPESTATUS[0] guarda el código de salida del script y no el de tee, y el if evita seguir si un paso falla; git add, git commit y git push preparan y suben cada Parte, y el precheck comprueba cabeceras, secretos y esta declaración antes de subir.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261208T172738Z_04-tres-miradas.script.log, 20261208T172806Z_04-deltas.script.log, 20261208T172954Z_05-almacenamiento.script.log, 20261208T173007Z_05-resumable.script.log, 20261208T173041Z_05-hwm-shrink.script.log, 20261208T173250Z_06-gobierno-acceso.script.log, 20261208T173251Z_06-probar-acceso.script.log, 20261208T173535Z_07-objetos.script.log, 20261208T173541Z_07-memoria.script.log, 20261208T173552Z_07-adr-trazas.script.log, 20261208T174234Z_08-validacion-inc2.script.log, 20261208T174445Z_08-validacion-inc3.script.log y los diagnósticos *_08-diagnostico*.script.log, antes y después de cada intervención. Las sentencias KILL, START_SERVICE y UNLOCK se lanzaron desde la terminal; su efecto consta en esos diagnósticos.

## Entrada 5: Interpretación del error ORA-12514 (Parte I)
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt literal:** "Hola, estoy haciendo la guardia nocturna del Lab 6 y al intentar conectar la aplicación me sale un ORA-12514. He revisado que la base está READ WRITE. ¿Qué significa exactamente este error y qué comandos puedo ejecutar para ver si el servicio academia_app está registrado en el listener?"
- **Código recibido:** lsnrctl status y una breve explicación de V$SERVICES y V$ACTIVE_SERVICES.
- **Dónde lo usé:** Parte I, incidente INC-602.
- **Propósito:** Entender por qué el listener no reconoce el servicio y guiarme para encontrar la evidencia del fallo antes de reiniciar el servicio.
- **Qué hace:** El ORA-12514 lo da el listener cuando no tiene registrado el servicio que pide la conexión. En mi incidente la base estaba sana, pero academia_app existía y estaba parado (ARRANCADO = NO en el diagnóstico). lsnrctl status muestra qué servicios anuncia el listener y V$ACTIVE_SERVICES confirma en la base qué servicios están arrancados.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261208T174140Z_08-diagnostico-inc2.script.log y docs/bitacora/lab6/evidencia/script/20261208T174234Z_08-validacion-inc2.script.log

## Entrada 6: Diferencia entre SCOPE=MEMORY y RESET (Parte C)
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt literal:** "En la parte C.1 del laboratorio tengo que cambiar un parámetro temporalmente y luego deshacerlo. Si uso ALTER SYSTEM SET ... SCOPE=MEMORY, ¿el cambio se pierde al reiniciar? ¿Y si luego hago un ALTER SYSTEM RESET, restaura el valor del SPFILE o el de la memoria?"
- **Código recibido:** no aplica
- **Dónde lo usé:** Parte C, documentación de mis respuestas 3 y 4.
- **Propósito:** Comprender el comportamiento del parámetro antes de ejecutar los comandos para no dejar la base en un estado inconsistente.
- **Qué hace:** SCOPE=MEMORY solo afecta a la instancia actual y se pierde al reiniciar. RESET no restaura ningún valor: quita la línea del parámetro del SPFILE, de modo que en el próximo arranque vuelve a su valor por defecto. Por eso fue la vuelta atrás correcta para db_files, que no estaba fijado, y no lo habría sido para processes, que sí tenía la línea *.processes=200.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261207T000531Z_02-parametros.script.log

## Entrada 7: Script de comprobación de estado para automatizar (Parte E)
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt literal:** "Necesito un fragmento de código bash para incluir al principio de mis scripts de evidencia. Quiero que si un comando de SQLcl falla, el script bash no siga ejecutándose y me avise. ¿Cómo puedo capturar el estado de salida de sqlplus si lo estoy pasando por un pipe a tee?"
- **Código recibido:** set -o pipefail y el uso de ${PIPESTATUS[0]}.
- **Dónde lo usé:** Parte A y E, cabecera de los scripts de evidencia (ej: 04-tres-miradas.sh).
- **Propósito:** Evitar que un error en la base de datos pase desapercibido y se sigan ejecutando comandos que ensucien los logs de evidencia.
- **Qué hace:** set -o pipefail hace que el pipe (| tee) devuelva el código de error del primer comando si falla. Además, ${PIPESTATUS[0]} captura el código de salida exacto de SQLcl para poder evaluarlo con un if y detener el script.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261208T172738Z_04-tres-miradas.script.log

## Entrada 8: Diferencia entre ADMIN OPTION y GRANT OPTION (Parte G)
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt literal:** "Tengo que explicar en el laboratorio (Parte G.3) qué cae en cascada si revoco un privilegio. ¿Cuál es la diferencia práctica entre que un usuario reciba un GRANT con ADMIN OPTION o con GRANT OPTION?"
- **Código recibido:** no aplica
- **Dónde lo usé:** Parte G.3, ejercicio de la cascada (06-cascada).
- **Propósito:** Asegurarme de que entendía el mecanismo de cascada de revocación antes de hacer el ejercicio práctico y documentarlo.
- **Qué hace:** ADMIN OPTION se usa con privilegios de sistema y roles: si se revoca a quien lo recibió, lo que este ya concedió a otros no se revoca. GRANT OPTION se usa con privilegios de objeto: si se revoca, sí cae en cascada y se revocan también los privilegios que esa persona concedió a otros.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261208T173305Z_06-cascada.script.log

## Entrada 9: Interpretación de los Advisors de Memoria (Parte H.2)
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt literal:** "Estoy en la Parte H.2 del laboratorio, viendo los advisors de memoria en Oracle. ¿Cómo puedo interpretar la salida de V$MEMORY_TARGET_ADVICE para saber si mi SGA está bien dimensionada o si debería cambiar el MEMORY_TARGET? ¿Qué comandos debo ejecutar para verlo?"
- **Código recibido:** consultas a los advisors de memoria y una explicación de cómo leer la columna ESTD_DB_TIME_FACTOR.
- **Dónde lo usé:** Parte H.2, evidencia 07-memoria.
- **Propósito:** Saber qué métrica mirar para justificar si el tamaño actual de memoria es adecuado o si Oracle recomienda otro tamaño, en lugar de cambiar el parámetro a ciegas.
- **Qué hace:** Los advisors estiman el rendimiento para distintos tamaños de memoria. En el de SGA, un factor de DB time de 1 es igual que ahora, menor que 1 mejora y mayor que 1 empeora; en el de PGA se cuentan las sobreasignaciones por tamaño. Con mis cifras, duplicar la SGA a 3 072 MB daba un factor de 0,9942 (menos de un 1 %) y la PGA de 512 MB tenía 0 sobreasignaciones, así que no mejoraría.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261208T173541Z_07-memoria.script.log

## Entrada 10: Diagnóstico del Incidente 1 - Bloqueos (Parte I.2)
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt literal:** "En el Incidente 1 de la guardia nocturna, la pantalla de secretaría se queda colgada. Sé que hay un bloqueo. ¿Cómo puedo identificar exactamente qué sesión está bloqueando a cuál usando las vistas de Oracle, y cómo elijo entre usar CANCEL SQL o KILL SESSION para no cargarme el proceso equivocado?"
- **Código recibido:** SELECT sid, serial#, blocking_session, machine, event FROM v$session WHERE blocking_session IS NOT NULL; y la explicación de la diferencia entre CANCEL SQL (cancela la sentencia) y KILL SESSION (mata la sesión).
- **Dónde lo usé:** Parte I, incidente INC-601.
- **Propósito:** Identificar el bloqueador exacto y aplicar la intervención mínima necesaria para desbloquear la secretaría sin afectar a otros usuarios.
- **Qué hace:** La consulta muestra las sesiones que esperan (blocking_session IS NOT NULL) y quién las bloquea. CANCEL SQL es menos agresivo porque solo cancela la sentencia en ejecución; KILL SESSION cierra la sesión entera y deshace su transacción. Elegí KILL SESSION porque la sesión bloqueadora (SID 18) estaba esperando en PL/SQL lock timer (Idle), sin ejecutar SQL, con una transacción abierta de 1 registro de undo: CANCEL SQL no habría hecho nada y la transacción habría seguido bloqueando la fila.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261208T173807Z_08-diagnostico.script.log y docs/bitacora/lab6/evidencia/script/20261208T173932Z_08-diagnostico-inc1-despues.script.log

## Entrada 11: Control de seguridad en el Precheck para la Pull Request (Parte J)
- **Herramienta:** Perplexity (asistente de IA)
- **Prompt literal:** "Estoy en la Parte J, preparando el Pull Request final. Quiero añadir un precheck de bash para asegurarme de que no subo secretos (como las contraseñas de config/.env) ni archivos de evidencia inválidos. ¿Qué comandos puedo usar para buscar patrones de contraseñas en los archivos que voy a commitear o para verificar que las cabeceras de evidencia tienen mi código E014?"
- **Código recibido:** grep -RIn --exclude-dir=.git -E "PWD|PASSWORD|SECRET" . y grep -L "alumno=E014" docs/bitacora/lab6/evidencia/script/*.log
- **Dónde lo usé:** Parte J, scripts de verificación final y precheck.
- **Propósito:** Cumplir con el control de seguridad de la entrega y evitar subir información sensible o evidencias sin mi código de alumno al repositorio público.
- **Qué hace:** El primer comando busca de forma recursiva palabras clave como PWD, PASSWORD o SECRET en todos los archivos, excluyendo la carpeta .git. El segundo usa grep -L para listar los archivos de evidencia .log que NO contienen mi código de alumno (E014) en la cabecera. Si alguno falla, lo veo antes de hacer el commit.
- **Evidencia de ejecución:** docs/bitacora/lab6/evidencia/script/20261208T181818Z_09-verificacion-final.script.log
