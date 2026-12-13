#!/usr/bin/env python3
"""Solo LEE tu evidencia y arma un cuaderno de datos por pregunta (sin respuestas).
Uso: python3 scripts/ops/datos_respuestas.py [carpeta_evidencia] [salida.md]
"""
import glob, os, re, sys

EVID = sys.argv[1] if len(sys.argv) > 1 else "docs/bitacora/lab7/evidencia/casos"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/datos-respuestas.md"

P = [
 (1, "C01", "Cuantas llamadas por segundo y que p95 tuviste con 1, 2 y 8 sesiones? Que numero de sesiones recomiendas y por que?", ["entender", "validar", "observar"]),
 (2, "C01", "Que evento domina con 8 sesiones y que significa en Oracle Free?", ["diagnosticar"]),
 (3, "C01", "Comprueba la ley de Little N = X * R con tus tres medidas.", ["observar"]),
 (4, "C03", "Analisis completos y tiempo con literales, con variables de enlace y con CURSOR_SHARING=FORCE (tus cifras).", ["provocar", "diagnosticar", "solucionar", "validar", "observar"]),
 (5, "C03", "Por que FORCE es un puente y no la solucion? Que ve el DBA en V$SQL que lo delata (FORCE_MATCHING_SIGNATURE)?", ["diagnosticar", "observar"]),
 (6, "C04", "Bloques de TEMP, tipo de pasada y tiempo del informe antes y despues. Que hacia el disparador de logon?", ["provocar", "entender", "diagnosticar", "solucionar", "validar"]),
 (7, "C04", "Por que el TOP 100 cabe en memoria y el informe completo no?", ["diagnosticar", "solucionar", "observar"]),
 (8, "C07", "Copia el predicado que delata el problema en el plan real y explica de donde sale.", ["diagnosticar"]),
 (9, "C07", "Lecturas y p95 de V1 y V2. Por que EXPLAIN PLAN no lo vio?", ["entender", "diagnosticar", "solucionar", "validar"]),
 (10, "C08", "Estimacion y filas reales antes y despues del grupo de columnas. En que linea del plan se separan por primera vez?", ["entender", "diagnosticar", "solucionar", "validar"]),
 (11, "C08", "Por que el optimizador multiplicaba mal las dos selectividades?", ["entender", "observar"]),
 (12, "C12", "Filas segun las estadisticas y reales, metodo de union y lecturas antes y despues.", ["entender", "diagnosticar", "solucionar", "validar"]),
 (13, "C12", "Por que la tarea automatica no lo habria arreglado a tiempo? Quien debe recoger y cuando?", ["diagnosticar", "observar"]),
 (14, "C13", "Describe el ciclo que seguiste (pendientes, probar, publicar, restaurar, bloquear) con la vista que comprueba cada paso.", ["solucionar", "validar", "observar"]),
 (15, "C13", "Que error obtuviste al recoger sobre estadisticas bloqueadas y como se recoge si de verdad hace falta?", ["observar"]),
]

NOISE = re.compile(r"^(EVIDENCIA |\s*$|ORA-06512|.*>\s*(SET |EXIT|PROMPT|COLUMN |ALTER SESSION SET CONTAINER))")

def latest(caso, fase):
    f = sorted(glob.glob(os.path.join(EVID, f"*_{caso}_{fase}.txt")))
    return f[-1] if f else None

def limpio(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return [l.rstrip() for l in fh if not NOISE.match(l)]

out = ["# Datos de mi evidencia por pregunta (solo datos, sin respuestas)\n"]
for n, caso, enun, fases in P:
    out.append(f"\n## Pregunta {n} - {caso}\n**{enun}**\n")
    for fase in fases:
        p = latest(caso, fase)
        if not p:
            out.append(f"\n### {caso} {fase}: NO HAY EVIDENCIA\n")
            continue
        out.append(f"\n### {caso} {fase} -> `{os.path.basename(p)}`\n```text")
        out.extend(limpio(p))
        out.append("```")
open(OUT, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("Escrito:", OUT)
