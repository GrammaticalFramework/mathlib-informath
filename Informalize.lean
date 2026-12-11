/-
`#informalize c` shows the reading of the declaration `c` in the infoview,
made by a running RunInformath server (Informath's `RunInformath -server`):

    #informalize Nat.Prime.two_le
    -- Nat__Prime__two_le. Let p be a prime natural number. Then 2 ≤ p.

The declaration is taken from Lean's environment, where the editor has already
elaborated it, and exported to Informath's Dedukti by Export.lean's own code
(`exportDecls`), as `lake exe export` does for a whole module; the Dedukti is
sent to the server with the symbol tables of this project and the #HIDE lines
of the export, as build-index.py reads them. Nothing of the source is sent, so
the server's checks of Lean source do not apply.

The server must have this project's tables in its menu, e.g. from Informath:

    RunInformath -server -symboltable-menu=share/baseconstants.dkgf,\
      $MI/definitions.dkgf,$MI/mathlib.dkgf,$MI/structures.dkgf

Options: `informalize.server` (default http://localhost:8080), `informalize.lang`
(Eng, Fre, ..., default Eng), `informalize.flags` (more flags of RunInformath,
default -bullet-lists). Like `lake exe export`, the command reads mapping.tsv,
binders.txt and the tables from the directory where Lean runs: this project's.

A prototype: plain text, no rendered formulas yet.
-/
import Export

open Lean Elab Command

register_option informalize.server : String := {
  defValue := "http://localhost:8080"
  descr := "the address of the RunInformath server that #informalize asks"
}
register_option informalize.lang : String := {
  defValue := "Eng"
  descr := "the language of #informalize's readings (Eng, Fre, Ger, Swe, ...)"
}
register_option informalize.flags : String := {
  defValue := "-bullet-lists"
  descr := "more flags of RunInformath for #informalize, separated by spaces"
}

namespace Informalize

/-- The tables of the project, as the server's menu names them (their file names). -/
def tables : List String := ["baseconstants.dkgf", "definitions.dkgf", "mathlib.dkgf", "structures.dkgf"]

initialize tablesRead : IO.Ref Bool ← IO.mkRef false

/-- The lines of the source of the module that has `n`: for the declarations of
the file being edited, its text; for an imported one, its file in ../mathlib4
(or $MATHLIB), as `lake exe export` finds it. Export.lean uses them to tell
whether a definition is given by a term. -/
def sourceLines (n : Name) : CommandElabM (Name × Array String) := do
  let env ← getEnv
  match env.getModuleIdxFor? n with
  | none => return (env.mainModule, ((← getFileMap).source.splitOn "\n").toArray)
  | some idx =>
    let mod := env.header.moduleNames[idx.toNat]!
    let mathlib := (← IO.getEnv "MATHLIB").getD "../mathlib4"
    let path : System.FilePath := mathlib ++ "/" ++ (mod.toString.replace "." "/") ++ ".lean"
    let src ← if ← path.pathExists then IO.FS.lines path else pure #[]
    return (mod, src)

/-- The Dedukti of `n` and the #HIDE lines of its constants, by `exportDecls`. -/
def exportDecl (n : Name) : CommandElabM (String × String) := do
  unless ← tablesRead.get do
    readEntryArities
    tablesRead.set true
  let (mapping, keepAll) ← readMapping
  let binders ← readBinders
  let (mod, src) ← sourceLines n
  let tmp := (← IO.getEnv "TMPDIR").getD "/tmp"
  let dir : System.FilePath := tmp ++ s!"/informalize-{← IO.monoNanosNow}"
  -- (exportDecls prints a line of statistics: kept out of the infoview)
  let (_, ()) ← IO.FS.withIsolatedStreams (isolateStderr := false) <|
    exportDecls (← getEnv) mapping keepAll binders mod #[n] src dir.toString
  let dk ← IO.FS.readFile (dir / s!"{mod}.dk")
  let hide ← IO.FS.readFile (dir / s!"{mod}-hide.dkgf")
  IO.FS.removeDirAll dir
  return (dk, hide)

/-- The answer of the server to a request of /run. -/
def ask (dk hide : String) (opts : Options) : IO String := do
  let tmp := (← IO.getEnv "TMPDIR").getD "/tmp"
  let base : System.FilePath := tmp ++ s!"/informalize-{← IO.monoNanosNow}"
  IO.FS.writeFile (base.addExtension "dk") dk
  IO.FS.writeFile (base.addExtension "dkgf") hide
  let flags := s!"{informalize.flags.get opts} -to-lang={informalize.lang.get opts}"
  let out ← IO.Process.output {
    cmd := "curl"
    args := #["-s", "--max-time", "60", "-w", "\n%{http_code}",
              s!"{informalize.server.get opts}/run",
              "--data-urlencode", "format=dk",
              "--data-urlencode", s!"args={strip flags}",
              "--data-urlencode", s!"symboltables={",".intercalate tables}",
              "--data-urlencode", s!"input@{base.addExtension "dk"}",
              "--data-urlencode", s!"entries@{base.addExtension "dkgf"}"] }
  IO.FS.removeFile (base.addExtension "dk")
  IO.FS.removeFile (base.addExtension "dkgf")
  if out.exitCode != 0 then
    throw <| IO.userError s!"no answer from {informalize.server.get opts} (curl: {out.exitCode}); is RunInformath -server running?"
  -- the body, and the status code on the last line
  let lines := out.stdout.splitOn "\n"
  let code := strip lines.getLast!
  let body := "\n".intercalate lines.dropLast
  if code != "200" then
    throw <| IO.userError s!"the server answered {code}:\n{body}"
  return strip body

/-- The LaTeX macros of the tables and the #HIDE lines' entries, from the server's /macros. -/
def macros (hide : String) (opts : Options) : IO (List (String × String)) := do
  let tmp := (← IO.getEnv "TMPDIR").getD "/tmp"
  let file : System.FilePath := tmp ++ s!"/informalize-{← IO.monoNanosNow}.dkgf"
  IO.FS.writeFile file hide
  let out ← IO.Process.output {
    cmd := "curl"
    args := #["-s", "--max-time", "60", s!"{informalize.server.get opts}/macros",
              "--data-urlencode", s!"symboltables={",".intercalate tables}",
              "--data-urlencode", s!"entries@{file}"] }
  IO.FS.removeFile file
  match Json.parse out.stdout with
  | .ok (.obj kvs) => return kvs.toList.filterMap fun (k, v) => v.getStr?.toOption.map (k, ·)
  | _ => return []

