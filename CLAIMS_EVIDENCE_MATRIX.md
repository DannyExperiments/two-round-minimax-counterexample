# Claims and evidence

| Claim | Evidence | Scope |
| --- | --- | --- |
| The asserted upper comparison fails at two rounds and p = 1/1000. At two rounds it fails exactly below the unique interior crossing p* ≈ 0.02784860524522, and the lower comparison is strict for every interior p. | [Paper](paper/manuscript.pdf), [proof](proof/PROBLEM_AND_PROOF.md), [mathematical audit](audits/public_safe_reports/MATHEMATICAL_AUDIT.md) | Exact theorem scope |
| Replay checks | [Replay source](verification/src/replay.py), [output](verification/logs/replay.txt) | Finite exact tests |
| Contribution relative to prior work | [Literature audit](audits/public_safe_reports/LITERATURE_AUDIT.md) | Sources searched on 28 November 2026 |

### Scoped Lean result

At two rounds and p = 1/1000, the count game gives Bob a strictly larger win probability than the game retaining Bob’s word. The kernel evaluates all four moves and sums the Bernoulli mass over each distinct terminal labeling. The independent check gave a probability difference of 959193585509605198936011999 / 1000¹². The full crossing interval and arbitrary-round lower comparison are outside this certificate. [Declaration and replay](formalization/README.md)
