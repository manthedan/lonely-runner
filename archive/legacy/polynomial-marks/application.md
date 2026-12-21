# Forcing a strict majority of sparse speeds

[Main results and proof index](README.md)

Use the notation and hypotheses of the [main theorem](README.md). Write $`V=S\sqcup W`$. We will use the original winning intervals of $`W`$ even if some other speeds are later omitted. In each list of positive integer speeds write $`E_v`$ for the union of closed intervals of radius $`1/(Nv)`$ at all the centers of $`v`$. Write $`A(t)`$ for the number of winning intervals of $`W`$ containing $`t`$, and $`M_N=\mathbb E A=M_V(W)`$. Extract subsequences with $`M_N\to M`$.

## 1. Joint observations of hits

Consider boundedly many progression presentations and polynomial selection tests as in the main theorem. We may impose any further speed cut, by linear inequalities. For time $`t`$ we can observe the absence of any hit among all the selected speeds. We can simultaneously test absence at $`t+u h_N`$, for any fixed $`u\in[0,1]`$, provided the speeds tested there have $`Nv h_N\le C`$ with fixed $`C`$ and $`h_N\ge0`$. In each such joint test, with indicator $`J_N(t)`$, we have

```math
\mathbb E[A(t)J_N(t)]=M_N\mathbb E J_N+o(1). \tag{1}
```

The same holds for the count restricted to the intervals containing **both** times, when $`h_N\le2/N`$, replacing $`M_N`$ by the mean of that count. Here and below the same interval must contain both times on the time circle, rather than a second interval at that label.

### Observing the selection tests

First take fixed presentations, using the [polynomial observation theorem](polynomial.md) on subsequences. At a bounded lattice point $`(x,z,k)`$ with integral original coordinates $`(j,n,k)`$, we have

```math
x=Bj,\qquad v=a x+h^T k,\qquad z=N(vt+n).
```

The layer $`k`$ is one of boundedly many possibilities. The two hit tests use $`|z|\le1`$ and $`|z+uNv h_N|\le1`$. Thus only a fixed bounded window of points is needed. Choose the bounding box a little larger than necessary, with the origin in its interior. These tests and all the real polynomial inequalities involved are polynomial inequalities in $`x,z`$ at each fixed layer, with possibly varying real coefficients. Pass to a subsequence. Each polynomial is either identically zero or can be divided by its maximum absolute coefficient to have a nonzero limit. In the latter case its zero set has zero Lebesgue measure.

The limiting ordinary lattice and affine translates have Haar law. Almost surely each nonzero extended point in a bounded box avoids the above null sets in its $`(x,z)`$ variables, and avoids the box boundary in those variables. Indeed each fixed nonzero frame column combination in a fixed layer projects by a submersion onto the nonzero vectors in $`E`$ if the layer is zero, and onto $`E`$ otherwise. Use local Haar densities and the countable set of indices. The zero column is always omitted since the speeds are positive. The layer variable itself is discrete.

