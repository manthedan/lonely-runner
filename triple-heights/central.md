# The raw surplus and the zero level of a relation

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ be a list of at most $`N`$ distinct positive integers, with $`C`$ fixed. Assume $`p_N(V)\to0`$ and $`E(V)\le N^{3-\kappa}`$ for fixed $`0<\kappa<1`$. Denote by $`h=\lambda`$ the least sup norm of a nonzero integer relation on a speed triple, allowing zero coefficients in the minimization. Set

```math
B=\max(x,y,z),\quad G=\gcd(x,y,z),\quad D=B/G,\quad H(x,y)=\max(x,y)/\gcd(x,y).
```

**Proposition.** There are absolute constants $`c_0>0,L\ge1`$ and $`K=N^{o(1)}`$ such that ordered triples of distinct speeds with a chosen shortest relation $`\mathbf a=(a,b,c)`$ can be given positive weights $`w`$ satisfying

```math
\sum w\ge c_0 N^2,\qquad w\le1/h,\qquad
N^{\kappa/2-o(1)}\le h\le L N,\qquad D>N^{1+10^{-6}}.
```

Each of the three pair heights $`H`$ is at least $`N^{1+\kappa-o(1)}`$ and satisfies $`D/H=N^{o(1)}`$. The height $`h`$ is minimal even allowing zero coefficients. All three coefficients of the chosen relation are nonzero. The first and second pair and the first and third pair have load at most one each. The remaining pair has load at most $`K`$.

Distinguish **central** triples, whose weight is supported on simultaneous hits at three different centers with numerators $`\mathbf n`$ satisfying $`\mathbf a\cdot\mathbf n=0`$. Every triple outside this class has

```math
h>N/4,\qquad D\le N^2\log N.
```

For central triples the following holds at every fixed pair $`x,y`$ and any $`S\subseteq\mathbb N`$. Put $`R=H(x,y)/N`$ and $`p=|c|G/\gcd(x,y)`$. Then

```math
\sum_{z:\,\text{central},\,p\in S}w(x,y,z)\ \le\
  \frac{1}{2R}\#\{1\le d\le 2R:\text{some }s\in S\text{ divides }d\}. \tag{1}
```

The same holds at the first and third pair, and with an extra factor $`K`$ at the second and third. We will also use a version of (1) restricted to individual hits.

## 1. A slice estimate

Take any speed triple and a primitive relation $`\mathbf a`$ with $`\|\mathbf a\|_\infty\le L N`$. We first bound the probability of three raw hits with $`\mathbf a\cdot\mathbf n\ne0`$. This integer is independent of the common lift of time and centers to the line. We claim the upper bound

```math
\frac8{N^3}+O_L\left(\frac1{ND}\right). \tag{2}
```

Here is the normalization in detail. Set $`\mathbf v=(x,y,z)`$, $`\mathbf b=\mathbf v/G`$, $`\mathbf u=\mathbf v/B`$ and $`T=D/N`$. For each class of numerators up to addition of $`\mathbf b`$, use the integer determinant vector $`A=\mathbf b\times\mathbf n\in\mathbf b^\perp`$. Distinct classes give distinct $`A`$ by primitivity. Each such class splits into $`G`$ classes up to addition of $`\mathbf v`$. Integrate the common interval on the real line for each of these latter classes. The combined contribution of the $`G`$ lifts of the class modulo $`\mathbf b`$ is

```math
\frac{1}{N^2 T}\,\mathcal K(A/T),\qquad
\mathcal K(\alpha)=\int_{\mathbb R}
\mathbf1_{[-1,1]^3}\left(\frac{\mathbf u\times\alpha}{|\mathbf u|^2}
  +s\mathbf u\right)\,ds.
```

Indeed the orthogonal projection of $`N(t\mathbf v-\mathbf n)`$ to $`\mathbf b^\perp`$ is the indicated cross product for $`\alpha=A/T`$, and $`ds/dt=NB`$. Here $`|\cdot|`$ denotes Euclidean norm. The factor is $`G/(NB)=1/(N^2T)`$.

On the plane put

```math
\mathcal L(A)=\frac{\mathbf a\cdot(A\times\mathbf b)}{|\mathbf b|^2}.
```

This equals $`\mathbf a\cdot\mathbf n`$ for the determinant vectors. Its gradient has norm $`|\mathbf a|/|\mathbf b|`$. On each line $`\mathcal L(A)=j`$ the determinant vectors lie in a translate of $`\mathbb Z\mathbf a`$, by primitivity of $`\mathbf a`$. The sum of $`\mathcal K(A/T)`$ there is at most

```math
F(j)+4,\qquad
F(r)=\frac1{|\mathbf a|}\int_{\mathcal L(A)=r}\mathcal K(A/T)\,d\ell(A).
```

