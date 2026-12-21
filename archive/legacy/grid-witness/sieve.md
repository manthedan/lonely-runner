# Divisors on nonzero rows of a rectangle

[Main results and proof index](README.md)

Use [regularity (1)](regular.md#1-typical-integers) with its fixed constants $`C_0,\eta,B`$. Let $`S\to\infty`$ and take real $`M_1\ge S^{1/5}`$, $`M_2\ge1`$. For any coprime integers $`A,B'`$ consider the nonzero values

```math
y=|A m+B'n|,\qquad |m|\le M_1,\quad 0<|n|\le M_2,\quad m,n\in\mathbb Z.
```

Fix a positive integer $`U`$ and any interval $`[H,C_1H]`$ with $`H>0`$ and $`C_1>1`$ fixed as a ratio. Count triples $`(m,n,d)`$ with $`d`$ a positive divisor of $`y`$ in this interval for which, writing $`l=y/d`$, we have

```math
\min(d,l)\le C_0 S,\qquad
d,\ f l\ \text{regular at }S\ \text{for some }f\mid U. \tag{1}
```

Only $`f l`$ needs to be regular in the second position. No divisibility restriction on $`f`$ relative to $`l`$ is needed.

**Row estimate.** The number of triples is at most

```math
C e^{C\omega(U)} M_1 M_2, \tag{2}
```

with $`C`$ depending only on $`C_0,C_1,\eta,B`$. The coefficients, the locations of the divisor interval and the sizes of $`U,M_2`$ are unrestricted. In particular $`A`$ may have prime factors larger than the entire short side. The [earlier row estimate](../grid-pairs/sieve.md) included a loss from such primes.

## 1. The small-prime support

Let $`Z=S^\eta`$ and use the prime set $`\mathcal P`$ and its bins from [regularity](regular.md). Split the primes into

```math
\mathcal P_1'=\{p\in\mathcal P:p\nmid A\},\qquad
\mathcal P_2'=\{p\in\mathcal P:p\mid A\}.
```

In $`\mathcal P_1'`$ divisibility of $`y`$ is one residue condition on $`m`$ after fixing $`n`$. In $`\mathcal P_2'`$ it is precisely $`p\mid n`$. The product of all primes in $`\mathcal P`$ dividing $`y`$ is at most $`S^{.02}`$ by (1) and the regularity of $`d,f l`$.

Set $`X=2M_2`$. For $`k\ge0`$ put

```math
Z_k=\min(Z,X^{\eta 4^{-k}}),\qquad H_k=X^{2^{-k}/8}.
```

Use the first $`k\ge0`$ for which the product of primes in $`\mathcal P_2'`$ through $`Z_k`$ dividing $`n`$ is at most $`H_k`$. Such a $`k`$ exists since $`Z_k`$ eventually falls below two. Retain all the primes in $`\mathcal P_1'`$ and the primes in $`\mathcal P_2'`$ through $`Z_k`$, writing $`\mathcal D`$ for this retained set.

Let $`J`$ be the number of primes outside $`\mathcal D`$ in $`\mathcal P`$ that divide $`y`$. If $`k>0`$, the minimality of $`k`$ gives

```math
J\ge c_\eta 2^k. \tag{3}
```

Indeed the removed product from $`(Z_k,Z_{k-1}]`$ exceeds $`H_{k-1}/H_k`$, and its prime factors are at most $`X^{\eta 4^{1-k}}`$.

Write $`E=\{p\in\mathcal D:p^2\mid y\}`$ and let $`T`$ be the remaining primes of $`\mathcal D`$ dividing $`y`$. For fixed $`k,J,E,T`$ we claim the eligible number of pairs $`(m,n)`$ is

```math
\ll M_1M_2\,
  \frac{(C_\eta(k+1))^{\lfloor J/4\rfloor}}{\lfloor J/4\rfloor!}
\prod_{p\in E}p^{-2}
\prod_{p\in T}p^{-1}
\prod_{p\in\mathcal D\setminus(E\cup T)}(1-1/p).
\tag{4}
```

The constant $`C_\eta`$ may change between occurrences.

## 2. Proof of the sieve bound

We use the following elementary upper sieve. In an interval containing $`Y`$ consecutive integers, avoid one specified residue at each of any subset $`\mathcal Q`$ of the primes through $`Y^{1/100}`$. The number remaining is

```math
\ll Y\prod_{p\in\mathcal Q}(1-1/p).
```

For large $`Y`$ place the primes in the bands $`(Z'^{2^{-i-1}},Z'^{2^{-i}}]`$ for $`Z'=Y^{1/100}`$ and $`i\ge0`$. The reciprocal sum in each band is bounded absolutely. In each separately use the even Bonferroni upper polynomial of order $`2i+2`$ for no residue hit. The product is nonnegative and majorizes the indicator. In the expansion each squarefree modulus occurs at most once, and it is at most $`Z'^{\sum_i(2i+2)2^{-i}}=Z'^8`$. Thus replacing averages by the independent residue law costs at most $`Z'^8/Y`$ by the Chinese remainder theorem. In each band the excess over the desired product in that law is at most $`C^{2i+3}/(2i+3)!`$ by the next Bonferroni term. The band product is bounded below absolutely, so multiplication over bands costs at most a constant factor. The total product is $`\gg1/\log Y`$, absorbing the residue error. Bounded $`Y`$ is immediate.

To prove (4) choose the smallest $`\lfloor J/4\rfloor`$ primes among the $`J`$ omissions dividing $`n`$, with product $`D_0`$. Since all $`J`$ divide $`|n|\le M_2`$, we have $`D_0\le M_2^{1/4}`$. The sum of $`1/D_0`$ over all possibilities is at most the factorial ratio in (4), since

```math
\sum_{Z_k<p\le\min(Z,M_2)}1/p\ll_\eta k+1
```

by the prime reciprocal estimate, also if $`X^{\eta 4^{-k}}<2`$. We may count all subsets of the indicated size for this upper bound.

Require $`n`$ to be a multiple of

```math
D_n=D_0\prod_{p\in(E\cup T)\cap\mathcal P_2'}p\,
\prod_{\substack{p\in E\\p^2\mid A}}p\le M_2^{1/4}H_k^2\ll M_2^{1/2}.
```

The extra power in the last product is necessary because $`p\nmid B'`$ at these primes. The unoccupied primes of $`\mathcal D\cap\mathcal P_2'`$ exclude zero on the remaining $`n`$ coordinate after division. They are at most $`X^\eta`$. The sieve just proved applies to this interval of length comparable to $`M_2/D_n`$ for all large $`M_2`$, giving the product of the corresponding factors in (4), times $`O(M_2/D_n)`$. Bounded $`M_2`$ is covered by an enlargement of the absolute constant.

For each such $`n`$, the divisibilities in the $`m`$ coordinate require one class modulo

```math
D_m=\prod_{p\in(E\cup T)\cap\mathcal P_1'}p\,
\prod_{\substack{p\in E\\p^2\nmid A}}p\le S^{.04}.
```

Indeed for $`p\mid A`$ but $`p^2\nmid A`$ in $`E`$, division of the form by $`p`$ after requiring $`p\mid n`$ gives a unit coefficient of $`m`$ modulo $`p`$. For $`p\nmid A`$ there is one class modulo $`p`$ or $`p^2`$ as appropriate. Every unoccupied prime of $`\mathcal P_1'`$ excludes one class of the remaining coordinate. The sieve applies since $`M_1/D_m\ge S^{.16}`$ and all these primes are at most $`Z`$. This gives their further product times $`O(M_1/D_m)`$. An exact exponent one on $`T`$ may be relaxed to divisibility in this bound. Multiplication and summation over $`D_0`$ prove (4), since the two moduli together charge each prime of $`E`$ twice and each prime of $`T`$ once.

## 3. Allocating prime factors

For the fixed support data, the number of eligible divisors $`d`$ of any one $`y`$ is

```math
\ll \exp(C(J+|E|))\, 2^{|T|}\,\mathcal C(T), \tag{5}
```

where $`\mathcal C`$ is the concentration from [regularity §2](regular.md#2-a-concentration-sum-with-arbitrary-missing-primes). To see this, first allocate all factors outside $`T`$. The primes above $`C_0 S`$ are forced to one side by (1), with at most two choices for the side. The primes between $`Z`$ and $`C_0 S`$ have bounded count by regularity, and primes below the bins lie in a fixed finite set. At all primes the exponent of $`y`$ is at most $`2+2B`$. Thus the cost outside $`T`$ is at most the stated exponential times a fixed constant. For each such choice the subset of $`T`$ allocated to $`d`$ must have log sum in an interval of length $`\log C_1`$. Cover it by a bounded number of unit intervals to get (5).

In every prefix of $`t`$ bins the numbers $`d,f l`$ have at least $`1.8t-2B`$ prime factors counted distinctly within each number. The passage from $`f l`$ to $`l`$ loses at most $`\omega(U)`$, and removal of the $`J`$ omitted and $`|E|`$ repeated primes loses at most $`2J+2|E|`$ further factors. Hence $`T`$ is admissible with slack

```math
b=2B+\omega(U)+2J+2|E|.
```

No exceptional set depending on the choice of $`f`$ is needed.

Multiply (4) by (5), sum over $`T`$ using [the concentration sum (2)](regular.md#2-a-concentration-sum-with-arbitrary-missing-primes) with available primes $`\mathcal D\setminus E`$, and then sum over $`E`$ using $`\prod_p(1+e^C/p^2)<\infty`$. It remains to bound

```math
\sum_{k\ge0}\ \sum_{\substack{J\ge0\\ k=0\ \text{or}\ J\ge c_\eta 2^k}}
e^{C J}\frac{(C_\eta(k+1))^{\lfloor J/4\rfloor}}{\lfloor J/4\rfloor!}.
```

The sum is finite by the factorial bound, since the lower bound (3) grows exponentially in $`k`$. This proves (2).
