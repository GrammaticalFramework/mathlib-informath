# The round trip of NLG and semantics over mathlib-informath

Made by roundtrip-check.py with RunInformath -check-nlg-semantics (Informath doc/nlg-and-semantics.md, doc/nlg-semantics-check.md).

## Statements

9080 judgements: 9076 with MathCore trees, 0 without (no annotation), 3 given up (time limit or failure).

525681 variants; 48 lost, in 6 judgements (5 of them in the default output).

| stage | variants | exact | same hypotheses | equivalent | lost |
|---|---:|---:|---:|---:|---:|
| flatten (passes 1-5) | 32749 | 2727 | 30010 | 0 | 12 |
| aggregate | 26222 | 158 | 21818 | 4238 | 8 |
| variations | 435890 | 6464 | 174482 | 254926 | 18 |
| letDeclared (default output) | 24632 | 2074 | 19326 | 3224 | 8 |
| negated, implied, scoped | 701 | 18 | 592 | 91 | 0 |
| bulletLists (-bullet-lists) | 2058 | 40 | 1485 | 532 | 1 |
| varless | 3357 | 0 | 2059 | 1297 | 1 |
| insitu | 17 | 0 | 17 | 0 | 0 |
| collectivize | 55 | 6 | 45 | 4 | 0 |
| **all** | 525681 | 11487 | 249834 | 264312 | 48 |

### By the first normalization step that makes t and the semantics of t' equal

| step | variants |
|---|---:|
| connectives | 26166 |
| hypothesis variables | 195576 |
| exact | 11487 |
| hypotheses split and sorted | 111398 |
| coercions | 28156 |
| conclusion as hypotheses | 152603 |
| structure clauses | 96 |
| notation | 99 |
| distribution | 52 |
| lost | 48 |

### Where the lost ones differ

The head functions of the smallest subtrees where the normalized t and the normalized semantics of t' differ, with the variants, judgements and an example.

| t | semantics of t' | variants | judgements | example |
|---|---|---:|---:|---|
| `AdjProp` | `Adj2Prop` | 25 | 5 | ZMod__val_ofNat |
| `AdjProp` | `AppProp` | 20 | 1 | PseudoMetricSpace__mk |
| `Lt_Adj2` | `Geq_Adj2` | 3 | 1 | ZMod__val_ofNat_of_lt |

### Modules with most judgements with lost variants

| module | judgements |
|---|---:|
| Mathlib.Algebra.Polynomial.Basic | 2 |
| Mathlib.Data.ZMod.Basic | 2 |
| Mathlib.Topology.Compactness.Compact | 1 |
| Mathlib.Topology.MetricSpace.Pseudo.Defs | 1 |

### Examples of lost variants

* `ZMod__val_ofNat` (flatten (passes 1-5); `AdjProp` / `Adj2Prop`): ZMod__val_ofNat . let $ n $ and $ a $ be elements of $ \Natural $ . assume that $ a $ is greater than or equal to two ( &+ $ &+ _ &+ $ &+ ) . then the canonical representative of $ \mathrm{OfNat\_\_ofNat} ( a ) $ is equal to $ \HModhModMACRoTL { \mathrm{OfNat\_\_ofNat} ( a ) } { n } $ . proof . let $ n $ be arbitrary . let $ a $ be arbitrary . let $ h $ be arbitrary . by n . by a . by ZMod__val_na
* `ZMod__val_ofNat_of_lt` (flatten (passes 1-5); `Lt_Adj2` / `Geq_Adj2`): ZMod__val_ofNat_of_lt . let $ n $ and $ a $ be elements of $ \Natural $ . assume that $ a $ is greater than or equal to two ( &+ $ &+ _ &+ $ &+ ) . assume that $ a $ is less than $ n $ ( &+ $ &+ \mathrm{han} &+ $ &+ ) . then the canonical representative of $ \mathrm{OfNat\_\_ofNat} ( a ) $ is equal to $ \mathrm{OfNat\_\_ofNat} ( a ) $ . proof . let $ n $ be arbitrary . let $ a $ be arbitrary . let
* `PseudoMetricSpace__mk` (flatten (passes 1-5); `AdjProp` / `AppProp`): definition . let $ X $ be a set . assume that for all elements $ x_{7} $ of $ X $ , $ \DistdistMACRoYF { x_{7} } { x_{7} } = 0 $ ( &+ $ &+ \mathrm{dist\_self} &+ $ &+ ) . assume that for all elements $ x_{6} $ of $ X $ , for all elements $ y_{3} $ of $ X $ , $ \DistdistMACRoYF { x_{6} } { y_{3} } = \DistdistMACRoYF { y_{3} } { x_{6} } $ ( &+ $ &+ \mathrm{dist\_comm} &+ $ &+ ) . assume that for all

