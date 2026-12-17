# Three full basis stocks at cofactor two

[Results and proof index](README.md)

**Theorem.** For every sufficiently large prime $`p`$, a tuple of length $`4p-2`$ over $`\mathbb F_p^3\oplus C_2`$ has a nonempty zero sum if its projection contains $`p-1`$ copies of each member of some basis. The marks in $`C_2`$ are arbitrary.

A stock is the set of $`p-1`$ positions chosen for a basis vector. Its copies agree in projection. The proof imposes no extra condition on the remaining $`p+1`$ positions.

**Proof outline.** Assume counterexamples along primes $`p\to\infty`$. In §1 we use the stocks to correct subsets of the remaining positions, and encode their correction lengths by weights $`t_i`$ and a unit $`\beta`$ modulo $`2p`$. [Section 2](#2-an-obstruction-to-a-repeated-column) gives a contradiction whenever almost all of those remaining positions have the same specified column and all exceptional subsets have small errors. There are two ways to reach that obstruction.

- [Section 3](#3-no-bounded-rational-relation) handles multipliers for which no fixed positive multiple stays bounded modulo $`2p`$. Small subsets then realize all limiting phases.
- [Sections 4–8](#4-a-bounded-rational-relation) handle a fixed relation $`h\beta=2pa+c`$. Concentration near a rational grid replaces the free choice of phases. Comparing the jumps of fractional parts rules out most relations directly and reduces the last one to §2.

All subsequences below are taken as needed. An error described as uniform over subsets tends to zero after the stated normalization even if the subset varies with $`p`$.

## 1. From correction lengths to cyclic weights

Write $`[x]_n\in[0,n-1]`$ for the least nonnegative residue of an integer, $`[x]^+_n\in[1,n]`$ for its positive representative, and $`\|x\|_n`$ for its distance to $`n\mathbb Z`$. The two [classical Davenport formulas](https://arxiv.org/pdf/2611.20197#page=1) we need are

```math
D(\mathbb F_p^3)=3p-2,\qquad D(C_p\oplus C_{2p})=3p-1.
```

Every nonempty projected zero has mark one, so no two are disjoint. Its length is in $`[p+1,3p-2]`$. Indeed a shorter zero leaves at least $`3p-2`$ positions for a second zero. A longer one contains a nonempty proper projected zero among any $`3p-2`$ of its positions, leaving a disjoint projected zero in the remainder of the original zero.

Use the chosen basis as coordinates and let $`B`$ be the $`p+1`$ remaining positions. For each subset of $`B`$ there are unique correction counts in $`[0,p-1]`$ from the stocks that give projection sum zero.

### Every stock has mark one throughout

Suppose a stock has both marks. A correction count strictly between zero and $`p-1`$ would allow two choices of opposite mark, by exchanging positions. Thus every subset sum of $`B`$ on that coordinate lies in $`\{0,1\}`$. Since $`p`$ is odd, at most one entry is nonzero, and that entry must be one. If there is none, delete this stock. If there is one, replace that position and the entire stock by their sum. In either case we obtain $`3p-1`$ terms in the subgroup with the coordinate zero, isomorphic to $`C_p\oplus C_{2p}`$. A zero sum there expands to a nonempty zero sum in the original tuple.

A homogeneous stock of mark zero is impossible as well. Project away its order-$`p`$ coordinate, find a zero sum among the $`3p-1`$ other positions by the rank-two formula, and use the stock to correct the deleted coordinate without changing the mark. This proves the assertion.

### The cyclic model

Let $`g_{ij}\in[1,p]`$ be the positive representative of projected coordinate $`j`$ of $`i\in B`$, and write $`g_j(T)=\sum_{i\in T}g_{ij}`$. For nonempty $`T\subseteq B`$, the corrected length is $`3p-b(T)`$, where

```math
b(T)=\sum_{j=1}^3[g_j(T)]^+_p-|T|,\qquad 2\le b(T)\le2p-1.
```

Its corrected mark is odd. The parity of the corrected length therefore differs by one from the parity of the number of even marks in $`T`$. Thus $`b(T)`$ has the parity of that number. It is additive modulo two on disjoint sets, and the definition makes it additive modulo $`p`$ as well. Consequently

```math
b(T)\equiv\sum_{i\in T} b(\{i\})\pmod{2p}.
```

This cyclic tuple of length $`p+1`$ is zero-sum-free and its nonempty subset sums also avoid one. By [Savchev and Chen, Theorem 8](https://arxiv.org/pdf/math/0602568#page=7), a zero-sum-free tuple of length strictly above half the cyclic order can be scaled by a unit so its positive representatives have sum below the order. Apply this with order $`2p`$. Let $`\beta\in[1,2p-1]`$ represent the inverse of the scaling unit and $`t_i`$ the resulting positive weights. Write $`t(T)=\sum_{i\in T}t_i`$ and $`S=t(B)<2p`$. We have the exact identity

```math
\sum_{j=1}^3[g_j(T)]^+_p=|T|+[\beta t(T)]_{2p},
  \qquad 2\le[\beta t(T)]_{2p}\le2p-1
  \quad(\varnothing\ne T\subseteq B). \tag{1}
```

The weights realize every integer from zero to $`S`$. In nondecreasing order, a first gap after $`k`$ terms of total $`s`$ requires all remaining weights to be at least $`s+2`$. Since $`s\ge k`$, this gives

```math
S\ge s+(p+1-k)(s+2)\ge 2p+2+k(p-k)
  \quad(0\le k\le p),
```

a contradiction. Put $`d=[-\beta^{-1}]_{2p}`$. It is odd. Avoidance of one gives $`2p-d>S`$, hence $`d\le p-2`$. Counting the weights relative to two yields

```math
L:=\#\{i:t_i=1\}\ \ge\ d+3+\sum_{t_i\ge3}(t_i-2). \tag{2}
```

Indeed $`S=2p+2-L+\sum_{t_i\ge3}(t_i-2)`$. The [finite search](check_full.py) checks the conditions on $`b(T)`$ prior to scaling for $`p=3,5,7`$.

## 2. An obstruction to a repeated column

We isolate the common end of the two arguments. Write $`b=[\beta]_p`$ for a scalar, distinct from the subset function $`b(T)`$. Suppose, after permuting coordinates, that $`m=p+1-K`$ positions have the column

```math
(t_i,g_{i1},g_{i2},g_{i3})=(2,b,b,1),\qquad K=o(p).
```

Call the other $`K`$ positions exceptional. For every exceptional subset $`J`$ suppose that the following distances are uniformly $`o(p)`$, where distances to $`p\mathbb Z`$ allow half-integers.

```math
\left\|g_a(J)-\frac{\beta t(J)}2\right\|_p=o(p)\quad(a=1,2),
  \qquad \|g_3(J)\|_p=o(p). \tag{3}
```

**Claim.** These assumptions are impossible if $`d\to\infty`$ or if $`d\ge3`$ is fixed.

For each exceptional singleton take the signed representative closest to zero for each expression inside the norms in (3). Sum these representatives over $`J`$ to obtain $`D_1(J),D_2(J),C(J)`$, respectively. All three sums are $`o(p)`$ as ordinary real numbers, uniformly in $`J`$. Indeed every prefix sum has distance $`o(p)`$ from $`p\mathbb Z`$ by (3), and a step of size $`o(p)`$ cannot move between the disjoint intervals about successive multiples of $`p`$. Here $`C(J)`$ is integral, while the $`D_a(J)`$ can be half-integral.

### Comparing reductions modulo the prime

Adjoin $`0\le k\le m`$ common columns to $`J`$ and put

```math
x=\tfrac12[\beta(2k+t(J))]_{2p}.
```

For a nonempty selection, (1) gives $`1\le x\le p-1/2`$. Its three positive representatives are obtained by reducing the integers

```math
x+D_1(J),\qquad x+D_2(J),\qquad k+C(J)
```

into $`[1,p]`$ modulo $`p`$. By (1) their reduced sum is $`2x+k+|J|`$. Hence $`D_1(J)+D_2(J)+C(J)\equiv |J|\pmod{p\mathbb Z}`$, and the uniform bounds give the ordinary equality

```math
D_1(J)+D_2(J)+C(J)=|J|.
```

Thus the three changes in reduction sum to zero. The first two integers cannot require changes in opposite directions since they differ by $`o(p)`$. This gives three alternatives.

- If $`k+C(J)\le0`$, one of the first two exceeds $`p`$, so $`x`$ is within $`o(p)`$ of $`p`$.
- If $`k+C(J)>p`$, one of the first two is nonpositive, so $`x`$ is within $`o(p)`$ of zero.
- If $`1\le k+C(J)\le p`$, the first two integers already lie in $`[1,p]`$.

As $`k`$ increases by one, $`x`$ advances by $`b`$ modulo $`p`$. Since $`db\equiv-1\pmod p`$ and $`d>1`$, we have $`\|b\|_p\ge(p-1)/d`$. Indeed $`d`$ times a signed representative cannot equal $`-1`$ over the integers. In any interval of width $`w_p=o(p)`$ at one endpoint, consecutive $`x`$ values in a run have the same signed step. Thus the run has at most $`1+w_pd/(p-1)`$ members. Use a common width for all $`J`$ by the uniform error bound.

For nonempty $`J`$, the first two alternatives occupy initial and final runs of $`k`$, of lengths $`\max(0,1-C(J))`$ and $`\max(0,C(J)+1-K)`$ for large $`p`$. Here $`m=p+1-K`$ and $`C(J)=o(p)`$. The run bound is $`o(d)`$ when $`d\to\infty`$, and at most one point for fixed $`d`$. Including $`J=\varnothing`$ directly, we get

```math
\begin{cases}
  -o(d)\le C(J)\le K-1+o(d),& d\to\infty,\\
  0\le C(J)\le K,& d\ge3\text{ fixed}.
\end{cases} \tag{4}
```

### The weight-one positions

All $`L`$ weight-one positions are exceptional. By (2), $`d+3\le L\le K=o(p)`$. For a singleton write $`D_a,C`$ for its shifts. For $`t_i=1`$ take $`k=(d-1)/2`$, giving $`x=p-1/2`$ since $`d\beta\equiv-1\pmod{2p}`$. By (4), $`1\le k+C\le p`$ in both cases, so $`D_1,D_2\le1/2`$. At $`k=0`$ neither of the first two integers can then exceed $`p`$. Hence $`C\ge1`$.

If $`C=1`$, the two shifts belong to $`\mathbb Z+1/2`$ since $`\beta`$ is odd. They sum to zero and are $`1/2,-1/2`$ in some order. Three such singletons with the same positive coordinate are impossible. Test their union at $`k=(d-3)/2`$. Then $`x=p-1/2`$ and the third integer is $`k+3\in[1,p]`$, yet one of the first two equals $`p+1`$. This test is nonempty even at $`d=3`$. Thus at least $`L-4`$ weight-one positions have $`C\ge2`$.

### Finishing the claim

First suppose $`d\to\infty`$. For any exceptional singleton with $`t_i\le d/2`$, use $`k=(d-t_i)/2`$ if $`t_i`$ is odd and $`k=(2d-t_i)/2`$ if it is even. These are available counts since $`d=o(p)`$. In either case $`k\ge d/4`$, so $`k+C\in[1,p]`$ by (4). The corresponding $`x`$ values are $`p-1/2`$ and $`p-1`$. We obtain $`D_a\le1/2`$ for odd weights and $`D_a\le1`$ for even ones. At $`k=0`$, $`x`$ is at most $`p-1/2`$ or $`p-1`$ respectively by parity, so again $`C\ge1`$.

By (2), at most $`L/(d/2-2)=o(L)`$ positions have weight above $`d/2`$. Moreover, applying (4) to the subset of all negative singletons bounds their **total** contribution below by $`-o(d)`$. Summing over all exceptions gives $`C(J)\ge K+L-o(L)`$, contradicting (4).

Now let $`d\ge3`$ be fixed. By (4) all $`C`$ are nonnegative. If $`C=0`$ for a singleton, testing it at $`k=0`$ requires one of the first two integers to exceed $`p`$, hence $`x/p\to1`$. All exceptional weights are $`o(p)`$ uniformly since their sum is $`S-2m<2K`$. Write $`d\beta=2pA-1`$ with $`\gcd(A,d)=1`$. At $`k=0`$,

```math
\frac{x}{p}=\left\{\frac{At_i}{d}-\frac{t_i}{2pd}\right\},
```

where braces denote ordinary fractional part. The limit near one forces $`d\mid t_i`$, so $`t_i\ge3`$. By (2) there are at most $`L-d-3`$ zero values of $`C`$. On all exceptions together we get

```math
C(J)\ge K+(L-4)-(L-d-3)=K+d-1>K,
```

again contradicting (4). This proves the claim.

## 3. No bounded rational relation

First assume $`\|h\beta\|_{2p}\to\infty`$ for every fixed positive integer $`h`$. Then $`d\to\infty`$, since a bounded subsequence of $`d`$ would yield $`d\beta\equiv-1\pmod{2p}`$ with $`d`$ fixed.

### The phases of small subsets

In $`\mathbb T=\mathbb R/\mathbb Z`$ put

```math
z_j(T)=g_j(T)/p\bmod1,\qquad u(T)=\beta t(T)/(2p)\bmod1.
```

A small subset means a choice of $`o(p)`$ positions along the sequence. Some fixed positive weight $`t_0`$ occurs on at least $`\gamma p`$ positions for a fixed $`\gamma>0`$ after passing to a subsequence, since $`S<2p`$. With this weight one can prescribe any limiting phase $`u`$ using a small subset, even avoiding a fixed number of other small subsets.

Indeed, for counts $`1\le k\le M_p`$, the geometric sum bound at each fixed frequency $`h\ge1`$ is

```math
\left|\frac1{M_p}\sum_{k=1}^{M_p}
\exp\left(\frac{2\pi i h\beta t_0 k}{2p}\right)\right|
  \le \frac{p}{M_p\|h\beta t_0\|_{2p}}.
```

Choose $`M_p/p\to0`$ sufficiently slowly that the right side tends to zero for each fixed frequency, by a diagonal choice. The phases are equidistributed by the Fourier criterion, hence their covering radius $`\epsilon_p`$ on the circle tends to zero. The same argument works with any other fixed positive weight having linearly many copies.

**Phase comparison.** If $`T,T'`$ are small and the circle distance $`\delta_p`$ between their $`u`$ phases tends to zero, then $`z_j(T)-z_j(T')\to0`$ for every $`j`$. Choose a small nonempty set of the repeated weight disjoint from $`T\cup T'`$ so that adding it to $`T`$ moves the first phase within $`\epsilon_p`$ of $`2(\delta_p+\epsilon_p)`$. Both new phases then tend to zero from above. The sets $`T,T'`$ themselves may overlap. By (1) the positive representatives divided by $`p`$ on each union sum to $`o(1)`$, so all their phases tend to zero. Cancel the common added phases to get the comparison.

For $`1\le k\le M_p`$ take the first $`k`$ repeated positions and record their phase tuples $`(u,z_1,z_2,z_3)`$. Pass to a Hausdorff limit of these finite sets in the compact torus. Its projection on $`u`$ is the whole circle. The comparison makes each fiber a singleton. This compact graph therefore defines a continuous function of $`u`$. Every convergent phase tuple of small subsets belongs to the same graph, by comparison with repeated-position counts approximating its $`u`$ phase.

Use disjoint sets of the repeated weight to approximate any two phases. Their union is small, so the graph respects addition. Each coordinate is a continuous homomorphism of circles, hence multiplication by an integer. For instance, lifting to the line with value zero at zero gives a continuous additive function taking an integer value at one. Thus there are fixed integers $`k_j`$ such that

```math
z_j(T)=k_j u(T)+o(1)\quad\text{in }\mathbb T
```

on every small subset. For a fixed sufficiently small positive limiting $`u`$, the normalized positive representatives in (1) sum to $`2u+o(1)`$. A negative $`k_j`$ would contribute close to one. A zero $`k_j`$ must contribute a limit of zero since $`2u<1`$. The other limits are $`k_j u`$. Hence the $`k_j`$ are nonnegative with sum two.

### Integer discrepancies

Choose signed representatives

```math
H_{ij}\equiv 2g_{ij}-k_j\beta t_i\pmod{2p},\qquad |H_{ij}|\le p.
```

For each $`j`$ we have $`\sum_i|H_{ij}|=O(p)`$. The phase comparison bounds every singleton by $`o(p)`$ uniformly. If along some subsequence the total magnitude $`H`$ of entries of one sign had $`H/p\to\infty`$, order that sign by decreasing magnitude. The first $`\lceil(p+1)p/(2H)\rceil=o(p)`$ entries, or all entries of that sign if fewer, reach magnitude at least $`p/2`$ by averaging. Stop on first reaching $`p/2`$. The overshoot is $`o(p)`$, contradicting the phase formula for this small subset.

Consequently the integer types $`(t_i,H_{i1},H_{i2},H_{i3})`$ have a limiting distribution of total mass one on a subsequence, measuring counts divided by $`p`$. Indeed for any cutoff $`R`$ the proportion with any entry larger than $`R`$ in absolute value is $`O(1/R)`$, and we can take limits of every individual type frequency diagonally. The limiting weighted mass is at most two, by applying $`S<2p`$ to each finite truncation.

Fix a type $`(t,H_1,H_2,H_3)`$ with positive limiting mass $`\mu`$. For any sufficiently small fixed $`0<\theta<\mu`$, use $`\theta p+o(p)`$ copies. Varying the count by $`o(p)`$ prescribes any limiting phase $`u\in(0,1)`$ by the geometric sum argument with weight $`t`$. When $`k_j>0`$ the limiting normalized representative, off its finitely many discontinuities, is

```math
\{k_j u+H_j\theta/2\}.
```

When $`k_j=0`$ it is independent of $`u`$ and equals the positive fractional part of $`H_j\theta/2`$, taking value one at zero. Here we choose $`\theta`$ small enough to avoid any other integer argument. By (1) the three limits sum to $`\theta+2u`$. All interior jumps as $`u`$ increases would be downward, so none can occur. This excludes $`k_j=2`$. For $`k_j=1`$, absence of jumps requires $`H_j\theta/2`$ to be integral for all sufficiently small $`\theta`$, hence $`H_j=0`$.

After a permutation we have $`(k_1,k_2,k_3)=(1,1,0)`$. The remaining representative must equal $`\theta`$, forcing $`H_3=2`$. Thus every type of positive mass satisfies

```math
2g_{i1}\equiv2g_{i2}\equiv\beta t_i\pmod{2p},\qquad g_{i3}=1.
```

Since $`\beta`$ is odd, every such weight is even. Total limiting mass one and weighted mass at most two force all these weights to be two. This argument only uses the upper bound on finite truncations of the weighted mass.

We have obtained $`(2,b,b,1)`$ on $`p+1-o(p)`$ positions. Every subset of the other positions is small, so the phase formula with slopes $`(1,1,0)`$ gives (3) uniformly. Section 2 now gives a contradiction.

## 4. A bounded rational relation

In the complementary case a fixed positive multiple of $`\beta`$ stays bounded modulo $`2p`$ on a subsequence. Using $`1\le\beta<2p`$ and passing to a further subsequence, write

```math
h\beta=2pa+c,\qquad \gcd(a,h)=1,\qquad h\ge1,
```

with $`h,a,c`$ fixed. Any common divisor of $`a,h`$ also divides $`c`$, so we may reduce the relation. Here $`c\ne0`$ since $`\beta`$ is a unit, $`c\equiv h\pmod2`$, and $`cd\equiv-h\pmod{2p}`$.

- If $`c>0`$, then $`d\ge(2p-h)/c`$ and $`c\ge2`$ since $`d\le p-2`$.
- If $`c=-\kappa<0`$ and $`d\to\infty`$, then $`\kappa d\ge2p+h`$, so $`\kappa\ge3`$.
- If $`d`$ is bounded, pass to fixed $`d`$. Then $`d\beta=2pa'-1`$ with $`\gcd(a',d)=1`$ and fixed $`a'`$ on a subsequence. Comparing the two reduced limits of $`\beta/(2p)`$ gives $`h=d`$ and $`c=-1`$. In particular $`h`$ is odd.

### The case of denominator one with bounded inverse

If $`d=1`$, then $`\beta=2p-1`$. Each nonempty projected zero uses a nonempty subset $`T`$ of $`B`$ because the three stock vectors form a basis and each stock has fewer than $`p`$ positions. By (1) its length is $`p+t(T)`$. Assign integer label one to every stock position and $`1-t_i`$ to $`i\in B`$. The label sum $`\lambda(I)`$ on any nonempty projected zero is now $`p`$.

On the Boolean cube of all positions let $`y(I)`$ be the projected sum. Then

```math
\mathbf 1_{y(I)=0}\left(1-\binom{\lambda(I)}p\right)
```

is the empty-subset indicator over $`\mathbb F_p`$. The projection indicator has degree at most $`3(p-1)`$, using one factor $`1-y_j(I)^{p-1}`$ per coordinate. The binomial has Boolean degree at most $`p`$ even for negative labels. Indeed, for labels $`\lambda_i`$ and indicators $`X_i`$ it is the coefficient of $`z^p`$ in the formal series

```math
\prod_i\left(1+X_i\big((1+z)^{\lambda_i}-1\big)\right).
```

Each selected variable costs at least one power of $`z`$. The product of the two Boolean factors therefore has degree at most $`4p-3`$, below the $`4p-2`$ variables. Its alternating sum must vanish, contrary to its sole nonzero value at the empty set.

### A common rational grid

In every remaining case we claim that for a fixed $`M`$ divisible by $`h`$ we can write

```math
g_{ij}\equiv p\alpha_{ij}+\rho_{ij}\pmod{p\mathbb Z},
  \qquad
\alpha_{ij}\in[0,1)\cap M^{-1}\mathbb Z,\quad \rho_{ij}\in M^{-1}\mathbb Z,
```

where the right side is integral. Along a subsequence the frequencies of the types $`(t_i,(\alpha_{ij},\rho_{ij})_{j=1}^3)`$ divided by $`p`$ have limits of total mass one. There may be countably many positive-mass types. The important point is that **the grid denominator is independent of the weight cutoff**.

Fix a cutoff $`R`$. Restrict to $`t_i\le R`$ and split by weight into a bounded number of groups, each with at most $`\delta p`$ positions. Here $`\delta>0`$ may depend on $`R`$. For each group we will find a reference set $`U`$ outside it such that, for every subset $`V`$ of the group with $`h\mid |V|`$, all three phases $`z_j(U\cup V)=g_j(U\cup V)/p\bmod1`$ lie in $`[0,1-\eta]\bmod1`$, where $`\eta>0`$ is independent of $`R`$. Since weights in the group agree, $`h\mid t(V)`$.

**Positive $`c`$.** Take $`U=\varnothing`$. For nonempty $`V`$ the normalized sum of the positive representatives in (1) is at most $`\delta+cR\delta/h`$. Decrease $`\delta`$ so this is at most $`1/2`$. The empty set has zero phases.

**Negative $`c=-\kappa`$ with $`d\to\infty`$.** Fix $`0<\theta<2/\kappa`$ sufficiently close to $`2/\kappa`$ that

```math
B_0=\theta+(2-\kappa\theta)/h<1.
```

Take $`\delta<(2/\kappa-\theta)/2`$ and $`\kappa(\theta+R\delta)<2`$. By (2) and the bound on $`d`$ there are enough weight-one positions outside the group to take $`|U|=\theta p+O(1)`$ of them with $`a|U|\equiv1\pmod h`$. The phase $`u(U\cup V)`$ is represented by $`1/h-\kappa t(U\cup V)/(2ph)`$ in $`(0,1)`$, including when $`h=1`$. By (1) the normalized sum is at most $`B_0+\delta+o(1)`$. Decrease $`\delta`$ so this is eventually at most $`(1+B_0)/2`$.

**Fixed $`h=d\ge3`$, $`c=-1`$.** Reserve at most $`h`$ weight-one positions with $`a|U|\equiv1\pmod h`$ before splitting into groups, possible by (2). Choose $`R\delta<1`$. As in the preceding case the normalized sum is at most $`2/h+\delta+o(1)`$. For any fixed arc length strictly between $`2/h`$ and one, $`\delta`$ can be made small enough to obtain this bound.

### Concentration and residuals

For any one coordinate and group, the sums on $`V`$ alone therefore lie in a translate of a closed arc of length $`1-\eta`$. The translate may depend on the group and prime. Choose $`M`$ divisible by all $`hb`$ for $`1\le b\le\lceil1/\eta\rceil`$. All but a bounded number of individual phases in the group are within $`\eta/(4M)`$ of the grid $`M^{-1}\mathbb Z/\mathbb Z`$.

To see this, if the number outside those neighborhoods were unbounded, compactness would give a point $`w`$ away from the grid with arbitrarily many phases approaching it along a subsequence. One can successively subdivide the closed set at distance at least $`\eta/(4M)`$ from the grid, retaining a compact piece with unbounded counts at each step. Pass also to a limit of the translated arcs. For every fixed $`b\ge0`$, select $`hb`$ distinct positions approaching $`w`$. The limit arc contains $`bhw`$ for all such $`b`$, including zero. The closure of these multiples is a closed subgroup of the circle. It misses an open arc of length $`\eta`$, so it is finite of order at most $`1/\eta`$ by equal spacing. This places $`w`$ on the grid, a contradiction.

Choose the nearest grid point for each phase, breaking ties consistently, and take $`\rho_{ij}`$ to be $`p`$ times the signed deviation. Within each grid neighborhood split the positions by the sign of the deviation and form packets of $`M`$ positions. Each packet has integral center sum and its deviation has magnitude at most $`\eta/4`$. Cumulative deviations of complete packets of one sign stay in the translated arc modulo one because each prefix uses a multiple of $`h`$ positions. The increments cannot cross its missing gap. Hence their total magnitude is bounded. The incomplete packets and the bounded number of outliers contribute only a bounded additional amount per group.

Summing over all groups gives $`\sum_{i:t_i\le R}|\rho_{ij}|=O_R(p)`$ for each coordinate, including any reserved positions. Since $`S<2p`$, fewer than $`2p/R`$ weights exceed $`R`$. Thus an arbitrarily large fraction of the mass is captured by first fixing $`R`$ large and then bounding the residuals on that truncation. There are only finitely many resulting types for each such pair of bounds. Diagonal extraction gives the asserted limiting frequencies with total mass one. As in §3, their weighted sum is at most two by finite truncation.

## 5. The limiting identity and its jumps

Fix a finite list of types of positive limiting masses $`\mu_i`$, using $`i`$ now to index types. The parameters $`t_i,\alpha_{ij},\rho_{ij}`$ are fixed. Choose count fractions $`0<\theta_i<\mu_i`$ and arbitrary count residues $`k_i\bmod M`$. Define

```math
\begin{aligned}
  L_0&=\sum_i\theta_i,&
  T&=\sum_i t_i\theta_i,&
  R_j&=\sum_i\rho_{ij}\theta_i,\\
  A_j&=\left\{\sum_i k_i\alpha_{ij}\right\},&
  r&=\left\{\frac{a\sum_i k_i t_i}{h}\right\}.
\end{aligned}
```

In this part of the proof $`T`$ denotes a real weight, with $`0<T<2`$. The centers $`A_j,r`$ are additive functions of the residue vector modulo one. Write $`\{x\}^+`$ for the positive fractional part, equal to one at integers. Then (1) yields

```math
\sum_{j=1}^3\{A_j+R_j\}^+=L_0+2\{r+cT/(2h)\}. \tag{5}
```

We use (5) off the hyperplanes where a nonconstant argument is integral, and take one-sided limits there. Indeed, round $`p\theta_i`$ independently to integers congruent to $`k_i`$ modulo $`M`$, with error at most $`M`$ per type. All counts are available since the fractions lie strictly inside their intervals. The centers are then exact modulo one and normalized residual sums converge to $`R_j`$. An identically integral left argument has zero residual on each listed type, so its normalized positive representative is exactly one on the rounded counts.

We will compare jumps along rays from the origin through this open box. An increasing argument jumps down by one at an integer and a decreasing argument jumps up by one. A prescribed jump by two on the right requires two simultaneous unit jumps in the required direction on the left, with the third coordinate making no jump.

Suppose this occurs on a nonempty open piece of $`T=T_0`$. There are finitely many cut hyperplanes on the box for the chosen residues. Take a point on the piece outside all cut hyperplanes that do not contain it. This is possible since a finite union of proper affine subspaces cannot cover an open piece of a hyperplane. Each of the two contributing residual forms is then proportional to $`T`$. With only one type proportionality is automatic. At a first crossing we can determine the proportionality constant by the distance to the first integer in that direction.

## 6. Positive error in the rational relation

Suppose $`c>0`$. There is a positive-mass weight-one type by (2), the lower bound on $`d`$ and the concentration proved in §4. Include one such type in each finite list used to compare centers.

First apply (5) to each type alone with zero count residue and $`\theta_i\downarrow0`$. The right side tends to zero, so all $`\rho_{ij}`$ are strictly positive. Indeed any negative or zero coefficient would contribute a limit of one. For arbitrary count residues, letting a positive ray tend to zero now gives

```math
A_1+A_2+A_3=2r.
```

Thus every center vanishes on the kernel of the map to $`r`$. That map is onto the subgroup of order $`h`$ because of the weight-one type. When $`h\ge2`$, add the equations for $`r=1/h`$ and its negative, using opposite count residues. Each nonzero center contributes one to the sum and a zero center contributes zero. Hence exactly two centers are nonzero at $`1/h`$. They are multiples of $`1/h`$ and sum to $`2/h`$, so both equal $`1/h`$. By additivity, after a permutation the maps are

```math
(A_1,A_2,A_3)=(r,r,0).
```

The weight-one type identifies the same third coordinate in every list.

### At least two center residues

Suppose $`h\ge2`$. Each $`\rho_{i3}`$ is a positive integer, by the zero center and integrality of $`p\alpha_{i3}+\rho_{i3}`$. They all equal one. Otherwise some finite list containing the weight-one type has $`\sum_i\mu_i\rho_{i3}>1`$ since the total mass is one. When $`R_3`$ crosses one, the left side jumps down for every residue and none of its jumps can cancel. The right side cannot jump there for two different $`r`$. This proves the assertion. Comparing linear parts of (5) now gives $`R_1+R_2=cT/h`$.

If $`c>2`$, take a finite list with $`\sum_i t_i\mu_i>2/c`$, including the weight-one type. Such a list exists since the total weighted mass is at least one. Use $`r=1-1/h`$. The first right-hand jump is at $`T=2/c`$, inside the box on a nonempty open piece. Both first coordinates must jump there and neither can have jumped earlier, because all slopes are positive and $`R_3=L_0<1`$. They therefore attain $`R_1=R_2=1/h`$ on this piece. By §5,

```math
R_1=R_2=cT/(2h).
```

If $`c=2`$, the bound $`d\ge(2p-h)/2`$ and $`S<2p-d`$ give $`S\le p+O(1)`$. All limiting mass is at weight one. Each first or second residual is a positive multiple of $`1/h`$, since its center is a multiple of $`1/h`$ and the represented coordinate is integral. Their sum on a type is $`2/h`$, so each equals $`1/h`$. This gives the same conclusion without requiring an interior crossing.

On a weight-one type we would now have

```math
g_{i1}\equiv \frac{pa}h+\frac{c}{2h}
  =\frac\beta2\pmod{p\mathbb Z},
```

which is impossible for an integer coordinate and odd $`\beta`$.

### Only one center residue

If $`h=1`$ all centers vanish and $`c\ge3`$ is odd. Take a finite list containing the weight-one type with $`\sum_i t_i\mu_i>2/c`$. At the first jump $`T=2/c`$ two positive forms attain one on an open piece, with no earlier crossing. Both must be $`cT/2`$, giving a nonintegral residual on the weight-one type despite its zero center. This excludes positive $`c`$.

## 7. Negative error with growing inverse

Let $`c=-\kappa`$ and $`d\to\infty`$, so $`\kappa\ge3`$. Again (2) and the lower bound on $`d`$ give a positive-mass weight-one type. Include it in a finite list with $`\sum_i t_i\mu_i>2/\kappa`$. For $`r=1/h\bmod1`$ the right side of (5) jumps up by two at $`T=2/\kappa`$. Thus after a permutation two forms have the shape

```math
R_j=-s_j T,\qquad s_j>0,\quad j=1,2.
```

The third has strictly positive coefficients. Indeed, for any listed type alone with zero count residue and $`\theta_i\downarrow0`$, the right side tends to two, already accounted for by the two negative forms.

If $`h\ge2`$, choose any count residues with $`r\ne0`$ and add the limits along a small positive ray for those residues and their negatives. The right sides sum to two. Each of the negative forms contributes one if its center is nonzero and two otherwise. The positive form contributes one if its center is nonzero and zero otherwise. Thus $`A_3=0`$ and both first centers are nonzero. The third center vanishes on the kernel of the map to $`r`$ as well, by adding any nonkernel element to a kernel element. At $`r=0`$ the limit two forces both first centers zero. The maps therefore factor through $`r`$, and at $`r=1/h`$ the first centers are positive multiples of $`1/h`$ summing to $`2/h`$. We again get $`(A_1,A_2,A_3)=(r,r,0)`$.

For $`r=1/h`$ the first upward jump from the negative forms is at $`T=1/(h\max(s_1,s_2))`$. If this came before $`2/\kappa`$, it would require cancellation by a downward jump of the third form. At the same point with $`r=0`$ that third jump still occurs, but neither negative form jumps since $`0<s_jT\le1/h<1`$. The right side has no jump there. This is impossible. Thus both negative forms have their first jump at $`T=2/\kappa`$, giving $`s_1=s_2=\kappa/(2h)`$. The weight-one type would again require an integer coordinate congruent to $`\beta/2`$ modulo $`p\mathbb Z`$.

For $`h=1`$ the required jump at $`2/\kappa`$ occurs for every choice of count residues. Both negative forms must jump there each time. Varying the count residues from zero shows both centers vanish identically. The weight-one type makes each $`s_j`$ integral. Since $`2s_j/\kappa`$ is integral and $`\kappa`$ is odd, both $`s_j`$ are multiples of $`\kappa`$. They already jump together at $`T=1/\kappa`$, where the right side is continuous and one positive form cannot cancel both jumps. This finishes the case.

## 8. Negative error with fixed inverse

It remains that $`c=-1`$ and $`h=d\ge3`$ is fixed and odd. Some type of positive mass has weight one or two since the limiting weighted mass is at most two. Include one such type in every finite list below. Its weight is coprime to $`h`$, so $`r`$ ranges over all multiples of $`1/h`$.

### Determining the positive-mass types

For zero count residues and a positive ray approaching the origin, the right side of (5) tends to two. Choose rays on which each residual form that is not identically zero has nonzero slope. Exactly two slopes are nonpositive and the third is positive, because zero slope at zero center contributes one. For $`r\ne0`$, add the limits for opposite count residues as in §7. Each nonpositive form contributes one if its center is nonzero and two otherwise, including the identically zero form. Thus the centers of the two nonpositive coordinates are nonzero and the positive one has zero center.

The index of the positive form is therefore the same for every such ray, since a fixed nonzero residue identifies the unique zero center. The preceding kernel and sum argument yields $`(A_1,A_2,A_3)=(r,r,0)`$ in this order. This order of the positive coordinate is consistent across lists by the chosen weight-one or weight-two type. Passing to the coordinate rays by continuity gives $`\rho_{i1},\rho_{i2}\le0`$ and $`\rho_{i3}\ge0`$. In fact $`\rho_{i3}>0`$ for each type by the zero-residue test on that type alone.

The third coefficients are positive integers. If one exceeded one, a finite list containing it and the chosen type would give $`\sum_i\mu_i\rho_{i3}>1`$. When $`R_3`$ crosses one, the third coordinate jumps down for every residue. Each of the other two coordinates can compensate at that point for at most one $`r`$ since its center is $`r`$. There are at least three residues, and the right side has no cut for any of them when $`0<T<2`$. This contradiction proves $`\rho_{i3}=1`$ throughout.

Comparing the linear parts in (5) and using integrality of the coordinates gives

```math
-\rho_{i1}-\rho_{i2}=t_i/h,\qquad
  -\rho_{ij}\equiv pa t_i/h\pmod1\quad(j=1,2).
```

Since $`2pa=h\beta+1`$, a weight-one type would require each nonnegative summand to be at least $`1/2+1/(2h)`$, impossible. All limiting mass is therefore at weight two. At that weight both summands must equal $`1/h`$, giving first and second coordinates congruent to $`(2pa-1)/h=\beta`$ modulo $`p`$. Thus $`p+1-K`$ positions have column $`(2,b,b,1)`$ with $`b=[\beta]_p`$ and $`K=o(p)`$.

### Controlling every exceptional subset

We verify (3). For any exceptional subset $`J`$, $`t(J)\le S-2(p+1-K)=o(p)`$. Pass to limits $`u_1,u_2,v`$ in the circle of the three phases

```math
\frac{g_1(J)-\beta t(J)/2}{p},\qquad
  \frac{g_2(J)-\beta t(J)/2}{p},\qquad
  \frac{g_3(J)}p.
```

Adjoin $`k=\theta p+o(p)`$ common terms for any fixed $`0<\theta<1`$. Since $`h`$ is odd, $`a(2k+t(J))\equiv r\pmod h`$ can be prescribed for every integer $`r=0,\ldots,h-1`$ by adjusting $`k`$ by a bounded amount. The normalized phase $`[\beta(2k+t(J))]_{2p}/(2p)`$ tends to $`z=\{(r-\theta)/h\}`$. Away from the cuts, (1) gives

```math
\{z+u_1\}+\{z+u_2\}+\{\theta+v\}=\theta+2z. \tag{6}
```

If $`v\ne0`$ the third coordinate has a downward jump at the same interior $`\theta`$ for every $`r`$. Neither the right side nor $`z`$ jumps there. Each of the first two coordinates can compensate for at most one $`r`$, impossible since $`h\ge3`$. Thus $`v=0`$. Taking $`r=1`$ and $`\theta\uparrow1`$ allows $`z\downarrow0`$. The first two terms in (6) sum to $`2z`$, so $`u_1=u_2=0`$. This holds along any choice of $`J`$, proving (3) uniformly by subsequences.

The fixed-$`d`$ case of §2 now gives the final contradiction. This exhausts all possible multipliers, proving the theorem.
