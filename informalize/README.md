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
   (`/draft-entries`), shown as "Try this" suggestions: a click inserts the
   `informal` line before the command, where you edit it (see below).

No Lean source is sent, so the server's checks of Lean source do not apply, and
the declarations of the file being edited work as well as Mathlib's.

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
| `informalize.entries` | none: a `.dkgf` file of entries of your own (`informal` does this in Lean) |
| `informalize.check` | `true`: `informal` asks the server whether the grammar parses the entry |
| `informalize.dir` | `.`: the directory of this project (mapping, binders, tables) |

Without a server: `no answer from http://localhost:8080 (curl: 7); is RunInformath -server running?`

In VS Code (tested): the infoview (Cmd+Shift+Enter) shows the readings with
the formulas typeset by MathJax and the Lean names in bold, when the cursor is
on an `#informalize` line; the hover over the command shows the plain text with
the LaTeX as it is. If the infoview is blank (not even a header with the file
and position) or says "Could not register service worker", it is VS Code's
webview cache, not Lean: quit VS Code (Cmd+Q), remove
`~/Library/Application Support/Code/{Service Worker,Cache,CachedData,GPUCache,Code Cache}`,
and start it again.

## Next steps

- The declaration under the cursor, by a code action or a hover, instead of a command.
- The proof text of a theorem. This needs more than the statement: the proof term or the tactic
  steps (`tactic-units.py` does them for the index), and the statements of the lemmas it uses as a
  base, which the server would have to accept as text, not only from its menu.
- A Lake dependency for other projects (`require` of this package).
