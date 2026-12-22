# The round trip of NLG and semantics over mathlib-informath

Made by roundtrip-check.py with RunInformath -check-nlg-semantics (Informath doc/nlg-and-semantics.md, doc/nlg-semantics-check.md).

## Statements

9080 judgements: 9075 with MathCore trees, 0 without (no annotation), 4 given up (time limit or failure).

529982 variants; 48 lost, in 6 judgements (5 of them in the default output).

| stage | variants | exact | same hypotheses | equivalent | lost |
|---|---:|---:|---:|---:|---:|
| flatten (passes 1-5) | 32750 | 2737 | 30001 | 0 | 12 |
| aggregate | 27916 | 174 | 23488 | 4246 | 8 |
| variations | 438502 | 6491 | 176416 | 255577 | 18 |
| letDeclared (default output) | 24651 | 2077 | 19349 | 3217 | 8 |
| negated, implied, scoped | 701 | 18 | 592 | 91 | 0 |
| bulletLists (-bullet-lists) | 2059 | 40 | 1486 | 532 | 1 |
| varless | 3337 | 0 | 2047 | 1289 | 1 |
| insitu | 17 | 0 | 17 | 0 | 0 |
| collectivize | 49 | 3 | 42 | 4 | 0 |
| **all** | 529982 | 11540 | 253438 | 264956 | 48 |

### By the first normalization step that makes t and the semantics of t' equal

| step | variants |
|---|---:|
| connectives | 27002 |
| hypothesis variables | 197537 |
| exact | 11540 |
| hypotheses split and sorted | 112007 |
| coercions | 28740 |
| conclusion as hypotheses | 152853 |
| structure clauses | 96 |
| notation | 107 |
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

* `ZMod__val_ofNat` (flatten (passes 1-5); `AdjProp` / `Adj2Prop`): ZMod__val_ofNat . let $ n $ be an element of $ \Natural $ . let $ a $ be an element of $ \Natural $ . assume that $ a $ is greater than or equal to two ( &+ $ &+ _ &+ $ &+ ) . then the canonical representative of $ \mathrm{OfNat\_\_ofNat} ( a ) $ is equal to $ \HModhModMACRoTK { \mathrm{OfNat\_\_ofNat} ( a ) } { n } $ . proof . let $ n $ be arbitrary . let $ a $ be arbitrary . let $ h $ be arbitra
* `ZMod__val_ofNat_of_lt` (flatten (passes 1-5); `Lt_Adj2` / `Geq_Adj2`): ZMod__val_ofNat_of_lt . let $ n $ be an element of $ \Natural $ . let $ a $ be an element of $ \Natural $ . assume that $ a $ is greater than or equal to two ( &+ $ &+ _ &+ $ &+ ) . assume that $ a $ is less than $ n $ ( &+ $ &+ \mathrm{han} &+ $ &+ ) . then the canonical representative of $ \mathrm{OfNat\_\_ofNat} ( a ) $ is equal to $ \mathrm{OfNat\_\_ofNat} ( a ) $ . proof . let $ n $ be arbitr
* `PseudoMetricSpace__mk` (flatten (passes 1-5); `AdjProp` / `AppProp`): definition . let $ X $ be a set . assume that for all elements $ x_{6} $ of $ X $ , $ \DistdistMACRoYE { x_{6} } { x_{6} } = 0 $ ( &+ $ &+ \mathrm{dist\_self} &+ $ &+ ) . assume that for all elements $ x_{5} $ of $ X $ , for all elements $ y_{3} $ of $ X $ , $ \DistdistMACRoYE { x_{5} } { y_{3} } = \DistdistMACRoYE { y_{3} } { x_{5} } $ ( &+ $ &+ \mathrm{dist\_comm} &+ $ &+ ) . assume that for all

## Definitions

41247 judgements: 41139 with MathCore trees, 0 without (no annotation), 108 given up (time limit or failure).

343385 variants; 404 lost, in 35 judgements (5 of them in the default output).

| stage | variants | exact | same hypotheses | equivalent | lost |
|---|---:|---:|---:|---:|---:|
| flatten (passes 1-5) | 99480 | 28150 | 71233 | 45 | 52 |
| letDeclared (default output) | 39724 | 11380 | 27911 | 422 | 11 |
| variations | 172343 | 22145 | 143810 | 6127 | 261 |
| aggregate | 19664 | 1958 | 17319 | 320 | 67 |
| bulletLists (-bullet-lists) | 4483 | 162 | 4287 | 21 | 13 |
| collectivize | 146 | 3 | 143 | 0 | 0 |
| varless | 7040 | 0 | 6962 | 78 | 0 |
| negated, implied, scoped | 467 | 77 | 385 | 5 | 0 |
| insitu | 38 | 8 | 30 | 0 | 0 |
| **all** | 343385 | 63883 | 272080 | 7018 | 404 |

### By the first normalization step that makes t and the semantics of t' equal

