# Which speeds should be doubled?

**1. The problem.** Start with $`Q,2Q,\ldots,(N-1)Q`$ for any positive integer Q. Remove any m entries and insert m distinct positive integers outside the original progression. How small can we make $`p_N`$, the fraction of a unit interval in which every moving runner has distance strictly greater than $`1/N`$ from the stationary runner?

**2. Answer in the growing regime.** Suppose $`m\to\infty,\ m=o(N),\ \log^* N=o(m)`$, with the natural logarithm iterated to one. The [main proof](../replays/replication_limit/blueprint.md) identifies a positive constant $`\Gamma_2`$ such that

```math
\inf p_N = (\Gamma_2+o(1))(m/N)^2,\qquad
\Gamma_2\leq 27(\log 2-1/2)/(7\pi^2).
```

The error is uniform over Q. Doubling suitable omitted entries attains the asymptotic optimum. Any two lists at the same $`N,m,Q`$ attaining this leading term differ by $`o(m)`$ omissions and $`o(m)`$ insertions. Each includes doubles of all but $`o(m)`$ of its omissions.

**3. How to choose the omissions.** A depth d means the index $`q=N-d`$. The leading price includes a depth cost weighted by the density of integers coprime to the odd part of q, and a charge for missing shallower partners. For each fixed prime cutoff R, [Steps 2–5 of the bounded proof](../replays/replication_limit/bounded/blueprint.md) assign a height to each pattern of small prime factors of q. Ranking by depth divided by this height solves the finite-prime variational problem. The prices decrease to $`\Gamma_2`$. First take the race-size limit at fixed cutoffs. Small prime patterns cannot simply be replaced by all prime factors of each individual index.

**4. Why other multipliers cannot improve the leading price.** An insertion can block safe intervals created by a different omission. [Steps 6–12](../replays/replication_limit/bounded/blueprint.md) compare this saving with the cost of new intervals and the price of missing partners. The [arithmetic certificate](../replays/replication_limit/bounded/certificate.md) treats every competing multiplier and all real positions. At a first prime divisor, conditioning on the stop changes the target divisibility flags. The calculation retains this dependence. The [unrestricted reduction](../replays/replication_limit/projection.md) covers arbitrary heights and all residue classes modulo Q, including shared lift cancellations.

**5. Scope.** At $`N=13,Q=1`$, replacing 10 and 12 by 20 and 36 beats every pair of doubles. See the [finite comparison](../replays/replication_limit/small/results.txt). The conclusion also has no converse based only on the number of changed entries. [Steps 20–21 of the projection review](../replays/replication_limit/reduction/blueprint.md) show that one bad substitution can make the normalized cost diverge. Conversely, [invisible changes](../replays/replication_limit/whole/adversaries.md) can give any prescribed sublinear discrepancy. The proof leaves unrestricted Lonely Runner open.

**6. Context.** [Pezzullo v1, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2612.11205v1#page=1) gives weak clearance for $`700m\le N`$, strict clearance under further hypotheses and quadratic order for $`N^\epsilon\le m\le N/700`$ at fixed $`\epsilon>0`$. [Earlier repository results](replication.md) include fixed patterns and a local comparison. The new conclusion optimizes both the omissions and the replacements. Main Step 6 proves strict improvement over terminal placement, whose coefficient is $`4(\log 2-1/2)/\pi^2`$. [Source notes](../replays/replication_limit/whole/sources.md) distinguish prior work from proof dependencies.

**7. Review.** Separate reconstructions cover the [geometry](../replays/replication_limit/geometry/blueprint.md), [arithmetic](../replays/replication_limit/arithmetic/blueprint.md), [bounded comparison](../replays/replication_limit/price/blueprint.md), [coefficient certificate](../replays/replication_limit/audit_certificate/blueprint.md) and [unrestricted projection](../replays/replication_limit/audit_projection/blueprint.md). An [end-to-end review](../replays/replication_limit/whole/blueprint.md) includes an [independent derivation](../replays/replication_limit/whole/reconstruction.md) and a different subdivision of the arithmetic inequalities. The [final referee record](../replays/replication_limit/audit_report.md) includes blind reconstruction and the last adversarial tests. These are AI reviews. The exact checks cover the finite certificates and examples. The passage to the limit requires mathematical review. The [claim graph](../claims.jsonl) records current assurance for THM_REPLICATION_CALIBRATION and THM_FRONTIER_REPLICATION_LIMIT.

**8. Reproduce the eleven checks.** Run from the repository root.

~~~sh
python3 -OB native/reproduce_all.py --wave replication_limit --timeout 300
~~~
