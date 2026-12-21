# One or two dyadic copies

[Main results and proof index](README.md)

## 1. A selected process

For Theorem 2 add the indicator of $`S`$ as a compact mark and take a subsequential limit of the fast process. Use the covering law from [simultaneous occupancy, Theorem 1](../joint-occupancy/README.md#2-a-covering-law). For the version with $`\beta=1/2`$ include the tag $`u_2=2^{-b_N}v`$. This is allowed by the lower tightness assumption on $`Y`$.

A cluster $`C`$ at real time $`s`$ carries all the simultaneous roots, each with label $`x`$ and finite coordinate $`a\in\mathbb A_f`$. Let $`U`$ be the set of clusters with an $`S`$ root having $`a\in\widehat{\mathbb Z}`$. At each such time retain a single point marked with the **least** $`x`$ among these roots. The resulting process has intensity $`ds\,\alpha(dx)`$ and ordered distinct-point measure the square of this intensity. Indeed the operation is a projection of cluster marks. Its intensity agrees with that in the original unconditioned process, where the compact limit is the displayed limit defining $`\alpha`$ in Theorem 2. To see this directly, on a bounded real window the relevant centers group at equal times, with different centers at lag at most $`\epsilon`$ contributing $`O(\epsilon)+o(1)`$ in probability. The enclosing distinct-center count has bounded second moment. These are the [compact grouping and moment estimates](../poisson-separation/arithmetic.md#1-joint-limits). Integrality is a compact open condition and the minimum is continuous on each nonempty finite collection. At the finite stage the intensity of the elected label $`v`$ is $`(v/A)\alpha_v(S)/N`$, by counting the centers per period.

In the full process let $`L_C^0`$ be the largest length $`2/x`$ available from any root of the cluster with $`a\in\widehat{\mathbb Z}`$, using zero on empty sets. A supremum suffices. Define $`L_C^S`$ similarly using only $`S`$. Write $`ds\,\tau(dC)`$ for the cluster intensity. We have

```math
\int L_C^0\,d\tau=m,\qquad
\int L_C^S\,d\tau=\int(2/x)\,d\alpha=\mathbb E L.
```

For the full list first restrict to compact speed ranges with zero boundary mass and use the preceding argument. Omitted labels cost at most $`2/N`$ each in the finite mean, and the restricted cluster lengths increase to the full ones on exhaustion. This proves the assertion by tightness.

The full intervals cover almost every point. A point missed after selection must belong to the discarded length of some cluster, up to a null set. Hence after multiplying all times by $`\lambda`$ the selected process $`P`$ has intensity one and

```math
\Pr\{0\text{ not covered by intervals of length }Q
\text{ centered on }P\}
\ \le\ m-\mathbb E L+\mathbb E(L-Q)_+
  \ =\ m-\mathbb E\min(L,Q). \tag{4}
```

This uses stationarity and the first moment of the discarded lengths. It does not require selecting the same winner in the full list and in $`S`$.

## 2. Smaller processes inside the selected one

For every integer $`d\ge1`$ the points with cluster in $`dU`$ form a subset of $`P`$. Here $`dU`$ means exactly that some $`S`$ root has $`a\in d\widehat{\mathbb Z}`$. Its unmarked law is that of $`dP`$, time multiplied by $`d`$, by rational dilation invariance. In particular its intensity is $`1/d`$.

When $`\beta=1/2`$, at almost every cluster all $`S`$ roots have unit tags at 2 and a common coordinate $`\theta=a_2/u_2`$. This follows as in [the congruence construction](../joint-occupancy/lattice.md#2-the-mark-of-a-cluster), applied just to the $`S`$ roots. On $`U`$ this coordinate belongs to $`\mathbb Z_2`$. Its distribution in the selected intensity is Haar probability by the integral shears. For $`d`$ any power of 2 the $`d`$ classes $`\theta\bmod d`$ partition $`P`$ into processes each of unmarked law $`dP`$. Indeed an integral shear followed by division by $`d`$ gives the original process on the class. No independence of these processes is needed.

## 3. Adjacent pairs

The process $`P`$ has points unbounded in both directions almost surely. In a window of length $`T`$ the mean and variance are both $`T`$, so the probability it is empty is at most $`1/T`$. Use countably many initial half-lines. Local finiteness follows from the first moment. Let $`f(s)\,ds`$ denote the intensity per unit of the first endpoint of forward adjacent pairs at positive lag $`s`$. This is a density at most one by the pair formula and stationarity. There is one such pair per point. The intervals between adjacent points partition the line up to endpoints. By integrating over the first endpoint we get

```math
\int_0^\infty f(s)\,ds=1,\qquad
\int_0^\infty s f(s)\,ds=1,\qquad
\int_0^\infty(s-Q)_+ f(s)\,ds\le m-\mathbb E\min(L,Q). \tag{5}
```

Indeed the last integral is the probability on the left of (4).

If both endpoints belong to $`2U`$, they are still adjacent in this smaller process. Its forward adjacent density is $`f(s/2)/4`$, since both the first endpoint and the lag are scaled. The density of **all** forward pairs outside $`(2U)^2`$ is $`3/4`$, by the full marked pair formula. Thus

```math
f(s)\le 1-\beta+\beta f(s/2) \tag{6}
```

for almost every $`s>0`$, with $`\beta=1/4`$. When the two dyadic classes are available, apply the same argument inside each of them. All pairs with different classes have density $`1/2`$, and the two adjacent densities contribute at most $`f(s/2)/2`$, proving (6) with $`\beta=1/2`$.

## 4. A common limiting speed

For Theorem 1 take a subsequence attaining the lower limit of $`m_N(Y)`$. Remove $`o(N)`$ exceptional fast labels to have $`v/A\to1`$ uniformly and, when relevant, $`\nu_2(v)=b_N`$ throughout. This costs $`o(1)`$ in covered probability and in winning mass. The hypotheses still hold. Use $`S=Y`$ after removal. Thus $`\alpha`$ is concentrated at $`1`$, $`m=2\lambda`$ and $`L=m`$ identically. In particular $`\lambda>0`$ since full coverage gives $`m\ge1`$. By (5) the density $`f`$ vanishes above $`m`$.

The winning mass in the original list has the same limit. For $`H`$ restricted to a compact speed range at scale $`B`$, any fast interval lost at an equal center has length at most $`O(B/A)`$ times the widest slow length there. The sum of these widest lengths is bounded by $`2C`$. Each omitted slow or fast label can change the lengths assigned to the fast side by at most $`2/N`$ in either direction, since any reassignment is inside its intervals. Exhaust the slow ranges.
