# Conditioning a pair of hits on a fixed direction

[Main results and proof index](README.md)

Let $`N\to\infty`$. Take two lists of at most $`N`$ distinct nonzero integral two-vectors each. They may overlap and have unrestricted heights. Let $`P`$ be a primitive integral two-vector off the lines of all rows, allowed to depend on $`N`$. Fix $`K>0`$. Use uniform $`t\in\mathbb T^2`$ and write $`u=P\cdot t`$. For each pair $`(X,Y)`$ from the two lists on distinct lines use the tests

```math
\|X\cdot t\|\le r_{XY}/N,\qquad
\|Y\cdot t\|\le s_{XY}/N,\qquad
0\le r_{XY},s_{XY}\le K.
```

The radii can be pair-dependent. Let $`J(t)`$ be the sum of the products of the two indicators with any fixed weights $`c_{XY}\in[0,1]`$.

Assume the following two conditions, possibly on different lists.

1. In at least one list the number of equal two-term sums is $`o(N^3)`$.
2. In at least one list the following is possible for fixed $`\delta>0`$. Write each row as $`\pm k_X P_X`$ with $`k_X>0`$ integral and a common primitive orientation per line. For each row select at least $`\delta k_X`$ of its centers $`m/k_X\bmod1`$, with the selections disjoint within each line.

**Conditional pair estimate.**

```math
\left\|\mathbb E[J(t)\mid u]-
  \sum_{X,Y}4c_{XY}r_{XY}s_{XY}/N^2\right\|_1=o(1).
\tag{1}
```

The second condition is solely a hypothesis. All centers enter (1). In particular (1) allows multiplication of the two hits by any uniformly bounded function of $`u`$, including an arbitrary union of tests on the line of $`P`$.

Change integral coordinates by a unimodular matrix to make $`P=(1,0)`$, and reflect individual rows so they have positive second coordinate. Split each list by the sign used, so each of the at most four resulting comparisons has distinct rows within either list and the assumptions persist. Write $`X=(x,v)`$ and $`Y=(y,w)`$. Write $`w/v=a/b`$ with $`a,b`$ coprime positive integers and $`S=|ax-by|`$. We use only pairs with $`S>0`$.

## 1. The projected interval

For fixed $`u`$, the pair of phases is Haar on the coset with first coordinate times $`a`$ minus second times $`b`$ equal to $`(ax-by)u`$ modulo one. This follows by the map $`h\mapsto (v h,w h)`$ and coprimality. Conditioning on the first phase, with $`b`$ equally likely second phases, gives the conditional probability

```math
\sum_{m\in\mathbb Z} k(Su-m),\qquad
k(d)=\frac1b\int_{-r/N}^{r/N}
\mathbf1_{|a h-d|\le b s/N}\,dh.
```

The kernel is even, nonincreasing for $`d\ge0`$, has integral $`4rs/N^2`$, and is supported on $`|d|\le4KA/N`$ with maximum at most $`2K/(AN)`$ if $`A\le\max(a,b)<2A`$. Thus by integration over levels the conditional count on pairs in such a band is a mixture of sums

```math
\frac{2K}{AN}\sum_e\sum_{m\in\mathbb Z}
\mathbf1_{|S_e u-m|\le h_e},
  \qquad 0\le h_e\le 4KA/N,
\tag{2}
```

with a mixing probability measure. The weights can be folded into the kernel before taking levels. We may estimate the $`L^1`$ discrepancy from the mean for arbitrary $`h_e`$ on any subset of the pairs.

## 2. Selected differences

We record an estimate from [the pair correlation argument](../pair-concentration/README.md). Let $`W`$ be a set of at most $`L`$ distinct integers. Select a subset of its positive difference edges, at most one per unordered pair of integers, and write $`f(d)`$ for the selected multiplicity of difference $`d>0`$. Take $`\zeta=L^{-3}\sum_d f(d)^2`$. Use

```math
Z=\frac1L\sum_e\sum_{m\in\mathbb Z}
\mathbf1_{|d_e u-m|\le h_e},\qquad 0\le h_e\le H/L.
```

For all $`H>0`$ and $`T\ge1`$,

