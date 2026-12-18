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
default -bullet-lists), `informalize.proofs` (the proof texts of the theorems,
by terms and by tactics, default false). Like `lake exe export`, the command reads mapping.tsv,
binders.txt and the tables from the directory where Lean runs: this project's.

Entries for the constants of one's own are given in Lean, by `informal c : "..." | $...$`,
a .dkgf line with Lean's name, kept in the environment (so imports carry them) and
sent with the tables; the drafts of entries for the constants without one are
"Try this" suggestions of such lines. See informalize/README.md.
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
register_option informalize.check : Bool := {
  defValue := true
  descr := "whether `informal` asks the server of informalize.server if the grammar parses the entry"
}
register_option informalize.names : Bool := {
  defValue := true
  descr := "whether #formalize names a theorem without a name by its statement (eq_one_or_eq_of_prime_of_dvd), else unnamed"
}
register_option informalize.proofs : Bool := {
  defValue := false
  descr := "whether #informalize shows the proofs of the theorems (terms and tactics) as proof texts"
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
def sourceLines (n : Name) : CoreM (Name × Array String) := do
  let env ← getEnv
  match env.getModuleIdxFor? n with
  | none => return (env.mainModule, ((← getFileMap).source.splitOn "\n").toArray)
  | some idx =>
    let mod := env.header.moduleNames[idx.toNat]!
    -- from its .olean: <package>/.lake/build/lib/lean/M.olean has <package>/M.lean,
    -- and Lean's own <toolchain>/lib/lean/M.olean has <toolchain>/src/lean/M.lean
    -- (Init, Std, Lean; Lake's are in src/lean/lake)
    let olean ← try (some <$> findOLean mod) catch _ => pure none
    let paths : List System.FilePath := match olean with
      | some o =>
        let file := (o.toString.dropEnd 6).toString ++ ".lean"
        if (file.splitOn "/.lake/build/lib/lean/").length > 1 then
          [file.replace "/.lake/build/lib/lean/" "/"]
        else
          [file.replace "/lib/lean/" "/src/lean/", file.replace "/lib/lean/" "/src/lean/lake/"]
      | none => []
    for path in paths do
      if ← path.pathExists then return (mod, ← IO.FS.lines path)
    return (mod, #[])

/-- The Dedukti of the declarations `ns`, the #HIDE lines of their constants, the
declarations of the other constants that they use (-deps.dk) and the declarations
of <mod>.json (kinds, names, lines), by `exportDecls`, a call for the declarations
of each module. -/
def exportDeclsJson (ns : Array Name) : CoreM (String × String × String × Array Json) := do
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
  let mut deps := ""
  let mut json : Array Json := #[]
  for (mod, names) in groups do
    let (_, src) ← sourceLines names[0]!
    let tmp := (← IO.getEnv "TMPDIR").getD "/tmp"
    let dir : System.FilePath := tmp ++ s!"/informalize-{← IO.monoNanosNow}"
    -- (exportDecls prints a line of statistics: kept out of the infoview)
    let (_, ()) ← IO.FS.withIsolatedStreams (isolateStderr := false) <|
      exportDecls env mapping keepAll binders mod names src dir.toString (withEquations := true)
    dk := dk ++ (← IO.FS.readFile (dir / s!"{mod}.dk")) ++ "\n"
    hide := hide ++ (← IO.FS.readFile (dir / s!"{mod}-hide.dkgf")) ++ "\n"
    deps := deps ++ (← IO.FS.readFile (dir / s!"{mod}-deps.dk")) ++ "\n"
    if let .ok (.arr ds) := Json.parse (← IO.FS.readFile (dir / s!"{mod}.json")) then
      json := json ++ ds
    IO.FS.removeDirAll dir
  return (dk, hide, deps, json)

/-- `exportDeclsJson` without the JSON. -/
def exportDecls' (ns : Array Name) : CoreM (String × String × String) := do
  let (dk, hide, deps, _) ← exportDeclsJson ns
  return (dk, hide, deps)

/-- The theorems of the export without their proofs, whose readings are not wanted
here: `def c : T :=\n  proof.` becomes `c : T.` (Export.lean writes a definiens
only where the source gives a term). -/
def statementsOnly (env : Environment) (dk : String) (only : ConstantInfo → Bool := fun _ => true) : String :=
  "\n\n".intercalate <| (dk.splitOn "\n\n").map fun block =>
    match block.splitOn "\ndef " with
    | [head, rest] =>
      let lean := ((head.splitOn "//LEAN:").getD 1 "").splitOn " ;)" |>.headD ""
      if (env.find? (String.toName (strip lean))).any (fun ci => ci matches .thmInfo _ && only ci) then
        match rest.splitOn " :=\n" with
        | stmt :: _ :: _ => head ++ "\n" ++ stmt ++ "."
        | _ => block
      else block
    | _ => block

/-- The definitions among the declarations of `dk` that are exported without their
definiens and without equations, and the inductive ones, whose constructors are not
shown: their readings do not say what they are. -/
def undefinedOnes (env : Environment) (dk : String) : List Name :=
  (dk.splitOn "(; //LEAN:").drop 1 |>.filterMap fun block =>
    match block.splitOn " ;)\n" with
    | lean :: rest :: _ =>
      let n := String.toName (strip lean)
      if (env.find? n).any (fun ci => ci matches .defnInfo _ || ci matches .inductInfo _) && !isClass env n
          && (env.getProjectionFnInfo? n).isNone && !rest.startsWith "def " && !rest.startsWith "(;"
      then some n else none
    | _ => none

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

/-- The answer of the server to a request of /run: the readings, or with `proofFlags`
the proof texts, whose base gets the Dedukti of `baseText`. -/
def ask (dk hide : String) (opts : Options) (proofFlags : String := "") (baseText : String := "")
    (format : String := "dk") : IO String := do
  let tmp := (← IO.getEnv "TMPDIR").getD "/tmp"
  let base : System.FilePath := tmp ++ s!"/informalize-{← IO.monoNanosNow}"
  IO.FS.writeFile (base.addExtension "dk") dk
  IO.FS.writeFile (base.addExtension "dkgf") hide
  IO.FS.writeFile (base.addExtension "base") baseText
  let flags := s!"-json -no-back-to-dedukti {informalize.flags.get opts} {proofFlags} -to-lang={informalize.lang.get opts}"
  let out ← IO.Process.output {
    cmd := "curl"
    args := #["-s", "--max-time", "60", "-w", "\n%{http_code}",
              s!"{informalize.server.get opts}/run",
              "--data-urlencode", s!"format={format}",
              "--data-urlencode", s!"args={strip flags}",
              "--data-urlencode", s!"symboltables={",".intercalate tables}",
              "--data-urlencode", s!"input@{base.addExtension "dk"}",
              "--data-urlencode", s!"entries@{base.addExtension "dkgf"}",
              "--data-urlencode", s!"basetext@{base.addExtension "base"}"] }
  IO.FS.removeFile (base.addExtension "dk")
  IO.FS.removeFile (base.addExtension "dkgf")
  IO.FS.removeFile (base.addExtension "base")
  if out.exitCode != 0 then
    throw <| IO.userError s!"no answer from {informalize.server.get opts} (curl: {out.exitCode}); is RunInformath -server running?"
  -- the body, and the status code on the last line
  let lines := out.stdout.splitOn "\n"
  let code := strip lines.getLast!
  let body := "\n".intercalate lines.dropLast
  if code == "413" then
    throw <| IO.userError s!"the request is too large for the server (its -max-input, default 1000000 characters)"
  if code != "200" then
    let hint := if (body.splitOn "not in the symbol table menu").length > 1 then
      "\nStart the server with this project's tables in its menu: RunInformath -server \
       -symboltable-menu=share/baseconstants.dkgf,<this project>/definitions.dkgf,\
       <this project>/mathlib.dkgf,<this project>/structures.dkgf (informalize/README.md)" else ""
    throw <| IO.userError s!"the server answered {code}:\n{body}{hint}"
  return strip body

/-! ## Proofs: the proof terms as proof texts (-proof-text)

The base of the proof texts is natural deduction (nd.dk), the statements of the
constants that the proofs use (the deps of the export) and those of the
declarations themselves, the lemmas without their instance hypotheses, as on the
index pages (build-index.py): a lemma is a rule whose premisses -proof-text reads
off its type, and the proofs leave the instances out. -/

/-- The hypotheses `(_ : Proof (...)) -> ` of the declarations left out. -/
def dropInstances (text : String) : String := Id.run do
  let cs := text.toList.toArray
  let pat := "(_ : Proof (".toList.toArray
  let arrow := " -> ".toList.toArray
  let at_ (i : Nat) (p : Array Char) : Bool := (List.range p.size).all fun k => cs[i + k]? == some p[k]!
  let mut out : Array Char := #[]
  let mut i := 0
  while i < cs.size do
    if at_ i pat then
      -- to the parenthesis that closes it
      let mut depth : Int := 0
      let mut j := i
      while j < cs.size do
        if cs[j]! == '(' then depth := depth + 1
        else if cs[j]! == ')' then depth := depth - 1
        if depth == 0 then break
        j := j + 1
      i := j + 1
      if at_ i arrow then i := i + arrow.size
    else
      out := out.push cs[i]!
      i := i + 1
  return String.ofList out.toList

/-- The flags of the proof texts, as on the index pages. -/
def proofFlags : String := "-proof-text -proof-indent -proof-goals -proof-merge-hypos -proof-no-cite"

/-- The flags of the proof texts of tactic proofs, as on the index pages. -/
def tacticFlags : String := "-tactic-proof -proof-indent -proof-goals"

/-- The lines of a proof text (the LaTeX of its tables): number, indentation, text
and justification (the rule and the lines it applies to). -/
def proofRows (latex : String) : List (String × Nat × String × String) :=
  (latex.splitOn "\n").filterMap fun l =>
    let l := strip l
    if !l.endsWith "\\\\" then none else
    -- (not stripped: a line without a justification ends with " & ")
    let l := (l.dropEnd 2).toString
    match l.splitOn " & " with
    | n :: rest@(_ :: _ :: _) =>
      let text := " & ".intercalate rest.dropLast
      let just := rest.getLast!
      let depth := (text.splitOn "\\hspace*{1.5em}").length - 1
      -- (a unit without a tactic: \texttt{})
      let just := if strip just == "\\texttt{}" then "" else strip just
      some (n, depth, strip (text.replace "\\hspace*{1.5em}" ""), just)
    | _ => none

/-- The proof texts of an answer of JSON lines, {"name": ..., "proof": LaTeX}, by name:
a list of lines, or a note if the text could not be made. -/
def proofLines (body : String) : List (String × Except String (List (String × Nat × String × String))) :=
  (body.splitOn "\n").filterMap fun l =>
    match Json.parse l with
    | .ok j => do
      let name ← (j.getObjValAs? String "name").toOption
      let proof ← (j.getObjValAs? String "proof").toOption
      if (proof.splitOn "% PROOF FAILED").length > 1 then
        return (name, .error (strip (((proof.splitOn "% PROOF FAILED:").getD 1 "").splitOn "\n" |>.headD "")))
      return (name, .ok (proofRows proof))
    | .error _ => none

/-- The proof texts of the theorems of `dk` that have proofs, by their Dedukti names:
a list of lines, or a note if the text could not be made. -/
def proofTexts (dk deps hide : String) (env : Environment) (opts : Options) :
    IO (List (String × Except String (List (String × Nat × String × String)))) := do
  let dir : System.FilePath := (informalize.dir.get opts : String)
  let nd ← IO.FS.readFile (dir / "nd.dk")
  let base := nd ++ "\n" ++ dropInstances deps ++ "\n" ++ dropInstances (statementsOnly env dk)
  let body ← ask dk hide opts proofFlags base
  return proofLines body

/-! ## Tactic proofs: their steps, from the declaration elaborated again

A tactic proof is not in the environment, only the term it makes. Its steps are
in the info trees of its elaboration, which the editor does not keep for later
commands; so the declaration is elaborated again, as `lake exe export --tactics`
does for a whole module, but alone: its source file (that of the module, found
next to its .olean, or the file being edited) is parsed up to it, and only the
commands that make its scope are elaborated (namespace, section, end, open,
variable, universe, set_option, include, omit, and the local notations and
attributes), from the top scope. The declaration itself is elaborated under
another name, without its attributes (`to_additive` would make a twin), with
info trees and without asynchronous proofs; all of it in a state that is
restored afterwards. The steps are written as Export.lean's `elaborate` writes
them, for the server, whose `leantactics` input makes them proof units as
`-from-formalism=lean` does (Informath's scripts/lean/lean-tactic-units.py). -/

/-- Whether a command makes the scope of the declarations after it. -/
def scopeCommand (cmd : Syntax) : Bool :=
  let k := cmd.getKind
  [``Lean.Parser.Command.namespace, ``Lean.Parser.Command.section, ``Lean.Parser.Command.end,
   ``Lean.Parser.Command.open, ``Lean.Parser.Command.variable, ``Lean.Parser.Command.universe,
   ``Lean.Parser.Command.set_option, ``Lean.Parser.Command.include, ``Lean.Parser.Command.omit].contains k ||
  -- local notations, macros and attributes (attribute [local instance] f); not the
  -- scoped ones, which `namespace` and `open` bring from the environment (again,
  -- they would make their notations ambiguous)
  ([``Lean.Parser.Command.notation, ``Lean.Parser.Command.mixfix, ``Lean.Parser.Command.attribute,
    ``Lean.Parser.Command.macro_rules, ``Lean.Parser.Command.macro, ``Lean.Parser.Command.syntax].contains k &&
   (cmd.find? fun s => s.isAtom && s.getAtomVal == "local").isSome)

/-- How many times `to_additive` translates the original of `n` to make it: 0 for a
declaration of its own, 1 for an additive twin, 2 for the twin of a twin. -/
def twinDepth (env : Environment) (n : Name) : Nat := Id.run do
  let cands : Array Name := match env.getModuleIdxFor? n with
    | some idx => (env.header.moduleData[idx.toNat]?.map (·.constNames)).getD #[]
    | none => env.constants.map₂.foldl (fun acc c _ => acc.push c) #[]
  let parent := fun (m : Name) => cands.find? fun c =>
    c != m && Mathlib.Tactic.Translate.findTranslationName? env Mathlib.Tactic.ToAdditive.data c == some m
  let mut k := 0
  let mut m := n
  for _ in [0:2] do
    match parent m with
    | some o => k := k + 1; m := o
    | none => break
  return k

/-- The declaration command renamed (its declId gets `_informalize`) and without
its attributes. -/
def prepareDecl (cmd : Syntax) : Syntax :=
  Id.run <| cmd.replaceM fun s => pure <|
    if s.isOfKind ``Lean.Parser.Command.declId then
      some (s.setArg 0 (mkIdentFrom s[0] (s[0].getId.appendAfter "_informalize")))
    else if s.isOfKind ``Lean.Parser.Command.declModifiers then
      some (s.setArg 1 mkNullNode)
    else none

/-- The names for `intro` of the `k` arguments that the equations of `n` match:
the binders of its type after those of its value's other arguments, the
unnamed ones (and hypotheses named `a` by Lean) as h, h', ... and x, x', ... -/
def matchedNames (n : Name) (k : Nat) : MetaM (Option (Array String)) := do
  let .thmInfo ti ← getConstInfo n | return none
  Meta.lambdaTelescope ti.value fun xs _ => do
    if xs.size < k then return none
    Meta.forallBoundedTelescope ti.type xs.size fun ys _ => do
      if ys.size < xs.size then return none
      let start := xs.size - k
      let mut used : Std.HashSet String := {}
      for y in ys[0:start] do
        used := used.insert (← y.fvarId!.getUserName).eraseMacroScopes.toString
      let mut out := #[]
      for y in ys[start:] do
        let u ← y.fvarId!.getUserName
        let isProp ← Meta.isProp (← Meta.inferType y)
        let base :=
          if !u.hasMacroScopes && !u.isAnonymous && !(isProp && u == `a) && u.isAtomic then
            u.toString
          else if isProp then "h" else "x"
        let mut s := base
        while used.contains s do s := s ++ "'"
        used := used.insert s
        out := out.push s
      return some out

/-- Whether the source of `n` is by equations (`| pats => t` alternatives): a line
that starts with `|` before its `:=`, if any (a `:=` inside them is not the
definiens, which Export's `termDefiniens` takes it for). -/
def byEquations (n : Name) : CoreM Bool := do
  let some r ← findDeclarationRanges? n | return false
  let (_, src) ← sourceLines n
  let lines := (src.extract (r.selectionRange.pos.line - 1) r.range.endPos.line).toList
  let text := "\n".intercalate lines
  let before := match afterAssign 0 text.toList with
    | some rest => text.toList.take (text.length - rest.length)
    | none => text.toList
  return ((String.ofList before).splitOn "\n").drop 1 |>.any fun l => (strip l).startsWith "| "

/-- A declaration by equations (`| pats => t` alternatives, without `termination_by`
or `where`) written as a tactic proof, `intro` and `match` with `exact t` in each
case, which the tactic steps of the proof text can show; none for others. -/
def eqnsAsTactics (n : Name) (cmd : Syntax) (text : String) (fileMap : FileMap) (apart := false) :
    MetaM (Option String) := do
  let some dv := cmd.find? (·.isOfKind ``Lean.Parser.Command.declValEqns) | return none
  let mw := dv[0]
  if mw[1].getPos?.isSome || mw[2].getPos?.isSome then return none
  let alts := mw[0][0].getArgs
  let some alt0 := alts[0]? | return none
  let some grp := alt0[1].getSepArgs[0]? | return none
  let k := grp.getSepArgs.size
  let some names ← matchedNames n k | return none
  let some a := cmd.getPos? | return none
  let some b := dv.getPos? | return none
  let head := (String.Pos.Raw.extract text a b).trimAsciiEnd.toString
  let mut out := s!"{head} := by\n  intro {" ".intercalate names.toList}\n  match {", ".intercalate names.toList} with\n"
  for alt in alts do
    let rhs := alt[3]
    let some p := alt.getPos? | return none
    let some q := rhs.getPos? | return none
    let pats := " ".intercalate ((strip (String.Pos.Raw.extract text p q)).splitToList Char.isWhitespace |>.filter (· ≠ ""))
    out := out ++ s!"  {pats}\n"
    -- `by tacs`: the tactics themselves; `calc`: the tactic calc; others: exact t
    let (body, pre) :=
      if rhs.isOfKind ``Lean.Parser.Term.byTactic then (rhs[1], "")
      else if rhs.isOfKind ``Lean.calc then (rhs, "")
      else (rhs, "exact ")
    let some q := body.getPos? | return none
    let some r := body.getTailPos? | return none
    let lines := (String.Pos.Raw.extract text q r).splitOn "\n"
    let col := 4 + pre.length
    if lines.length == 1 then
      out := out ++ s!"    {pre}{lines.head!}\n"
    else
      let indent := fun (l : String) => (l.toList.takeWhile (· == ' ')).length
      let c0 := (fileMap.toPosition q).column
      let rest := lines.tail!
      let m := rest.foldl (fun m l => if (strip l).isEmpty then m else min m (indent l)) c0
      -- after `exact `, the other lines where they were relative to the first one
      -- if they can stay right of `exact`, else at column 6 or more; with `apart`,
      -- the term on the next line (tactics: at column 4, as they were)
      let sameLine := pre.isEmpty || !apart
      -- (a calc with its steps to the left of its first line: they go to column 6)
      let shift := fun (c : Nat) => if sameLine && m + col ≥ c0 + 6 then c + col - c0 else c + 6 - m
      out := out ++ (if sameLine then "    " ++ pre else "    exact\n" ++ "".pushn ' ' (shift c0)) ++ lines.head! ++ "\n"
      for l in rest do
        out := out ++ (if (strip l).isEmpty then "" else "".pushn ' ' (shift (indent l)) ++ (l.drop (indent l)).toString) ++ "\n"
  return some out

/-- The steps of the tactic proof of `n` as JSON (as in <mod>-tactics.json), by
elaborating its declaration again; none if its source cannot be found or it
has no tactic steps. A proof by equations is elaborated as the tactic proof
of `eqnsAsTactics`. -/
def tacticStepsOf (n : Name) (mapping : Std.HashMap Name String) (keepAll binders : Std.HashSet Name) :
    CommandElabM (Array String) := do
  let env ← getEnv
  let some ranges ← liftCoreM (findDeclarationRanges? n) | return #[]
  let (mod, lines) ← liftCoreM (sourceLines n)
  if lines.isEmpty then return #[]
  let text := "\n".intercalate lines.toList
  let inputCtx := Parser.mkInputContext text s!"<{mod}>"
  let fileMap := inputCtx.fileMap
  let declPos := (fileMap.ofPosition ranges.range.pos).byteIdx
  let k := twinDepth env n
  let saved ← get
  let mut out := #[]
  try
    let (_, pst, _) ← Parser.parseHeader inputCtx
    modify fun st => { st with scopes := [{ header := "", opts := ({} : Options).setBool `Elab.async false }] }
    let mut mps := pst
    let mut found : Option Syntax := none
    for _ in [0:1000000] do
      let scope ← getScope
      let env' ← getEnv
      let pmctx : Parser.ParserModuleContext :=
        { env := env', options := scope.opts, currNamespace := scope.currNamespace, openDecls := scope.openDecls }
      let (cmd, mps', _) := Parser.parseCommand inputCtx pmctx mps {}
      if mps'.pos.byteIdx ≤ mps.pos.byteIdx then break
      mps := mps'
      if cmd.isOfKind ``Lean.Parser.Command.eoi then break
      let a := (cmd.getPos?.map (·.byteIdx)).getD 0
      let b := (cmd.getTailPos?.map (·.byteIdx)).getD 0
      if a ≤ declPos && declPos ≤ b then
        found := some cmd
        break
      if scopeCommand cmd then
        withReader ({ · with fileMap }) (elabCommand cmd)
    let some cmd := found | return #[]
    -- a proof by equations: its tactic version, parsed in the same scope
    let scope ← getScope
    let pmctx : Parser.ParserModuleContext :=
      { env := ← getEnv, options := scope.opts, currNamespace := scope.currNamespace, openDecls := scope.openDecls }
    -- (the first layout that parses)
    let mut alt : Option (Syntax × String × FileMap) := none
    for apart in [false, true] do
      if alt.isNone then
        if let some t ← liftTermElabM (eqnsAsTactics n cmd text fileMap apart) then
          let ictx := Parser.mkInputContext t s!"<{mod}>"
          let (c, _, log) := Parser.parseCommand ictx pmctx {} {}
          if !log.hasErrors then alt := some (c, t, ictx.fileMap)
    let (cmd, text, fileMap) := alt.getD (cmd, text, fileMap)
    modify fun st => { st with infoState := { enabled := true }, messages := {} }
    withReader ({ · with fileMap }) (elabCommand (prepareDecl cmd))
    let trees := (← get).infoState.trees
    for t in trees do
      let ((), steps) ← liftM ((tacticSteps none false t).run #[] : IO _)
      for (ci, ti) in steps do
        let some pos := ti.stx.getPos? (canonicalOnly := true) | continue
        let endPos := (ti.stx.getTailPos? (canonicalOnly := true)).getD pos
        let p := fileMap.toPosition pos
        let e := fileMap.toPosition endPos
        let tac := String.Pos.Raw.extract text pos endPos
        let before ← match ti.goalsBefore with
          | g :: _ => goalJson ci ti.mctxBefore g mapping keepAll binders k
          | [] => pure "null"
        let mut after := #[]
        for g in ti.goalsAfter do
          after := after.push (← goalJson ci ti.mctxAfter g mapping keepAll binders k)
        out := out.push s!"\{\"line\": {p.line}, \"col\": {p.column}, \"endLine\": {e.line}, \"decl\": {jsonStr n.toString}, \"kind\": {jsonStr ti.stx.getKind.toString}, \"nBefore\": {ti.goalsBefore.length}, \"tactic\": {jsonStr tac}, \"before\": {before}, \"after\": [{", ".intercalate after.toList}]}"
  finally
    set saved
  return out

/-- The proof texts of the tactic proofs of the theorems `ns`, by the server's
`leantactics`: their steps, the declarations of the export (`decls`), and the
#HIDE lines of the constants of the goals added to `hide`. -/
def tacticProofTexts (ns : Array Name) (decls : Array Json) (hide : String) (opts : Options) :
    CommandElabM (List (String × Except String (List (String × Nat × String × String)))) := do
  let dir : System.FilePath := (informalize.dir.get opts : String)
  let (mapping, keepAll) ← readMapping dir
  let binders ← readBinders dir
  goalConstants.set ({}, {}, {})
  let mut steps : Array String := #[]
  for n in ns do
    steps := steps ++ (← tacticStepsOf n mapping keepAll binders)
  if steps.isEmpty then return []
  let (used, derived, derivedHide) ← goalConstants.get
  let goalHide ← hideLines (← getEnv) mapping used.toList derived derivedHide
  let wanted := ns.map toString
  let ds := decls.filter fun d => (d.getObjValAs? String "lean").toOption.any wanted.contains
  let input := s!"\{\"module\": \"Informalize\", \"decls\": {(Json.arr ds).compress}, \"steps\": [{", ".intercalate steps.toList}]}"
  -- for debugging: the request, in the file of INFORMALIZE_STEPS
  if let some f ← IO.getEnv "INFORMALIZE_STEPS" then IO.FS.writeFile f input
  let body ← ask input (hide ++ "\n" ++ goalHide) opts tacticFlags "" "leantactics"
  return proofLines body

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


/-- Whether the name of a reading is that of an equation of a definition (c__eq_1). -/
def isEquation (d : String) : Bool :=
  match (d.splitOn "__eq_").reverse with
  | k :: _ :: _ => !k.isEmpty && k.all Char.isDigit
  | _ => false

/-- The readings of a -json answer: Dedukti name (`[` for the equations of a definition as
rewrite rules) and reading (without its label). -/
def readings (lang body : String) : List (String × String) :=
  (body.splitOn "\n").filterMap fun l =>
    match Json.parse l with
    | .ok j => do
      let orig ← (j.getObjValAs? String "originalDedukti").toOption
      let ws := (orig.splitOn " ").filter (· != "")
      let name ← if orig.startsWith "[" then some "[" else if ws.head? == some "def" then ws[1]? else ws.head?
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

/-! ## Entries in Lean: `informal c : ...`, a .dkgf line with Lean's name

The entries of a file are kept in an environment extension, as docstrings are,
so that the files that import it have them too; `#informalize` sends them all
to the server with the #HIDE lines. -/

/-- The entries: Lean's name of the constant and the right-hand side of its
.dkgf line (`"#1 is a square"`, `"the range of #1" | $\{0, \dots, #1 - 1\}$`). -/
initialize entriesExt : SimplePersistentEnvExtension (Name × String) (Array (Name × String)) ←
  registerSimplePersistentEnvExtension {
    addEntryFn := Array.push
    addImportedFn := fun as => as.foldl (· ++ ·) #[]
  }

/-- The entries of the environment as .dkgf lines, by their Dedukti names, the last
one of a constant if it has several. -/
def envEntries (env : Environment) : String := Id.run do
  let es := entriesExt.getState env
  let mut seen : Std.HashSet Name := {}
  let mut lines : Array String := #[]
  for (n, rhs) in es.reverse do
    unless seen.contains n do
      seen := seen.insert n
      lines := lines.push s!"{mangle n} : {rhs}"
  return "\n".intercalate lines.reverse.toList ++ "\n"

/-- The numbers k of the #k of an entry. -/
def placeholders (s : String) : List Nat :=
  (s.splitOn "#").drop 1 |>.filterMap fun part =>
    let ds := part.toList.takeWhile Char.isDigit
    if ds.isEmpty then none else (String.ofList ds).toNat?

/-- The number of arguments of an arrow type of Dedukti: its `->` outside parentheses. -/
def arrows (t : String) : Nat := Id.run do
  let cs := t.toList.toArray
  let mut depth := 0
  let mut n := 0
  for i in [0:cs.size] do
    let c := cs[i]!
    if c == '(' then depth := depth + 1
    else if c == ')' then depth := depth - 1
    else if c == '-' && depth == 0 && cs[i+1]? == some '>' then n := n + 1
  return n

/-- The number of arguments of `n` that an entry shows: those of its type in the
export, less the hidden ones of its #HIDE line. `none` if it is not exported. -/
def shownArguments (n : Name) : CoreM (Option Nat) := do
  let (dk, hide, _) ← exportDecls' #[n]
  let dir : System.FilePath := (informalize.dir.get (← getOptions) : String)
  let mapped := (← readMapping dir).1.getD n (mangle n)
  let d := if (dk.splitOn s!"\ndef {mapped} : ").length > 1 then mapped else mangle n
  let decl := (dk.splitOn "\n\n").findSome? fun block =>
    (block.splitOn "\n").findSome? fun l =>
      let l := if l.startsWith "def " then l.drop 4 |>.toString else l
      if l.startsWith (d ++ " : ") then some (l.drop (d.length + 3) |>.toString) else none
  let some t := decl | return none
  let t := (t.splitOn " :=").headD t
  let hidden := (hide.splitOn "\n").findSome? fun l =>
    match (l.splitOn " ").filter (· != "") with
    | "#HIDE" :: c :: ks => if c == d then some ks.length else none
    | _ => none
  return some (arrows t - hidden.getD 0)

/-- What the server's /check-entries says of an entry: `none` if the grammar parses
it, else why not; `""` if the server cannot be asked. -/
def checkEntry (line : String) (opts : Options) : IO (Option String) := do
  let out ← IO.Process.output {
    cmd := "curl"
    args := #["-s", "--max-time", "30", s!"{informalize.server.get opts}/check-entries",
              "--data-urlencode", s!"symboltables={",".intercalate tables}",
              "--data-urlencode", s!"entries={line}"] }
  if out.exitCode != 0 || !(out.stdout.startsWith "line ") then return some ""
  if (out.stdout.splitOn " BAD: ").length > 1 then
    let why := (out.stdout.splitOn "\n").filter (·.startsWith "    ") |>.map strip
    return some ("; ".intercalate why)
  return none

/-- Check the entry `rhs` of `n` (the right-hand side of a .dkgf line, as it is)
and add it to the environment; `ref` is where its errors go. -/
def addEntry (n : Name) (rhs : String) (ref : Syntax) : CoreM Unit := do
  let rhs := strip rhs
  if rhs.isEmpty then throwErrorAt ref "an empty entry"
  let opts ← getOptions
  -- its #k against the arguments that the entry shows
  match ← shownArguments n with
  | none => logWarningAt ref m!"{n} cannot be exported to Dedukti: the entry is kept unchecked"
  | some k =>
    let bad := (placeholders rhs).filter (· > k)
    unless bad.isEmpty do
      throwErrorAt ref m!"{n} has {k} shown argument{if k == 1 then "" else "s"} \
        (the implicit ones and the instances are hidden), so there is no #{bad.head!}"
  -- a constant that the mapping turns into another one: its own entry is not used there
  let dir : System.FilePath := (informalize.dir.get opts : String)
  let (mapping, _) ← readMapping dir
  if let some c := mapping.get? n then
    logWarningAt ref m!"{n} is translated to {c} (mapping.tsv), whose entry is used for it; \
      this one is only for {mangle n} itself"
  if informalize.check.get opts then
    match ← checkEntry s!"{mangle n} : {rhs}" opts with
    | none => pure ()
    | some "" => logWarningAt ref m!"the entry is not checked: no answer from {informalize.server.get opts}"
    | some why => throwErrorAt ref m!"the grammar cannot parse this entry: {why}"
  modifyEnv (entriesExt.addEntry · (n, rhs))

/-- The characters of a Dedukti name with its _uXX_ escapes decoded (mangle). -/
partial def unescape : List Char → List Char
  | '_' :: 'u' :: rest =>
    let hex := rest.takeWhile (·.isAlphanum)
    match rest.drop hex.length, hex.foldl (fun acc c =>
        acc.bind fun a => (if c.isDigit then some (c.toNat - '0'.toNat)
          else if 'a' ≤ c && c ≤ 'f' then some (c.toNat - 'a'.toNat + 10)
          else if 'A' ≤ c && c ≤ 'F' then some (c.toNat - 'A'.toNat + 10) else none).map (a * 16 + ·))
        (some 0) with
    | '_' :: rest', some code => if hex.isEmpty then '_' :: 'u' :: unescape rest
                                 else Char.ofNat code :: unescape rest'
    | _, _ => '_' :: 'u' :: unescape rest
  | c :: rest => c :: unescape rest
  | [] => []

/-- Lean's name of a Dedukti name of the export, if it is a constant of `env`. -/
def leanName (env : Environment) (d : String) : Option Name :=
  -- __ for the dots, _uXX_ for the other characters (mangle)
  let s := String.ofList (unescape (d.replace "__" ".").toList)
  let s := if s.startsWith "Lean_" && informathWords.contains (s.drop 5).toString
    then (s.drop 5).toString else s
  let n := s.toName
  if env.contains n && mangle n == d then some n else none

/-- A justification of LaTeX as Markdown: \texttt{c} as `c`, with Lean's name of `c`
if it is a constant of `env` (Nat.le_succ_of_le for Nat__le_succ_of_le). -/
def justificationMd (env : Environment) (j : String) : String :=
  let j := j.replace "\\_" "_" |>.replace "\\textbackslash{}" "\\"
  let parts := j.splitOn "\\texttt{"
  parts.head! ++ String.join (parts.tail.map fun p =>
    match p.splitOn "}" with
    | c :: rest => s!"`{(leanName env c).map toString |>.getD c}`" ++ "}".intercalate rest
    | [] => p)

/-- Where the `informal` lines of drafts go: before the command, and before the
`set_option ... in` lines that precede it. -/
def insertionPoint (src : String) (pos : String.Pos.Raw) : String.Pos.Raw := Id.run do
  let mut p := pos
  for _ in [0:20] do
    let before := String.ofList ((String.Pos.Raw.extract src 0 p).toList.reverse.dropWhile Char.isWhitespace).reverse
    if before.endsWith " in" || before.endsWith "\nin" then
      let last := (before.splitOn "\n").getLast!
      let indent := (last.toList.takeWhile (· == ' ')).length
      p := ⟨before.utf8ByteSize - last.utf8ByteSize + indent⟩
    else break
  return p

end Informalize

section
open Lean.Parser

/-- The rest of the line, as it is: the right-hand side of a .dkgf line. -/
def entryLine : Parser :=
  { fn := rawFn (takeUntilFn (· == '\n')) (trailingWs := true), info := mkAtomicInfo "entryLine" }
@[combinator_formatter entryLine] def entryLine.formatter : PrettyPrinter.Formatter :=
  PrettyPrinter.Formatter.visitAtom .anonymous
@[combinator_parenthesizer entryLine] def entryLine.parenthesizer : PrettyPrinter.Parenthesizer :=
  PrettyPrinter.Parenthesizer.visitToken

/-- `informal c : "#1 is a square" | $\square #1$`: an entry for the constant `c`
in the symbol table of `#informalize`, written as a line of a .dkgf is, but with
Lean's name of the constant (resolved as in any command: namespaces, `open`).
The rest of the line is the entry as it is: verbal forms in quotes, notations
without, separated by `|`. `#1`, `#2`, ... are the shown arguments (not the
implicit ones nor the instances). The entry is checked: its #k against the
arguments, and, if `informalize.check` (the default), its parse by the grammar
on the server. The files that import this one have its entries too. -/
@[command_parser] def informalCmd := leading_parser
  "informal " >> ident >> " : " >> entryLine

end

@[command_elab informalCmd] def elabInformal : CommandElab := fun stx => liftCoreM do
  let n ← realizeGlobalConstNoOverloadWithInfo stx[1]
  Informalize.addEntry n stx[3].getAtomVal stx[3]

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
  -- (a declaration whose statement has an error has a sorry in its type, which the
  -- server cannot read)
  let broken := names.filter fun n => (env.find? n).any (·.type.hasSorry)
  unless broken.isEmpty do
    logWarning m!"left out, as their statements have errors: {", ".intercalate (broken.toList.map toString)}"
  let names := names.filter (!broken.contains ·)
  if names.isEmpty then
    throwError "no declarations to informalize"
  let (dk, hide, deps, declsJson) ← liftCoreM <| Informalize.exportDeclsJson names
  if (dk.splitOn "//LEAN:").length ≤ 1 then
    throwError "nothing to informalize: the export leaves out instances and the declarations \
      that Lean generates (sizeOf_spec, congr_simp, ...)"
  if (dk.splitOn "NOT EXPORTED").length > 1 then
    logWarning m!"some declarations could not be exported to Dedukti:\n{dk}"
  let dkFull := dk
  let dk := Informalize.statementsOnly env dk
  let opts ← getOptions
  let hide := hide ++ (← Informalize.userEntries opts) ++ Informalize.envEntries env
  let body ← Informalize.ask dk hide opts
  let ms ← Informalize.macros hide opts
  let rs := Informalize.readings (informalize.lang.get opts) body
  let (mapping, _) ← readMapping (informalize.dir.get opts : String)
  -- (a definition by equations is declared by the name that mapping.tsv gives it)
  let lean : Std.HashMap String Name := names.foldl (fun m n =>
    m.insert (mangle n) n |>.insertIfNew (mapping.getD n (mangle n)) n) {}
  let missing := Informalize.undefinedOnes env dk
  unless missing.isEmpty do
    logWarning m!"the reading does not show the definition of {", ".intercalate (missing.map toString)}"
  -- in the order of the answer, which is that of the source; Lean's names as labels
  -- the equations of a definition follow it, as a part of its reading
  let items := (rs.foldl (init := (#[] : Array (String × String))) fun acc (d, r) =>
    let r := Informalize.expand ms 5 r
    let label := (lean.get? d).map toString |>.getD d
    match acc.back? with
    | some (l, r0) =>
      if d == "[" then acc.pop.push (l, s!"{r0} {r}")
      else if Informalize.isEquation d && !lean.contains d then
        acc.pop.push (l, s!"{r0} \\begin\{itemize} \\item {r} \\end\{itemize}")
      else acc.push (label, r)
    | none => acc.push (label, r)).toList.map fun (l, r) =>
      (l, r.replace "\\end{itemize} \\begin{itemize} " "")
  if items.isEmpty then
    throwError "no readings in the answer:\n{body}"
  -- with informalize.proofs, the proof texts of the theorems, by their labels: those
  -- of the proof terms, and of the tactic proofs of the other theorems; the readings
  -- without them if they fail
  let proofs : Std.HashMap String (Except String (List (String × Nat × String × String))) ←
    if !informalize.proofs.get opts then pure {} else
      try
        -- (not the proofs with a sorry, which the server cannot read)
        -- (nor those by equations, which go the tactic way)
        let eqns ← names.filterM fun n => liftCoreM (Informalize.byEquations n)
        let dkProofs := Informalize.statementsOnly env dkFull fun ci =>
          (ci.value? (allowOpaque := true)).any (·.hasSorry) || eqns.contains ci.name
        let ps ← Informalize.proofTexts dkProofs deps hide env opts
        let labelOf := fun (d : String) => (lean.get? d).map toString |>.getD d
        let byTerms := ps.map (labelOf ·.1)
        let tactical := names.filter fun n =>
          (env.find? n).any (· matches .thmInfo _) && !byTerms.contains n.toString
        let ts ← if tactical.isEmpty then pure [] else
          Informalize.tacticProofTexts tactical declsJson hide opts
        pure ((ps ++ ts).foldl (fun m (d, p) => m.insert (labelOf d) p) {})
      catch e =>
        logWarning m!"no proof texts: {e.toMessageData}"
        pure {}
  -- a theorem without a proof text: its proof is not a term (by ...), which the export leaves out
  let byTactics (l : String) : Bool := informalize.proofs.get opts &&
    (env.find? l.toName).any (· matches .thmInfo _)
  let noProof (l : String) : String :=
    if (env.find? l.toName).any (fun ci => (ci.value? (allowOpaque := true)).any (·.hasSorry))
    then "no proof text: the proof has a sorry"
    else if (env.getProjectionFnInfo? l.toName).isSome
    then "no proof: a field of a structure, which its instances prove"
    else "no proof text: the proof is a term that the export cannot translate, or by equations with termination_by or where"
  let proofText (l : String) : String := match proofs.get? l with
    | some (.ok rows) => "\nProof.\n" ++ "\n".intercalate (rows.map fun (n, k, t, j) =>
        s!"{"".pushn ' ' (2 * k)}{n} {Informalize.expand ms 5 t}{if j.isEmpty then "" else s!"   [{Informalize.justificationMd env j}]"}")
    | some (.error why) => s!"\n(no proof text: {why})"
    | none => if byTactics l then s!"\n({noProof l})" else ""
  let proofMd (l : String) : String := match proofs.get? l with
    | some (.ok rows) => "\n\n*Proof.*\n\n" ++ "  \n".intercalate (rows.map fun (n, k, t, j) =>
        -- (em spaces: Markdown keeps them at the start of a line)
        -- (1\. : not a list of Markdown)
        s!"{"".pushn '\u2003' (2 * k)}{n.replace "." "\\."} {Informalize.expand ms 5 t}\
          {if j.isEmpty then "" else s!" \u2003 {Informalize.justificationMd env j}"}")
    | some (.error why) => s!"\n\n*(no proof text: {why})*"
    | none => if byTactics l then s!"\n\n*({noProof l})*" else ""
  let text := "\n".intercalate (items.map fun (l, r) => s!"{l}. {r}{proofText l}")
  let md := "\n\n".intercalate (items.map fun (l, r) => s!"**`{l}`**. {Informalize.markdownLists r}{proofMd l}")
  let html := Html.ofComponent MarkdownDisplay { contents := md } #[]
  logInfo (← liftCoreM <| MessageData.ofHtml html text)
  -- the constants of the declarations without entries: drafts, as `informal` lines
  -- to put before the command (Try this), the others (no constant of Lean) as text
  -- (the server drafts the constants that its input declares: the others that
  -- the statements use are exported too, for the drafts only)
  let words := (String.ofList (dk.toList.map fun c =>
    if c.isAlphanum || c == '_' || c == '\'' || c == '!' || c == '?' then c else ' ')).splitOn " "
  let ruleVars := (dk.splitOn "\n").foldl (init := ({} : Std.HashSet String)) fun acc l =>
    if l.startsWith "[" then
      (((l.drop 1).toString.splitOn "]").headD "").splitOn ", " |>.foldl (·.insert ·) acc
    else acc
  let used := words.foldl (fun (acc : Array Name) w =>
      -- (not the names of the binders, which may be those of constants too)
      let bound := (dk.splitOn s!"({w} :").length > 1 || (dk.splitOn s!" {w} =>").length > 1 ||
        (dk.splitOn s!"\n  {w} =>").length > 1 || (dk.splitOn s!"({w} =>").length > 1
        || ruleVars.contains w || Informalize.isEquation w
      match (if bound then none else Informalize.leanName env w) with
      | some n => if names.contains n || acc.contains n then acc else acc.push n
      | none => acc) #[]
  let dkUsed ← if used.isEmpty then pure "" else do
    let (d, _, _) ← liftCoreM <| Informalize.exportDecls' used
    pure (Informalize.statementsOnly env d)
  let ds ← Informalize.drafts (dk ++ "\n" ++ dkUsed) hide opts
  let lines := (ds.splitOn "\n").filter fun l => !(strip l).isEmpty
  let mut suggestions : Array (String × Bool) := #[]
  let mut others : Array String := #[]
  for l in lines do
    let unparsed := (l.splitOn "<- edit").length > 1
    let l' := if unparsed then strip (((l.drop 1).toString.splitOn "<- edit").headD "") else l
    if l.startsWith "#" && !unparsed then continue
    match l'.splitOn " : " with
    | d :: rest@(_ :: _) =>
      match Informalize.leanName env (strip d) with
      | some n =>
        let short ← liftCoreM <| unresolveNameGlobal n
        suggestions := suggestions.push
          (s!"informal {short} : {strip (" : ".intercalate rest)}", unparsed)
      | none => others := others.push l
    | _ => others := others.push l
  if !suggestions.isEmpty then
    let stx ← getRef
    let src := (← getFileMap).source
    let at_ := Informalize.insertionPoint src (stx.getPos?.getD 0)
    let span := Syntax.ofRange ⟨at_, at_⟩
    let mk := fun (text : String) (post : Option String) =>
      ({ suggestion := .string (text ++ "\n"), postInfo? := post, messageData? := some m!"{text}",
         toCodeActionTitle? := some fun _ => s!"Insert: {(text.splitOn "\n").headD text}" } :
        Lean.Meta.Tactic.TryThis.Suggestion)
    let each := suggestions.map fun (t, unparsed) =>
      mk t (if unparsed then some "  (the grammar cannot parse this draft: edit it)" else none)
    let all := if suggestions.size > 1
      then #[mk ("\n".intercalate (suggestions.map (·.1)).toList) (some "  (all of them)")] else #[]
    liftCoreM <| Lean.Meta.Tactic.TryThis.addSuggestions stx (all ++ each) (origSpan? := span)
      (header := "Constants without entries: drafts of entries to insert before the command and edit:")
  if !others.isEmpty then
    logInfo m!"Drafts of entries for the file of informalize.entries \
      (the # lines are the types, and drafts that the grammar cannot parse):\n{"\n".intercalate others.toList}"
