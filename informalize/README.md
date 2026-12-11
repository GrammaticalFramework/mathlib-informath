# `#informalize`: readings in the editor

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
they are plain text with LaTeX. A theorem is read as its statement only.

A prototype (`../Informalize.lean`). The examples are in `Example.lean`.

## How it works

1. The declaration is taken from Lean's environment, where the editor has already
   elaborated it, and translated to Informath's Dedukti by `Export.lean`'s
   own `exportDecls`, the code of `lake exe export`, for this one declaration. This takes
   milliseconds; nothing is elaborated again.
2. The Dedukti and the `#HIDE` lines of the export are sent with `curl` to a
   running `RunInformath -server`, with this project's symbol tables, as
   `build-index.py` reads them.
3. The LaTeX macros of the tables are asked from the server (`/macros`) and
   expanded, so that the text has `\mathbb{N}`, not `\Natural`.
4. For the constants without entries, the server drafts entries
   (`/draft-entries`), shown in a second message: edit them and put them in a
   file of your own, given by `informalize.entries`.

No Lean source is sent, so the server's checks of Lean source do not apply, and
the declarations of the file being edited work as well as Mathlib's.

## Running it

Start a server with this project's tables in its menu, in Informath's directory:

```
MI=~/claude/mathlib-informath
RunInformath -server -symboltable-menu=share/baseconstants.dkgf,$MI/definitions.dkgf,$MI/mathlib.dkgf,$MI/structures.dkgf
```

Build the library once (`lake build Informalize`), and use `#informalize` in a
file of this project, opened in VS Code from this directory, or run it with
`lake env lean informalize/Example.lean`. The command reads `mapping.tsv`,
`binders.txt` and the tables of this project from `informalize.dir`, by default
the directory where Lean runs; the source of an imported module is found next
to its `.olean`. So another project can use it with `informalize.dir` set to this
directory (tested with a file outside the project and this project's `LEAN_PATH`;
as a Lake dependency, not yet).

Options:

| option | default |
|---|---|
| `informalize.server` | `http://localhost:8080` |
| `informalize.lang` | `Eng` (`Fre`, `Ger`, `Swe`, ...) |
| `informalize.flags` | `-bullet-lists` (any flags of RunInformath) |
| `informalize.entries` | none: a `.dkgf` file of entries of your own, e.g. `informalize/example.dkgf` |
| `informalize.dir` | `.`: the directory of this project (mapping, binders, tables) |

Without a server: `no answer from http://localhost:8080 (curl: 7); is RunInformath -server running?`

## Next steps

- The declaration under the cursor, by a code action or a hover, instead of a command.
- The proof text of a theorem. This needs more than the statement: the proof term or the tactic
  steps (`tactic-units.py` does them for the index), and the statements of the lemmas it uses as a
  base, which the server would have to accept as text, not only from its menu.
- A Lake dependency for other projects (`require` of this package).
