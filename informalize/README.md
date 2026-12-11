# `#informalize`: readings in the editor

`#informalize c` shows Informath's reading of the declaration `c` in Lean's
infoview, in VS Code or any editor with Lean's language server:

```lean
import Mathlib.Data.Nat.Prime.Basic
import Informalize

#informalize Nat.Prime.eq_one_or_self_of_dvd
-- Nat__Prime__eq_one_or_self_of_dvd. Let $p , m \in \mathbb{N}$ such that $p$ is
-- prime and $m$ divides $p$. Then $m = 1$ or $m = p$.
```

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
`binders.txt` and the tables from the directory where Lean runs, as
`lake exe export` does.

Options:

| option | default |
|---|---|
| `informalize.server` | `http://localhost:8080` |
| `informalize.lang` | `Eng` (`Fre`, `Ger`, `Swe`, ...) |
| `informalize.flags` | `-bullet-lists` (any flags of RunInformath) |

Without a server: `no answer from http://localhost:8080 (curl: 7); is RunInformath -server running?`

## Next steps

- A widget in the infoview with the formulas rendered (KaTeX), as the server's page shows them.
- The declaration under the cursor, by a code action or a hover, instead of a command.
- The proof text (`-proof-text-with-statements`) of a theorem.
- A Lake dependency for other projects, with the tables found from the package's own directory.
