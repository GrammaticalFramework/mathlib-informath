# The 100 theorems informalized

[index.html](index.html)
([as a web page](https://grammaticalframework.github.io/mathlib-informath/examples/100theorems/))
shows the theorems of [the list of 100 theorems proved in
Lean](https://leanprover-community.github.io/100.html), after Freek Wiedijk's
[Formalizing 100 Theorems](https://www.cs.ru.nl/~freek/100/), in the format of
mathlib-informath's pages: the Lean statement, its translation to Dedukti, and
Informath's reading in English, French, Czech and as a formula, with the proof where
Informath reads it. The titles, the authors and the links to the sources are
those of the Lean list.

* 80 theorems are in Mathlib or in its Archive, and exported from there. Three
  of them (53, 56, 67) need modules newer than the checkout of Mathlib, which
  are copied to `exporter/MathlibNewer`.
* 17 are in the repositories that the list links to. `exporter/external` has
  their statements and the definitions that these use, with the proofs replaced
  by `sorry` and the source of each piece in a line `-- from: ...`: they
  elaborate with the checkout of Mathlib, but the proofs are neither read nor
  checked here. 31 and 36 are in Lean 3 there; their statements were
  translated to Lean 4 by hand.
* 74, induction, is Lean's own.
* 6 (Gödel) and 24 (the continuum hypothesis) are shown in Lean only: they rest
  on formalizations of logic that are not exported here, 24 in Lean 3.

A statement that is the name of a proposition (`FermatLastTheorem`) is read with
the proposition written out: the `#UNFOLD` lines of `100theorems.dkgf`.

## Files

* `100.yaml`: the list, from Mathlib's `docs`; `leanprover.json`: the titles,
  authors and links of the web page, by `scripts/leanprover.py`
* `100theorems.dkgf`: the symbol table, used after mathlib-informath's own
* `exporter/`: the Lean project of the export, with mathlib-informath's `Export.lean`
* `scripts/listed.py`: the declarations of the list; `scripts/modules.txt`: their modules
* `scripts/extract.py`: makes `exporter/external` from clones of the repositories
* `scripts/read-modules.py`: the readings; `scripts/remarks.py`: the notes on
  single theorems; `scripts/build-page.py`: the page
* `build.sh`: everything; `./build.sh read`: the readings and the page

The readings differ from Informath's output in two ways, both in
`read-modules.py`: a macro that Informath leaves without its last argument gets a
bound variable or a dot; and a comparison left in prefix form is written infix.
Where the second formalization of the four colour theorem applies a region to a
point, Export writes a constant `c__app1`, which `100theorems.dkgf` reads as
"is an element of".

Informath ranks formulas before words. An entry of `100theorems.dkgf` whose
symbolic form is only a name in `\mathrm` (`\mathrm{injective}(f)`) is listed in
a `#VERBAL` line: it is read in words outside formulas and in symbols inside them.
