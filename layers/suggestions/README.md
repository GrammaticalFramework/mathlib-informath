# Suggested entries

Each file here is one suggested symbol-table entry, `<constant>.dkgf`, made by the
**suggest** button of the synoptic view ([synopsis.html](../../synopsis.html)) or by hand:

```
# Nat.Prime (2650 uses): Nat.Prime (p : Nat) : Prop
# was: "#1 is prime"
# the usual wording
Nat__Prime : "#1 is a prime number" | "#1 is prime"
```

The lines starting with `#` are comments. The entry line is in Informath's `.dkgf` format:
the constant's Dedukti name (`.` written `__`), then its variants separated by `|`:
wordings in quotes, where `#1`, `#2`, ... are the explicit arguments of the Lean signature,
and formulas in dollars (`$#1 \mid #2$`).

A pull request that adds or changes files here is checked by
`.github/workflows/check-suggestions.yml`, which runs

    python3 scripts/check-layer.py layers/suggestions/<files>

with the current Informath grammar: every variant must parse, and the first wording must
agree with the Lean type (a sentence for a predicate, a noun for a type, a noun phrase
for anything else) and use the arguments that the signature has.

After review, `python3 scripts/accept-suggestions.py` moves the accepted suggestions into
`layers/revised.dkgf` (in place of the constant's earlier entry there, if any) and removes
their files; `python3 definition-table.py` then brings them into `definitions.dkgf`, and the
next build of the index uses them. Entries for constants of Lean's core (`Exists`,
`List.length`) go by hand to `mathlib.dkgf` instead.
