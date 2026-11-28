# A Two-Round Counterexample to a Minimax Probability Comparison

[![Lean · two-round counterexample](https://github.com/DannyExperiments/two-round-minimax-counterexample/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/two-round-minimax-counterexample/actions/workflows/lean.yml)
[![Repository verification](https://github.com/DannyExperiments/two-round-minimax-counterexample/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/two-round-minimax-counterexample/actions/workflows/verify.yml) · [![Replay verification](https://github.com/DannyExperiments/two-round-minimax-counterexample/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/two-round-minimax-counterexample/actions/workflows/replay.yml) · [![PDF build](https://github.com/DannyExperiments/two-round-minimax-counterexample/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/two-round-minimax-counterexample/actions/workflows/pdf.yml)
[![DOI](visualization/version-doi.svg)](https://doi.org/10.5281/zenodo.24624848)

**In count-based minimax games, does the Bob-win probability always satisfy P⁽ᴬᵇ⁾ ≤ P⁽ᵃᵇ⁾ ≤ P⁽ᵃᴮ⁾?** The asserted upper comparison fails at two rounds and p = 1/1000. At two rounds it fails exactly below the unique interior crossing p* ≈ 0.02784860524522, and the lower comparison is strict for every interior p.

[PDF](paper/manuscript.pdf) · [LaTeX](paper/manuscript.tex) · [Original question](https://arxiv.org/pdf/2409.02660v1#page=2) · [Catalog Q2287](https://github.com/10m-u/open-problems-catalog/blob/ca8d4d44ba3db527f19f28928c240168f545ecfe/problems/mathematics/probability-stochastic-processes-part-2.md#q2287)

## Illustrated guide

![Three green marks illustrate a winning terminal table in the count game. Both row-pair tests use the shared middle mark, with a different first bit of Bob in each branch.](visualization/construction.gif)

Three green marks illustrate a winning terminal table in the count game. Both row-pair tests use the shared middle mark, with a different first bit of Bob in each branch. [Open the explorer](visualization/index.html) · [Download offline explorer](https://raw.githubusercontent.com/DannyExperiments/two-round-minimax-counterexample/v1.0.0/visualization/construction-explorer.zip) · [Rendering source](visualization/render.py)

## Proof idea

Bob wins each initial Alice branch if one of his two column pairs contains a win in both allowed rows. In the count game, the middle column belongs to both pairs. This produces 17 successful three-cell configurations against 16 when Bob’s word is recorded. Conditioning on the shared middle row gives exact probabilities and the crossing polynomial.

[Full proof](proof/PROBLEM_AND_PROOF.md) · [Exact two-round analysis](proof/EXACT_TWO_ROUND.md)

## Reproduce the checks

The independent standard-library replay evaluates all 8,704 terminal labelings across the three games by four-ply minimax, then checks the probability polynomials, rational counterexample, crossing transformation and the signs of the exact rational root bracket. [Replay instructions](REPRODUCIBILITY.md) · [Math audit](audits/public_safe_reports/MATHEMATICAL_AUDIT.md) · [Literature audit](audits/public_safe_reports/LITERATURE_AUDIT.md)

The upper comparison is false as a universal claim. The lower comparison for arbitrary round count, critical threshold order and critical limits remain outside this result.

## Lean verification

At two rounds and p = 1/1000, the count game gives Bob a strictly larger win probability than the game retaining Bob’s word. The kernel evaluates all four moves and sums the Bernoulli mass over each distinct terminal labeling. The independent check gave a probability difference of 959193585509605198936011999 / 1000¹². The full crossing interval and arbitrary-round lower comparison are outside this certificate. [Lean source and replay](formalization/README.md)
