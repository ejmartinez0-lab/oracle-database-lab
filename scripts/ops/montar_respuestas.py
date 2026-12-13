#!/usr/bin/env python3
import re, sys, shutil

F = "docs/bitacora/lab7-respuestas.md"
NUEVO = "/tmp/lab7-respuestas.nuevo.md"
BAK = "/tmp/lab7-respuestas.bak.md"
APLICAR = "--aplicar" in sys.argv

R = {
"C01": [
('''Con 1 sesión se midieron 2,8 llam/s y un p95 de 396,9 ms; con 2 sesiones, 5,0 llam/s y 448 ms; y con 8, 3,9 llam/s y un p95 de 2625,1 ms. La p95 más baja es la de 1 sesión, pero el mayor throughput está en 2 sesiones, con una p95 unas 5,9 veces menor que con 8. Recomiendo 2 sesiones (CPU_COUNT = 2): es el mejor equilibrio entre throughput y latencia.''',
 ["20261212T181713Z_C01_entender", "20261212T182423Z_C01_validar"]),
('''Con 8 sesiones domina resmgr:cpu quantum (219 muestras, 71,8%), seguido de ON CPU (84, 27,5%). Significa que las sesiones esperan turno de CPU porque el Resource Manager de Oracle Free limita la instancia a 2 CPUs (CPU_COUNT = 2): el trabajo no va más rápido, hace cola.''',
 ["20261212T182039Z_C01_diagnosticar"]),
('''Little N = X × R: N1 da 2,8 × 0,342 ≈ 0,9 (real 1) y N2 da 5,0 × 0,389 ≈ 2,0 (real 2), ambos coherentes. En N8 sale 3,9 × 1,632 ≈ 6,4 frente a 8 sesiones; esa desviación encaja con el AAS de 6 medido por ASH, señal de que no todas las sesiones están activas a la vez por la cola de CPU.''',
 ["20261212T182453Z_C01_observar"]),
],
"C03": [
('''Con literales: 5000 llamadas, 6850 ms totales (1,37 ms/ficha) y 5053 hard parses. Con variables de enlace: 330 ms (0,066 ms/ficha) y 28 hard parses. Con CURSOR_SHARING = FORCE: 530 ms (0,106 ms/ficha) y 31 hard parses; alivia mucho pero no iguala a la solución real, que es usar binds en la aplicación.''',
 ["20261212T183541Z_C03_solucionar", "20261212T183640Z_C03_observar"]),
('''FORCE es un puente porque sustituye los literales por :"SYS_B_0" sin tocar el código, pero cambia también los literales que dan selectividad al optimizador y oculta el defecto; se pone por sesión, servicio o PDB y se retira después. El DBA lo delata en V$SQL por FORCE_MATCHING_SIGNATURE: una firma (14573098645096361820) agrupa 1895 SQL_ID ejecutados una sola vez, señal de que la aplicación no usa binds.''',
 ["20261212T183506Z_C03_diagnosticar"]),
],
"C04": [
('''Antes: LEGADO con 1.000.000 de filas, 4850 ms, 5456 bloques de TEMP escritos y leídos, pasada 1 PASS (43 MB de TEMP) y política MANUAL. Después: AUTO_COMPLETO en 1310 ms, 0 TEMP y OPTIMAL; AUTO_TOP100 en 180 ms, 0 TEMP y OPTIMAL. El disparador de logon t6.c04_legado forzaba MANUAL y sort_area_size = 1 MB, anulando la PGA automática.''',
 ["20261212T184455Z_C04_provocar", "20261212T184840Z_C04_diagnosticar", "20261212T184931Z_C04_solucionar"]),
('''El TOP 100 cabe en memoria porque un SORT ORDER BY STOPKEY solo retiene 100 filas y necesita KB (MB_OPTIMO = 0,0, OPTIMAL). El informe completo debe ordenar el millón de filas y necesita 48 MB, pero con MANUAL solo tenía 1 MB: hacía 1 PASS a TEMP (43 MB). Al quitar el disparador y con la PGA automática, el completo también pasó a OPTIMAL (63,7 MB).''',
 ["20261212T184840Z_C04_diagnosticar", "20261212T185046Z_C04_observar"]),
],
"C07": [
('''El predicado es filter(TO_NUMBER("CODIGO_POSTAL")=:B1). Sale de que CODIGO_POSTAL es texto y el bind :B1 es NUMBER (el plan muestra Peeked Binds :B1 (NUMBER): 30038); Oracle convierte la columna a número y eso invalida el índice IX_T6_PED_CP, forzando un TABLE ACCESS FULL en cada búsqueda.''',
 ["20261212T190302Z_C07_diagnosticar"]),
('''V1: 40 búsquedas, p50 de 105,3 ms, p95 de 126,8 ms y 5227 gets por ejecución (full scan). V2 con índice: la p95 baja a 1,6 ms y las lecturas a 95 por búsqueda. EXPLAIN PLAN no lo vio porque no ejecuta ni conoce el tipo real del bind (lo trata como texto y predice INDEX RANGE SCAN); solo DISPLAY_CURSOR con peeked binds revela la conversión TO_NUMBER y el full scan.''',
 ["20261212T190142Z_C07_entender", "20261212T190359Z_C07_validar"]),
],
"C08": [
('''Antes: E-Rows 3 en CLIENTE (filtro ciudad + comunidad) frente a 56 reales; arriba estima 28/30 frente a 599 reales. Después del grupo de columnas: E-Rows 50 frente a 56 reales y, arriba, 496/500 frente a 599. La primera línea donde se separan es el TABLE ACCESS BY INDEX ROWID sobre CLIENTE con el filter de COMUNIDAD (Id 3), donde nace el error.''',
 ["20261212T194111Z_C08_diagnosticar", "20261212T194156Z_C08_solucionar"]),
('''El optimizador asumía independencia entre CIUDAD y COMUNIDAD: 100.000 × 1/2000 × 1/17 ≈ 2,9 clientes. Pero están correlacionadas (MAX_COMUNIDADES_POR_CIUDAD = 1, cada ciudad pertenece a una sola comunidad), así que la selectividad conjunta real es mucho mayor: 56 clientes. El grupo de columnas da estadística de la combinación y corrige la estimación a 50.''',
 ["20261212T194037Z_C08_entender"]),
],
"C12": [
('''Según las estadísticas CARRITO tenía 100 filas y en realidad 200.100 (error de 2000 veces). Antes: NESTED LOOPS con 212K buffers (200K visitas al índice PK y a la tabla). Después de recoger estadísticas: HASH JOIN con TABLE ACCESS FULL en ambas tablas y solo 5907 buffers. La causa era STALE = YES con 200.000 inserts sin recoger.''',
 ["20261213T083144Z_C12_entender", "20261213T083208Z_C12_diagnosticar", "20261213T083308Z_C12_validar"]),
('''La tarea automática recoge en la ventana de mantenimiento (SATURDAY_WINDOW y SUNDAY_WINDOW desde las 06:00, 20 h de duración) y con STALE_PERCENT = 10; mi carga fue a las 08:31 y el informe se lanza después, así que el plan malo ya está en uso. Debe recoger el proceso que carga, al terminar el job (GATHER_TABLE_STATS en el propio job, runbook RB-2), sin esperar al automático.''',
 ["20261213T083336Z_C12_observar"]),
],
"C13": [
('''Ciclo: 1) pendientes con PUBLISH = FALSE y GATHER_TABLE_STATS, que se comprueba en DBA_TAB_PENDING_STATS (1.000.000) frente a DBA_TAB_STATISTICS. 2) Probar en sesión con optimizer_use_pending_statistics = TRUE y EXPLAIN PLAN, que se ve en PLAN_TABLE (185277). 3) PUBLISH_PENDING_STATS y PUBLISH = TRUE, con DBA_TAB_STATISTICS en STALE = NO. 4) Ensayo de restaurar con RESTORE_TABLE_STATS a un instante (ESTADO seguía en FREQUENCY), que se consulta en DBA_TAB_STATS_HISTORY. 5) LOCK_TABLE_STATS, con STATTYPE_LOCKED = ALL.''',
 ["20261213T083711Z_C13_solucionar", "20261213T083826Z_C13_observar"]),
('''Al recoger sobre estadísticas bloqueadas se obtiene ORA-20005: object statistics are locked (stattype = ALL), un aviso intencionado de que la tabla está protegida (típico de las tablas de trabajo). En mi evidencia ejecuté UNLOCK_TABLE_STATS para devolverla a su estado; la otra vía, si de verdad hace falta recoger sin desbloquear, es GATHER_TABLE_STATS(..., force => TRUE), una decisión consciente y documentada.''',
 ["20261213T083826Z_C13_observar"]),
],
}

