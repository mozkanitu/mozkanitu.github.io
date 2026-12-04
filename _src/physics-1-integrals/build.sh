#!/bin/sh
# Build the FIZ 101 handout "Integrals for mass and moment of inertia" in two versions:
#   integrals.pdf           the worked examples (each problem followed by its solution)
#   integrals-problems.pdf  the problems only (the same file with \solutionsfalse)
# Needs pdflatex and latexmk, with the TeX Live packages listed in ../physics-1-notes/build.sh,
# and the shared style ../physics-1-notes/fiz101notes.sty.
# Usage: sh _src/physics-1-integrals/build.sh [output folder]
#   (default: /tmp/claude-0/s/097302489477/scratchpad/integrals/out)
# Builds in a temporary folder, so no build files are left next to the source. Prints, for each
# version, the number of pages, overfull boxes and undefined references, or the LaTeX error.
HERE=$(cd "$(dirname "$0")" && pwd)
STY=$(cd "$HERE/../physics-1-notes" && pwd)
OUT=${1:-/tmp/claude-0/s/097302489477/scratchpad/integrals/out}
mkdir -p "$OUT" || exit 1
OUT=$(cd "$OUT" && pwd)
TMP=$(mktemp -d)
cp "$HERE/integrals.tex" "$TMP/"
printf '%s\n' '\def\problemsonly{}' '\input{integrals}' > "$TMP/integrals-problems.tex"
FAIL=0
for job in integrals integrals-problems; do
  if (cd "$TMP" && TEXINPUTS="$STY:" latexmk -pdf -interaction=nonstopmode -halt-on-error "$job.tex" >/dev/null 2>&1); then
    cp "$TMP/$job.pdf" "$OUT/$job.pdf"
    LOG="$TMP/$job.log"
    PAGES=$(sed -n 's/^Output written on .* (\([0-9]*\) page.*/\1/p' "$LOG" | tail -n 1)
    OVER=$(grep -c 'Overfull' "$LOG")
    UNDEF=$(grep -c -i 'undefined' "$LOG")
    echo "$job.pdf: $PAGES pages, $OVER overfull boxes, $UNDEF undefined references -> $OUT/$job.pdf"
    grep -A1 'Overfull' "$LOG" | head -12
    grep -i 'undefined' "$LOG" | head -6
    if [ "$OVER" -ne 0 ] || [ "$UNDEF" -ne 0 ]; then FAIL=1; fi
  else
    echo "$job: LaTeX failed:"
    grep -A4 '^!' "$TMP/$job.log" | head -24
    FAIL=1
  fi
done
rm -rf "$TMP"
exit $FAIL
