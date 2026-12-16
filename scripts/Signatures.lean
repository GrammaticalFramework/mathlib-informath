import Mathlib
/-! The Lean signatures of the constants that Mathlib's statements use, for the
synoptic view (scripts/synopsis.py).  Reads constant names, one per line, on
stdin (normally the non-theorems with statement uses in out/counts.tsv) and
prints TSV:

  constant  kind  instance  class  structure  explicit-arguments  value  signature

where value is Prop (a predicate), Sort (a type), Set or Term, explicit
arguments are the names of the explicit binders, comma-separated, and the
signature is Lean's own `#check`-style signature on one line.

    cut -f1,2,4 out/counts.tsv | awk -F'\t' '$2>0 && $3!="theorem"' | cut -f1 \
      | lake env lean --run scripts/Signatures.lean > out/signatures.tsv
-/
open Lean Meta

def kindOf : ConstantInfo → String
  | .thmInfo _ => "theorem" | .defnInfo _ => "def" | .axiomInfo _ => "axiom"
  | .opaqueInfo _ => "opaque" | .inductInfo _ => "inductive" | .ctorInfo _ => "constructor"
  | .recInfo _ => "recursor" | .quotInfo _ => "quot"

def oneLine (s : String) : String :=
  " ".intercalate ((s.splitOn "\n").map (fun t => t.trimAscii.toString) |>.filter (· ≠ ""))

def row (n : Name) (ci : ConstantInfo) : MetaM String := do
  let env ← getEnv
  let (args, value) ← forallTelescope ci.type fun xs body => do
    let mut names : Array String := #[]
    for x in xs do
      let d ← x.fvarId!.getDecl
      if d.binderInfo.isExplicit then names := names.push d.userName.eraseMacroScopes.toString
    let value := if body.isProp then "Prop"
      else if body.isSort then "Sort"
      else if body.isAppOf ``Set then "Set" else "Term"
    return (names, value)
  let sig ← try (return oneLine (toString (← PrettyPrinter.ppSignature n).fmt))
            catch _ => return ""
  let inst := if isInstanceCore env n then "1" else "0"
  let cls := if isClass env n then "1" else "0"
  let str := if isStructure env n then "1" else "0"
  return s!"{n}\t{kindOf ci}\t{inst}\t{cls}\t{str}\t{",".intercalate args.toList}\t{value}\t{sig}"

unsafe def main : IO Unit := do
  initSearchPath (← findSysroot)
  -- the extensions loaded, so that isInstanceCore knows the instances
  enableInitializersExecution
  let env ← importModules #[{module := `Mathlib}] {} (trustLevel := 1024) (loadExts := true)
  let stdin ← IO.getStdin
  let stdout ← IO.getStdout
  let mut names : Array Name := #[]
  repeat
    let l ← stdin.getLine
    if l.isEmpty then break
    let s := l.trimAscii.toString
    if s ≠ "" then names := names.push (s.toName)
  let ctx : Core.Context := {fileName := "<signatures>", fileMap := default,
                             maxHeartbeats := 0, options := {}}
  let st : Core.State := {env}
  for n in names do
    let some ci := env.find? n | continue
    let r ← ((row n ci).run' {} |>.run' ctx st).toBaseIO
    match r with
    | .ok s => stdout.putStrLn s
    | .error _ => stdout.putStrLn s!"{n}\t{kindOf ci}\t\t\t\t\t\t"
