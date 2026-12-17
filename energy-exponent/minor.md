# Minor arcs with an absolute denominator cutoff

[Main results and proof index](README.md)

The result below replaces the minor-arc input to the [range argument](../speed-energy/range.md). The new ingredient is to record each step's rational translation as well as its slope. Its denominator both contributes to the multiplicity saving and determines how many steps are available.

## A compressed incidence estimate

Suppose $`H\to\infty`$, $`1\le M\le H`$, $`Y\ge H^{200}`$. Let $`K\le H^{13}`$ points $`\theta`$ be separated on the circle at scale $`1/(YM)`$, and $`L`$ points $`t`$ at scale $`1/Y`$. Assume

```math
\|q\theta\|>H^{50}/Y\qquad(1\le q\le H^{50})
```

for every left point. Count $`I`$ incidences

```math
h\theta=t+O(1/Y)\pmod 1,\qquad h\asymp M
```

with positive integer multipliers. All constants here are fixed. Then

```math
I^3\lesssim M^2 K^2 L, \tag{1}
```

where $`\lesssim`$ allows $`H^{o(1)}`$ losses. The case $`I=0`$ is understood separately. The cardinality $`L`$ can be unrestricted, since isolated vertices can be dropped and $`I\ll MK`$.

Suppose instead $`I^3\ge H^\nu M^2 K^2 L`$ on a sequence for fixed $`0<\nu<1`$. Write $`D_1=I/K,D_2=I/L`$, so

```math
D_1^2D_2\ge M^2 H^\nu.
```

Use $`\epsilon=\nu^3/10^8`$ in the following argument. All constants may depend on $`\nu`$.

### Divisors at both ends

At a vertex $`v`$ let $`d_v`$ be its original degree, and call a divisor $`b`$ frequent at threshold $`\tau`$ if $`b\mid h`$ for at least $`d_v H^{-\tau}`$ incident edges. The sum of the divisor frequencies at $`v`$, measured as fractions of $`d_v`$, is $`H^{o(1)}`$. Use a fixed increasing geometric list $`\tau_1,\ldots,\tau_{n+1}=\epsilon`$ of ratio $`100`$, with $`n>10/\epsilon`$. For each incidence at either end, take the largest frequent divisor of its label at each threshold. Their sizes are nondecreasing and $`O(H)`$. Each size can grow by a factor exceeding $`H^\epsilon`$ on at most $`2/\epsilon`$ steps. Thus each edge has some index $`i\le n`$ at which both chosen divisors grow by at most $`H^\epsilon`$ from threshold $`i`$ to $`i+1`$. Fix an index working on at least $`I/n`$ edges, retaining those edges only. Put $`\tau=\tau_i`$.

At each end choose the divisor at threshold $`i`$. There are at most $`H^{\tau+o(1)}`$ choices per vertex. For each such choice $`b`$ at $`v`$, and any $`a>H^\epsilon`$, the number of retained incidences with $`a\mid h/b`$ is at most $`d_v H^{-100\tau}`$. Otherwise $`ab`$ was eligible at threshold $`i+1`$ on every one of those edges.

Write the chosen left and right divisors as $`b,c_0`$, and set $`c=c_0/(b,c_0)`$, so

```math
h=bcx,\qquad x\mid h/c_0.
```

Make a left copy for each chosen $`b`$, and a right copy for each chosen $`(c_0,c)`$. The numbers of copies at either end are $`\le H^{\tau+o(1)}`$ per original vertex. An edge is assigned uniquely. Keep dyadic ranges

```math
b\asymp B,\quad c\asymp C,\quad
d_{\mathrm{left}}\asymp D_A,\quad d_{\mathrm{right}}\asymp D_B
```

on at least $`I H^{-o(1)}`$ edges. Here $`d_{\mathrm{left}},d_{\mathrm{right}}`$ are original degrees. Thus $`D_A\gtrsim D_1,D_B\gtrsim D_2`$. Put $`R=M/(BC)`$, so $`R\gg1`$ and $`x\asymp R`$.

Iteratively remove any copy with current degree below $`H^{-3\tau}D_A`$ or $`H^{-3\tau}D_B`$ on its side. The total deletions cost at most $`I H^{-2\tau+o(1)}`$ by summing original degrees over copies. In particular this leaves at least $`I H^{-o(1)}`$ edges. From a left copy there are $`O(M/B)`$ possible $`h`$ and $`O(1)`$ right points per $`h`$. Therefore

```math
B\lesssim H^{3\tau} M/D_1. \tag{2}
```

### The translated steps

Pair two incidences at the same right copy, allowing repeats. This gives a directed step from a left copy $`(\theta,b)`$ to $`(\theta',b')`$ via multipliers $`bcx,b'cy`$. Put $`u=b\theta`$, $`u'=b'\theta'`$ on the circle. For a unique rational $`\alpha=a/d\pmod 1`$ in lowest terms with $`d\mid c`$,

