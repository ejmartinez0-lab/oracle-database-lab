# Lab 6 · Postmortems de la guardia · E014

## INC-601 · Pantalla de secretaría colgada al guardar la ficha del alumno 101
- Detección: Ticket INC-601 de Secretaría (Ana García) a las 17:38 UTC, prioridad ALTA. Diagnóstico a las 17:38:07 UTC con C##OPS_RO.
- Impacto: Ana no pudo guardar la ficha del alumno 101. Su sesión (SID 43, módulo secretaria, acción ficha-alumno) llevaba 10 s esperando a las 17:38:07, desde unos 17:37:57, hasta la intervención, antes de las 17:39:32.
- Diagnóstico: Paso 1: SID 43 en enq: TX - row lock contention con bloqueador SID 18 (APP_ACADEMIA, módulo matriculas, acción cierre-periodo), que esperaba en PL/SQL lock timer (Idle). Paso 2: fila bloqueada en ACA_ESTUDIANTES, archivo 1024, bloque 780, fila 7. Paso 3: SID 18 con el TX 655382/813 en lmode 6 y block 1, SID 43 pidiéndolo (request 6). Paso 4: transacción iniciada a las 17:37:54 con 1 bloque y 1 registro de undo. Servicios arrancados y ninguna cuenta bloqueada.
- Causa raíz: Una sesión de la aplicación mantuvo una transacción con un UPDATE sin confirmar mientras esperaba, y retuvo el bloqueo de la fila que secretaría necesitaba. La base funcionaba; el problema fue una transacción abierta sin límite de tiempo en un proceso de negocio.
- Intervención: ALTER SYSTEM KILL SESSION '18,49214' IMMEDIATE como SYSDBA en FREEPDB1. Era la más pequeña: CANCEL SQL no servía porque la sesión no ejecutaba SQL y su transacción habría seguido abierta, y terminar solo esa sesión deshacía un registro de undo sin tocar la instancia. Salió ORA-00031 transitorio.
- Validación: Diagnóstico de las 17:39:32 sin esperas, bloqueos ni transacción; el alumno 101 quedó ACTIVO y 0 sesiones del módulo matriculas (diagnóstico 08-diagnostico-inc1-despues).
- Acción preventiva: Pedir al dueño de cierre-periodo que confirme o deshaga antes de esperar, y vigilar en la lista de turno las transacciones abiertas durante más de unos minutos, además de las sesiones bloqueadas.

## INC-602 · La aplicación no conecta (ORA-12514)
- Detección: Ticket INC-602 del equipo de matrículas a las 17:41 UTC, prioridad CRÍTICA. Diagnóstico a las 17:41:40.
- Impacto: Ninguna instancia de la aplicación pudo conectar durante "unos minutos" según el ticket, hasta el arranque del servicio antes de las 17:42:34.
- Diagnóstico: La base estaba sana (healthy, FREEPDB1 READ WRITE y anunciada). El paso 6 mostraba academia_app con ARRANCADO = NO; sin esperas, bloqueos ni cuentas bloqueadas. ORA-12514 lo da el listener cuando no anuncia el servicio.
- Causa raíz: El servicio academia_app existía pero estaba parado, y el listener no tenía a qué dirigir las conexiones. Mi evidencia no muestra quién lo detuvo.
- Intervención: EXEC DBMS_SERVICE.START_SERVICE('academia_app') como SYSDBA en FREEPDB1. Era la más pequeña porque no hizo falta reiniciar la base ni la PDB.
- Validación: app.sh por el servicio a las 17:42:34 (ROL_APP_ACADEMIA, 17 600 estudiantes) y diagnóstico con el paso 6 en SI.
- Acción preventiva: Comprobar tras cada arranque que academia_app figura como arrancado y mantener el estado guardado de la PDB para que el servicio no dependa de arrancarlo a mano.

## INC-603 · La aplicación no entra (ORA-28000)
- Detección: Ticket INC-603 a las 17:43 UTC, prioridad ALTA, con la nota de que se ejecutó el script trimestral de bajas. Diagnóstico a las 17:43:56.
- Impacto: La aplicación de matrículas no pudo iniciar sesión hasta el desbloqueo, antes de las 17:44:45.
- Diagnóstico: El paso 7 mostraba APP_ACADEMIA en LOCKED (bloqueo manual, no LOCKED(TIMED)) desde 2026-12-08 17:43, con perfil DEFAULT que permite 10 intentos. No había sesiones, esperas ni problemas de servicios.
- Causa raíz: El script de bajas bloqueó una cuenta de aplicación porque no distingue las cuentas de personas de las de aplicación.
- Intervención: ALTER USER app_academia ACCOUNT UNLOCK como SYSDBA en FREEPDB1. Era la más pequeña: una sola cuenta, sin cambiar la contraseña ni tocar otras.
- Validación: app.sh a las 17:44:45 (rol y 17 600 estudiantes) y diagnóstico de las 17:44:49 con el paso 7 vacío.
- Acción preventiva: Excluir las cuentas de aplicación del script de bajas y ejecutar la consulta del paso 7 tras cada pasada del script, con aviso si afecta a una cuenta de aplicación.