| step | variants |
|---|---:|
| exact | 63883 |
| connectives | 64658 |
| coercions | 110000 |
| notation | 1827 |
| distribution | 3140 |
| structure clauses | 1907 |
| hypothesis variables | 92437 |
| hypotheses split and sorted | 4475 |
| lost | 404 |
| bound variables | 18 |
| conclusion as hypotheses | 636 |

### Where the lost ones differ

The head functions of the smallest subtrees where the normalized t and the normalized semantics of t' differ, with the variants, judgements and an example.

| t | semantics of t' | variants | judgements | example |
|---|---|---:|---:|---|
| `NounKind` | `ClassKind` | 100 | 6 | CategoryTheory__Functor__IsLeftKanExtension__structure |
| `AdjProp` | `OrProp` | 72 | 5 | CategoryTheory__IsCofilteredOrEmpty |
| `FormulaProp` | `IdentProp` | 52 | 2 | GenContFract__IsEuler |
| `AdjProp` | `CoreAllProp` | 41 | 3 | MeasureTheory__IsFiniteMeasureOnCompacts |
| `"S"` | `"R"` | 40 | 1 | IsAbsoluteValue__structure |
| `Adj2Prop` | `CoreExistProp` | 38 | 2 | CategoryTheory__Biproduct__columnNonzeroOfIso |
| `Noun1Prop` | `CoreExistProp` | 23 | 4 | ConditionallyCompleteLinearOrderBot |
| `AdjProp` | `Adj2Prop` | 9 | 4 | Nat__AtLeastTwo |
| `"U"` | `"V"` | 8 | 1 | Prefunctor__MapReverse__structure |
| `"C"` | `"D"` | 8 | 2 | CategoryTheory__MonoidalClosedFunctor__structure |
| `VerbProp` | `CoreAllProp` | 6 | 2 | CategoryTheory__Limits__HasColimitsOfSize |
| `AdjProp` | `CoreExistProp` | 5 | 2 | LinearMap__IsSelfAdjoint |
| `"B"` | `"F"` | 2 | 1 | MemTrivializationAtlas__structure |

### Modules with most judgements with lost variants

| module | judgements |
|---|---:|
| Mathlib.CategoryTheory.Filtered.Basic | 4 |
| Mathlib.CategoryTheory.Limits.HasLimits | 2 |
| Mathlib.Order.Interval.Finset.Defs | 2 |
| Mathlib.MeasureTheory.Group.Measure | 2 |
| Mathlib.Analysis.Analytic.Basic | 1 |
| Mathlib.Topology.Bornology.Basic | 1 |
| Mathlib.CategoryTheory.Preadditive.Biproducts | 1 |
| Mathlib.CategoryTheory.Monoidal.Closed.Ideal | 1 |
| Mathlib.CategoryTheory.Functor.KanExtension.Basic | 1 |
| Mathlib.CategoryTheory.Limits.Sifted | 1 |
| Mathlib.CategoryTheory.Monoidal.Closed.Functor | 1 |
| Mathlib.Logic.Function.CompTypeclasses | 1 |
| Mathlib.Order.ConditionallyCompleteLattice.Defs | 1 |
| Mathlib.Algebra.ContinuedFractions.Euler | 1 |
| Mathlib.Algebra.Lie.Graded | 1 |

### Examples of lost variants