In fact the restriction of $`\mathcal K`$ to any line in $`\mathbf b^\perp`$ is bounded by two since $`\max u_i=1`$, is compactly supported, and is unimodal. The last assertion follows by taking convex combinations of the intervals of allowed $`s`$. Thus total variation is at most four, bounding the error of the equally spaced sum by comparison on each mesh interval. Only $`|j|\le3L`$ can contribute, by the three hit widths.

The function $`F`$ is even and nonincreasing on $`[0,\infty)`$. Under the linear map

```math
(A,s)\longmapsto \xi=\frac{\mathbf u\times A}{T|\mathbf u|^2}+s\mathbf u
```

one has $`\mathbf a\cdot\xi=-N\mathcal L(A)`$. Thus $`F(r)`$ is a positive constant times the area of the section of the cube by $`\mathbf a\cdot\xi=-Nr`$. These areas are even and nonincreasing by convexity and the planar Brunn–Minkowski inequality applied to opposite sections. The displayed linear map has volume Jacobian $`1/(T^2|\mathbf u|)`$. Therefore slicing the plane and then integrating the cube gives

```math
\int F(r)\,dr=\frac1{|\mathbf b|}\int_{\mathbf b^\perp}\mathcal K(A/T)\,dA
  =\frac{8T^2|\mathbf u|}{|\mathbf b|}=\frac{8T}{N}.
```

The sum of $`F(j)`$ over nonzero integers is at most this integral. Including the $`O_L(1)`$ mesh errors and dividing by $`N^2 T`$ proves (2). No assertion about equidistribution of the marked hits is needed in (2).

## 2. The capped mixed term

