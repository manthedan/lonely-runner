# Removing weak centers and transforming the remaining profiles

[Main results and proof index](README.md)

Use the setting and preparation of [the weighted lift](lift.md) for an almost cover, with core avoidance indicators $`A_i`$ on the primitive phases $`u_i=s_i t+p_i x`$. The far rows have total raw mass $`\beta\le1-2\epsilon`$. Among them choose all grouped rows with $`q_v\le Q=N^{o(1)}`$, where $`Q`$ grows sufficiently slowly on the scale of powers of $`N`$ but satisfies

```math
\max_{s\le N^{C+1/20}}\tau(s)=o(Q).
```

This choice is possible by the divisor bound. Take the notation and success probabilities $`w_{iz}`$ from [Joint hits](overlap.md#1-setting-and-conclusion) on these chosen rows. They are the full cyclic union probabilities at individual projected centers. There is no bound on the number of directions.

**Claim.** There are $`\delta_N\downarrow0`$ and $`0\le\rho\le\beta`$ such that for $`\mathcal B=\{(i,z):w_{iz}\ge\delta_N\}`$, $`M=\sum_{\mathcal B}w_{iz}`$ and $`w_*=\max_{\mathcal B}w_{iz}`$, with empty maximum zero,

```math
\begin{aligned}
  \mathbb E\left[\left(\prod_i A_i\right)
  \big(1-\rho-M+w_*(M-w_*)\big)_+\right]&=o(1),\\
  \rho+\mathbb E\sum_{\mathcal B}-\log(1-w_{iz})&\le\beta+o(1).
\end{aligned}\tag{1}
```

Both estimates are on the uniform two-torus. There is also a variance rule for transformed profiles. Let $`\psi(w)=w h(w)`$ with $`h`$ nonnegative, uniformly bounded and of uniformly bounded variation on $`[0,1]`$, possibly depending on the sequence. Thresholds may be included in $`h`$. Then

```math
\operatorname{Var}\left(\sum_{i,z}\psi(w_{iz})\right)
  \le \mathbb E\sum_{i,z}\psi(w_{iz})^2+o(1). \tag{2}
```

## 1. Proof of the variance rule

For a single direction $`i`$, retain the widest interval per actual center in its chosen sublist $`V_i`$ alone. Write $`z`$ for the projection of the actual center modulo one after multiplication by $`s_i`$, with lifts as needed. At a retained actual hit multiply the count by $`h(w_{iz})`$ at its projected radial position. If $`C_i'`$ denotes the resulting count on the original time circle, its average under shifts by $`1/s_i`$ is exactly $`M_i'(s_i t)`$ with

```math
M_i'(u)=\sum_z\psi(w_{iz}).
```

Indeed each success at that projected center contributes once, with the indicated multiplier independent of the orbit coordinate. In particular

```math
\int(M_i')^2=\int C_i'(t)M_i'(s_i t)\,dt
```

by orthogonal projection. Within this product the equal-center contribution is exactly $`\sum_z\int\psi(w_{iz})^2`$, by averaging at that center. The term for matching actual centers uses the projected orbit average on the right. Different directions are independent in pairs on the torus.

Write $`b_i=2|V_i|/N`$. The contribution on distinct centers for a pair $`v,w\in V_i`$ is bounded by $`O_h(N^{-2})`$. Indeed the second grid has speed $`w q_w`$ with weight at most $`\|h\|_\infty/q_w`$ and radii at most $`1/(Nw)`$. Count nonzero displacements as in [the cyclic comparison §2](cyclic.md#2-unshifted-products-with-a-projected-label). Consequently all directions with $`b_i\le\eta`$ together have distinct-center terms costing $`O_h(\eta)`$ for every fixed $`\eta>0`$.

For each of the at most $`2/\eta`$ remaining directions, we claim that the distinct-center term is bounded by $`(\int M_i')^2+o(1)`$. We give the details of the required extension of [the cyclic comparison](cyclic.md#3-the-full-approximation).

* At each retained center $`j/v`$ the multiplier is a function only of $`\gcd(j,v)`$ and the radial distance. This follows from the formula for the projected denominator $`v/\gcd(s_i j,v)`$ and the dependence of $`w_{iz}`$ on that denominator and projection distance. As a function of $`Nv|t-j/v|\in[0,1]`$ the multiplier has uniformly bounded variation, by monotonicity of $`w_{iz}`$ in distance. Majorize by its supremum on each of $`L`$ equal mesh intervals. The added mean summed over all speeds is $`O_h(1/L)`$. These step majorants are bounded by a constant times the ordinary retained profiles.
* At fixed $`L`$ expand the step majorants by differences of centered intervals. A signed mark can be split into its positive and negative parts, since the pair errors used below are absolute. Their endpoint marks are bounded gcd masks, with no monotonicity in the gcd required. This also holds for the projected factor at grid $`w q_w`$, after multiplying its weights by $`q_w`$, by the same unit invariance as in [the cyclic comparison §2](cyclic.md#2-unshifted-products-with-a-projected-label). For a general pair of radii $`\lambda/(Nv),\lambda'/(Nw)`$ with $`0\le\lambda,\lambda'\le1`$, the determinant weights there have unpunctured integral $`4\lambda\lambda'`$ and the same peak and variation bounds. Thus the large-$`R'`$ absolute error estimate there applies unchanged. Here $`R'=\max(v,w)\operatorname{den}(\ell r_i)/(N\gcd(v,w))`$ and $`\ell=\operatorname{lcm}(v,w)`$. Consequently the total difference between the distinct-center terms and products of means on $`R'`$ above a large fixed constant is arbitrarily small as that cutoff grows. Likewise the pairs with $`\max(v,w)/\gcd(v,w)`$ smaller than a small fixed multiple of $`N`$ cost arbitrarily little by [Scale mass (5)](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure).
* On the remaining range the distinct-center contribution itself is $`o(1)`$. A contrary lower bound gives $`\gg N^2`$ edges with contribution $`\gg N^{-2}`$. Use the [dyadic graph extraction](../translated/combine.md#1-heights-bounded-below-by-a-fixed-multiple-of-n). Its endpoint alternative of vanishing retained mass is impossible by Cauchy, the [weighted variance estimate](../fixed-height/scales.md) on the ordinary retained profiles and contraction of their projection, since our positive step majorants are dominated by a bounded multiple of those profiles. Thus a common $`g[AN]`$ for fixed $`A`$ contains both endpoints of $`\gg N^2`$ edges. On each such edge $`\operatorname{den}(\ell r_i)`$ is bounded by a fixed constant. If $`v=ga,w=gb`$ and $`d=\operatorname{den}(g r_i)`$, then $`d>P`$ since $`q_v>P`$, and $`d\mid j ab`$ for a bounded positive integer $`j`$. At each fixed $`j`$ put $`d'=d/\gcd(d,j)`$. The number of possible pairs $`a,b\le AN`$ is at most $`(AN)^2\tau(d')/d'=o(N^2)`$, by distributing the factors of $`d'`$ between $`a`$ and $`b`$. This is a contradiction.

For clarity first set aside heights below $`\kappa N`$ for a fixed small $`\kappa>0`$. On the remaining pairs apply the large-scale estimate to $`R^\prime>T`$ and the graph argument to $`R^\prime\le T`$. Send $`T`$ to infinity before $`\kappa`$ tends to zero, then let $`L\to\infty`$. This argument applies along any sequence of single selected directions with $`b_i>\eta`$. Summing the resulting inequality, then letting $`\eta\downarrow0`$, proves (2).

## 2. Proof of the two constraints

Retain the usual actual-center winners in the list of all far rows outside the chosen sublists. By [cyclic approximation](cyclic.md), its mean over the shifts $`t+(x+m)\vartheta`$ is the sum of its ungrouped constant and projected grouped profiles up to $`o(1)`$ in $`L^1(t,x)`$. Every such grouped profile has weight at most $`\tau(s_i)/Q`$ at each center, since all active rows of any one denominator there require the same residue. The [clipped variance estimate](lift.md#3-cost-at-a-projected-center) replaces these projected profiles together by their means at cost $`o(1)`$ in $`L^1`$. Denote the resulting constant by $`\rho_0`$.

On the union of the chosen sublists now retain one winner per actual center globally. Their shifts can use the rational $`r_i`$ in place of $`\vartheta`$ on each sublist, at cost $`O(1/P)`$ in total expected absolute count difference by the interval symmetric differences. Write $`f'_{iz}(m)`$ for the contribution of each projected center after this change and $`w'_{iz}`$ for its mean in the uniform cyclic coordinate. They satisfy $`f'_{iz}\le f_{iz}`$ and $`w'_{iz}\le w_{iz}`$ by construction.

Apply [cyclic approximation](cyclic.md) on this union to get

```math
\left\|\mathbb E_m\sum_{i,z} f'_{iz}(m)-\sum_{i,z} w'_{iz}\right\|_{L^1(t,x)}
  =o(1).
```

At any fixed threshold $`\delta>0`$ this identity also holds on the set $`\mathcal B`$ of centers with $`w_{iz}\ge\delta`$. Indeed [the single-center estimate](cyclic.md#1-a-projected-center) applies to each $`f'_{iz}`$ for fixed primitive coordinate, and $`\sum_i g_i=O_\delta(1)`$. By subtraction, the actual shift mean on the remaining centers is bounded above, up to $`o(1)`$ in $`L^1`$, by $`\sum_{w_{iz}<\delta}w_{iz}`$. The variance of this upper profile is at most $`2\delta+o(1)`$ by (2) applied to $`h(w)=\mathbf1_{w<\delta}`$.

Use $`\rho=\rho_0+\mathbb E\sum_{w_{iz}<\delta}w_{iz}`$. The [cost bound of the lift](lift.md#3-cost-at-a-projected-center) applied to the full unions in each chosen direction gives $`\rho\le\beta`$ and the second inequality of (1). On the heavy centers enlarge back to the original unions, and apply the [joint hit theorem](overlap.md), giving the upper bound $`M-w_*(M-w_*)+o(1)`$ on the conditional success probability in $`L^1`$. On the core miss set almost coverage requires the sum of all these conditional probabilities to reach one up to a vanishing deficit in $`L^1`$, by the same argument as in the lift. Thus the first left side of (1) is $`O(\sqrt\delta)+o_\delta(1)`$ at each fixed $`\delta`$. Taking $`\delta_N\downarrow0`$ slowly proves the claim.

## 3. An additive consequence

Set $`B=1-\rho\ge2\epsilon`$. On $`0\le w\le1`$ put

```math
\phi_B(w)=
\begin{cases}
  w-w^2(1-w/B), &w\le B,\\
  B,&w>B.
\end{cases}
```

Then

```math
\mathbb E\left[\left(\prod_i A_i\right)
  \left(B-\sum_{\mathcal B}\phi_B(w_{iz})\right)_+\right]=o(1).
\tag{3}
```

To verify this only $`w_*\le B`$ needs consideration. Put $`a_j=w_j/B`$ on the heavy centers, $`a=\max a_j`$, $`T=\sum a_j`$. If $`T\ge1`$, then

```math
\sum_j a_j^2(1-a_j)\le a(T-a). \tag{4}
```

For $`a\le1/2`$ the left side is at most $`a(1-a)T`$, which suffices. For $`a>1/2`$ put $`b=T-a\ge1-a`$. The terms other than a chosen maximum contribute at most $`b^2(1-b)`$ for $`b\le1/2`$, and at most $`b/4`$ otherwise. The desired bound

```math
a^2(1-a)+b^2(1-b)\le ab
```

holds from $`b=1-a`$ to $`1/2`$ by equality at the left endpoint and $`2b-3b^2\le1/3<a`$. The continuation with $`b/4`$ holds by the same derivative comparison.

If $`T<1`$, extend to total one using extra entries at most $`a`$ when $`a>0`$. The resulting bound has the same right side as (4) plus $`a(1-T)`$, and also holds for $`a=0`$. Consequently

```math
\sum_{\mathcal B}\phi_B(w_j)\ge M-w_*(M-w_*)-(B-M)_+.
```

This proves (3) by (1). The multiplier $`h(w)=\mathbf1_{w\ge\delta_N}\phi_B(w)/w`$ has uniformly bounded variation and supremum, so (2) applies directly. For use with [the mixed moments](variance.md#2-mixed-moments) one may truncate each direction's transformed sum to zero on a core hit of that same direction, as in the variance proof. If every core direction has $`o(N)`$ rows, this changes the variance upper bound by at most $`o(1)`$ with no cost to (3). The variation of each transformed sum remains polynomial by counting the original interval boundaries, so Fourier truncation in that argument is valid.
