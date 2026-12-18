# Sharpness with actual three-list hits

[Main results and proof index](README.md)

These examples attain the [common grid theorem](common.md) and its [weighted application](common.md#3-consequence-for-the-weighted-reduction) throughout the coefficient range. They also give positive measure of actual nearest-integer events. They make no assertion of almost coverage.

Fix $`0<\alpha\le1`$ and $`0<\rho\le1`$. For every sufficiently large $`N`$ there are three disjoint lists $`V_i`$ of positive integers of total size at most $`N`$, with

```math
|V_i|\gg N,\qquad V_i\subset Q_i[1,N/4],\qquad
Q_i\asymp N^\alpha
```

for three distinct primes $`Q_i`$. There is a collection of $`\gg N^{2+\alpha}`$ ordered triples, one speed $`X_i\in V_i`$ in each role, with the following properties.

* The three speeds are pairwise coprime, each of order $`N^{1+\alpha}`$. The unique shortest integral relation up to sign, in maximum norm, has pairwise coprime coefficients all of order $`N^\alpha`$ in absolute value.
* At fixed speeds in two roles and fixed absolute value of the opposite coefficient there are $`O(1)`$ completions. In particular the [weighted triple hypotheses](common.md#3-consequence-for-the-weighted-reduction) hold with a constant multiple of $`N^{-\alpha}`$ per triple, giving total weight $`\gg N^2`$.
* Each triple has an interval of times modulo one of length $`\gg N^{-2-\alpha}`$ on which its speeds are **exactly** the speeds of the union satisfying $`\|Xt\|<\rho/N`$. The three rational centers are distinct and their fractions are in lowest terms. Writing $`m`$ for the vector of nearest integers, $`X\times m`$ is the shortest relation up to sign. These intervals are disjoint for the different triples. In particular their union has measure bounded below by a positive constant.

## 1. The coefficient triples

Take an integer $`L>3200/\rho`$ and a sufficiently large fixed $`P`$ depending on $`L`$. Put

```math
\theta=(\log P)^{-4},\qquad D=(\log P)^{12},\qquad
R=\lfloor N^\alpha/D\rfloor,\qquad K=N/R\ge D.
```

Use three distinct primes $`Q_i\in[LR,2LR]`$, which exist by [the binomial estimate](tools.md#5-integers-of-polynomial-height). Choose pairwise coprime integers $`a_i\in[3R,4R]`$ with all prime factors above $`P`$ and

```math
\sum_{p\mid a_1a_2a_3}\frac1p<1/1000
```

over primes. There are $`\gg R^3/(\log P)^6`$ such triples, with an absolute constant for large fixed $`P`$ and all sufficiently large $`N`$.

Indeed the proportion of individual candidates avoiding primes through $`P`$ tends to $`\prod_{p\le P}(1-1/p)\gg(\log P)^{-2}`$. For the bound compare the reciprocal product with $`\sum_{n\ge1}n^{-1-\delta}\le1+1/\delta`$ at $`\delta=(\log P)^{-2}`$. The log cost in changing exponents is at most $`2\delta\sum_{n\le P}(\log n)/n=O(1)`$. Sample the three entries independently from the candidates. For each $`p>P`$ the probability that it divides a given entry is at most $`1/p+O_P(1/R)`$ by counting on fixed residue classes. Summation up to $`4R`$ gives an expected reciprocal sum $`O(1/P)+o(1)`$ and the same bound for the probability of a common prime in any two entries.

To each triple associate the plane lattice

```math
\Lambda=\{v\in\mathbb Z^3:\sum_i Q_i a_i v_i=0\}.
```

Its determinant is the Euclidean norm of its primitive normal $`(Q_i a_i)`$, hence $`\asymp L R^2`$. This determinant identity follows by completing a lattice basis with an integral vector of dot product one with the primitive normal.

We keep triples for which the shortest nonzero lattice vector has maximum norm at least $`\theta R`$. A shorter primitive vector $`v`$ of maximum norm $`s`$ cannot have a zero coordinate, by coprimality of any two $`Q_i a_i`$. Its entries satisfy $`0<|v_i|<\min_j Q_j`$, so $`(Q_i v_i)`$ is primitive. The lattice of choices of coefficients $`a_i`$ has determinant at least $`L R s`$. If the candidates in range span the plane there are $`O(R/s)`$ such triples. Indeed take two independent vectors in range and count by cosets of their lattice, packing disjoint fundamental parallelograms in an enlarged disk separately for each coset. Otherwise there is at most one triple by positivity and primitivity. Summing over $`O(s^2)`$ choices for $`v`$ at each $`s`$ excludes at most $`O(\theta^2 R^3)`$ triples, negligible for our choice of $`P`$.

## 2. Counting the physical labels

For each retained coefficient triple, use the parallelogram in the plane given by

```math
N/100\le v_1,v_2\le N/90.
```

It has $`v_3<0`$ and $`N/200\le |v_i|\le N/4`$ for all $`i`$, by the bounds on the three positive coefficients $`Q_i a_i`$. We claim there are $`\gg_L K^2`$ primitive integral vectors there whose coordinates are all coprime to every $`Q_j`$. At $`\alpha<1`$ we additionally require that all coordinates are coprime to every $`a_j`$.

To see this, take a shortest nonzero vector $`b`$ in the lattice in Euclidean norm. It is primitive. In a basis completion $`b'`$ adjust by multiples of $`b`$ to give a component along $`b`$ of length at most $`|b|/2`$. The perpendicular component has length at least $`\sqrt3\,|b|/2`$, so the inverse basis map on the plane has operator norm $`O(1/(\theta R))`$. Write $`v=s b+t b'`$. In the $`(s,t)`$ plane the parallelogram has area $`A\asymp K^2/L`$ by the determinant and is contained in a box of radius $`Z=C K/\theta`$ for an absolute $`C`$.

The primitive pairs there number

```math
A/\zeta(2)+O(Z\log(2Z)).
```

Indeed the origin is absent. Counting points with $`d\mid s,t`$ by area in the $`1/d`$ dilate gives $`A/d^2+O(Z/d+1)`$ for $`d\le Z`$, by covering the boundary with unit squares. Sum with Möbius weights and use $`A\ll Z^2`$ for the tail. A primitive pair gives a primitive $`v`$ since the plane lattice is saturated.

The map $`v\mapsto v_i`$ from $`\Lambda`$ onto $`\mathbb Z`$ is surjective because the other two coefficients $`Q_j a_j`$ are coprime. Consequently a divisibility $`p\mid v_i`$ by any prime costs at most $`A/p+O(Z)`$ pairs. In one of $`s,t`$ it gives a single residue class at fixed other coordinate. Sum the row lengths divided by $`p`$ with $`O(1)`$ rounding per row. The sum of row lengths differs from $`A`$ by $`O(Z)`$ since they form the samples of a nonnegative concave function on an interval, bounded by $`2Z`$.

The primitive count error is at most $`A/100`$ for sufficiently large $`P`$ since $`K\ge(\log P)^{12}`$. All conditions at the $`Q_j`$ together cost $`O(A/(LR)+Z)`$, also less than $`A/100`$. For $`\alpha<1`$ the further exclusions at primes dividing $`a_1a_2a_3`$ cost at most $`3A/1000+O(Z\log N)`$, and the last term is $`o(A)`$ since $`K`$ grows by a fixed power. This proves the claim, with implied lower bound independent of $`P`$ for fixed $`L`$.

## 3. Multiplicities and coprimality

The vector $`(Q_i v_i)`$ is primitive. The lattice of possible coefficient triples now has determinant at least $`L R N/200>48R^2`$, so two independent vectors of maximum norm at most $`4R`$ are impossible. Thus for each $`v`$ there is at most one of our positive primitive triples $`(a_i)`$.

We have obtained at least

```math
c_L K^2 R^3/(\log P)^6
  = c_L N^2 R/(\log P)^6
```

different vectors, with $`c_L>0`$ independent of $`P`$. For every permutation $`i,j,k`$ we have $`\gcd(v_i,v_j)\mid Q_k a_k`$ since $`v`$ is primitive. Thus at $`\alpha<1`$ these pair gcds are one. At $`\alpha=1`$ any nontrivial pair gcd has a prime factor greater than $`P`$. In the full box the number of triples with such a pair is at most $`O(N^3\sum_{d>P}d^{-2})=O(N^3/P)`$, since all three coordinates are nonzero. This is smaller than half our count for large $`P`$, since $`R\ge N/(2(\log P)^{12})`$ at this endpoint. Discard them.

Write $`X_i=Q_i|v_i|`$ and $`A_i=\operatorname{sgn}(v_i)a_i`$. Then $`A\cdot X=0`$, with pairwise coprime speeds and pairwise coprime coefficients. Keep one dyadic interval $`[u,2u)`$ for $`|v_3|`$, retaining a positive fraction since there are only boundedly many intervals to consider. In each role use the set $`V_i`$ of speeds appearing in the retained triples. These sets are disjoint because $`Q_i\nmid X_j`$ for $`i\ne j`$. In any one role all denominators $`X_i/Q_i`$ have ratio strictly below two. There are $`\gg N^2 R`$ distinct triples of speeds, since the signs of $`v`$ were fixed.

At any two fixed speeds $`X_i,X_j`$ and fixed $`a_k`$ the equation

```math
A_i X_i+A_j X_j\equiv0\bmod Q_k a_k
```

specifies the ratio $`A_i/A_j`$ modulo $`Q_k a_k`$. Indeed $`X_i`$ is coprime to this modulus, since a common prime would have to divide $`X_j`$ by the coprimality of $`a_j`$ with $`Q_k a_k`$. Consequently distinct slopes $`a_i/a_j`$ are separated by at least $`Q_k a_k/(4R)^2\ge 3L/16`$. Their range is contained in $`[3/4,4/3]`$ and each specifies its coprime entries. This gives the completion bound, including the third speed which is now determined. It implies $`|V_i|\gg N`$ in each role by counting all triples, and the weight $`1/(4R)`$ gives the opposite cap $`O(1/d)`$ by counting at most $`4R/d`$ multiples of $`d`$.

## 4. The time intervals

Since $`X`$ is primitive there is an integral vector $`\ell`$ with $`\ell\cdot X=1`$. Put $`m=A\times\ell`$. Then

```math
X\times m=A.
```

Each fraction $`m_i/X_i`$ is reduced because a common prime factor of $`m_i,X_i`$ would divide both other entries of $`A`$. They are distinct modulo one because the denominators exceed one and are pairwise coprime. As in §3 the full lattice of relations on $`X`$ has determinant greater than $`48R^2`$ while $`A`$ is primitive of maximum norm at most $`4R`$. Thus $`A`$ is the unique shortest relation up to sign.

Use the time interval modulo one with center $`m_1/X_1`$ and radius $`\rho/(2N\max_i X_i)`$. With compatible real lifts the errors at its center are bounded by

```math
4R/X_1\le800/(LN)<\rho/(4N).
```

Every point in the interval therefore gives all three strict hits with the indicated nearest integers. Changing the time lift by an integer adds the corresponding multiple of $`X`$ to $`m`$, preserving the cross product.

Suppose a second hit occurred in role $`i`$ at speed $`Q_i n'`$ with $`n'\ne n=|v_i|`$. At time $`Q_i t`$ the original fraction $`m_i/n`$ and the second fraction with denominator $`n'`$ have distance modulo one less than

```math
\frac{\rho}{N}(1/n+1/n')<\frac1{nn'}.
```

They must coincide. Since $`m_i/n`$ is reduced, $`n\mid n'`$, impossible by the strict ratio bound. These intervals are therefore disjoint for distinct triples. Each has length $`\gg1/(N^2 R)`$, proving the assertion.
