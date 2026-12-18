# `#informalize`: readings in the editor

![#informalize in VS Code: Lean on the left, the readings typeset in the infoview on the right](vsleaninformath.png)

`#informalize c` shows Informath's reading of the declaration `c` in Lean's
infoview, in VS Code or any editor with Lean's language server:

```lean
import Mathlib.Data.Nat.Prime.Basic
import Informalize

#informalize Nat.Prime.eq_one_or_self_of_dvd
-- Nat.Prime.eq_one_or_self_of_dvd. Let $p , m \in \mathbb{N}$ such that $p$ is
-- prime and $m$ divides $p$. Then $m = 1$ or $m = p$.

#informalize Nat.Prime.two_le Nat.Coprime mul_inv_cancel   -- several, in one request
#informalize                                               -- all the declarations of the file so far
```

In the infoview the readings are rendered (Markdown with MathJax, as the
infoview shows them); on the command line, and where widgets are not shown,
they are plain text with LaTeX. A theorem is read as its statement, and with
`set_option informalize.proofs true` its proof as well (see "Proofs" below).

A prototype (`../Informalize.lean`). The examples are in `Example.lean`; to set
it up, see "Getting started from scratch" below.

## Getting started from scratch

You need: git, curl, [elan](https://github.com/leanprover/elan) (Lean's
installer; it fetches the toolchain of `lean-toolchain` by itself), VS Code with
the extension "Lean 4" (leanprover.lean4), and Informath's `RunInformath`, either
as a ready-made binary or built from source with Haskell's `stack` and GF (see
Informath's README).

**1. Three repositories side by side.** This project finds Mathlib in
`../mathlib4` (`lakefile.toml`), so the three go in the same directory:

```
mkdir informalize-work && cd informalize-work
git clone https://github.com/leanprover-community/mathlib4.git
git clone https://github.com/GrammaticalFramework/mathlib-informath.git
git clone https://github.com/GrammaticalFramework/informath.git
```

**2. Mathlib, at the version of this project's Lean** (`lean-toolchain`,
v4.36.0-rc2; tested with Mathlib's master of 16 November 2026, commit
`15cf10d19dfd`), with its compiled files downloaded rather than built (a few
minutes, about 7 GB):

```
cd mathlib4
git checkout 15cf10d19dfd4cdee9602318e271fa3ce99c454d
lake exe cache get
cd ..
```

If you already have a `mathlib4` there, run `git fetch` in it before the
`git checkout`; the checkout leaves it on a detached HEAD (`git checkout master`
to go back). Elan fetches the new Lean toolchain by itself.

**3. Informath.** Either put the ready-made `RunInformath` on your `PATH` and
the `.pgf` files of the grammar package in `informath/share/`, or build it:

```
cd informath
make                   # RunInformath and the grammars (needs GF, the RGL, BNFC, GHC: Informath's README)
make full_grammar      # share/InformathFull.pgf: needed for French, German, ...
stack install          # RunInformath to ~/.local/bin, which should be on your PATH
cd ..
```

**4. This project's library** (seconds: only `Export.lean` and
`Informalize.lean` are compiled, Mathlib is already there):

```
cd mathlib-informath
lake build Informalize
cd ..
```

**5. The server,** in a terminal of its own, which stays open. It must have
this project's symbol tables in its menu:

```
cd informath
export INFORMATH_ROOT=$PWD
MI=$PWD/../mathlib-informath
RunInformath -server -symboltable-menu=share/baseconstants.dkgf,$MI/definitions.dkgf,$MI/mathlib.dkgf,$MI/structures.dkgf
```

It listens on `http://localhost:8080`, which is where `#informalize` looks
(`-port=N` and `set_option informalize.server "http://localhost:N"` to change
it). A server started without the menu above answers, but without Mathlib's
words.

**6. Try it.** On the command line, from `mathlib-informath`:

```
lake env lean informalize/Example.lean
```

prints the readings (about half a minute, most of it loading Mathlib). In VS
Code: File → Open Folder… → `mathlib-informath` (this folder itself, not a
parent: the extension needs its `lakefile.toml`), open
`informalize/Example.lean`, wait until the orange bar at the left is gone, open
the infoview (Cmd+Shift+Enter, or ∀ → "Infoview: Toggle"), and put the cursor
on an `#informalize` line. Then write your own declarations and `#informalize`
in that file or in a new `.lean` file of the folder that has `import
Informalize` after its Mathlib imports.