## Definitions

38959 judgements: 38855 with MathCore trees, 0 without (no annotation), 104 given up (time limit or failure).

297844 variants; 517 lost, in 43 judgements (4 of them in the default output).

| stage | variants | exact | same hypotheses | equivalent | lost |
|---|---:|---:|---:|---:|---:|
| flatten (passes 1-5) | 95002 | 26667 | 68209 | 45 | 81 |
| letDeclared (default output) | 38438 | 10957 | 27138 | 333 | 10 |
| variations | 137676 | 21724 | 111302 | 4346 | 304 |
| aggregate | 16099 | 1709 | 14070 | 225 | 95 |
| bulletLists (-bullet-lists) | 3621 | 162 | 3415 | 17 | 27 |
| collectivize | 112 | 3 | 109 | 0 | 0 |
| varless | 6407 | 0 | 6373 | 34 | 0 |
| negated, implied, scoped | 453 | 77 | 371 | 5 | 0 |
| insitu | 36 | 8 | 28 | 0 | 0 |
| **all** | 297844 | 61307 | 231015 | 5005 | 517 |

### By the first normalization step that makes t and the semantics of t' equal

| step | variants |
|---|---:|
| exact | 61307 |
| connectives | 63616 |
| coercions | 104704 |
| notation | 1837 |
| distribution | 3128 |
| structure clauses | 1907 |
| hypothesis variables | 58897 |
| lost | 517 |
| hypotheses split and sorted | 1305 |
| bound variables | 18 |
| conclusion as hypotheses | 608 |

### Where the lost ones differ

The head functions of the smallest subtrees where the normalized t and the normalized semantics of t' differ, with the variants, judgements and an example.

| t | semantics of t' | variants | judgements | example |
|---|---|---:|---:|---|
| `AdjProp` | `CoreExistProp` | 123 | 12 | LinearMap__IsSelfAdjoint |
| `NounKind` | `ClassKind` | 100 | 6 | CategoryTheory__Functor__IsLeftKanExtension__structure |
| `AdjProp` | `OrProp` | 72 | 5 | CategoryTheory__IsCofilteredOrEmpty |
| `FormulaProp` | `IdentProp` | 52 | 2 | GenContFract__IsEuler |
| `AdjProp` | `CoreAllProp` | 41 | 3 | MeasureTheory__IsFiniteMeasureOnCompacts |
| `"S"` | `"R"` | 40 | 1 | IsAbsoluteValue__structure |
| `Adj2Prop` | `CoreExistProp` | 38 | 2 | CategoryTheory__Biproduct__columnNonzeroOfIso |
| `Noun1Prop` | `CoreExistProp` | 23 | 4 | ConditionallyCompleteLinearOrderBot |
| `"U"` | `"V"` | 8 | 1 | Prefunctor__MapReverse__structure |
| `"C"` | `"D"` | 8 | 2 | CategoryTheory__MonoidalClosedFunctor__structure |
| `VerbProp` | `CoreAllProp` | 6 | 2 | CategoryTheory__Limits__HasColimitsOfSize |
| `AdjProp` | `Adj2Prop` | 4 | 2 | Nat__AtLeastTwo |
| `"B"` | `"F"` | 2 | 1 | MemTrivializationAtlas__structure |

