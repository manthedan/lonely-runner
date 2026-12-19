# Integral evaluations

[Main results and proof index](README.md)

## 1. Common divisors in a box

Let $`P_1,\ldots,P_s`$ be integral polynomials in $`k`$ variables, with $`k,s`$ and the degrees bounded and coefficients of polynomial magnitude in $`N`$. Suppose their gcd in $`\mathbb Q[x_1,\ldots,x_k]`$ is one, and the gcd of all their coefficients together is one. Take a product of intervals of integers starting at zero, each of length between $`N^\delta`$ and $`N^A`$ for fixed $`A,\delta>0`$.

**Lemma.** For each fixed $`\eta>0`$ the fraction of points at which some $`m\ge N^\eta`$ divides all $`P_l(x)`$ is bounded by a negative power of $`N`$, uniformly for these bounds.

We use two elementary observations. A nonzero polynomial of bounded degree has zeros on at most $`O(N^{-\delta})`$ of the box, by fixing all variables but one and inducting on a nonzero coefficient. Also a nonzero integer of polynomial magnitude has $`N^{o(1)}`$ divisors. For instance take any $`\epsilon>0`$, use $`a+1\le p^{a\epsilon}`$ on all sufficiently large primes and pay a power of $`\log N`$ on the others.

Suppose along a sequence there is a dense exceptional subset, and induct on $`k`$, the case of no variables following from the coefficient gcd. Write $`x=(x',t)`$. Over $`\mathbb Q(x')[t]`$ the polynomials have gcd one by Gauss's lemma. Hence there are integral polynomials $`L_l(x',t)`$ and a nonzero integral polynomial $`R(x')`$ such that

```math
\sum_l L_l(x',t)P_l(x',t)=R(x').
```

These degrees are bounded and all coefficients of polynomial magnitude. Indeed iterated univariate Euclidean algorithms over the coefficient field give a bounded number of rational operations, then clear denominators.

There is a dense set of prefixes $`x'`$ with $`R(x')\ne0`$ and a dense exceptional subset of their last fiber, by averaging and the zero count. All possible common divisors at this prefix divide $`R(x')`$, so one $`m=m(x')\ge N^\eta`$ works throughout a dense subset of that fiber. For $`D`$ bounding the degrees, choose $`D+1`$ such entries in an interval of length $`N^{o(1)}`$. This is possible by partitioning into intervals of length a sufficiently large constant times the reciprocal of the density. The nonzero Vandermonde determinant $`V`$ on them has absolute value $`N^{o(1)}`$. Every coefficient in $`t`$ of every $`P_l(x',t)`$ is therefore divisible by

```math
m/\gcd(m,V)\ge N^{\eta-o(1)}.
```

But this family of coefficient polynomials in $`x'`$ has both gcd properties. The induction hypothesis with exponent $`\eta/2`$ gives a contradiction on the dense prefix set.

## 2. Proof of Theorem 1

Apply the lemma to each pair $`P_i,Q_i`$ in [the row construction](digits.md#3-application-by-rows). The digit box has size $`N^{1+o(1)}`$ and different columns have different parameters. For each fixed positive exponent, edges above that threshold for the gcd have total size at most $`N^{2-\epsilon}`$ for some $`\epsilon>0`$. By sending the exponent to zero sufficiently slowly, a dense family remains with

```math
\big(P_i(x_j),Q_i(x_j)\big)
  =g_{ij}\big(B_{ij},C_{ij}\big),\qquad
0<|g_{ij}|\le N^{o(1)}.
```

Fix a single signed value $`g`$ by pigeonholing on this family. The matrices with entries $`P_i(x_j)/g`$ and $`Q_i(x_j)/g`$ on the entire product have bounded rank over the rationals by expanding into the bounded list of monomials. They complete the prescribed integral pairs on a dense set. The [quadratic lifting theorem for bounded rank](../marker-lifts/README.md#1-statement) proves [Theorem 1](README.md#1-the-statements) on a further dense subset of these same edges.