lines = open(F, encoding="utf-8").read().split("\n")
out, i, avisos = [], 0, []
while i < len(lines):
    l = lines[i]
    caso = next((c for c in R if l.startswith("## ") and f"· {c} ·" in l), None)
    if not caso:
        out.append(l); i += 1; continue
    j = i + 1
    while j < len(lines) and not lines[j].startswith("#"):
        j += 1
    bloque = lines[i + 1:j]
    qs = [k for k, x in enumerate(bloque) if re.match(r"^\d+\. ", x)]
    if len(qs) != len(R[caso]):
        sys.exit(f"ABORTO: {caso} tiene {len(qs)} preguntas y espero {len(R[caso])}. No se ha tocado nada.")
    out.append(l)
    out.extend(bloque[:qs[0]])
    for n, k in enumerate(qs):
        fin = qs[n + 1] if n + 1 < len(qs) else len(bloque)
        viejo = [x for x in bloque[k + 1:fin] if x.strip()]
        if viejo:
            avisos.append(f"{caso} pregunta {n+1}: se sustituyen {len(viejo)} lineas anteriores")
        txt, ev = R[caso][n]
        out += [bloque[k], "", txt, "", "Evidencia: " + ", ".join(f"`{e}.txt`" for e in ev), ""]
    i = j

open(NUEVO, "w", encoding="utf-8").write("\n".join(out))
print("\n".join(avisos) or "Sin respuestas previas que sustituir")
print("Vista previa:", NUEVO)
if APLICAR:
    shutil.copy(F, BAK); shutil.copy(NUEVO, F)
    print("Aplicado. Copia previa en", BAK)