If the infoview is blank (not even a header with the file and position) or says
"Could not register service worker", it is VS Code's webview cache, not Lean:
quit VS Code (Cmd+Q), remove
`~/Library/Application Support/Code/{Service Worker,Cache,CachedData,GPUCache,Code Cache}`
(on Linux `~/.config/Code/...`), and start it again. After `lake build
Informalize` again (a new version of this project), the infoview says that the
imports are out of date: Cmd+Shift+P → "Lean 4: Server: Restart File".

If VS Code says that elan is outdated, this can be ignored for a first test (elan
3.1.1 installed the toolchain). To update it: `brew upgrade elan-init` if it was
installed with Homebrew, otherwise `elan self update`; then restart VS Code.

**Later on,** only the server (step 5) and VS Code (step 6) are needed. Steps 2
and 4 are to be repeated when `lean-toolchain` or the Mathlib commit above
changes, step 4 also when `Informalize.lean`, `Formalize.lean` or `Export.lean`
does (it builds all three), and then "Restart File" in VS Code. When Informath
changes (`git pull` in `informath`): step 3 (`stack install`) and a restart of
the server (step 5). The proof texts also use Informath's Python scripts
(`scripts/lean/`, `scripts/proof_units.py`), which the server reads from
`INFORMATH_ROOT` at each request, so a pull is enough for them.

## How it works

1. The declaration is taken from Lean's environment, where the editor has already
   elaborated it, and translated to Informath's Dedukti by `Export.lean`'s
   own `exportDecls`, the code of `lake exe export`, for this one declaration. This takes
   milliseconds; nothing is elaborated again (except for the proof texts of tactic
   proofs, see "Proofs").
2. The Dedukti and the `#HIDE` lines of the export are sent with `curl` to a
   running `RunInformath -server`, with this project's symbol tables, as
   `build-index.py` reads them.
3. The LaTeX macros of the tables are asked from the server (`/macros`) and
   expanded, so that the text has `\mathbb{N}`, not `\Natural`.
4. For the constants without entries, the server drafts entries
   (`/draft-entries`), shown as "Try this" suggestions: a click inserts the
   `informal` line before the command, where you edit it (see below).

A definition by cases or by recursion is shown by its equations, which are Lean's own
equation lemmas (`Nat.factorial.eq_1`, ...), sent as rewrite rules of Dedukti:

> Nat.factorial. Let $x \in \mathbb{N}$. Then $x!$ is a natural number. By cases:
> - $0! = 1$.
> - for $n$, $(n + 1)! = (n + 1) \times n!$.

If a case overlaps an earlier one, or the definition is of a proposition, the equations
are stated one by one, with their conditions. A definition whose content
cannot be shown (an inductive type, a term that the export cannot translate) gets a
warning. The implicit arguments in the equations are hidden by `RunInformath` from 14
December 2026 on: an older server shows them. The index of Mathlib (`build-index.py`) does
not have the equations.

No Lean source is sent, so the server's checks of Lean source do not apply, and
the declarations of the file being edited work as well as Mathlib's.

## Proofs: `informalize.proofs`

With `set_option informalize.proofs true`, a theorem is followed by the proof
text of its proof, whether a term or tactics, as on the index pages: numbered lines, indented by
the assumptions open at them, each with the rule or lemma it applies and the
lines it applies it to.

```lean
set_option informalize.proofs true
#informalize lt_of_lt_of_le
-- lt_of_lt_of_le. Let X be a preordered set. Let a, b, c ∈ X such that a < b ≤ c. Then a < c.
-- Proof.
-- 1. Assume that both a < b and b ≤ c.
-- 2. a ≤ b.   [le_of_lt 1]
-- 3. a ≤ c.   [le_trans 2, 1]
--   4. To prove that it is not the case that c ≤ a, assume that c ≤ a.
--   5. b ≤ a.   [le_trans 1, 4]
--   6. We have a contradiction.   [not_le_of_gt 1, 5]
-- 7. It is not the case that c ≤ a.   [ifI 6 (4)]
-- 8. a < c.   [lt_of_le_not_ge 3, 7]
```

A proof term is exported with the statement, and the base of its proof text,
which the server gets in the request (the field `basetext` of `/run`), is
natural deduction (`nd.dk`), the statements of the lemmas that the proof uses
and those of the declarations themselves.

A tactic proof (`by ...`) is not in the environment, only the term it makes, and
the editor does not keep the info trees of earlier commands; so the declaration
is elaborated again, as `lake exe export --tactics` does for a whole module, but
alone: its source file (the file being edited, or that of the imported module,
next to its `.olean`) is parsed up to it, and only the commands that make its
scope are elaborated (`namespace`, `section`, `open`, `variable`, local
notations, ...). The steps, with their goals in Dedukti, go to the server
(format `leantactics`), which makes them proof units as `-from-formalism=lean`
does and puts them into words:

