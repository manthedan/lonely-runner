# Sparse moments on the chosen segment

[Main results and proof index](README.md)

## 1. The weighted laws

Use the [tail estimate](tails.md) for any fixed $`R>1`$ and $`0<\epsilon<1/10`$. Take $`J=J_n`$ from a multiplicative Følner sequence of finite sets of positive integers, for example the products of the first $`n`$ primes with exponents from zero to $`n`$. First take the joint limit $`N\to\infty`$ at each $`n`$ as before. Use the probability law

```math
\mathbb E_n^* F
  = \frac{\mathbb E_\circ\operatorname{avg}_{a,j}
w_{\mathbf h} F(t_{a,j})}
{\mathbb E_\circ\operatorname{avg}_{\mathbf h}
w_{\mathbf h}}. \tag{11}
```

Here $`a=(\mathbf h,r)`$ and $`t_{a,j}=j\theta/p_a`$. The denominator is at least $`1-\epsilon`$ by (8). In particular at any fixed $`|s|\le R`$ the limiting probability of a structural hit at the shifted time is at most $`24\epsilon/(1-\epsilon)`$.

Take any sparse winning count $`X_I`$ on a prescribed sublist in a fixed bounded error interval, or ordered count $`Y_{I,I'}`$ of distinct winners on two such tests. Write $`F`$ for the count and $`m_F`$ for its ordinary limiting expectation, the product of the two single means in the latter case. Then

```math
\mathbb E_n^*F\longrightarrow m_F. \tag{12}
```

Indeed for a fixed assignment and fixed choice of primes apply the [conditional dilation theorem](../dilation-groups/README.md#1-theorem) to the base time $`\theta/p_a`$ with the ordinary change of probability induced by the sampling and (4). After forgetting candidate choices this is a density on ordinary data. The data at $`\theta`$ and at the base time determine one another at full levels by (3). The base time is uniform modulo $`N!/p_a`$, which gives the same joint law as the usual period for every fixed finite set of levels and multipliers for all sufficiently large $`N`$. The sparse counts have period one. All ordinary changes in this application can use just the finitely many represented linear systems and their principal levels.

Thus the absolute deviation of $`\operatorname{avg}_{j\in J_n}F(t_{a,j})`$ from $`m_F`$ tends to zero in $`L^1`$ under the changed law before including $`w_{\mathbf h}`$. This is uniform in the prime choices by application to a worst sequence of choices, since the dilation theorem allows the ordinary densities and joint limits to vary with $`n`$. The same conclusion holds for the prime mixture. The number of assignments is fixed before taking $`n\to\infty`$, and $`K`$ is fixed as well. The weight $`w_{\mathbf h}`$ is common to the entire $`j`$ average and bounded by $`K`$, so the deviation in (11) tends to zero. This proves (12).

## 2. Velocity cutoffs

Write

```math
\nu_N=\frac2N\sum_{v\in W}\omega_v\delta_{v/B}
  \longrightarrow\nu,\qquad m=\int d\nu<13/9,
  \qquad \nu(\{0\})\le47/50
```

as in [Central layers §2](../central-layers/offsets.md#2-the-two-lists), with $`\omega_v`$ the fraction of winning numerators in $`W`$. Record at time $`t`$ the points $`(u,e)=(v/B,N(vt-h))`$ for the winning numerators $`h`$. On each bounded window in error and normalized speed, using upper velocity endpoints $`U`$ at continuity points of $`\nu`$, their first and ordered second factorial moment measures in (11) converge as $`n\to\infty`$ to

```math
\rho(du,de)=\nu(du)\,de/2,\qquad
\rho\otimes\rho. \tag{13}
```

Indeed apply (12) on rectangles with the appropriate velocity sublists, including the left endpoint zero. This gives convergence of the finite measures including total masses. At each fixed $`n`$ we use joint limits of point measures on compact windows together with the corresponding interval counts. The ordinary law gives null boundaries at the indicated endpoints, by the first moment, and this persists under the fixed changes of probability. Countably many windows suffice to determine these measures.

For $`|s|\le R`$ let $`D_U(s)`$ be the event that no recorded winner with $`u\le U`$ satisfies $`|e+su|\le1`$. Then

```math
\Pr_n^*(D_U(s))
  \le\frac{24\epsilon+K\,\nu((U,\infty))}{1-\epsilon}.
\tag{14}
```

Indeed by almost coverage at any translated time a failure requires either a structural hit, bounded by (7), or a sparse winner above the cutoff. If some sparse speed hits, so does the winner at that center since the latter has the widest centered interval. These are limiting statements first for each fixed rational multiplier and shift. Absolute continuity permits the changes in (11).

For the fast winners drop the weight $`w_{\mathbf h}`$ at cost $`K`$. At fixed $`a,j`$ and prime choices the remaining change of probability has a density measurable in the ordinary observations of the translated time. In fact translating back subtracts the physical shear of the error coordinate by $`(s/B)(a x+h^T k)`$ in a presentation with coefficients $`a,h`$. The coefficients of this shear have limits on extraction and the original finite coordinates are unchanged. Then apply (3) in reverse. The [ordinary conditional first moment](../joint-moments/README.md#1-statement) at the translated time thus gives the unchanged mean $`\nu((U,\infty))`$ for fast sparse winners. This proves (14), taking further subsequences for each fixed $`s`$ if needed. At bounded velocity the segment test has bounded error range and its boundary is null by the ordinary first intensity.

## 3. Contradiction

The limits (13) and bound (14) are the inputs of [Covering the line](../central-layers/line.md) with the laws indexed by $`n`$. First take the large $`n`$ limit on each fixed compact window and then send $`U`$ to infinity in (14). The coefficient $`K`$ can depend on $`R,\epsilon`$ but is fixed in this order of limits. The remaining bound is arbitrarily small as $`\epsilon`$ decreases. All choices give the same velocity measure $`\nu`$.

For clarity the finite configurations in each compact window at fixed $`n`$ can have zero velocity. In the line argument such a point is a whole-line core if its error is within the chosen radius, and otherwise gives no interval. Upward jumps in covered length as the radius increases preserve the upper bound on the integral of the derivative. The boundary of an overlap test at zero velocity requires the error to be at an endpoint, null in (13). The positive-velocity area and endpoint estimates are unchanged.

Thus $`\nu((0,\infty))\ge1`$ and

```math
1\le m-b+b^2/2,\qquad
b=\int\min(1,\lambda u)\,d\nu(u)
```

for every $`\lambda>0`$. By continuity and the large-$`\lambda`$ limit we can take $`b=1`$, giving $`m\ge3/2`$. This contradicts $`m<13/9`$ and proves the theorem.
