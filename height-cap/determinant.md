# A determinant on a rectangle of short relations

[Main results and proof index](README.md)

## 1. Setup

Use limiting exponents relative to $`N`$ on a sequence of systems of integer equations

```math
A_{ij}X+B_{ij}Y_i-C_{ij}Z_j=0.
```

All three speeds $`X,Y_i,Z_j`$ are positive. The same $`X`$ is used throughout, with $`(X,Y_i),(X,Z_j)=N^{o(1)}`$. The largest speed in each equation has exponent $`\mu`$ and is within a subpower of the second largest. The three coefficients are nonzero and have absolute values $`N^{\alpha+o(1)}`$. We call $`B_{ij}/C_{ij}`$ the rational slope. No primality or bound on the frequencies of slopes is assumed.

Let $`k`$ be the number of rows $`i`$, $`D`$ a positive integer, $`kD=2m`$ even, and put

```math
\mathcal E=\{e\in\{0,\ldots,D\}^k:\sum_i e_i=m\},\quad
n=|\mathcal E|,\quad
w=mn-\big((D+1)^k-n\big)/2.
```

Let $`P`$ be a positive integer of exponent $`u`$, coprime to $`X`$ and all $`B_{ij},C_{ij}`$. Suppose that the slope vectors of all common columns are in the same projective class modulo $`P`$. In other words, there are units $`r_i,s_j`$ with $`B_{ij}/C_{ij}\equiv r_i s_j\bmod P`$. The choice $`P=1,u=0`$ imposes no condition.

**Determinant lemma.** With $`k,D`$ fixed, if

```math
(\mu+u) w>kD\,n\alpha, \tag{1}
```

then for all sufficiently large systems, on all common columns $`j`$ the rational slopes satisfy a nonzero homogeneous polynomial equation over the rationals supported on $`\mathcal E`$. One may take integer coefficients of size at most $`N^{(n-1)kD\alpha+o(1)}`$.

## 2. Orders in an integer determinant

Take any $`n`$ common columns. It suffices to prove singularity of the integer matrix with entry

```math
T_{ej}=\prod_i B_{ij}^{e_i} C_{ij}^{D-e_i}.
```

Indeed the matrix of slope monomials differs only by column factors. The stated size bound for a relation follows from maximal minors, using $`n-1`$ as an upper bound on rank. If fewer than $`n`$ columns are present the rank bound is automatic.

Set $`n_t=[z^t]\,(1+z+\cdots+z^D)^k`$. On $`\mathcal E`$, the restrictions of the functions

```math
e\longmapsto \prod_i \binom{e_i}{b_i},\qquad b_i\ge0,\quad \sum b_i\le t,
```

have rank at most $`n_t`$ for $`0\le t<m`$. In fact for $`s=\sum b_i<t`$ multiply the function by $`m-s=\sum(e_i-b_i)`$ and use $`(e_i-b_i)\binom{e_i}{b_i}=(b_i+1)\binom{e_i}{b_i+1}`$ to raise its total degree. Terms with any $`b_i>D`$ are zero. Consequently in a nonzero determinant of $`n`$ vectors of this form the sum of the $`n`$ degrees is at least

```math
\sum_{t=0}^{m-1}(n-n_t)=w
```

by symmetry of the polynomial defining $`n_t`$.

Multiply the row $`e`$ of $`T`$ by $`\prod_iY_i^{e_i}`$ and column $`j`$ by $`Z_j^m`$. The resulting matrix has entries

```math
T'_{ej}=\prod_i (C_{ij} Z_j-A_{ij}X)^{e_i}(C_{ij} Z_j)^{D-e_i}.
```

By binomial expansion each column is a sum of the vectors above with integer coefficients divisible by $`X^{\sum b_i}`$. Thus $`X^w\mid\det T'`$, and if $`\det T\ne0`$ then

```math
|\det T|\ge X^w N^{-o(1)}.
```

Indeed every removed row and column factor has gcd $`N^{o(1)}`$ with $`X`$, and $`k,D,n,w`$ are fixed.

Write $`\xi=[X]\le\mu`$. For $`\xi=\mu`$ we have $`|\det T|\le N^{kD n\alpha+o(1)}`$ directly. Otherwise every $`Y_i,Z_j`$ has exponent $`\mu`$. The degree $`s`$ vector in the expansion has multiplier of absolute value at most $`N^{kD(\alpha+\mu)-s(\mu-\xi)+o(1)}`$. Applying the same sum of degrees bound in the real estimate and canceling the row and column factors gives, in either case,

```math
|\det T|\le N^{kD n\alpha-w(\mu-\xi)+o(1)}.
```

We also have $`P^w\mid\det T`$. For $`P>1`$ use integer representatives of the units and scale row $`e`$ by $`\prod_i r_i^{-e_i}`$ and column $`j`$ by $`s_j^{-m}`$, using fractions with denominators coprime to $`P`$. The entries are now products with base $`C_{ij}`$ in which $`e_i`$ of the $`D`$ factors have become $`B_{ij}/(r_i s_j)`$, differing by a multiple of $`P`$. The same binomial expansion gives the divisibility.

Since $`(X,P)=1`$, the lower bound for a nonzero determinant is now $`X^w P^w N^{-o(1)}`$. This is inconsistent with (1), proving singularity.

## 3. The exponents for six, seven and eight rows

Let $`\rho_k`$ denote the limit of $`kDn/w`$ as the even integer $`D`$ tends to infinity. For the cases needed here the following entries follow by expanding $`(1-z^{D+1})^k/(1-z)^k`$ at degree $`m=kD/2`$.

```math
\begin{aligned}
  n&=\sum_{j=0}^{\lfloor m/(D+1)\rfloor}(-1)^j\binom{k}{j}
    \binom{m-j(D+1)+k-1}{k-1},\\
  \lim_{D\to\infty}\frac{n}{D^{k-1}}
  &=\frac{b_k}{(k-1)!},\qquad
    b_k=\sum_{j=0}^{\lfloor k/2\rfloor}(-1)^j\binom{k}{j}(k/2-j)^{k-1},\\
  \rho_k&=\frac{k}{k/2-(k-1)!/(2b_k)}.
\end{aligned}
```

| Rows $`k`$ | $`b_k`$ | $`\rho_k`$ |
|---|---:|---:|
| 6 | $`66`$ | $`66/23`$ |
| 7 | $`5887/16`$ | $`82418/29689`$ |
| 8 | $`2416`$ | $`2416/893`$ |

Thus whenever $`\mu+u>\rho_k\alpha`$, one can fix a sufficiently large even $`D`$ so that the lemma applies. It is fixed before any estimates as $`N`$ grows. Both degree and coefficient height exponent are then bounded independently of the entries and the number of columns. We only use the existence of the singularity, with no need to construct the matrices of these orders.
