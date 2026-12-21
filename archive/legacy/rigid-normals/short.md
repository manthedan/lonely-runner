# Certificates at smaller coefficient heights

[Results](README.md) · [Growth](propagation.md) · [Determinants](minors.md)

## 1. Scale and statement

The argument admits a quantitative version at a moving scale. Write $`L=\log N`$ and fix $`0<\theta<1`$. Keep (2) and $`D,h\le N^B`$. Take a parameter $`T`$ satisfying

```math
L^\theta\le T\le L,\qquad
\max_i f_i\ge e^T,\qquad \max_i u_i\le e^{T/100}.
\tag{6}
```

Here $`T`$ is unrelated to a hit radius.

**Theorem 3.** For some $`c>0`$ depending only on $`\theta,B,C`$, outside total weight at most $`N^2 e^{-cT}`$ each record has at least $`e^{cT}`$ certificates, disjoint both in records and in auxiliary vertices. Each certificate has size

```math
O\left((1+L/T)^2\right).
```

The smallness assumption on $`u_i`$ in (6) is unnecessary if $`T`$ is at least a fixed positive multiple of $`L`$, by Theorem 1.

## 2. Divisor costs

Let $`k=\lfloor T/(10^4\log L)\rfloor`$. Delete records for which any $`f_i`$ has at least $`k`$ distinct prime factors. By (2), at each fixed pair the weight for this position is at most

```math
\frac1{k!}\left(\sum_{p\le N^B}\frac1p\right)^k
  \le \left(\frac{O_B(\log L)}k\right)^k\le e^{-\theta T/40000}
```

for large $`N`$. Indeed sum over squarefree products of $`k`$ primes and use the prime harmonic estimate. Also $`\log k\ge(\theta-o(1))\log L`$.

For any integer $`m`$ with $`0<|m|\le\exp(L^6)`$, the number of positive divisors with at most $`k`$ distinct prime factors is at most $`e^{T/100}`$. There are at most $`2L^6`$ choices for each prime and at most $`2L^6`$ for its exponent. Thus $`(1+4L^{12})^k`$ bounds this count.

## 3. Number of equations and heights

Let $`\epsilon=\theta/10^7`$, $`J=1+L/T`$. Suppose the total weight with no certificate of size at most $`10^5 J^2`$ exceeds $`N^2 e^{-\epsilon T}`$. Keep these records, perform the deletion of §2 and choose a role $`x`$ with $`f_x\ge e^T`$ as before. The weight left is at least $`N^2 e^{-\epsilon T}/4`$.

The proof of [the fixed slope estimate](propagation.md#1-a-fixed-slope) now bounds the load per slope by $`e^{-.99T}`$ using §2. In the growth argument, $`\rho\ge e^{-2\epsilon T}`$ for sufficiently large $`N`$. A round that returns to the first role grows the current set by at least $`\rho^2 e^{.99T}/(2 C^2)\ge e^{T/2}`$. Thus there are at most $`4J`$ rounds including stopping, since there are only $`CN`$ labels per role.

Counting the initial variable, at most two per round and one for the final averaging, there are at most $`10J`$ starting variables. A pivot chosen in averaging may always be used as a starting variable. Along the repeated single solves one therefore needs only one previous expression, followed by one equation. The simultaneous solve occurs at most once, at stopping. It joins two such chains with two more equations. In the final averaging we may use a pivot to express a second variable and add two expressions to solve for a third. The total number of equations behind any one expression is bounded by

```math
2(2\cdot 8J+2)+2\le 40J.
```

The coefficients in each expression have a common denominator and numerators of height at most $`\exp(O_B(J L))`$. For example, along a chain every step multiplies the maximum of the denominator and absolute numerators by at most $`2N^B`$. A two by two solve multiplies the two input bounds together and costs $`N^{O_B(1)}`$ more. The final sum of two expressions has the same type of product cost.

By [the basis argument](minors.md#1-the-equations-on-the-starting-variables), multiplying these bounds in determinants of size at most $`10J`$ gives a null space basis with one common denominator and all absolute entries after clearing at most $`\exp(O_B(J^2 L))`$. Indeed clear at most three expression denominators per row and use the same invertible submatrix for each free variable. This gives the same bound for the common denominator and numerators at each $`V_v`$. In particular all integers used in (5) are at most $`\exp(L^6)`$ in absolute value for sufficiently large $`N`$.

The certificate for a rank one target uses at most $`10J+(3+30J)40J\le 10^5 J^2`$ records. Omitting the $`O_C(NJ)`$ defining and basis records as targets still leaves weight at least $`N^2 e^{-10\epsilon T}`$ by the lower bound $`\rho^4 N^2/(4C^2)`$ in the growth argument.

## 4. Finishing

For a rank two record, impose $`\gcd(f_x,D_{yz})< e^{T/10}`$ and its two permutations. By §2 and (2), the cost at any given pair is at most $`e^{-.09T}`$, since the gcd is a divisor with at most $`k`$ distinct primes. As in [the determinant test](minors.md#2-divisors-at-a-pair), $`f_x`$ now lies in a list of size at most $`e^{.11T}`$ depending on $`x`$. Indeed the remaining divisor of $`d_x`$ also has at most $`k`$ distinct prime factors. Likewise for the other two lists. Including signs and all $`u_i\le e^{T/100}`$, at a fixed $`y,z`$ there are at most $`4 e^{.24 T}`$ slopes. This contradicts the retained weight by the bound $`e^{-.99T}`$ per slope.

This proves the single-certificate estimate for $`T\le L`$. The [independent coin argument](minors.md#4-many-disjoint-certificates) with $`\delta`$ replaced by $`\epsilon/6`$, $`N^\delta`$ by $`e^{\epsilon T/6}`$ and the size limit above proves the theorem since $`\log J=o(T)`$.

## 5. Actual hits

In the setting of Corollary 2 take any fixed $`\kappa,\theta>0`$ with $`\theta<1`$. On records with

```math
D,h\le N^B,\qquad h\ge\exp(L^\theta),\qquad
\max(x_1,x_2)/(x_1,x_2)\ge Nh N^\kappa,
```

the event that any $`u_i>\exp(L^{\theta/2})`$ has probability tending to zero. Indeed discard nonzero pair displacements of magnitude below $`\max(x_1,x_2)/(N L(x_1,x_2))`$ at cost $`O(1/L)`$ by the [pair bound](../prime-gap/inputs.md#1-projection-to-a-pair). The common displacement then exceeds $`N^\kappa/L`$ by the [content identity](../common-factors/README.md#1-the-estimates). Apply [Common valuation levels, Theorem 1](../relative-digits/README.md#1-the-relative-gcd). Thus outside this event we may take $`T=L^\theta/2`$ with exponent $`\theta/2`$ in Theorem 3. For uniformly integrable total scores the discarded contribution is $`o(1)`$. No exponential rate for that deletion is asserted.
