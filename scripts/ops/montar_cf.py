#!/usr/bin/env python3
import re, sys, shutil
F = "docs/bitacora/lab7-respuestas.md"
NUEVO = "/tmp/lab7-respuestas.cf.md"
BAK = "/tmp/lab7-respuestas.bak-cf.md"
APLICAR = "--aplicar" in sys.argv

R = {
"C17": [
('''El SLI es el p95 de la búsqueda por código postal y el SLO exige p95 < 20 ms. Antes (V1) hubo 1.801 llamadas con p95 = 530 ms, incumpliendo el SLO; la línea base registró el SQL_ID 0dbx7196jdajy, plan 2571571058, 1.795 ejecuciones, 146,97 ms y 5.244 gets. Usé las instantáneas AWR 103 (10:04:51) y 104 (10:06:55), que cubren la carga V1. Después (V2) el p95 bajó a 0,73 ms (SLO OK), la capacidad subió a 30.437 búsquedas (16,9 veces más) y las lecturas por ejecución cayeron a 97 frente a 5.244.''',
 ["20261213T100657Z_C17_provocar","20261213T100658Z_C17_entender","20261213T100913Z_C17_validar"]),
('''ASH mostró 198 muestras ON CPU y 63 resmgr:cpu quantum para 0dbx7196jdajy (y 44 para 4hyvggxmf6usw). AWR (103→104) cuantificó 1.795 ejecuciones, 263,8 s y 5.244 gets/ejec. ADDM reportó 316 s de DB time, AAS 2,57, y recomendó SQL Tuning Advisor sobre el mismo SQL (impacto 100%), además de señalar Resource Manager (32,88%) y PL/SQL (17,24%). Ninguna de las tres reveló la causa raíz: el plan real mostró TABLE ACCESS FULL con filter(TO_NUMBER("CODIGO_POSTAL")=:B1), que inutiliza el índice IX_T6_PED_CP. El único cambio fue desplegar buscar_cp_v2(TO_CHAR(:cp)) (parámetro VARCHAR2 en vez de NUMBER), logrando el plan 2982358210 con INDEX RANGE SCAN.''',
 ["20261213T100704Z_C17_diagnosticar","20261213T100706Z_C17_solucionar"]),
],
"C18": [
('''El SQL afectado es 8hn59jfgw00y7 (20 ejecuciones el lunes y 20 el martes). El lunes el plan fue 1767728868 con 195 lecturas/ejec y 10,1 ms. El martes cambió a 2571571058 con 5.227 lecturas/ejec y 41,5 ms. Tras cargar la línea base desde AWR (SPM), volvió al plan 1767728868 con 193 lecturas/ejec y 15,7 ms, confirmando la mejora sin tocar las estadísticas (ESTADO sigue sin histograma).''',
 ["20261213T100938Z_C18_provocar","20261213T100940Z_C18_entender","20261213T100947Z_C18_solucionar","20261213T100949Z_C18_validar"]),
('''La causa fue la desaparición del histograma de ESTADO (HISTOGRAM = NONE, METHOD_OPT = FOR ALL COLUMNS SIZE 1), recogido a las 10:09:29. El plan del martes era TABLE ACCESS FULL (250K filas, coste 1450), frente al del lunes con INDEX RANGE SCAN (20.000 filas, coste 241). Se creó la línea base SQL_PLAN_0a27u7nan424ba00b9863 (ENABLED, ACCEPTED, no FIXED, origen MANUAL-LOAD-FROM-AWR, snapshots 107-108). La evolución (TASK_216/EXEC_197) rechazó el plan nuevo SQL_PLAN_0a27u7nan424b95a18d93 (AUTO-CAPTURE, no aceptado) porque fue 0,11898 veces peor que la línea base. Queda pendiente corregir las preferencias SIZE 1 que eliminan el histograma (C13, RB-2).''',
 ["20261213T100943Z_C18_diagnosticar","20261213T100952Z_C18_observar"]),
],
}

lines = open(F, encoding="utf-8").read().split("\n")
out, i, hechos = [], 0, set()
while i < len(lines):
    l = lines[i]
    m = re.match(r"^## .*· (C17|C18) ·", l)
    if m:
        c = m.group(1); j = i + 1
        while j < len(lines) and not lines[j].startswith("#"):
            j += 1
        b = lines[i+1:j]
        qs = [k for k, x in enumerate(b) if re.match(r"^\d+\. ", x)]
        if len(qs) != len(R[c]):
            sys.exit(f"ABORTO: {c} tiene {len(qs)} preguntas, espero {len(R[c])}. Nada tocado.")
        out.append(l); out.extend(b[:qs[0]])
        for n, k in enumerate(qs):
            fin = qs[n+1] if n+1 < len(qs) else len(b)
            if [x for x in b[k+1:fin] if x.strip()]:
                print(f"AVISO {c} pregunta {n+1}: se sustituye contenido previo")
            t, ev = R[c][n]
            out += [b[k], "", t, "", "Evidencia: " + ", ".join(f"`{e}.txt`" for e in ev), ""]
        i = j; hechos.add(c); continue
    out.append(l); i += 1

if hechos != {"C17", "C18"}:
    sys.exit(f"ABORTO: solo encontre {sorted(hechos)}. Nada tocado.")
open(NUEVO, "w", encoding="utf-8").write("\n".join(out))
print("Vista previa:", NUEVO)
if APLICAR:
    shutil.copy(F, BAK); shutil.copy(NUEVO, F); print("Aplicado. Copia en", BAK)
