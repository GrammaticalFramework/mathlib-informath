# The round trip of NLG and semantics over mathlib-informath

Made by roundtrip-check.py with RunInformath -check-nlg-semantics (Informath doc/nlg-and-semantics.md, doc/nlg-semantics-check.md).

## Statements

9080 judgements: 9075 with MathCore trees, 0 without (no annotation), 4 given up (time limit or failure).

529982 variants; 54 lost, in 7 judgements (6 of them in the default output).

| stage | variants | exact | same hypotheses | equivalent | lost |
|---|---:|---:|---:|---:|---:|
| flatten (passes 1-5) | 32750 | 2737 | 29999 | 0 | 14 |
| aggregate | 27916 | 174 | 23486 | 4246 | 10 |
| variations | 438502 | 6491 | 176416 | 255577 | 18 |
| letDeclared (default output) | 24651 | 2077 | 19347 | 3217 | 10 |
| negated, implied, scoped | 701 | 18 | 592 | 91 | 0 |
| bulletLists (-bullet-lists) | 2059 | 40 | 1486 | 532 | 1 |
| varless | 3337 | 0 | 2047 | 1289 | 1 |
| insitu | 17 | 0 | 17 | 0 | 0 |
| collectivize | 49 | 3 | 42 | 4 | 0 |
| **all** | 529982 | 11540 | 253432 | 264956 | 54 |

### By the first normalization step that makes t and the semantics of t' equal

| step | variants |
|---|---:|
| connectives | 27000 |
| hypothesis variables | 197533 |
| exact | 11540 |
| hypotheses split and sorted | 112007 |
| coercions | 28740 |
| conclusion as hypotheses | 152853 |
| structure clauses | 96 |
| notation | 107 |
| distribution | 52 |
| lost | 54 |

### Where the lost ones differ

The head functions of the smallest subtrees where the normalized t and the normalized semantics of t' differ, with the variants, judgements and an example.

| t | semantics of t' | variants | judgements | example |
|---|---|---:|---:|---|
| `AdjProp` | `Adj2Prop` | 25 | 5 | ZMod__val_ofNat |
| `AdjProp` | `AppProp` | 20 | 1 | PseudoMetricSpace__mk |
| `AdjNounNoun` | `complex_Noun` | 6 | 1 | ContinuousAt__cexp |
| `Lt_Adj2` | `Geq_Adj2` | 3 | 1 | ZMod__val_ofNat_of_lt |

### Modules with most judgements with lost variants

| module | judgements |
|---|---:|
| Mathlib.Algebra.Polynomial.Basic | 2 |
| Mathlib.Data.ZMod.Basic | 2 |
| Mathlib.Topology.Compactness.Compact | 1 |
| Mathlib.Analysis.SpecialFunctions.Exp | 1 |
| Mathlib.Topology.MetricSpace.Pseudo.Defs | 1 |

### Examples of lost variants

* `ZMod__val_ofNat` (flatten (passes 1-5); `AdjProp` / `Adj2Prop`): ZMod__val_ofNat . let $ n $ be an element of $ \Natural $ . let $ a $ be an element of $ \Natural $ . assume that $ a $ is greater than or equal to two ( &+ $ &+ _ &+ $ &+ ) . then the canonical representative of $ \mathrm{OfNat\_\_ofNat} ( a ) $ is equal to $ \HModhModMACRoTK { \mathrm{OfNat\_\_ofNat} ( a ) } { n } $ . proof . let $ n $ be arbitrary . let $ a $ be arbitrary . let $ h $ be arbitra
* `ZMod__val_ofNat_of_lt` (flatten (passes 1-5); `Lt_Adj2` / `Geq_Adj2`): ZMod__val_ofNat_of_lt . let $ n $ be an element of $ \Natural $ . let $ a $ be an element of $ \Natural $ . assume that $ a $ is greater than or equal to two ( &+ $ &+ _ &+ $ &+ ) . assume that $ a $ is less than $ n $ ( &+ $ &+ \mathrm{han} &+ $ &+ ) . then the canonical representative of $ \mathrm{OfNat\_\_ofNat} ( a ) $ is equal to $ \mathrm{OfNat\_\_ofNat} ( a ) $ . proof . let $ n $ be arbitr
* `PseudoMetricSpace__mk` (flatten (passes 1-5); `AdjProp` / `AppProp`): definition . let $ X $ be a set . assume that for all elements $ x_{6} $ of $ X $ , $ \DistdistMACRoYE { x_{6} } { x_{6} } = 0 $ ( &+ $ &+ \mathrm{dist\_self} &+ $ &+ ) . assume that for all elements $ x_{5} $ of $ X $ , for all elements $ y_{3} $ of $ X $ , $ \DistdistMACRoYE { x_{5} } { y_{3} } = \DistdistMACRoYE { y_{3} } { x_{5} } $ ( &+ $ &+ \mathrm{dist\_comm} &+ $ &+ ) . assume that for all
* `ContinuousAt__cexp` (flatten (passes 1-5); `AdjNounNoun` / `complex_Noun`): ContinuousAt__cexp . let $ X $ be a set . assume that $ X $ is a topological space ( &+ $ &+ _ &+ $ &+ ) . let $ f $ be a function from elements of $ X $ to complex numbers . let $ x $ be an element of $ X $ . assume that $ f $ is continuous at $ x $ ( &+ $ &+ h &+ $ &+ ) . then the function that maps $ y $ to $ \ComplexexpMACRoHV { f ( y ) } $ is continuous at $ x $ . proof . let $ X $ be arbitra

## Definitions

41247 judgements: 41139 with MathCore trees, 0 without (no annotation), 108 given up (time limit or failure).

