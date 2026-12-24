# Wave 71C · Recovery matching and divided core gaps

**AI-audited.** The mixed-band strict-clearance measure and common-offset guarantees include the following tail proportions.

| Fixed ratio | Tail proportion | Excluded cost through |
| --- | --- | --- |
| 2 | 321/400 | 321/200 |
| 5/2 | 159/200 | 159/100 |
| 3 | 1581/2000 | 1581/1000 |
| Any fixed ratio | 3/4 + 1/20000 | 15001/10000 |

The first row clears 4/5. All three specific rows strictly exceed both separate cutoffs, since even the smallest excluded cost exceeds the word upper bound 8195/5184 and all three shell upper bounds. The common gain improves 2⁻²²¹ but falls short of 1/1000.

**Proof.** Each recovered endpoint has a distinct preceding loss. Its facing partner imposes a minimum recovery time even when a different letter causes the switch. Pricing this matching gives a convex bound on facing rewards and reduces the length test to two edges of a triangle. For the common gain, the first two successors control the cost of truncated cores. Dividing a chain by two or three preserves a forest, so excessive projected overlap contradicts the clipping bound.

**Barrier.** At cost 13/8 a rational mixture on 486 cells passes the enlarged projection. Every switch can use the same pair for its earlier facing contact. After retaining only six residues the contact histories occur on a stationary mixture of periodic covers. That mixture violates pair domination. Existence of a single admissible division-invariant packet law remains open.

Run python3 -OB verify.py and sha256sum -c manifest.sha256 from this directory. The replay verifies the numerical inequalities, mixture and time ordering. The blueprint gives the analytic and probabilistic arguments.