```lean
theorem my_cases (n : ℕ) : n = 0 ∨ 0 < n := by
  rcases n with _ | m
  · left; rfl
  · right
    exact Nat.succ_pos m
#informalize my_cases
-- my_cases. Let n ∈ ℕ. Then n = 0 or 0 < n.
-- Proof.
-- 1. We reason by cases:   [rcases n with _ | m]
-- 2. 0 = 0 or 0 < 0.   [left ;; rfl]
--   3. Let m ∈ ℕ.
--   4. m + 1 = 0 or 0 < m + 1.   [right ;; exact Nat.succ_pos m]
```

An unfinished proof shows its steps up to the `sorry`. An additive twin made by
`to_additive` gets the steps of its original, translated.

A proof by pattern matching (`| 0, h => ...`) is elaborated as the tactic proof
it amounts to: `intro` of the arguments that the patterns match, `match` on them,
and in each case `exact t`, the tactics of `by ...`, or `calc`:

```lean
#informalize Nat.Prime.two_le
-- Nat.Prime.two_le. Let p be a prime natural number. Then 2 ≤ p.
-- Proof.
-- 1. Let p ∈ ℕ. Assume that p is prime (h).   [intro p h]
-- 2. We reason by cases:   [match p, h with]
--   3. Assume that 0 is prime (h).
--   4. By (h), 2 ≤ 0.   [exact (not_prime_zero h).elim]
--   5. Assume that 1 is prime (h).
--   6. By (h), 2 ≤ 1.   [exact (not_prime_one h).elim]
-- 7. 2 ≤ n' + 2.   [exact le_add_left 2 _]
```

A recursive call is to the theorem itself, as a lemma. The ones with
`termination_by`, `decreasing_by` or `where` get the note "no proof text".
A theorem of Mathlib takes 1-3 seconds. The server must be RunInformath of
17 December 2026 or later (`-proof-text -json`, `basetext` and `leantactics`),
with Informath's scripts of 18 December or later in its `INFORMATH_ROOT` (two
unnamed variables of one case, `| _ + 1, _ + 1`, as n' and n'', not both n').
For debugging, the environment variable `INFORMALIZE_STEPS=<file>` (of the
editor or of `lake env lean`) makes the request of the tactic steps be written to
that file.

## Entries in Lean: `informal`

A constant of your own gets its words by an entry, given in Lean as a line of a
`.dkgf` table, but with Lean's name of the constant:

```lean
def IsSquare' (n : ℕ) : Prop := ∃ m, m * m = n
informal IsSquare' : "#1 is a square"

def addTo {α : Type} [Add α] (a b : α) : α := a + b
informal addTo : "the sum of #1 and #2" | $#1 \oplus #2$

theorem four_isSquare : IsSquare' 4 := ⟨2, rfl⟩
#informalize four_isSquare    -- four_isSquare. $4$ is a square.
```

- After `informal c :`, the rest of the line is the entry as it is in a `.dkgf`:
  verbal forms in quotes, notations without, separated by `|`, backslashes
  single.
- The name is Lean's, resolved as in any command (`open`, namespaces); its
  Dedukti name (`Nat__Prime`) is made as the export makes it. This is the one
  difference from a `.dkgf` line, and the reason for the command: Lean finds
  the constant and its arguments.
- `#1`, `#2`, ... are the shown arguments, the implicit ones and the instances
  being hidden, as in the `.dkgf` tables. They are checked: `informal addTo :
  "the sum of #1 and #3"` is an error, "addTo has 2 shown arguments ... so there
  is no #3".
- If `informalize.check` (the default), the server's `/check-entries` parses the
  entry with the grammar, and an entry that does not parse is an error at it.
  Without a server, the entry is kept with a warning.
- The entries are kept in the environment, as docstrings are: the files that
  import a module have its entries, and `#informalize` sends them all.
- The drafts of `#informalize` are such lines: "Try this" ([apply] in the
  infoview) puts them before the command (and before its `set_option ... in`),
  one or all of them; a draft that the grammar cannot parse is marked, and is an
  error until edited.
- `informal` is a keyword in the files that import `Informalize`.

`informalize.entries`, a `.dkgf` file of entries, still works as well.

## From text to Lean: `#formalize`

`#formalize "text"` goes the other way: the server parses the text, and the Lean
statements that it means are offered as "Try this" suggestions, which replace the
command, the text kept as a docstring:

