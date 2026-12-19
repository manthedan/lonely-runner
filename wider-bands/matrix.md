# A finite matrix of inverse phases

[Theorems](README.md) · [Relations](relations.md) · [Quadratic range](quadratic.md)

## 1. The matrix bound

Write $`e(s)=\exp(2\pi i s)`$ and $`e_L(s)=e(s/L)`$. For integers $`A,B`$ consider the matrix on the residues modulo $`L`$ given by

```math
T_{y,z}=1_{\{\gcd(z-y,L)=1\}} e_L((A+B y)\overline{z-y}).
```

A bar inside a modular phase denotes a multiplicative inverse, and nonunit terms are taken as zero. For the Euclidean operator norm,

```math
\|T\|\le 2^{1/4}L^{3/4}\tau(L)^{1/2}
\gcd(B,L)^{1/4}. \tag{9}
```

Here $`\tau`$ counts positive divisors.

Indeed bound the fourth power by $`\operatorname{tr}((TT^*)^2)`$. For fixed row difference $`j`$,

```math
(TT^*)_{y,y-j}=
  \sum_{w\bmod L}^{*}
e_L\big((A+B y)\bar w-(A+B(y-j))\overline{w+j}\big)
```

where $`w,w+j`$ must both be units. Square in absolute value and sum first over $`y`$. For two terms $`w,w'`$ the coefficient of $`y`$ has to vanish modulo $`L`$. Thus

```math
(w-w')(w+w'+j)\equiv0\pmod{L'},\qquad
L'=L/\gcd(Bj,L).
```

Modulo $`L'`$ the number of ordered pairs with product zero is at most $`L'\tau(L')`$, by grouping the first component by its gcd with $`L'`$. The displayed linear change to the two factors has at most two preimages modulo $`L'`$. Lifting back to $`L`$ gives at most $`2 L\tau(L)\gcd(Bj,L)`$ choices of $`w,w'`$. Finally

```math
\sum_{j\bmod L}\gcd(Bj,L)
  \le \gcd(B,L)\sum_{j\bmod L}\gcd(j,L)
  \le \gcd(B,L)L\tau(L).
```

Including the orthogonality factor $`L`$ proves (9), with the trivial convention at $`L=1`$.

## 2. An estimate in interval coordinates

Use the fixed primitive vector $`u`$ from (3) in [Relations](relations.md#1-geometry-and-repeated-centers). Fix integers $`d,D_0,E_0`$ with

```math
d=\gcd(u_1,u_2),\qquad D_0d+E_0u_3=1.
```

For two variable integer indices $`\nu,z`$ write

```math
r=d z-u_3\nu,\qquad W=D_0\nu+E_0 z.
```

Their key identity is $`dW=\nu+E_0 r`$.

Set $`\delta=1/100`$. Let $`q=cQ`$ with $`c,Q`$ positive integers, $`Q\gg N`$, $`q\le N^{1+\delta+o(1)}`$. Write $`Q=Q_0 Q_1`$, where $`Q_0`$ contains the full prime powers in $`Q`$ supported on primes dividing $`d u_3`$. Suppose

```math
Q_0\le N^{1/20},\qquad 0<|t|c\le N^{2\delta+o(1)}
```

for an integer $`t`$. Take complex weights $`a_\nu,b_z`$ of absolute value at most one, each supported on $`O(N)`$ indices in an interval of length at most $`N^{1+\delta+o(1)}`$. Impose

```math
c\mid r,\quad \gcd(W,c)=1,\quad
\gcd(r/c,Q)=1. \tag{10}
```

We claim

```math
\left|\sum_{\nu,z\text{ satisfying (10)}}a_\nu b_z\,
e_Q(t W\overline{r/c})\right|
  \le N^{7/4+1/20+13\delta/4+o(1)}. \tag{11}
```

Group both variables by their residues modulo $`cQ_0`$. This fixes the first two conditions in (10), the unit condition at $`Q_0`$ and the phase modulo $`Q_0`$ in the Chinese remainder decomposition. In a retained pair of groups write

```math
\nu=\nu_0+c i,\quad z=z_0+c j,\quad
R_0=(dz_0-u_3\nu_0)/c,\quad Y=u_3 i,\quad Z=R_0+d j.
```

Then $`r/c=Z-Y`$. At modulus $`Q_1`$ the phase equals

```math
e_{Q_1}\big(t\overline{Q_0}\bar d
((\nu_0+c\bar u_3 Y)\overline{Z-Y}+E_0c)\big).
```

The constant phase is harmless. Thus (9) applies with $`L=Q_1`$ and $`\gcd(B,Q_1)\le |t|c`$. The norm bound is at most

```math
N^{3/4+5\delta/4+o(1)}.
```

Within the chosen residue groups, two indices of the first variable mapping to the same $`Y\bmod Q_1`$ differ by a multiple of $`cQ`$, and likewise for the second variable. Each multiplicity is therefore at most $`N^{\delta+o(1)}`$ by the interval length and $`Q\gg N`$. When the weights are summed in these residues the product of their two Euclidean norms grows by at most $`N^{\delta+o(1)}`$ by Cauchy–Schwarz. Finally sum the products of the original group norms over pairs of groups. This costs at most $`cQ_0\|a\|_2\|b\|_2\ll N^{1+\delta+1/20+o(1)}`$. These three estimates give (11).

One may insert a factor $`f(r/q)`$ with $`f`$ supported in a fixed bounded interval, of bounded supremum and total variation, even with specified values at the two endpoints. To see this, sample $`f(r/q)`$ at integer $`r`$ in a period $`T`$ centered at zero long enough to contain all values of $`r`$ on the support of the weights as well as the support of the sampled function. When these values of $`r`$ have polynomial size, we can take $`T`$ polynomial. The sum of absolute values of the normalized discrete Fourier coefficients is $`O(1+\log T)`$ by summation by parts. Indeed the coefficient at $`k\ne0`$, represented with $`|k|\le T/2`$, is $`O(1/|k|)`$ using the sum of successive differences. Each character of $`r`$ separates between $`\nu,z`$, so the cost is absorbed in the $`o(1)`$ in the exponent of (11).
