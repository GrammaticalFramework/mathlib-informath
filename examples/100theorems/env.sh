# the settings of build.sh (. ./env.sh in this directory)
HUNDRED="$PWD"
export MATHLIB="${MATHLIB:-$HUNDRED/../../../mathlib4}"
export INFORMATH_ROOT="$(cd "$HUNDRED/../../../informath" && pwd)"
export ONLY_DECLS="$HUNDRED/work/decls.txt"
export ENTRY_TABLES="$HUNDRED/../../mathlib.dkgf:$HUNDRED/../../structures.dkgf:$HUNDRED/100theorems.dkgf"
export LANGUAGES=Eng,Fre,Cze