343385 variants; 2323 lost, in 313 judgements (137 of them in the default output).

| stage | variants | exact | same hypotheses | equivalent | lost |
|---|---:|---:|---:|---:|---:|
| flatten (passes 1-5) | 99480 | 28049 | 70744 | 45 | 642 |
| letDeclared (default output) | 39724 | 11360 | 27648 | 422 | 294 |
| variations | 172343 | 22086 | 142953 | 6120 | 1184 |
| aggregate | 19664 | 1954 | 17267 | 320 | 123 |
| bulletLists (-bullet-lists) | 4483 | 162 | 4283 | 21 | 17 |
| collectivize | 146 | 3 | 104 | 0 | 39 |
| varless | 7040 | 0 | 6938 | 78 | 24 |
| negated, implied, scoped | 467 | 77 | 385 | 5 | 0 |
| insitu | 38 | 8 | 30 | 0 | 0 |
| **all** | 343385 | 63699 | 270352 | 7011 | 2323 |

### By the first normalization step that makes t and the semantics of t' equal

| step | variants |
|---|---:|
| exact | 63699 |
| connectives | 64064 |
| coercions | 109576 |
| notation | 1421 |
| distribution | 2939 |
| structure clauses | 1907 |
| hypothesis variables | 92334 |
| hypotheses split and sorted | 4468 |
| lost | 2323 |
| bound variables | 18 |
| conclusion as hypotheses | 636 |

### Where the lost ones differ

The head functions of the smallest subtrees where the normalized t and the normalized semantics of t' differ, with the variants, judgements and an example.

| t | semantics of t' | variants | judgements | example |
|---|---|---:|---:|---|
| `AdjNounNoun` | `complex_Noun` | 1403 | 238 | Complex__ofRealHom |
| `SuchThatKind` | `NounKind` | 511 | 44 | Complex__ofRealHom |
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
| `AdjNounNoun` | `natural_Noun` | 5 | 5 | WType__Nat_u3b1_ |
| `"B"` | `"F"` | 2 | 1 | MemTrivializationAtlas__structure |

### Modules with most judgements with lost variants

| module | judgements |
|---|---:|
| Mathlib.Basic.Complex.Basic | 11 |
| Mathlib.Analysis.Complex.Basic | 10 |
| Mathlib.Analysis.Complex.Trigonometric | 9 |
| Mathlib.NumberTheory.NumberField.CanonicalEmbedding.Basic | 8 |
| Mathlib.Analysis.SpecialFunctions.Elliptic.Weierstrass | 8 |
| Mathlib.Analysis.CStarAlgebra.GelfandNaimarkSegal | 8 |
| Mathlib.Analysis.Distribution.TemperedDistribution | 7 |
| Mathlib.NumberTheory.LSeries.HurwitzZetaEven | 7 |
| Mathlib.NumberTheory.NumberField.HeckeLFunction | 7 |
| Mathlib.Analysis.Complex.UnitDisc.Basic | 6 |
| Mathlib.NumberTheory.ModularForms.QExpansion | 6 |
| Mathlib.LinearAlgebra.Complex.Module | 5 |
| Mathlib.NumberTheory.LSeries.HurwitzZetaOdd | 5 |
| Mathlib.NumberTheory.NumberField.InfinitePlace.Embeddings | 5 |
| Mathlib.Data.W.Constructions | 5 |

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
* `Complex__ofRealHom` (flatten (passes 1-5); `SuchThatKind` / `NounKind`): definition . the complex is an element of $ \RingHomMACRoXV { \Real } { \ComplexMACRoCE } $ defined as $ \mathrm{RingHom\_\_mk} $ applied to $ \mathrm{MonoidHom\_\_mk} $ applied to $ \mathrm{OneHom\_\_mk} $ applied to the function that maps $ x $ to the natural inclusion of the real numbers into the complex numbers of $ x $ and $ \mathrm{Complex\_\_ofReal\_one} $ and $ \mathrm{Complex\_\_ofReal\_m
* `Complex__ofRealHom` (flatten (passes 1-5); `AdjNounNoun` / `complex_Noun`): definition . the complex is a ring homomorphism from $ \Real $ to the set of complex numbers defined as $ \mathrm{RingHom\_\_mk} $ applied to $ \mathrm{MonoidHom\_\_mk} $ applied to $ \mathrm{OneHom\_\_mk} $ applied to the function that maps $ x $ to the natural inclusion of the real numbers into the complex numbers of $ x $ and $ \mathrm{Complex\_\_ofReal\_one} $ and $ \mathrm{Complex\_\_ofReal\_
* `MemTrivializationAtlas__structure` (aggregate; `"B"` / `"F"`): definition . let $ B $ be a topological space such that for all elements $ b $ of $ B $ , $ E ( b ) $ is a topological space . then a trivialization in the atlas is a topological space $ F $ with a local trivialization $ e $ of $ \mathrm{Bundle\_\_TotalSpace\_\_proj} $ with fiber $ F $ such that $ e $ is an element of the trivialization atlas of $ F $ and $ E $ .
* `CategoryTheory__MonoidalClosedFunctor__structure` (aggregate; `"C"` / `"D"`): definition . let $ C $ be a category such that $ C $ is a cartesian monoidal category and $ C $ is monoidal closed . then a monoidal closed functor is a category $ D $ with an element $ F $ of $ \CategoryTheoryFunctorMACRoBW { C } { D } $ such that for all elements $ A $ of $ C $ , the exponential comparison map of $ F $ and $ A $ is an isomorphism .
* `WType__Nat_u3b1_` (flatten (passes 1-5); `AdjNounNoun` / `natural_Noun`): definition . the natural numbers form a set .

