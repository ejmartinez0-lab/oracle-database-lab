#!/usr/bin/env bash
cd "$(git rev-parse --show-toplevel)" || exit 1
EV=docs/bitacora/lab7/evidencia
RESP=docs/bitacora/lab7-respuestas.md
IA=docs/bitacora/lab7-ia.md
FASES="provocar entender diagnosticar solucionar validar observar"
CASOS="C01 C03 C04 C07 C08 C12 C13 C14 C17 C18"
falta=0

echo "== Rama y estado Git =="
echo "Rama: $(git branch --show-current)"
git status --short
[ -z "$(git status --short)" ] && echo "Arbol limpio"
echo; echo "== Ultimos commits =="
git log --oneline -12
echo; echo "== Ficheros con cambios sin commitear en evidencia/docs =="
git status --short -- docs scripts | sed 's/^/  /'
echo; echo "== Evidencias por caso (6 fases) y si estan en Git =="
for c in $CASOS; do
  n=0; sin=""
  for f in $FASES; do
    p=$(ls $EV/casos/*_${c}_${f}.txt 2>/dev/null | tail -1)
    if [ -n "$p" ]; then
      n=$((n+1))
      git ls-files --error-unmatch "$p" >/dev/null 2>&1 || sin="$sin $f"
    fi
  done
  est="OK"; [ $n -lt 6 ] && { est="FALTAN $((6-n)) FASES"; falta=1; }
  [ -n "$sin" ] && { est="$est | SIN COMMIT:$sin"; falta=1; }
  printf "%-4s %d/6  %s\n" "$c" "$n" "$est"
done
echo; echo "== Commits de cada parte =="
for p in "Part B" "Part C" "Part D" "Part E" "Part F" "Part G"; do
  m=$(git log --oneline --grep="$p" | head -3)
  [ -n "$m" ] && echo "$p:" && echo "$m" | sed 's/^/  /' || { echo "$p: SIN COMMIT"; falta=1; }
done
echo; echo "== Respuestas =="
if [ -f "$RESP" ]; then
  echo "Marcadores pendientes (TODO / PEGA / ESTUDIANTE / E0NN):"
  grep -nE "TODO|PEGA AQU|ESTUDIANTE|E0NN" "$RESP" | head -20
  echo "Lineas 'Evidencia:' : $(grep -c 'Evidencia:' "$RESP")"
  for c in $CASOS; do
    printf "%s: %s\n" "$c" "$(grep -c "${c}_" "$RESP") citas a evidencia"
  done
else echo "No existe $RESP"; falta=1; fi
echo; echo "== Declaracion de IA =="
if [ -f "$IA" ]; then
  echo "Marcadores PEGA AQUI: $(grep -c 'PEGA AQU' "$IA")"
  echo "Menciones a scripts declarados:"
  for s in datos_respuestas montar_respuestas montar_c14 estado_lab7; do
    printf "  %-20s %s\n" "$s" "$(grep -c "$s" "$IA")"
  done
else echo "No existe $IA"; falta=1; fi
echo; echo "== Scripts no rastreados =="
git ls-files --others --exclude-standard scripts docs | sed 's/^/  /'
echo; echo "== Incidentes (Parte G) =="
ls $EV/incidentes 2>/dev/null | grep -E "verificar" | sed 's/^/  /' || echo "  ninguno"
echo; echo "== salidas fuera de Git =="
git ls-files scripts/t6/salidas | head -1 | grep -q . && { echo "FALLO: salidas esta en Git"; falta=1; } || echo "OK"
echo; [ $falta -eq 0 ] && echo "RESULTADO: nada obvio pendiente" || echo "RESULTADO: hay puntos pendientes (revisa arriba)"
