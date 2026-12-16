import Mathlib
/-! The number of uses of each constant in Mathlib: for every declaration of a
Mathlib module (not internal, not an instance), the constants its type uses
and the constants its value (definiens or proof) uses, each counted once per
declaration.  Output: TSV  constant  in-statements  in-values  kind  module

    lake env lean --run scripts/Counts.lean > out/counts.tsv
-/
open Lean

def kindOf : ConstantInfo → String
  | .thmInfo _ => "theorem" | .defnInfo _ => "def" | .axiomInfo _ => "axiom"
  | .opaqueInfo _ => "opaque" | .inductInfo _ => "inductive" | .ctorInfo _ => "constructor"
  | .recInfo _ => "recursor" | .quotInfo _ => "quot"

unsafe def main : IO Unit := do
  initSearchPath (← findSysroot)
  -- the extensions loaded, so that isInstanceCore knows the instances
  enableInitializersExecution
  let env ← importModules #[{module := `Mathlib}] {} (trustLevel := 1024) (loadExts := true)
  let mut inTy : Std.HashMap Name Nat := {}
  let mut inVal : Std.HashMap Name Nat := {}
  for (n, ci) in env.constants.toList do
    let some idx := env.getModuleIdxFor? n | continue
    let mod := env.header.moduleNames[idx.toNat]!
    unless (`Mathlib).isPrefixOf mod do continue
    if n.isInternalDetail then continue
    if Lean.Meta.isInstanceCore env n then continue
    for c in ci.type.getUsedConstants.toList.eraseDups do
      inTy := inTy.insert c (inTy.getD c 0 + 1)
    if let some v := ci.value? (allowOpaque := true) then
      for c in v.getUsedConstants.toList.eraseDups do
        inVal := inVal.insert c (inVal.getD c 0 + 1)
  let stdout ← IO.getStdout
  for (n, ci) in env.constants.toList do
    let t := inTy.getD n 0
    let v := inVal.getD n 0
    if t + v == 0 then continue
    let mod := match env.getModuleIdxFor? n with
      | some i => env.header.moduleNames[i.toNat]!.toString | none => ""
    stdout.putStrLn s!"{n}\t{t}\t{v}\t{kindOf ci}\t{mod}"
