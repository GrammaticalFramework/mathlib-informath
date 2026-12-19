import Mathlib
/-! The renamed constants of Mathlib: every deprecated declaration with a
replacement, for scripts/rename-constants.py.  Output: TSV

  old  new  since  same

where same is 1 if the old and the new constant have the same explicit
arguments (their number and types, up to reducible unfolding), so that a
wording with #1, #2 can be moved from the old to the new one, and 0 if not or
if the replacement does not exist.

    lake env lean --run scripts/Renames.lean > out/renames.tsv
-/
open Lean Meta

def sameArguments (env : Environment) (a b : Name) : MetaM Bool := do
  let some ca := env.find? a | return false
  let some cb := env.find? b | return false
  if ca.levelParams.length != cb.levelParams.length then return false
  let us := ca.levelParams.map Level.param
  withReducible <| isDefEq (ca.instantiateTypeLevelParams us) (cb.instantiateTypeLevelParams us)

unsafe def main : IO Unit := do
  initSearchPath (← findSysroot)
  enableInitializersExecution
  let env ← importModules #[{module := `Mathlib}] {} (trustLevel := 1024) (loadExts := true)
  let ctx : Core.Context := {fileName := "<renames>", fileMap := default, options := {}}
  let st : Core.State := {env}
  let stdout ← IO.getStdout
  for (n, _) in env.constants.map₁.toList do
    if n.isInternalDetail then continue
    let some e := Linter.deprecatedAttr.getParam? env n | continue
    let some new := e.newName? | continue
    let same ← ((sameArguments env n new).run' {} |>.run' ctx st).toBaseIO
    let s := match same with | .ok true => "1" | _ => "0"
    stdout.putStrLn s!"{n}\t{new}\t{e.since?.getD ""}\t{s}"