/-- The number of arguments of a macro: its highest #k. -/
def arity (body : String) : Nat :=
  (body.splitOn "#").drop 1 |>.foldl (fun m part =>
    match part.toList.head? with
    | some c => if c.isDigit then max m (c.toNat - '0'.toNat) else m
    | none => m) 0

/-- A braced group at the start of `cs` (after spaces), or else one character:
the argument and the rest. -/
def argument (cs : List Char) : List Char × List Char :=
  match cs.dropWhile (· == ' ') with
  | '{' :: rest =>
    let rec go (depth : Nat) (acc : List Char) : List Char → List Char × List Char
      | [] => (acc.reverse, [])
      | '}' :: r => if depth == 0 then (acc.reverse, r) else go (depth - 1) ('}' :: acc) r
      | '{' :: r => go (depth + 1) ('{' :: acc) r
      | c :: r => go depth (c :: acc) r
    go 0 [] rest
  | c :: rest => ([c], rest)
  | [] => ([], [])

/-- The macros of `ms` expanded in a reading (those of their bodies too, to a depth of 5). -/
partial def expand (ms : List (String × String)) (fuel : Nat) (s : String) : String :=
  if fuel == 0 then s else
  let rec go : List Char → List Char → List Char
    | acc, '\\' :: rest =>
      let name := rest.takeWhile Char.isAlpha
      match ms.lookup ("\\" ++ String.ofList name) with
      | some body =>
        let rec args : Nat → List Char → List (List Char) → List (List Char) × List Char
          | 0, r, as => (as.reverse, r)
          | k + 1, r, as => let (a, r') := argument r; args k r' (a :: as)
        let (as, rest') := args (arity body) (rest.drop name.length) []
        let filled := (List.range as.length).foldl (fun b i =>
          b.replace s!"#{i + 1}" (String.ofList as[i]!)) body
        go ((expand ms (fuel - 1) filled).toList.reverse ++ acc) rest'
      | none => go (name.reverse ++ '\\' :: acc) (rest.drop name.length)
    | acc, c :: rest => go (c :: acc) rest
    | acc, [] => acc.reverse
  String.ofList (go [] s.toList)

end Informalize

/-- `#informalize c`: the reading of the declaration `c` by a RunInformath server. -/
elab "#informalize " id:ident : command => do
  let n ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  let (dk, hide) ← Informalize.exportDecl n
  if (dk.splitOn "NOT EXPORTED").length > 1 then
    throwError "{n} could not be exported to Dedukti:\n{dk}"
  let reading ← Informalize.ask dk hide (← getOptions)
  let ms ← Informalize.macros hide (← getOptions)
  logInfo m!"{Informalize.expand ms 5 reading}"
