"""What the page says about single theorems and declarations."""
FOUNDATION = ('https://github.com/FormalizedFormalLogic/Foundation/blob/'
              '7c74089c2442ee211abfa1e2dd5a75091800f57b/Foundation/FirstOrder/Incompleteness/')

# theorems without a reading: theorem -> (why, [(name, kind, url, Lean source)])
UNREAD = {
    6: ('The statements below are copied from the linked repository and have no reading: they rest on its own '
        'formalization of first-order logic and arithmetic, which is not exported here.',
        [('LO.FirstOrder.Arithmetic.incomplete', 'theorem', FOUNDATION + 'First.lean#L24',
          'theorem incomplete (T : ArithmeticTheory) [T.Δ₁] [𝗥₀ ⪯ T] [T.SoundOnHierarchy 𝚺 1] :\n    Incomplete T'),
         ('LO.FirstOrder.Arithmetic.consistent_unprovable', 'theorem', FOUNDATION + 'Second.lean#L15',
          'variable (T : Theory ℒₒᵣ) [T.Δ₁] [𝗜𝚺₁ ⪯ T]\n\n'
          'theorem consistent_unprovable [Consistent T] :\n    T ⊬ ↑T.consistent')]),
    24: ('The proof is in Lean 3, with its own formalization of first-order logic and set theory, which the exporter '
         'for Lean 4 cannot read. The statement below is copied and has no reading.',
         [('independence_of_CH', 'theorem', 'https://github.com/flypitch/flypitch/blob/master/src/summary.lean',
           'theorem independence_of_CH : independent ZFC CH_f')]),
}

# theorems whose Lean statement here was written by hand
HAND = {
    31: 'The linked proof is in Lean 3; its statement and definition were translated to Lean 4 by hand.',
    36: 'The linked proof is in Lean 3; its statement was translated to Lean 4 by hand.',
    74: 'The list names the type <code>Nat</code>: Lean generates the induction principle <code>Nat.rec</code> from its '
        'definition. It is stated here for propositions, so that it can be read.',
    53: 'The proof is in a newer version of Mathlib than the rest of the page.',
    56: 'The proof is in a newer version of Mathlib than the rest of the page.',
    67: 'The proof is in a newer version of Mathlib than the rest of the page.',
}

DIV = 'In Lean, <code>a / 2</code> on natural numbers is the quotient rounded down.'
# declaration -> a note on what its reading does not say
REMARKS = {
    'EuclideanDomain.gcd': 'The definition is Euclid’s algorithm, which is in the Lean code only: Lean exports it as a '
                           'recursion on pairs, which says nothing to a reader.',
    'jacobiSym.quadratic_reciprocity': DIV,
    'legendreSym.quadratic_reciprocity': DIV,
    'Theorems100.inverse_triangle_sum': 'The term for k = 0 is 2/0, which is 0 in Lean.',
    'hasSum_zeta_two': 'The sum is over all natural numbers; the term for n = 0 is 1/0, which is 0 in Lean.',
    'Nat.gcd_eq_gcd_ab': '<code>gcdA x y</code> and <code>gcdB x y</code> are the integers that the extended Euclidean '
                         'algorithm computes.',
    'Theorems100.birthday_measure': 'The volume is the uniform probability on the functions from 23 people to 365 days.',
    'Ballot.ballot_problem': 'The left-hand side is the uniform probability, on the sequences with p votes 1 and q votes '
                             '−1, that the count stays positive.',
}
