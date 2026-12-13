#!/usr/bin/env bash
# scripts/ops/consolidar_lab7.sh — consolida scripts de apoyo, rutas de lab7-ia.md y comprobaciones del Lab 7.
# Solo corrige lo MECANICO (rutas reales de evidencias y copia de scripts). No inventa prompts, explicaciones ni respuestas.
# NO hace commits: los haces tu. Sin --aplicar solo muestra lo que haria.
# Uso: scripts/ops/consolidar_lab7.sh [--aplicar] [--spools]
cd "$(git rev-parse --show-toplevel)" || exit 1
APLICAR=0; SPOOLS=0
for a in "$@"; do case "$a" in --aplicar) APLICAR=1;; --spools) SPOOLS=1;; esac; done
export IA=docs/bitacora/lab7-ia.md RESP=docs/bitacora/lab7-respuestas.md
export CASOS=docs/bitacora/lab7/evidencia/casos HERR=docs/bitacora/lab7/evidencia/herramientas INCS=docs/bitacora/lab7/evidencia/incidentes
export EST=$(sed -nE 's/^ESTUDIANTE="?(E[0-9]{3}).*/\1/p' config/.env 2>/dev/null | head -1)
export APLICAR
[ $APLICAR -eq 1 ] && echo "MODO: aplicar cambios" || echo "MODO: simulacion (usa --aplicar para escribir)"
echo "Alumno: ${EST:-NO DETECTADO en config/.env}"

echo; echo "== 1. Scripts de apoyo en scripts/ops =="
for s in montar_respuestas.py montar_c14.py montar_cf.py datos_respuestas.py estado_lab7.sh consolidar_lab7.sh; do
  if [ -f scripts/ops/$s ]; then
    if git ls-files --error-unmatch scripts/ops/$s >/dev/null 2>&1; then echo "OK      $s (en Git)"
    else echo "AVISO   $s existe pero NO esta en Git (git add scripts/ops/$s)"; fi
  else
    o=$(ls -t /tmp/$s "$HOME/$s" 2>/dev/null | head -1)
    if [ -n "$o" ]; then
      if [ $APLICAR -eq 1 ]; then cp "$o" scripts/ops/$s && echo "COPIADO $o -> scripts/ops/$s (falta git add)"
      else echo "COPIARIA $o -> scripts/ops/$s"; fi
    else echo "FALTA   $s (no esta en /tmp ni en ~)"; fi
  fi
done

