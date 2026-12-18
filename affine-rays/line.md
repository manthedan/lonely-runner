# The weighted laws and the covering inequality

[Main results and proof index](README.md)

Keep the choices of [the structural estimate](tails.md#1-the-order-of-choices). Take joint limits at fixed parameters as $`N\to\infty`$. For fixed $`R,\epsilon,\xi`$, take the projection primes large enough for $`\eta_i(p)+1/p\le1/n`$ in [Projection (3)–(4)](projection.md#2-the-projection-estimate), keeping the bounds $`L_i(\xi)`$ on their number. Thus $`\max_i|\mathbb E V_i-1|\to0`$. Use the probability law

```math
\mathbb E_n^* X=\langle V_1 X\rangle_n/\mathbb E V_1
```

with the uniform choice of repetition and multiplier as in [Lifting §1](lifting.md#1-the-quantities-to-compare).

## 1. First moments

For a sparse count $`X_I`$ with the internal election and scaled errors in $`I_v\subset[-C,C]`$,

```math
\mathbb E_n^* X_I\longrightarrow m_I, \tag{1}
```

where $`m_I`$ is its ordinary limiting mean. Indeed for $`\eta>0`$ choose fixed primes $`q_1,\ldots,q_k`$ so that conditionally on permitted ordinary observations at a base time $`t`$, the $`L^1`$ deviation of $`k^{-1}\sum_l X_I(q_l t)`$ from $`m_I`$ is at most $`\eta`$. Use [the sparse dilation mean estimate](../dilation-mean/mean.md#2-a-sparse-average-at-fixed-prime-dilations) with the [five-prime threshold](../three-omissions/applications.md#1-at-the-endpoint). Its proof allows any fixed $`C`$. The means and full-window losses acquire the factor $`C`$, and the same argument works by choosing sufficiently many primes of sufficiently small loss, on extraction from the sparse lists alone.

Apply the estimate at $`t=p_a j\theta`$. The density $`O^{(1)}`$ is measurable at that time, including all levels. Multiplying the absolute deviation by $`V_1\le K O^{(1)}`$ costs at most $`K\eta`$ in expectation. Average over $`a,j`$ and use [Lifting (1)](lifting.md#1-the-quantities-to-compare) to change the prime average back to the original one at cost $`o(1)`$. Indeed the weighted first moment at every fixed multiple is bounded by $`K m_I`$ before normalization, by ordinary conditioning and the invertible rational transformation on all levels. Let $`\eta\downarrow0`$.

## 2. Upper bounds on clipped pair counts

Use the interval families of [Lifting §1](lifting.md#1-the-quantities-to-compare). Write $`Y=Y_1`$ for the distinct-pair count and use the partition [Families §4](families.md#4-partitioning-the-pairs). For every fixed $`A>0`$,

```math
\limsup_{n\to\infty}\mathbb E_n^*\min(Y,A)
  \le m_I m_{J'}+4C^2 K b\,\xi. \tag{2}
```

Start with all pairs under $`V_1`$ and cap $`A_1=A`$. At stage $`i`$ use $`V_i`$ on $`E_{i,n}`$ with cap $`A_i`$. Split by subadditivity of the cap.

* On $`L_{i,n}`$ remove the cap for an upper bound and use [Lifting (3)](lifting.md#1-the-quantities-to-compare). This costs $`M(L_{i,n})+o(1)`$.
* On $`D_{i,n}`$ use domination by $`K O^{(i)}`$ and [Lifting (4)](lifting.md#2-displacement-bounds-after-ordinary-conditioning). The cost is at most $`4C^2 K(\xi+1/n)`$.
* Split the remaining pairs on $`E_{i+1,n}`$ into at most $`L_i(\xi)`$ pieces supported on the high-valuation rectangles. Use [Projection (3)](projection.md#2-the-projection-estimate) on each with cap $`A_i`$ to pass from $`V_i`$ to $`V_{i+1}`$. This costs $`o(1)`$ at fixed cutoffs and fixed $`\xi`$. The sum after projection is at most the remaining count under $`V_{i+1}`$ with cap $`A_{i+1}=L_i(\xi)A_i`$.

At the end use the ordinary mean with no cap. The contributions $`M(L_{i,n})`$ and $`M(E_{b+1,n})`$ sum to at most $`m_I m_{J'}`$ by disjointness. This proves (2). With no represented class simply use the ordinary moments.

## 3. Limiting sparse point measures

At each target time $`t`$ record the points

```math
(u,e)=(v/B,N(vt-l))
```

for winning sparse numerators in bounded windows of $`[0,\infty)\times\mathbb R`$. Their ordinary limiting intensity is $`\rho(du,de)=\nu(du)\,de/2`$, where

```math
\nu_N=\frac2N\sum_{v\in W}\omega_v\delta_{v/B}
  \longrightarrow \nu.
```

Use increasing compact windows with upper velocity endpoints at continuity points of $`\nu`$. For each fixed window the second moment of the count in the laws $`\mathbb E_n^*`$ is uniformly bounded, independently of small $`\xi`$ and sufficiently large $`n`$, by domination by $`K O^{(1)}`$ before normalization and the ordinary conditional moments. Here $`K`$ depends on $`R,\epsilon`$ but is fixed before $`\xi`$.

Take subsequential weak limits of the point measures first in $`n`$, then as $`\xi\downarrow0`$. Tightness follows from the count bounds on a compact exhaustion, retaining multiplicities. The second moment bounds give uniform integrability of the counts, so (1) gives the exact first intensity $`\rho`$ in each limit. One can use continuous compactly supported functions first, approximating by finite grids of rectangles. The indicated rectangle boundaries have zero intensity, so the rectangle counts also converge in distribution. This includes intervals starting at zero velocity in the relative topology.

For the product of two such rectangles the ordered distinct count is the product of their two counts minus the count on the intersection. It is continuous at configurations with no points on their boundaries. Apply (2) with fixed cap $`A`$, passing to the two weak limits, and then let $`A\to\infty`$ by monotone convergence. It follows that the final ordered second factorial measure is bounded **above** by $`\rho\otimes\rho`$. This is a measure inequality as it holds on rectangles of a generating semiring with the indicated endpoints, by finite additivity and approximation on each compact window. We have not assumed uniform integrability of pairs under the changing densities.

## 4. Coverage and contradiction

For the final point measure and $`U>0`$ a continuity point of $`\nu`$, let $`D_U(s)`$ denote the event that no point with $`u\le U`$ satisfies $`|e+su|\le1`$. We have for every fixed $`|s|\le R`$

```math
\Pr(D_U(s))\le20\epsilon+K\nu((U,\infty)).
\tag{3}
```

Indeed almost coverage at the translated target time forces either a structural hit, controlled by [the structural estimate](tails.md), or a winning sparse hit. The initial almost-coverage exception is null in the joint limit at fixed parameters and remains null after the change of probability. For winners above velocity $`U`$ drop the actual bits at cost $`K`$. The remaining ordinary density is measurable from the ordinary linear observations at the translated time. As in [the translated sparse estimate](../rational-rays/line.md#2-velocity-cutoffs), translating back subtracts the physical shear of the vertical coordinate by the limiting normalized velocity on each represented class, leaving finite coordinates fixed. The inverse rational time change then gives the original observations. Thus the ordinary conditional first moment gives the bound $`\nu((U,\infty))`$ before the factor $`K`$. This applies on any further extraction for the translated time, separately for each fixed $`s`$. For the bounded velocities the boundary of the event in (3) is null in both weak limits by the first intensity, since $`|e|\le 1+RU`$ suffices. This proves (3), and the same bound can be integrated over any subinterval of the segment.

The [integrated covering argument](../central-layers/line.md) applies directly to the final laws with $`U\to\infty`$ in (3). Indeed the second factorial measure enters only through an upper bound on the variance of an integral of a nonnegative function in §1 there, and an upper bound on the mean of nonnegative pair charges in §2. The first intensity remains exact. Points of zero velocity act as whole-line cores when within radius. They may produce upward jumps as the radius increases, so the integral of the derivative of covered length is still at most the total increase. Pair charges use only positive velocities. With a velocity cutoff the relevant configurations are finite almost surely by the first intensity.

Write $`m=\nu([0,\infty))`$. Since $`\nu(\{0\})<1`$, the argument gives $`\nu((0,\infty))\ge1`$ and

```math
1\le m-b'+(b')^2/2,\qquad
b'=\int\min(1,\lambda u)\,d\nu(u)
  \quad(\lambda>0).
```

Here $`\epsilon`$ can be arbitrarily small for every fixed $`R`$, always with the same $`\nu`$. By continuity we can use $`b'=1`$, including the limit as $`\lambda\to\infty`$. This gives $`m\ge3/2`$, contradicting $`m<13/9`$. The contradiction proves the theorem.
