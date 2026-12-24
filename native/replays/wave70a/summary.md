# Wave 70A results

**At C=4 the first two-round case is N=8.** The crossing here means γᵣ>N−1.
At C=3 the audited Wave 69A transition occurs at N=10. These are objective thresholds,
with no assertion that the whole closure is integral.

| C=4, N | Exact τ* | First crossing round | Lower certificate there |
|---|---:|---:|---:|
| 2 | 3/2 | 0 | 3/2 |
| 3 | 17/8 | 0 | 17/8 |
| 4 | 3 | 1 | 10/3 |
| 5 | 4 | 1 | 35/8 |
| 6 | 13705/3103 | 1 | 26/5 |
| 7 | 213120/40421 | 1 | 60023887/9999994 |
| 8 | 196192/33453 | 2 | 43/6 |
| 9 | 3601816/538741 | 2 | 80203070/9999993 |
| 10 | 19618935/2650804 | open | |
| 11 | 239772/29525 | open | |
| 12 | 176372232/20253395 | open | |
| 13 | 169228823/17695414 | open | |
| 14 | 1441433189/141028255 | open | |
| 15 | 280278645/25399963 | open | |
| 16 | 9511303347/804951377 | open | |
| 17 | 240476157877/19121547033 | open | |

At N=7, increasing normal coefficients on speeds forced to zero at total mass six
gives a single-round certificate. At N=8,9 the replay verifies rank-one survivors
of mass seven and eight against unrestricted integer normals.

**At C=3 the new asymptotic lower bounds are 553452170987/720000000000 for liminf γ₀/N
and 1845660479/2400000000 for liminf γ₁/N.** The latter also holds in every later round.
The construction moves generators at different rates, sometimes in opposite directions.
It synchronizes 19 triples to round their common half aggregation from 3/2 to 2.
Even after independently reweighting all 1490 ungrouped columns, including the old RAY36
dictionary, the same load model gives at most 138363043157/180000000000.
This establishes a gain on total mass within the dictionary. An upper bound on the
unrestricted fractional optimum sufficient to separate the closures remains open.

| C=3, N | Exact τ* | Certified interval for γ₁ | Lower bound for γ₂ |
|---|---:|---:|---:|
| 13 | 10469/1019 | [111304281/9999995, 12] | 913/76 |
| 14 | 167564/15185 | [12, 13] | 25133316/1999999 |
| 15 | 104861/8983 | [125901877/9999974, 14] | 40/3 |

The upper endpoint and round-two bound at 13 are prior results from Waves 68A and 69A.
The exact value γ₁(13) remains open. At 14 and 15 the new first-closure survivors
prove that at least two rounds are necessary. The round-two lower certificates do
not decide whether a third round is necessary.

Both new theorems are AUDITED. Run `python3 -OB verify.py` in this directory.
The six workers enumerate disjoint subtrees. Each face line gives N, rounded RHS,
and counts of cheap unions, capacity nodes and fractional trials. Check the five payload
files with `sha256sum -c manifest.sha256`.
