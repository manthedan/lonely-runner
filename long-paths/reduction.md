# From almost coverage to paths

[Main results and proof index](README.md)

Use the notation

```math
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)},\qquad
D=\frac{\max(x,y,z)}{\gcd(x,y,z)},\qquad
h=\max(|a|,|b|,|c|)
```

for pair height, triple height and relation height respectively. Write $`\beta=2.71397957871768\ldots`$ for the exact exponent in [Compatible branches, Theorem 1](../branches/README.md#1-a-bound-for-weighted-triples).

Suppose a sequence of lists of at most $`N`$ distinct speeds in $`[1,N^C]`$ for fixed $`C`$ almost covers at radius $`1/N`$. Suppose also for a sequence $`\eta_N\downarrow0`$ that

```math
\#\{(x,y)\in V^2:H(x,y)\le N^{\beta-\eta_N}\}=o(N^2).
\tag{1}
```

We prove that these hypotheses are incompatible with

```math
E(V)\le N^3\exp(-(\log N)^{1-\eta_N}), \tag{2}
```

where $`E`$ counts ordered solutions of $`x+y=z+w`$. The use of the same $`\eta_N`$ is harmless by increasing it if necessary. In particular the energy saving in (2) can be smaller than any power of $`N`$.

## 1. A score with small pair loads

Use the [capped raw surplus](../short-relations/README.md#3-restoring-the-discarded-hits). We explain the input and the additional truncation. At a center covered by several speeds keep just the interval from the least speed. It contains the others. Let $`X`$ be the count of retained hits at a uniform time, and $`W=2|V|/N`$. Score ordered triples of distinct raw hits at three different centers by

* $`\min(1,8/(X-2))`$ for three retained hits,
* $`\min(1,2/(X-2))`$ for one discarded and two retained hits,
* zero otherwise.

Both positive cases require $`X\ge3`$. The hypothesis on pair heights in the cited result holds by (1). Hence the sum of the integrated scores is at least

```math
W^3+1/80-o(1). \tag{3}
```

Retain the original ordering of the scores in this proof.

In a mixed score suppress the contribution if its discarded hit at numerator $`n`$ and speed $`v`$ has $`\gcd(n,v)>K`$, for

```math
K=\left\lceil
\exp((\log\log N)^3)\right\rceil.
```

We have uniformly for $`v\le N^C`$

```math
\sum_{d\mid v,\ d>K}1/d=o(1). \tag{4}
```

Indeed put $`\sigma=1/\log\log N`$. The sum is at most

```math
K^{-\sigma}\prod_{p\mid v}(1-p^{-1+\sigma})^{-1}.
```

Up to $`(\log N)^2`$ the logarithm of the product is $`O(\log\log N)`$ by $`p^\sigma\le e^2`$ and the harmonic sum over all integers there. The larger primes contribute $`O_C(1)`$ since there are $`O_C(\log N)`$ prime divisors. This proves (4).

At a fixed discarded hit and a retained one in fixed positions the pointwise sum of the mixed scores over completions is at most two. For a prescribed $`d\mid v`$ with $`d\mid n`$, the two hits at different centers have probability at most $`4/(dN^2)`$, by the [nonzero displacement bound](../short-relations/moments.md#1-two-nearby-times) applied to speed $`v/d`$ with radius $`1/(dN)`$ in phase and the other speed with its original radius. Consequently (4) bounds the loss in (3) by $`o(1)`$.

At a fixed pair of retained hits the sum of scores over completions is at most $`8+2K`$. Indeed at each other active center at most $`K`$ speeds there have numerator gcd at most $`K`$, by reducing the center fraction. Including the different possibilities for which of the pair is discarded costs only another absolute factor. It follows that every ordered pair at any two positions carries integrated score $`O(K/N^2)`$.

We can use (1) with no rate. For three retained hits remove the score if the first pair lies in (1). For a mixed score use the pair of the discarded hit and the first of the two retained ones. In each case the chosen pair alone has a pointwise completion bound independent of $`K`$, namely at most eight or two. The probability of two hits at different centers is at most $`4/N^2`$. Thus the removal costs $`o(1)`$. In particular every surviving score has $`D>N^{\beta-\eta_N}`$ because the triple height dominates each pair height.

## 2. The central score

As in [the central extraction](../triple-heights/central.md#3-subtracting-the-baseline-once), first remove the products of three dyadic speed bands on which the largest lower endpoint exceeds the second largest upper endpoint by a factor at least $`N^\epsilon`$. On the remaining products remove triples where any pair gcd divided by $`G=\gcd(x,y,z)`$ is at least $`N^\epsilon`$. For fixed $`\epsilon>0`$ the estimates for [one faster speed](../triple-heights/fast.md) and [different pair gcds](../triple-heights/gcd.md) charge at most $`8/N^3`$ per ordered triple in these two disjoint classes, plus $`o(1)`$ total. These estimates need only polynomial height and $`K=N^{o(1)}`$. Use the full scores after the $`K`$ truncation in these upper bounds. The preceding pair deletions only decrease them. We need no small triple height step. Take $`\epsilon\to0`$ sufficiently slowly by diagonalization. Among the surviving triples we have, uniformly,

```math
u_x=\gcd(y,z)/G=N^{o(1)},\qquad
  \frac{D}{H(y,z)}=N^{o(1)} \tag{5}
```

and likewise at the other pairs. Indeed the two largest speeds are within a subpower and $`D/H(y,z)=u_x\max(x,y,z)/\max(y,z)`$.

Take a shortest nonzero integer relation for each remaining ordered triple, in the sup norm. If $`h>L N`$ with the fixed $`L`$ of [the single-triple Fourier estimate](../short-relations/README.md#2-the-contribution-of-a-triple), charge all its score at most $`(8+1/320)/N^3`$. For $`h\le LN`$ the coefficients are all nonzero because each pair height exceeds $`LN`$ by (5). The relation is primitive. For its hits with integer numerators $`\mathbf n`$ such that $`(a,b,c)\cdot\mathbf n\ne0`$, the [slice estimate](../triple-heights/central.md#1-a-slice-estimate) gives a charge of $`8/N^3+O_L(1/(ND))`$, whose second term sums to $`o(1)`$ since $`D\ge N^{\beta-o(1)}`$ and $`\beta>2`$.

All charges of $`8/N^3`$ refer to disjoint ordered triples and cost at most $`W^3`$. The extra $`1/(320 N^3)`$ costs at most $`1/320`$. By (3) the remaining scores therefore have integral sum at least $`3/320-o(1)`$. They all lie on the central level $`(a,b,c)\cdot\mathbf n=0`$ with $`h\le L N`$.

## 3. Weights and displacements

At each central hit, writing $`\mathbf v=(x,y,z)`$, the integer vector $`(\mathbf v/G)\times\mathbf n`$ is a nonzero multiple $`k(a,b,c)`$ since the centers are distinct. In particular

```math
1\le |k|\le \frac{2D}{Nh},\qquad
d_{xy}=\frac{|x n_y-y n_x|}{\gcd(x,y)}
  =|k|\,\frac{|c|}{u_z},\qquad
1\le d_{xy}\le 2R_{xy},\quad R_{xy}=H(x,y)/N. \tag{6}
```

For a fixed pair $`x,y`$ each positive displacement costs at most $`4/(N^2 R_{xy})`$ in pair probability, since there are two signs and $`\gcd(x,y)`$ lifts for each, each costing at most $`2/(N\max(x,y))`$. See also [the individual-hit estimate](../triple-heights/central.md#3-subtracting-the-baseline-once). Multiplied by the pointwise completion cap $`O(K)`$ from §1, this bounds the contribution from all completions, even with further restrictions. Delete hits with $`d_{xy}<R_{xy}/K^2`$ at any of the three pairs. The total loss is $`O(1/K)`$.

Multiply the remaining scores by $`N^2/C_0`$ for a sufficiently large fixed absolute $`C_0`$ and integrate per ordered triple to obtain weights $`w`$. Then

```math
\begin{aligned}
  &\sum w\gg N^2,\qquad w\le1/h,\qquad h\le L N,\\
  &\sum_{z:\ d\mid (c/u_z)} w(x,y,z)\ll K/d
    \qquad(d\ge1).
\end{aligned}\tag{7}
```

The weight upper bound follows from [the estimates for a single triple](../short-relations/README.md#2-the-contribution-of-a-triple) for $`h\le LN`$. The opposite divisor bound follows from (6) as $`d`$ must divide the positive displacement, leaving at most $`2R_{xy}/d`$ possibilities. Both other pair positions obey the analogous bound. Also, from the lower cutoff just imposed and the bound on $`k`$ in (6), we have

```math
|c|\ge \frac{h\max(x,y)}{2K^2\max(x,y,z)}
  =h N^{-o(1)}. \tag{8}
```

The other two coefficients obey the same estimate. Up to this point we have used no bound on additive energy.

## 4. Removing fixed positive powers of $`N`$

We claim that for every fixed $`\lambda>0`$ the weight with $`h\ge N^\lambda`$ is $`o(N^2)`$. Suppose this weight is $`\gg N^2`$ on a subsequence. Split scores according to the four patterns of retention, keeping one with weight $`\gg N^2`$. We may permute the three positions once so that the first two include the discarded hit in the mixed case. Now at that pair the individual displacement bound on the weight is $`O(1/R_{xy})`$ with an **absolute** constant, by the sharper completion bounds in §1. There is still just one selected relation per ordered triple.

By (5) and (7),

```math
\sum_{z:\ d\mid c} w(x,y,z)
  \ll \frac{K}{d}\sum_{u\le N^{o(1)}}\gcd(d,u)
  \le N^{o(1)}/d,
```

since for specified $`u_z=u`$ divisibility by $`d`$ forces $`d/\gcd(d,u)\mid c/u`$. Use the same argument at both other pairs. Thus (5), (8) and (7) give all hypotheses of [Compatible branches, Theorem 1](../branches/README.md#1-a-bound-for-weighted-triples). It excludes weight $`N^{2-o(1)}`$ at limiting triple exponents above $`\beta`$, and at limiting exponent $`\beta`$ requires $`\log_N h\to1`$.

Consequently all but $`o(N^2)`$ weight in this pattern can be restricted to

```math
D=N^{\beta+o(1)},\qquad h=N^{1+o(1)} \tag{9}
```

uniformly. In detail, if a fixed-margin violation had positive limiting weight after normalization by $`N^2`$, choose dyadic bands for $`D,h`$ supporting weight $`N^{2-o(1)}`$ and take subsequential exponent limits. The lower bound $`D\ge N^{\beta-o(1)}`$ and the preceding conclusions give a contradiction. Now let the margins decrease slowly.

On (9) we have

```math
R_{xy}=N^{\beta-1+o(1)},\qquad
|c|/u_z=N^{1+o(1)},\qquad |k|=N^{\beta-2+o(1)}
```

by (5), (6), (8) and the lower displacement cutoff. In particular $`d_{xy}`$ has a divisor with exponent tending to one and complementary divisor at least $`N^{1/2}`$. By the [short exponent interval estimate](../triple-heights/divisors.md) this leaves only $`o(R_{xy})`$ possible displacements, uniformly in the fixed pair. Its upper range is $`2R_{xy}`$ of fixed positive polynomial exponent, as required there. Thus the individual displacement bound on the first pair gives $`o(1)`$ weight per pair, a contradiction. This proves the claim.

## 5. The subpolynomial range

By the claim there is weight $`\gg N^2`$ with $`h\le N^{o(1)}`$ by taking a slowly decreasing positive upper exponent. For fixed nonzero coefficients $`a,b,c`$, at most $`\sqrt{N E(V)}`$ triples solve $`ax+by+cz=0`$. Indeed the second moment of the representation count for $`ax+by`$ is at most $`E(V)`$ by Cauchy–Schwarz on the two scaled difference counts. The $`-cz`$ are distinct, so a second Cauchy–Schwarz suffices. There are $`O(j^2)`$ coefficient triples of exact height $`j`$. Thus for $`L_0\ge1`$,

```math
\sum_{h\le L_0}w\ll L_0^2\sqrt{N E(V)}.
```

By (2) the choice $`L_0=\exp((\log N)^{1-\eta_N}/8)`$ costs $`o(N^2)`$. Some dyadic band $`H/2<h\le H`$ above this deletion therefore carries weight $`\gg N^2/\log N`$. It satisfies

```math
\log H=(\log N)^{1-o(1)},\qquad
\log H=o(\log N).
```

If there is no room for this band, the two deletions already contradict (7). Otherwise both $`K`$ and $`\log N`$ equal $`H^{o(1)}`$ and the total weight is at least $`N^2H^{-o(1)}`$. By (5) every pair height exceeds $`N^{2+1/2}`$ for large $`N`$. The divisor bound in (7) is exactly the normalized one required by the [path lemma](paths.md). This is the final contradiction.