### Modules with most judgements with lost variants

| module | judgements |
|---|---:|
| Mathlib.Topology.Bornology.BoundedOperation | 6 |
| Mathlib.CategoryTheory.Filtered.Basic | 4 |
| Mathlib.Topology.Bornology.Basic | 3 |
| Mathlib.CategoryTheory.Limits.HasLimits | 2 |
| Mathlib.Topology.Order.Bornology | 2 |
| Mathlib.Order.Interval.Finset.Defs | 2 |
| Mathlib.MeasureTheory.Group.Measure | 2 |
| Mathlib.Analysis.Analytic.Basic | 1 |
| Mathlib.CategoryTheory.Preadditive.Biproducts | 1 |
| Mathlib.CategoryTheory.Monoidal.Closed.Ideal | 1 |
| Mathlib.CategoryTheory.Functor.KanExtension.Basic | 1 |
| Mathlib.CategoryTheory.Limits.Sifted | 1 |
| Mathlib.CategoryTheory.Monoidal.Closed.Functor | 1 |
| Mathlib.Order.ConditionallyCompleteLattice.Defs | 1 |
| Mathlib.Algebra.ContinuedFractions.Euler | 1 |

### Examples of lost variants

* `Nat__AtLeastTwo` (flatten (passes 1-5); `AdjProp` / `Adj2Prop`): definition . let $ n $ be an element of $ \Natural $ . then we can say that $ n $ is greater than or equal to two .
* `ConditionallyCompleteLinearOrderBot` (flatten (passes 1-5); `Noun1Prop` / `CoreExistProp`): definition . let $ G $ be a set . then $ G $ is a conditionally complete linear order with a least element , if $ G $ is a conditionally complete linear order and there exists an element $ ⊥ $ of $ G $ such that for all elements $ a $ of $ G $ , $ ⊥ \leq a $ and $ \EqtMACRoTM { \SupSetsSupMACRoEK { \EmptyCollectionemptyCollectionMACRoVD } } { ⊥ } $ .
* `IsAbsoluteValue__structure` (aggregate; `"S"` / `"R"`): definition . let $ S $ be a semiring such that $ S $ is a partially ordered set . then an absolute value is a semiring $ R $ with a function $ f $ from $ R $ to $ S $ such that for all elements $ x $ of $ R $ , $ 0 \leq f ( x ) $ and $ \EqtMACRoTM { f ( x ) } { 0 } $ , if and only if $ \EqtMACRoTM { x } { 0 } $ and for all elements $ x $ and $ y $ of $ R $ , $ f ( x + y ) \leq f ( x ) + f ( y ) $ 
* `Prefunctor__MapReverse__structure` (aggregate; `"U"` / `"V"`): definition . let $ U $ be a quiver such that $ U $ has reverses . then a map reverse is a quiver $ V $ with an element $ r $ of $ \PrefunctorMACRoNH { U } { V } $ such that for all elements $ u $ and $ v $ of $ U $ , for all elements $ e $ of $ \QuiverHomMACRoBX { u } { v } $ , the image of the reverse of $ e $ under $ r $ is equal to the reverse of the image of $ e $ under $ r $ .
* `CategoryTheory__Limits__HasColimitsOfSize` (flatten (passes 1-5); `VerbProp` / `CoreAllProp`): definition . let $ C $ be a set . then $ C $ has colimits of every size , if $ C $ is a category and for all sets $ J $ , for all elements $ x $ of $ \mathrm{CategoryTheory\_\_Category} ( J ) $ , $ C $ has colimits of shape $ J $ .
* `CategoryTheory__Biproduct__columnNonzeroOfIso` (flatten (passes 1-5); `Adj2Prop` / `CoreExistProp`): definition . let $ s $ be an element of $ S $ . assume that the identity morphism of $ S_{1} ( s ) $ is distinct from $ 0 $ ( &+ $ &+ \mathrm{nz} &+ $ &+ ) . let $ f $ be an element of $ \QuiverHomMACRoBX { \CategoryTheoryLimitsbiproductMACRoQ { S_{1} } } { \CategoryTheoryLimitsbiproductMACRoQ { T_{1} } } $ . then the column nonzero of $ s $ and $ f $ is a truncation of $ \mathrm{PSigma} $ applied
* `CategoryTheory__IsCofilteredOrEmpty` (flatten (passes 1-5); `AdjProp` / `OrProp`): definition . let $ C $ be a set . then $ C $ is cofiltered or empty , if $ C $ is a category , for all elements $ X $ of $ C $ , for all elements $ Y $ of $ C $ , there exists an element $ W $ of $ C $ such that there exists an element $ x $ of $ \QuiverHomMACRoBX { W } { X } $ such that there exists an element $ x_{1} $ of $ \QuiverHomMACRoBX { W } { Y } $ such that $ \mathrm{True} $ and for all 
* `LinearMap__IsSelfAdjoint` (flatten (passes 1-5); `AdjProp` / `CoreExistProp`): definition . let $ B $ be a linear map from $ M $ to the set of linear maps from $ M $ to $ X $ . let $ f $ be a function from $ M $ to $ M $ . then $ B $ is self-adjoint with respect to a bilinear map , if $ \mathrm{LinearMap\_\_IsAdjointPair} ( B , B , f , f ) $ .
* `CategoryTheory__Functor__IsLeftKanExtension__structure` (aggregate; `NounKind` / `ClassKind`): definition . let $ C $ and $ H $ be categories . then a left Kan extension with respect to $ H $ is a category $ D $ with an element $ r $ of $ \CategoryTheoryFunctorMACRoBY { D } { H } $ and an element $ s $ of $ \QuiverHomMACRoBX { F } { ( \CategoryTheoryFunctorcompMACRoCC { L } { r } ) } $ such that $ \mathrm{CategoryTheory\_\_StructuredArrow\_\_IsUniversal} ( \mathrm{CategoryTheory\_\_Functor\
* `GenContFract__IsEuler` (flatten (passes 1-5); `FormulaProp` / `IdentProp`): definition . let $ g $ be a generalized continued fraction over $ K $ . then $ \mathrm{GenContFract\_\_IsEuler} ( g ) $ , if for all elements $ n $ of $ \Natural $ , for all elements $ x_{1} $ of $ K $ , for all elements $ x_{2} $ of $ K $ , if $ \EqtMACRoTM { \mathrm{Stream'\_\_Seq\_\_get?} ( \mathrm{GenContFract\_\_s} ( g ) , n ) } { \OptionsomeMACRoVM { \mathrm{GenContFract\_\_Pair\_\_mk} ( x_{
* `MeasureTheory__IsFiniteMeasureOnCompacts` (flatten (passes 1-5); `AdjProp` / `CoreAllProp`): definition . let $ x_{1} $ be a measure on $ X $ . then we can say that $ x_{1} $ is finite on every compact set .
* `MemTrivializationAtlas__structure` (aggregate; `"B"` / `"F"`): definition . let $ B $ be a topological space such that for all elements $ b $ of $ B $ , $ E ( b ) $ is a topological space . then a trivialization in the atlas is a topological space $ F $ with a local trivialization $ e $ of $ \mathrm{Bundle\_\_TotalSpace\_\_proj} $ with fiber $ F $ such that $ e $ is an element of the trivialization atlas of $ F $ and $ E $ .
* `CategoryTheory__MonoidalClosedFunctor__structure` (aggregate; `"C"` / `"D"`): definition . let $ C $ be a category such that $ C $ is a cartesian monoidal category and $ C $ is monoidal closed . then a monoidal closed functor is a category $ D $ with an element $ F $ of $ \CategoryTheoryFunctorMACRoBY { C } { D } $ such that for all elements $ A $ of $ C $ , the exponential comparison map of $ F $ and $ A $ is an isomorphism .