For a phase interval test, use the reduction in [Polynomial phases §1](polynomial.md#1-observations-and-statement) and substitute the fixed layer. If a surviving independent polynomial has a nonzero coefficient in the resulting phase, then at each nonzero extended column its limiting value modulo one is uniform, even conditionally on the ordinary lattice and its finite levels. Indeed one monomial of that degree is nonzero on its integral frame coordinates. The coefficient torus in a period clearing the rational multipliers thus maps onto the circle. Endpoints of the intervals can always be made convergent on a subsequence. Split a wrapping interval first. Hitting a limiting endpoint has probability zero.

In the remaining case the phase on each of finitely many residue classes of the indices is a bounded real polynomial in $`x`$ modulo one, including a bounded representative of its constant term. The residue classes are visible at a fixed congruence level. Test the interval using boundedly many integer translates and the real polynomial argument above. This also handles polynomials degenerating to the endpoint, and closed or open endpoint conventions. The coefficients being normalized here may include the endpoint **before** taking limits.

Consequently these tests converge in local charts, off sets of limit measure zero, to functions of the augmented observations in the polynomial theorem. More explicitly one can restrict to a compact union of frame charts of arbitrarily high probability with null boundaries. In each chart with relatively compact frame range only finitely many column combinations can enter the box. Alternatively one can couple the subsequential weak convergence in these charts to be almost sure. The observations then decide all inequalities eventually almost surely. The bound $`\mathbb E A^2\le6`$ from [External (7)](../progressions/external.md) allows passage to expectations. This proves (1) for $`A`$.

### Clipping the winning intervals

The polynomial theorem works with the scaled error $`Nv(t-j/v)`$ around each retained center restricted to any deterministic subinterval of $`[-1,1]`$, possibly different at each speed. First take the same subinterval anchored at zero on one side. At prime $`p`$ divide this error interval by $`p`$. The prime identity of [External §1](../progressions/external.md#1-reducing-to-a-conditional-prime-step) still holds, since the preimage proof uses only scaling and the length bound. The counts are still decreasing in $`p`$, and all upper estimates for the nonconstant modes are dominated by the original centered count. In the unmarked zero-offset modes the same domination applies to estimates with the absolute value of the conditional prime average. The trivial test gives the new mean. Subtraction and addition now handle all fixed intervals. The proof works on any sublist with its original masks. Approximate speed-dependent endpoints to within $`\eta`$ on a fixed mesh and group by the approximations. The expected count error is $`O(\eta)`$, so let $`\eta\downarrow0`$. For the common intervals the clipped error range is $`[-1,1-uNv h_N]`$, interpreted as empty if necessary. This proves the second assertion.

Finally these conclusions extend to the approximations of $`S`$ in the main theorem. If a selection differs in at most $`\eta N`$ speeds, the probability of changing any of the two absence tests is at most $`4\eta`$ by the union bound. Speed cuts preserve this estimate. The expectation error is $`O(\sqrt\eta)`$ by Cauchy–Schwarz. Take $`\eta\downarrow0`$ after the limit. The same reasoning extends to a cut list with only

```math
\lim_{C\to\infty}\limsup_N N^{-1}
\#\{v\text{ tested}: Nv h_N>C\}=0 \tag{2}
```

in place of a fixed upper bound, by discarding that tail.

## 2. A first inequality and a cutoff

We can use the pair estimates of [Scale mass](../scale-mass/README.md) on the winning intervals of $`W`$. Indeed under the grid hypothesis, by (1) there, delete labels of original winning mass $`o(1)`$ from $`V`$ to ensure

```math
\#\{(v,w):\max(v,w)/\gcd(v,w)\le LN\}=o_L(N^2)
  \quad\text{for each fixed }L. \tag{3}
```

We omit those labels of $`W`$ from $`A`$ throughout, leaving all other masks unchanged. The union lost has measure $`o(1)`$, (1) continues to hold, and the mean still tends to $`M`$. Write $`\alpha_v`$ for the original winning fraction on the remaining labels of $`W`$, and take $`\alpha_v=0`$ on omitted labels. Thus $`M_N`$ in what follows is $`(2/N)\sum_{v\in W}\alpha_v`$.

First $`M\ge1`$. Let $`F`$ be the event of no hit in $`S`$ at time $`t`$. We have $`\liminf_N\Pr(F)>0`$. Otherwise $`S`$ would almost cover on a subsequence and [Progressions, Theorem 1](../progressions/README.md) would contradict the grid hypothesis. Indeed each fixed approximation lies in boundedly many progressions of bounded rank and volume $`O(N)`$, by the lattice window bound in [Shared rational centers](../progressions/coincidence.md), and the approximation cost can be made arbitrarily small. For each fixed tolerance the least common complexity bound for such a progression cover of all but that tolerance is eventually bounded. Otherwise it tends to infinity on a subsequence, contradicting the existence of a further subsequence with a fixed description at that tolerance. Since a covered time has a winning interval, $`\mathbb E[A\mathbf1_F]\ge\Pr(F)-o(1)`$. Apply (1).

Consequently

```math
|S|/N\le1-M/2+o(1)\le1/2+o(1).
```

In particular the uncovered measure of any sublist of $`S`$ has lower limit at least

```math
G(1)=1/2-\log(3/2)>47/500 \tag{4}
```

by [Scale mass (11)](../scale-mass/README.md). To apply this estimate to a raw list, merge within that list, apply its own (3) deletion at cost $`o(1)`$ in mass, and use its mass bound $`2|S|/N\le1+o(1)`$. We use the same observation below for other sublists. The strict numerical bound follows by expanding $`\exp(203/500)`$ through degree four.

### Choosing a displacement

Suppose for a contradiction that

```math
1\le M\le1+\delta,\qquad \delta=1/2500.
```

Put $`r=1/25`$ and $`s=6\delta/5`$. Choose $`0<h_N\le2/N`$ so that

```math
d_N(u)=\frac2N\sum_{v\in W}\alpha_v\min(1,uNv h_N/2),
  \qquad d_N(r)=s.
```

This is possible by continuity since at $`h_N=2/N`$ we have $`d_N(r)\ge rM_N>s`$ for all large $`N`$. For $`r\le u\le1`$ we have $`s\le d_N(u)\le su/r`$ by monotonicity and concavity. The total mean of the intervals containing $`t`$ and failing to contain $`t+u h_N`$ is $`d_N(u)`$.

We will keep only a speed cut $`S_0`$ of $`S`$, with (2) for this displacement scale, such that

```math
\Pr(t\text{ has no hit in }S_0,\ A(t)=0)=o(1). \tag{5}
```

This ensures that both times are observable even when the original speeds cover many widely separated scales.

Pass to a weak limit of $`N^{-1}\sum_{v\in V}\delta_{Nv h_N}`$ on $`[0,\infty]`$. Choose $`R_N\to\infty`$ sufficiently slowly that the normalized masses above both $`R_N`$ and $`R_N^2`$ tend to the limiting mass at infinity. This follows by using fixed pairs of continuity thresholds tending to infinity and diagonalizing. Put the speeds with $`Nv h_N\le R_N`$ in the slow list $`V_0`$, those with $`Nv h_N>R_N^2`$ in the fast list, and discard the $`o(N)`$ intermediate speeds. Then $`S_0=S\cap V_0`$ satisfies (2).

To prove (5) use just the winners in the two lists elected in the **original** $`V`$, omitting the deleted labels of (3) on both sides. These still almost cover together. Extract limits $`m_0,m_f`$ of the two winning masses. We have

```math
m_0+m_f\le2,\qquad m_f\le1+s.
```

Indeed each fast label of $`W`$ makes its full contribution to $`d_N(r)`$ once $`rR_N^2\ge2`$, and the labels of $`S`$ contribute at most $`1+o(1)`$. Let $`p_0`$ be a subsequential limit of the uncovered measure of the slow winners. If $`p_0>0`$, [Scale mass, Theorem 3](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion) gives $`m_f\ge1+p_0/2`$. The slow uncovered set has at most $`2N\max V_0`$ boundary points and the maximum fast interval length is at most $`2/(N\min V_{\mathrm{fast}})`$, so their product is at most $`4/R_N`$. Empty lists cause no problem, using zero for the corresponding boundary count or maximum length. The other hypothesis is (3) with the original gcd-dependent masks.

Now $`m_0\le1`$, so $`p_0\ge G(1)`$ by Scale mass (11) on those slow winning intervals. This contradicts $`m_f\le1+s`$ by (4). Thus the slow winners almost cover by themselves. The slow winners of $`S`$ are counted among the raw hits of $`S_0`$, and $`A`$ still includes all the undeleted slow winners of $`W`$. This proves (5). Keeping the fast winners of $`W`$ in $`A`$ ensures that $`d_N(r)=s`$ still holds.

## 3. Counting replacements

Let $`F_N(t)`$ indicate no hit of $`S_0`$. Pass to a limit $`\int F_N\to p\ge47/500`$. Define

```math
q_N(u)=\int F_N(t)F_N(t+u h_N)\,dt.
```

Among the undeleted winning intervals of $`W`$, let $`C`$ count those containing both times, $`B`$ those containing just the first time, and $`D`$ those containing just the second. Except with probability $`o(1)`$ by (5) and stationarity, whenever both times avoid $`S_0`$ and $`C=0`$, then $`B,D\ge1`$. Thus by (1) for the common intervals,

```math
\mathbb E[BD]\ge q_N(u)-\mathbb E[C F_N(t)F_N(t+u h_N)]-o(1)
  = (1-M_N+d_N(u))q_N(u)-o(1). \tag{6}
```

All errors tend to zero at each fixed $`u`$, and can be bounded uniformly for integration since both counts at one time have bounded second moments.

On every fixed subinterval of $`(0,1]`$ the integral of $`\mathbb E[BD]`$ is the integral of $`d_N(u)^2`$ plus $`o(1)`$. This is the pair claim of [Two nearby times](../short-relations/moments.md#1-two-nearby-times), subdividing into intervals with endpoint ratio less than two. Its proof uses only (3), one selected label per center with a gcd mask, and displacements at most $`2/N`$. In particular it needs no covering assumption, and the equality $`s(h)=s_0`$ there only names a length parameter. The integral comparison therefore holds against any continuous weight on a closed interval away from zero, by step approximation and the same second moment bound.

Pass to a locally uniform limit $`d`$ of $`d_N`$ on $`(0,1]`$, using concavity and the uniform bound. Pass also to a weak limit of $`q_N(u)\,du`$ on $`[0,1]`$, with density $`q`$ satisfying $`0\le q\le p`$. Integration of (6) against nonnegative continuous tests supported away from zero gives

```math
(d(u)-\delta) q(u)\le d(u)^2\quad\text{almost everywhere}.
```

Instead of sampling a displacement near zero we use a block of 25 observation times. For $`1\le w\le25/24`$, compare the times $`t+j r w h_N`$ for $`j=0,\ldots,24`$. By the second moment of their average of $`F_N`$,

```math
\left(\int F_N\right)^2 \le
  \frac1{25}\int F_N+\frac{2}{625}\sum_{k=1}^{24}(25-k) q_N(k r w).
```

Average this inequality over $`w\in[1,1+\eta]`$ with $`0<\eta<1/24`$ fixed. Each term passes to the corresponding interval average of $`q`$, since the weak limit has no atoms.

For almost every such $`w`$ we have

```math
\frac65\le d(k r w)/\delta\le \frac65 k(1+\eta),\qquad
q(k r w)\le \delta\max\left(\frac{36}5,\frac65 k(1+\eta)+2\right).
```

Indeed $`x^2/(x-1)`$ is convex on $`x>1`$, equals $`36/5`$ at $`6/5`$, and is at most $`x+2`$ for $`x\ge2`$. For the upper endpoint with $`k=1`$ it is decreasing in this range. Thus after $`\eta\downarrow0`$ we have

```math
p^2\le \frac p{25}+
  \frac{2\delta}{625}\sum_{k=1}^{24}(25-k)
\max\left(\frac{36}5,\frac65k+2\right)
  =\frac p{25}+\frac{7848}{625}\delta.
```

At $`p=47/500`$ the left side exceeds the right by $`333/6250000`$, and the difference increases thereafter. We have proved the strict bound on every subsequential limit, as required.
