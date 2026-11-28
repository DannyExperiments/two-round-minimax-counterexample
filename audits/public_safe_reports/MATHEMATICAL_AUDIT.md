# Q2287 independent proof audit

**Verdict. High confidence PASS** for the universal upper counterexample and the two-round supplement, pending the director's independent review.

1. The four plies are Alice, Bob, Alice, Bob. Applying the min-max Boolean recursion backward gives OR, AND, OR, AND. Independent labels are assigned per terminal cell. The reused middle row belongs to both initial Alice branches only when Alice is evaluated by count.
2. Condition on Alice's first bit. Bob's first bit is common to both later Alice choices in this branch. The fourth move can depend on her second bit, so the necessary and sufficient local condition is one column pair with a mark in each of the two rows. A different first bit of Bob can serve the other initial Alice branch. This catches the main potential quantifier reversal.
3. A winning configuration needs all three Alice-count rows occupied. Exactly three marks yield independently counted 4+9+4 successful placements in ab and 8+8 in aB. The explicit bound subtracts 102 and 495 using Bernoulli's inequality and a union bound, giving the positive rational witness.
4. The middle-row flag distribution is \(1-2q+s,2(q-s),s\). Only the outer rows are independent after conditioning on that row. With Alice's word instead, the two middle copies lie in disjoint pairs with independent labels. The lower two-round gap is the variance of the conditional success rate, which is nonconstant for every interior p.
5. An independent bottom-up game replay checked all \(2^9+2^{12}+2^{12}=8704\) terminal labellings, expanded the complete winning polynomials, verified the rational gap and coefficient transform, and checked the two exact rational bracket signs. The homogeneous substitution proves exactly one crossing on the open unit interval. The coincidence at one round is immediate from words and counts having the same two values.
6. The joint universal assertion is false because the universal upper inequality fails. The arbitrary-round lower comparison, threshold ordering and critical limits remain open in this work.

[Checked diagram](../../visualization/index.html). The diagonal three-cell count example satisfies both row-pair tests with different initial bits of Bob. This fixes the strategy quantifiers before counting.
