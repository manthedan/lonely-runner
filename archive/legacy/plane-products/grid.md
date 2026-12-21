# Keeping congruences only at small primes

[Main results and proof index](README.md)

## 1. The remaining orientations

Use the limiting [line events on one linear grid](../line-blocking/README.md#1-statement), with integral primitive column representatives $`c_i`$ in a chart, $`1\le i\le k`$. Write $`Z`$ for the ordinary frame with every principal level. Fix $`P\ge2`$ and let $`Z_P`$ retain the real lattice and the ordinary levels supported on the primes up to $`P`$, to arbitrary depth. Suppose the representatives are chosen from $`Z_P`$, pairwise distinct as rational lines, and

```math
|\det(c_i,c_j)|\le P\qquad(i\ne j).
```

More generally it suffices that no prime above $`P`$ divide a determinant. Let $`A_i`$ be an event using only $`Z_P`$ and horizontal colors on this line, allowing joint readings at rational multiples. Any integrality test on a vertical index must be available from the retained levels. Set

```math
\begin{gathered}
w_i=\Pr(A_i\mid Z_P),\qquad
T=\sum_{p>P}p^{-2},\qquad \tau=1-\prod_{p>P}(1-p^{-2})\le T,\\
w_i^+=(1-\tau)w_i+\tau.
\end{gathered}
```

**Proposition.** For a finite family as above, almost surely

```math
\Pr\Big(\bigcap_i A_i^c\ \Big|\ Z_P\Big)
\ \ge\
  \frac{\big[\Phi(w^+)-(k-2)_+^2 T/4-\tau\big]_+}{1-\tau}. \tag{1}
```

Here $`\Phi`$ is the function of [the weighted theorem](README.md#1-results). The number $`k`$ may itself be chosen from $`Z_P`$.

**Proof.** First condition on $`Z`$. We have the [avoidance bound on distinct lines](../line-blocking/README.md#1-statement) with no error, at $`v_i=\Pr(A_i\mid Z)`$. We specify precisely the dependence of $`v_i`$ on the additional ordinary levels. In the integral chart let $`(a,b)`$ be the horizontal row of the original orientation at primes above $`P`$. Write $`G=\prod_{p>P}\mathbb Z_p`$. Then

```math
v_i=f_i(c_{i,1}a+c_{i,2}b)
```

for some measurable $`f_i:G\to[0,1]`$ depending also on $`Z_P`$. Indeed for any pattern of finitely many bits on that line the [one-column law](../grid-lines/pairs.md#1-horizontal-profiles) gives a function of the real horizontal position and the full original horizontal index. The rational multiples use the same original index. Ordinary cuts from $`Z_P`$ are already known. This assertion extends to arbitrary events as in the [application of the coefficient law](../line-blocking/README.md#2-applying-the-coefficient-law), by approximating in probability on a countable collection of charts. Measurability with respect to the stated inputs is preserved under $`L^1`$ limits of conditional expectations.

By the ordinary Haar law, conditionally on $`Z_P`$ this row has the law of independent uniform $`a,b\in G`$ subject to the event $`E`$ that at every prime at least one entry is a unit. Indeed each prime orientation is independent Haar on the determinant-one matrices, whose first row at each finite depth is uniform among primitive rows by transitivity. Thus $`E`$ has unconditioned probability $`1-\tau`$.

Now fix $`Z_P`$, using arbitrary measurable $`[0,1]`$-valued extensions if needed. Under unconditioned uniform rows the mean of $`f_i(c_{i,1}a+c_{i,2}b)`$ is the Haar mean of $`f_i`$ by primitivity, and is at most $`w_i^+`$ by conditioning on $`E`$. Apply the weighted theorem to this unconditioned law. The determinant assumption gives the required reductions. The function $`\Phi`$ is nonincreasing in each argument, since both $`b_*`$ and $`s-b_*=\min(s/2,\min_i\sum_{j\ne i}w_j)`$ are nondecreasing. Consequently the unconditioned mean of $`\Phi`$ at these readings is at least $`\Phi(w^+)-(k-2)_+^2 T/4`$. Its contribution on $`E^c`$ is at most $`\tau`$. The conditional mean on $`E`$ is bounded above by the left side of (1) by the first step of the proof. This proves the assertion.

## 2. Bounded height

Take an arbitrary selection of speeds from the first $`\lfloor CN\rfloor`$ positive multiples of one integer step, using radius $`1/N`$. In the [grid chart](../line-blocking/README.md#3-application-to-a-tight-grid), use all primitive columns with physical coordinates in

```math
(0,C]\times[-1,1].
```

On each line take the event that at least one of its positive integral multiples in this rectangle has selection bit one. This includes every possible hit, since the primitive point of any eligible column is in the same rectangle. The candidate lines are chosen by the real lattice alone, so we can apply (1) as soon as $`P\ge2C`$, by the determinant bound in the rectangle.

If $`k\ge2`$, then $`k\le4C`$. Take the $`k`$ primitive points together with their negatives in angular order about zero. Successive points span triangles with the origin of area at least $`1/2`$, by the nonzero integral determinants. Their interiors are disjoint and they lie in $`[-C,C]\times[-1,1]`$. This gives the bound.

For an almost cover the left side of (1) is zero in every limiting law. Thus almost surely either $`k=1`$ and $`w_1=1`$ or

```math
\max\{\max_i w_i,\tfrac12\sum_i w_i\}
\ \ge\ 1-\tfrac k2\tau-\sqrt{(k-2)^2 T/4+\tau}.
```

Indeed $`\Phi(w^+)\ge(1-b_*(w^+))_+^2`$ and $`b_*(w^+)\le b_*(w)+k\tau/2`$ for $`k\ge2`$. Along with the area bound, this gives a uniform quantitative price for omitting every prime above $`P`$. This argument still keeps congruences of unbounded depth at the retained primes.