```math
\|Z-\mathbb E Z\|_1
  \ll (\sqrt H+H)e^{-10T}+\sqrt H\,\zeta^{7/16}(1+T)^{17}.
\tag{3}
```

Here are the details of the modification. Apply [the mark deletion lemma](../pair-concentration/progressions.md) on the whole set $`W`$ as in [the arc estimate §2](../pair-concentration/arcs.md#2-common-centers), with initial logarithmic scale $`C_0 T^2`$. Keep just the selected edges in the count, before and after mark deletion, writing $`Z_*`$ for the latter. Then $`\mathbb E(Z-Z_*)\ll H e^{-100T}`$. The terms in its second moment coming from distinct real centers are at most $`(\mathbb E Z)^2`$. The grid argument of [the arc estimate §1](../pair-concentration/arcs.md#1-off-center-pairs) still works for arbitrary widths, since real lifts have been summed. For differences $`d,d'`$ and overlap kernel $`K_0`$ of their two intervals, grouping center pairs up to simultaneous unit translation gives

```math
\gcd(d,d')\sum_{j\ne0} K_0(j/\operatorname{lcm}(d,d')).
```

This count includes different lifts of the same point modulo one. Monotonicity bounds it by the product of the two full means before the factor $`L^{-2}`$.

For equal real centers (11) there gives the same bound as before, with $`H`$ in place of the radius parameter. The shells above the initial cutoff contribute $`O(H e^{-24T})`$ by the same proof taking exponent two in [the localized GCD estimate](../pair-concentration/local.md). Indeed the $`j`$-th shell of logarithmic scale $`B_j=2^j C_0T^2`$ costs at most a constant times $`H(e^{-100T}B_j^{-100})^{1/4}(1+4B_j)^5`$. The initial range costs $`O(H\zeta^{7/8}(1+T)^{34})`$ using exponent eight and the selected multiplicity in both slots. The deletion bias costs $`O(H^2 e^{-100T})`$ in the second moment around $`\mathbb E Z`$. Cauchy and the first moment of the deleted part give (3). One may use the same assertion for multiplicities up to two per edge by splitting them.

## 3. Transverse coordinates

For each value $`v`$ put $`X_v=\{x:(x,v)\text{ occurs}\}`$, and similarly use $`Y_w`$ for the other list. Use dyadic $`M,D,A\ge1`$ such that

```math
\frac N{2M}<|X_v|\le\frac NM,\qquad
  \frac N{2D}<|Y_w|\le\frac ND,\qquad
A\le\max(a,b)<2A.
```

Assume $`M\le D`$ by symmetry. Write $`p_M,q_D`$ for the proportions of the two lists in these multiplicity ranges, using $`N`$ as denominator. Put $`R=N/M`$, $`U=A/M`$, $`V=D/M\ge1`$.

As in [the large-direction argument](../angle-products/angular-line.md#3-transverse-multiplicities), the number of pairs of values in these ranges is at most

```math
O(1) A^{4/5}(p_M M q_D D)^{3/5}.
```

Indeed on dyadic ranges of magnitudes $`2^j,2^k`$ one has $`ab\ll A^2 2^{-|j-k|}`$, so the [gcd graph estimate](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) applies with exponent $`5/2`$. Sum along diagonals by Cauchy and then over the differences. Since each pair of rows has mean $`O_K(1/N^2)`$, its whole range contributes discrepancy at most

```math
O_K((p_M q_D)^{3/5}(U^2/V)^{2/5}).
\tag{4}
```

We have another bound for $`U\ge1`$. At each fixed pair of values use (2) and (3) with the integers in $`a X_v\cup b Y_w`$ and the edges from one set to the other. An unordered pair can occur at most twice. Take $`L=\lceil2R\rceil`$, $`H=4KAL/N\asymp_K U`$, $`T=\log(eUV)`$. The selected positive differences have total multiplicity at most $`R^2/V`$ and maximum multiplicity at most $`2R/V`$. Thus $`\zeta\ll V^{-2}`$. The factor from (3) to (2) is $`O_K(1/(AM))`$. Multiply by the trivial count $`4p_M M q_D D`$ of pairs of values. The discrepancy in this range is at most

```math
O_K\left(p_M q_D
  \big(V(UV)^{-10}+V^{1/8}U^{-1/2}\log^{17}(eUV)\big)\right).
\tag{5}
```

For $`U\le V^{3/8}`$ use (4) and for $`U> V^{3/8}`$ use (5). The factors after the mass products are summable over dyadic $`V\ge1`$ and all dyadic $`U>0`$. Indeed (4) summed in its range leaves $`O(V^{-1/10})`$, and the second term in (5) leaves $`O(V^{-1/16}\log^{17}(eV))`$. For fixed ratios $`U,V`$, Cauchy sums $`(p_M q_D)^{3/5}`$ over $`M`$ with cost at most one and the part with $`p_M q_D\le\epsilon`$ costs at most $`\epsilon^{1/10}`$.

A failure of (1) would therefore give one range with

```math
A\asymp D\asymp M,\qquad p_M q_D\gg1
\tag{6}
```

and discrepancy bounded below. Indeed only boundedly many ratios and mass products bounded below need be considered. In this range there must be $`\asymp M^2`$ value pairs, since each contributes $`O_K(M^{-2})`$.

## 4. Pooling the selected edges

In the range (6) write $`f_{v,w}(d)`$ for the number of row pairs on these two transverse values with $`S=d>0`$. We claim

```math
\sum_{d>0}\left(\sum_{v,w} f_{v,w}(d)\right)^2=o(M^4 R^3).
\tag{7}
```

Here and below use all edges permitted by the dyadic ranges. We first prove why (7) suffices.

For a fixed large integer $`k`$, sample $`k`$ pairs of values uniformly and independently with replacement. The average of their centered functions from (2), multiplied by the number of pairs of values, has expectation the discrepancy function for the full range, so bounds its $`L^1`$ norm after taking expected norms. At each sampled pair take the two scaled sets as in §3. Translate the union of these two sets by one integer, choosing the $`k`$ translates mutually disjoint. This preserves all selected differences. Apply (3) on the union of all the translates with just the $`k`$ sets of selected edges, $`L=\lceil 2kR\rceil`$, $`H=4KAL/N\asymp_K k`$, $`T=\log(e k)`$. The scale factor back to the original sum is

```math
O_K(M^2 L/(k AN))=O_K(1).
```

The constants here can depend on (6). For a single pair of values the sum of squared multiplicities is $`O(R^3)`$. For two independent pairs the expected inner product of their multiplicities is $`o(R^3)`$ by (7), since there are $`\asymp M^2`$ choices. Hence $`\mathbb E\zeta\ll k^{-2}+o(k^{-1})`$. Jensen in (3) bounds the upper limiting discrepancy as $`N\to\infty`$ for fixed $`k`$ by

```math
O_K\big(k^{-9}+k^{-3/8}\log^{17}(e k)\big).
```

Sending $`k`$ to infinity contradicts the discrepancy lower bound.

## 5. A small set of differences

If $`M`$ is bounded, so are $`A,D`$, the numbers of transverse values and the multipliers $`a,b`$. For fixed values, by Cauchy on the difference representations in the two individual sets,

```math
\sum_{d>0} f_{v,w}(d)^2\le 2\sqrt{E(X_v)E(Y_w)}=o(N^3).
```

Here $`E`$ is additive energy. Indeed the energies on fixed transverse values are bounded by the energies of their respective lists, at least one sparse. This proves (7) in that case.

So take $`M\to\infty`$. Suppose (7) fails. The sum of the multiplicities over all positive differences and pairs of values is $`O(M^2R^2)`$ and the total multiplicity of each difference is $`O(M^2R)`$. Thus there is a set $`\mathcal D`$ of $`O(R)`$ nonzero signed integers with

```math
ax-by\in\mathcal D
\tag{8}
```

on $`\gg M^2R^2`$ pairs of rows. Take both signs of the differences with multiplicity above a sufficiently small fixed multiple of $`M^2R`$. Retain pairs of values where at least a fixed multiple of $`R^2`$ row pairs satisfy (8), leaving $`\gg M^2`$ pairs of values.

Apply again the dyadic gcd graph argument from (4). We can retain $`\gg M^2`$ of these pairs with $`v,w`$ each in one fixed dyadic range, of comparable magnitudes. Indeed one may discard all sufficiently large $`|j-k|`$ by geometric decay and then all pairs of ranges with product of counts at most $`\epsilon M^2`$ at cost $`O(\epsilon^{1/10}M^2)`$ by Cauchy. Apply the [dense gcd graph argument](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) with $`y=0`$ there and size parameter a sufficiently large constant times $`M`$. The height product cutoff is $`O(M^2)`$. As in [the ratio estimate](../angle-products/angular-line.md#2-a-ratio-estimate), still on $`\gg M^2`$ edges, we have

```math
v=z\,r_v/s_v,\qquad w=z'\,r'_w/s'_w,\qquad
r_v s_v\asymp r'_w s'_w\asymp M,\qquad
z'/z=\alpha/\gamma,
```

with positive integral data, $`\alpha,\gamma`$ bounded and coprime. The four residual integers are pairwise coprime on each retained edge and coprime to $`\alpha\gamma`$. To recall why, at every unfixed prime the two exponents differ from a common exponent by at most one in total, while the ratio $`z'/z`$ uses only the fixed primes with bounded product cost. Thus

```math
a=\alpha s_v r'_w,\qquad b=\gamma r_v s'_w.
\tag{9}
```

As $`v,w`$ range in comparable dyadic intervals, there is a common $`J\ge1`$ with $`r_v,r'_w\asymp J`$, $`s_v,s'_w\asymp M/J`$.

If $`J`$ stays bounded fix both numerators. Suppose the disjoint selections hold on the first side, exchanging roles if necessary. For a fixed row $`(y,w)`$ and a signed difference $`d\in\mathcal D`$, (8) with equality to $`d`$ prescribes the integer $`s_v x`$ by (9). There are $`O(MR^2)`$ such choices, so some one gives $`\gg M`$ rows on the first side. They are all of the form $`Z/s_v`$ for a fixed nonzero integral two-vector $`Z=(s_v x,z r_v)`$ with distinct $`s_v\asymp M`$ dividing its content $`c`$. Their centers on this primitive phase are $`n/c`$ with $`s_v\mid n`$. The fraction available is $`o(1)`$ by the [divisor-window estimate](../scale-mass/README.md), since it is at most the density of integers with a divisor in this fixed-factor window. But the disjoint selections require at least $`\sum_v \delta/s_v\gg1`$ of the fraction. This contradiction disposes of bounded $`J`$.

Suppose next that $`J\to\infty`$ and $`R\to\infty`$. Fix a transverse value $`v`$ incident to $`\gg M`$ retained edges. These edges have $`\gg J`$ distinct values of $`r'_w`$, since each such value gives $`O(M/J)`$ possible denominators. Choose one edge per distinct value. For each chosen $`w`$ take the $`O(R)`$ lines in the plane

```math
d=a x-b y\qquad(y\in Y_w).
```

The slopes for different $`w`$ are distinct by (9), and the intercepts within each slope are distinct. On the $`O(R^2)`$ points of $`X_v\times\mathcal D`$ these $`O(JR)`$ lines give $`\gg J R^2`$ incidences by (8). The [Szemerédi–Trotter bound](../pair-concentration/local.md#1-energy-on-any-finite-set-of-slopes) gives $`O(J^{2/3}R^2+R^2+JR)`$, a contradiction.

Finally let $`J\to\infty`$ with $`R`$ bounded. Fix a nonzero $`d\in\mathcal D`$ giving $`\gg M^2`$ row pairs. These pairs satisfy

```math
\alpha s_v x/r_v-\gamma s'_w y/r'_w
  = d/(r_v r'_w).
```

The dense bipartite graph on the rows has $`\gg M^4`$ ordered four-cycles by two applications of Cauchy, allowing repetitions. Each numerator on either side occurs at most $`O(M/J)`$ times, so we can take a four-cycle with distinct numerators on each side. Alternating the last display around it gives zero on the left and a nonzero product on the right. This finishes (7) and the proof.