Use the original [two-displacement inequality](../short-relations/moments.md#4-two-displacements) with $`X`$ retained hits, $`Y`$ discarded hits and $`W=2|V|/N`$. The raw hits are $`|vt-n_v|\le1/N`$, with centers $`n_v/v`$ modulo one. At each center retain the interval of its least speed in the list and discard the others. The pair-height assumption in that inequality follows from the following stronger estimate. Fix $`0<\xi<\kappa`$. There are at most $`N^{2-\xi/4+o(1)}`$ ordered pairs of height $`\le N^{1+\kappa-\xi}`$. Indeed, for each first label and possible gcd $`g`$ the admissible second labels after division by $`g`$ lie in $`[1,N^{1+\kappa-\xi}]`$. Cauchy on their sums bounds their number by $`(2N^{1+\kappa-\xi}E(V))^{1/4}=O(N^{1-\xi/4})`$, and there are at most $`N^{o(1)}`$ possible divisors $`g`$ per first label.

Score ordered triples of hits at three different centers as in the [raw extraction](../short-relations/README.md#3-restoring-the-discarded-hits). Three retained hits score $`\min(1,8/(X-2))`$. One discarded and two retained score $`\min(1,2/(X-2))`$. All others score zero. Each positive score requires $`X\ge3`$, since the least speed at the discarded center also hits. The sum of the expected scores is at least $`W^3+1/80-o(1)`$.

Choose an integer $`K=N^{o(1)}`$ with $`\max_{v\in V}\tau(v)=o(K)`$. Delete mixed scores at which the discarded hit has $`\gcd(n_v,v)>K`$. The loss is $`o(1)`$. In fact one discarded and one retained label in fixed roles have pointwise total score at most two over completions. If $`d\mid v`$ and $`d\mid n_v`$ the discarded center can be tested at speed $`v/d`$ with hit radius $`1/(dN)`$. At the other speed keep radius $`1/N`$. The probability of these two hits at distinct centers is at most $`4/(dN^2)`$, by the [nonzero-displacement bound](../short-relations/moments.md#1-two-nearby-times), whose overlap-integral proof applies verbatim to unequal radii. Summing over $`d\mid v`$ larger than $`K`$ and over pairs and placements proves the loss estimate.

At a center with reduced fraction $`a/b`$, every speed $`v`$ there has $`v=jb`$ with $`j=\gcd(n_v,v)`$. Hence at most $`K`$ discarded labels per center can still score. For any two given retained hits the total mixed score over choices of a third, discarded hit is thus at most

```math
K(X-2)\min(1,2/(X-2))\le2K,
```

with zero when $`X\le2`$. In particular all three pair loads are $`O(K/N^2)`$ by the displacement bound. Consequently all scores through the exceptional pairs above together cost $`o(1)`$. Denote by $`S`$ the score after the mixed truncation, before the removal of exceptional pairs.

## 3. Subtracting the baseline once

Take first a fixed $`\beta>0`$. Use the following three bounds **before** moving any labels. At each step charge at most $`8/N^3`$ times the number of ordered triples removed at that step, plus an aggregate error $`o(1)`$.

1. Partition the three speeds into dyadic intervals. Remove the products on which the largest lower endpoint is at least $`N^\beta`$ times the second largest upper endpoint. Use [A single faster speed](fast.md).
2. Among the remaining products remove every triple with $`D\le N^{1+10^{-6}}`$. Use [the small-height calculation](low.md) and $`S`$ bounded by the raw indicator on three different centers. The contribution when some speed is at most $`NG`$ costs $`o(1)`$ by the pair bound there.
3. On the remaining products with the exact lower cutoff on $`D`$, remove triples for which any pair gcd divided by $`G`$ is at least $`N^\beta`$. Use [Different pair gcds](gcd.md).

These removals are disjoint as sets of ordered triples. Take $`\beta\to0`$ sufficiently slowly by diagonalization. On the survivors the largest speed is at most $`4N^\beta`$ times the second largest, and every pair gcd divided by $`G`$ is at most $`N^\beta`$. Consequently for every pair

```math
1\le D/H\le 4N^{2\beta}.
```

Remove also all exceptional pairs of §2 at cost $`o(1)`$, taking $`\xi\to0`$ sufficiently slowly.

For every triple choose a shortest relation consistently under permutation, for instance by sorting the speeds before resolving ties. Such a relation is primitive. It has no zero entry whenever $`h\le L N`$ after the pair deletion, since a relation on a pair requires height at least its pair height. For $`h>L N`$ discard the entire score, using $`L`$ from [the Fourier bound (3)](../short-relations/README.md#2-the-contribution-of-a-triple). This costs at most $`(8+1/320)/N^3`$ per such ordered triple. For $`h\le L N`$ and $`D>N^2\log N`$ discard only the score on nonzero levels $`\mathbf a\cdot\mathbf n\ne0`$. This costs at most $`8/N^3+O_L(N^{-3}/\log N)`$ per such ordered triple by (2). All the charges at the independent baseline of $`8/N^3`$ together cost at most $`8|V|^3/N^3=W^3`$. The extra $`1/(320 N^3)`$ is charged at most $`N^3`$ times, so the remaining expected score is at least $`3/320-o(1)`$.

Designate as central the triples with $`D>N^2\log N`$ or $`h\le N/4`$. In the latter case $`|\mathbf a\cdot\mathbf n|\le3/4`$ at all hits, hence the level is always zero.

Move the discarded label in each remaining mixed score to the first position, keeping the order of the other two. This leaves the total unchanged. On any fixed pair including the first position the pointwise score over completions is at most $`8+3\cdot2=14`$. On the other pair it is at most $`8+3\cdot2K\le14K`$. In either case both labels must hit at distinct centers. Give each ordered triple weight $`N^2/C_0`$ times its expected score after these steps, for a sufficiently large absolute $`C_0`$. From the [individual triple estimates (2)–(3)](../short-relations/README.md#2-the-contribution-of-a-triple), a large enough $`C_0`$ gives $`w\le 1/h`$, since reordering costs at most a factor four. Apply [the squared ratio estimate and its consequences](../energy-exponent/ratios.md#4-consequences-for-an-almost-cover-of-low-energy). In particular the total weight with $`h\le N^{\kappa/2-\xi}`$ is $`O(N^{-\xi+o(1)}N^2)`$ for every fixed $`\xi>0`$, by Cauchy on the $`O(N^{\kappa-2\xi})`$ possible ratios $`a/b`$ when $`0<\xi<\kappa/2`$. Delete these with $`\xi\to0`$ sufficiently slowly, at a cost $`o(N^2)`$.

For (1), at a zero-level hit one has

```math
(\mathbf v/G)\times\mathbf n=k\mathbf a,\qquad
d=\frac{|x n_y-y n_x|}{\gcd(x,y)}=|k|\frac{|c|G}{\gcd(x,y)},
  \qquad 1\le d\le2R.
```

Here $`k`$ is a nonzero integer, and $`\gcd(x,y)/G\mid c`$ by coprimality with $`z/G`$. Each fixed $`d`$ costs at most $`4/(RN^2)`$ in pair probability by the two possible signs and the $`\gcd(x,y)`$ lifts for each, each lift costing at most $`2/(N\max(x,y))`$. Taking $`C_0\ge112`$ and using the pointwise pair caps proves (1) and its variants. The same cap calculation with the bound $`4/N^2`$ gives the ordinary pair loads. In particular, for **any** restriction on the remaining individual central hits, the weight there at this pair is at most $`1/(2R)`$ times the number of possible positive $`d`$, again with $`K`$ for the last pair. Every such hit also satisfies

```math
1\le |k|\le 2D/(Nh)
```

by taking the cross product with $`\mathbf n-t\mathbf v`$.

Finally one can enforce three disjoint color classes, one for each position, keeping at least $`1/27`$ of the weight by independent uniform coloring. This completes the proof.