```math
xu-yu'=\alpha+O(1/(CY))\pmod 1. \tag{3}
```

Indeed subtract the incidence equations and divide the integer difference by $`c`$. The translation $`0`$ has denominator one. Give each step its full two-edge data. The reverse step has translation $`-\alpha`$.

There are at least $`I D_B H^{-3\tau-o(1)}`$ steps. Keep a dyadic denominator range $`d\asymp D`$ with this many steps up to subpowers. The steps are still symmetric. Iteratively remove left copies of current outdegree less than $`D_A D_B H^{-8\tau}`$, deleting both orientations. There are at most $`(I/D_A) H^{\tau+o(1)}`$ copies to remove, so a nonempty graph survives. Put

```math
w=\lim \log_H(RD)
```

along a subsequence. We have $`0\le w\le1`$ since $`D\ll C`$.

Count paths of any fixed $`j`$ steps from a fixed surviving left copy. For a prefix ending just before step $`i`$, let $`Z`$ be the product of all preceding $`c_s,x_s,y_s`$. Require

```math
(c_i x_i,Z)\le H^\epsilon,\qquad
(y_i,x_i Z)\le H^\epsilon. \tag{4}
```

These still allow at least half of the steps at the current vertex. For failure of the first condition use the frequency bound on $`h/b=c_i x_i`$ with every divisor of $`Z`$ above $`H^\epsilon`$, then at most $`O(D_B)`$ choices of the second edge. For failure of the second use at most $`O(D_A)`$ first incidences, then the right frequency bound since $`y_i`$ divides the second label divided by $`c_0`$. The excluded count is $`O(D_A D_B H^{-100\tau+o(1)})`$, using the divisor bound on fixed-length products. We have at least

```math
(D_A D_B)^j H^{-8j\tau-o(1)} \tag{5}
```

paths.

### Recovering data from the endpoints

Take

```math
j=\lceil 16/(w+\nu/2)\rceil.
```

Thus $`j\le 33/\nu`$, $`jw\le17`$ and $`(RD)^j\le H^{18}`$ for sufficiently large $`H`$. All assertions below are for that fixed $`j`$.

Along a path put

```math
P=\prod_i x_i,\quad W=\prod_i y_i,\quad
M_i=\prod_{s<i}y_s\prod_{s>i}x_s,\quad
\alpha_*=\sum_i M_i\alpha_i\pmod 1.
```

Then

```math
Pu_0-Wu_j=\alpha_*+O_j(R^{j-1}/(CY))\pmod 1. \tag{6}
```

Both $`P,W\asymp_j R^j`$, $`(P,W)\le H^{2j\epsilon}`$ by (4), and the denominator of $`\alpha_*`$ is $`O_j(D^j)`$. Indeed, for the partial products $`P_i,W_i`$ through index $`i`$ one has

```math
(P_i,W_i)\le(P_{i-1},W_{i-1})(x_i,W_{i-1})(y_i,x_i P_{i-1}).
```

By (4) the last two factors each cost at most $`H^\epsilon`$.

Fix the terminal copy. The ratio $`P/W`$ is determined. In fact two different ratios, after cross multiplication of (6) and clearing both translation denominators, give a nonzero integer $`q\ll_j B(RD)^{2j}\le H^{50}`$ in absolute value with $`\|q\theta_0\|\ll_j (RD)^{2j}/Y\le H^{50}/Y`$, a contradiction. Here $`u_0=b_0\theta_0`$. Thus there are at most $`H^{2j\epsilon}`$ choices of $`(P,W)`$. Factoring them gives $`H^{o(1)}`$ sequences of $`x_i,y_i`$ per choice. For fixed $`P,W`$, the translation $`\alpha_*`$ is determined by (6), since distinct possibilities are spaced by $`\gg_j D^{-2j}`$.

Let $`T=\prod_i d_i`$. Write $`\alpha_*=A/T`$ modulo one with $`A=\sum_i a_i M_i T/d_i`$. For each $`i`$ all terms except the $`i`$-th vanish modulo $`d_i`$. Thus

```math
(T,A)\le\prod_i(d_i,A)
  =\prod_i(d_i,M_i T/d_i)\le H^{2j^2\epsilon}. \tag{7}
```

The last estimate uses $`d_i\mid c_i`$ and (4), which bound each $`(d_i,y_s)`$ for $`s<i`$, each $`(d_i,x_s)`$ for $`s>i`$, and each $`(d_i,d_s)`$ for $`s\ne i`$ by $`H^\epsilon`$. Consequently $`T`$ is the known reduced denominator of $`\alpha_*`$ times an integer at most $`H^{2j^2\epsilon}`$. There are at most $`H^{2j^2\epsilon+o(1)}`$ possibilities for the tuple of denominators by factorization. For each tuple, reduction of $`A`$ modulo each $`d_i`$ allows at most $`\prod_i(d_i,M_i T/d_i)\le H^{2j^2\epsilon}`$ tuples of numerators. In particular the $`c_i`$ cost only $`O_j((C/D)^j)`$ choices. This is where keeping the rational translations pays for the length of the products.

