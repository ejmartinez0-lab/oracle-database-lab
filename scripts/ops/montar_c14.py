#!/usr/bin/env python3
import re, sys, shutil

F = "docs/bitacora/lab7-respuestas.md"
NUEVO = "/tmp/lab7-respuestas.c14.md"
BAK = "/tmp/lab7-respuestas.bak-c14.md"
APLICAR = "--aplicar" in sys.argv

R = [
('''Antes: 34,9 ms y 5.266 lecturas lógicas por apertura (30 aperturas), con TABLE ACCESS FULL en PEDIDO (hash 2571571058, coste 1449) y E-Rows 24.886 frente a 2.056 reales; de los 5 índices existentes, ninguno combina estado, canal y fecha. Creé ix_t6_c14_pend (estado, canal, fecha_pedido) INVISIBLE ONLINE (VALID, 3.206 bloques hoja); con el índice invisible el plan seguía en TABLE ACCESS FULL, y probándolo solo en mi sesión con optimizer_use_invisible_indexes = TRUE pasó a hash 2691093566 con INDEX RANGE SCAN y 116 buffers (10 en el índice, A-Rows 2.056). Tras ALTER INDEX ... VISIBLE, el panel baja a 0,69 ms y 118 lecturas, y la validación confirma índice VISIBLE/VALID usado por el panel publicado (118 frente a 5.266).''',
 ["20261213T090844Z_C14_provocar", "20261213T090846Z_C14_entender", "20261213T090848Z_C14_diagnosticar", "20261213T090853Z_C14_solucionar", "20261213T090855Z_C14_validar"]),
('''El redo de cambiar el canal de 20.000 pedidos es 9.007 KB sin mantener el índice, 10.403 KB con el índice INVISIBLE y 10.403 KB con el índice VISIBLE, y el índice queda final en VISIBLE y VALID. Eso demuestra que el coste de escritura lo paga el índice por existir y mantenerse, no por ser visible: invisible y visible generan el mismo redo (~1.400 KB más, ~15 %), así que la invisibilidad sirve para probar el plan sin comprometer a los demás usuarios, no para ahorrar escrituras.''',
 ["20261213T090859Z_C14_observar"]),
]

lines = open(F, encoding="utf-8").read().split("\n")
out, i, hecho = [], 0, False
while i < len(lines):
    l = lines[i]
    if l.startswith("## ") and "· C14 ·" in l:
        j = i + 1
        while j < len(lines) and not lines[j].startswith("#"):
            j += 1
        b = lines[i + 1:j]
        qs = [k for k, x in enumerate(b) if re.match(r"^\d+\. ", x)]
        if len(qs) != len(R):
            sys.exit(f"ABORTO: C14 tiene {len(qs)} preguntas y espero {len(R)}. No se ha tocado nada.")
        out.append(l); out.extend(b[:qs[0]])
        for n, k in enumerate(qs):
            fin = qs[n + 1] if n + 1 < len(qs) else len(b)
            viejo = [x for x in b[k + 1:fin] if x.strip()]
            if viejo:
                print(f"AVISO pregunta {n+1}: se sustituyen {len(viejo)} lineas anteriores")
            t, ev = R[n]
            out += [b[k], "", t, "", "Evidencia: " + ", ".join(f"`{e}.txt`" for e in ev), ""]
        i, hecho = j, True
        continue
    out.append(l); i += 1

if not hecho:
    sys.exit("ABORTO: no encuentro el apartado C14.")
open(NUEVO, "w", encoding="utf-8").write("\n".join(out))
print("Vista previa:", NUEVO)
if APLICAR:
    shutil.copy(F, BAK); shutil.copy(NUEVO, F)
    print("Aplicado. Copia previa en", BAK)
