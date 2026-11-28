# Q2287 supplement: exact signs at two rounds

This supplements catalog result #73 without changing the tally. The conjecture and game are on [printed/PDF p. 2 of Cardona-Tobón–Sturm–Swart](https://arxiv.org/pdf/2409.02660v1#page=2); see also [p. 12](https://arxiv.org/pdf/2409.02660v1#page=12). The original #73 packet gives the exact source quote and the elementary fixed-parameter counterexample. Nothing below settles the lower inequality for general n.

Let q=2p−p². Each row has two flags, one for each initial Bob bit. A flag is on if the corresponding pair of columns contains a Bob win. Each flag is on with probability q. The probability s that both flags are on is q² in aB (disjoint pairs) and p+(1−p)p² in ab and Ab (the two pairs share one cell).

Given the flag set in the middle row, a branch from one of Alice's two possible first moves succeeds precisely when its outer row shares an on flag with the middle row: Bob can use that flag's first bit and then respond to either final Alice bit. Thus the conditional branch probability U is 0, q, or 2q−s depending on whether the middle row has zero, one, or two flags. In ab and aB, the two branches share a middle row and have independent outer rows, giving Bob-win probability E[U²]=F(s)=2(q−s)q²+s(2q−s)². In Ab, Alice's word distinguishes the two middle rows, so the branches are independent and Bob's win probability is (E[U])²=[2(q−s)q+s(2q−s)]² with s=p+(1−p)p². Consequently ab beats Ab strictly at two rounds for 0<p<1, since U has both zero and positive values with positive probability.

Subtracting the aB probability from the ab probability gives p³(1−p)³ times
R(p)=1−38p+77p²−69p³+34p⁴−9p⁵+p⁶.
For x=p/(1−p), (1+x)^6 R(x/(1+x))=1−32x−98x²−121x³−76x⁴−24x⁵−3x⁶. This continuous polynomial is strictly decreasing for x>0 and tends to minus infinity, so it has exactly one positive root. Exact rational evaluation brackets the corresponding p_* in (0.027848605245219, 0.027848605245220). Thus the conjectured upper inequality fails at two rounds precisely for 0<p<p_*, is strict in the proposed direction for p_*<p<1, and is equality at 0, p_*, and 1. All three versions agree at one round, when counts and words coincide.
