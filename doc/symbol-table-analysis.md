# The Mathlib symbol tables: how good they are and what can be improved

*15 December 2026. Mathlib at 15cf10d19d; Informath at c7c5d43.*

This note measures the symbol tables (`definitions.dkgf`, `mathlib.dkgf`,
`structures.dkgf`) as a basis for three tasks: improving them, porting them to
more languages, and showing them in a synoptic view that the community can
edit.

## 1. Weighting by use: `out/counts.tsv`

`scripts/Counts.lean` (`lake env lean --run scripts/Counts.lean > out/counts.tsv`,
about 1.5 minutes) counts, for every constant, the number of Mathlib
declarations whose **statement** uses it and the number whose **value**
(definiens or proof) uses it. Instances and internal declarations are skipped.
It finds 395,071 constants with at least one use. The numbers below use
statement counts, because statements are what the readings show.

## 2. Coverage

Mathlib has 50,953 definitions outside its tactic and meta modules. 131 of them
are parent projections (`toX` fields), which are left out below.

| entry comes from | all | used in ≥ 10 statements | used in ≥ 100 | share of statement uses |
|---|---:|---:|---:|---:|
| no entry | 24,078 | 5,085 | 662 | 16.7 % |
| `definitions.dkgf`, made from the **name** | 22,168 | 7,294 | 1,368 | **50.7 %** |
| `definitions.dkgf`, made from the docstring | 3,443 | 1,296 | 203 | 7.4 % |
| `definitions.dkgf`, lexicon repair | 884 | 303 | 43 | 0.8 % |
| `mathlib.dkgf` (written by hand) | 196 | 189 | 152 | 12.2 % |
| `structures.dkgf` | 21 | 20 | 20 | 7.6 % |
| `mapping.tsv` (Informath's base) | 6 | 6 | 6 | 3.8 % |

**Half of all uses of Mathlib constants in statements are read with an entry
made from the constant's name.** The hand-written entries cover the 150 or so
most central notions well, but the next tier down mostly does not have them.
For example, of the 120 most used definitions, about 60 have name-made entries.

Constants from outside Mathlib (Init, Std, Batteries): 1,091 are used in
statements, and 495 of them in at least 10. Export.lean and `mapping.tsv` handle
the big ones (Eq, OfNat, Exists, HAdd, LE, ...). Some frequent ones have no
entry: `List` (6,234 statements), `DecidableEq` (14,094; usually hidden), `Bool`, `Sum`,
`Sigma`, `id`, `HEq`.

Frequent Mathlib definitions with **no entry** include `Opposite.op` (5,776),
`IsScalarTower` (5,305), `WithTop` (4,813), `InnerProductSpace` (4,317),
`FunLike` (4,184), `CategoryTheory.Discrete` (3,518), `ChartedSpace` (3,348)
and `SMulCommClass` (2,919).

## 3. Quality of the generated entries

All 27,031 entries parse, so none fails outright. The problems are in what they
say:

| problem | entries | examples |
|---|---:|---|
| two arguments as "of #i and #j" | 11,541 | `LinearMap` "linear map of #2 and #3"; `CategoryTheory.Functor` "functor of #1 and #2"; `Quiver.Hom` "homomorphism of #1 and #2" |
| … where both arguments are types, so "from #i to #j" would be right | 1,388 | `Functor` (28,861 uses), `LinearMap`, `ContinuousLinearMap`, `Matrix`, `LinearEquiv`, `AlgHom`, `ContinuousMap`, `TensorProduct` |
| compounds of 3 or more nouns made from the name | 2,897 | `Action.diagonalSuccIsoTensorDiagonal` "the diagonal successor isomorphism tensor diagonal of #1 and #2" |
| the same noun twice | 567 | "the quotient to quotient lift of #1" |
| an adjective parsed as a noun ("is a X") | about 100 | `IsLeftRegular` "#1 is a left regular", `IsAddTorsionFree`, `IsHomotopyInvariant` "is a homotopy invariant" |
| no argument shown for a function | 145 | `BoxIntegral.Box.Icc` "the closed interval" |
| plainly wrong meaning | (sampled) | `TopCat` "topological category", `ENat` "natural number", `TopologicalSpace.Opens` "open of #1", `TopCat.ofHom` "the topological category of #1", `ModelWithCorners` "model with corner" |
| `DFunLike.coe` (58,296 uses) | 1 | "the coercion of #1 and #2" where the reading should be $f(x)$ |

**A sample of 40 random name-made entries** (each used in at least 10
statements) has about 15 acceptable ones and 25 that are poor or wrong. The
same holds roughly among the top 120.

The source strings also contain surface errors such as "#1 is a additive
monoid". They are harmless, because GF generates "an", but they look wrong to
a human editor.

**Symbolic forms are almost missing.** In Godement's shared tables, 447 of the 542
functional entries ("the ...") have a `$...$` form. In `definitions.dkgf` only 54
of 23,024 have one, and 20,449 function entries have no symbolic variant at
all. Mathlib's source has about 600 global and scoped notation commands
(`notation`, `infixl`, `notation3`, ...), and about 900 more counting local ones.
The export finds the notation of 115 definitions.

**Docstrings are almost always available.** 21,978 of the 22,271 name-made
entries have a docstring, and so do 1,390 of the 1,398 used in at least 100
statements. The pattern-based extractor of `suggest-entries.py` turned only
3,478 docstrings into entries. Most docstrings state the reading directly
("The type of continuous monoid homomorphisms from `A` to `B`"; "The *measurable
atom* of `x` is ..."). Turning them into entries is a language task, not a
pattern task.

## 4. What Godement's tables do that Mathlib's do not

| feature in godement-index | in Mathlib's tables | use for Mathlib |
|---|---|---|
| a symbolic form on most functional entries (578 of 945 entries) | 305 of 27,031 | formulas are preferred in the readings; `-force-symbolic` needs them |
| verbal synonyms (`"is an element of" \| "belongs to"`), used by the variant generation | 1 | variation in the readings, and matching with textbook phrasing |
| shared tables plus overrides (`dkgf/assemble.py`: a shared `ChapterN.dkgf`, overridden by each formalization's own) | one generated file overridden by one hand-written file | split by Mathlib directory, so that reviews and pull requests are local; see 6 |
| binder macros (`#MACRO \newcommand{\GodSetOf}...`) | 8 (`\FinsetSum`, `\SubtypeSet`, ...) | the big operators, integrals, limits, `⨆`, `⋃`, `∑'` |
| `#IMPLICIT`, `#NEGATION`, `#EXCLUDE` | not used (`#HIDE` and `#COERCION` instead) | `#NEGATION` for `¬ a ≤ b`-style readings is cheap; `#VERBAL` for predicates such as `Continuous` |
| entries checked against a source text (`-godement` variants closest to Godement's sentences) | not done | the docstrings can play this role: choose the variant closest to the docstring |

One more Godement feature matters for the languages.
`godement-index/rocq/dkgf-fre/ChapterN.dkgf` gives, for some constants, a French
phrase in Godement's own words ("#1 est une partie de #2"). Then
`build-symboltables-fre.py` parses each phrase with the French grammar and puts
its GF tree in place of the English primary form. The French readings then use
these trees, and every other constant falls back to linearizing the English
tree. Mathlib could use the same layout:

* per-language override layers, such as `layers/fre.dkgf` and `layers/ger.dkgf`;
* written by contributors in their own language;
* accepted only if they parse and show the same arguments as the English entry.

This fits the synoptic view's language columns.

The other recent developments carry over directly:

* `informal c : ...` lines in Lean, checked by the server's `/check-entries`
  (mathlib-informath 6b71efa). This is a route for community entries *in Lean*.
* Definitions by cases (`IfElseTerm`).
* "f and g are mappings" aggregation.

## 5. Languages

Each entry is parsed with the English grammar and linearized with the other
grammars. A language can render an entry when every function in its tree has a
linearization (`pg -missing` on `InformathFull.pgf`).

| language | entries rendered completely | functions missing that the entries use |
|---|---:|---|
| English | 26,892 of 26,892 (100 %) | 0 |
| French | 26,831 (99.8 %) | 8 words (`split_Adj` ×41, `notation_Noun`, `whole_Adj`, ...) |
| Czech | 26,851 (99.8 %) | 1 word (`split_Adj`) |
| German | 8,815 (32.8 %) | 866 words + 8 syntactic functions |
| Swedish | 4,744 (17.6 %) | 1,022 words + 8 syntactic functions |

The syntactic functions that German and Swedish miss are `DepNoun`,
`Dep2Noun`, `AdjKind`, `NotAdjAdj`, `AdjNoun2Noun2`, `AdjNoun3Noun3`,
`NounPrepsFun3` and `NounPrepsNoun3`. The most frequent missing words are
`homomorphism_Noun` (1,801 entries), `isomorphism_Noun` (Swedish, 1,852),
`composition_Noun`, `lift_Noun`, `left_Adj`, `right_Adj`, `identity_Noun`,
`quotient_Noun`, ...

**German and Swedish also lacked about 150 sentence-level functions**, such as
`AdjPred`, `KindProp`, `DepNoun` and the definition judgements. The cause was
missing modules, not missing work: German and Swedish had no instances of the
functors `GodementSyntax`, `Mizar` and `UtilitiesGodement`, and only partial
`GodementExamples`. **Fixed on 16 December** (informath 887e098), together with
the word order of German "derart, dass". German and Swedish now miss the same
few proof-text and document functions as French. The words remain: about 860
German and about 1,010 Swedish words used by the tables.

Having a word does not make it correct. Many French and Czech words were
written by Claude (marked `---Claude` in the French lexicons; the Czech ones
came in one batch) and have not been reviewed. A review list is cheap to make
from the linearizations of the 1,686 words that the entries use.

## 6. How much can be done, and how

Each line below lists the work, then what it gains, then its size.

1. **Entries from docstrings by a language model, checked by RunInformath.**
   * Gains: the ~1,400 name-made entries used in ≥ 100 statements, then the
     7,300 used in ≥ 10. These cover 51 % of uses.
   * Size: one overnight run for the top 1,400; checking is mechanical
     (`-try-symboltable`, arity against the Lean type, then the
     `-check-nlg-semantics` round trip on a sample).
2. **"from #i to #j" for type arguments.**
   * Gains: 1,388 entries, including Functor, LinearMap and Matrix.
   * Size: a rule in `definition-table.py`.
3. **Notations extracted from Lean** (`notation`, `infix`, `notation3`, scoped
   ones with `activateScoped`).
   * Gains: symbolic forms for several hundred more definitions, and
     binder macros for the big operators.
   * Size: an extension of the export's notation reader, about a day.
4. **Missing entries for the frequent constants without one** (List, WithTop,
   IsScalarTower, InnerProductSpace, Opposite.op, ...).
   * Gains: about 660 used in ≥ 100 statements.
   * Size: the same pipeline as 1.
5. **German and Swedish.**
   * Gains: full table coverage in five languages.
   * Size: first the empty functor lins (an investigation), then about 900
     German and about 1,000 Swedish words. The morphological dictionaries in
     `grammars/morphodict` give the inflection. A day or two with review lists.
6. **Synoptic view.**
   * `counts.tsv` gives the sort order. `definitions.jsonl` gives the Lean
     type and the docstring. The tables give the entries.
   * A mock-up for a constant without an entry is always type-correct if it is
     made from the Lean type: the category from the result type (Prop → a
     predicate, Type/Sort → a kind, otherwise a term), the explicit arguments as
     `#1 … #k`, and the name as `$\operatorname{name}(#1, …)$`.
   * Editing by pull request fits if the generated table is split into files
     by Mathlib directory, with a hand-written layer that overrides it, as in
     `godement-index/dkgf/assemble.py`. A GitHub Action runs RunInformath
     (`-try-symboltable`, plus a check of `#k` against the explicit arity) on
     the changed files.
   * The alternative is `informal c : ...` lines in Lean files, which the
     Lean server already checks.

## 7. The overnight run (15–16 December)

**Targets.** `scripts/layer-targets.py` lists the Mathlib definitions used in at
least 100 statements whose entry was made from the name or missing. There are
2,042, used in 1.32 million statements.

**Method.** 16 agents worked on batches of about 128 constants, grouped by Mathlib
area. Each wrote entries from the docstring and the Lean type, following
`out/layer-work/BRIEF.md`, and `scripts/check-layer.py` checked every entry.

**Outcome.**

| decision | constants |
|---|---:|
| new entry | 1,511 |
| kept, because the current entry is fine | 405 |
| skipped, as technical | 24 |
| failed, because no wording parses | 102 |

The new entries are in `layers/revised.dkgf`, together with 48 rule-based
"from #i to #j" entries (`scripts/from-to-rule.py`). Every one of the 1,559
entries passes the checker. Old and new entries side by side are in
`doc/revised-layer-diff.md`, and the agents' comments are in
`layers/revised-notes.tsv`.

* **Coverage.** The revised entries cover 36.4 % of all uses of constants in
  Mathlib statements. 533 of them are for constants that had no entry.
* **Formulas.** 460 of the new entries have a symbolic form.
* **Corrections.** Many old entries were not just clumsy but wrong:
  * `ENat`, `TopCat`, `SFinite` and `IsPGroup` meant the wrong thing.
  * `ConvexOn`, `IntegrableOn`, `IsLocalization` and `DirectedOn` had their
    arguments swapped.
  * `Real.pi` read "the product".
* **Not yet used.** The layer is not in build-index.py's `TABLES`. To use it,
  put it after `definitions.dkgf` and before `mathlib.dkgf`.

**What the grammar lacks.** The agents recorded 344 wanted words or
constructions (280 distinct) in `layers/wanted-words.tsv`. The systematic gaps,
roughly by impact:

1. **Plurals inside an example.** "category of topological spaces", "set
   of lower bounds" and "sheaf of modules" do not parse unless they are
   lexicalized. All the bundled categories (`TopCat`, `GrpCat`, `ModuleCat`, ...)
   suffer from this.
2. **Hyphenated and compound adjectives:**
   * non-unital, torsion-free, s-finite and σ-finite;
   * second countable, strongly measurable, finitely generated and countably generated;
   * C*-algebra, lax and oplax.
3. **Prepositions:**
   * along, within, away from and with values in;
   * of weight, of arity, of class and of length;
   * through.
4. **Constructions:**
   * the verb "act" (on, faithfully);
   * "has no N";
   * lists of three ("of #1, #2 and #3");
   * kinds with three prepositional arguments;
   * predicates with four places;
   * apposition ("the variable #1", "fiber #1");
   * "#X as a Y";
   * a kind formed from a proposition (`IsInitial` and `IsTerminal` carry data);
   * mass nouns without an article ("has compact support").
5. **Parser differences.** `-parse-example` accepts some examples that symbol
   tables reject, such as quantifiers and "with values in".

Together these account for most of the 102 failures, and for many of the
approximations recorded in the notes.
