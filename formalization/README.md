# Lean certificate

`TwoRounds.strict_reversal` is checked using Lean 4.30.0 and its standard library.

At two rounds and p = 1/1000, the count game gives Bob a strictly larger win probability than the game retaining Bob’s word. The kernel evaluates all four moves and sums the Bernoulli mass over each distinct terminal labeling. The independent check gave a probability difference of 959193585509605198936011999 / 1000¹². The full crossing interval and arbitrary-round lower comparison are outside this certificate.

[Source](Q2287Game.lean) · [Verification workflow](../.github/workflows/lean.yml)

To replay from the repository root with Lean 4.30.0 installed, run

```sh
lean -DwarningAsError=true formalization/Q2287Game.lean
```

The source requests an axiom report. The GitHub Actions workflow downloads the pinned compiler, verifies its SHA-256 and checks the source with warnings treated as errors.
