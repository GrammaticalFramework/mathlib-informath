# The words of the Mathlib entries, for review

Made by `scripts/word-review.py` (Informath 7260a7b). The words of Informath's grammar that the
symbol table entries of mathlib-informath use (1898 words), each in a small sentence in every
language, sorted by how often Mathlib's statements use the constants whose entries contain
them. The 600 most used are below; all of them are in [word-review.tsv](word-review.tsv),
which GitHub shows as a searchable table.

**Most in need of review** are the linearizations that Claude wrote, marked in the last
column with their language (FR, DE, CS, SV, EN): agents wrote them in one pass, from the
English word and the function name, without a native speaker. A word with no mark there
is defined by hand, or in no language-specific line at all (prepositions and proper names
come from shared functors and the RGL). Corrections go to the
word modules of [Informath](https://github.com/GrammaticalFramework/informath/tree/main/grammars)
(`WikidataWordsGer.gf`, `MathlibFre.gf`, ...; the function name finds the line).

| | English | French | German | Czech | Swedish |
|---|---:|---:|---:|---:|---:|
| words written by Claude | 615 | 1405 | 1520 | 1788 | 604 |
| words missing | 0 | 27 | 6 | 4 | 1057 |

| # | word | uses | example | English | French | German | Czech | Swedish | by Claude |
|---:|---|---:|---|---|---|---|---|---|---|
| 1 | `of_Prep` | 884026 | `DFunLike.coe` | the set of $x$ is positive | l'ensemble de $x$ est positif | die Menge von $x$ ist positiv | množina $x$ je kladná | mängden av $x$ är positiv |  |
| 2 | `and_Prep` | 229772 | `CategoryTheory.Functor.obj` | the set and $x$ is positive | l'ensemble et $x$ est positif | die Menge und $x$ ist positiv | množina a $x$ je kladná | mängden och $x$ är positiv |  |
| 3 | `to_Prep` | 216791 | `Quiver.Hom` | the set to $x$ is positive | l'ensemble à $x$ est positif | die Menge nach $x$ ist positiv | množina do $x$ je kladná | mängden till $x$ är positiv | FR |
| 4 | `from_Prep` | 211006 | `Quiver.Hom` | the set from $x$ is positive | l'ensemble de $x$ est positif | die Menge aus $x$ ist positiv | množina z $x$ je kladná | mängden från $x$ är positiv |  |
| 5 | `over_Prep` | 143731 | `Module` | the set over $x$ is positive | l'ensemble sur $x$ est positif | die Menge über $x$ ist positiv | množina nad $x$ je kladná | mängden over $x$ är positiv |  |
| 6 | `commutative_Adj` | 101643 | `CommRing` | $x$ is commutative | $x$ est commutatif | $x$ ist kommutativ | $x$ je komutativní | $x$ är kommutativt | CS |
| 7 | `additive_Adj` | 99302 | `NormedAddCommGroup` | $x$ is additive | $x$ est additif | $x$ ist additiv | $x$ je aditivní | $x$ är additivt | CS SV |
| 8 | `space_Noun` | 97879 | `TopologicalSpace` | $x$ has a space | $x$ a un espace | $x$ hat einen Raum | $x$ má prostor | $x$ har ett rum | CS |
| 9 | `category_Noun` | 96343 | `CategoryTheory.Category` | $x$ has a category | $x$ a une catégorie | $x$ hat eine Kategorie | $x$ má kategorii | (missing) | CS |
| 10 | `ring_Noun` | 89362 | `CommRing` | $x$ has a ring | $x$ a un anneau | $x$ hat einen Ring | $x$ má okruh | $x$ har en ring | CS |
| 11 | `element_Noun` | 88596 | `Membership.mem` | $x$ has an element | $x$ a un élément | $x$ hat ein Element | $x$ má element | $x$ har ett element | CS |
| 12 | `at_Prep` | 83753 | `DFunLike.coe` | the set at $x$ is positive | l'ensemble à $x$ est positif | die Menge an $x$ ist positiv | množina v $x$ je kladná | mängden vid $x$ är positiv |  |
| 13 | `on_Prep` | 78143 | `MeasureTheory.Measure` | the set on $x$ is positive | l'ensemble sur $x$ est positif | die Menge auf $x$ ist positiv | množina na $x$ je kladná | mängden på $x$ är positiv |  |
| 14 | `morphism_Noun` | 76509 | `Quiver.Hom` | $x$ has a morphism | $x$ a un morphisme | $x$ hat einen Morphismus | $x$ má morfismus | (missing) | CS |
| 15 | `homomorphism_Noun` | 71240 | `RingHom.id` | $x$ has a homomorphism | $x$ a un homomorphisme | $x$ hat einen Homomorphismus | $x$ má homomorfismus | (missing) | FR DE CS |
| 16 | `set_Noun` | 70065 | `Finset` | $x$ has a set | $x$ a un ensemble | $x$ hat eine Menge | $x$ má množinu | $x$ har en mängd | CS |
| 17 | `value_Noun` | 69229 | `DFunLike.coe` | $x$ has a value | $x$ a une valeur | $x$ hat einen Betrag | $x$ má hodnotu | (missing) | CS |
| 18 | `group_Noun` | 66927 | `NormedAddCommGroup` | $x$ has a group | $x$ a un groupe | $x$ hat eine Gruppe | $x$ má grupu | $x$ har en grupp | CS |
| 19 | `functor_Noun` | 54528 | `CategoryTheory.Functor` | $x$ has a functor | $x$ a un foncteur | $x$ hat einen Funktor | $x$ má funktor | (missing) | CS |
| 20 | `map_Noun` | 54464 | `LinearMap` | $x$ has a map | $x$ a une application | $x$ hat eine Abbildung | $x$ má zobrazení | $x$ har en avbildning | CS |
| 21 | `monoid_Noun` | 53396 | `AddCommMonoid` | $x$ has a monoid | $x$ a un monoïde | $x$ hat ein Monoid | $x$ má monoid | $x$ har en monoid | DE CS SV |
| 22 | `have_Verb` | 53317 | `CategoryTheory.Limits.HasZeroMorphisms` | $x$ has | $x$ a | $x$ hat | $x$ vlastní | $x$ har | FR DE CS SV |
| 23 | `normed_Adj` | 49545 | `NormedAddCommGroup` | $x$ is normed | $x$ est normé | $x$ ist normiert | $x$ je normované | $x$ är normerat | CS |
| 24 | `composition_Noun` | 45435 | `CategoryTheory.CategoryStruct.comp` | $x$ has a composition | $x$ a une composition | $x$ hat eine Komposition | $x$ má kompozici | (missing) | FR DE CS |
| 25 | `topological_Adj` | 41906 | `TopologicalSpace` | $x$ is topological | $x$ est topologique | $x$ ist topologisch | $x$ je topologické | $x$ är topologiskt | CS |
| 26 | `underlying_Adj` | 40719 | `CategoryTheory.Iso.hom` | $x$ is underlying | $x$ est sous-jacent | $x$ ist zugrundeliegend | $x$ je podkladové | (missing) | FR DE CS |
| 27 | `semiring_Noun` | 40108 | `Semiring` | $x$ has a semiring | $x$ a un semi-anneau | $x$ hat einen Halbring | $x$ má polookruh | (missing) | FR DE CS |
| 28 | `object_Noun` | 37398 | `Opposite` | $x$ has an object | $x$ a un objet | $x$ hat ein Objekt | $x$ má objekt | (missing) | CS |
| 29 | `identity_Noun` | 36776 | `RingHom.id` | $x$ has an identity | $x$ a une identité | $x$ hat eine Identität | $x$ má identitu | (missing) | FR DE CS |
| 30 | `algebra_Noun` | 36653 | `Algebra` | $x$ has an algebra | $x$ a une algèbre | $x$ hat eine Algebra | $x$ má algebru | (missing) | CS |
| 31 | `finite_Adj` | 36514 | `Finset` | $x$ is finite | $x$ est fini | $x$ ist endlich | $x$ je konečné | $x$ är ändligt | CS |
| 32 | `module_Noun` | 35049 | `Module` | $x$ has a module | $x$ a un module | $x$ hat einen Modul | $x$ má modul | $x$ har en modul | CS |
| 33 | `in_Prep` | 34149 | `CategoryTheory.ShortComplex` | the set in $x$ is positive | l'ensemble dans $x$ est positif | die Menge in $x$ ist positiv | množina v $x$ je kladná | mängden i $x$ är positiv |  |
| 34 | `number_Noun` | 33070 | `ENNReal` | $x$ has a number | $x$ a un nombre | $x$ hat eine Zahl | $x$ má číslo | $x$ har ett tal | CS |
| 35 | `linear_Adj` | 32830 | `LinearMap` | $x$ is linear | $x$ est linéaire | $x$ ist linear | $x$ je lineární | $x$ är linjärt | CS |
| 36 | `action_Noun` | 31420 | `CategoryTheory.Functor.obj` | $x$ has an action | $x$ a une action | $x$ hat eine Wirkung | $x$ má akci | (missing) | FR DE CS |
| 37 | `continuous_Adj` | 30588 | `ContinuousLinearMap` | $x$ is continuous | $x$ est continu | $x$ ist stetig | $x$ je spojité | $x$ är kontinuerligt | CS |
| 38 | `equivalence_Noun` | 30209 | `Equiv` | $x$ has an equivalence | $x$ a une équivalence | $x$ hat eine Äquivalenz | $x$ má ekvivalenci | $x$ har en ekvivalens | FR DE CS SV |
| 39 | `type_Noun` | 29918 | `Opposite` | $x$ has a type | $x$ a un type | $x$ hat einen Typ | $x$ má typ | $x$ har en typ | CS |
| 40 | `under_Prep` | 29073 | `CategoryTheory.Functor.map` | the set under $x$ is positive | l'ensemble sous $x$ est positif | die Menge unter $x$ ist positiv | množina pod $x$ je kladná | mängden under $x$ är positiv |  |
| 41 | `opposite_Noun` | 28369 | `Opposite` | $x$ has an opposite | $x$ a un opposé | $x$ hat ein Gegenelement | $x$ má opak | (missing) | FR DE CS |
| 42 | `isomorphism_Noun` | 27965 | `CategoryTheory.Iso` | $x$ has an isomorphism | $x$ a un isomorphisme | $x$ hat einen Isomorphismus | $x$ má izomorfismus | (missing) | CS |
| 43 | `product_Noun` | 27946 | `InnerProductSpace` | $x$ has a product | $x$ a un produit | $x$ hat ein Produkt | $x$ má součin | $x$ har en produkt | CS |
| 44 | `function_Noun` | 24502 | `Finsupp` | $x$ has a function | $x$ a une fonction | $x$ hat eine Funktion | $x$ má funkci | $x$ har en funktion | CS |
| 45 | `image_Noun` | 23908 | `CategoryTheory.Functor.map` | $x$ has an image | $x$ a une image | $x$ hat ein Bild | $x$ má obraz | (missing) | FR DE CS |
| 46 | `field_Noun` | 23548 | `NontriviallyNormedField` | $x$ has a field | $x$ a un corps | $x$ hat einen Körper | $x$ má těleso | $x$ har en kropp | CS |
| 47 | `measurable_Adj` | 22324 | `MeasurableSpace` | $x$ is measurable | $x$ est mesurable | $x$ ist messbar | $x$ je měřitelné | $x$ är mätbart | CS |
| 48 | `inverse_Noun` | 22111 | `CategoryTheory.Iso.inv` | $x$ has an inverse | $x$ a un inverse | $x$ hat eine Inverse | $x$ má inverzi | (missing) | FR DE CS |
| 49 | `by_Prep` | 21360 | `WithTop` | the set by $x$ is positive | l'ensemble par $x$ est positif | die Menge mit $x$ ist positiv | množina pomocí $x$ je kladná | mängden med $x$ är positiv |  |
| 50 | `extended_Adj` | 21062 | `ENNReal` | $x$ is extended | $x$ est étendu | $x$ ist erweitert | $x$ je rozšířené | (missing) | FR DE CS |
| 51 | `measure_Noun` | 20186 | `MeasureTheory.Measure` | $x$ has a measure | $x$ a une mesure | $x$ hat ein Maß | $x$ má míru | (missing) | CS |
| 52 | `real_Adj` | 19897 | `ENNReal` | $x$ is real | $x$ est réel | $x$ ist reell | $x$ je reálné | $x$ är reellt | CS |
| 53 | `filter_Noun` | 18132 | `Filter` | $x$ has a filter | $x$ a un filtre | $x$ hat einen Filter | $x$ má filtr | (missing) | FR DE CS |
| 54 | `nonnegative_Adj` | 17157 | `ENNReal` | $x$ is nonnegative | $x$ est positif | $x$ ist nichtnegativ | $x$ je nezáporné | $x$ är ickenegativt | EN FR DE CS SV |
| 55 | `left_Adj` | 17058 | `CategoryTheory.Comma.left` | $x$ is left | $x$ est à gauche | $x$ ist link | $x$ je levé | (missing) | FR DE CS |
| 56 | `with_respect_to_Prep` | 16614 | `MeasureTheory.Integrable` | the set with respect to $x$ is positive | l'ensemble par rapport à $x$ est positif | die Menge bezüglich $x$ ist positiv | množina vzhledem k $x$ je kladná | mängden med avseende på $x$ är positiv |  |
| 57 | `with_Prep` | 16613 | `ModelWithCorners` | the set with $x$ is positive | l'ensemble avec $x$ est positif | die Menge mit $x$ ist positiv | množina s $x$ je kladná | mängden med $x$ är positiv |  |
| 58 | `order_Noun` | 14775 | `OrderTopology` | $x$ has an order | $x$ a un ordre | $x$ hat eine Ordnung | $x$ má řád | $x$ har en ordning | CS |
| 59 | `right_Adj` | 14088 | `CategoryTheory.MonoidalCategoryStruct.whiskerRight` | $x$ is right | $x$ est à droite | $x$ ist recht | $x$ je pravé | (missing) | FR DE CS |
| 60 | `top_Adj` | 14007 | `Top.top` | $x$ is top | $x$ est supérieur | $x$ ist oberst | $x$ je horní | (missing) | FR DE CS |
| 61 | `structure_Noun` | 13947 | `Algebra.algebraMap` | $x$ has a structure | $x$ a une structure | $x$ hat eine Struktur | $x$ má strukturu | $x$ har en struktur | CS |
| 62 | `complex_Adj` | 13375 | `Complex` | $x$ is complex | $x$ est complexe | $x$ ist komplex | $x$ je komplexní | $x$ är komplext | CS |
| 63 | `tensor_Noun` | 12784 | `CategoryTheory.MonoidalCategoryStruct.tensorObj` | $x$ has a tensor | $x$ a un tenseur | $x$ hat einen Tensor | $x$ má tenzor | (missing) | CS |
| 64 | `extension_Noun` | 12320 | `WithTop` | $x$ has an extension | $x$ a une extension | $x$ hat eine Erweiterung | $x$ má rozšíření | (missing) | DE CS |
| 65 | `component_Noun` | 11886 | `CategoryTheory.NatTrans.app` | $x$ has a component | $x$ a une composante | $x$ hat eine Komponente | $x$ má komponentu | (missing) | FR DE CS |
| 66 | `ordered_Adj` | 11768 | `IsStrictOrderedRing` | $x$ is ordered | $x$ est ordonné | $x$ ist geordnet | $x$ je uspořádané | $x$ är ordnat | CS SV |
| 67 | `subgroup_Noun` | 11719 | `Subgroup` | $x$ has a subgroup | $x$ a un sous-groupe | $x$ hat eine Untergruppe | $x$ má podgrupu | (missing) | CS |
| 68 | `class_Noun` | 11369 | `CategoryTheory.MorphismProperty` | $x$ has a class | $x$ a une classe | $x$ hat eine Klasse | $x$ má třídu | $x$ har en klass | CS |
| 69 | `open_Adj` | 11054 | `TopologicalSpace.Opens` | $x$ is open | $x$ est ouvert | $x$ ist offen | $x$ je otevřené | $x$ är öppet | CS |
| 70 | `linearly_ordered_Adj` | 10774 | `LinearOrder` | $x$ is linearly ordered | $x$ est totalement ordonné | $x$ ist linear geordnet | $x$ je lineárně uspořádané | $x$ är linjärt ordnat | EN FR DE CS SV |
| 71 | `for_Prep` | 10751 | `MeasureTheory.ae` | the set for $x$ is positive | l'ensemble pour $x$ est positif | die Menge für $x$ ist positiv | množina pro $x$ je kladná | mängden för $x$ är positiv |  |
| 72 | `natural_Adj` | 10517 | `ENat` | $x$ is natural | $x$ est naturel | $x$ ist natürlich | $x$ je přirozené | $x$ är naturligt | CS |
| 73 | `polynomial_Noun` | 10448 | `Polynomial` | $x$ has a polynomial | $x$ a un polynôme | $x$ hat einen Polynom | $x$ má polynom | $x$ har ett polynom | CS |
| 74 | `monoidal_Adj` | 10388 | `CategoryTheory.MonoidalCategory` | $x$ is monoidal | $x$ est monoïdal | $x$ ist monoidal | $x$ je monoidální | (missing) | CS |
| 75 | `nontrivially_Adverb` | 10073 | `NontriviallyNormedField` | $x$ is nontrivially positive | $x$ est non trivialement positif | $x$ ist nichttrivial positiv | $x$ je netriviálně kladné | $x$ är icke-trivialt positivt | EN FR DE CS SV |
| 76 | `preordered_Adj` | 9739 | `Preorder` | $x$ is preordered | $x$ est préordonné | $x$ ist quasigeordnet | $x$ je předuspořádané | $x$ är kvasiordnat | DE CS SV |
| 77 | `submodule_Noun` | 9693 | `Submodule` | $x$ has a submodule | $x$ a un sous-module | $x$ hat einen Untermodul | $x$ má podmodul | (missing) | FR DE CS |
| 78 | `unit_Noun` | 9481 | `Units` | $x$ has a unit | $x$ a une unité | $x$ hat eine Einheit | $x$ má jednotku | $x$ har en enhet | FR DE CS SV |
| 79 | `zero_Adj` | 9454 | `CategoryTheory.Limits.HasZeroMorphisms` | $x$ is zero | $x$ est nul | $x$ ist trivial | $x$ je nulové | (missing) | FR DE CS |
| 80 | `complex_Noun` | 9311 | `CategoryTheory.ShortComplex` | $x$ has a complex | $x$ a un nombre complexe | $x$ hat eine komplexe Zahl | $x$ má komplex | $x$ har ett komplext tal | CS |
| 81 | `star_Noun` | 9291 | `StarRing` | $x$ has a star | $x$ a une étoile | $x$ hat einen Stern | $x$ má hvězdu | (missing) | FR DE CS |
| 82 | `multiplicative_Adj` | 8914 | `MulEquiv` | $x$ is multiplicative | $x$ est multiplicatif | $x$ ist multiplikativ | $x$ je multiplikativní | (missing) | CS |
| 83 | `ideal_Noun` | 8907 | `Ideal` | $x$ has an ideal | $x$ a un idéal | $x$ hat ein Ideal | $x$ má ideál | (missing) | CS |
| 84 | `negation_Noun` | 8804 | `Neg.neg` | $x$ has a negation | $x$ a une négation | $x$ hat eine Negation | $x$ má negaci | (missing) | FR DE CS |
| 85 | `scalar_Adj` | 8619 | `IsScalarTower` | $x$ is scalar | $x$ est scalaire | $x$ ist skalar | $x$ je skalární | $x$ är skalärt | CS |
| 86 | `first_Adj` | 8280 | `Prod.fst` | $x$ is first | $x$ est premier | $x$ ist erst | $x$ je první | (missing) | FR DE CS |
| 87 | `Lie_ProperName` | 8103 | `LieRing` | $x$ has a Lie set | $x$ a un ensemble de Lie | $x$ hat eine LieMenge | $x$ má Lieovu množinu | $x$ har en Liemängd |  |
| 88 | `submonoid_Noun` | 7921 | `Submonoid` | $x$ has a submonoid | $x$ a un sous-monoïde | $x$ hat ein Untermonoid | $x$ má podmonoid | (missing) | FR DE CS |
| 89 | `unital_Adj` | 7858 | `AddZeroClass` | $x$ is unital | $x$ est unitaire | $x$ ist unitär | $x$ je unitální | (missing) | FR DE CS |
| 90 | `partially_ordered_Adj` | 7779 | `PartialOrder` | $x$ is partially ordered | $x$ est partiellement ordonné | $x$ ist halbgeordnet | $x$ je částečně uspořádané | $x$ är partiellt ordnat | EN FR DE CS SV |
| 91 | `second_Adj` | 7680 | `Prod.snd` | $x$ is second | $x$ est second | $x$ ist zweit | $x$ je druhé | (missing) | FR DE CS |
| 92 | `magma_Noun` | 7556 | `Mul` | $x$ has a magma | $x$ a un magma | $x$ hat ein Magma | $x$ má magma | (missing) | FR DE CS |
| 93 | `indexed_by_Prep` | 7540 | `CochainComplex` | the set indexed by $x$ is positive | l'ensemble indexé par $x$ est positif | die Menge indiziert durch $x$ ist positiv | množina indexovaná $x$ je kladná | mängden indexerad av $x$ är positiv |  |
| 94 | `finitely_supported_Adj` | 7362 | `Finsupp` | $x$ is finitely supported | $x$ est à support fini | $x$ ist endlich getragen | $x$ je konečně nesené | $x$ är ändligt stött | EN FR DE CS SV |
| 95 | `embedding_Noun` | 7236 | `Function.Embedding` | $x$ has an embedding | $x$ a un plongement | $x$ hat eine Einbettung | $x$ má vnoření | (missing) | FR DE CS |
| 96 | `between_Prep` | 7196 | `Dist.dist` | the set between $x$ is positive | l'ensemble entre $x$ est positif | die Menge zwischen $x$ ist positiv | množina mezi $x$ je kladná | mängden mellan $x$ är positiv |  |
| 97 | `nonempty_Adj` | 7148 | `Nonempty` | $x$ is nonempty | $x$ est non vide | $x$ ist nichtleer | $x$ je neprázdné | (missing) | FR DE CS |
| 98 | `pair_Noun` | 7090 | `CategoryTheory.Limits.WalkingPair` | $x$ has a pair | $x$ a une paire | $x$ hat ein Paar | $x$ má dvojici | (missing) | FR DE CS |
| 99 | `range_Noun` | 7077 | `Set.range` | $x$ has a range | $x$ a une image | $x$ hat einen Bereich | $x$ má rozsah | (missing) | FR DE CS |
| 100 | `shape_Noun` | 7038 | `ComplexShape` | $x$ has a shape | $x$ a une forme | $x$ hat eine Figur | $x$ má tvar | $x$ har en figur | CS |
| 101 | `sum_Noun` | 7021 | `HVAdd.hVAdd` | $x$ has a sum | $x$ a une somme | $x$ hat eine Summe | $x$ má sumu | (missing) | CS |
| 102 | `zero_Noun` | 6892 | `CommMonoidWithZero` | $x$ has a zero | $x$ a un zéro | $x$ hat eine Null | $x$ má nulu | $x$ har en nolla | FR DE CS SV |
| 103 | `preimage_Noun` | 6889 | `Set.preimage` | $x$ has a preimage | $x$ a une préimage | $x$ hat ein Urbild | $x$ má vzor | (missing) | FR DE CS |
| 104 | `matrix_Noun` | 6832 | `Matrix` | $x$ has a matrix | $x$ a une matrice | $x$ hat eine Matrix | $x$ má matici | $x$ har en matris | CS |
| 105 | `norm_Noun` | 6578 | `Norm.norm` | $x$ has a norm | $x$ a une norme | $x$ hat eine Norm | $x$ má normu | (missing) | FR DE CS |
| 106 | `bottom_Adj` | 6516 | `Bot.bot` | $x$ is bottom | $x$ est inférieur | $x$ ist unterst | $x$ je spodní | (missing) | FR DE CS |
| 107 | `complete_Adj` | 6331 | `CompleteSpace` | $x$ is complete | $x$ est complet | $x$ ist vollständig | $x$ je úplné | (missing) | CS |
| 108 | `simplex_Noun` | 6282 | `SimplexCategory` | $x$ has a simplex | $x$ a un simplexe | $x$ hat ein Simplex | $x$ má simplex | (missing) | FR DE CS |
| 109 | `closed_Adj` | 6190 | `IsClosed` | $x$ is closed | $x$ est fermé | $x$ ist abgeschlossen | $x$ je uzavřené | $x$ är slutet | CS |
| 110 | `of_order_Prep` | 6134 | `MeasureTheory.Lp` | the set of order $x$ is positive | l'ensemble d'ordre $x$ est positif | die Menge der Ordnung $x$ ist positiv | množina řádu $x$ je kladná | mängden av ordning $x$ är positiv |  |
| 111 | `pullback_Noun` | 6033 | `CategoryTheory.Limits.pullback` | $x$ has a pullback | $x$ a un produit fibré | $x$ hat einen Pullback | $x$ má pullback | (missing) | FR DE CS |
| 112 | `shift_Noun` | 6011 | `CategoryTheory.HasShift` | $x$ has a shift | $x$ a un décalage | $x$ hat eine Verschiebung | $x$ má posun | (missing) | FR DE CS |
| 113 | `topology_Noun` | 5845 | `CategoryTheory.GrothendieckTopology` | $x$ has a topology | $x$ a une topologie | $x$ hat eine Topologie | $x$ má topologii | (missing) | CS |
| 114 | `limit_Noun` | 5824 | `CategoryTheory.Limits.IsLimit` | $x$ has a limit | $x$ a une limite | $x$ hat einen Kolimes | $x$ má limitu | (missing) | CS |
| 115 | `cardinality_Noun` | 5799 | `Finset.card` | $x$ has a cardinality | $x$ a une cardinalité | $x$ hat eine Kardinalität | $x$ má mohutnost | $x$ har en kardinalitet | FR DE CS SV |
| 116 | `minimum_Noun` | 5766 | `Min.min` | $x$ has a minimum | $x$ a un minimum | $x$ hat ein Minimum | $x$ má minimum | $x$ har ett minimum | CS SV |
| 117 | `colimit_Noun` | 5696 | `CategoryTheory.Limits.IsColimit` | $x$ has a colimit | $x$ a une colimite | $x$ hat einen Kolimes | $x$ má kolimitu | (missing) | FR DE CS |
| 118 | `strictly_Adverb` | 5663 | `IsStrictOrderedRing` | $x$ is strictly positive | $x$ est strictement positif | $x$ ist streng positiv | $x$ je ostře kladné | $x$ är strängt positivt | EN FR DE CS SV |
| 119 | `model_Noun` | 5582 | `ModelWithCorners` | $x$ has a model | $x$ a un modèle | $x$ hat ein Modell | $x$ má model | (missing) | DE CS |
| 120 | `monotone_Adj` | 5538 | `Monotone` | $x$ is monotone | $x$ est monotone | $x$ ist monoton | $x$ je monotónní | (missing) | FR DE CS |
| 121 | `kernel_Noun` | 5436 | `ProbabilityTheory.Kernel` | $x$ has a kernel | $x$ a un noyau | $x$ hat einen Kern | $x$ má jádro | (missing) | FR DE CS |
| 122 | `homology_Noun` | 5435 | `HomologicalComplex.HasHomology` | $x$ has a homology | $x$ a une homologie | $x$ hat eine Homologie | $x$ má homologii | $x$ har en homologi | CS |
| 123 | `subset_Noun` | 5430 | `TopologicalSpace.Opens` | $x$ has a subset | $x$ a un sous-ensemble | $x$ hat eine Teilmenge | $x$ má podmnožinu | (missing) | CS |
| 124 | `walking_Noun` | 5392 | `CategoryTheory.Limits.WalkingPair` | $x$ has a walking | $x$ a une marche | $x$ hat ein Walking | $x$ má procházku | (missing) | EN FR DE CS |
| 125 | `universal_Adj` | 5389 | `Set.univ` | $x$ is universal | $x$ est universel | $x$ ist universell | $x$ je univerzální | (missing) | CS |
| 126 | `seminormed_Adj` | 5367 | `SeminormedAddCommGroup` | $x$ is seminormed | $x$ est semi-normé | $x$ ist halbnormiert | $x$ je seminormované | $x$ är seminormerat | EN FR DE CS SV |
| 127 | `injective_Adj` | 5263 | `Function.Injective` | $x$ is injective | $x$ est injectif | $x$ ist injektiv | $x$ je injektivní | $x$ är injektivt | DE CS SV |
| 128 | `into_Prep` | 5219 | `Function.Embedding` | the set into $x$ is positive | l'ensemble dans $x$ est positif | die Menge in $x$ ist positiv | množina do $x$ je kladná | mängden in i $x$ är positiv |  |
| 129 | `inner_Adj` | 5218 | `InnerProductSpace` | $x$ is inner | $x$ est intérieur | $x$ ist inner | $x$ je vnitřní | (missing) | CS |
| 130 | `restriction_Noun` | 5186 | `MeasureTheory.Measure.restrict` | $x$ has a restriction | $x$ a une restriction | $x$ hat eine Einschränkung | $x$ má restrikci | (missing) | FR DE CS |
| 131 | `basis_Noun` | 5121 | `Module.Basis` | $x$ has a basis | $x$ a une base | $x$ hat eine Basis | $x$ má bázi | (missing) | CS |
| 132 | `maximum_Noun` | 5114 | `Max.max` | $x$ has a maximum | $x$ a un maximum | $x$ hat ein Maximum | $x$ má maximum | $x$ har ett maximum | CS SV |
| 133 | `whiskering_Noun` | 5114 | `CategoryTheory.MonoidalCategoryStruct.whiskerRight` | $x$ has a whiskering | $x$ a un whiskering | $x$ hat ein Whiskering | $x$ má whiskering | (missing) | FR DE CS |
| 134 | `prime_Adj` | 5107 | `Nat.Prime` | $x$ is prime | $x$ est premier | $x$ ist prim | $x$ je prvočíselné | $x$ är primt | CS |
| 135 | `multiplication_Noun` | 5101 | `ContinuousSMul` | $x$ has a multiplication | $x$ a une multiplication | $x$ hat eine Multiplikation | $x$ má násobení | (missing) | FR DE CS |
| 136 | `induced_by_Prep` | 5080 | `CategoryTheory.Discrete.functor` | the set induced by $x$ is positive | l'ensemble induit par $x$ est positif | die Menge induziert von $x$ ist positiv | množina indukovaný $x$ je kladná | mängden inducerad av $x$ är positiv |  |
| 137 | `sheaf_Noun` | 5021 | `CategoryTheory.Presheaf.IsSheaf` | $x$ has a sheaf | $x$ a un faisceau | $x$ hat eine Garbe | $x$ má svazek | (missing) | CS |
| 138 | `locally_Adverb` | 4975 | `LocallyFiniteOrder` | $x$ is locally positive | $x$ est localement positif | $x$ ist lokal positiv | $x$ je lokálně kladné | $x$ är lokalt positivt | EN FR DE CS SV |
| 139 | `simple_Adj` | 4919 | `SimpleGraph` | $x$ is simple | $x$ est simple | $x$ ist einfach | $x$ je jednoduché | $x$ är enkelt | CS |
| 140 | `affine_Adj` | 4902 | `AffineSubspace` | $x$ is affine | $x$ est affine | $x$ ist affin | $x$ je afinní | $x$ är affint | CS |
| 141 | `graph_Noun` | 4851 | `SimpleGraph` | $x$ has a graph | $x$ a un graphe | $x$ hat einen Graph | $x$ má graf | $x$ har en graf | CS |
| 142 | `preadditive_Adj` | 4804 | `CategoryTheory.Preadditive` | $x$ is preadditive | $x$ est préadditif | $x$ ist präadditiv | $x$ je preaditivní | (missing) | CS |
| 143 | `non_Adverb` | 4768 | `NonUnitalNonAssocSemiring` | $x$ is non positive | $x$ est non positif | $x$ ist nicht positiv | $x$ je ne kladné | $x$ är icke positivt | CS |
| 144 | `supremum_Noun` | 4748 | `iSup` | $x$ has a supremum | $x$ a un supremum | $x$ hat ein Supremum | $x$ má supremum | $x$ har ett supremum | FR DE CS SV |
| 145 | `domain_Noun` | 4694 | `IsDomain` | $x$ has a domain | $x$ a un domaine | $x$ hat einen Definitionsbereich | $x$ má obor | (missing) | DE CS |
| 146 | `canonical_Adj` | 4686 | `WithTop.some` | $x$ is canonical | $x$ est canonique | $x$ ist kanonisch | $x$ je kanonické | (missing) | DE CS |
| 147 | `tower_Noun` | 4667 | `IsScalarTower` | $x$ has a tower | $x$ a une tour | $x$ hat einen Turm | $x$ má věž | (missing) | FR DE CS |
| 148 | `projection_Noun` | 4659 | `Bundle.TotalSpace.proj` | $x$ has a projection | $x$ a une projection | $x$ hat eine Projektion | $x$ má projekci | (missing) | FR DE CS |
| 149 | `part_Noun` | 4627 | `Complex.re` | $x$ has a part | $x$ a une partie | $x$ hat einen Teil | $x$ má část | (missing) | FR DE CS |
| 150 | `discrete_Adj` | 4594 | `CategoryTheory.Discrete` | $x$ is discrete | $x$ est discret | $x$ ist diskret | $x$ je diskrétní | (missing) | CS |
| 151 | `lift_Noun` | 4547 | `Cardinal.lift` | $x$ has a lift | $x$ a un relèvement | $x$ hat eine Hochhebung | $x$ má zdvih | (missing) | FR DE CS |
| 152 | `vertex_Noun` | 4546 | `CategoryTheory.Limits.Cocone.pt` | $x$ has a vertex | $x$ a un sommet | $x$ hat einen Knoten | $x$ má vrchol | (missing) | FR DE CS |
| 153 | `relation_Noun` | 4543 | `SetRel` | $x$ has a relation | $x$ a une relation | $x$ hat eine Relation | $x$ má relaci | $x$ har en relation | CS |
| 154 | `lattice_Noun` | 4540 | `CompleteLattice` | $x$ has a lattice | $x$ a un treillis | $x$ hat ein Gitter | $x$ má svaz | $x$ har ett gitter | CS SV |
| 155 | `series_Noun` | 4482 | `PowerSeries` | $x$ has a series | $x$ a une série | $x$ hat eine Reihe | $x$ má řadu | $x$ har en summa | CS |
| 156 | `partial_Adj` | 4463 | `OpenPartialHomeomorph` | $x$ is partial | $x$ est partiel | $x$ ist partiell | $x$ je částečné | $x$ är partiellt | CS SV |
| 157 | `simplicial_Adj` | 4432 | `SSet` | $x$ is simplicial | $x$ est simplicial | $x$ ist simplizial | $x$ je simpliciální | (missing) | CS |
| 158 | `arrow_Noun` | 4421 | `CategoryTheory.Arrow` | $x$ has an arrow | $x$ a une flèche | $x$ hat einen Pfeil | $x$ má šipku | (missing) | FR DE CS |
| 159 | `difference_Noun` | 4361 | `SDiff.sdiff` | $x$ has a difference | $x$ a une différence | $x$ hat eine Differenz | $x$ má rozdíl | $x$ har en differens | CS |
| 160 | `corner_Noun` | 4317 | `ModelWithCorners` | $x$ has a corner | $x$ a un coin | $x$ hat eine Ecke | $x$ má roh | $x$ har ett hörn | EN FR DE CS SV |
| 161 | `differentiable_Adj` | 4248 | `DifferentiableAt` | $x$ is differentiable | $x$ est différentiable | $x$ ist differenzierbar | $x$ je diferencovatelné | (missing) | CS |
| 162 | `of_shape_Prep` | 4235 | `HomologicalComplex` | the set of shape $x$ is positive | l'ensemble de forme $x$ est positif | die Menge der Gestalt $x$ ist positiv | množina tvaru $x$ je kladná | mängden av form $x$ är positiv | EN FR DE CS SV |
| 163 | `compact_Adj` | 4216 | `IsCompact` | $x$ is compact | $x$ est compact | $x$ ist kompakt | $x$ je kompaktní | (missing) | CS |
| 164 | `rings_Noun` | 4197 | `CommRingCat` | $x$ has a rings | $x$ a un anneau | $x$ hat einen Ring | $x$ má okruh | (missing) | FR DE CS |
| 165 | `power_Noun` | 4186 | `PowerSeries` | $x$ has a power | $x$ a une puissance | $x$ hat eine Potenz | $x$ má mocninu | $x$ har en potens | DE CS SV |
| 166 | `root_Noun` | 4177 | `RootPairing` | $x$ has a root | $x$ a une racine | $x$ hat eine Wurzel | $x$ má kořen | (missing) | DE CS |
| 167 | `cardinal_Noun` | 4104 | `Cardinal` | $x$ has a cardinal | $x$ a un cardinal | $x$ hat eine Kardinalzahl | $x$ má kardinál | $x$ har ett kardinaltal | CS |
| 168 | `bounded_Adj` | 4086 | `BoundedContinuousFunction` | $x$ is bounded | $x$ est borné | $x$ ist beschränkt | $x$ je omezené | (missing) | CS |
| 169 | `abelian_Adj` | 3959 | `CategoryTheory.Abelian` | $x$ is abelian | $x$ est abélien | $x$ ist abelsch | $x$ je abelovské | $x$ är abelskt | CS |
| 170 | `inclusion_Noun` | 3951 | `Complex.ofReal` | $x$ has an inclusion | $x$ a une inclusion | $x$ hat eine Inklusion | $x$ má inkluzi | (missing) | FR DE CS |
| 171 | `torsor_Noun` | 3937 | `AddTorsor` | $x$ has a torsor | $x$ a un torseur | $x$ hat einen Torsor | $x$ má torzor | (missing) | FR DE CS |
| 172 | `quotient_Noun` | 3897 | `Ideal.Quotient.mk` | $x$ has a quotient | $x$ a un quotient | $x$ hat einen Quotienten | $x$ má podíl | (missing) | FR DE CS |
| 173 | `infimum_Noun` | 3844 | `iInf` | $x$ has an infimum | $x$ a un infimum | $x$ hat ein Infimum | $x$ má infimum | $x$ har ett infimum | FR DE CS SV |
| 174 | `bicategory_Noun` | 3789 | `CategoryTheory.Bicategory` | $x$ has a bicategory | $x$ a une bicatégorie | $x$ hat eine Bikategorie | $x$ má bikategorii | (missing) | FR DE CS |
| 175 | `scheme_Noun` | 3749 | `AlgebraicGeometry.Scheme` | $x$ has a scheme | $x$ a un schéma | $x$ hat ein Schema | $x$ má schéma | (missing) | CS |
| 176 | `subalgebra_Noun` | 3747 | `Subalgebra` | $x$ has a subalgebra | $x$ a une sous-algèbre | $x$ hat eine Unteralgebra | $x$ má podalgebru | (missing) | FR DE CS |
| 177 | `integral_Adj` | 3681 | `IsDomain` | $x$ is integral | $x$ est entier | $x$ ist ganz | $x$ je celočíselné | (missing) | CS |
| 178 | `commute_Verb` | 3666 | `SMulCommClass` | $x$ commutes | $x$ commute | $x$ kommutiert | $x$ komutuje | (missing) | FR DE CS |
| 179 | `complement_Noun` | 3666 | `Compl.compl` | $x$ has a complement | $x$ a un complément | $x$ hat ein Komplement | $x$ má doplněk | (missing) | FR DE CS |
| 180 | `localization_Noun` | 3649 | `IsLocalization` | $x$ has a localization | $x$ a une localisation | $x$ hat eine Lokalisierung | $x$ má lokalizaci | (missing) | FR DE CS |
| 181 | `empty_Adj` | 3646 | `EmptyCollection.emptyCollection` | $x$ is empty | $x$ est vide | $x$ ist leer | $x$ je prázdné | $x$ är tomt | CS |
| 182 | `multivariate_Adj` | 3616 | `MvPolynomial` | $x$ is multivariate | $x$ est multivarié | $x$ ist multivariat | $x$ je vícerozměrné | (missing) | FR DE CS |
| 183 | `full_Adj` | 3609 | `MeasureTheory.ae` | $x$ is full | $x$ est plein | $x$ ist voll | $x$ je plné | (missing) | CS |
| 184 | `closure_Noun` | 3603 | `closure` | $x$ has a closure | $x$ a une clôture | $x$ hat eine Hülle | $x$ má uzávěr | (missing) | CS |
| 185 | `inverse_Adj` | 3591 | `CategoryTheory.Equivalence.inverse` | $x$ is inverse | $x$ est inverse | $x$ ist invers | $x$ je inverzní | $x$ är inverst | CS |
| 186 | `generated_by_Prep` | 3562 | `Ideal.span` | the set generated by $x$ is positive | l'ensemble engendré par $x$ est positif | die Menge erzeugt von $x$ ist positiv | množina generovaný $x$ je kladná | mängden genererad av $x$ är positiv |  |
| 187 | `short_Adj` | 3546 | `CategoryTheory.ShortComplex` | $x$ is short | $x$ est court | $x$ ist kurz | $x$ je krátké | (missing) | CS |
| 188 | `data_Noun` | 3526 | `CategoryTheory.ShortComplex.LeftHomologyData` | $x$ has a data | $x$ a une donnée | $x$ hat ein Datum | $x$ má datum | (missing) | FR DE CS |
| 189 | `one_Noun` | 3485 | `IsDedekindDomain.HeightOneSpectrum` | $x$ has an one | $x$ a un un | $x$ hat eine Eins | $x$ má jedničku | (missing) | FR DE CS |
| 190 | `uniform_Adj` | 3480 | `UniformSpace` | $x$ is uniform | $x$ est uniforme | $x$ ist gleichmäßig | $x$ je stejnoměrné | (missing) | CS |
| 191 | `hold_Verb` | 3415 | `Fact` | $x$ holds | (missing) | $x$ gilt | $x$ platí | (missing) | DE CS |
| 192 | `span_Noun` | 3391 | `Submodule.span` | $x$ has a span | $x$ a une envergure | $x$ hat eine lineare Hülle | $x$ má obal | (missing) | FR DE CS |
| 193 | `pseudometric_Adj` | 3370 | `PseudoMetricSpace` | $x$ is pseudometric | $x$ est pseudométrique | $x$ ist pseudometrisch | $x$ je pseudometrické | (missing) | CS |
| 194 | `homological_Adj` | 3346 | `HomologicalComplex` | $x$ is homological | $x$ est homologique | $x$ ist homologisch | $x$ je homologické | (missing) | FR DE CS |
| 195 | `presheaf_Noun` | 3339 | `AlgebraicGeometry.PresheafedSpace.presheaf` | $x$ has a presheaf | $x$ a un préfaisceau | $x$ hat eine Prägarbe | $x$ má předsvazek | (missing) | FR DE CS |
| 196 | `integral_Noun` | 3338 | `MeasureTheory.integral` | $x$ has an integral | $x$ a une intégrale | $x$ hat ein Integral | $x$ má integrál | (missing) | CS |
| 197 | `derivative_Noun` | 3335 | `deriv` | $x$ has a derivative | $x$ a une dérivée | $x$ hat ein Differential | $x$ má derivaci | (missing) | CS |
| 198 | `cone_Noun` | 3325 | `CategoryTheory.Limits.Cone` | $x$ has a cone | $x$ a un cône | $x$ hat einen Kegel | $x$ má kužel | (missing) | CS |
| 199 | `rank_Noun` | 3285 | `Module.finrank` | $x$ has a rank | $x$ a un rang | $x$ hat einen Rang | $x$ má hodnost | (missing) | FR DE CS |
| 200 | `addition_Noun` | 3253 | `ContinuousAdd` | $x$ has an addition | $x$ a une addition | $x$ hat eine Addition | $x$ má sčítání | (missing) | FR DE CS |
| 201 | `sequence_Noun` | 3230 | `CategoryTheory.ComposableArrows` | $x$ has a sequence | $x$ a une suite | $x$ hat eine Folge | $x$ má posloupnost | $x$ har en följd | CS |
| 202 | `free_Adj` | 3197 | `Module.Free` | $x$ is free | $x$ est libre | $x$ ist frei | $x$ je volné | (missing) | CS |
| 203 | `spectrum_Noun` | 3134 | `AlgebraicGeometry.Spec` | $x$ has a spectrum | $x$ a un spectre | $x$ hat ein Spektrum | $x$ má spektrum | (missing) | FR DE CS |
| 204 | `charted_Adj` | 3119 | `ChartedSpace` | $x$ is charted | $x$ est muni d'un atlas | $x$ ist mit Karten versehen | $x$ je mapované | $x$ är kartlagt | EN FR DE CS SV |
| 205 | `modelled_on_Prep` | 3096 | `ChartedSpace` | the set modelled on $x$ is positive | l'ensemble modelé sur $x$ est positif | die Menge modelliert auf $x$ ist positiv | množina modelovaný na $x$ je kladná | mängden modellerad på $x$ är positiv | EN FR DE CS SV |
| 206 | `nonassociative_Adj` | 3055 | `NonUnitalNonAssocSemiring` | $x$ is nonassociative | $x$ est non associatif | $x$ ist nichtassoziativ | $x$ je neasociativní | (missing) | FR DE CS |
| 207 | `multiset_Noun` | 3052 | `Multiset` | $x$ has a multiset | $x$ a un multiensemble | $x$ hat eine Multimenge | $x$ má multimnožinu | (missing) | FR DE CS |
| 208 | `union_Noun` | 3035 | `Set.iUnion` | $x$ has a union | $x$ a une réunion | $x$ hat eine Vereinigung | $x$ má sjednocení | (missing) | FR DE CS |
| 209 | `support_Noun` | 3028 | `Function.support` | $x$ has a support | $x$ a un support | $x$ hat einen Träger | $x$ má nosič | $x$ har ett stöd | FR DE CS SV |
| 210 | `absolute_Adj` | 2967 | `abs` | $x$ is absolute | $x$ est absolu | $x$ ist absolut | $x$ je absolutní | (missing) | CS |
| 211 | `surjective_Adj` | 2961 | `Function.Surjective` | $x$ is surjective | $x$ est surjectif | $x$ ist surjektiv | $x$ je surjektivní | (missing) | FR DE CS |
| 212 | `dual_Noun` | 2953 | `OrderDual` | $x$ has a dual | $x$ a un dual | $x$ hat einen Dualraum | $x$ má duál | (missing) | FR DE CS |
| 213 | `index_Noun` | 2949 | `CategoryTheory.GlueData.J` | $x$ has an index | $x$ a un indice | $x$ hat einen Index | $x$ má index | (missing) | FR DE CS |
| 214 | `parallel_Adj` | 2933 | `CategoryTheory.Limits.WalkingParallelPair` | $x$ is parallel | $x$ est parallèle | $x$ ist parallel | $x$ je rovnoběžné | (missing) | FR DE CS |
| 215 | `Grothendieck_ProperName` | 2907 | `CategoryTheory.GrothendieckTopology` | $x$ has a Grothendieck set | $x$ a un ensemble de Grothendieck | $x$ hat eine GrothendieckMenge | $x$ má Grothendieckovu množinu | $x$ har en Grothendieckmängd |  |
| 216 | `preserve_Verb` | 2906 | `CategoryTheory.Functor.PreservesZeroMorphisms` | $x$ preserves | $x$ préserve | $x$ bewahrt | $x$ zachovává | $x$ bevarar | EN FR DE CS SV |
| 217 | `with_values_in_Prep` | 2893 | `CategoryTheory.Sheaf` | the set with values in $x$ is positive | l'ensemble à valeurs dans $x$ est positif | die Menge mit Werten in $x$ ist positiv | množina s hodnotami v $x$ je kladná | mängden med värden i $x$ är positiv | EN FR DE CS SV |
| 218 | `coproduct_Noun` | 2890 | `CategoryTheory.Limits.sigmaObj` | $x$ has a coproduct | $x$ a un coproduit | $x$ hat ein Koprodukt | $x$ má koprodukt | (missing) | FR DE CS |
| 219 | `upper_Adj` | 2840 | `UpperHalfPlane` | $x$ is upper | $x$ est supérieur | $x$ ist ober | $x$ je horní | $x$ är övre | FR DE CS SV |
| 220 | `small_Adj` | 2813 | `CategoryTheory.SmallCategory` | $x$ is small | $x$ est petit | $x$ ist klein | $x$ je malé | (missing) | DE CS |
| 221 | `along_Prep` | 2786 | `Asymptotics.IsBigO` | the set along $x$ is positive | l'ensemble le long de $x$ est positif | die Menge längs $x$ ist positiv | množina podél $x$ je kladná | mängden längs $x$ är positiv | EN FR DE CS SV |
| 222 | `almost_everywhere_Adverb` | 2726 | `MeasureTheory.AEEqFun` | $x$ is almost everywhere positive | $x$ est presque partout positif | $x$ ist fast überall positiv | $x$ je skoro všude kladné | $x$ är nästan överallt positivt | CS |
| 223 | `constant_Adj` | 2710 | `Polynomial.C` | $x$ is constant | $x$ est constant | $x$ ist konstant | $x$ je konstantní | (missing) | CS |
| 224 | `distance_Noun` | 2708 | `Dist.dist` | $x$ has a distance | $x$ a une distance | $x$ hat einen Abstand | $x$ má vzdálenost | (missing) | FR DE CS |
| 225 | `integrable_Adj` | 2688 | `MeasureTheory.Integrable` | $x$ is integrable | $x$ est intégrable | $x$ ist integrierbar | $x$ je integrovatelné | (missing) | CS |
| 226 | `successor_Noun` | 2676 | `SuccOrder` | $x$ has a successor | $x$ a un successeur | $x$ hat einen Nachfolger | $x$ má následník | (missing) | FR DE CS |
| 227 | `point_Noun` | 2665 | `CategoryTheory.Functor.fromPUnit` | $x$ has a point | $x$ a un point | $x$ hat einen Punkt | $x$ má bod | (missing) | CS |
| 228 | `representation_Noun` | 2610 | `Rep` | $x$ has a representation | $x$ a une représentation | $x$ hat eine Darstellung | $x$ má reprezentaci | (missing) | CS |
| 229 | `positive_Adj` | 2597 | `ENNReal.ofReal` | $x$ is positive | $x$ est positif | $x$ ist positiv | $x$ je kladné | $x$ är positivt | CS |
| 230 | `degree_Noun` | 2546 | `Polynomial.natDegree` | $x$ has a degree | $x$ a un degré | $x$ hat einen Grad | $x$ má stupeň | (missing) | FR DE CS |
| 231 | `disjoint_Adj` | 2546 | `Disjoint` | $x$ is disjoint | $x$ est disjoint | $x$ ist disjunkt | $x$ je disjunktní | (missing) | DE CS |
| 232 | `injection_Noun` | 2536 | `CategoryTheory.Limits.pushout.inr` | $x$ has an injection | $x$ a une injection | $x$ hat eine Injektion | $x$ má injekci | (missing) | FR DE CS |
| 233 | `of_degree_Prep` | 2516 | `Matrix.GeneralLinearGroup` | the set of degree $x$ is positive | l'ensemble de degré $x$ est positif | die Menge vom Grad $x$ ist positiv | množina stupně $x$ je kladná | mängden av grad $x$ är positiv |  |
| 234 | `cochain_Noun` | 2508 | `CochainComplex` | $x$ has a cochain | $x$ a une cochaîne | $x$ hat eine Kokette | $x$ má kořetězec | $x$ har en kokedja | EN FR DE CS SV |
| 235 | `nontrivial_Adj` | 2486 | `Nontrivial` | $x$ is nontrivial | $x$ est non trivial | $x$ ist nichttrivial | $x$ je netriviální | $x$ är icke-trivialt | FR DE CS SV |
| 236 | `homeomorphism_Noun` | 2464 | `Homeomorph` | $x$ has a homeomorphism | $x$ a un homéomorphisme | $x$ hat einen Homöomorphismus | $x$ má homeomorfismus | (missing) | FR DE CS |
| 237 | `multilinear_Adj` | 2449 | `ContinuousMultilinearMap` | $x$ is multilinear | $x$ est multilinéaire | $x$ ist multilinear | $x$ je multilineární | (missing) | CS |
| 238 | `metric_Adj` | 2444 | `MetricSpace` | $x$ is metric | $x$ est métrique | $x$ ist metrisch | $x$ je metrické | (missing) | CS |
| 239 | `subobject_Noun` | 2415 | `CategoryTheory.Comma.left` | $x$ has a subobject | $x$ a un sous-objet | $x$ hat ein Unterobjekt | $x$ má podobjekt | (missing) | FR DE CS |
| 240 | `division_Noun` | 2380 | `DivisionRing` | $x$ has a division | $x$ a une division | $x$ hat eine Division | $x$ má dělení | (missing) | FR DE CS |
| 241 | `unity_Noun` | 2370 | `CategoryTheory.MonoidalCategoryStruct.tensorUnit` | $x$ has a unity | $x$ a une unité | $x$ hat eine Eins | $x$ má jednotu | (missing) | FR DE CS |
| 242 | `cocone_Noun` | 2364 | `CategoryTheory.Limits.Cocone` | $x$ has a cocone | $x$ a un cocône | $x$ hat einen Kokegel | $x$ má kokužel | $x$ har en kokon | EN FR DE CS SV |
| 243 | `lower_Adj` | 2363 | `MeasureTheory.lintegral` | $x$ is lower | $x$ est inférieur | $x$ ist unter | $x$ je dolní | $x$ är undre | EN FR DE CS SV |
| 244 | `valuation_Noun` | 2363 | `Valuation` | $x$ has a valuation | $x$ a une valuation | $x$ hat eine Bewertung | $x$ má valuaci | (missing) | FR DE CS |
| 245 | `with_fiber_Prep` | 2363 | `Bundle.TotalSpace` | the set with fiber $x$ is positive | l'ensemble de fibre $x$ est positif | die Menge mit Faser $x$ ist positiv | množina s vláknem $x$ je kladná | mängden med fiber $x$ är positiv | EN FR DE CS SV |
| 246 | `coefficient_Noun` | 2356 | `Nat.choose` | $x$ has a coefficient | $x$ a un coefficient | $x$ hat einen Koeffizienten | $x$ má koeficient | (missing) | DE CS |
| 247 | `chain_Noun` | 2355 | `WellFoundedLT` | $x$ has a chain | $x$ a une chaîne | $x$ hat eine Kette | $x$ má řetězec | (missing) | FR DE CS |
| 248 | `interval_Noun` | 2319 | `unitInterval` | $x$ has an interval | $x$ a un intervalle | $x$ hat ein Intervall | $x$ má interval | (missing) | CS |
| 249 | `congruence_Noun` | 2317 | `RingCon` | $x$ has a congruence | $x$ a une congruence | $x$ hat eine Kongruenz | $x$ má kongruenci | (missing) | FR DE CS |
| 250 | `countable_Adj` | 2310 | `SecondCountableTopology` | $x$ is countable | $x$ est dénombrable | $x$ ist abzählbar | $x$ je spočetné | (missing) | FR DE CS |
| 251 | `summation_Noun` | 2309 | `SummationFilter.unconditional` | $x$ has a summation | $x$ a une sommation | $x$ hat eine Summation | $x$ má sumaci | (missing) | FR DE CS |
| 252 | `adjunction_Noun` | 2251 | `CategoryTheory.Adjunction` | $x$ has an adjunction | $x$ a une adjonction | $x$ hat eine Adjunktion | $x$ má adjunkci | (missing) | FR DE CS |
| 253 | `homotopy_Noun` | 2229 | `HomologicalComplex.HasHomotopyCofiber` | $x$ has a homotopy | $x$ a une homotopie | $x$ hat eine Homotopie | $x$ má homotopii | $x$ har en homotopi | CS |
| 254 | `polynomial_Adj` | 2184 | `Polynomial.C` | $x$ is polynomial | $x$ est polynomial | $x$ ist polynomial | $x$ je polynomiální | (missing) | FR DE CS |
| 255 | `neighbourhood_Noun` | 2181 | `nhdsWithin` | $x$ has a neighbourhood | $x$ a un voisinage | $x$ hat eine Umgebung | $x$ má okolí | (missing) | FR DE CS |
| 256 | `infinite_Adj` | 2170 | `NumberField.InfinitePlace` | $x$ is infinite | $x$ est infini | $x$ ist unendlich | $x$ je nekonečné | $x$ är oändligt | CS |
| 257 | `associator_Noun` | 2168 | `CategoryTheory.MonoidalCategoryStruct.associator` | $x$ has an associator | $x$ a un associateur | $x$ hat einen Assoziator | $x$ má asociátor | (missing) | FR DE CS |
| 258 | `vectorial_Adj` | 2168 | `MeasureTheory.VectorMeasure` | $x$ is vector | $x$ est vectoriel | $x$ ist vektoriell | $x$ je vektorové | (missing) | EN FR DE CS |
| 259 | `base_Noun` | 2157 | `Units.val` | $x$ has a base | $x$ a une base | $x$ hat eine Basis | $x$ má bázi | (missing) | FR DE CS |
| 260 | `Borel_ProperName` | 2146 | `BorelSpace` | $x$ has a Borel set | $x$ a un ensemble de Borel | $x$ hat eine BorelMenge | $x$ má Borelovu množinu | $x$ har en Borelmängd |  |
| 261 | `ordinal_Noun` | 2134 | `Ordinal` | $x$ has an ordinal | $x$ a un ordinal | $x$ hat eine Ordinalzahl | $x$ má ordinál | (missing) | FR DE CS |
| 262 | `form_Noun` | 2117 | `QuadraticForm` | $x$ has a form | $x$ a une forme | $x$ hat eine Form | $x$ má formu | $x$ har en form | CS |
| 263 | `symmetric_Adj` | 2116 | `Sym2` | $x$ is symmetric | $x$ est symétrique | $x$ ist symmetrisch | $x$ je symetrické | $x$ är symmetriskt | CS |
| 264 | `Hausdorff_Adj` | 2112 | `T2Space` | $x$ is Hausdorff | $x$ est séparé | $x$ ist hausdorffsch | $x$ je hausdorffovské | $x$ är Hausdorff | EN FR DE CS SV |
| 265 | `carrier_Noun` | 2108 | `AddSubsemigroup.carrier` | $x$ has a carrier | $x$ a un ensemble sous-jacent | $x$ hat eine Trägermenge | $x$ má nosič | (missing) | FR DE CS |
| 266 | `evaluation_Noun` | 2105 | `Polynomial.aeval` | $x$ has an evaluation | $x$ a une évaluation | $x$ hat eine Auswertung | $x$ má vyhodnocení | (missing) | FR DE CS |
| 267 | `unitor_Noun` | 2082 | `CategoryTheory.MonoidalCategoryStruct.leftUnitor` | $x$ has a unitor | $x$ a un unitor | $x$ hat einen Unitor | $x$ má unitor | $x$ har en unitor | EN FR DE CS SV |
| 268 | `finite_dimensional_Adj` | 2076 | `FiniteDimensional` | $x$ is finite-dimensional | $x$ est de dimension finie | $x$ ist endlichdimensional | $x$ je konečněrozměrné | (missing) | EN FR DE CS |
| 269 | `monomorphism_Noun` | 2071 | `CategoryTheory.Mono` | $x$ has a monomorphism | $x$ a un monomorphisme | $x$ hat einen Monomorphismus | $x$ má monomorfismus | (missing) | FR DE CS |
| 270 | `least_Adj` | 2054 | `OrderBot` | $x$ is least | $x$ est plus petit | $x$ ist kleinst | $x$ je nejmenší | (missing) | FR DE CS |
| 271 | `convex_Adj` | 2052 | `Convex` | $x$ is convex | $x$ est convexe | $x$ ist konvex | $x$ je konvexní | $x$ är konvext | CS |
| 272 | `property_Noun` | 2040 | `CategoryTheory.ObjectProperty` | $x$ has a property | $x$ a une propriété | $x$ hat eine Invariante | $x$ má vlastnost | (missing) | CS |
| 273 | `triangle_Noun` | 2030 | `CategoryTheory.Pretriangulated.Triangle` | $x$ has a triangle | $x$ a un triangle | $x$ hat ein Dreieck | $x$ má trojúhelník | $x$ har en triangel | DE CS |
| 274 | `diagonal_Adj` | 2008 | `CategoryTheory.Functor.const` | $x$ is diagonal | $x$ est diagonal | $x$ ist diagonal | $x$ je diagonální | $x$ är diagonalt | DE CS |
| 275 | `diagram_Noun` | 1985 | `CategoryTheory.Limits.pair` | $x$ has a diagram | $x$ a un diagramme | $x$ hat ein Diagramm | $x$ má diagram | (missing) | CS |
| 276 | `pushout_Noun` | 1985 | `CategoryTheory.Limits.pushout` | $x$ has a pushout | $x$ a une somme amalgamée | $x$ hat einen Pushout | $x$ má pushout | (missing) | FR DE CS |
| 277 | `isometric_Adj` | 1956 | `LinearIsometryEquiv` | $x$ is isometric | $x$ est isométrique | $x$ ist isometrisch | $x$ je izometrické | $x$ är isometriskt | EN FR DE CS SV |
| 278 | `language_Noun` | 1945 | `FirstOrder.Language` | $x$ has a language | $x$ a un langage | $x$ hat eine Sprache | $x$ má jazyk | $x$ har ett språk | DE CS |
| 279 | `binary_Adj` | 1942 | `Ordnode` | $x$ is binary | $x$ est binaire | $x$ ist zweistellig | $x$ je binární | $x$ är binärt | CS |
| 280 | `defined_by_Prep` | 1925 | `CategoryTheory.ObjectProperty.FullSubcategory` | the set defined by $x$ is positive | l'ensemble défini par $x$ est positif | die Menge definiert durch $x$ ist positiv | množina definovaný $x$ je kladná | mängden definierad av $x$ är positiv |  |
| 281 | `continuously_Adverb` | 1898 | `ContDiff` | $x$ is continuously positive | $x$ est continûment positif | $x$ ist stetig positiv | $x$ je spojitě kladné | $x$ är kontinuerligt positivt | EN FR DE CS SV |
| 282 | `coalgebra_Noun` | 1884 | `CoalgebraStruct` | $x$ has a coalgebra | $x$ a une cogèbre | $x$ hat eine Koalgebra | $x$ má koalgebru | $x$ har en koalgebra | EN FR DE CS SV |
| 283 | `total_Adj` | 1871 | `Bundle.TotalSpace` | $x$ is total | $x$ est total | $x$ ist total | $x$ je úplné | $x$ är totalt | CS SV |
| 284 | `finitely_generated_Adj` | 1868 | `Module.Finite` | $x$ is finitely generated | $x$ est finiment engendré | $x$ ist endlich erzeugt | $x$ je konečně generované | $x$ är ändligt genererat | EN FR DE CS SV |
| 285 | `permutation_Noun` | 1863 | `Equiv.Perm` | $x$ has a permutation | $x$ a une permutation | $x$ hat eine Permutation | $x$ má permutaci | $x$ har en permutation | CS |
| 286 | `distributive_Adj` | 1852 | `DistribMulAction` | $x$ is distributive | $x$ est distributif | $x$ ist distributiv | $x$ je distributivní | $x$ är distributivt | CS SV |
| 287 | `independent_Adj` | 1847 | `LinearIndependent` | $x$ is independent | $x$ est indépendant | $x$ ist unabhängig | $x$ je nezávislé | (missing) | CS |
| 288 | `induced_Adj` | 1841 | `AlgebraicGeometry.Spec.map` | $x$ is induced | $x$ est induit | $x$ ist induziert | $x$ je indukované | (missing) | DE CS |
| 289 | `normal_Adj` | 1822 | `Subgroup.Normal` | $x$ is normal | $x$ est normal | $x$ ist normal | $x$ je normální | (missing) | CS |
| 290 | `Lebesgue_ProperName` | 1804 | `MeasureTheory.lintegral` | $x$ has a Lebesgue set | $x$ a un ensemble de Lebesgue | $x$ hat eine LebesgueMenge | $x$ má Lebesgueovu množinu | $x$ har en Lebesguemängd |  |
| 291 | `unconditional_Adj` | 1803 | `SummationFilter.unconditional` | $x$ is unconditional | $x$ est inconditionnel | $x$ ist unbedingt | $x$ je bezpodmínečné | $x$ är ovillkorligt | EN FR DE CS SV |
| 292 | `first_order_Adj` | 1784 | `FirstOrder.Language` | $x$ is first-order | $x$ est du premier ordre | $x$ ist erster Stufe | $x$ je prvořádové | $x$ är första ordningens | EN FR DE CS SV |
| 293 | `cospan_Noun` | 1767 | `CategoryTheory.Limits.WalkingCospan` | $x$ has a cospan | $x$ a un cospan | $x$ hat einen Kospann | $x$ má kospan | (missing) | EN FR DE CS |
| 294 | `greatest_Adj` | 1737 | `OrderTop` | $x$ is greatest | $x$ est plus grand | $x$ ist größt | $x$ je největší | (missing) | FR DE CS |
| 295 | `formal_Adj` | 1723 | `FormalMultilinearSeries` | $x$ is formal | $x$ est formel | $x$ ist formal | $x$ je formální | $x$ är formellt | DE CS |
| 296 | `list_Noun` | 1720 | `SimpleGraph.Walk.support` | $x$ has a list | $x$ a une liste | $x$ hat eine Liste | $x$ má seznam | (missing) | FR DE CS |
| 297 | `unique_Adj` | 1718 | `Unique` | $x$ is unique | $x$ est unique | $x$ ist eindeutig | $x$ je jednoznačné | (missing) | FR DE CS |
| 298 | `non_unital_Adj` | 1703 | `NonUnitalNormedRing` | $x$ is non-unital | $x$ est non unitaire | $x$ ist nichtunital | $x$ je bez jednotky | $x$ är icke-unitalt | EN FR DE CS SV |
| 299 | `weak_Adj` | 1690 | `CategoryTheory.HasWeakSheafify` | $x$ is weak | $x$ est faible | $x$ ist schwach | $x$ je slabé | $x$ är svagt | CS SV |
| 300 | `biproduct_Noun` | 1686 | `CategoryTheory.Limits.biprod` | $x$ has a biproduct | $x$ a un biproduit | $x$ hat ein Biprodukt | $x$ má biprodukt | (missing) | FR DE CS |
| 301 | `trivial_Adj` | 1686 | `modelWithCornersSelf` | $x$ is trivial | $x$ est trivial | $x$ ist trivial | $x$ je triviální | (missing) | CS |
| 302 | `cohomological_Adj` | 1664 | `ComplexShape.up` | $x$ is cohomological | $x$ est cohomologique | $x$ ist kohomologisch | $x$ je kohomologické | (missing) | FR DE CS |
| 303 | `fiber_Noun` | 1651 | `FiberBundle` | $x$ has a fiber | $x$ a une fibre | $x$ hat eine Faser | $x$ má vlákno | (missing) | FR DE CS |
| 304 | `semilattice_Noun` | 1628 | `SemilatticeSup` | $x$ has a semilattice | $x$ a un demi-treillis | $x$ hat einen Halbverband | $x$ má polosvaz | $x$ har ett halvgitter | FR DE CS SV |
| 305 | `imaginary_Adj` | 1622 | `Complex.I` | $x$ is imaginary | $x$ est imaginaire | $x$ ist imaginär | $x$ je imaginární | (missing) | DE CS |
| 306 | `maximal_Adj` | 1610 | `IsMax` | $x$ is maximal | $x$ est maximal | $x$ ist maximal | $x$ je maximální | $x$ är maximalt | CS SV |
| 307 | `local_Adj` | 1607 | `IsLocalRing` | $x$ is local | $x$ est local | $x$ ist lokal | $x$ je lokální | (missing) | CS |
| 308 | `modulo_Prep` | 1597 | `HMod.hMod` | the set modulo $x$ is positive | l'ensemble modulo $x$ est positif | die Menge modulo $x$ ist positiv | množina modulo $x$ je kladná | mängden modulo $x$ är positiv |  |
| 309 | `Yoneda_Noun` | 1582 | `CategoryTheory.yoneda` | $x$ has a Yoneda | $x$ a un Yoneda | $x$ hat einen Yoneda | $x$ má Yonedu | $x$ har en Yoneda | EN FR DE CS SV |
| 310 | `subspace_Noun` | 1577 | `AffineSubspace` | $x$ has a subspace | $x$ a un sous-espace | $x$ hat einen Unterraum | $x$ má podprostor | (missing) | CS |
| 311 | `base_Adj` | 1570 | `Bundle.Trivialization.baseSet` | $x$ is base | $x$ est basique | $x$ ist zugrundeliegend | $x$ je základní | (missing) | FR DE CS |
| 312 | `of_length_Prep` | 1564 | `CategoryTheory.ComposableArrows` | the set of length $x$ is positive | l'ensemble de longueur $x$ est positif | die Menge der Länge $x$ ist positiv | množina délky $x$ je kladná | mängden av längd $x$ är positiv | EN FR DE CS SV |
| 313 | `quadratic_Adj` | 1562 | `QuadraticForm` | $x$ is quadratic | $x$ est quadratique | $x$ ist quadratisch | $x$ je kvadratické | $x$ är kvadratiskt | CS |
| 314 | `square_Noun` | 1559 | `Sym2` | $x$ has a square | $x$ a un carré | $x$ hat ein Quadrat | $x$ má čtverec | $x$ har en kvadrat | DE CS SV |
| 315 | `version_Noun` | 1554 | `Multiplicative` | $x$ has a version | $x$ a une version | $x$ hat eine Version | $x$ má verzi | (missing) | FR DE CS |
| 316 | `length_Noun` | 1539 | `SimplexCategory.len` | $x$ has a length | $x$ a une longueur | $x$ hat eine Länge | $x$ má délku | (missing) | FR DE CS |
| 317 | `cycle_Noun` | 1534 | `CategoryTheory.ShortComplex.LeftHomologyData.K` | $x$ has a cycle | $x$ a un cycle | $x$ hat einen Zyklus | $x$ má cyklus | (missing) | DE CS |
| 318 | `path_Noun` | 1534 | `Path` | $x$ has a path | $x$ a un chemin | $x$ hat einen Weg | $x$ má cestu | (missing) | DE CS |
| 319 | `regular_Adj` | 1531 | `Cardinal.IsRegular` | $x$ is regular | $x$ est régulier | $x$ ist regelmäßig | $x$ je regulární | (missing) | CS |
| 320 | `completion_Noun` | 1523 | `CategoryTheory.Idempotents.Karoubi` | $x$ has a completion | $x$ a une complétion | $x$ hat eine Vervollständigung | $x$ má zúplnění | (missing) | FR DE CS |
| 321 | `standard_Adj` | 1508 | `SSet.stdSimplex` | $x$ is standard | $x$ est standard | $x$ ist standardmäßig | $x$ je standardní | (missing) | DE CS |
| 322 | `subring_Noun` | 1506 | `Subring` | $x$ has a subring | $x$ a un sous-anneau | $x$ hat einen Unterring | $x$ má podokruh | (missing) | FR DE CS |
| 323 | `operation_Noun` | 1491 | `Star` | $x$ has an operation | $x$ a une opération | $x$ hat eine Verknüpfung | $x$ má operaci | $x$ har en operator | CS |
| 324 | `predecessor_Noun` | 1484 | `PredOrder` | $x$ has a predecessor | $x$ a un prédécesseur | $x$ hat einen Vorgänger | $x$ má předchůdce | $x$ har en föregångare | FR DE CS SV |
| 325 | `bound_Noun` | 1475 | `BddAbove` | $x$ has a bound | $x$ a une borne | $x$ hat eine Schranke | $x$ má mez | (missing) | FR DE CS |
| 326 | `integer_Noun` | 1475 | `NumberField.RingOfIntegers` | $x$ has an integer | $x$ a un entier | $x$ hat eine ganze Zahl | $x$ má celé číslo | $x$ har ett heltal | CS |
| 327 | `Bochner_ProperName` | 1472 | `MeasureTheory.integral` | $x$ has a Bochner set | $x$ a un ensemble de Bochner | $x$ hat eine BochnerMenge | $x$ má Bochnerovu množinu | $x$ har en Bochnermängd |  |
| 328 | `curve_Noun` | 1466 | `WeierstrassCurve` | $x$ has a curve | $x$ a un courbe | $x$ hat eine Kurve | $x$ má křivku | $x$ har en kurva | CS |
| 329 | `matroid_Noun` | 1456 | `Matroid` | $x$ has a matroid | $x$ a un matroïde | $x$ hat ein Matroid | $x$ má matroid | (missing) | CS |
| 330 | `associated_with_Prep` | 1445 | `ModuleCat.of` | the set associated with $x$ is positive | l'ensemble associé à $x$ est positif | die Menge assoziiert zu $x$ ist positiv | množina přidružený k $x$ je kladná | mängden associerad med $x$ är positiv |  |
| 331 | `pairing_Noun` | 1442 | `RootPairing` | $x$ has a pairing | $x$ a un appariement | $x$ hat eine Paarung | $x$ má párování | (missing) | FR DE CS |
| 332 | `epimorphism_Noun` | 1437 | `CategoryTheory.Epi` | $x$ has an epimorphism | $x$ a un épimorphisme | $x$ hat einen Epimorphismus | $x$ má epimorfismus | (missing) | FR DE CS |
| 333 | `vector_Noun` | 1437 | `Matrix.vecEmpty` | $x$ has a vector | $x$ a un vecteur | $x$ hat einen Vektor | $x$ má vektor | $x$ har en vektor | CS |
| 334 | `coefficient_Adj` | 1429 | `AddMonoidAlgebra.coeff` | $x$ is coefficient | $x$ est de coefficients | $x$ ist koeffizientenweise | $x$ je koeficientové | (missing) | FR DE CS |
| 335 | `equal_Adj` | 1421 | `MeasureTheory.AEEqFun` | $x$ is equal | $x$ est égal | $x$ ist gleich | $x$ je rovné | $x$ är lika | FR DE CS SV |
| 336 | `fraction_Noun` | 1414 | `IsFractionRing` | $x$ has a fraction | $x$ a une fraction | $x$ hat einen Bruch | $x$ má zlomek | (missing) | FR DE CS |
| 337 | `bundle_Noun` | 1413 | `FiberBundle` | $x$ has a bundle | $x$ a un fibré | $x$ hat ein Bündel | $x$ má svazek | (missing) | FR DE CS |
| 338 | `slice_Noun` | 1406 | `CategoryTheory.Over` | $x$ has a slice | $x$ a une tranche | $x$ hat eine Scheibe | $x$ má plátek | (missing) | FR DE CS |
| 339 | `logarithm_Noun` | 1404 | `Real.log` | $x$ has a logarithm | $x$ a un logarithme | $x$ hat einen Logarithmus | $x$ má logaritmus | (missing) | FR DE CS |
| 340 | `forgetful_Adj` | 1403 | `CategoryTheory.forget` | $x$ is forgetful | $x$ est oublieux | $x$ ist vergesslich | $x$ je zapomínající | (missing) | FR DE CS |
| 341 | `Weierstrass_ProperName` | 1401 | `WeierstrassCurve` | $x$ has a Weierstrass set | $x$ a un ensemble de Weierstrass | $x$ hat eine WeierstrassMenge | $x$ má Weierstrassovu množinu | $x$ har en Weierstrassmängd |  |
| 342 | `nonzero_Adj` | 1397 | `NeZero` | $x$ is nonzero | $x$ est non nul | $x$ ist von Null verschieden | $x$ je nenulové | (missing) | FR DE CS |
| 343 | `dense_Adj` | 1390 | `DenselyOrdered` | $x$ is dense | $x$ est dense | $x$ ist dicht | $x$ je husté | $x$ är tätt | CS |
| 344 | `intersection_Noun` | 1386 | `Set.iInter` | $x$ has an intersection | $x$ a une intersection | $x$ hat einen Durchschnitt | $x$ má průnik | (missing) | FR DE CS |
| 345 | `dual_Adj` | 1383 | `Module.Dual` | $x$ is dual | $x$ est dual | $x$ ist dual | $x$ je duální | (missing) | CS |
| 346 | `cartesian_Adj` | 1378 | `CategoryTheory.CartesianMonoidalCategory` | $x$ is cartesian | $x$ est cartésien | $x$ ist kartesisch abgeschlossen | $x$ je kartézské | (missing) | CS |
| 347 | `edge_Noun` | 1362 | `SimpleGraph.edgeSet` | $x$ has an edge | $x$ a une arête | $x$ hat eine Kante | $x$ má hranu | (missing) | DE CS |
| 348 | `presieve_Noun` | 1361 | `CategoryTheory.Presieve` | $x$ has a presieve | $x$ a un précrible | $x$ hat ein Präsieb | $x$ má předsíto | $x$ har ett presåll | EN FR DE CS SV |
| 349 | `alternating_Adj` | 1342 | `ContinuousAlternatingMap` | $x$ is alternating | $x$ est alterné | $x$ ist alternierend | $x$ je alternující | (missing) | EN FR DE CS |
| 350 | `cokernel_Noun` | 1341 | `CategoryTheory.Limits.cokernel` | $x$ has a cokernel | $x$ a un conoyau | $x$ hat einen Kokern | $x$ má kojádro | (missing) | FR DE CS |
| 351 | `intermediate_Adj` | 1340 | `IntermediateField` | $x$ is intermediate | $x$ est intermédiaire | $x$ ist intermediär | $x$ je mezilehlé | (missing) | FR DE CS |
| 352 | `proper_Adj` | 1340 | `Filter.NeBot` | $x$ is proper | $x$ est propre | $x$ ist echt | $x$ je vlastní | $x$ är äkta | CS |
| 353 | `single_Adj` | 1336 | `Pi.single` | $x$ is single | $x$ est simple | $x$ ist einzeln | $x$ je jediné | (missing) | FR DE CS |
| 354 | `counit_Noun` | 1332 | `CategoryTheory.Equivalence.counitIso` | $x$ has a counit | $x$ a une coünité | $x$ hat eine Koeinheit | $x$ má kojednotku | $x$ har en koenhet | EN FR DE CS SV |
| 355 | `operator_Noun` | 1332 | `ClosureOperator` | $x$ has an operator | $x$ a un opérateur | $x$ hat einen Operator | $x$ má operátor | (missing) | CS |
| 356 | `directed_Adj` | 1312 | `IsDirectedOrder` | $x$ is directed | $x$ est orienté | $x$ ist gerichtet | $x$ je orientované | $x$ är riktat | CS |
| 357 | `angle_Noun` | 1293 | `Real.Angle` | $x$ has an angle | $x$ a un angle | $x$ hat einen Winkel | $x$ má úhel | (missing) | DE CS |
| 358 | `subsingleton_Noun` | 1290 | `Subsingleton` | $x$ has a subsingleton | $x$ a un sous-singleton | $x$ hat ein Subsingleton | $x$ má subsingleton | $x$ har en subsingleton | FR DE CS SV |
| 359 | `family_Noun` | 1282 | `Algebra.Generators` | $x$ has a family | $x$ a une famille | $x$ hat eine Familie | $x$ má rodinu | (missing) | DE CS |
| 360 | `strong_Adj` | 1282 | `StrongDual` | $x$ is strong | $x$ est fort | $x$ ist stark | $x$ je silné | (missing) | CS |
| 361 | `braided_Adj` | 1267 | `CategoryTheory.BraidedCategory` | $x$ is braided | $x$ est tressé | $x$ ist verzopft | $x$ je spletené | (missing) | DE CS |
| 362 | `exponential_Noun` | 1257 | `Real.exp` | $x$ has an exponential | $x$ a une exponentielle | $x$ hat eine Exponentialfunktion | $x$ má exponenciálu | (missing) | FR DE CS |
| 363 | `join_Noun` | 1255 | `SemilatticeSup` | $x$ has a join | $x$ a une borne supérieure | $x$ hat ein Sup | $x$ má spojení | $x$ har ett supremum | FR DE CS SV |
| 364 | `adjoint_Noun` | 1246 | `GaloisConnection` | $x$ has an adjoint | $x$ a un adjoint | $x$ hat eine Adjungierte | $x$ má adjungovaná matice | (missing) | FR DE CS |
| 365 | `volume_Noun` | 1239 | `MeasureTheory.MeasureSpace.volume` | $x$ has a volume | $x$ a un volume | $x$ hat ein Volumen | $x$ má objem | (missing) | FR DE CS |
| 366 | `conditionally_Adverb` | 1232 | `ConditionallyCompleteLinearOrder` | $x$ is conditionally positive | $x$ est conditionnellement positif | $x$ ist bedingt positiv | $x$ je podmíněně kladné | $x$ är villkorligt positivt | EN FR DE CS SV |
| 367 | `condition_Noun` | 1229 | `WellFoundedLT` | $x$ has a condition | $x$ a une condition | $x$ hat eine Bedingung | $x$ má podmínku | (missing) | FR DE CS |
| 368 | `invariant_Adj` | 1220 | `SubMulAction` | $x$ is invariant | $x$ est stable | $x$ ist invariant | $x$ je invariantní | (missing) | DE CS |
| 369 | `rational_Adj` | 1219 | `NNRat` | $x$ is rational | $x$ est rationnel | $x$ ist rational | $x$ je racionální | $x$ är rationellt | CS |
| 370 | `ball_Noun` | 1214 | `Metric.closedBall` | $x$ has a ball | $x$ a une boule | $x$ hat eine Kugel | $x$ má kouli | (missing) | CS |
| 371 | `change_Noun` | 1212 | `CategoryTheory.MorphismProperty.IsStableUnderBaseChange` | $x$ has a change | $x$ a un changement | $x$ hat einen Wechsel | $x$ má změnu | (missing) | FR DE CS |
| 372 | `seminorm_Noun` | 1206 | `Seminorm` | $x$ has a seminorm | $x$ a une semi-norme | $x$ hat eine Halbnorm | $x$ má seminormu | $x$ har en seminorm | EN FR DE CS SV |
| 373 | `walk_Noun` | 1203 | `SimpleGraph.Walk` | $x$ has a walk | $x$ a une marche | $x$ hat einen Kantenzug | $x$ má procházku | (missing) | FR DE CS |
| 374 | `endomorphism_Noun` | 1197 | `Module.End` | $x$ has an endomorphism | $x$ a un endomorphisme | $x$ hat einen Endomorphismus | $x$ má endomorfismus | (missing) | DE CS |
| 375 | `with_radius_Prep` | 1167 | `Metric.closedBall` | the set with radius $x$ is positive | l'ensemble de rayon $x$ est positif | die Menge mit Radius $x$ ist positiv | množina s poloměrem $x$ je kladná | mängden med radie $x$ är positiv | EN FR DE CS SV |
| 376 | `Galois_ProperName` | 1165 | `GaloisConnection` | $x$ has a Galois set | $x$ a un ensemble de Galois | $x$ hat eine GaloisMenge | $x$ má Galoisovu množinu | $x$ har en Galoismängd |  |
| 377 | `source_Noun` | 1165 | `PartialEquiv.source` | $x$ has a source | $x$ a une source | $x$ hat eine Quelle | $x$ má zdroj | (missing) | FR DE CS |
| 378 | `pushforward_Noun` | 1157 | `MeasureTheory.Measure.map` | $x$ has a pushforward | $x$ a une image directe | $x$ hat einen Pushforward | $x$ má dopředný obraz | $x$ har en framskjutning | EN FR DE CS SV |
| 379 | `sieve_Noun` | 1156 | `CategoryTheory.Sieve` | $x$ has a sieve | $x$ a un crible | $x$ hat ein Sieb | $x$ má síto | $x$ har ett såll | EN FR DE CS SV |
| 380 | `decreasing_Adj` | 1148 | `Antitone` | $x$ is decreasing | $x$ est décroissant | $x$ ist fallend | $x$ je klesající | (missing) | FR DE CS |
| 381 | `strongly_measurable_Adj` | 1145 | `MeasureTheory.AEStronglyMeasurable` | $x$ is strongly measurable | $x$ est fortement mesurable | $x$ ist stark messbar | $x$ je silně měřitelné | $x$ är starkt mätbart | EN FR DE CS SV |
| 382 | `satisfy_Verb` | 1135 | `WellFoundedLT` | $x$ satisfies | $x$ vérifie | $x$ erfüllt | $x$ splňuje | (missing) | EN FR DE CS |
| 383 | `faithful_Adj` | 1133 | `FaithfulSMul` | $x$ is faithful | $x$ est fidèle | $x$ ist treu | $x$ je věrné | (missing) | CS |
| 384 | `minimal_Adj` | 1132 | `minpoly` | $x$ is minimal | $x$ est minimal | $x$ ist minimal | $x$ je minimální | $x$ är minimalt | FR DE CS SV |
| 385 | `isometry_Noun` | 1130 | `LinearIsometry` | $x$ has an isometry | $x$ a une isométrie | $x$ hat eine Isometrie | $x$ má izometrii | (missing) | FR DE CS |
| 386 | `pseudofunctor_Noun` | 1129 | `CategoryTheory.Pseudofunctor` | $x$ has a pseudofunctor | $x$ a un pseudofoncteur | $x$ hat einen Pseudofunktor | $x$ má pseudofunktor | $x$ har en pseudofunktor | EN FR DE CS SV |
| 387 | `semigroup_Noun` | 1128 | `Semigroup` | $x$ has a semigroup | $x$ a un demi-groupe | $x$ hat eine Halbgruppe | $x$ má pologrupu | (missing) | CS |
| 388 | `adjacent_Adj` | 1119 | `SimpleGraph.Adj` | $x$ is adjacent | $x$ est adjacent | $x$ ist benachbart | $x$ je sousední | $x$ är närliggande | EN FR DE CS SV |
| 389 | `characteristic_Noun` | 1118 | `CharP` | $x$ has a characteristic | $x$ a une caractéristique | $x$ hat eine Charakteristik | $x$ má charakteristiku | (missing) | FR DE CS |
| 390 | `divisor_Noun` | 1113 | `NormalizedGCDMonoid` | $x$ has a divisor | $x$ a un diviseur | $x$ hat einen Teiler | $x$ má dělitele | (missing) | FR DE CS |
| 391 | `spectral_Adj` | 1110 | `CategoryTheory.Abelian.SpectralObject` | $x$ is spectral | $x$ est spectral | $x$ ist spektral | $x$ je spektrální | (missing) | CS |
| 392 | `cancellative_Adj` | 1107 | `IsOrderedCancelAddMonoid` | $x$ is cancellative | $x$ est cancellatif | $x$ ist kürzbar | $x$ je kancelativní | $x$ är förkortningsbart | DE CS SV |
| 393 | `hypercover_Noun` | 1107 | `CategoryTheory.PreZeroHypercover` | $x$ has a hypercover | $x$ a un hyperrecouvrement | $x$ hat eine Hyperüberdeckung | $x$ má hyperpokrytí | $x$ har en hyperövertäckning | EN FR DE CS SV |
| 394 | `circle_Noun` | 1106 | `Circle` | $x$ has a circle | $x$ a un cercle | $x$ hat einen Kreis | $x$ má kružnici | $x$ har en cirkel | CS |
| 395 | `comma_Noun` | 1095 | `CategoryTheory.Comma` | $x$ has a comma | $x$ a une virgule | $x$ hat ein Komma | $x$ má čárku | (missing) | FR DE CS |
| 396 | `opposite_Adj` | 1084 | `CategoryTheory.Pretriangulated.opShiftFunctorEquivalence` | $x$ is opposite | $x$ est opposé | $x$ ist entgegengesetzt | $x$ je opačné | (missing) | DE CS |
| 397 | `direct_Adj` | 1069 | `DirectSum` | $x$ is direct | $x$ est direct | $x$ ist direkt | $x$ je přímé | (missing) | CS |
| 398 | `of_characteristic_zero_Adj` | 1066 | `CharZero` | $x$ is of characteristic zero | $x$ est de caractéristique nulle | $x$ ist von Charakteristik null | $x$ je charakteristiky nula | $x$ är av karakteristik noll | EN FR DE CS SV |
| 399 | `subsemiring_Noun` | 1057 | `Subsemiring` | $x$ has a subsemiring | $x$ a un sous-semi-anneau | $x$ hat einen Unterhalbring | $x$ má podpolookruh | $x$ har en delhalvring | EN FR DE CS SV |
| 400 | `floor_Noun` | 1056 | `FloorRing` | $x$ has a floor | $x$ a un plancher | $x$ hat einen Boden | $x$ má podlahu | (missing) | FR DE CS |
| 401 | `generator_Noun` | 1049 | `Module.Relations.G` | $x$ has a generator | $x$ a un générateur | $x$ hat einen Erzeuger | $x$ má generátor | (missing) | FR DE CS |
| 402 | `coercion_Noun` | 1047 | `UpperHalfPlane.coe` | $x$ has a coercion | $x$ a une coercition | $x$ hat eine Koerzion | $x$ má koerci | $x$ har en koercion | EN FR DE CS SV |
| 403 | `graded_Adj` | 1045 | `CategoryTheory.GradedObject` | $x$ is graded | $x$ est gradué | $x$ ist graduiert | $x$ je graduované | (missing) | CS |
| 404 | `half_Adj` | 1035 | `UpperHalfPlane` | $x$ is half | $x$ est demi | $x$ ist halb | $x$ je poloviční | (missing) | FR DE CS |
| 405 | `orthogonal_Adj` | 1035 | `Submodule.HasOrthogonalProjection` | $x$ is orthogonal | $x$ est orthogonal | $x$ ist orthogonal | $x$ je ortogonální | (missing) | CS |
| 406 | `center_Noun` | 1028 | `EuclideanGeometry.Sphere.center` | $x$ has a center | $x$ a un centre | $x$ hat ein Zentrum | $x$ má střed | (missing) | FR DE CS |
| 407 | `projective_Adj` | 1026 | `WeierstrassCurve.Projective` | $x$ is projective | $x$ est projectif | $x$ ist projektiv | $x$ je projektivní | (missing) | CS |
| 408 | `section_Noun` | 1025 | `CategoryTheory.Functor.sections` | $x$ has a section | $x$ a une section | $x$ hat einen Schnitt | $x$ má řez | (missing) | FR DE CS |
| 409 | `exponential_Adj` | 1015 | `ExpChar` | $x$ is exponential | $x$ est exponentiel | $x$ ist exponentiell | $x$ je exponenciální | $x$ är exponentiellt | CS |
| 410 | `truncated_Adj` | 1007 | `SimplexCategory.Truncated` | $x$ is truncated | $x$ est tronqué | $x$ ist abgeschnitten | $x$ je komolé | (missing) | DE CS |
| 411 | `principal_Adj` | 991 | `Filter.principal` | $x$ is principal | $x$ est principal | $x$ ist prinzipal | $x$ je hlavní | (missing) | DE CS |
| 412 | `common_commoner_Adj` | 989 | `NormalizedGCDMonoid` | $x$ is common | $x$ est commun | $x$ ist gemeinsam | $x$ je obecné | (missing) | FR DE CS |
| 413 | `with_centre_Prep` | 989 | `Metric.closedBall` | the set with centre $x$ is positive | l'ensemble de centre $x$ est positif | die Menge mit Mittelpunkt $x$ ist positiv | množina se středem $x$ je kladná | mängden med centrum $x$ är positiv | EN FR DE CS SV |
| 414 | `calculus_Noun` | 979 | `ContinuousFunctionalCalculus` | $x$ has a calculus | $x$ a un calcul | $x$ hat einen Kalkül | $x$ má kalkulus | (missing) | FR DE CS |
| 415 | `plane_Noun` | 977 | `UpperHalfPlane` | $x$ has a plane | $x$ a un plan | $x$ hat eine Ebene | $x$ má rovinu | (missing) | FR DE CS |
| 416 | `subcategory_Noun` | 977 | `CategoryTheory.ObjectProperty.FullSubcategory` | $x$ has a subcategory | $x$ a une sous-catégorie | $x$ hat eine Unterkategorie | $x$ má podkategorii | (missing) | FR DE CS |
| 417 | `presentation_Noun` | 976 | `Algebra.Presentation` | $x$ has a presentation | $x$ a une présentation | $x$ hat eine Präsentation | $x$ má prezentaci | (missing) | FR DE CS |
| 418 | `character_Noun` | 973 | `AddChar` | $x$ has a character | $x$ a un caractère | $x$ hat einen Charakter | $x$ má charakter | (missing) | CS |
| 419 | `general_Adj` | 973 | `Matrix.GeneralLinearGroup` | $x$ is general | $x$ est général | $x$ ist allgemein | $x$ je obecné | (missing) | DE CS |
| 420 | `subcomplex_Noun` | 967 | `SSet.Subcomplex` | $x$ has a subcomplex | $x$ a un sous-complexe | $x$ hat einen Unterkomplex | $x$ má podkomplex | $x$ har ett delkomplex | EN FR DE CS SV |
| 421 | `initial_Adj` | 962 | `CategoryTheory.Limits.HasInitial` | $x$ is initial | $x$ est initial | $x$ ist initial | $x$ je počáteční | (missing) | DE CS |
| 422 | `pretriangulated_Adj` | 951 | `CategoryTheory.Pretriangulated` | $x$ is pretriangulated | $x$ est prétriangulé | $x$ ist prätrianguliert | $x$ je pretriangulované | $x$ är pretriangulerat | EN FR DE CS SV |
| 423 | `costructured_Adj` | 937 | `CategoryTheory.CostructuredArrow` | $x$ is costructured | $x$ est costructuré | $x$ ist kostrukturiert | $x$ je kostrukturované | $x$ är kostrukturerat | EN FR DE CS SV |
| 424 | `quiver_Noun` | 936 | `Quiver` | $x$ has a quiver | $x$ a un carquois | $x$ hat einen Köcher | $x$ má toulec | (missing) | FR DE CS |
| 425 | `bijection_Noun` | 928 | `Multiplicative.ofAdd` | $x$ has a bijection | $x$ a une bijection | $x$ hat eine Bijektion | $x$ má bijekci | (missing) | FR DE CS |
| 426 | `flip_Noun` | 925 | `CategoryTheory.Functor.flip` | $x$ has a flip | $x$ a un retournement | $x$ hat eine Vertauschung | $x$ má prohození | $x$ har ett byte | EN FR DE CS SV |
| 427 | `Dedekind_ProperName` | 920 | `IsDedekindDomain` | $x$ has a Dedekind set | $x$ a un ensemble de Dedekind | $x$ hat eine DedekindMenge | $x$ má Dedekindovu množinu | $x$ har en Dedekindmängd |  |
| 428 | `decision_Noun` | 917 | `Decidable` | $x$ has a decision | $x$ a une décision | $x$ hat ein Entscheidungs | $x$ má rozhodnutí | $x$ har ett beslut | FR DE CS SV |
| 429 | `procedure_Noun` | 917 | `Decidable` | $x$ has a procedure | $x$ a une procédure | $x$ hat ein Verfahren | $x$ má proceduru | $x$ har en procedur | FR DE CS SV |
| 430 | `tangent_Adj` | 916 | `TangentSpace` | $x$ is tangent | $x$ est tangent | $x$ ist tangential | $x$ je tečné | (missing) | FR DE CS |
| 431 | `increasing_Adj` | 915 | `StrictMono` | $x$ is increasing | $x$ est croissant | $x$ ist wachsend | $x$ je rostoucí | (missing) | EN FR DE CS |
| 432 | `forward_Adj` | 913 | `Filter.map` | $x$ is forward | $x$ est avant | $x$ ist direkt | $x$ je dopředné | (missing) | FR DE CS |
| 433 | `pairwise_Adj` | 912 | `Pairwise` | $x$ is pairwise | $x$ est deux à deux | $x$ ist paarweise | $x$ je párové | (missing) | FR DE CS |
| 434 | `bijective_Adj` | 910 | `Function.Bijective` | $x$ is bijective | $x$ est bijectif | $x$ ist bijektiv | $x$ je bijektivní | (missing) | FR DE CS |
| 435 | `bialgebra_Noun` | 907 | `BialgHom` | $x$ has a bialgebra | $x$ a une bigèbre | $x$ hat eine Bialgebra | $x$ má bialgebru | (missing) | FR DE CS |
| 436 | `sheafification_Noun` | 905 | `CategoryTheory.HasWeakSheafify` | $x$ has a sheafification | $x$ a une faisceautisation | $x$ hat eine Garbifizierung | $x$ má sheafifikaci | (missing) | FR DE CS |
| 437 | `factorization_Noun` | 902 | `UniqueFactorizationMonoid` | $x$ has a factorization | $x$ a une factorisation | $x$ hat eine Faktorisierung | $x$ má faktorizaci | $x$ har en faktorisering | FR DE CS SV |
| 438 | `second_countable_Adj` | 901 | `SecondCountableTopology` | $x$ is second-countable | $x$ est à base dénombrable | $x$ ist zweitabzählbar | $x$ je splňující druhý axiom spočetnosti | $x$ är andrauppräkneligt | EN FR DE CS SV |
| 439 | `non_zero_divisor_Noun` | 892 | `nonZeroDivisors` | $x$ has a non-zero-divisor | $x$ a un non-diviseur de zéro | $x$ hat einen Nichtnullteiler | $x$ má nedělitele nuly | $x$ har en icke-nolldelare | EN FR DE CS SV |
| 440 | `composable_Adj` | 891 | `CategoryTheory.ComposableArrows` | $x$ is composable | $x$ est composable | $x$ ist komponierbar | $x$ je složitelné | (missing) | FR DE CS |
| 441 | `precoverage_Noun` | 891 | `AlgebraicGeometry.Scheme.precoverage` | $x$ has a precoverage | $x$ a un prérecouvrement | $x$ hat eine Präüberdeckung | $x$ má předpokrytí | (missing) | EN FR DE CS |
| 442 | `multicospan_Noun` | 889 | `CategoryTheory.Limits.WalkingMulticospan` | $x$ has a multicospan | $x$ a un multicospan | $x$ hat einen Multikospann | $x$ má multikospan | (missing) | EN FR DE CS |
| 443 | `lax_Adj` | 881 | `CategoryTheory.LaxFunctor` | $x$ is lax | $x$ est lax | $x$ ist lax | $x$ je laxní | $x$ är laxt | EN FR DE CS SV |
| 444 | `derived_Adj` | 879 | `HasDerivedCategory` | $x$ is derived | $x$ est dérivé | $x$ ist abgeleitet | $x$ je odvozené | (missing) | CS |
| 445 | `square_Adj` | 879 | `Real.sqrt` | $x$ is square | $x$ est carré | $x$ ist quadratisch | $x$ je čtvercové | $x$ är kvadratiskt | DE CS |
| 446 | `groupoid_Noun` | 873 | `CategoryTheory.Groupoid` | $x$ has a groupoid | $x$ a un groupoïde | $x$ hat ein Gruppoid | $x$ má grupoid | (missing) | FR DE CS |
| 447 | `place_Noun` | 870 | `NumberField.InfinitePlace` | $x$ has a place | $x$ a une place | $x$ hat eine Stelle | $x$ má místo | (missing) | FR DE CS |
| 448 | `functional_Adj` | 869 | `ContinuousFunctionalCalculus` | $x$ is functional | $x$ est fonctionnel | $x$ ist funktional | $x$ je funkcionální | (missing) | DE CS |
| 449 | `archimedean_Noun` | 868 | `ArchimedeanClass` | $x$ has an archimedean | $x$ a un archimédien | $x$ hat eine Archimedizität | $x$ má archimédovskost | (missing) | EN FR DE CS |
| 450 | `determinant_Noun` | 858 | `Matrix.det` | $x$ has a determinant | $x$ a un déterminant | $x$ hat eine Determinante | $x$ má determinant | (missing) | DE CS |
| 451 | `target_Noun` | 837 | `PartialEquiv.target` | $x$ has a target | $x$ a une cible | $x$ hat ein Ziel | $x$ má cíl | (missing) | FR DE CS |
| 452 | `connected_Adj` | 835 | `SimpleGraph.ConnectedComponent` | $x$ is connected | $x$ est connexe | $x$ ist verbunden | $x$ je souvislé | (missing) | CS |
| 453 | `probability_Noun` | 835 | `MeasureTheory.IsProbabilityMeasure` | $x$ has a probability | $x$ a une probabilité | $x$ hat eine Wahrscheinlichkeit | $x$ má pravděpodobnost | $x$ har en sannolikhet | CS |
| 454 | `cast_Noun` | 834 | `Int.castRingHom` | $x$ has a cast | $x$ a une conversion | $x$ hat eine Umwandlung | $x$ má přetypování | $x$ har en omvandling | EN FR DE CS SV |
| 455 | `system_Noun` | 830 | `DirectedSystem` | $x$ has a system | $x$ a un système | $x$ hat ein System | $x$ má systém | $x$ har ett system | CS |
| 456 | `boolean_Adj` | 826 | `BooleanAlgebra` | $x$ is boolean | $x$ est booléen | $x$ ist boolesch | $x$ je booleovské | (missing) | FR DE CS |
| 457 | `multispan_Noun` | 825 | `CategoryTheory.Limits.WalkingMultispan` | $x$ has a multispan | $x$ a un multispan | $x$ hat einen Multispann | $x$ má multispan | (missing) | EN FR DE CS |
| 458 | `oplax_Adj` | 825 | `CategoryTheory.OplaxFunctor` | $x$ is oplax | $x$ est oplax | $x$ ist oplax | $x$ je oplaxní | $x$ är oplaxt | EN FR DE CS SV |
| 459 | `strict_Adj` | 824 | `HasStrictFDerivAt` | $x$ is strict | $x$ est strict | $x$ ist streng | $x$ je striktní | $x$ är strikt | FR DE CS SV |
| 460 | `meet_Adj` | 823 | `SemilatticeInf` | $x$ is meet | $x$ est inférieur | $x$ ist infimal | $x$ je průsekové | $x$ är infimalt | FR DE CS SV |
| 461 | `singleton_Noun` | 822 | `MeasurableSingletonClass` | $x$ has a singleton | $x$ a un singleton | $x$ hat eine einelementige Menge | $x$ má singleton | (missing) | DE CS |
| 462 | `Hahn_Noun` | 819 | `HahnSeries` | $x$ has a Hahn | $x$ a un Hahn | $x$ hat einen Hahn | $x$ má Hahn | $x$ har en Hahn | EN FR DE CS SV |
| 463 | `hom_Noun` | 819 | `CommRingCat.Hom.hom` | $x$ has a hom | $x$ a un hom | $x$ hat ein Hom | $x$ má hom | (missing) | FR DE CS |
| 464 | `unopposite_Noun` | 818 | `Quiver.Hom.unop` | $x$ has an unopposite | $x$ a un désopposé | $x$ hat ein Unopposit | $x$ má zrušení opaku | $x$ har en avmotsats | EN FR DE CS SV |
| 465 | `cover_Noun` | 816 | `AlgebraicGeometry.Scheme.OpenCover` | $x$ has a cover | $x$ a un recouvrement | $x$ hat eine Überdeckung | $x$ má pokrytí | (missing) | CS |
| 466 | `bilinear_Adj` | 811 | `LinearMap.BilinForm` | $x$ is bilinear | $x$ est bilinéaire | $x$ ist bilinear | $x$ je bilineární | (missing) | DE CS |
| 467 | `stalk_Noun` | 811 | `TopCat.Presheaf.stalk` | $x$ has a stalk | $x$ a une fibre | $x$ hat einen Halm | $x$ má stopku | (missing) | FR DE CS |
| 468 | `partition_Noun` | 810 | `Finpartition` | $x$ has a partition | $x$ a une partition | $x$ hat eine Partition | $x$ má rozklad | (missing) | FR DE CS |
| 469 | `summable_Adj` | 810 | `Summable` | $x$ is summable | $x$ est sommable | $x$ ist summierbar | $x$ je sčítatelné | $x$ är summerbart | EN FR DE CS SV |
| 470 | `covering_Adj` | 807 | `CategoryTheory.GrothendieckTopology.Cover` | $x$ is covering | $x$ est couvrant | $x$ ist überdeckend | $x$ je pokrývající | (missing) | FR DE CS |
| 471 | `resolution_Noun` | 805 | `CategoryTheory.ProjectiveResolution` | $x$ has a resolution | $x$ a une résolution | $x$ hat eine Auflösung | $x$ má rozlišení | (missing) | FR DE CS |
| 472 | `lexicographic_Adj` | 804 | `Lex` | $x$ is lexicographic | $x$ est lexicographique | $x$ ist lexikographisch | $x$ je lexikografické | $x$ är lexikografiskt | EN FR DE CS SV |
| 473 | `irreducible_Adj` | 801 | `Irreducible` | $x$ is irreducible | $x$ est irréductible | $x$ ist irreduzibl | $x$ je ireducibilní | $x$ är irreducibelt | CS SV |
| 474 | `smooth_Adj` | 797 | `ContMDiffMap` | $x$ is smooth | $x$ est lisse | $x$ ist glatt | $x$ je hladké | $x$ är glatt | CS |
| 475 | `immersion_Noun` | 793 | `AlgebraicGeometry.IsOpenImmersion` | $x$ has an immersion | $x$ a une immersion | $x$ hat eine Immersion | $x$ má imerzi | (missing) | FR DE CS |
| 476 | `subsemigroup_Noun` | 793 | `Subsemigroup` | $x$ has a subsemigroup | $x$ a un sous-demi-groupe | $x$ hat eine Unterhalbgruppe | $x$ má podpologrupu | $x$ har en delhalvgrupp | EN FR DE CS SV |
| 477 | `within_Prep` | 792 | `DifferentiableWithinAt` | the set within $x$ is positive | l'ensemble relativement à $x$ est positif | die Menge innerhalb von $x$ ist positiv | množina v rámci $x$ je kladná | mängden inom $x$ är positiv | EN FR DE CS SV |
| 478 | `multiplicity_Noun` | 791 | `multiplicity` | $x$ has a multiplicity | $x$ a une multiplicité | $x$ hat eine Vielfachheit | $x$ má násobnost | $x$ har en multiplicitet | FR DE CS SV |
| 479 | `exact_Adj` | 788 | `CategoryTheory.ShortComplex.Exact` | $x$ is exact | $x$ est exacte | $x$ ist exakt | $x$ je přesné | $x$ är exakt | CS |
| 480 | `sigma_Noun` | 788 | `SigmaCompactSpace` | $x$ has a sigma | $x$ a un sigma | $x$ hat ein Sigma | $x$ má sigmu | (missing) | FR DE CS |
| 481 | `with_constant_Prep` | 786 | `LipschitzWith` | the set with constant $x$ is positive | l'ensemble de constante $x$ est positif | die Menge mit Konstante $x$ ist positiv | množina s konstantou $x$ je kladná | mängden med konstant $x$ är positiv | EN FR DE CS SV |
| 482 | `sphere_Noun` | 785 | `Metric.sphere` | $x$ has a sphere | $x$ a une sphère | $x$ hat eine Sphäre | $x$ má sféru | (missing) | DE CS |
| 483 | `of_dimension_Prep` | 778 | `Affine.Simplex` | the set of dimension $x$ is positive | l'ensemble de dimension $x$ est positif | die Menge der Dimension $x$ ist positiv | množina dimenze $x$ je kladná | mängden av dimension $x$ är positiv | EN FR DE CS SV |
| 484 | `factor_Noun` | 777 | `Nat.primeFactors` | $x$ has a factor | $x$ a un facteur | $x$ hat einen Faktor | $x$ má faktor | $x$ har en faktor | FR DE CS SV |
| 485 | `of_characteristic_Prep` | 775 | `CharP` | the set of characteristic $x$ is positive | l'ensemble de caractéristique $x$ est positif | die Menge der Charakteristik $x$ ist positiv | množina charakteristiky $x$ je kladná | mängden av karakteristik $x$ är positiv | EN FR DE CS SV |
| 486 | `dependent_Adj` | 772 | `DFinsupp` | $x$ is dependent | $x$ est dépendant | $x$ ist abhängig | $x$ je závislé | (missing) | CS |
| 487 | `totally_Adverb` | 770 | `TotallyDisconnectedSpace` | $x$ is totally positive | $x$ est totalement positif | $x$ ist total positiv | $x$ je totálně kladné | $x$ är totalt positivt | EN FR DE CS SV |
| 488 | `s_finite_Adj` | 760 | `MeasureTheory.SFinite` | $x$ is s-finite | $x$ est s-fini | $x$ ist s-endlich | $x$ je s-konečné | $x$ är s-ändligt | EN FR DE CS SV |
| 489 | `invertible_Adj` | 756 | `Invertible` | $x$ is invertible | $x$ est inversible | $x$ ist invertierbar | $x$ je invertovatelné | (missing) | CS |
| 490 | `height_Noun` | 752 | `IsDedekindDomain.HeightOneSpectrum` | $x$ has a height | $x$ a une hauteur | $x$ hat eine Höhe | $x$ má výšku | (missing) | FR DE CS |
| 491 | `self_adjoint_Adj` | 752 | `IsSelfAdjoint` | $x$ is self-adjoint | $x$ est autoadjoint | $x$ ist selbstadjungiert | $x$ je samoadjungované | (missing) | EN FR DE CS |
| 492 | `profinite_Adj` | 749 | `Profinite` | $x$ is profinite | $x$ est profini | $x$ ist proendlich | $x$ je profinitní | (missing) | CS |
| 493 | `subtype_Noun` | 743 | `Function.Embedding.subtype` | $x$ has a subtype | $x$ a un sous-type | $x$ hat einen Untertyp | $x$ má podtyp | (missing) | FR DE CS |
| 494 | `torsion_free_Adj` | 738 | `Module.IsTorsionFree` | $x$ is torsion-free | $x$ est sans torsion | $x$ ist torsionsfrei | $x$ je beztorzní | $x$ är torsionsfritt | EN FR DE CS SV |
| 495 | `descending_Adj` | 737 | `WellFoundedLT` | $x$ is descending | $x$ est décroissant | $x$ ist fallend | $x$ je klesající | $x$ är fallande | EN FR DE CS SV |
| 496 | `pointed_Adj` | 729 | `PointedCone` | $x$ is pointed | $x$ est pointé | $x$ ist punktiert | $x$ je bodované | (missing) | CS |
| 497 | `with_coefficients_in_Prep` | 729 | `HahnSeries` | the set with coefficients in $x$ is positive | l'ensemble à coefficients dans $x$ est positif | die Menge mit Koeffizienten in $x$ ist positiv | množina s koeficienty v $x$ je kladná | mängden med koefficienter i $x$ är positiv |  |
| 498 | `filtered_Adj` | 728 | `CategoryTheory.IsFiltered` | $x$ is filtered | $x$ est filtrant | $x$ ist filtriert | $x$ je filtrované | $x$ är filtrerat | EN FR DE CS SV |
| 499 | `automorphism_Noun` | 726 | `MulAut` | $x$ has an automorphism | $x$ a un automorphisme | $x$ hat einen Automorphismus | $x$ má automorfismus | (missing) | FR DE CS |
| 500 | `filtration_Noun` | 724 | `MeasureTheory.Filtration` | $x$ has a filtration | $x$ a une filtration | $x$ hat eine Filtrierung | $x$ má filtraci | (missing) | FR DE CS |
| 501 | `cosine_Noun` | 721 | `Real.cos` | $x$ has a cosine | $x$ a un cosinus | $x$ hat einen Kosinus | $x$ má kosinus | (missing) | FR DE CS |
| 502 | `box_Noun` | 719 | `BoxIntegral.Box` | $x$ has a box | $x$ a un pavé | $x$ hat einen Quader | $x$ má kvádr | $x$ har en låda | EN FR DE CS SV |
| 503 | `Heyting_ProperName` | 717 | `HImp.himp` | $x$ has a Heyting set | $x$ a un ensemble d'Heyting | $x$ hat eine HeytingMenge | $x$ má Heytingovu množinu | $x$ har en Heytingmängd |  |
| 504 | `relative_to_Prep` | 714 | `fderivWithin` | the set relative to $x$ is positive | l'ensemble relativement à $x$ est positif | die Menge relativ zu $x$ ist positiv | množina vzhledem k $x$ je kladná | mängden relativt $x$ är positiv |  |
| 505 | `indicator_Noun` | 710 | `Set.indicator` | $x$ has an indicator | $x$ a un indicateur | $x$ hat einen Indikator | $x$ má indikátor | (missing) | FR DE CS |
| 506 | `variable_Noun` | 707 | `MvPolynomial.X` | $x$ has a variable | $x$ a une variable | $x$ hat eine Variable | $x$ má proměnnou | (missing) | CS |
| 507 | `sine_Noun` | 705 | `Real.sin` | $x$ has a sine | $x$ a un sinus | $x$ hat einen Sinus | $x$ má sinus | (missing) | FR DE CS |
| 508 | `minus_Noun` | 701 | `Filter.atBot` | $x$ has a minus | $x$ a un moins | $x$ hat ein Minus | $x$ má minus | $x$ har ett minus | EN FR DE CS SV |
| 509 | `interior_Noun` | 698 | `interior` | $x$ has an interior | $x$ a un intérieur | $x$ hat ein Innere | $x$ má vnitřek | (missing) | FR DE CS |
| 510 | `dimension_Noun` | 693 | `SSet.S.dim` | $x$ has a dimension | $x$ a une dimension | $x$ hat eine Dimension | $x$ má dimenzi | (missing) | FR DE CS |
| 511 | `coprime_Adj` | 688 | `Nat.Coprime` | $x$ is coprime | $x$ est premier entre eux | $x$ ist teilerfremd | $x$ je nesoudělné | $x$ är relativt prima | FR DE CS SV |
| 512 | `derivation_Noun` | 688 | `Derivation` | $x$ has a derivation | $x$ a une dérivation | $x$ hat eine Derivation | $x$ má derivaci | (missing) | FR DE CS |
| 513 | `primitive_Adj` | 688 | `IsPrimitiveRoot` | $x$ is primitive | $x$ est primitif | $x$ ist primitiv | $x$ je primitivní | (missing) | FR DE CS |
| 514 | `stable_Adj` | 687 | `CategoryTheory.MorphismProperty.IsStableUnderComposition` | $x$ is stable | $x$ est stable | $x$ ist stabil | $x$ je stabilní | (missing) | DE CS |
| 515 | `structured_Adj` | 686 | `CategoryTheory.StructuredArrow` | $x$ is structured | $x$ est structuré | $x$ ist strukturiert | $x$ je strukturované | $x$ är strukturerat | EN FR DE CS SV |
| 516 | `related_Adj` | 682 | `ComplexShape.Rel` | $x$ is related | (missing) | $x$ ist verwandt | $x$ je související | (missing) | DE CS |
| 517 | `right_Noun` | 679 | `CategoryTheory.StructuredArrow.Hom.right` | $x$ has a right | $x$ a un droit | $x$ hat eine rechte Seite | $x$ má právo | (missing) | FR DE CS |
| 518 | `real_object_Noun` | 678 | `ENNReal.toNNReal` | $x$ has a real | (missing) | (missing) | $x$ má reálné číslo | (missing) | EN CS |
| 519 | `involution_Noun` | 676 | `ContinuousStar` | $x$ has an involution | $x$ a une involution | $x$ hat eine Involution | $x$ má involuci | (missing) | FR DE CS |
| 520 | `conjugate_Adj` | 673 | `Matrix.conjTranspose` | $x$ is conjugate | $x$ est conjugué | $x$ ist konjugiert | $x$ je sdružené | (missing) | FR DE CS |
| 521 | `left_Noun` | 673 | `CategoryTheory.CostructuredArrow.Hom.left` | $x$ has a left | $x$ a une gauche | $x$ hat eine linke Seite | $x$ má levici | (missing) | FR DE CS |
| 522 | `sign_Noun` | 672 | `SignType` | $x$ has a sign | $x$ a un signe | $x$ hat ein Vorzeichen | $x$ má znaménko | (missing) | FR DE CS |
| 523 | `Archimedean_Adj` | 665 | `Archimedean` | $x$ is Archimedean | $x$ est archimédien | $x$ ist archimedisch | $x$ je archimédovské | (missing) | FR DE CS |
| 524 | `set_Adj` | 665 | `Module.Relations.G` | $x$ is set | $x$ est ensembliste | $x$ ist mengenartig | $x$ je množinové | (missing) | FR DE CS |
| 525 | `well_founded_Adj` | 665 | `WellFoundedLT` | $x$ is well-founded | $x$ est bien fondé | $x$ ist fundiert | $x$ je fundované | (missing) | FR DE CS |
| 526 | `fractional_Adj` | 655 | `FractionalIdeal` | $x$ is fractional | $x$ est fractionnaire | $x$ ist gebrochen | $x$ je zlomkové | (missing) | FR DE CS |
| 527 | `separable_Adj` | 655 | `Algebra.IsSeparable` | $x$ is separable | $x$ est séparable | $x$ ist separabel | $x$ je separabilní | (missing) | CS |
| 528 | `Euclidean_Adj` | 645 | `EuclideanSpace` | $x$ is Euclidean | $x$ est euclidien | $x$ ist euklidisch | $x$ je eukleidovské | (missing) | FR DE CS |
| 529 | `transform_Noun` | 643 | `CategoryTheory.Limits.CatCospanTransform` | $x$ has a transform | $x$ a une transformée | $x$ hat eine Transformierte | $x$ má transformaci | (missing) | DE CS |
| 530 | `line_Noun` | 642 | `AffineMap.lineMap` | $x$ has a line | $x$ a une droite | $x$ hat eine Gerade | $x$ má přímku | (missing) | FR DE CS |
| 531 | `numerator_Noun` | 639 | `Rat.num` | $x$ has a numerator | $x$ a un numérateur | $x$ hat einen Zähler | $x$ má čitatel | (missing) | FR DE CS |
| 532 | `cell_Noun` | 636 | `Topology.RelCWComplex.cell` | $x$ has a cell | $x$ a une cellule | $x$ hat eine Zelle | $x$ má buňku | (missing) | FR DE CS |
| 533 | `chosen_Noun` | 636 | `CategoryTheory.Limits.ChosenPullback` | $x$ has a chosen | $x$ a un choisi | $x$ hat eine Auswahl | $x$ má výběr | (missing) | EN FR DE CS |
| 534 | `regular_Noun` | 636 | `IsLeftRegular` | $x$ has a regular | $x$ a un régulier | $x$ hat ein Reguläre | $x$ má regulár | (missing) | FR DE CS |
| 535 | `Noetherian_Adj` | 633 | `IsNoetherianRing` | $x$ is Noetherian | $x$ est noethérien | $x$ ist Noethersch | $x$ je noetherovské | (missing) | CS |
| 536 | `analytic_Adj` | 633 | `AnalyticAt` | $x$ is analytic | $x$ est analytique | $x$ ist analytisch | $x$ je analytické | $x$ är analytiskt | CS |
| 537 | `differential_Noun` | 631 | `HomologicalComplex.d` | $x$ has a differential | $x$ a une différentielle | $x$ hat ein Differential | $x$ má diferenciál | (missing) | FR DE CS |
| 538 | `Fourier_Noun` | 626 | `FourierTransform.fourier` | $x$ has a Fourier | $x$ a un Fourier | $x$ hat einen Fourier | $x$ má Fourier | $x$ har en Fourier | EN FR DE CS SV |
| 539 | `bracket_Noun` | 625 | `Bracket.bracket` | $x$ has a bracket | $x$ a un crochet | $x$ hat eine Klammer | $x$ má závorku | (missing) | FR DE CS |
| 540 | `nilpotent_Adj` | 625 | `IsNilpotent` | $x$ is nilpotent | $x$ est nilpotent | $x$ ist nilpotent | $x$ je nilpotentní | (missing) | FR DE CS |
| 541 | `constant_Noun` | 622 | `ProbabilityTheory.Kernel.const` | $x$ has a constant | $x$ a une constante | $x$ hat eine Konstante | $x$ má konstantu | (missing) | FR DE CS |
| 542 | `Cauchy_ProperName` | 621 | `CauSeq` | $x$ has a Cauchy set | $x$ a un ensemble de Cauchy | $x$ hat eine CauchyMenge | $x$ má Cauchyovu množinu | $x$ har en Cauchymängd |  |
| 543 | `algebraic_Adj` | 616 | `Algebra.IsAlgebraic` | $x$ is algebraic | $x$ est algébrique | $x$ ist algebraisch | $x$ je algebraické | $x$ är algebraiskt | CS |
| 544 | `residue_Noun` | 612 | `IsLocalRing.ResidueField` | $x$ has a residue | $x$ a un résidu | $x$ hat ein Residuum | $x$ má reziduum | (missing) | FR DE CS |
| 545 | `wide_Adj` | 610 | `CategoryTheory.Limits.WidePullbackShape` | $x$ is wide | $x$ est large | $x$ ist breit | $x$ je široké | (missing) | FR DE CS |
| 546 | `component_Adj` | 609 | `CategoryTheory.Limits.prod.snd` | $x$ is component | $x$ est composant | $x$ ist komponentenweise | $x$ je složkové | (missing) | FR DE CS |
| 547 | `oriented_Adj` | 608 | `Module.Oriented` | $x$ is oriented | $x$ est orienté | $x$ ist orientiert | $x$ je orientované | (missing) | DE CS |
| 548 | `disconnected_Adj` | 607 | `TotallyDisconnectedSpace` | $x$ is disconnected | $x$ est non connexe | $x$ ist unzusammenhängend | $x$ je nesouvislé | $x$ är osammanhängande | EN FR DE CS SV |
| 549 | `cycles_Noun` | 606 | `CategoryTheory.ShortComplex.cycles` | $x$ has a cycles | $x$ a un cycles | $x$ hat ein Zyklenobjekt | $x$ má cykly | $x$ har en cykler | EN FR DE CS SV |
| 550 | `non_associative_Adj` | 605 | `NonAssocRing` | $x$ is non-associative | $x$ est non associatif | $x$ ist nichtassoziativ | $x$ je neasociativní | $x$ är icke-associativt | EN FR DE CS SV |
| 551 | `weight_Noun` | 605 | `LieModule.Weight` | $x$ has a weight | $x$ a un poids | $x$ hat ein Gewicht | $x$ má váhu | $x$ har en vikt | EN FR DE CS SV |
| 552 | `Lipschitz_Adj` | 602 | `LipschitzWith` | $x$ is Lipschitz | $x$ est lipschitzien | $x$ ist Lipschitz-stetig | $x$ je lipschitzovské | $x$ är Lipschitzkontinuerligt | EN FR DE CS SV |
| 553 | `chart_Noun` | 602 | `extChartAt` | $x$ has a chart | $x$ a une carte | $x$ hat eine Karte | $x$ má mapu | (missing) | FR DE CS |
| 554 | `convolution_Noun` | 594 | `WithConv` | $x$ has a convolution | $x$ a une convolution | $x$ hat eine Faltung | $x$ má konvoluci | (missing) | FR DE CS |
| 555 | `whisker_Noun` | 592 | `CategoryTheory.Functor.isoWhiskerRight` | $x$ has a whisker | $x$ a une moustache | $x$ hat einen Whisker | $x$ má vous | (missing) | EN FR DE CS |
| 556 | `ideal_Adj` | 591 | `AlgebraicGeometry.Scheme.IdealSheafData` | $x$ is ideal | $x$ est idéal | $x$ ist ideal | $x$ je ideální | (missing) | FR DE CS |
| 557 | `intertwining_Noun` | 590 | `Representation.IntertwiningMap` | $x$ has an intertwining | $x$ a un entrelacement | $x$ hat eine Verflechtung | $x$ má propletení | $x$ har en sammanflätning | EN FR DE CS SV |
| 558 | `relative_Adj` | 590 | `Subgroup.relIndex` | $x$ is relative | $x$ est relatif | $x$ ist relativ | $x$ je relativní | (missing) | DE CS |
| 559 | `asymptotically_Adverb` | 587 | `Asymptotics.IsBigO` | $x$ is asymptotically positive | $x$ est asymptotiquement positif | $x$ ist asymptotisch positiv | $x$ je asymptoticky kladné | $x$ är asymptotiskt positivt | EN FR DE CS SV |
| 560 | `bicone_Noun` | 586 | `CategoryTheory.Limits.BinaryBicone` | $x$ has a bicone | $x$ a un bicône | $x$ hat einen Bikegel | $x$ má bikužel | (missing) | FR DE CS |
| 561 | `idempotent_Adj` | 584 | `CategoryTheory.Idempotents.Karoubi` | $x$ is idempotent | $x$ est idempotent | $x$ ist idempotent | $x$ je idempotentní | (missing) | CS |
| 562 | `decomposition_Noun` | 579 | `DirectSum.Decomposition` | $x$ has a decomposition | $x$ a une décomposition | $x$ hat ein Zerlegungs | $x$ má rozklad | $x$ har en uppdelning | DE CS SV |
| 563 | `flat_Adj` | 579 | `Module.Flat` | $x$ is flat | $x$ est plat | $x$ ist flach | $x$ je ploché | (missing) | CS |
| 564 | `top_Noun` | 579 | `AlgebraicGeometry.Scheme.Hom.appTop` | $x$ has a top | $x$ a un plus grand élément | $x$ hat ein größtes Element | $x$ má vrchol | (missing) | FR DE CS |
| 565 | `reflect_Verb` | 575 | `ComplexShape.Embedding.IsRelIff` | $x$ reflects | $x$ reflète | $x$ reflektiert | $x$ odráží | $x$ reflekterar | EN FR DE CS SV |
| 566 | `subgraph_Noun` | 575 | `SimpleGraph.Subgraph` | $x$ has a subgraph | $x$ a un sous-graphe | $x$ hat einen Teilgraphen | $x$ má podgraf | (missing) | DE CS |
| 567 | `subtraction_Noun` | 575 | `OrderedSub` | $x$ has a subtraction | $x$ a une soustraction | $x$ hat eine Subtraktion | $x$ má odčítání | (missing) | FR DE CS |
| 568 | `smallest_Adj` | 574 | `Cardinal.aleph0` | $x$ is smallest | $x$ est plus petit | $x$ ist kleinst | $x$ je nejmenší | $x$ är minst | EN FR DE CS SV |
| 569 | `trivialization_Noun` | 574 | `Bundle.Trivialization` | $x$ has a trivialization | $x$ a une trivialisation | $x$ hat eine Trivialisierung | $x$ má trivializaci | $x$ har en trivialisering | EN FR DE CS SV |
| 570 | `transpose_Noun` | 571 | `Matrix.transpose` | $x$ has a transpose | $x$ a une transposée | $x$ hat eine Transponierte | $x$ má transpozici | (missing) | FR DE CS |
| 571 | `conditional_Adj` | 565 | `MeasureTheory.condExp` | $x$ is conditional | $x$ est conditionnel | $x$ ist bedingt | $x$ je podmíněné | $x$ är betingat | CS |
| 572 | `grading_Noun` | 564 | `GradedRing` | $x$ has a grading | $x$ a une graduation | $x$ hat eine Graduierung | $x$ má graduaci | $x$ har en gradering | EN FR DE CS SV |
| 573 | `period_Noun` | 563 | `Function.Periodic` | $x$ has a period | $x$ a une période | $x$ hat eine Periode | $x$ má periodu | (missing) | FR DE CS |
| 574 | `uniformly_Adverb` | 561 | `UniformContinuous` | $x$ is uniformly positive | $x$ est uniformément positif | $x$ ist gleichäßig positiv | $x$ je stejnoměrně kladné | $x$ är likformigt positivt | CS |
| 575 | `size_Noun` | 560 | `CategoryTheory.Limits.HasColimitsOfSize` | $x$ has a size | $x$ a une taille | $x$ hat eine Größe | $x$ má velikost | $x$ har en storlek | EN FR DE CS SV |
| 576 | `uniformity_Noun` | 560 | `uniformity` | $x$ has a uniformity | $x$ a une uniformité | $x$ hat eine Uniformität | $x$ má uniformitu | $x$ har en uniformitet | EN FR DE CS SV |
| 577 | `conjugation_Noun` | 559 | `starRingEnd` | $x$ has a conjugation | $x$ a une conjugaison | $x$ hat eine Konjugation | $x$ má konjugaci | (missing) | FR DE CS |
| 578 | `bounded_above_Adj` | 557 | `BddAbove` | $x$ is bounded above | $x$ est majoré | $x$ ist nach oben beschränkt | $x$ je shora omezené | $x$ är uppåt begränsat | EN FR DE CS SV |
| 579 | `subscheme_Noun` | 550 | `AlgebraicGeometry.Scheme.Opens.toScheme` | $x$ has a subscheme | $x$ a un sous-schéma | $x$ hat ein Unterschema | $x$ má podschéma | (missing) | CS |
| 580 | `generalized_Adj` | 548 | `GeneralizedBooleanAlgebra` | $x$ is generalized | $x$ est généralisé | $x$ ist verallgemeinert | $x$ je zobecněné | (missing) | DE CS |
| 581 | `outer_Adj` | 548 | `MeasureTheory.OuterMeasure` | $x$ is outer | $x$ est extérieur | $x$ ist äußer | $x$ je vnější | (missing) | FR DE CS |
| 582 | `valuative_Adj` | 548 | `ValuativeRel` | $x$ is valuative | $x$ est valuatif | $x$ ist bewertungstheoretisch | $x$ je valuační | $x$ är valuativt | EN FR DE CS SV |
| 583 | `bounded_below_Adj` | 545 | `BddBelow` | $x$ is bounded below | $x$ est minoré | $x$ ist nach unten beschränkt | $x$ je zdola omezené | $x$ är nedåt begränsat | EN FR DE CS SV |
| 584 | `face_Noun` | 544 | `AlgebraicTopology.AlternatingFaceMapComplex.obj` | $x$ has a face | $x$ a une face | $x$ hat eine Seite | $x$ má stěnu | $x$ har en sida | EN FR DE CS SV |
| 585 | `normalization_Noun` | 544 | `NormalizationMonoid` | $x$ has a normalization | $x$ a une normalisation | $x$ hat eine Normalisierung | $x$ má normalizaci | (missing) | FR DE CS |
| 586 | `remainder_Noun` | 541 | `HMod.hMod` | $x$ has a remainder | $x$ a un reste | $x$ hat einen Rest | $x$ má zbytek | (missing) | FR DE CS |
| 587 | `of_class_Prep` | 533 | `IsManifold` | the set of class $x$ is positive | l'ensemble de classe $x$ est positif | die Menge der Klasse $x$ ist positiv | množina třídy $x$ je kladná | mängden av klass $x$ är positiv | EN FR DE CS SV |
| 588 | `equal_on_Adj3` | 531 | `Set.EqOn` | $x$ is equal to $y$ on $z$ | $x$ est égal à $y$ sur $z$ | $x$ ist gleich $y$ auf $z$ | $x$ je rovné $y$ na $z$ | $x$ är lika med $y$ på $z$ | EN FR DE CS SV |
| 589 | `multiple_Noun` | 530 | `ContinuousLinearMap.smulRight` | $x$ has a multiple | $x$ a un multiple | $x$ hat ein Vielfache | $x$ má násobek | (missing) | FR DE CS |
| 590 | `Coyoneda_Noun` | 529 | `CategoryTheory.coyoneda` | $x$ has a Coyoneda | $x$ a un Coyoneda | $x$ hat einen Coyoneda | $x$ má Coyonedu | $x$ har en Coyoneda | EN FR DE CS SV |
| 591 | `transformation_Noun` | 529 | `CategoryTheory.NatTrans` | $x$ has a transformation | $x$ a une transformation | $x$ hat eine Transformation | $x$ má transformaci | $x$ har en transformation | CS |
| 592 | `plus_Noun` | 528 | `Subgroup.HasDetPlusMinusOne` | $x$ has a plus | $x$ a un plus | $x$ hat ein Plus | $x$ má plus | $x$ har ett plus | EN FR DE CS SV |
| 593 | `special_Adj` | 527 | `Matrix.SpecialLinearGroup` | $x$ is special | $x$ est spécial | $x$ ist speziell | $x$ je speciální | (missing) | FR DE CS |
| 594 | `trace_Noun` | 527 | `Matrix.trace` | $x$ has a trace | $x$ a une trace | $x$ hat eine Spur | $x$ má stopu | (missing) | FR DE CS |
| 595 | `head_Noun` | 525 | `PFunctor.A` | $x$ has a head | $x$ a une tête | $x$ hat einen Kopf | $x$ má hlavu | (missing) | FR DE CS |
| 596 | `bifunctor_Noun` | 524 | `CategoryTheory.MonoidalCategory.curriedTensor` | $x$ has a bifunctor | $x$ a un bifoncteur | $x$ hat einen Bifunktor | $x$ má bifunktor | $x$ har en bifunktor | EN FR DE CS SV |
| 597 | `infinity_Noun` | 523 | `Filter.atBot` | $x$ has an infinity | $x$ a un infini | $x$ hat ein Unendlich | $x$ má nekonečno | (missing) | FR DE CS |
| 598 | `two_Name` | 522 | `Nat.AtLeastTwo` | two is positive | deux est positif | zwei ist positiv | dva je kladný | två är positiv |  |
| 599 | `comparison_Noun` | 521 | `Ord.compare` | $x$ has a comparison | $x$ a une comparaison | $x$ hat einen Vergleich | $x$ má porovnání | $x$ har en jämförelse | FR DE CS SV |
| 600 | `nondegenerate_Noun` | 520 | `SSet.Subcomplex.N` | $x$ has a nondegenerate | $x$ a un non dégénéré | $x$ hat eine Nichtausgeartetheit | $x$ má nedegenerovanost | (missing) | EN FR DE CS |
