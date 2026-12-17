/-
`#formalize "text"` parses a mathematical text with a running RunInformath server
(the same as `#informalize`'s) and offers the Lean statements that it means as
"Try this" suggestions, which replace the command (the text is kept as a docstring):

    #formalize r"Let $p, m \in \Natural$ such that $p$ is prime and $m$ divides $p$.
                 Then $m = 1$ or $m = p$."
    -- Try this: /-- Let ... -/
    --           theorem eq_one_or_eq_of_prime_of_dvd (p m : ℕ) (h₁ : Nat.Prime p) (h₂ : m ∣ p) : m = 1 ∨ m = p := by
    --             sorry

1. The text is sent to the server's /run with -to-formalism=dedukti, with this
   project's symbol tables and the `informal` entries of the environment, after the
   LaTeX of the tables' macros (`\mathbb{N}`) is contracted to the macros (`\Natural`),
   as the readings of `#informalize` expand them.
2. Each Dedukti reading is translated to Lean source: Informath's base constants by
   the templates of formalize.tsv (`plus` is `#1 + #2`), the reverse of mapping.tsv
   (`prime` is `Nat.Prime`), and `forall`, `exists` as `∀`, `∃`, the export's names of Lean constants
   (`Nat__Prime`) by unmangling them.
3. Each translation is elaborated as a statement (a definition: its type and its
   body) in the context of the command; the readings that do not elaborate are
   dropped, and those that elaborate to the same statement are kept once. The
   survivors are printed by Lean's own pretty-printer, with the implicit arguments,
   instances and coercions that the elaborator has found.
4. The consistent readings come first (fewer distinct constants: the same word read
   as the same constant), then those with more constants of the file itself.

The templates of Informath's base constants are in formalize.tsv (in informalize.dir),
alternatives separated by tabs (`finite`: `Set.Finite #1`, `Finite #1`). Bindings are
translated by the code: `x : Elem A` is `(x : A)`, a hypothesis `Proof P` is `(h₁ : P)`,
a structure `G : Elem Group__structure` is `(G : Type) [Group G]`, a set `Elem Set` is
`Type` or `Set α` (with `{α : Type}` first), `suchthat A Q` adds `Q x` as a hypothesis.

The parsing starts at the category of judgements (Jmt): theorems and definitions.
-/
import Informalize

open Lean Elab Command Meta

namespace Formalize

/-! ## Dedukti expressions, as the server prints them -/

inductive Dk where
  | const (c : String)
  | app (f a : Dk)
  | pi (x : Option String) (a b : Dk)
  | lam (x : String) (ty : Option Dk) (b : Dk)
  deriving Inhabited, BEq, Repr

/-- The head and the arguments of an application. -/
partial def Dk.spine : Dk → Dk × List Dk
  | .app f a => let (h, as) := f.spine; (h, as ++ [a])
  | e => (e, [])

/-- The tokens of a Dedukti text: names (also `{|...|}` and `'...'`), and the symbols. -/
partial def tokenize (s : String) : List String :=
  let rec go (cs : List Char) (acc : List String) : List String :=
    match cs with
    | [] => acc.reverse
    | c :: rest =>
      if c.isWhitespace then go rest acc
      else if c == '{' && rest.head? == some '|' then
        -- {| ... |}
        let rec quoted (r : List Char) (q : List Char) : List Char × List Char :=
          match r with
          | '|' :: '}' :: r' => (q.reverse, r')
          | x :: r' => quoted r' (x :: q)
          | [] => (q.reverse, [])
        let (q, r') := quoted rest.tail []
        go r' (("{|" ++ String.ofList q ++ "|}") :: acc)
      else if c == '\'' then
        let q := rest.takeWhile (· != '\'')
        go (rest.drop (q.length + 1)) (("'" ++ String.ofList q ++ "'") :: acc)
      else if c == '-' && rest.head? == some '>' then go rest.tail ("->" :: acc)
      else if c == '=' && rest.head? == some '>' then go rest.tail ("=>" :: acc)
      else if c == ':' && rest.head? == some '=' then go rest.tail (":=" :: acc)
      else if "():.,[]".contains c then go rest (c.toString :: acc)
      else
        let w := cs.takeWhile fun x => !x.isWhitespace && !"():,[]".contains x && x != '.'
        -- (a name ends before a dot, which ends the judgement)
        go (cs.drop w.length) (String.ofList w :: acc)
  go s.toList []

abbrev P := StateT (List String) (Except String)

def peek : P (Option String) := return (← get).head?
def next : P String := do
  match ← get with
  | t :: ts => set ts; return t
  | [] => throw "unexpected end"
def expect (t : String) : P Unit := do
  let t' ← next
  unless t == t' do throw s!"expected {t}, found {t'}"