* `Nat__AtLeastTwo` (flatten (passes 1-5); `AdjProp` / `Adj2Prop`): definition . let $ n $ be an element of $ \Natural $ . then we can say that $ n $ is greater than or equal to two .
* `ConditionallyCompleteLinearOrderBot` (flatten (passes 1-5); `Noun1Prop` / `CoreExistProp`): definition . let $ G $ be a set . then $ G $ is a conditionally complete linear order with a least element , if $ G $ is a conditionally complete linear order and there exists an element $ ⊥ $ of $ G $ such that for all elements $ a $ of $ G $ , $ ⊥ \leq a $ and $ \EqtMACRoTL { \SupSetsSupMACRoEI { \EmptyCollectionemptyCollectionMACRoVC } } { ⊥ } $ .
* `IsAbsoluteValue__structure` (aggregate; `"S"` / `"R"`): definition . let $ S $ be a semiring such that $ S $ is a partially ordered set . then an absolute value is a semiring $ R $ with a function $ f $ from $ R $ to $ S $ such that for all elements $ x $ of $ R $ , $ 0 \leq f ( x ) $ and $ \EqtMACRoTL { f ( x ) } { 0 } $ if and only if $ \EqtMACRoTL { x } { 0 } $ and for all elements $ x $ and $ y $ of $ R $ , $ f ( x + y ) \leq f ( x ) + f ( y ) $ an
* `Prefunctor__MapReverse__structure` (aggregate; `"U"` / `"V"`): definition . let $ U $ be a quiver such that $ U $ has reverses . then a map reverse is a quiver $ V $ with an element $ r $ of $ \PrefunctorMACRoNF { U } { V } $ such that for all elements $ u $ and $ v $ of $ U $ , for all elements $ e $ of $ \QuiverHomMACRoBV { u } { v } $ , the image of the reverse of $ e $ under $ r $ is equal to the reverse of the image of $ e $ under $ r $ .
* `CategoryTheory__Limits__HasColimitsOfSize` (flatten (passes 1-5); `VerbProp` / `CoreAllProp`): definition . let $ C $ be a set . then $ C $ has colimits of every size , if $ C $ is a category and for all sets $ J $ , for all elements $ D $ of $ \mathrm{CategoryTheory\_\_Category} ( J ) $ , $ C $ has colimits of shape $ J $ .
* `CategoryTheory__IsCofilteredOrEmpty` (flatten (passes 1-5); `AdjProp` / `OrProp`): definition . let $ C $ be a set . then $ C $ is cofiltered or empty , if $ C $ is a category , for all elements $ X $ of $ C $ , for all elements $ Y $ of $ C $ , there exists an element $ W $ of $ C $ such that there exists an element $ x $ of $ \QuiverHomMACRoBV { W } { X } $ such that there exists an element $ x_{1} $ of $ \QuiverHomMACRoBV { W } { Y } $ such that $ \mathrm{True} $ and for all 
* `CategoryTheory__Biproduct__columnNonzeroOfIso` (flatten (passes 1-5); `Adj2Prop` / `CoreExistProp`): definition . let $ s $ be an element of $ S $ . assume that the identity morphism of $ S_{1} ( s ) $ is distinct from $ 0 $ ( &+ $ &+ \mathrm{nz} &+ $ &+ ) . let $ f $ be an element of $ \QuiverHomMACRoBV { \CategoryTheoryLimitsbiproductMACRoP { S_{1} } } { \CategoryTheoryLimitsbiproductMACRoP { T_{1} } } $ . then the column nonzero of $ s $ and $ f $ is a truncation of $ \mathrm{PSigma} $ applied
* `LinearMap__IsSelfAdjoint` (flatten (passes 1-5); `AdjProp` / `CoreExistProp`): definition . let $ B $ be a linear map from $ M $ to the set of linear maps from $ M $ to $ X $ . let $ f $ be a function from $ M $ to $ M $ . then $ B $ is self-adjoint with respect to a bilinear map , if $ \mathrm{LinearMap\_\_IsAdjointPair} ( B , B , f , f ) $ .
* `CategoryTheory__Functor__IsLeftKanExtension__structure` (aggregate; `NounKind` / `ClassKind`): definition . let $ C $ and $ H $ be categories . then a left Kan extension with respect to $ H $ is a category $ D $ with an element $ r $ of $ \CategoryTheoryFunctorMACRoBW { D } { H } $ and an element $ s $ of $ \QuiverHomMACRoBV { F } { ( \CategoryTheoryFunctorcompMACRoCA { L } { r } ) } $ such that $ \mathrm{CategoryTheory\_\_StructuredArrow\_\_IsUniversal} ( \mathrm{CategoryTheory\_\_Functor\
* `GenContFract__IsEuler` (flatten (passes 1-5); `FormulaProp` / `IdentProp`): definition . let $ g $ be a generalized continued fraction over $ K $ . then $ \mathrm{GenContFract\_\_IsEuler} ( g ) $ , if for all elements $ n $ of $ \Natural $ , for all elements $ x $ of $ K $ , for all elements $ x_{1} $ of $ K $ , if $ \EqtMACRoTL { \mathrm{Stream'\_\_Seq\_\_get?} ( \mathrm{GenContFract\_\_s} ( g ) , n ) } { \OptionsomeMACRoVL { \mathrm{GenContFract\_\_Pair\_\_mk} ( x , x_{
* `MeasureTheory__IsFiniteMeasureOnCompacts` (flatten (passes 1-5); `AdjProp` / `CoreAllProp`): definition . let $ \mu $ be a measure on $ X $ . then we can say that $ \mu $ is finite on every compact set .
* `MemTrivializationAtlas__structure` (aggregate; `"B"` / `"F"`): definition . let $ B $ be a topological space such that for all elements $ b $ of $ B $ , $ E ( b ) $ is a topological space . then a trivialization in the atlas is a topological space $ F $ with a local trivialization $ e $ of $ \mathrm{Bundle\_\_TotalSpace\_\_proj} $ with fiber $ F $ such that $ e $ is an element of the trivialization atlas of $ F $ and $ E $ .
* `CategoryTheory__MonoidalClosedFunctor__structure` (aggregate; `"C"` / `"D"`): definition . let $ C $ be a category such that $ C $ is a cartesian monoidal category and $ C $ is monoidal closed . then a monoidal closed functor is a category $ D $ with an element $ F $ of $ \CategoryTheoryFunctorMACRoBW { C } { D } $ such that for all elements $ A $ of $ C $ , the exponential comparison map of $ F $ and $ A $ is an isomorphism .