The $`j-1`$ interior $`b_i`$ cost $`O_j(B^{j-1})`$ choices. To count inverse branches in (3), replace a path by an exact solution from the fixed $`u_0`$, choosing the nearest inverse branch at each step. The displacement from each original $`u_i`$ is $`O_j(1/(RCY))`$ since $`x_i,y_i\asymp R`$. Distinct exact terminal values are spaced by at least $`1/W`$ by (6) with zero error. Thus at most one is available for the prescribed endpoint. At step $`i`$ the preceding exact $`u_{i-1}`$ values all lie in one translate of the subgroup of order $`\prod_{s<i} y_s`$. Multiplication by $`x_i`$ identifies at most $`(x_i,\prod_{s<i}y_s)\le H^\epsilon`$ such values. Induction bounds the number of exact trajectories per endpoint by $`H^{j\epsilon}`$. For each exact interior value and fixed $`b_i`$, separation of the original $`\theta_i`$ gives $`O_j(B)`$ choices since $`1/(RCY)=B/(MY)`$. Once the angles and labels are known there are $`O_j(1)`$ choices of the original $`t`$'s, and each original incidence determines its copies.

### Comparison

Multiply the preceding bounds by $`K H^{\tau+o(1)}`$ terminal copies and compare to (5). This gives

```math
(D_A D_B)^j H^{-8j\tau-o(1)}
  \ll_j K H^{\tau+o(1)} B^{2j-2}(C/D)^j H^{(4j^2+3j)\epsilon}.
```

Enlarging the exponent loss, we obtain

```math
K\ \gtrsim\ H^{-20j^2\epsilon}
  \left(\frac{D_1D_2D}{B^2 C}\right)^j
\ \gtrsim\ H^{-24j^2\epsilon}\left(RD\,H^\nu\right)^j.
```

The last step is (2) and $`D_1^2 D_2/M^2\ge H^\nu`$. But $`j(w+\nu)\ge16`$ and $`24j^2\epsilon<1`$, contradicting $`K\le H^{13}`$. This proves (1).

## Application to unequal scales

Use the notation of [range §3](../speed-energy/range.md). In this section $`P`$ again denotes the original height factor. Suppose

```math
N\ge P^{10^6},\qquad P^{\kappa/8}\le H\le P,\qquad P^{-1}\le h\le H.
```

Use the rational arcs $`q,|u|\le P^{100}`$ in $`\theta=a/q+u/(NH^2)`$. Outside them the hypothesis on $`\theta`$ in the incidence estimate holds for $`Y=Nh`$ since $`\|q\theta\|\le H^{50}/Y`$ would imply $`|u|\le H^{52}/h\le P^{53}`$. Use $`M=H/Q`$.

As in [minor arcs](../speed-energy/minor.md), Cauchy in the multipliers gives $`NH^2\int |B_Q|^2\lesssim\mu H^2`$, so values below $`H^{-4}`$ contribute $`\lesssim\mu H^{-2}`$ to the normalized cubic. Thus failure of a relative power saving provides a level $`\delta\ge H^{-4}`$ and $`K\le H^{13}`$ separated samples with

```math
(QH/h) K\delta^3\gtrsim\mu,\qquad K\delta\lesssim\lambda I/H.
```

Indeed a maximal separated set can be thinned to the stated cap since $`\mu/((QH/h)\delta^3)\le H^{12}`$. The second inequality uses an inner Fourier level $`\lambda`$ with $`L`$ separated bins, after dyadic decomposition and coloring. Use equal circular bins of length comparable to $`1/Y`$, keeping adjacent bins in different colors. Inner levels down to $`H^{-6}`$ suffice. The number of levels is $`O(\log H)`$ regardless of the number of bins. The sampling inequality follows by bounding the squared modulus on short disjoint intervals by its local average plus the integral of the absolute derivative, then using the $`L^2`$ derivative bound. Applying this also to the square, the sampled second and fourth moments give $`L\lambda^2\lesssim\mu h`$ and $`L\lambda^4\lesssim h\min(H^{-\kappa},\mu^3)`$. Thus (1) implies

```math
(QH/h) K\delta^3
  \lesssim \frac{\lambda^3 L}{Qh}
  \lesssim \min(\mu\lambda,H^{-\kappa}/\lambda,\mu^3/\lambda)
  \le \mu H^{-\kappa/3},
```

a contradiction. Here the last step uses geometric mean weights $`1/2,1/3,1/6`$. This proves the required minor-arc estimate without changing the absolute rational cutoff for small $`\kappa`$.