```lean
import Mathlib.Data.Nat.Prime.Basic
import Formalize      -- (Formalize imports Informalize)

#formalize r"Let $p, m \in \mathbb{N}$ such that $p$ is prime and $m$ divides $p$. Then $m = 1$ or $m = p$."
-- 2 Lean statements (ambiguous: choose one) from the 36 readings of the text:
--   theorem eq_one_or_eq_of_prime_of_dvd (p m : ℕ) (h₁ : Nat.Prime p) (h₂ : m ∣ p) : m = 1 ∨ m = p := by sorry
--   theorem eq_one_or_eq_of_prime_of_dvd (p m : ℕ) (h₁ : Prime p) (h₂ : m ∣ p) : m = 1 ∨ m = p := by sorry
```

- A raw string, `r"..."`, keeps LaTeX's backslashes single. The text can be on several
  lines; it is sent as one.
- `#formalize name "text"` names the theorem or definition. Without a name, a theorem
  gets the label of the text if it has one, else a name made from its statement as
  Mathlib's names are (conclusion first, then `_of_` and each hypothesis; operations
  and relations by their names, predicates in lower camel case, variables left out):
  `eq_one_or_eq_of_prime_of_dvd`, `inter_subset`, `isSquare'_pow_two_of_isSquare'`,
  and `a + b = b + a` is `add_comm`. A name that is taken gets primes; if the constant
  that has it states something that the statement is an instance of (by unification),
  this is said, as the theorem may be there already (`add_comm`).
  `set_option informalize.names false` gives `unnamed` instead.
  A definition is named by what it defines.
- The parse starts from judgements (Jmt): a theorem ("Let ... Then ..."), a definition
  ("We say that $n$ is even if ..."). Parts of statements (Prop, Exp, Kind) are a later
  step.

How it works (`../Formalize.lean`):

1. The text is sent to `/run` with `-to-formalism=dedukti`, with the tables and the
   `informal` entries of the environment (so the constants of one's own are parsed
   too). The LaTeX of the tables' macros is first contracted to them (`\mathbb{N}` to
   `\Natural`), as `#informalize` expands them.
2. Each Dedukti reading is translated to Lean source: Informath's base constants by
   the templates of `formalize.tsv` (`plus` is `#1 + #2`; tab-separated alternatives,
   `finite` is `Set.Finite #1` or `Finite #1`), then by `mapping.tsv` read backwards
   (`prime` is `Nat.Prime`), and the export's names (`Nat__Prime`) by unmangling.
   A structure (`G : Elem Group__structure`, "let G be a group") is `(G : Type)
   [Group G]`, "a set" is `Set α` (or a type), `∀`/`∃` over `suchthat` have the
   condition as a hypothesis or conjunct.
3. Each translation is **elaborated** in the context of the command. This is the
   disambiguation: the readings that are ill-typed (`Ideal.IsPrime p` for `p : ℕ`) or
   use constants that are not imported are dropped, and those that elaborate to the same
   statement are kept once. The rest is printed by Lean, with the implicit arguments,
   instances and coercions that the elaborator found.
4. The consistent readings come first: fewer distinct constants (the same word read
   as the same constant), then more constants of the file itself.

The readings that Lean does not accept are listed in the infoview, grouped by the
reason, as a guide to what is missing: a template, an `informal` entry, an import, or
the grammar.

## Options, and other projects

The command reads `mapping.tsv`, `binders.txt` and the tables of this project
from `informalize.dir`, by default the directory where Lean runs; the source of
an imported module is found next to its `.olean`. So another project can use it
with `informalize.dir` set to this directory (tested with a file outside the
project and this project's `LEAN_PATH`; as a Lake dependency, not yet).

Options:

| option | default |
|---|---|
| `informalize.server` | `http://localhost:8080` |
| `informalize.lang` | `Eng` (`Fre`, `Ger`, `Swe`, ...) |
| `informalize.flags` | `-bullet-lists` (any flags of RunInformath) |
| `informalize.entries` | none: a `.dkgf` file of entries of your own (`informal` does this in Lean) |
| `informalize.check` | `true`: `informal` asks the server whether the grammar parses the entry |
| `informalize.dir` | `.`: the directory of this project (mapping, binders, tables, formalize.tsv) |
| `informalize.names` | `true`: `#formalize` names a theorem by its statement (else `unnamed`) |
| `informalize.proofs` | `false`: the proof texts of the theorems (terms and tactics) |

Without a server: `no answer from http://localhost:8080 (curl: 7); is RunInformath -server running?`

In VS Code (tested): the infoview shows the readings with the formulas typeset
by MathJax and the Lean names in bold; the hover over the command shows the
plain text with the LaTeX as it is.

## Next steps

- The declaration under the cursor, by a code action or a hover, instead of a command.
- `#formalize` of parts of statements: a proposition, a term or a type, as a term
  elaborated in the local context, against the expected type.
- A Lake dependency for other projects (`require` of this package).
