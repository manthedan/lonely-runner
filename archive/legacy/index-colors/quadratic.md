# Several factors and offsets under a joint relation bound

[Results and proof index](README.md)

We average the count over shifts that change all the observed phases very little. The [displaced-pair estimate](shifts.md) controls large reduced ratios. At small ratios, a pair carrying significant weight has its centers exactly aligned after a rational translation. A [divisor bound](divisors.md) controls such translations. [Slower speeds](blockers.md) handles the remaining labels for which several factors interact.

## 1. Statement

Use the finitely many factors, coefficients $`c_{ij}`$ and scales $`L_{ij}`$ of [Observations §1](observations.md#1-the-observation-space). Let $`J`$ be the total number of coefficients. Assume for some fixed $`\delta>0`$ and every fixed $`C`$ that eventually

```math
\sum_{ij} c_{ij} z_{ij}=0,\quad z_{ij}\in\mathbb Z,\quad
|z_{ij}|\le C N^{2+\delta} L_{ij}
  \quad\Longrightarrow\quad z=0. \tag{Q}
```

We may decrease $`\delta`$ so that $`\delta\le1`$. Take $`W_N`$ progression-sparse, of size at most $`N`$, with winners assigned internally or in a containing list $`V_N`$ of size $`O(N)`$. For **one factor** the size of the containing list is unrestricted. Use the [winner count](README.md#the-count), applying any one error interval $`I_v\subseteq[-K,K]`$ per speed after the assignment of winners.

**Theorem.** Under (Q), in every joint subsequential limit with $`\mathbb E A_N\to M`$,

```math
\boxed{\mathbb E[A\mid Z,\ \text{all colors on all factors}]=M.} \tag{1}
```

Each array is an arbitrary deterministic coloring of all original horizontal and layer indices of its own factor, with compact metrizable alphabet. All rational multiples, all congruence levels and all offset layers may be observed, including in horizontal dimension one. Countably many factors follow if every fixed finite collection has the stated property, with $`\delta`$ allowed to depend on the collection. There is no hypothesis on a tail of the raw common-center mass. Condition (Q) is stronger than the separate relation hypotheses of [Progressions](../progressions/bases.md#1-presentations). For one linear factor with $`d=1`$ it is automatic. For one such step $`g`$ with an offset $`h`$ it requires

```math
\max\left(\frac{|g|}{(g,h)N^{2+\delta}},
  \frac{|h|}{(g,h)N^{3+\delta}}\right)\longrightarrow\infty.
```

**Reduction.** By [Observations §4](observations.md#4-the-arithmetic-inputs), delete labels of total winner mass $`o(1)`$ without changing any other masks to obtain

```math
\#\{(v,w)\in W_N^2:H(v,w)\le LN\}=o_L(N^2),\qquad
H(v,w)=\frac{\max(v,w)}{(v,w)}. \tag{2}
```

Use $`t=m x`$ for a common principal level $`m`$ and uniform $`x\bmod1`$. Replace all speeds in the list and the containing list by their multiples by $`m`$, keeping the same masks, and denote them again by $`v,w`$. Sparsity, ownership of every center and (2) persist. Write $`r_v(n)`$ for the mask at $`n/v`$, $`A_v`$ for its count and $`A=\sum_v A_v`$ at finite $`N`$ in these coordinates.

By [Observations §§2–3](observations.md#2-passing-to-a-conditional-first-moment) it suffices to take a product $`F(x)=\prod_i F_i((c_{ij} x)_j)`$, with each factor bounded by one on its torus and uniformly continuous in the sense of [Observations (2)](observations.md#3-tests-on-the-phase-torus). In particular

```math
\sup_{x,\ r\in\mathcal D_\rho}|F(x+r)-F(x)|\le\omega(\rho),
  \qquad
\mathcal D_\rho=\{r:\|c_{ij}r\|\le \rho/(N L_{ij})\ \forall i,j\},
  \qquad\omega(\rho)\to0. \tag{3}
```

The factorwise torus continuity is also used for Fourier approximation in [Slower speeds](blockers.md). Take $`K\ge1`$ throughout, enlarging the bound on the error intervals if necessary. We prove $`\int(A-\mathbb E A)F=o(1)`$ and suppress $`N`$ where clear.

For orientation, these are all uses of (Q). Entries bound the size of a relation coordinate after division by $`L_{ij}`$, up to fixed constants. The last two rows use $`0<\theta<\delta/8`$ and $`\gamma=\delta/2`$.

| Argument | Bound |
| --- | --- |
| Fejér product and uniqueness in the test box | $`N`$ |
| Two multiples of one speed in §3 | $`N^2`$ |
| Uniform residues in §4 | $`dN\le N^{2+\delta}`$ |
| Narrow intervals in §4 | $`\lambda N\le N^2`$ |
| One slower speed meeting two directions | $`N^{2+2\theta}`$ |
| Surviving Fourier modes of a mask | $`N^{2+2\theta+\gamma}`$ |

## 2. A measure of small shifts

Fix $`0<\rho<1/20`$. Let $`\sigma`$ be uniform probability on $`\mathcal D_\rho`$ in the circle. Let $`\tau`$ be the law of the difference of two independent samples from $`\sigma`$. Its density is supported on $`\mathcal D_{2\rho}`$ and satisfies

```math
\frac{d\tau}{dr}\ll_\rho K_0(r),\quad
K_0(r)=\prod_{ij}\mathcal F_{\lfloor N L_{ij}\rfloor}(c_{ij}r),
  \qquad
\mathcal F_n(t)=\frac1n\left|\sum_{j=0}^{n-1}e(jt)\right|^2. \tag{4}
```

Indeed $`|\mathcal D_\rho|\gg_\rho\prod (N L_{ij})^{-1}`$ by partitioning the phase torus into boxes of the indicated widths and counting the probability that two samples land in the same box. The difference density is at most $`1/|\mathcal D_\rho|`$. On its support each Fejér factor is at least a constant times $`N L_{ij}`$. By (Q) the product has mean one. Its nonnegative Fourier coefficients are at most one and supported on

```math
\mathcal P=\{\textstyle\sum c_{ij} z_{ij}: |z_{ij}|\le N L_{ij}\}.
```

All representations here are unique.

For any sublist with count $`X`$ inherited from $`A`$, (3) and Cauchy–Schwarz give

```math
|\mathbb E[(X-\mathbb E X)F]|
  \le 2K\omega(\rho)+\sqrt{\operatorname{Var}(X*\sigma)}.
\tag{5}
```

Here $`X*\sigma`$ is the average over translations in the time variable. Its uncentered second moment is the average with respect to $`r\sim\tau`$ of $`\mathbb E_x[X(x)X(x+r)]`$.

## 3. Which pairs can affect the variance?

By [Displaced pairs (1)](shifts.md), the sum over $`H>LN`$ costs at most $`(\mathbb E X)^2`$ plus an error vanishing as $`L\to\infty`$ in upper limit. For any fixed small $`\eta>0`$, the terms $`\eta N\le H\le LN`$ cost $`o_{\eta,L}(1)`$ by (2), since the displaced determinant count bounds every pair by $`O_{K,\eta}(1/N^2)`$. This applies with any sublist and also after further gcd-dependent nonincreasing deletions on the numerators. We use only such deletions in the variance bound.

Take $`H<\eta N`$, $`\ell=\operatorname{lcm}(v,w)`$ and $`\eta`$ sufficiently small in terms of $`K`$. An overlapping pair at centers $`m'/v,n'/w`$ in suitable real lifts must satisfy

```math
|\ell r-D|\le 2K H/N,\qquad D=\ell(n'/w-m'/v)\in\mathbb Z.
\tag{6}
```

Use one lift of $`r`$ in $`[0,1)`$, unfolding the first center modulo one and the second on the real line. This event costs $`O_K(1/(NH))`$ per pair at fixed $`r`$, by the $`\gcd(v,w)`$ representatives and the maximum overlap length. Write

```math
R(v,w)=\#\{j\in\mathbb Z:1\le j\le N/H,\ j\ell\in\mathcal P\}.
```

The probability of (6) is $`O_{\rho,K}((H/N)(1+R(v,w)))`$. Use (4) to majorize the shift density, and majorize the indicator in (6) by $`O_K(H/N)`$ times $`\mathcal F_{\lfloor c_K N/H\rfloor}(\ell r)`$ for a sufficiently small constant $`c_K\in(0,1)`$, decreasing $`\eta`$ as needed. Integrate by Fourier expansion. Hence the terms with $`R(v,w)\le Q_0`$ cost $`o(1)`$ by (2), for any fixed $`Q_0`$.

### A unique direction

Call a label relevant if $`k v\in\mathcal P`$ for some integer $`1\le k\le N`$. Each such label has a unique rational line of representing vectors in this definition, since $`k'z-kz'`$ is a relation of size $`O(N^2 L_{ij})`$ coordinatewise. Use its primitive generator $`u`$ oriented by $`g=g_u=\sum c_{ij}u_{ij}>0`$, and write

```math
T=T_u=\min_{u_{ij}\ne0}\frac{L_{ij}}{|u_{ij}|},\qquad
  \frac v g=\frac{a_v}{b_v}\ \text{reduced},\qquad
\lambda_v=\frac{v}{g T}=\frac{a_v}{b_v T}. \tag{7}
```

Then $`NT\ge1`$, $`T\ll N`$, $`b_v\mid g`$, $`b_v\le N`$, $`a_v\le NT`$ and $`\lambda_v\le N/b_v`$. Indeed $`k v=j g`$ with integer $`1\le j\le NT`$ forces $`b_v\mid k`$ and $`a_v\mid j`$.

Every pair with $`R(v,w)>Q_0`$ has two relevant labels on the **same** line, because $`j\ell/v`$ and $`j\ell/w`$ in the definition are at most $`N`$. Write $`\ell/g=P/B`$ reduced. Each such $`j`$ is a multiple of $`B`$ and $`jP/B\le NT`$. Thus

```math
\frac{BH}{N}\le\frac1{Q_0},\qquad
  \frac P{NT}\le\frac1{Q_0}. \tag{8}
```

Let $`k(r)`$ be the nearest integer to $`g r`$, breaking ties arbitrarily on a null set. On $`\mathcal D_{2\rho}`$ we have $`|g r-k(r)|\le 2\rho J/(NT)`$ by the triangle inequality. Consequently (6) gives

```math
|BD-P k(r)|\le (2K+2\rho J)/Q_0<1
```

for fixed $`Q_0`$ sufficiently large. This integer is zero. In particular

```math
n'/w=m'/v+k(r)/g. \tag{9}
```

This is exact agreement after a rational translation, regardless of the small real displacement remaining in the two windows.

## 4. The nearest integer under the small shifts

For a fixed direction (7), the law of $`k(r)`$ under $`\tau`$ is bounded by a constant depending only on $`\rho,J`$ times a probability uniform modulo **every** divisor $`d\mid g`$ with $`d\le N^{1+\delta}`$. Also for $`1\le\lambda\le N`$ and fixed $`C_0>0`$,

```math
\Pr_{r\sim\tau}\left(|g r-k(r)|\le
  \frac{C_0}{\lambda NT}\right)
  \ll_{\rho,C_0,J} 1/\lambda. \tag{10}
```

To prove these facts let $`\phi`$ be a nonnegative Schwartz function with compact Fourier support, at least one on $`[-1,1]`$. For instance use a squared absolute inverse Fourier transform of a smooth function of nonzero integral, dilated and scaled. For $`h>0`$ put a finite measure on the integers by assigning weight

```math
\nu_h(k)=\int_0^1 K_0(r)\phi((g r-k)/h)\,dr.
```

For $`d\mid g`$ its mass on $`k\equiv a\bmod d`$ is, by Poisson summation,

```math
\frac h d\sum_{n\in\mathbb Z}
\widehat\phi(hn/d)e(-na/d)\widehat K_0(-n g/d).
```

Use $`h=C_0/(NT)`$ and $`d\le N^{1+\delta}`$, or $`h=C_0/(\lambda NT)`$ and $`d=1`$ in the range of (10). Compact Fourier support forces $`|n|\ll_\phi d/h`$. The frequency $`ng/d`$ is integral since $`d\mid g`$. Write $`n g/d=\sum c_{ij}z_{ij}`$ in $`\mathcal P`$. Then $`n u-dz`$ is a relation of size $`O_{C_0,\phi}(N^{2+\delta} L_{ij})`$, since $`|u_{ij}|\le L_{ij}/T`$. By (Q) we have $`n u=d z`$, forcing $`d\mid n`$ by primitivity, and $`|n|/d\le NT`$. Thus the mass is independent of $`a`$. Summing over residues gives total weight $`O_\phi(h(1+NT))`$. In the first case take fixed $`C_0\ge2\rho J`$. The same $`\nu_h`$ works for every eligible $`d`$, and by (4) and the nearest-integer bound in §3 it dominates the law up to a constant. Its mass is positive and bounded, since $`NT\ge1`$. Normalize to obtain the stated probability. In the second case the total mass is $`O_{C_0,\phi}(1/\lambda)`$, giving (10) by (4). We use neither uniformity conditional on a small error nor uniformity modulo the lcm of the eligible $`d`$'s.

## 5. Charging the remaining pairs

Fix $`L_0>1`$ and $`A_0>1`$. In this section assume we have removed the relevant labels with

```math
\lambda_v\le A_0,\qquad b_v\le N^\theta,\qquad
u\text{ has nonzero coordinates in at least two factors}, \tag{11}
```

where $`\theta>0`$ is fixed. The covariance for those labels is treated separately in §6. There are no such labels for a single factor.

Further trim the remaining list as follows, charging the cost in first moment. On the relevant labels with $`\lambda_v\le A_0`$ keep only

```math
b_v>B_0,\qquad (m',a_v)\le b_v^\xi \tag{12}
```

at the numerator $`m'`$, where $`B_0`$ is fixed large and $`0<\xi<1/4`$. These are nonincreasing gcd masks because $`a_v\mid v`$. The total mass removed vanishes in the order $`N\to\infty`$, $`B_0\to\infty`$ for each fixed $`\xi`$.

Indeed $`|a_v u_{ij}|\le A_0 b_v L_{ij}`$. When the line uses one factor, bounded $`b_v`$ puts $`v`$ in boundedly many progressions of volume $`O(N)`$ by splitting the possible integer vectors $`a_v u`$ in that block by residues modulo $`b_v`$. For the gcd trim put $`L(a)=\mathbb E_{m'\bmod a}(m',a)^{1/2}`$. By [One step §1](period.md#removing-a-small-mass), taking large moments also for the pointwise bound,

```math
\sum_{a\le Y}L(a)^r\ll_r Y,\qquad L(a)\ll_\alpha a^\alpha
  \quad(r\in\mathbb N,\ \alpha>0).
```

For $`D_1<b_v\le2D_1`$ on the one-factor lines,

```math
\sum_v L(a_v)^r\ll_{r,A_0} N D_1^{J+1}.
```

In fact $`(a_v u,b_v)`$ determines $`v`$. Choose any nonzero coordinate $`z`$ of $`a_v u`$ and use $`L(a_v)\le L(|z|)`$ by divisibility. The moment estimate along that coordinate, trivial counts in the other coordinates of the one active block and the $`O(D_1)`$ denominator choices give the bound, since $`\prod_j L_{ij}\asymp N`$ there. Hölder using at most $`N`$ labels bounds the loss in this block by $`O(D_1^{(J+1)/r-\xi/2})`$. Choose $`r>2(J+1)/\xi`$ and sum dyadically. When the line uses more than one factor we have $`b_v>N^\theta`$ and $`a_v\ll N^2`$. Choose $`\alpha<\theta\xi/4`$ in the pointwise bound to get $`b_v^{-\xi/2}L(a_v)=o(1)`$ uniformly. This proves the mass assertion.

Write $`X`$ for the count after these removals, retaining the old center assignment. Use §3 for $`X`$. It remains to bound the contribution to the second moment of $`X*\sigma`$ from pairs with $`R(v,w)>Q_0`$ in the small $`H`$ range. For any anchor $`m'/v`$ and fixed displacement $`r`$, every possible partner has the same $`g`$ by §3. By (9) it must have a prescribed center, so there is at most one retained partner by uniqueness. For an anchor at the second time use the reverse translation, with the same assertion. This remains true after any of the deletions. We count anchors in one period, using periodicity when reversing roles.

* If the speeds have ratio outside $`[1/L_0,L_0]`$, charge the slower anchor. The length is at most $`2K/(N L_0 v)`$ for slower speed $`v`$. The two orientations together cost at most $`4K/L_0`$ after summing over at most $`v`$ centers per anchor speed.
* For comparable speeds with $`\lambda_v>A_0`$ on either side, charge such an anchor. Equations (6) and (9), or the original two error intervals, give $`|g r-k(r)|\le K(1+L_0)/(\lambda_v NT)`$. By (10) and uniqueness the total cost is $`O_{K,L_0,\rho,J}(1/A_0)`$, charging the anchor lengths.
* Otherwise both anchors obey (12). Fix $`m'/v`$ and write $`g m'/v=c/q`$ reduced. Thus $`q=a_v/(m',a_v)`$ and $`Y=qg/v=b_v/(m',a_v)>B_0^{1-\xi}`$. For every possible partner, $`g n'/w=c/q+k(r)`$ by (9), and its reduced denominator is also $`q`$. Hence

```math
b_w\mid c+q k(r),\qquad (b_w,q)=1,\qquad b_w\mid g,\qquad
Y/L_0\le b_w\le (L_0 Y)^{1/(1-\xi)}.
```

The bounds follow from $`qg/w=b_w/(n',a_w)`$ and (12). For fixed $`L_0,\xi`$ and sufficiently large $`B_0`$ this lies in $`[Y/L_0,(Y/L_0)^{1+3\xi}]`$, and $`b_w\le N`$. If the candidate set is nonempty then $`X_*=Y/L_0\le N`$. Apply §4 and [Divisor windows (1)](divisors.md) with $`G=g`$, threshold $`X_*`$ and exponent $`3\xi`$. For each fixed anchor, **before** conditioning on a partner, the probability of any eligible divisor tends to zero uniformly in upper limit as $`B_0\to\infty`$, $`\xi\downarrow0`$. By uniqueness, multiply this bound by the total anchor charge at most $`2K`$.

These estimates together with §3 bound the variance in (5). No lower bound on correlations in the large-$`H`$ range is used.

## 6. Conclusion and order of choices

For the sublist (11), [Slower speeds](blockers.md) proves that its original centered integral against the product test is negligible in the order $`N\to\infty`$ followed by $`\theta\downarrow0`$, for every fixed $`A_0`$. This is the only step that uses a bound on the containing-list size or the product structure of the Fourier coefficients. The sublist in (11) is fixed from the original set of frequencies $`\mathcal P`$ and the speeds. Its count plus the count of the complement is the original count because the assignment of centers did not change.

First fix $`\rho,L_0,A_0`$ and sufficiently small $`\theta>0`$. Use §5 on the complement of (11). In upper limit take first $`N\to\infty`$ with all cutoffs fixed. Let the large-$`H`$ threshold $`L`$ in §3 tend to infinity. Send $`B_0\to\infty`$ and then $`\xi\downarrow0`$ for the trim and the last charge. Thus the upper bound on the absolute centered integral of the complement is at most

```math
2K\omega(\rho)+
  \left(4K/L_0+O_{K,L_0,\rho,J}(1/A_0)\right)^{1/2}.
```

The bound is independent of $`\theta`$. Send $`\theta\downarrow0`$ for (11), then $`A_0\to\infty`$, $`L_0\to\infty`$ and $`\rho\downarrow0`$. This proves (1).

For a single factor, the proof after the level rescaling only requires (3) on the bounded time tests and the arithmetic assumptions on the list and basis. In particular no condition on unobserved offset coordinates or on a factorization of the colors is needed within one factor.