def isName (t : String) : Bool := !["(", ")", ":", ".", ",", "[", "]", "->", "=>", ":="].contains t

mutual
  /-- exp := x : app -> exp | x => exp | x : app => exp | app [-> exp] -/
  partial def pExp : P Dk := do
    let ts ← get
    match ts with
    | x :: ":" :: _ =>
      if isName x then
        set (ts.drop 2)
        let a ← pApp
        match ← next with
        | "->" => return .pi (some x) a (← pExp)
        | "=>" => return .lam x (some a) (← pExp)
        | t => throw s!"expected -> or =>, found {t}"
      else pArrow
    | x :: "=>" :: _ =>
      if isName x then
        set (ts.drop 2)
        return .lam x none (← pExp)
      else pArrow
    | _ => pArrow
  partial def pArrow : P Dk := do
    let a ← pApp
    if (← peek) == some "->" then
      let _ ← next
      return .pi none a (← pExp)
    return a
  partial def pApp : P Dk := do
    let mut e ← pAtom
    repeat
      match ← peek with
      | some t => if t == "(" || isName t then e := .app e (← pAtom) else break
      | none => break
    return e
  partial def pAtom : P Dk := do
    match ← next with
    | "(" =>
      let e ← pExp
      expect ")"
      return e
    | t => if isName t then return .const t else throw s!"unexpected {t}"
end

/-- A judgement: its name, type and definiens (if it is a definition). -/
structure Jmt where
  name : String
  type : Dk
  dfn : Option Dk
  deriving Inhabited

def pJmt : P Jmt := do
  let isDef := (← peek) == some "def" || (← peek) == some "thm"
  if isDef then let _ ← next
  let name ← next
  expect ":"
  let ty ← pExp
  let dfn ← if (← peek) == some ":=" then do let _ ← next; pure (some (← pExp)) else pure none
  expect "."
  return { name, type := ty, dfn }

def parseJmt (s : String) : Except String Jmt :=
  (pJmt.run (tokenize s)).map (·.1)

/-! ## From Dedukti to Lean source -/

structure Ctx where
  env : Environment
  /-- Informath's base constant -> Lean source templates (formalize.tsv) -/
  templates : Std.HashMap String (List String)
  /-- Informath's base constant -> Lean's constant (mapping.tsv backwards) -/
  base : Std.HashMap String Name
  bound : List String := []

/-- The translation: in a context, a list of alternatives, each a result or why
there is none (the templates of a constant are alternatives). -/
def T (α : Type) : Type := Ctx → List (Except String α)

instance : Monad T where
  pure a := fun _ => [.ok a]
  bind m f := fun c => (m c).flatMap fun
    | .ok a => f a c
    | .error e => [.error e]
instance : MonadExceptOf String T where
  throw e := fun _ => [.error e]
  tryCatch m h := fun c => (m c).flatMap fun
    | .ok a => [.ok a]
    | .error e => h e c
instance : MonadReaderOf Ctx T where
  read := fun c => [.ok c]
instance : MonadWithReaderOf Ctx T where
  withReader f m := fun c => m (f c)
instance {α} : Inhabited (T α) := ⟨fun _ => []⟩

def T.run {α} (m : T α) (c : Ctx) : List (Except String α) := m c

def choose {α} (xs : List α) : T α := fun _ => xs.map .ok

/-- The templates of formalize.tsv: constant, then the templates, separated by tabs. -/
def readTemplates (dir : System.FilePath) : IO (Std.HashMap String (List String)) := do
  let path := dir / "formalize.tsv"
  if !(← path.pathExists) then return {}
  let mut m := {}
  for line in ← IO.FS.lines path do
    if line.startsWith "#" || strip line == "" then continue
    match line.splitOn "\t" with
    | c :: ts@(_ :: _) => m := m.insert (strip c) (ts.map strip |>.filter (· != ""))
    | _ => pure ()
  return m

/-- A set of the elements of a type α that the statement then has as its first binder. -/
def setOf : String := "(Set α)"

def isDigit (s : String) : Bool := s.length == 1 && s.all Char.isDigit

/-- The digits of a numeral: d, nd d, nn d (...). -/
partial def numeral? : Dk → Option String
  | .const d => if isDigit d then some d else none
  | e => match e.spine with
    | (.const "nd", [d]) => numeral? d
    | (.const "nn", [d, rest]) => do return (← numeral? d) ++ (← numeral? rest)
    | _ => none

