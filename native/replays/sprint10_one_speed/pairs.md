# Perfect single-speed averages can coexist with a diverging pair count

<!-- Sprint 10 (29 December 2026) source file prior/gln/pairs.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

This is an elementary counterexample to the high-speed alternative of the proposed hybrid decoupling lemma (project file native/replays/research_index_notes/helium_ideas_2026_12_20.md at c87e930c). It complements the [one-speed calculation](methods.md) and the project's existing limitations on moment arguments (project file native/blueprints/wave77b.md at c87e930c).

**1. Exact independence from the first grid.** For even $`N\ge6`$ put $`m=N/2, b=m-1`$, and choose the $`N-1`$ speeds

```math
G=[1,m],\qquad R=L[1,b],\qquad L=N\operatorname{lcm}(1,2,\ldots,m).
```

Condition uniform circle time $`t`$ on clearing $`G`$ strictly at radius $`1/N`$. Every endpoint of the resulting set is an integer multiple of $`1/L`$. Thus $`u=Lt\pmod1`$ is exactly uniform even after conditioning. In particular all the normalized individual overlaps $`\alpha_G(Li)`$ equal one. The minimum extra speed exceeds every fixed multiple of $`N^2`$ eventually, already by considering the pair $`m,m-1`$ in the lcm.

**2. Exact dependence inside the second grid.** Write $`X=\#\{1\le i\le b:\|iu\|<1/N\}`$. For $`i<j\le b`$, different rational centers of their bad arcs are separated by at least $`1/(ij)`$, while the radii sum to $`(i+j)/(Nij)<1/(ij)`$. Only the $`\gcd(i,j)`$ common centers contribute, with intersection length $`2/(Nj)`$ each. Consequently

```math
\mathbb E[X(X-1)\mid G\text{ clear}]
  =\frac4N\sum_{j=2}^b\sum_{1\le i<j}\frac{\gcd(i,j)}{j}
  =\frac4N\sum_{d=2}^b\frac{\varphi(d)}{d}\lfloor b/d\rfloor
  =\frac{2}{\zeta(2)}\log N+O(1).
```

Here $`d=j/\gcd(i,j)`$. For the asymptotic use $`\varphi(d)/d=\sum_{a\mid d}\mu(a)/a`$ and the harmonic sum. The proposed prediction stays bounded near one. Even exact uniformity of each new speed on the surviving times does not imply that prediction.

**3. Loneliness holds with room.** After merging nested hits at identical centers, the widest interval there comes from the reduced denominator. Thus the original safe length equals

```math
\Big(1-\frac2N\sum_{d\le m}\frac{\varphi(d)}d\Big)
\Big(1-\frac2N\sum_{d\le b}\frac{\varphi(d)}d\Big)
  \longrightarrow (1-1/\zeta(2))^2>0.
```

This disproves the count prediction only. It suggests removing repeated centers before testing a second moment, as in the archived first-moment method (project file archive/legacy/grid-remainder/moment.md at c87e930c).

**4. Polynomial heights suffice too.** Alternatively take $`L=N^4`$. On each of the $`O(N^2)`$ components of the first safe set, the density of $`Lt`$ from that component differs from its length by at most $`1/L`$ almost everywhere, by counting preimages. Dividing by the safe length, bounded below, gives density $`1+O(N^{-2})`$ uniformly. All the nonnegative moments and probabilities therefore have the same asymptotics, and the individual overlaps equal $`1+O(N^{-2})`$ uniformly.

Verifier · Results. For the small counts it integrates the actual joint law exactly by a common periodic partition. Larger checks use the divisor identities.
