import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

namespace FourColor.RealPlane

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L65
/-- Coq `point`: a point of the real plane `ℝ × ℝ`. -/
structure Point where
  /-- The first (horizontal) coordinate. -/
  x : ℝ
  /-- The second (vertical) coordinate. -/
  y : ℝ

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L72
/-- Coq `region`: a set of points (a region in the common, not the topological, sense). -/
abbrev Region : Type := Point → Prop

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L76
/-- Coq `map`: a relation on points. For a plain map `m` (see `PlainMap`), `m z` is the region
of `m` that contains the point `z`. -/
abbrev Map : Type := Point → Region

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L80
/-- Coq `interval`: the open interval of `ℝ` with endpoints `lo` and `hi`
(Coq `Interval x y`). -/
structure Interval where
  /-- The (excluded) lower endpoint. -/
  lo : ℝ
  /-- The (excluded) upper endpoint. -/
  hi : ℝ

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L87
/-- Coq `rectangle`: the open rectangle `hspan × vspan` of `ℝ × ℝ`. -/
structure Rectangle where
  /-- The horizontal span. -/
  hspan : Interval
  /-- The vertical span. -/
  vspan : Interval

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L94
/-- Coq `in_interval`: the set of reals in the open interval `s`, i.e. `lo < t < hi`. -/
def inInterval (s : Interval) : ℝ → Prop :=
  fun t => s.lo < t ∧ t < s.hi

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L98
/-- Coq `in_rectangle`: the region covered by the open rectangle `rr`. -/
def inRectangle (rr : Rectangle) : Region :=
  fun z => inInterval rr.hspan z.x ∧ inInterval rr.vspan z.y

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L104
/-- Coq `union`: the union of two regions. -/
def union (r1 r2 : Region) : Region :=
  fun z => r1 z ∨ r2 z

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L108
/-- Coq `intersect`: the intersection of two regions. -/
def intersect (r1 r2 : Region) : Region :=
  fun z => r1 z ∧ r2 z

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L112
/-- Coq `nonempty`: the region `r` contains some point. -/
def NonemptyRegion (r : Region) : Prop :=
  ∃ z : Point, r z

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L116
/-- Coq `subregion`: the region `r1` is included in the region `r2`. -/
def Subregion (r1 r2 : Region) : Prop :=
  ∀ z : Point, r1 z → r2 z

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L120
/-- Coq `meet`: the regions `r1` and `r2` have a common point. -/
def Meet (r1 r2 : Region) : Prop :=
  NonemptyRegion (intersect r1 r2)

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L127
/-- Coq `plain_map`: `m` is a partial equivalence relation (symmetric and transitive, not
necessarily reflexive); its equivalence classes are the regions of the map `m`. -/
structure PlainMap (m : Map) : Prop where
  /-- Coq `map_sym`. -/
  map_sym : ∀ {z1 z2 : Point}, m z1 z2 → m z2 z1
  /-- Coq `map_trans`. -/
  map_trans : ∀ {z1 z2 : Point}, m z1 z2 → Subregion (m z2) (m z1)

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L134
/-- Coq `cover`: the region covered by the map `m`, i.e. the points `z` with `m z z`. -/
def cover (m : Map) : Region :=
  fun z => m z z

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L138
/-- Coq `submap`: each region of `m1` is included in a region of `m2`. -/
def Submap (m1 m2 : Map) : Prop :=
  ∀ z : Point, Subregion (m1 z) (m2 z)

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L143
/-- Coq `at_most_regions`: the map `m` has at most `n` regions, i.e. every point covered by `m`
lies in the region of one of the points `f 0`, ..., `f (n - 1)`, for some `f`. -/
def AtMostRegions (n : ℕ) (m : Map) : Prop :=
  ∃ f : ℕ → Point, ∀ z : Point, cover m z → ∃ i : ℕ, i < n ∧ m (f i) z

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L150
/-- Coq `open`: the region `r` is open, i.e. each point of `r` lies in an open rectangle that is
included in `r`. -/
def Open (r : Region) : Prop :=
  ∀ z : Point, r z → ∃ u : Rectangle, inRectangle u z ∧ Subregion (inRectangle u) r

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L155
/-- Coq `closure`: the topological closure of the region `r`, i.e. the points all of whose open
neighborhoods meet `r`. -/
def closure (r : Region) : Region :=
  fun z => ∀ u : Region, Open u → u z → Meet r u

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L160
/-- Coq `connected`: the region `r` is connected, i.e. any two open sets that cover `r` and both
meet `r` must meet. -/
def Connected (r : Region) : Prop :=
  ∀ u v : Region, Open u → Open v → Subregion r (union u v) →
    Meet u r → Meet v r → Meet u v

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L165
/-- Coq `simple_map`: a plain map whose regions are open and connected. -/
structure SimpleMap (m : Map) : Prop extends PlainMap m where
  /-- Coq `simple_map_open`. -/
  simple_map_open : ∀ z : Point, Open (m z)
  /-- Coq `simple_map_connected`. -/
  simple_map_connected : ∀ z : Point, Connected (m z)

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L180
/-- Coq `border`: the common border of the regions of `z1` and `z2` in `m`, i.e. the
intersection of their closures. -/
def border (m : Map) (z1 z2 : Point) : Region :=
  intersect (closure (m z1)) (closure (m z2))

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L184
/-- Coq `corner_map`: the restriction of `m` to the regions whose closure contains `z`. -/
def cornerMap (m : Map) (z : Point) : Map :=
  fun z1 z2 => m z1 z2 ∧ closure (m z1) z

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L188
/-- Coq `not_corner`: the points that belong to the closure of at most two regions of `m`. -/
def notCorner (m : Map) : Region :=
  fun z => AtMostRegions 2 (cornerMap m z)

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L193
/-- Coq `adjacent`: `z1` and `z2` lie in different regions of `m` whose common border contains a
point that is not a corner. -/
def Adjacent (m : Map) (z1 z2 : Point) : Prop :=
  ¬ m z1 z2 ∧ Meet (notCorner m) (border m z1 z2)

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L199
/-- Coq `coloring`: `k` is a coloring of `m`. The color classes are the regions of the plain map
`k`; `k` covers the same points as `m`, each region of `m` lies in a single color class, and
points of adjacent regions of `m` get different colors. -/
structure Coloring (m k : Map) : Prop extends PlainMap k where
  /-- Coq `coloring_cover`. -/
  coloring_cover : Subregion (cover k) (cover m)
  /-- Coq `coloring_consistent`. -/
  coloring_consistent : Submap m k
  /-- Coq `coloring_adjacent`. -/
  coloring_adjacent : ∀ {z1 z2 : Point}, Adjacent m z1 z2 → ¬ k z1 z2

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Challenge.lean#L208
/-- Coq `colorable_with`: the map `m` has a coloring with at most `n` colors. -/
def ColorableWith (n : ℕ) (m : Map) : Prop :=
  ∃ k : Map, Coloring m k ∧ AtMostRegions n k

-- from: https://github.com/RBarish-UTokyo/FourColorTheorem-Lean4/blob/20fa34599f5189dd569d96dd22f306c94ab1c446/Solution.lean#L29
/-- **The Four Color Theorem** (Coq `four_color` in `fourcolor.v`): every simple map of the real
plane has a coloring with at most four colors in which adjacent regions have different colors. -/
theorem four_color (m : Map) (h : SimpleMap m) : ColorableWith 4 m := by sorry

end FourColor.RealPlane