echo; echo "== 2. Spools de ejecucion de los scripts (con cabecera) =="
for n in estado_lab7 datos_respuestas; do
  if ls $HERR/*_${n}.txt >/dev/null 2>&1; then echo "OK      spool de $n: $(ls $HERR/*_${n}.txt | tail -1)"
  else echo "FALTA   spool de $n (usa --aplicar --spools para generarlo)"; fi
done
if [ $SPOOLS -eq 1 ] && [ $APLICAR -eq 1 ]; then
  mkdir -p $HERR
  for par in "estado_lab7|scripts/ops/estado_lab7.sh" "datos_respuestas|python3 scripts/ops/datos_respuestas.py"; do
    n=${par%%|*}; cmd=${par#*|}
    ls $HERR/*_${n}.txt >/dev/null 2>&1 && continue
    f=$HERR/$(date -u +%Y%m%dT%H%M%SZ)_${n}.txt
    if { bash scripts/ops/cabecera.sh ops/$n && $cmd; } > "$f" 2>&1; then echo "CREADO  $f"
    else echo "ERROR   generando spool de $n (borrado); revisa los argumentos del script"; rm -f "$f"; fi
  done
fi

echo; echo "== 3. lab7-ia.md: correcciones mecanicas y revision =="
python3 - <<'PY'
import os, re, glob, sys, shutil, difflib, time
IA=os.environ["IA"]; CASOS=os.environ["CASOS"]; HERR=os.environ["HERR"]; AP=os.environ["APLICAR"]=="1"
if not os.path.isfile(IA): sys.exit("FALTA "+IA)
t0=open(IA,encoding="utf-8").read(); t=t0
def ult(p):
    l=sorted(glob.glob(p)); return l[-1] if l else None
def f1(m):
    f=ult(f"{CASOS}/*_{m.group(1)}_{m.group(2)}.txt"); return f"{CASOS}/{os.path.basename(f)}" if f else m.group(0)
def f2(m):
    f=ult(f"{CASOS}/*_{m.group(1)}_{m.group(2)}.txt"); return f"`{os.path.basename(f)}`" if f else m.group(0)
def f3(m):
    f=ult(f"{HERR}/*_{m.group(1)}.txt"); return f"{HERR}/{os.path.basename(f)}" if f else m.group(0)
t=re.sub(r"docs/bitacora/lab7/evidencia/casos/\d{8}T\.\.\._(C\d\d)_(\w+)\.txt",f1,t)
t=re.sub(r"`\.\.\._(C\d\d)_(\w+)\.txt`",f2,t)
t=re.sub(r"docs/bitacora/lab7/evidencia/herramientas/\d{8}(?:T\d{6}Z)?_(estado_lab7|datos_respuestas)\.txt",f3,t)
if t!=t0:
    print("Cambios mecanicos propuestos (rutas con '...' o fechas inventadas -> ficheros reales):")
    for l in difflib.unified_diff(t0.splitlines(),t.splitlines(),lineterm="",n=0):
        if l.startswith(("+","-")) and not l.startswith(("+++","---")): print("  "+l[:170])
    if AP:
        b=f"/tmp/lab7-ia.bak-{time.strftime('%Y%m%d%H%M%S')}.md"; shutil.copy(IA,b)
        open(IA,"w",encoding="utf-8").write(t); print("APLICADO. Copia de seguridad:",b)
else: print("Sin cambios mecanicos pendientes en rutas.")
lines=t.splitlines(); prob=[]
if "He leído la política de uso de IA de la asignatura." not in t: prob.append("Falta la primera linea obligatoria 'He leído la política de uso de IA de la asignatura.'")
if re.search(r"No he usado IA\.",t) and "## Entrada" in t: prob.append("Hay 'No he usado IA.' y entradas a la vez (FALLO en la verificacion final)")
for i,l in enumerate(lines,1):
    for mk in ("PEGA AQU","REESCRIBE","E0NN"):
        if mk in re.sub(r"`[^`]*`","",l): prob.append(f"L{i}: marcador '{mk}' sin resolver")
    if re.search(r"\.\.\._C\d\d|T\.\.\.",l): prob.append(f"L{i}: ruta abreviada con '...'")
camps=["Herramienta","Prompt literal","Código recibido","Dónde lo usé","Propósito","Qué hace","Evidencia de ejecución"]
for blk in re.split(r"(?m)^## ",t)[1:]:
    tit=blk.splitlines()[0]
    for c in camps:
        m=re.search(r"(?m)^- \**"+re.escape(c)+r":?\**:?\**(.*)$",blk)
        if not m: prob.append(f"'{tit[:40]}': falta el campo {c}")
        elif not m.group(1).strip() and c!="Prompt literal": prob.append(f"'{tit[:40]}': campo {c} vacio")
for p in sorted(set(re.findall(r"scripts/ops/[\w./-]+\.(?:py|sh)",t))):
    if not os.path.isfile(p): prob.append(f"Declaras {p} pero NO existe")
    elif os.system(f"git ls-files --error-unmatch {p} >/dev/null 2>&1")!=0: prob.append(f"{p} existe pero no esta comiteado")
for p in sorted(set(re.findall(r"docs/bitacora/[\w./-]+\.txt",t))):
    if not os.path.isfile(p): prob.append(f"Evidencia citada no existe: {p}")
print("\nPendiente de TI en lab7-ia.md (prompts literales y explicaciones con tus palabras):" if prob else "\nlab7-ia.md: sin incidencias detectables.")
for p in prob: print("  - "+p)
PY

echo; echo "== 4. Evidencias, respuestas y Git =="
python3 - <<'PY'
import os, re, glob, subprocess
CASOS=os.environ["CASOS"]; EST=os.environ.get("EST",""); RESP=os.environ["RESP"]; INCS=os.environ["INCS"]
fases="provocar entender diagnosticar solucionar validar observar".split()
casos="C01 C03 C04 C07 C08 C12 C13 C14 C17 C18".split()
for c in casos:
    n=sum(1 for f in fases if glob.glob(f"{CASOS}/*_{c}_{f}.txt"))
    print(f"  {c}: {n}/6 fases", "OK" if n==6 else "<-- INCOMPLETO")
mal=[f for f in glob.glob("docs/bitacora/lab7/evidencia/**/*.txt",recursive=True) if EST and f"alumno={EST}" not in open(f,errors="ignore").readline()]
print("  Evidencias sin cabecera alumno="+EST+":", "ninguna" if not mal else len(mal))
for f in mal[:8]: print("    -",f)
if os.path.isfile(RESP):
    r=open(RESP,encoding="utf-8").read()
    print("  Respuestas: lineas 'Evidencia:' =",len(re.findall(r"Evidencia:",r)))
    for mk in ("contentReference","oaicite","utm_source=chatgpt","utm_source=gemini","TODO","E0NN"):
        if mk in r: print("  <-- marca en respuestas:",mk)
    for e in sorted(set(re.findall(r"(\d{8}T\d{6}Z_\w+)\.txt",r))):
        if not glob.glob(f"docs/bitacora/lab7/evidencia/*/{e}.txt"): print("  <-- cita a evidencia inexistente:",e)
    for c in ("C17","C18"):
        if f"· {c} ·" not in r and c not in r: print("  <-- sin apartado",c)
else: print("  FALTA",RESP)
inc=glob.glob(f"{INCS}/*verificar*.txt")
print("  Incidentes: verificar encontrados =",len(inc),"(Parte G necesita 3 incidentes en OK)")
print("  Git, cambios sin commitear:")
out=subprocess.run(["git","status","--short"],capture_output=True,text=True).stdout.strip()
print("    "+("\n    ".join(out.splitlines()) if out else "arbol limpio"))
print("  Ultimos commits:")
print("    "+subprocess.run(["git","log","--oneline","-6"],capture_output=True,text=True).stdout.strip().replace("\n","\n    "))
PY
echo; echo "== Siguiente (lo haces tu) =="
echo "  git add scripts/ops $IA $HERR && git commit -m \"docs(lab7): consolidate AI declaration and helper scripts Refs #15\""
echo "  Despues: Parte G (incidente --mios) y scripts/lab7/09-verificacion-final.sh"
