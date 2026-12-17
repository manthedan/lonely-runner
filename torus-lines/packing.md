# A gap for packing rational grids at every fixed density

[Main results and proof index](README.md)

## 1. Statement

Let $`V`$ consist of $`n`$ distinct positive integers. Use normalized length on $`\mathbb T=\mathbb R/\mathbb Z`$, let $`\|x\|`$ be distance to an integer, and write

```math
X_\lambda(t)=\sum_{v\in V}\mathbf 1_{\|vt\|<\lambda/(2n)},\qquad
E_\lambda(V)=\int (X_\lambda(t)-1)_+\,dt.
```

For $`0<\lambda\le n`$ the total length counted with multiplicity is $`\lambda`$. The union has length $`\lambda-E_\lambda(V)`$.

**Theorem 1.** For every fixed $`0<\lambda\le1`$ there is $`c(\lambda)>0`$ such that, for all $`n\ge2`$ and all $`V`$ as above,

```math
E_\lambda(V)\ge c(\lambda). \tag{1}
```

For $`\lambda=1`$ see [Hu and Jing, *Near optimal gap in the Lonely Runner Conjecture*](https://arxiv.org/pdf/2610.23790). The interest here is the entire interval below one. In particular, any positive fraction of the speeds in a large Lonely Runner problem incurs a positive loss in the union bound. The constant in (1) is independent of the sizes of the integers.

One additional result used in the proof concerns pairs of distinct grid points. Let

```math
\mathcal C(V)=\bigcup_{v\in V}\{k/v\bmod1:0\le k<v\},\quad
M=|\mathcal C(V)|,\qquad S=\sum_{v\in V}v.
```

**Theorem 2.** Suppose $`n\to\infty`$, $`V\subset[B,2B]`$ with $`B`$ allowed to vary, and $`S-M=o(S)`$. For every fixed bounded interval $`I\subset\mathbb R`$,

```math
\frac1M\#\{(x,y)\in\mathcal C(V)^2:x\ne y,\ M[y-x]\in I\}\ \longrightarrow\ |I|. \tag{2}
```

Here $`[t]`$ is the representative in $`[-1/2,1/2)`$. This is Poissonian pair correlation for the sets of distinct centers. The hypothesis only counts discarded copies of repeated points. It allows those points to have very high multiplicity.

The role of (2) is subtle. Positive pair counts alone can come from a small region where many points cluster. We use the differences of counts in adjoining windows. If very few points have close neighbors, the second moments of those differences force the excess counts to be nearly equal in adjoining windows. Iteration contradicts the average spacing.

## 2. Proof of Theorem 2

Keep only the smallest speed at each repeated center. The retention decision for $`j/v`$ is a function of $`\gcd(j,v)`$, since it depends only on the reduced denominator. The number of discarded copies is $`S-M=o(nB)`$.

### Excluding a dense set of multiples

We claim that for each fixed $`C\ge1`$ there are $`o(n)`$ speeds of the form $`gk`$, $`1\le k\le Cn`$, uniformly in positive integers $`g`$. Otherwise take at least $`\eta n`$ such speeds. Fix $`D>4C/\eta`$. Choose a finite $`P>D`$ with

```math
\prod_{D<p\le P}(1-1/p)<\eta/(4C)
```

over primes, possible by divergence of the sum of reciprocal primes. By periodicity at most $`\eta n/4+O_P(1)`$ positive integers up to $`Cn`$ miss all these primes. Choose one such prime factor $`p`$ of each remaining $`k`$, and write $`k=pj`$. There are fewer than $`\eta n/4`$ possible $`j`$. In each group with the same $`j`$, the speed $`gjp`$ loses at least $`gj`$ centers to the smallest speed of the group, unless it is itself the smallest. All centers in the $`gj`$-grid are shared. Since $`gj\ge B/P`$, this costs $`\gg_{\eta,P}nB`$ discarded copies, a contradiction.

### Using the marked correlation estimate

Apply [the reduction in the speed-scale paper, §§1–2](../scale-mass/#2-reduction-to-large-reduced-ratios) with $`N=n`$. It gives a sublist $`U`$ for which

```math
\#\{(v,w)\in U^2:\max(v,w)/\gcd(v,w)\le Ln\}
  =o_L(n^2)
```

for every fixed $`L`$, deleting labels of retained mass $`o(1)`$ in that paper's normalization. If $`r_v`$ is the number of retained centers on $`v`$, then

```math
\sum_{v\notin U}r_v\le nB\sum_{v\notin U}\frac{2r_v}{nv}=o(nB).
```

Since the total discarded count is $`o(nB)`$ as well and each grid has at least $`B`$ centers, only $`o(n)`$ speeds were deleted. We may therefore use the displayed condition on all of $`V`$.

It suffices to take $`I\subset(0,\infty)`$, by interchanging the two points for negative differences and excluding zero. Put $`\ell_v=2/(nv)`$, $`A_{vw}=\max(\ell_v,\ell_w)`$ and $`h_{vw}=\min(\ell_v,\ell_w)`$. In [that paper's §3, equation (6)](../scale-mass/#3-marked-pair-correlation-away-from-identical-centers), let the marks be the retention indicators, so $`\alpha_v=r_v/v`$. Use

```math
F_{vw}(u)=\frac{\mathbf 1_{M A_{vw}u\in I}}{M h_{vw}}
  \quad(u\ge0).
```

Indeed $`M h_{vw}`$ and $`M A_{vw}`$ are bounded above and away from zero since $`M\sim S\asymp nB`$, giving the required fixed bounds on variation, support and magnitude. The left side of (6) in that paper is exactly the left side of (2) for large $`n`$. Its main term is

```math
\frac4{n^2}\sum_{v,w}\alpha_v\alpha_w
  \frac{|I|}{M^2h_{vw}A_{vw}}
  =\frac{|I|}{M^2}\left(\sum_v r_v\right)^2=|I|.
```

This proves Theorem 2. The only arithmetic input beyond elementary prime facts in the cited reduction and comparison is [Green and Walker, Lemma 2.1](https://arxiv.org/pdf/2012.02078#page=3). Compare also [Hu and Jing, Theorem 7.2](https://arxiv.org/pdf/2610.23790#page=21) for the loss at common centers.

## 3. Neighboring windows

**Lemma 3.** Let finite sets $`\mathcal C`$ in the circle have $`M\to\infty`$ elements and satisfy (2). Let $`0<a\le1`$ be fixed. For uniform $`t`$ let $`Y`$ count their points in $`[t,t+2a/M)`$ modulo one. Then

```math
\liminf\mathbb E(Y-1)_+\ge a^4/200.
```

*Proof.* Fix $`k=\lceil2/a\rceil`$. Let $`Y_j`$ count points in $`[t+ja/M,t+(j+1)a/M)`$ for $`0\le j<k`$, and put

```math
Z_j=\mathbf 1_{Y_j>0},\qquad U_j=Y_j-Z_j,\qquad
e=\mathbb E U_j,\qquad \epsilon=\mathbb E(Y-1)_+.
```

By stationarity $`e`$ is independent of $`j`$ and $`e\le\epsilon`$. For distinct $`i,j`$,

```math
\mathbb E Y_i=a,\qquad \mathbb E Y_i^2=a+a^2+o(1),\qquad
\mathbb E Y_iY_j=a^2+o(1).
```

Indeed distinct centers contribute the integral of a translated triangular function of base $`2a`$ and height $`a`$ against the measure in (2). Step function approximation suffices. An identical center contributes $`a`$ to the total diagonal and zero across disjoint windows.

Put $`p_{ij}=\mathbb E Z_iZ_j`$. For adjoining windows $`p_{i,i+1}\le\epsilon`$ since two occupied windows give at least one excess point in their union. The functions $`Z_j`$ and $`U_j`$ are nondecreasing functions of the count, so $`(Z_i-Z_j)(U_i-U_j)\ge0`$. Thus

```math
\mathbb E(U_i-U_{i+1})^2\le 2a+o(1)-2(a-e-p_{i,i+1})\le4\epsilon+o(1).
```

By the triangle inequality in $`L^2`$ the same bound times $`(j-i)^2`$ holds between any two different windows. Now $`\mathbb E U_i^2=a^2-e+o(1)`$ and $`Y_iY_j\ge U_iU_j+Z_iZ_j`$. Therefore

```math
p_{ij}\le a^2+o(1)-\mathbb E U_iU_j
  \le e+2(j-i)^2\epsilon+o(1).
```

The probability that any window is occupied is at most one. The first two terms of inclusion-exclusion give

```math
1\ge k(a-e)-\sum_{i<j}p_{ij}
  \ge ka-\left(k+\binom k2(1+2k^2)\right)\epsilon-o(1).
```

Since $`ka\ge2`$ and $`2\le k\le3/a`$, this proves the claimed bound. In particular this argument gives a positive fraction of arbitrarily small fixed normalized gaps under (2).

## 4. All speed scales

Assume (1) fails, so along a sequence $`E_\lambda(V)=o(1)`$. Then $`n\to\infty`$. Indeed any two speeds meet in length at least $`\lambda^2/(2n^2)`$. After division by their gcd, let $`b`$ be the larger speed. For $`b<n/\lambda`$ their common center alone gives length at least $`\lambda/(nb)`$. Otherwise condition on the phase of the larger speed. The other is uniform on a translated $`b`$-grid, of which at least $`\lfloor\lambda b/n\rfloor`$ points hit except at a null set of endpoints.

Within any subfamily, delete repeated centers as in Section 2. The total length removed is at most $`E_\lambda(V)`$ by nesting. At phase width $`\Lambda/n`$ for any fixed $`\Lambda>0`$ the removed length is consequently still $`o(1)`$, because it scales by $`\Lambda/\lambda`$. Here widths are full lengths on the phase circle.

### A substantial dyadic interval

If $`m\ge\beta n`$ speeds occur in some $`[B,2B]`$ along a subsequence for a fixed $`\beta>0`$, take only those speeds. The discarded proportion of centers is $`o(1)`$ since every discarded interval has length at least $`\lambda/(2nB)`$ and $`S\ge m B`$. Apply Theorem 2 to this subfamily, so $`M\sim S`$. For $`a=\beta\lambda/8`$ we have $`2a/M\le\lambda/(2nB)`$ eventually. A window of this length centered at a uniform time counts only centers whose retained intervals contain the time. Lemma 3 contradicts $`E_\lambda(V)=o(1)`$.

### Widely separated groups

We may therefore suppose that every dyadic interval contains $`o(n)`$ speeds uniformly. Take the slowest $`\lfloor n/3\rfloor`$ speeds as $`A`$ and the fastest $`\lfloor n/3\rfloor`$ as $`F`$. Then $`\min F/\max A\to\infty`$. Otherwise a bounded number of dyadic intervals would contain the middle third.

For fixed $`K>0`$, let $`X`$ count the retained intervals of $`F`$ at width $`K/n`$. We have

```math
\mathbb E X=K/3+o(1),\qquad
\mathbb E X^2\le K/3+(K/3)^2+o(1). \tag{3}
```

The first follows from the small deletion loss. For the second, all distinct retained centers are different points. For two grids with speeds $`v,w`$ the overlap as a function of real displacement $`z`$ is an even function $`H(z)`$ decreasing on $`z\ge0`$ until zero, the convolution of their two centered interval indicators. Using $`P=\operatorname{lcm}(v,w)`$, $`g=\gcd(v,w)`$ as before, the contribution from nonzero differences is at most

```math
g\sum_{j\ne0}H(j/P)\le gP\int_\mathbb R H(z)\,dz
  =vw\frac{K}{nv}\frac{K}{nw}=\frac{K^2}{n^2}.
```

An individual grid has disjoint intervals for large $`n`$. This proves (3).

Cauchy–Schwarz gives $`\Pr(X=0)\le 1/(1+K/3)+o(1)`$. Choose $`K`$ large enough that this upper bound is less than $`\lambda/12`$ for all large $`n`$. The union for $`A`$ at width $`\lambda/(2n)`$ has measure at least $`\lambda/6-o(1)`$, since the excess at a smaller width can only decrease.

Whenever an interval of $`F`$ at width $`K/n`$ meets this smaller union, its entire concentric interval at width $`\lambda/n`$ lies within the union for $`A`$ at width $`\lambda/n`$. This follows from $`(K+\lambda)/(2n\min F)<\lambda/(4n\max A)`$ for large $`n`$. The original fast intervals with this property have total length at most $`E_\lambda(V)`$, because at any of their points there is already a slow hit. Even after enlarging them by $`K/\lambda`$ their total length is $`o(1)`$. Thus $`\Pr(X=0)\ge\lambda/6-o(1)`$, a contradiction. This proves Theorem 1.
