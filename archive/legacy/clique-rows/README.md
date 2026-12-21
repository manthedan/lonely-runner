# Polynomial constraints on shared lattice directions

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We bound incidences of bounded vectors with sublattices whose indices have one common scale. The argument works up to the determinant threshold where two independent vectors can belong to the same two sublattices. It combines polynomial partitioning over the reals with an integer polynomial that vanishes to high order on a diagonal. Each additional lattice can supply a different modulus.

## 1. Incidences

Take $`P\to\infty`$ and allow uniform factors $`P^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$. Fix

```math
J>\tau>0,\qquad 0\le\omega<1.
```

Let $`\Lambda`$ be a planar lattice and $`B`$ a parallelogram centered at the origin. Let $`Y\subset B`$ consist of primitive vectors of $`\Lambda`$, no two proportional. Let $`\mathcal L`$ be a family of distinct sublattices $`L\subset\Lambda`$ of indices $`p_L`$. Assume

```math
\frac{\operatorname{area}(B)}{\det\Lambda}\lesssim P^{1+\omega},
  \qquad |Y|\lesssim P^{2\tau},\qquad
|\mathcal L|\lesssim P^J,\qquad p_L\asymp_*P.
```

**Theorem 1.** Suppose all indices are prime, allowing repetitions. Then for some $`\epsilon=\epsilon(J,\tau,\omega)>0`$,

```math
\sum_{L\in\mathcal L}|Y\cap L|
  \ll P^{J+\tau-\epsilon}.
```

The same holds for arbitrary indices provided $`(p_L,p_T)\lesssim1`$ whenever $`L,T`$ are different members sharing a point of $`Y`$.

This extends [the incidence bound in Parallel classes](../parallel-classes/README.md#1-incidences) from $`\omega<2/3`$ to $`\omega<1`$ and also allows $`J<1`$. For instance at $`J=1,\tau=\omega=2/3`$ it rules out saturation directly, including the case of comparable successive minima. The following argument is independent of the earlier Fourier estimates.

* [Nested partitions of shared neighbors](rows.md) selects rows whose tuples of directions avoid a low-degree relation.
* [One polynomial for varying moduli](jets.md) forces just such a relation.

The multilinear construction was suggested by the use of balanced products of rational coordinates with common modular reductions. Here high-order vanishing is imposed before choosing any of the moduli supplied by the common neighbors.

## 2. The incidence graph

Use an invertible linear transformation to make $`B=[-1,1]^2`$. When two members have the same prime index, a shared primitive vector forces them to coincide. Indeed each reduces modulo that prime to a line, and the primitive vector determines the line. Thus the coprimality condition of Theorem 1 holds in the prime case. In general the index of $`L\cap T`$ is at least the least common multiple of the two indices. If $`L,T`$ are distinct and share a point of $`Y`$, then

```math
\det(L\cap T)\gtrsim P^2\det\Lambda
\gtrsim P^{1-\omega}.
```

Hence no two independent vectors of $`B`$ belong to both. In particular each pair of members shares at most one point of $`Y`$.

Suppose the incidence count is $`\gtrsim P^{J+\tau}`$ on a sequence. Excluding this gives the fixed power saving by diagonal selection. Indeed if no power worked, one could take successively larger examples with every allowed subpower loss at most $`P^{1/k}`$ and the count at least $`P^{J+\tau-1/k}`$, for $`k\to\infty`$.

Put $`D=P^{J-\tau}`$. For $`y\in Y`$ let $`d_y`$ be the number of members through $`y`$. Pair uniqueness gives

```math
\sum_y d_y(d_y-1)\le|\mathcal L|^2,\qquad \sum_y d_y^2\lesssim P^{2J}.
```

The incidence lower bound and $`|Y|\lesssim P^{2\tau}`$ permit us to keep only cliques of $`\asymp_*D`$ members while preserving the full incidence exponent. Indeed the loss below $`D/H`$ is at most $`|Y|D/H`$, and above $`HD`$ it is at most $`\sum d_y^2/(HD)`$, so take $`H=P^{o(1)}`$ sufficiently large. A member occurs in at most $`\lesssim P^\tau`$ retained cliques because the other members in those cliques are disjoint. Thus $`\gtrsim P^J`$ members each contain $`\gtrsim P^\tau`$ points of $`Y`$.

## 3. Choosing coordinates and finishing

For those members use an oriented reduced basis, of Euclidean lengths $`b_1\le b_2`$. For clarity, take a shortest nonzero vector first, complete to a basis, and adjust the second vector by an integral multiple of the first so that its projection has length at most $`b_1/2`$. The angle has sine bounded below, and $`b_2=O(1)`$ because the lattice contains two independent bounded vectors. Thus

```math
b_1 b_2\asymp\det L\gtrsim P^{-\omega},
  \qquad |u|\ll1/b_1,\quad |v|\ll1/b_2
```

for the coordinates $`(u,v)`$ of a vector of $`B\cap L`$. Restrict the members to one dyadic band for $`b_1`$, retaining $`\gtrsim P^J`$ members and $`\gtrsim P^{J+\tau}`$ incidences. Passing to a subsequence, $`1/b_1\asymp_*P^\sigma`$ for one fixed $`0\le\sigma\le\omega`$. The coordinate bounds are now [the balanced bounds (6)](jets.md#2-evaluation).

Keep the previous cliques restricted to these members. To give lower bounds on both degrees simultaneously, iteratively remove members belonging to fewer than $`P^\tau/H'`$ current cliques or cliques with fewer than $`D/H'`$ current members. For sufficiently large $`H'=P^{o(1)}`$ the total possible loss, at most

