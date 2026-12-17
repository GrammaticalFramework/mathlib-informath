/- Examples of #formalize (Formalize.lean): text parsed by a RunInformath server into
Lean statements, offered as "Try this" suggestions. Run from the project's directory:

    lake env lean informalize/FormalizeExample.lean

with a RunInformath server that has the project's tables in its menu (informalize/README.md).
A raw string r"..." keeps LaTeX's backslashes single. -/
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Topology.Instances.Real.Lemmas
import Formalize

-- the server: http://localhost:8080 by default, or
-- set_option informalize.server "http://localhost:8094"

-- names made from the statements: eq_one_or_eq_of_prime_of_dvd, ...
-- (set_option informalize.names false: unnamed)

-- ambiguous: Nat.Prime and Prime (both elaborate); the other 34 readings are dropped
#formalize r"Let $p, m \in \mathbb{N}$ such that $p$ is prime and $m$ divides $p$. Then $m = 1$ or $m = p$."

-- a function from ℝ to ℝ, a Mathlib predicate
#formalize r"Let $f$ be a function from $\mathbb{R}$ to $\mathbb{R}$. Then $f$ is continuous."

-- "a set" as Set α
#formalize r"Let $A$ and $B$ be sets. Then $A \cap B \subseteq A$."

-- a structure: a type with an instance
#formalize r"Let $G$ be a commutative group. Let $a$ and $b$ be elements of $G$. Then $a b = b a$."

-- a definition, named by the command
#formalize myEven r"Let $n \in \mathbb{Z}$. We say that $n$ is even if there exists an integer $k$ such that $n = 2 k$."

-- a constant of this file, by its `informal` entry
def IsSquare' (n : ℕ) : Prop := ∃ m, m * m = n
informal IsSquare' : "#1 is a square"

#formalize r"Let $n \in \mathbb{N}$. If $n$ is a square, then $n ^ {2}$ is a square."

-- commutativity: add_comm, which is in Mathlib already (said in the infoview); add_comm'' offered
#formalize r"Let $a, b \in \mathbb{N}$. Then $a + b = b + a$."
