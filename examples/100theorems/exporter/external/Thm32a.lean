import Mathlib
/-! Extracted by scripts/extract.py: the statement and its definitions; the proof is in the linked repository. -/

namespace FourColor

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L34
/-- A point of the real plane. -/
abbrev Point := ℝ × ℝ

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L37
/-- A region: a set of points.  Not required to be topologically nice. -/
abbrev Region := Set Point

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L41
/-- A map: a relation on points.  A *plain* map is a partial equivalence
relation, whose classes are its regions. -/
abbrev PlaneMap := Point → Region

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L44
/-- An open rectangle. -/
structure Rect where
  /-- Left edge. -/
  x₀ : ℝ
  /-- Right edge. -/
  x₁ : ℝ
  /-- Bottom edge. -/
  y₀ : ℝ
  /-- Top edge. -/
  y₁ : ℝ

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L55
/-- The region enclosed by a rectangle. -/
def Rect.toRegion (r : Rect) : Region :=
  {z | r.x₀ < z.1 ∧ z.1 < r.x₁ ∧ r.y₀ < z.2 ∧ z.2 < r.y₁}

instance : CoeFun Rect (fun _ => Point → Prop) := ⟨fun r z => z ∈ r.toRegion⟩

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L64
/-- A region is open when every point of it has a rectangle neighbourhood inside
it.  This is the reference's elementary definition. -/
def IsOpenRegion (r : Region) : Prop :=
  ∀ z ∈ r, ∃ u : Rect, z ∈ u.toRegion ∧ u.toRegion ⊆ r

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L68
/-- The closure of a region: points every open neighbourhood of which meets it. -/
def regionClosure (r : Region) : Region :=
  {z | ∀ u : Region, IsOpenRegion u → z ∈ u → (r ∩ u).Nonempty}

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L72
/-- A region is connected when it cannot be split by two open sets. -/
def IsConnectedRegion (r : Region) : Prop :=
  ∀ u v : Region, IsOpenRegion u → IsOpenRegion v → r ⊆ u ∪ v →
    (u ∩ r).Nonempty → (v ∩ r).Nonempty → (u ∩ v).Nonempty

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L118
/-- A plain map: a partial equivalence relation on points. -/
structure PlainMap (m : PlaneMap) : Prop where
  /-- Symmetry. -/
  symm : ∀ z₁ z₂, z₂ ∈ m z₁ → z₁ ∈ m z₂
  /-- Transitivity. -/
  trans : ∀ z₁ z₂, z₂ ∈ m z₁ → m z₂ ⊆ m z₁

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L125
/-- The region covered by a map. -/
def cover (m : PlaneMap) : Region := {z | z ∈ m z}

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L128
/-- Every region of `m₁` lies in a region of `m₂`. -/
def Submap (m₁ m₂ : PlaneMap) : Prop := ∀ z, m₁ z ⊆ m₂ z

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L131
/-- A map has at most `n` regions. -/
def AtMostRegions (n : ℕ) (m : PlaneMap) : Prop :=
  ∃ f : ℕ → Point, ∀ z ∈ cover m, ∃ i < n, z ∈ m (f i)

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L135
/-- A simple map: plain, with open connected regions. -/
structure SimpleMap (m : PlaneMap) : Prop where
  /-- The underlying plain map. -/
  plain : PlainMap m
  /-- Each region is open. -/
  isOpen : ∀ z, IsOpenRegion (m z)
  /-- Each region is connected. -/
  isConnected : ∀ z, IsConnectedRegion (m z)

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L153
/-- The common border of the regions of two points. -/
def border (m : PlaneMap) (z₁ z₂ : Point) : Region :=
  regionClosure (m z₁) ∩ regionClosure (m z₂)

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L157
/-- The map of regions whose closure contains a given point. -/
def cornerMap (m : PlaneMap) (z : Point) : PlaneMap :=
  fun z₁ => {z₂ | z₂ ∈ m z₁ ∧ z ∈ regionClosure (m z₁)}

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L161
/-- The points lying in the closure of at most two regions. -/
def notCorner (m : PlaneMap) : Region := {z | AtMostRegions 2 (cornerMap m z)}

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L165
/-- Two regions are adjacent when they are distinct and share a non-corner
border point. -/
def Adjacent (m : PlaneMap) (z₁ z₂ : Point) : Prop :=
  z₂ ∉ m z₁ ∧ (notCorner m ∩ border m z₁ z₂).Nonempty

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L170
/-- `k` is a colouring of `m`: a plain map covering the same points, refined by
`m`, that separates adjacent regions. -/
structure Coloring (m k : PlaneMap) : Prop where
  /-- The colouring is a plain map. -/
  plain : PlainMap k
  /-- It covers no more than `m`. -/
  cover_subset : cover k ⊆ cover m
  /-- Regions of `m` get a single colour. -/
  consistent : Submap m k
  /-- Adjacent regions get different colours. -/
  adjacent : ∀ z₁ z₂, Adjacent m z₁ z₂ → z₂ ∉ k z₁

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L181
/-- A map is colourable with `n` colours. -/
def ColorableWith (n : ℕ) (m : PlaneMap) : Prop :=
  ∃ k, Coloring m k ∧ AtMostRegions n k

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/RealPlane.lean#L189
/-- **The Four Colour Theorem**: every simple map of the real plane can be
coloured with four colours.  This is the goal of the development; the reference
derives it from `four_color_finite` by a compactness argument. -/
def FourColorTheorem : Prop := ∀ m : PlaneMap, SimpleMap m → ColorableWith 4 m

-- from: https://github.com/corun1024/4ct/blob/3db71e0a786a1f19be04c5266fe3d06fed216885/FourColor/Complete.lean#L43
/-- **The four colour theorem.**  Every planar map can be four-coloured. -/
theorem fourColorTheorem : FourColorTheorem := by sorry

end FourColor