```math
(|\mathcal L| P^\tau+|Y|D)/H',
```

is less than half the retained count. Upper degrees have only decreased. This gives the hypotheses of [Lemma 1](rows.md#1-rows-and-columns), with cliques indexed by the remaining points $`y`$.

Fix an oriented reduced basis for $`\Lambda`$ as well. It also has bounded lengths since $`\Lambda`$ contains independent points of $`B`$. Use integer coordinates in this basis. For each remaining member $`L`$, write $`M_L`$ for the matrix of its basis in these coordinates. Then

```math
\det M_L=p_L,\qquad
\|M_L\|_\infty\ll 1/\det\Lambda\le P^3
```

for large $`P`$, by Cramer's rule and the area hypothesis. Assign the real number of each incident clique in row $`L`$ by taking the ratio coordinate of [the real-coordinate construction](jets.md#3-real-coordinates) on the vector $`U=M_L^{-1}y`$. These numbers in a given row are distinct by nonproportionality.

Take $`r`$ from [the polynomial construction](jets.md#1-an-integer-polynomial) with $`C=3`$ and choose $`r`$ rows by Lemma 1. Use the matrices $`B_i=\operatorname{adj} M_{L_i}`$. For any common column $`T`$, let $`q=p_T`$ and let $`x_i`$ be the primitive vector indexing the clique of $`L_i,T`$. Then

```math
B_i x_i=p_{L_i} U_i,\qquad U_i=M_{L_i}^{-1} x_i.
```

All $`x_i`$ are integral multiples of a single vector modulo $`q`$. Indeed $`x_1`$ is primitive in $`\Lambda`$, and in a basis starting with $`x_1`$ the second coordinate of every vector of $`T`$ is divisible by $`q`$, by index. Also $`(q,p_{L_i})\lesssim1`$ for all $`i`$. Thus [evaluation at this column](jets.md#2-evaluation) forces the same nonzero polynomial of degree at most $`r`$ in the assigned numbers to vanish for every common column. This contradicts Lemma 1 and proves Theorem 1.

## 4. Two sharp boundaries

**The determinant threshold.** Take $`\omega=\tau=1`$ and any $`1<J\le2`$. Use $`\Lambda=\mathbb Z^2`$, the box $`B=[-P/4,P/4]^2`$, and all positive primitive vectors in this box as $`Y`$. There are $`\asymp P^2`$ such vectors, since the fraction of positive pairs with a common divisor is bounded by $`\sum_{d\ge2}d^{-2}<1`$.

Choose $`\asymp_*P^{J-1}`$ primes between $`P`$ and $`2P`$ along a suitable sequence of $`P`$. For an elementary justification, the sum of reciprocal primes diverges since the Euler products $`\prod_{p\le X}(1-1/p)^{-1}`$ dominate the harmonic sums through $`X`$. Hence infinitely many dyadic intervals $`[P,2P)`$ have at least $`P/(\log P)^2`$ primes. For each selected prime include all $`p+1`$ sublattices defined by lines modulo $`p`$. Each point lies in one member per prime. The family has size $`\asymp_*P^J`$, giving $`\asymp_*P^{J+\tau}`$ incidences. Even pair uniqueness holds, since any two independent points have determinant of absolute value less than $`P^2`$.

**The degree threshold.** Take $`0<J=\tau=\omega<1`$ and $`P`$ prime. Use the positive primitive vectors in $`[-A,A]^2`$ for $`A=P^{(1+\tau)/2}`$. The $`P+1`$ lines modulo $`P`$ partition these $`\asymp P^{1+\tau}`$ vectors. A class containing at least two vectors contains $`O(A^2/P)`$, by ordering the vectors by angle and taking consecutive triangles with the origin, each of area at least $`P/2`$. Consequently $`\gg P`$ classes have $`\gg P^\tau`$ vectors apiece. Choose $`\lfloor P^\tau\rfloor`$ such classes, the corresponding sublattices, and just their vectors as $`Y`$. The set has size $`\asymp P^{2\tau}`$, and each vector contributes once, again attaining exponent $`J+\tau`$.

## 5. Checks

Run [the diagnostics](check_rows.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_rows.py
```

* The program checks both size inequalities (4) at $`\omega=1/2,2/3,4/5,9/10`$ and $`C=3`$ with $`r=512,2048,4096,32768`$ respectively.
* In a smaller ten-row model it constructs a balanced relation on 47 of 252 possible monomials after 46 pivots. It checks 2,250 repeated-vector identities at order two and 1,565 evaluations modulo squares. There are 1,485 nonzero evaluations. In 1,415 trials the indices share factors with the modulus, and three trials attain the full possible loss from the greatest common divisor.
* Affine lines over the field of order 23 give a finite clique system. Grouping 527 columns using a partition into 16 boxes and quadratic tests gives 5,773 ordinary and 11,551 exceptional selections, with 606 ordered pairs of distinct columns inside 5,470 ordinary groups.

These checks cover finite algebra and counting steps. They do not verify the asymptotic estimates.

OpenAI Codex and collaborating AI agents developed these arguments under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
