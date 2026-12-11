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
import ProofWidgets.Component.Basic
import ProofWidgets.Component.HtmlDisplay

open Lean Elab Command

register_option informalize.server : String := {
  defValue := "http://localhost:8080"
  descr := "the address of the RunInformath server that #informalize asks"
}
register_option informalize.lang : String := {
  defValue := "Eng"
  descr := "the language of #informalize's readings (Eng, Fre, Ger, Swe, ...)"
}
register_option informalize.entries : String := {
  defValue := ""
  descr := "a file of more symbol table entries for #informalize (a .dkgf), e.g. for the constants of this file"
}
register_option informalize.dir : String := {
  defValue := "."
  descr := "the directory of mathlib-informath, whose mapping.tsv, binders.txt and tables #informalize reads"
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
the file being edited, its text; for an imported one, its file, found next to
its .olean. Export.lean uses them to tell
whether a definition is given by a term. -/
def sourceLines (n : Name) : CommandElabM (Name × Array String) := do
  let env ← getEnv
  match env.getModuleIdxFor? n with
  | none => return (env.mainModule, ((← getFileMap).source.splitOn "\n").toArray)
  | some idx =>
    let mod := env.header.moduleNames[idx.toNat]!
    -- next to its .olean: <package>/.lake/build/lib/lean/M.olean has <package>/M.lean
    let olean ← try (some <$> findOLean mod) catch _ => pure none
    let path : System.FilePath := match olean with
      | some o => ((o.toString.replace "/.lake/build/lib/lean/" "/").dropEnd 6).toString ++ ".lean"
      | none => ""
    let src ← if ← path.pathExists then IO.FS.lines path else pure #[]
    return (mod, src)

/-- The Dedukti of the declarations `ns` and the #HIDE lines of their constants,
by `exportDecls`, a call for the declarations of each module. -/
def exportDecls' (ns : Array Name) : CommandElabM (String × String) := do
  let dir : System.FilePath := (informalize.dir.get (← getOptions) : String)
  unless ← tablesRead.get do
    readEntryArities dir
    tablesRead.set true
  let (mapping, keepAll) ← readMapping dir
  let binders ← readBinders dir
  let env ← getEnv
  let mut groups : Array (Name × Array Name) := #[]
  for n in ns do
    let mod := match env.getModuleIdxFor? n with
      | some idx => env.header.moduleNames[idx.toNat]!
      | none => env.mainModule
    groups := match groups.findIdx? (·.1 == mod) with
      | some i => groups.modify i fun (m, xs) => (m, xs.push n)
      | none => groups.push (mod, #[n])
  let mut dk := ""
  let mut hide := ""
  for (mod, names) in groups do
    let (_, src) ← sourceLines names[0]!
    let tmp := (← IO.getEnv "TMPDIR").getD "/tmp"
    let dir : System.FilePath := tmp ++ s!"/informalize-{← IO.monoNanosNow}"
    -- (exportDecls prints a line of statistics: kept out of the infoview)
    let (_, ()) ← IO.FS.withIsolatedStreams (isolateStderr := false) <|
      exportDecls env mapping keepAll binders mod names src dir.toString
    dk := dk ++ (← IO.FS.readFile (dir / s!"{mod}.dk")) ++ "\n"
    hide := hide ++ (← IO.FS.readFile (dir / s!"{mod}-hide.dkgf")) ++ "\n"
    IO.FS.removeDirAll dir
  return (dk, hide)

/-- The theorems of the export without their proofs, whose readings are not wanted
here: `def c : T :=\n  proof.` becomes `c : T.` (Export.lean writes a definiens
only where the source gives a term). -/
def statementsOnly (env : Environment) (dk : String) : String :=
  "\n\n".intercalate <| (dk.splitOn "\n\n").map fun block =>
    match block.splitOn "\ndef " with
    | [head, rest] =>
      let lean := ((head.splitOn "//LEAN:").getD 1 "").splitOn " ;)" |>.headD ""
      if (env.find? (String.toName (strip lean))).any (· matches .thmInfo _) then
        match rest.splitOn " :=\n" with
        | stmt :: _ :: _ => head ++ "\n" ++ stmt ++ "."
        | _ => block
      else block
    | _ => block

/-- The entries of the file of `informalize.entries`, if any. -/
def userEntries (opts : Options) : IO String := do
  let f := informalize.entries.get opts
  if f.isEmpty then return ""
  let path : System.FilePath := f
  if ← path.pathExists then return (← IO.FS.readFile path) ++ "\n"
  throw <| IO.userError s!"informalize.entries: no file {f}"

/-- Drafts of entries for the constants of `dk` without one, by the server's /draft-entries. -/
def drafts (dk entries : String) (opts : Options) : IO String := do
  let tmp := (← IO.getEnv "TMPDIR").getD "/tmp"
  let base : System.FilePath := tmp ++ s!"/informalize-{← IO.monoNanosNow}"
  IO.FS.writeFile (base.addExtension "dk") dk
  IO.FS.writeFile (base.addExtension "dkgf") entries
  let out ← IO.Process.output {
    cmd := "curl"
    args := #["-s", "--max-time", "60", s!"{informalize.server.get opts}/draft-entries",
              "--data-urlencode", "format=dk",
              "--data-urlencode", s!"symboltables={",".intercalate tables}",
              "--data-urlencode", s!"input@{base.addExtension "dk"}",
              "--data-urlencode", s!"entries@{base.addExtension "dkgf"}"] }
  IO.FS.removeFile (base.addExtension "dk")
  IO.FS.removeFile (base.addExtension "dkgf")
  match Json.parse out.stdout with
  | .ok j => return ((j.getObjValAs? String "entries").toOption.getD "")
  | .error _ => return ""

/-- The answer of the server to a request of /run. -/
def ask (dk hide : String) (opts : Options) : IO String := do
  let tmp := (← IO.getEnv "TMPDIR").getD "/tmp"
  let base : System.FilePath := tmp ++ s!"/informalize-{← IO.monoNanosNow}"
  IO.FS.writeFile (base.addExtension "dk") dk
  IO.FS.writeFile (base.addExtension "dkgf") hide
  let flags := s!"-json -no-back-to-dedukti {informalize.flags.get opts} -to-lang={informalize.lang.get opts}"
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


/-- The readings of a -json answer: Dedukti name and reading (without its label). -/
def readings (lang body : String) : List (String × String) :=
  (body.splitOn "\n").filterMap fun l =>
    match Json.parse l with
    | .ok j => do
      let orig ← (j.getObjValAs? String "originalDedukti").toOption
      let ws := (orig.splitOn " ").filter (· != "")
      let name ← if ws.head? == some "def" then ws[1]? else ws.head?
      let first ← ((j.getObjValD "nlgResults").getObjValD ("Informath" ++ lang) |>.getArrVal? 0).toOption
      let lin : String ← (first.getObjValAs? String "lin").toOption
      -- the label: the first word, up to ". "
      let lin := match lin.splitOn ". " with
        | first :: rest@(_ :: _) => if first.any (· == ' ') then lin else ". ".intercalate rest
        | _ => lin
      return (name, lin)
    | .error _ => none

/-- A bullet list of LaTeX (-bullet-lists) as a Markdown list. -/
def markdownLists (s : String) : String :=
  s.replace "\\begin{itemize}" "\n" |>.replace "\\item " "\n- " |>.replace "\\end{itemize}" "\n\n"

end Informalize

open ProofWidgets in
/-- `#informalize c₁ c₂ ...`: the readings of the declarations by a RunInformath
server; `#informalize` alone: of all the declarations of the file before it. -/
elab "#informalize" ids:(ppSpace ident)* : command => do
  let env ← getEnv
  let names ← if ids.isEmpty then
      -- the declarations of this file so far (Export.lean's `wanted` and
      -- `exportDecls` leave out what Lean generates)
      pure (env.constants.map₂.foldl (fun acc n _ => acc.push n) #[])
    else ids.mapM fun id => liftCoreM <| realizeGlobalConstNoOverloadWithInfo id
  if names.isEmpty then
    throwError "no declarations to informalize"
  let (dk, hide) ← Informalize.exportDecls' names
  if (dk.splitOn "NOT EXPORTED").length > 1 then
    logWarning m!"some declarations could not be exported to Dedukti:\n{dk}"
  let dk := Informalize.statementsOnly env dk
  let opts ← getOptions
  let hide := hide ++ (← Informalize.userEntries opts)
  let body ← Informalize.ask dk hide opts
  let ms ← Informalize.macros hide opts
  let rs := Informalize.readings (informalize.lang.get opts) body
  let lean : Std.HashMap String Name := names.foldl (fun m n => m.insert (mangle n) n) {}
  -- in the order of the answer, which is that of the source; Lean's names as labels
  let items := rs.map fun (d, r) =>
    let label := (lean.get? d).map toString |>.getD d
    (label, Informalize.expand ms 5 r)
  if items.isEmpty then
    throwError "no readings in the answer:\n{body}"
  let text := "\n".intercalate (items.map fun (l, r) => s!"{l}. {r}")
  let md := "\n\n".intercalate (items.map fun (l, r) => s!"**`{l}`**. {Informalize.markdownLists r}")
  let html := Html.ofComponent MarkdownDisplay { contents := md } #[]
  logInfo (← liftCoreM <| MessageData.ofHtml html text)
  -- the constants of the declarations without entries: drafts, for the file of informalize.entries
  let ds ← Informalize.drafts dk hide opts
  let lines := (ds.splitOn "\n").filter fun l => !(strip l).isEmpty
  if !lines.isEmpty then
    logInfo m!"Constants without entries: drafts to edit and put in the file of informalize.entries \
      (the # lines are the types, and drafts that the grammar cannot parse):\n{"\n".intercalate lines}"