/-- A Lean name as source, from the root (independent of the `open`s of the file). -/
def nameSrc (n : Name) : String :=
  "_root_." ++ n.toString

def paren (s : String) : String := s!"({s})"

/-- A template filled with the arguments (#k, the highest first: #12 before #1); the
arguments beyond its #k applied to it. -/
def fill (t : String) (args : List String) : Except String String :=
  let k := Informalize.arity t
  if args.length < k then .error s!"{t} with {args.length} argument{if args.length == 1 then "" else "s"}"
  else
    let filled := (List.range k).reverse.foldl (fun s i => s.replace s!"#{i + 1}" args[i]!) t
    let rest := args.drop k
    .ok (if rest.isEmpty then paren filled else paren (" ".intercalate (paren filled :: rest)))

/-- Lean's constant for a Dedukti one: its source. -/
def constSrc (c : String) : T String := do
  let ctx ← read
  if let some n := ctx.base.get? c then
    if ctx.env.contains n then return nameSrc n
    throw s!"no Lean constant for {c}: {n} is not in the environment (not imported?)"
  if let some n := Informalize.leanName ctx.env c then return nameSrc n
  if (c.splitOn "UNDEFINED").length > 1 || (c.splitOn "UNRESOLVED").length > 1 then
    throw s!"not understood: {(c.replace "_UNDEFINED" "").take 60}"
  throw s!"no Lean constant for {c}{if (c.splitOn "__").length > 1 then " (in a module that is not imported?)" else ""}"

mutual
  partial def tr (e : Dk) : T String := do
    if let some n := numeral? e then return n
    match e with
    | .pi none a b =>
      return paren s!"{← tr a} → {← tr b}"
    | .pi (some x) a b =>
      return paren s!"∀ {x} : {← tr a}, {← withReader (fun c => { c with bound := x :: c.bound }) (tr b)}"
    | .lam x ty b =>
      let body ← withReader (fun c => { c with bound := x :: c.bound }) (tr b)
      match ty with
      | some t => return paren s!"fun ({x} : {← tr t}) => {body}"
      | none => return paren s!"fun {x} => {body}"
    | _ =>
    let (h, args) := e.spine
    match h, args with
    | .const "Elem", [.const "Set"] => choose ["Type", setOf]
    | .const "Elem", [a] => tr a
    | .const "Proof", [p] => tr p
    | .const "suchthat", [a, p] => do
      let (x, body) := match p with
        | .lam x _ b => (x, b)
        | _ => ("x", .app p (.const "x"))
      return s!"\{{x} : {← tr a} // {← withReader (fun c => { c with bound := x :: c.bound }) (tr body)}}"
    | .const c, [a, b] =>
      if c == "forall" || c == "exists" then quant c a b else app h args
    | _, _ => app h args
  /-- ∀ x : A, P and ∃ x : A, P; over a set `suchthat A Q`, with Q x as a hypothesis or a conjunct. -/
  partial def quant (q : String) (a p : Dk) : T String := do
    let sym := if q == "forall" then "∀" else "∃"
    let (x, body) := match p with
      | .lam x _ b => (x, b)
      | _ => ("x", .app p (.const "x"))
    let inner := withReader (fun c => { c with bound := x :: c.bound })
    match a.spine with
    | (.const "suchthat", [a', cond]) =>
      let c ← inner (tr (.app cond (.const x)))
      let b ← inner (tr body)
      let conn := if q == "forall" then "→" else "∧"
      return paren s!"{sym} {x} : {← tr a'}, {c} {conn} {b}"
    | _ => return paren s!"{sym} {x} : {← tr a}, {← inner (tr body)}"
  partial def app (h : Dk) (args : List Dk) : T String := do
    let ctx ← read
    match h with
    | .const c =>
      if !ctx.bound.contains c then
        if let some ts := ctx.templates.get? c then
          let t ← choose ts
          let as ← args.mapM tr
          match fill t as with
          | .ok s => return s
          | .error e => throw e
    | _ => pure ()
    let hs ← match h with
      | .const c => if ctx.bound.contains c then pure c else constSrc c
      | _ => tr h
    if args.isEmpty then return hs
    let as ← args.mapM tr
    return paren (" ".intercalate (hs :: as))
end

/-- The binders in front of a type: (name, type) with the names of the anonymous
hypotheses made (h₁, h₂, ...); a set `suchthat A Q` gives x : A and a hypothesis Q x. -/
partial def binders (t : Dk) (k : Nat := 1) : List (String × Dk) × Dk :=
  match t with
  | .pi x a b =>
    let sub := "₀₁₂₃₄₅₆₇₈₉".toList
    let hname := "h" ++ String.ofList ((Nat.toDigits 10 k).map fun d => sub[d.toNat - '0'.toNat]!)
    match x, a.spine with
    | some x, (.const "Elem", [s]) =>
      match s.spine with
      -- a structure: G : Elem Group__structure is a type with an instance, (G : Type) [Group G]
      | (.const c, []) =>
        if c.endsWith "__structure" then
          let cls := (c.dropEnd "__structure".length).toString
          let (bs, r) := binders b k
          ((x, .const "Set") :: ("[inst]", .app (.const "Proof") (.app (.const cls) (.const x))) :: bs, r)
        else let (bs, r) := binders b k; ((x, a) :: bs, r)
      | (.const "suchthat", [s', cond]) =>
        -- x : Elem A, then the hypothesis Q x
        binders (.pi (some x) (.app (.const "Elem") s') (.pi none (.app (.const "Proof") (.app cond (.const x))) b)) k
      | _ => let (bs, r) := binders b k; ((x, a) :: bs, r)
    | some x, _ => let (bs, r) := binders b (if x.startsWith "_" then k + 1 else k)
                   ((if x.startsWith "_" then hname else x, a) :: bs, r)
    | none, _ => let (bs, r) := binders b (k + 1); ((hname, a) :: bs, r)
  | _ => ([], t)

/-- The source of a ∀ over the binders, translated in turn. -/
def binderSrc (bs : List (String × Dk)) : T (List String) := do
  let mut out := []
  let mut ctx ← read
  for (x, a) in bs do
    let s ← withReader (fun _ => ctx) (tr a)
    -- (an instance: [C G])
    out := out ++ [if x == "[inst]" then s!"[{s}]" else s!"({x} : {s})"]
    ctx := { ctx with bound := x :: ctx.bound }
  return out

/-- The variable y replaced by x. -/
partial def subst (y x : String) : Dk → Dk
  | .const c => if c == y then .const x else .const c
  | .app f a => .app (subst y x f) (subst y x a)
  | .pi z a b => .pi z (subst y x a) (if z == some y then b else subst y x b)
  | .lam z t b => .lam z (t.map (subst y x)) (if z == y then b else subst y x b)

/-- A judgement as Lean source: the type as a ∀ over its binders, and the
definiens (with the λs of the binders taken off), if any. -/
def jmtSrc (j : Jmt) : T (String × Option String × Nat) := do
  let (bs, res) := binders j.type
  let bsrc ← binderSrc bs
  let names := bs.map (·.1)
  let inCtx {α} (m : T α) : T α := withReader (fun c => { c with bound := names.reverse ++ c.bound }) m
  let resSrc ← inCtx (tr res)
  -- a set without a type of elements, "let A be a set", as Set α: α given first
  let bsrc := if bsrc.any (fun b => (b.splitOn setOf).length > 1) || (resSrc.splitOn setOf).length > 1
    then "{α : Type}" :: bsrc else bsrc
  let ty := if bsrc.isEmpty then resSrc
    else "∀ " ++ " ".intercalate bsrc ++ ", " ++ resSrc
  match j.dfn with
  | none => return (ty, none, bsrc.length)
  | some d =>
    -- the λs of the definiens bind the binders' variables: renamed to them
    let rec strip (d : Dk) (xs : List String) : Dk :=
      match d, xs with
      | .lam y _ b, x :: xs' => strip (subst y x b) xs'
      | d, _ => d
    -- (the variable y replaced by x)
    let body := strip d names
    return (ty, some (← inCtx (tr body)), bsrc.length)

/-! ## Elaboration and printing -/

/-- Elaborate a term of source `s`, with `expected` as its type if given; none if it
does not elaborate completely. -/
def elabSrc (s : String) (expected : Option Expr) : TermElabM (Except String Expr) := do
  match Parser.runParserCategory (← getEnv) `term s with
  | .error e => return .error s!"Lean cannot parse {s}: {e}"
  | .ok stx =>
    let saved ← saveState
    try
      let e ← Term.withoutErrToSorry do
        let e ← match expected with
          | some t => Term.elabTermEnsuringType stx t
          | none => Term.elabType stx
        Term.synthesizeSyntheticMVarsNoPostponing
        instantiateMVars e
      saved.restore
      if e.hasMVar || e.hasSorry then return .error s!"not determined: {s}"
      return .ok e
    catch ex =>
      saved.restore
      return .error s!"{← ex.toMessageData.toString}"

/-- The binders of a statement and its conclusion, printed by Lean: (p m : ℕ) (h₁ : ...). -/
def printStatement (n : Nat) (ty : Expr) : MetaM (String × String) := do
  withOptions (pp.funBinderTypes.set · true) <| forallBoundedTelescope ty (some n) fun xs concl => do
    -- (consecutive explicit binders of the same type grouped: (p m : ℕ))
    let mut groups : Array (Array String × String × BinderInfo) := #[]
    for x in xs do
      let d ← x.fvarId!.getDecl
      let t := toString (← ppExpr d.type)
      let n := d.userName.toString
      let bi := d.binderInfo
      groups := match groups.back? with
        | some (ns, t', bi') =>
          if t' == t && bi == bi' && bi != .instImplicit then groups.pop.push (ns.push n, t, bi)
          else groups.push (#[n], t, bi)
        | none => groups.push (#[n], t, bi)
    let bs := " ".intercalate (groups.toList.map fun (ns, t, bi) =>
      let ns := " ".intercalate ns.toList
      match bi with
      | .instImplicit => s!"[{t}]"
      | .implicit => s!"\{{ns} : {t}}"
      | .strictImplicit => s!"⦃{ns} : {t}⦄"
      | .default => s!"({ns} : {t})")
    return (bs, toString (← ppExpr concl))

/-- The definiens of a definition without the λs of its binders, printed by Lean. -/
def printBody (n : Nat) (body : Expr) : MetaM String := do
  lambdaBoundedTelescope body n fun _ b => return toString (← ppExpr b)

/-- The macros of the tables without arguments, from their LaTeX back to their names
(\mathbb{N} to \Natural), the longest first: those whose LaTeX is a command (begins
with a backslash), not a letter. -/
def contractions (ms : List (String × String)) : List (List Char × String) :=
  let cs := ms.filter (fun (_, body) => Informalize.arity body == 0 && body.startsWith "\\" &&
      body.length > 2 && !(body.contains '#'))
    |>.map fun (name, body) => (body.toList, name)
  cs.toArray.qsort (fun a b => a.1.length > b.1.length) |>.toList

/-- The text with the LaTeX of the macros contracted, in one pass from left to right;
not where the LaTeX ends in a letter that the text continues with a letter (\in in \int). -/
def contract (cs : List (List Char × String)) (s : String) : String :=
  let rec go (fuel : Nat) (acc : List Char) (r : List Char) : List Char :=
    match fuel, r with
    | 0, _ => acc.reverse ++ r
    | _, [] => acc.reverse
    | f + 1, c :: rest =>
      let hit := if c != '\\' then none else cs.find? fun (body, _) =>
        body.isPrefixOf r && !((body.getLast?.any Char.isAlpha) && ((r.drop body.length).head?.any Char.isAlpha))
      match hit with
      | some (body, name) => go f ((name ++ " ").toList.reverse ++ acc) (r.drop body.length)
      | none => go f (c :: acc) rest
  String.ofList (go (s.length + 1) [] s.toList)

/-- The server's parses of `text` as Dedukti judgements. -/
def parse (text entries : String) (opts : Options) : IO (List String) := do
  let tmp := (← IO.getEnv "TMPDIR").getD "/tmp"
  let base : System.FilePath := tmp ++ s!"/formalize-{← IO.monoNanosNow}"
  -- one line: the parser reads the text line by line
  IO.FS.writeFile (base.addExtension "tex") (" ".intercalate ((text.splitOn "\n").map strip) ++ "\n")
  IO.FS.writeFile (base.addExtension "dkgf") entries
  let out ← IO.Process.output {
    cmd := "curl"
    args := #["-s", "--max-time", "60", "-w", "\n%{http_code}",
              s!"{informalize.server.get opts}/run",
              "--data-urlencode", "format=tex",
              "--data-urlencode", s!"args=-to-formalism=dedukti -from-lang={informalize.lang.get opts}",
              "--data-urlencode", s!"symboltables={",".intercalate Informalize.tables}",
              "--data-urlencode", s!"input@{base.addExtension "tex"}",
              "--data-urlencode", s!"entries@{base.addExtension "dkgf"}"] }
  IO.FS.removeFile (base.addExtension "tex")
  IO.FS.removeFile (base.addExtension "dkgf")
  if out.exitCode != 0 then
    throw <| IO.userError s!"no answer from {informalize.server.get opts} (curl: {out.exitCode}); is RunInformath -server running?"
  let lines := out.stdout.splitOn "\n"
  let code := strip lines.getLast!
  let body := "\n".intercalate lines.dropLast
  if code != "200" then
    throw <| IO.userError s!"the server answered {code}:\n{body}"
  -- (the same reading can come from several parses)
  return (body.splitOn "\n").map strip |>.filter (fun l => !l.isEmpty && !l.startsWith "#") |>.eraseDups

/-! ## Names of theorems, made from their statements

Mathlib's convention (https://leanprover-community.github.io/contribute/naming.html):
the conclusion read from left to right, the operations and relations by their names
(`m = 1 ∨ m = p` is `eq_one_or_eq`), the predicates by their last component in lower
camel case (`Nat.Prime` is `prime`), the variables left out; then `_of_` and each
hypothesis. -/

/-- The words of the infix operations and relations, and of some constants. -/
def opWords : List (Name × String × Bool) :=
  -- (constant, word, whether infix: the word between its two explicit arguments)
  [(``Eq, "eq", true), (``Ne, "ne", true), (``LT.lt, "lt", true), (``LE.le, "le", true),
   (``GT.gt, "gt", true), (``GE.ge, "ge", true), (``Dvd.dvd, "dvd", true),
   (``Or, "or", true), (``And, "and", true), (``Iff, "iff", true), (``Not, "not", false),
   (``HAdd.hAdd, "add", true), (``HMul.hMul, "mul", true), (``HSub.hSub, "sub", true),
   (``HDiv.hDiv, "div", true), (``HPow.hPow, "pow", true), (``HSMul.hSMul, "smul", true),
   (``Neg.neg, "neg", false), (``Inv.inv, "inv", false),
   (``Membership.mem, "mem", true), (``HasSubset.Subset, "subset", true),
   (``HasSSubset.SSubset, "ssubset", true), (``Inter.inter, "inter", true),
   (``Union.union, "union", true), (``SDiff.sdiff, "sdiff", true),
   (`HasCompl.compl, "compl", false), (``Exists, "exists", false),
   (``True, "true", false), (``False, "false", false)]

/-- A constant's word: Nat.Prime is prime, IsSquare is isSquare. -/
def constWord (c : Name) : String :=
  match c with
  | .str _ s => match s.toList with
    | ch :: rest => String.ofList (ch.toLower :: rest)
    | [] => s
  | _ => c.toString

partial def exprWords (e : Expr) : MetaM (List String) := do
  let e ← instantiateMVars e
  match e with
  | .fvar _ | .bvar _ | .sort _ => return []
  | .mdata _ b => exprWords b
  | .lit (.natVal n) => return [numberWord n]
  | .forallE n t b bi =>
    if b.hasLooseBVars then
      withLocalDecl n bi t fun x => do return "forall" :: (← exprWords (b.instantiate1 x))
    else return (← exprWords b) ++ "of" :: (← exprWords t)
  | .lam n t b bi => withLocalDecl n bi t fun x => exprWords (b.instantiate1 x)
  | _ =>
    let f := e.getAppFn
    let args := e.getAppArgs
    let some c := f.constName? | return (← args.toList.mapM exprWords).flatten
    -- numerals: OfNat.ofNat α n _
    if c == ``OfNat.ofNat && args.size ≥ 2 then
      if let .lit (.natVal n) := args[1]!.consumeMData then return [numberWord n]
    -- the explicit arguments only
    let info ← getFunInfoNArgs f args.size
    let expl := (args.toList.zip (info.paramInfo.toList.map (·.isExplicit) ++ List.replicate args.size true)).filter (·.2)
      |>.map (·.1)
    -- the lattice operations on sets as the set operations (A ∩ B ⊆ A is min and ≤)
    let onSets ← match expl with
      | a :: _ => do
        let t ← whnfR (← inferType a)
        pure (t.isAppOf `Set || t.isAppOf `Finset)
      | [] => pure false
    let setWord? : Option String := if !onSets then none else
      if c == ``Min.min then some "inter" else if c == ``Max.max then some "union"
      else if c == ``LE.le then some "subset" else if c == ``LT.lt then some "ssubset" else none
    if let some w := setWord? then
      if let [a, b] := expl then return (← exprWords a) ++ w :: (← exprWords b)
    -- commutativity and associativity: a * b = b * a, a * b * c = a * (b * c)
    if c == ``Eq && expl.length == 2 then
      let l := expl[0]!; let r := expl[1]!
      let op? (e : Expr) : Option (Name × Expr × Expr) :=
        match e.getAppFn.constName?, e.getAppArgs.toList.reverse with
        | some o, y :: x :: _ => if (opWords.find? (·.1 == o)).any (·.2.2) then some (o, x, y) else none
        | _, _ => none
      match op? l, op? r with
      | some (o, l1, l2), some (o', r1, r2) =>
        if o == o' then
          let w := ((opWords.find? (·.1 == o)).map (·.2.1)).getD "op"
          if l1.isFVar && l2.isFVar && l1 != l2 && r1 == l2 && r2 == l1 then return [w, "comm"]
          match op? l1, op? r2 with
          | some (o1, x, y), some (o2, y', z) =>
            if o1 == o && o2 == o && r1 == x && y' == y && z == l2 && x.isFVar && y.isFVar && z.isFVar then
              return [w, "assoc"]
          | _, _ => pure ()
      | _, _ => pure ()
    match opWords.find? (·.1 == c) with
    | some (_, w, true) =>
      match expl with
      | [a, b] => return (← exprWords a) ++ w :: (← exprWords b)
      | _ => return w :: (← expl.mapM exprWords).flatten
    | some (_, w, false) => return w :: (← expl.mapM exprWords).flatten
    | none => return constWord c :: (← expl.mapM exprWords).flatten
where
  numberWord (n : Nat) : String :=
    match n with
    | 0 => "zero" | 1 => "one" | 2 => "two"
    | n => toString n

/-- A theorem's name from its statement, of whose binders the first `n` are its own:
the conclusion, then `of` and each hypothesis (the binders that are propositions). -/
def statementName (n : Nat) (ty : Expr) : MetaM String :=
  forallBoundedTelescope ty (some n) fun xs concl => do
    let mut ws ← exprWords concl
    for x in xs do
      let t ← inferType x
      if ← isProp t then
        ws := ws ++ "of" :: (← exprWords t)
    -- (at most 12 words)
    let ws' := (ws.filter (· != "")).take 12
    return if ws'.isEmpty then "unnamed" else "_".intercalate ws'

/-- A name for a statement that is not taken: `c`, else `c'`, `c''`, ...; and if `c`
is a constant with the same statement, it. -/
def freshName (c : String) (ty : Expr) : MetaM (String × Option Name) := do
  let env ← getEnv
  let mut c' := c
  let mut same := none
  for _ in [0:10] do
    let n := c'.toName
    match env.find? n with
    | none => break
    | some ci =>
      -- (the statement an instance of the constant's: its conclusion, with its
      -- arguments as metavariables, unifies with the statement's)
      if same.isNone && !(ci matches .defnInfo _) then
        let ok ← try forallTelescope ty fun _ concl => withNewMCtxDepth do
            let (_, _, t') ← forallMetaTelescopeReducing (← inferType (← mkConstWithFreshMVarLevels n))
            isDefEq t' concl
          catch _ => pure false
        if ok then same := some n
      c' := c' ++ "'"
  return (c', same)

/-- A reading that Lean accepts: its declaration as source, and what makes it unique. -/
structure Result where
  src : String
  key : Expr
  /-- an existing constant with the same statement -/
  same : Option Name := none

/-- The reading `j` as a Lean declaration, if it elaborates. -/
def formalizeJmt (ctx : Ctx) (j : Jmt) (name : Option String) : TermElabM (List (Except String Result)) :=
  ((jmtSrc j).run ctx).mapM fun
  | .error e => return .error e
  | .ok (tySrc, dfnSrc, nbinders) => do
    match ← elabSrc tySrc none with
    | .error e => return .error e
    | .ok ty =>
      let (bs, concl) ← printStatement nbinders ty
      let bs := if bs.isEmpty then "" else " " ++ bs
      match dfnSrc with
      | none =>
        unless ← isProp ty do return .error s!"not a proposition: {tySrc}"
        -- the name given, else made from the statement (informalize.names), else unnamed
        let (name, same) ← match name with
          | some n => pure (n, none)
          | none =>
            if informalize.names.get (← getOptions) then do
              freshName (← statementName nbinders ty) ty
            else pure ("unnamed", none)
        return .ok { src := s!"theorem {name}{bs} : {concl} := by\n  sorry", key := ty, same }
      | some d =>
        -- the definiens as a λ over the binders, against the type
        let (bnds, _) := binders j.type
        -- (the instances and α are introduced by the elaborator: implicit lambdas)
        let xs := bnds.map (·.1) |>.filter (· != "[inst]")
        let lam := if xs.isEmpty then d else "fun " ++ " ".intercalate xs ++ " => " ++ d
        match ← elabSrc lam (some ty) with
        | .error e => return .error e
        | .ok body =>
          let b ← printBody nbinders body
          let name := name.getD "unnamed"
          return .ok { src := s!"def {name}{bs} : {concl} :=\n  {b}", key := mkApp ty body }

end Formalize

open ProofWidgets in
/-- `#formalize "text"`: the Lean statements of a text (a theorem, a definition) parsed
by a RunInformath server, as "Try this" suggestions that replace the command. A raw
string, `r"..."`, keeps LaTeX's backslashes single. `#formalize name "text"` names the
theorem (by default the label of the text, else a name made from the statement as
Mathlib's names are, `eq_one_or_eq_of_prime_of_dvd`, if `informalize.names`, else
`unnamed`). -/
elab "#formalize " id?:(ident)? text:str : command => do
  let opts ← getOptions
  let env ← getEnv
  let s := text.getString
  -- (only if there are any: with entries, the server builds the symbol table for the request)
  let hide := strip ((← Informalize.userEntries opts) ++ Informalize.envEntries env)
  let ms ← Informalize.macros hide opts
  let input := Formalize.contract (Formalize.contractions ms) s
  let parses ← Formalize.parse input hide opts
  if parses.isEmpty then
    throwError "the grammar does not parse the text{if input != s then s!" (as sent: {input})" else ""}"
  let (mapping, _) ← readMapping (informalize.dir.get opts : String)
  let base : Std.HashMap String Name := mapping.fold (fun m n c => m.insertIfNew c n) {}
  let templates ← Formalize.readTemplates (informalize.dir.get opts : String)
  let ctx : Formalize.Ctx := { env, base, templates }
  let mut results : Array Formalize.Result := #[]
  let mut failures : Array (String × String) := #[]
  for p in parses do
    match Formalize.parseJmt p with
    | .error e => failures := failures.push (p, s!"the Dedukti cannot be read: {e}")
    | .ok j =>
      -- the name of the command, else the label of the text, else (none) one made
      -- from the statement; a definition is named by what it defines
      let name : Option String := match id? with
        | some i => some i.getId.toString
        | none =>
          if j.dfn.isSome then some ((Informalize.leanName env j.name).map toString |>.getD j.name)
          else if j.name == "noLabel" then none else some j.name
      for r in ← liftTermElabM (Formalize.formalizeJmt ctx j name) do
        match r with
        | .ok r =>
          unless results.any (·.key == r.key) do results := results.push r
        | .error e => failures := failures.push (p, e)
  let doc := s!"/-- {strip s} -/\n"
  -- the failures grouped by their reason, with the number of readings and the first one
  let groups := failures.foldl (init := (#[] : Array (String × Nat × String))) fun acc (r, e) =>
    match acc.findIdx? (·.1 == e) with
    | some i => acc.modify i fun (e, k, r) => (e, k + 1, r)
    | none => acc.push (e, 1, r)
  let why := "\n".intercalate (groups.toList.map fun (e, k, r) =>
    s!"- {e} ({k} reading{if k == 1 then "" else "s"}, e.g. {r})")
  if results.isEmpty then
    throwError m!"none of the {parses.length} readings of the text is a Lean statement:\n{why}"
  -- the consistent readings first (the same word read as the same constant): those with
  -- fewer distinct constants; then those with more constants of this file (`informal`)
  let rank (r : Formalize.Result) : Nat × Nat :=
    let cs := r.key.getUsedConstants
    (cs.size, cs.size - (cs.filter (env.getModuleIdxFor? · |>.isNone)).size)
  let ranked := results.insertionSort fun a b => (rank a).1 < (rank b).1 || ((rank a).1 == (rank b).1 && (rank a).2 < (rank b).2)
  let stx ← getRef
  let suggestions := ranked.map fun r =>
    ({ suggestion := .string (doc ++ r.src), messageData? := some m!"{r.src}",
       toCodeActionTitle? := some fun _ => s!"Replace with: {(r.src.splitOn "\n").headD r.src}" } :
      Lean.Meta.Tactic.TryThis.Suggestion)
  liftCoreM <| Lean.Meta.Tactic.TryThis.addSuggestions stx suggestions
    (header := s!"{if results.size == 1 then "A Lean statement" else s!"{results.size} Lean statements (ambiguous: choose one)"} \
      from the {parses.length} reading{if parses.length == 1 then "" else "s"} of the text:")
  for r in ranked do
    if let some n := r.same then
      logInfo m!"{.ofConstName n} is already in the environment, with a statement that this one is \
        an instance of (as far as unification tells): the theorem may be there already"
  unless failures.isEmpty do
    logInfo m!"The translations that Lean does not accept ({failures.size}; a reading has several \
      when a constant has several templates in formalize.tsv), by the reason:\n{why}"
