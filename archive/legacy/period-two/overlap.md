# Joint hits at projected centers

[Main results and proof index](README.md)

This note compares the actual shift process with simultaneous congruence requests at heavy projected centers. There is no restriction on the number of directions.

## 1. Setting and conclusion

Use the [prepared lift](lift.md#1-preparing-the-rational-directions). From the grouped far rows take any sublists on any number of directions, retaining only speeds with

```math
q_v\le Q=N^{o(1)}.
```

Use the full hit tests on these sublists without any masks. Write $`r_i=p_i/s_i`$ reduced for the directions and $`B_i`$ for the largest chosen speed on each nonempty direction. Then

```math
\operatorname{lcm}(s_i,s_j)\ge N^{1-o(1)}\min(B_i,B_j)\qquad(i\ne j)
```

by spacing. For each $`v`$ on direction $`i`$ use $`v/s_i=a_v/q_v`$ reduced.

At independent uniform $`t,x\in[0,1)`$ write $`s_i t+p_i x=u_i+y_i`$ with $`0\le u_i<1`$, $`y_i`$ integral. For $`z=c/k`$ reduced and $`e=u_i-z`$ take the labels with

```math
k\mid a_v,\qquad |e|\le q_v/(N a_v).
```

Use all real lifts $`z`$. At this center let $`f_{iz}(m)`$ indicate that for at least one of these labels

```math
q_v\mid k(y_i+mp_i)+c.
```

This is exactly a hit at that center for the rational shift $`t+(x+m)r_i`$. Write $`w_{iz}`$ for its mean over uniform $`y_i\bmod s_i`$ with $`u_i`$ fixed. This does not depend on the residue of $`m`$, and depends on $`c,k`$ only through $`k`$. Fix $`\delta>0`$ and let $`\mathcal B`$ consist of the pairs $`(i,z)`$ with $`w_{iz}\ge\delta`$.

Use $`m`$ uniform on $`0,\ldots,H-1`$. Then

```math
\begin{aligned}
  \mathbb E_{t,x}\sum_{\alpha\in\mathcal B}
  \left|\mathbb E_m f_{\alpha}(m)-w_{\alpha}\right|&=o(1),\\
  \mathbb E_{t,x}\sum_{\substack{\alpha,\gamma\in\mathcal B\\\alpha\ne\gamma}}
    \left(w_{\alpha}w_{\gamma}
    -\mathbb E_m f_{\alpha}(m)f_{\gamma}(m)\right)_+
  &=o(1).
\end{aligned}\tag{H1}
```

For pairs on distinct directions the sum of absolute errors tends to zero in probability. In particular, with $`w_*=\max_{\mathcal B}w_\alpha`$ and $`M=\sum_{\mathcal B}w_\alpha`$, both zero on the empty set,

```math
\Pr_m(\text{some request in }\mathcal B\text{ succeeds})
  \le w_*+(1-w_*)(M-w_*)+o_{L^1(t,x)}(1). \tag{H2}
```

Indeed count a success of the largest request first, then the other successes only on its failure.

## 2. A single direction

Write $`G_i(u_i)=\#\{z:(i,z)\in\mathcal B\}`$ and $`g_i=\int G_i`$. Then

```math
\sum_i(g_i+\int G_i^2)=O_\delta(1).
```

In fact $`\delta G_i\le\sum_z w_{iz}`$, and the latter sum is the cyclic projection of the count retaining the widest actual interval per center within the sublist on direction $`i`$. The assertion follows by $`L^2`$ contraction and the [weighted variance bound](../fixed-height/scales.md). The $`G_i`$ are pairwise independent for different directions by the independent primitive torus forms.

For fixed $`x`$ and uniform $`t`$, $`u_i`$ is uniform and independent of $`y_i\bmod s_i`$. Each $`f_{iz}`$ is a translated gcd mask, since every participating $`q_v`$ is coprime to $`k`$. In fact their lcm is coprime to $`k`$, so one translate of $`y_i`$ by the residue of $`c/k`$ modulo that lcm works simultaneously for all the tests. Thus (1) of [the mask estimate](masks.md) gives the first conclusion of (H1) by averaging the absolute errors and summing $`g_i`$.

For two distinct centers of one direction the same estimate with two masks replaces the shift mean by the exact mean over $`y_i`$, at cost $`o(1)`$ summed by $`\sum_i\int G_i^2`$. For any two requests at fixed centers, including the same center with two different shifts, the exact joint probability over $`y_i`$ is bounded below by the product of means minus

```math
\epsilon_P=P^{-11}+\sum_{p>P}1/p^2=o(1). \tag{H3}
```

To prove this, start with the CRT coordinates at the primes dividing $`s_i`$ shared between the two requests. Replace these coordinates one at a time by independent ones. At a prime $`p`$, with all other coordinates held fixed, each request is either constant or supported on one residue class modulo $`p`$ for $`p>P`$, and on a single class modulo a power of $`p`$ exceeding $`P^6`$ otherwise, by the exposure in the lift. Thus the increase in joint probability costs at most $`1/p^2`$ or $`P^{-12}`$ respectively. This proves (H3) and the same-direction part of (H1).

## 3. Assigning the first hit

At time

```math
T_i=t+(x+m)r_i
```

a success at a heavy center corresponds to an occupied interval at the real center

```math
\alpha_{iz}(m)=(y_i+z+m p_i)/s_i.
```

At this actual center assign the success to the least speed on direction $`i`$ with that center. It provides a longest interval there, so its interval must be occupied. Keep the assignment within each direction even in case of ties between directions.

Write $`\nu_v`$ for the mean over $`t`$ of the count assigned to speed $`v`$. It is independent of $`x,m`$ by using $`T_i`$ as the time variable. Indeed the reduced denominator of $`z`$ is the denominator of $`s_i\alpha_{iz}(m)`$, and the radial displacement $`u_i-z`$ equals $`s_i(T_i-\alpha_{iz}(m))`$. These data determine the threshold test. Thus $`\nu_v\le2/N`$.

Whenever the ordinary hit union of a sublist $`S`$ has measure $`o(1)`$,

```math
\sum_{v\in S}\nu_v=o(1). \tag{1}
```

To see this, compare the event that some assigned success comes from $`S`$ with the ordinary hit union at $`T=t+(x+m)\vartheta`$. On direction $`i`$ the displacement is at most $`1/(N B_i P)`$, so the total probability loss by interval symmetric differences is $`O(1/P)`$. The sum of the assigned counts is bounded by $`\sum_i G_i`$, so the result follows by Cauchy.

We may discard speeds of total $`\nu`$-mass $`o(1)`$ from this assignment, keeping the assignments fixed, so that for every fixed $`L>0`$

```math
\#\{(v,w)\text{ kept on distinct directions}:
\ \max(v,w)/\gcd(v,w)\le LN\}=o(N^2). \tag{2}
```

Indeed for fixed $`\sigma>0`$, restrict first to $`\nu_v\ge\sigma/N`$. Suppose there are $`\gg N^2`$ indicated pairs. By the [dyadic graph extraction](../translated/combine.md#1-heights-bounded-below-by-a-fixed-multiple-of-n) we either have $`\gg N`$ endpoints with hit union of measure $`o(1)`$ or $`\gg N^2`$ edges with both endpoints in a common $`g[AN]`$ for some fixed $`A`$. Only the upper bound on height is needed in this extraction, which uses a product bound on reduced labels and the interval-box description. In its first alternative the displayed divisor-density argument applies directly to the union by keeping one longest interval at each center of that endpoint set. This contradicts (1) and the threshold on $`\nu_v`$.

In the second alternative all chosen rows in that grid lie on one direction. To see this, some common value $`q=N^{o(1)}`$ of the denominators $`q_v`$ occurs on $`N^{1-o(1)}`$ rows $`v=ga`$, $`a\le AN`$. Writing $`\gamma=qg\vartheta`$, we have $`\|a\gamma\|\le N^{-1+o(1)}`$ on them. Two such $`a`$ differ by $`1\le h\le N^{o(1)}`$. Thus $`|h\gamma-b|\le N^{-1+o(1)}`$ for some integer $`b`$. Each $`a(h\gamma-b)`$ is $`N^{o(1)}`$ in size and within $`N^{-1+o(1)}`$ of an integer. Some one integer works on $`N^{1-o(1)}`$ values of $`a`$. Subtracting at their two extremes gives $`|h\gamma-b|\le N^{-2+o(1)}`$. Consequently on every chosen row in $`g[AN]`$ the rational $`ab/(hq)`$ lies within $`N^{-1+o(1)}`$ of $`v\vartheta`$. By spacing this equals the assigned $`vr_i`$, giving the single direction $`b/(ghq)`$. This contradicts distinctness of the directions on the selected edges. Let $`\sigma\downarrow0`$ sufficiently slowly to obtain (2).

## 4. Two functions at each direction

Let $`\widetilde f_{iz}(m)`$ count the assigned successes at $`(i,z)`$ whose first speed was kept in (2). Use the original $`f`$ when no tilde is present. For fixed shifts $`m,m'`$ consider the two choices

```math
H_i=\sum_{z:(i,z)\in\mathcal B}\widetilde f_{iz}(m) L_{iz},
  \qquad
L_{iz}=f_{iz}(m')\ \text{or}\ L_{iz}=w_{iz}. \tag{3}
```

As a function of $`T_i`$ each $`H_i`$ is a sum of nonnegative radial profiles on actual centers $`h/v`$ assigned to $`v`$. The mean $`h_i=\int H_i\,dt`$ is independent of $`x`$.

Here are the precise marks at a fixed radial distance $`d=|T_i-h/v|`$. The first success requires $`d\le1/(Nv)`$, and the winning assignment at $`h/v`$ depends only on $`\gcd(h,v)`$. Also the projected denominator is $`k=v/\gcd(s_i h,v)`$. The active labels and $`w_{iz}`$ depend only on $`k`$ and $`s_i d`$. For $`f_{iz}(m')`$ the other request at this distance for an active label with denominator $`q`$ requires

```math
\frac{k s_i}{v q}\big(h+(m'-m)v r_i\big)\in\mathbb Z.
```

Indeed $`k\mid a`$ for the normalized numerator $`a`$ of that label, $`k`$ is coprime to $`q`$, and the projected shifted center is $`s_i h/v+(m'-m)p_i`$.

At a prime $`p`$ dividing $`q`$, the valuation of $`h+(m'-m)v r_i`$ is required to be at least $`\nu_p(v)+\nu_p(q)-\nu_p(s_i)`$, which does not exceed $`\nu_p(v)`$. If the rational translate is not $`p`$-integral the valuation is fixed. Otherwise the test uses only the translated valuation of $`h`$ up to its cap at $`\nu_p(v)`$.
 Combining by CRT, the entire profile at this radius is a function of two gcd marks on $`h`$, one at zero and one translate, with the latter depending only on $`v,m,m'`$ and its assigned rational. The formula at primes dividing $`q`$ suffices since multiplying the shifted projected center by $`k`$ gives an integer.

At any assigned actual center all the profiles in (3) are nonincreasing in $`d`$. Each is constant out to $`1/(NB_i)`$ since every active-label radius is at least this large. In particular translating $`T_i`$ back to $`T`$ gives the pointwise upper and lower bounds obtained by dilating all radii by $`1+1/P`$ and $`1-1/P`$, respectively. This follows by expressing the profiles as positive mixtures of centered intervals of radii at least $`1/(NB_i)`$.

## 5. Comparing the products

Fix $`m,m'`$ and $`x`$. For two distinct directions first integrate only the products using distinct real actual centers. We claim

```math
\sum_{i\ne j}\int (H_i H_j)_{\mathrm{distinct}}\,dt
  =\sum_{i\ne j} h_i h_j+o(1) \tag{4}
```

uniformly. After either dilation of §4 this is an ordinary unshifted pair problem at $`T`$. Approximate the radial profiles from above and below by steps on a fixed mesh in $`Nvd`$ out to two. By monotonicity the mean losses summed over all rows are bounded by a constant times the mesh width. The steps are differences of interval indicators weighted by two translated gcd masks in the sense of [the pair estimate](translated-pair.md). More explicitly, each step has a mark determined by two gcd values at its defining radius. Subtract adjacent values to obtain the weights on centered intervals.

For the fixed mesh, the summed differences from products of means tend to zero. Indeed the translated pair estimate handles heights greater than any sufficiently large constant times $`N`$ with arbitrarily small limiting error. In the bounded range use (2) and the distinct-center raw overlap bound $`O(1/N^2)`$ per pair, by counting nonzero determinant multiples. Let the mesh tend to zero. The means before approximation are $`(1\pm1/P)h_i`$ for the two dilations, and their sum is bounded. This proves (4).

The omitted identical actual centers have total cost $`o(1)`$ after averaging over $`m`$. Indeed for fixed $`t,x`$ and a pair of heavy centers on distinct directions one has

```math
\alpha_{iz}(m)-\alpha_{jz'}(m)
  =\frac{y_i+z}{s_i}-\frac{y_j+z'}{s_j}+m(r_i-r_j).
```

This vanishes at most once. The total cost is thus bounded after averaging by $`\int(\sum_i G_i)^2/H=o(1)`$. This argument concerns exact coincidences before any dilation. The use of real lifts in (4) counts all other pairs, including distinct lifts of a common point modulo one.

## 6. Squared discrepancies

Write $`d_i=\int\sum_{z:(i,z)\in\mathcal B}w_{iz}^2\,dt`$. Each choice of (3) satisfies

```math
\sum_i\mathbb E_{m,m'}|h_i-d_i|=o(1).
```

Indeed the assignment cutoff costs total mean $`o(1)`$. Without the cutoff the second choice has $`h_i=d_i`$ immediately. For the first, $`h_i\ge d_i-\epsilon_P g_i`$ by (H3), with $`\epsilon_P`$ the error there. Averaging over independent $`m,m'`$ gives $`d_i+o(1)g_i`$ by the single-center mean-square estimate used in §2, since the shift average has the correct mean over $`y_i`$. Thus the absolute errors sum to $`o(1)`$ in expectation. The sum of all $`h_i`$ is bounded uniformly by $`\sum_i g_i`$.

For heavy centers on distinct directions expand

```math
\mathbb E_{t,x}\sum_{\substack{(i,z),(j,z')\in\mathcal B\\i\ne j}}
  \left(\mathbb E_m\widetilde f_{iz}(m)\widetilde f_{jz'}(m)
  -w_{iz}w_{jz'}\right)^2.
```

In the first term of the expansion drop the assignment cutoff on the second copy $`m'`$ only, increasing the expression. The result uses the first choice of (3). The cross term uses the second choice. For either choice the preceding mean comparison and §5 give

```math
\mathbb E_{m,m'}\int\sum_{i\ne j}H_i H_j\,dt\,dx
  =\sum_{i\ne j}d_i d_j+o(1).
```

The constant term equals $`\sum_{i\ne j}d_i d_j`$ exactly by pairwise independence of the primitive phases. This proves convergence to zero of the displayed sum of squares, hence also of the sum of absolute errors by Cauchy and the bounded second moment of $`\sum_i G_i`$.

Removing both assignment cutoffs can only increase the true joint probabilities, proving the lower estimate in mean. For the absolute error in probability, the sum of the increases is at most

```math
2\left(\sum_i G_i\right)
\sum_{(j,z')\in\mathcal B}
\mathbb E_m\big(f_{jz'}(m)-\widetilde f_{jz'}(m)\big),
```

which tends to zero in probability by the bounded first moment of the first factor and the vanishing first moment of the second. This finishes the unrestricted-direction extension.
