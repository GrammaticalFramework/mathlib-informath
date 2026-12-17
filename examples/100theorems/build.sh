#!/bin/sh
# Informalize the theorems of the list of 100 (100.yaml): export (Lean),
# readings (Informath), page.  Needs ../../../mathlib4 ($MATHLIB) with the
# compiled files of Mathlib and of Archive/Wiedijk100Theorems
# (lake exe cache get), and Informath in $INFORMATH_ROOT (env.sh).
#   ./build.sh         everything
#   ./build.sh read    readings and page from the last export
set -e
cd "$(dirname "$0")"
. ./env.sh
python3 scripts/listed.py                 # work/decls.txt
if [ "$1" != read ]; then
  # exporter/external: the statements of the linked repositories.  They are
  # kept in the repository; scripts/extract.py <clones> makes them again.
  cd exporter
  lake build export MathlibNewer.Basic
  MODS=$(grep -v MathlibNewer ../scripts/modules.txt)
  lake exe export $MODS
  for m in $MODS; do lake exe export --tactics $m; done
  # Mathlib's newer modules: their sources are here
  MATHLIB="$PWD" lake exe export MathlibNewer.Basic
  MATHLIB="$PWD" lake exe export --tactics MathlibNewer.Basic
  for f in external/*.lean; do
    b=$(basename "$f" .lean)
    # scripts/<Thm>.decls: the declarations wanted, when not all
    if [ -f "../scripts/$b.decls" ]; then export ONLY_DECLS="$HUNDRED/scripts/$b.decls"; else unset ONLY_DECLS; fi
    lake exe export --file "$f" out
    rm -f "out/$b-tactics.json"           # the proofs are not here
  done
  cd ..
fi
python3 scripts/read-modules.py --proofs work/index.json $(cat scripts/modules.txt) \
  $(ls exporter/external | sed 's/\.lean$//')
python3 scripts/build-page.py
