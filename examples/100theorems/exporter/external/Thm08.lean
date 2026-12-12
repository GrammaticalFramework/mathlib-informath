import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

namespace EuclideanGeometry

variable {V P : Type*}
  [NormedAddCommGroup V] [InnerProductSpace ℝ V] [hrank : Fact (Module.finrank ℝ V = 2)]
  [MetricSpace P] [NormedAddTorsor V P]

mutual

-- from: https://github.com/wwylele/Compass/blob/738da583822a43ffa8e6356b9f5629678cf700d7/Compass/ConstructiblePoint.lean#L41
/-- The predicate of a point being constructible from a given set of points. -/
inductive ConstructiblePoint [Fact (Module.finrank ℝ V = 2)] (initial : Set P) : P → Prop
/-- Any point that's already given is constructible. -/
| given (p : P) (h : p ∈ initial) : ConstructiblePoint initial p
/-- The intersection of two different lines is constructible. We don't require explicitly
require that the lines are not parallel, as it is already implied by the existence of the
intersection. -/
| twoLines (l₁ l₂ : AffineSubspace ℝ P)
    (hl₁ : ConstructibleLine initial l₁) (hl₂ : ConstructibleLine initial l₂)
    (h : l₁ ≠ l₂) (p : P) (hpl₁ : p ∈ l₁) (hpl₂ : p ∈ l₂) :
    ConstructiblePoint initial p
/-- The intersections of a line and a circle, if exist, are constructible. We don't
explicitly require the circle to be non-degenerate: circle with negative radius is ruled
out by the existence of the intersection; circle with zero radius is allowed but it doesn't
impact the formulation in a significant way. -/
| lineCircle (l : AffineSubspace ℝ P) (o : Sphere P)
    (hl : ConstructibleLine initial l) (ho : ConstructibleCircle initial o)
    (p : P) (hpl : p ∈ l) (hpo : p ∈ o) :
    ConstructiblePoint initial p
/-- The intersections of two different circls, if exist, are constructible. Similar to `lineCircle`,
we don't explicitly require the circles to be non-degenerate. -/
| twoCircles (o₁ o₂ : Sphere P)
    (ho₁ : ConstructibleCircle initial o₁) (ho₂ : ConstructibleCircle initial o₂)
    (h : o₁ ≠ o₂) (p : P) (hpo₁ : p ∈ o₁) (hpo₂ : p ∈ o₂) :
    ConstructiblePoint initial p

-- from: https://github.com/wwylele/Compass/blob/738da583822a43ffa8e6356b9f5629678cf700d7/Compass/ConstructiblePoint.lean#L68
/-- The preicate of a line being constructible from a given set of points. Only lines that
pass through two different points are constructible. -/
inductive ConstructibleLine [Fact (Module.finrank ℝ V = 2)] (initial : Set P) :
    AffineSubspace ℝ P → Prop
| twoPoints (p₁ p₂ : P) (hp₁ : ConstructiblePoint initial p₁) (hp₂ : ConstructiblePoint initial p₂)
    (h : p₁ ≠ p₂) (l : AffineSubspace ℝ P) (hp₁l : p₁ ∈ l) (hp₂l : p₂ ∈ l)
    (hrank : Module.finrank ℝ l.direction = 1) :
    ConstructibleLine initial l

-- from: https://github.com/wwylele/Compass/blob/738da583822a43ffa8e6356b9f5629678cf700d7/Compass/ConstructiblePoint.lean#L84
/-- The preicate of a circle being constructible from a given set of points. Only circles
whose center is constructible and contains another constructible point are constructible.
This definition is equivalent to the definition where the radius of circle is allowed to be
the length of any constructible segment (see
`EuclideanGeometry.ConstructibleCircle.centerRadius'`).

This definition allows circle with zero radius. It doesn't impact the set of constructible
objects in a significant way.
-/
inductive ConstructibleCircle [Fact (Module.finrank ℝ V = 2)] (initial : Set P) :
    Sphere P → Prop
| centerRadius (o : Sphere P) (r : P) (hcenter : ConstructiblePoint initial o.center)
    (hradius : ConstructiblePoint initial r) (h : r ∈ o) :
    ConstructibleCircle initial o

end

-- from: https://github.com/wwylele/Compass/blob/738da583822a43ffa8e6356b9f5629678cf700d7/Compass/Wiedijk8.lean#L91
/--
**The impossibility of trisecting the angle**

Trisecting an angle means that given any angle formed by three points, constructing another three
points (not necessarily distinct from the given ones) that form an angle that's $1/3$ of the given
one. The statement of the theorem is the negation of this. After pushing the negation into the
statement, we can equivalently say that there exists an angle formed by three points such that
for all angles we can construct, they are never $1/3$ of the given one. We then prove this by
showing $π / 3$ is such an angle, and one cannot construct an angle of $π / 9$ from it.
-/
theorem not_exist_angle_trisection :
    ¬ ∀ p₁ p₂ p₃ : P, p₁ ≠ p₂ → p₂ ≠ p₃ → p₁ ≠ p₃ →
    ∃ q₁ q₂ q₃ : P,
    ConstructiblePoint {p₁, p₂, p₃} q₁ ∧
    ConstructiblePoint {p₁, p₂, p₃} q₂ ∧
    ConstructiblePoint {p₁, p₂, p₃} q₃ ∧
    3 * ∠ q₁ q₂ q₃ = ∠ p₁ p₂ p₃ := by sorry

-- from: https://github.com/wwylele/Compass/blob/738da583822a43ffa8e6356b9f5629678cf700d7/Compass/Wiedijk8.lean#L289
/--
**The impossibility of doubling the cube**

Doubling the cube means that given any two points, constructing another two points
(not necessarily distinct from the given ones) such that the distance between the constructed
ones is `2 ^ (1/3)` times the distance between the given ones. The theorem is the negation of
this, which is that there exists a pair of given points, one cannot construct the desired pair
of points. We prove a slightly stronger version here, which is that for any pair of given points,
one cannot construct the desired pair of points.
-/
theorem not_exist_doubling_cube {a b : P} (h : a ≠ b) :
    ¬ ∃ c d : P, ConstructiblePoint {a, b} c ∧ ConstructiblePoint {a, b} d ∧
    dist c d ^ 3 = 2 * dist a b ^ 3 := by sorry

end EuclideanGeometry
