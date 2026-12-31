# A shorter route for the actual half-grid, and rigidity at unit mean

<!-- Sprint 10 (29 December 2026) source file round1/overlap/half.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

Use the notation in [Report §§1–2](report.md). This route only needs the estimates proved in [Arithmetic](arithmetic.md) and the elementary pair-kernel calculation in Report §7. In particular it bypasses the thin-strip theorem, the shifted-grid theorem and any individual estimate on a gln object. It combines earlier sparse-ratio and crossing ideas. Its point is to separate raw and retained means on the full conditioning event.

1. **Aggregate one-speed loss vanishes.** Set $`S=A/N+B`$ at an extra row and $`T(A)=\sum_{d\mid A}d^{-1/2}`$. For $`i\bmod v`$ uniform, $`D=(i,A)`$ satisfies $`\mathbb E\sqrt D\le T(A)`$ since $`A\mid v`$. We have

```math
\frac1N\sum_{v\in R}\frac{T(A_v)}{\sqrt{S_v}}=o(1).
```

Indeed $`\sum_{a\le x}T(a)^8\ll x`$ by majorizing with $`\prod_{p\mid a}(1-p^{-1/2})^{-8}`$, expanding over squarefree divisors and averaging, giving factors $`1+O(p^{-3/2})`$. In $`L\le S<2L`$ there are at most $`2L`$ denominator choices per $`A\le 2LN`$, and at most $`N`$ rows in all. Hölder gives $`O(L^{-1/4})`$ for that band's normalized sum. Sum dyadically. This is the moment device in Retained Pairs §§5–6 (project file native/blueprints/THM_RETAINED_PAIRS.md at c87e930c). In particular the first sum in Report §2 is $`o(1)`$ by Markov even though its individual deficits can tend to one.

2. **Direct raw and retained means.** Let $`Y`$ be the core count using primitive fractions in $`gt`$, at orders $`q\le m`$. Its masks at speed $`gq`$ ask that the numerator be coprime to $`q`$. For $`q\ge\eta N`$, reduced height $`H(v,gq)=\max(A,Bq)/(A,q)\le KN`$ requires $`(A,q)\gg_{K,\eta} S`$, so there are $`O_{K,\eta}(N T(A)/\sqrt S)`$ possible orders for each row by counting divisors and their multiples. Send $`\eta\downarrow0`$. By Step 1 the exceptional pairs total $`o_K(N^2)`$. The off-center product rule of Report §7 therefore has summed error $`o(1)`$ for the grid against either count, or any scaled subintervals. Indeed on a fixed compact range of $`H/N`$ use Hölder and Arithmetic (4), and use (5) on the tails.

3. For coincident centers, $`i/v`$ projects to order $`q=A/D`$ in $`gt`$. The core is present there only if $`D\ge A/m`$. Relative to the full extra interval the common length is then $`\min(1,D/B)`$, at most $`O(\sqrt{D/S})`$. Summing Step 1 proves total coincidence cost $`o(1)`$ even **before** electing among extras. This also pays for translated coincidences when charging the shorter of the two intervals. Up to order $`\lfloor N/2\rfloor`$ the grid has disjoint interiors. Any additional $`o(N)`$ orders have product cost $`o(1)`$ by Steps 2–3. Thus on the original full event

```math
\mathbb E[X_0\mid U]=1+o(1),\qquad
\mathbb E[X\mid U]=M+o(1),\qquad
\mathbb E[X_0-X\mid U]=\frac2N\sum_R(1-\omega_v)+o(1).
```

This also proves first-moment factorization for terminal strips, with the same masks.

4. **Rigidity.** If the retained conditional mean tends to one, $`\sum(1-\omega_v)=o(N)`$. No $`d[KN]`$ for fixed $`K`$ contains $`\gg N`$ extras. Otherwise strip the powers of primes through a large fixed $`P`$ from their indices. The remaining keys number at most $`KN\prod_{p\le P}(1-1/p)+O_P(1)`$ by periodicity, arbitrarily small compared with the population. The indices with removed part exceeding $`L`$ number at most $`KN\sum_{b>L,\ p\mid b\Rightarrow p\le P}1/b`$, arbitrarily small for large fixed $`L`$ by the finite Euler product. Pair within keys to get $`\gg N`$ disjoint pairs of reduced height at most $`L`$. Each larger member loses at least fraction $`1/L`$ of its centers. This contradiction and Arithmetic §12 applied with weights $`\omega_v`$ imply $`\#\{v,w\in R:H(v,w)\le KN\}=o_K(N^2)`$, since replacing both weights by one costs $`o(N^2)`$. In particular $`\int X(X-1)\to1`$ on the **unconditional** circle by the off-center product rule. No such inference from the raw mean alone is valid.

5. **Fastest exits.** If strict length tends to zero, Step 3 and the excess identity force this unit regime and $`X=1`$ off a vanishing part of $`U`$. Suppose a positive density of extras has $`v\ge\sigma gN`$. Take the fastest $`\lfloor\alpha N\rfloor`$ among all extras for small fixed $`\alpha`$ below this density. Mark retained right-end strips of length $`\epsilon/(Nv)`$, and move each right by that length. Their total initial mass in $`U`$ is $`(p\alpha+o(1))\epsilon`$ by Step 3. Initial and moved strip multiplicities have bounded square integrals by Report §7. Bad counts at either end within $`U`$ cost $`o(1)`$. A core entrance costs $`O_\sigma(\alpha\epsilon^2)+o(1)`$ by Steps 2–3, since for each pair the new portion at $`gq`$ has scaled length at most $`\epsilon gq/v`$. The estimate in Step 2 is pairwise in absolute error, so the test can depend on the departing label. The shifted entry strip still has bounded scaled offset for fixed $`\sigma`$.

6. Otherwise an extra must enter at a distinct center. With $`w`$ its label put $`a=v/(v,w), b=w/(v,w)`$, $`H=\max(a,b)`$. For each old and new pair of centers, the contributing length is at most $`m'=\min(\epsilon/(Nv),2/(Nw))`$. The allowed center separations form a positive interval of length at most $`\epsilon/(Nv)+m'`$, contained in $`(0,2/(Nv)+1/(Nw)]`$. Thus $`H\ge N/3`$ and the pair costs at most

```math
(v,w)m'+vw(\epsilon/(Nv)+m')m'.
```

The first term is $`\le2/(NH)`$, totaling $`o(1)`$ by Step 4 through $`KN`$ and then $`K\to\infty`$. The second is $`\le2\epsilon^2/N^2`$ if $`w\le v`$, and $`\le4\epsilon/N^2`$ otherwise, when both are among the fastest. This contradicts $`p\alpha\epsilon\le O_\sigma(\alpha\epsilon^2)+4\alpha^2\epsilon`$ by taking $`\alpha`$ then $`\epsilon`$ small.

7. If no such density exists, remove $`o(N)`$ extras retaining all other masks unchanged to have maximum speed $`o(gN)`$. The core smoothing argument of [Report §14](report.md) gives $`X=1`$ off a vanishing part of the full circle. Apply Steps 5–6 there with no core, $`p=1`$, no speed restriction and no core entrances. This proves positive strict length. Under near-unit retained mean it gives the claimed integrated excess by the identity. The crossing argument follows 27 December Coverage §§9–11, with the core charged directly on the full survivor set.
