# Q2287: a two-round counterexample to the upper comparison

**Result.** In the exact model of Cardona-Tobón, Sturm and Swart,
`P_2^{ab}(1/1000) > P_2^{aB}(1/1000)`. In fact the strict
inequality holds whenever `0 < p < 1/597`. This refutes the
joint universal comparison. It does not refute or settle the
other comparison, `P_n^{Ab}(p) ≤ P_n^{ab}(p)`.

**Exact source.** Natalia Cardona-Tobón, Anja Sturm and Jan M. Swart,
*A min-max random game on a graph that is not a tree*, arXiv:2409.02660v1,
§1.1, immediately after Proposition 1,
[printed p. 2 / PDF p. 2](https://arxiv.org/pdf/2409.02660v1#page=2),
also [§1.4, printed p. 12 / PDF p. 12](https://arxiv.org/pdf/2409.02660v1#page=12).
The target sentence is: “We conjecture that similarly
\(P_n^{ab}(p)\le P_n^{aB}(p)\) and \(P_n^{ab}(p)\ge P_n^{Ab}(p)\),
but we have not been able to prove this.”
The pinned catalog entry is [Q2287](https://github.com/10m-u/open-problems-catalog/blob/ca8d4d44ba3db527f19f28928c240168f545ecfe/problems/mathematics/probability-stochastic-processes-part-2.md#q2287).

## Rules and winning configurations

Alice and Bob each make two binary moves, alternating with Alice first.
They see the terminal labels, which are independent Bernoulli(p) Bob-win
indicators on distinct outcomes (not on histories). In ab the outcome
is the pair of move counts; in aB it is Alice's count and Bob's two-bit
word. Accordingly the tables have three rows, indexed by Alice's count
0, 1, 2, and respectively three or four columns. Bob's first move fixes
the two available columns for his final move. The allowed column sets
are {0,1} and {1,2} in ab, and {00,01} and {10,11} in aB.

For a fixed first move a of Alice, the only rows she can reach by her
second move are a and a+1. Bob can force a win from there if and only if
he can choose a first move whose available-column set contains a winning
cell in each of those two rows. He gets to choose his last move after
Alice chooses the row. Thus Bob can win the full game exactly when
this condition holds for both pairs of rows (0,1) and (1,2).

In particular, Bob cannot force a win with fewer than three winning
cells, and with exactly three he needs one in each row. Denote the
resulting column triple by (c0,c1,c2).

* In aB the column sets are disjoint. The two adjacent-row conditions
  say that c0 and c1, and c1 and c2, have the same initial bit. Hence
  there are 2·2³ = 16 successful triples.
* In ab the column sets overlap in column 1. If c1=1, either column
  set is available for the tests involving the middle row, so the two
  outer columns are arbitrary: 3² = 9 triples. If c1=0 then both
  outer columns are in {0,1}; if c1=2 they are in {1,2}. These give
  2²+2² more triples, or 17 in total.

## Strict inequality at a rational p

In ab, the disjoint successful configurations with exactly three winning
cells have total probability 17 p³(1−p)⁶. Bernoulli's inequality gives
`P_2^{ab}(p) ≥ 17p³ − 102p⁴` for 0≤p≤1. In aB, the probability
from successful configurations with exactly three winning cells is at
most 16p³. Any larger configuration has at least one four-element set
of Bob-win cells among 12 cells; the union bound adds at most
binom(12,4)p⁴ = 495p⁴. Consequently
`P_2^{ab}(p) − P_2^{aB}(p) ≥ p³(1 − 597p)`.
At p=1/1000 the lower bound is strictly positive. This is an analytic,
not asymptotic-only or floating-point, counterexample.

