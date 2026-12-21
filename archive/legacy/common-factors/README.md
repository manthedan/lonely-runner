# Common prime factors of three rational returns

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A triple of nearby rational returns determines three integral displacements. A very large common prime factor forces most earlier prime factors of **each** displacement to be common. This holds for the original finite list at arbitrary height, including primes varying with the list.

## 1. The estimates

Take a finite set $`V`$ of positive integers with $`|V|\le C N`$, a fixed $`T>0`$, $`N>2T`$, and uniform $`t`$ modulo one. An individual return is a pair $`(v,n)`$ with $`v\in V`$, $`n\in\mathbb Z`$, $`|vt-n|\le T/N`$. Its center is $`n/v`$. We use any one real lift of $`t`$ for all returns. Different lifts give the same formulas below.

Consider any triple $`(v_i,n_i)`$ with **three distinct centers**. Write

```math
D_{ij}=\frac{v_i n_j-v_j n_i}{\gcd(v_i,v_j)},\qquad
d=\gcd_{i<j}|D_{ij}|,\qquad
\mathcal P_L=\{q\text{ prime}:L\le\log\log q<2L\}.
```

For $`a\ne0`$ let $`\omega_L(a)`$ count its prime factors in $`\mathcal P_L`$, without multiplicity. Put $`h_L=\sum_{q\in\mathcal P_L}1/q=L+o(1)`$. A prime dividing $`d`$ is called common. We have

```math
d=\frac{\gcd_{i<j}|v_i n_j-v_j n_i|}
{\gcd(v_1,v_2,v_3)}. \tag{1}
```

Indeed at a prime $`\ell`$ use an index $`r`$ minimizing $`\nu_\ell(v_r)`$. After dividing $`v_i n_j-v_j n_i`$ by $`\gcd(v_i,v_j)`$, it is a linear combination of $`D_{ri},D_{rj}`$ with coefficients integral at $`\ell`$ by expansion against row $`r`$. The two pairs with $`r`$ already give the minimum valuation on both sides of (1).

**Theorem 1.** For every sufficiently large $`L`$, outside an event of probability $`O_{C,T}(L^{-1/4})`$, simultaneously for every triple, if $`d`$ has a prime factor $`p`$ with $`\log\log p\ge16L`$, then

```math
h_L-L^{9/10}\ \le\ \omega_L(d)\
  \le\ \omega_L(D_{ij})\ \le\ h_L+L^{9/10}
  \qquad(i\ne j). \tag{2}
```

One exceptional event with the same bound works at once for $`L,2L,4L,\ldots`$. There is no bound on the largest speed, the number of returns at one center, or the size of $`p`$.

**Theorem 2.** There are absolute constants $`\delta,c>0`$ such that the probability of a triple with $`\omega_L(d)\ge1`$ and $`\omega_{L/4}(d)<\delta L`$ is $`O_{C,T}(\exp(-cL))`$. The same holds with $`L/8`$ in place of $`L/4`$.

In particular, in [subsequential triple samples](limits.md), $`d`$ stays finite precisely on the alternative of finitely many common primes. On the alternative $`d\to\infty`$ in the compactified integers, common prime counts have the full reciprocal-prime asymptotic along the dyadic blocks. There is no intermediate regime with $`d`$ escaping via moving prime factors while every fixed-prime sample remains sparse.

## 2. Proof index

1. [Projection of selected returns](projection.md) tracks the largest active valuation at each of two centers. It works with arbitrary coincidences and gives exact identities at finite $`N`$.
2. [Small windows](windows.md) bound exceptional valuation patterns and provide the fractional moments used after projection. This uses [the uniform moment estimate for distinct centers](../distinct-tails/README.md).
3. [Prime comparisons](comparison.md) give a shift estimate for the later prime average and two concentration estimates for a pair.
4. [Starting from one later prime](sparse.md) proves Theorem 2 by an exponential penalty and a small power of a sum over individual triples.
5. [Propagation to earlier primes](full.md) proves Theorem 1 by counting missed agreements in two successive projections.
6. [Finite checks](checks.md) test the exact projection, integer identities and reconstruction steps.

The projection and earlier-prime arguments are joint developments with the [companion work on prime agreement in limiting processes](../ratio-root/README.md). The proofs here use only the original finite arithmetic system. These results constrain the triples in a proposed almost cover. They do not establish that every almost cover is supported on one short grid.
