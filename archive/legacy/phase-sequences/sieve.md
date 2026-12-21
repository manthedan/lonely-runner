# Counting pullbacks and their sums

[Subproducts](sums.md) · [Application](pullback.md)

## 1. A finite measure on a dual lattice

Let $`T\to\infty`$ and let $`\mathcal M`$ be a lattice of fixed rank $`r`$ in $`\mathbb R^r`$ with shortest length at least $`T^a`$ for some fixed $`a>0`$. Write $`D=\operatorname{covol}(\mathcal M)`$ and let $`\mathcal M^*`$ be its dual. Use constants

```math
0<\kappa<a/20,\qquad 0<\delta<\kappa/10.
```

Choose $`L,Y`$ as in [the subproduct bound](sums.md#1-statement) with

```math
(\delta/e)\log T\le L\le\delta\log T.
```

Let $`\mathcal P`$ be any sublist of the primes $`Y<p\le\exp L`$, with omitted reciprocal sum at most one. For each $`p\in\mathcal P`$ take a surjective homomorphism $`\pi_p:\mathcal M^*\to\mathbb F_p`$, using additive groups. Write

```math
R(v)=\{p\in\mathcal P:\pi_p(v)=0\},\qquad
Z=\prod_{p\in\mathcal P}(1+1/p)\asymp L/\log Y.
```

The last comparison is by Mertens' estimate. For a prime set $`F`$ put $`P_F=\prod_{p\in F}p`$.

**Lemma 2.** Fix $`B,C>0`$ and use only rows $`v\in\mathcal M^*`$ satisfying

```math
|v|\le B,\qquad P_{R(v)}\le T^\kappa,\qquad
R(v)\text{ satisfies (3) with constant }C. \tag{7}
```

For any positive measure $`g`$ on these rows with

```math
g(v)\le\frac{2^{|R(v)|}}{D Z} W(R(v)), \tag{8}
```

where $`g(v)`$ denotes a point mass, we have for $`M\ge1`$

```math
\sum_{v:W(R(v))>M}g(v)\ll 1/M,\qquad
\|g_0*g_0*g_0\|_\infty\ll M^3/D, \tag{9}
```

where $`g_0`$ is the restriction to $`W(R(v))\le M`$. Convolution is on the discrete group of rows. Constants may depend on all fixed parameters, and a fixed factor in (8) is allowed by scaling.

## 2. Lattice counts

Use a fixed nonnegative smooth compactly supported majorant of the ball of radius $`B`$, and one in the product of two copies. With either weight, write $`c_f`$ for its integral and $`k=1,2`$ for the number of rows. Under congruences given jointly modulo $`b\le T^{3\kappa}`$, the weighted count in $`(\mathcal M^*)^k`$ is

```math
D^k \sigma(c_f+o(1)), \tag{10}
```

where $`\sigma`$ is the exact fraction of residue classes passing. Indeed on each class Poisson summation gives the main term $`D^k c_f/b^{kr}`$, and the shortest length of the nonzero summation lattice vectors on the transform side is at least $`T^a/b`$. Rapid decay and packing therefore give this estimate with error $`O_A(T^{-A})`$ in the parentheses for every fixed $`A`$, uniformly in the class. Adding the errors gives the same relative estimate. This is the argument of [Short vectors §2](../phase-siegel/short.md#2-many-simultaneous-congruences) at an arbitrary power threshold.

We need for each $`F\subseteq\mathcal P`$ with $`P_F\le T^\kappa`$

```math
\#\{v:|v|\le B,\ R(v)=F\}\ll
D\prod_{p\in F}\frac1p
\prod_{p\in\mathcal P\setminus F}(1-1/p). \tag{11}
```

Here is the elementary upper sieve. Put $`\mathcal Q=\mathcal P\setminus F`$ and use divisors $`d\mid P_{\mathcal Q}`$ with $`d\le T^\kappa`$. On rows satisfying all tests in $`F`$ majorize the indicator of no further hits by

```math
\left(\sum_{d\mid P_{R(v)}}\lambda_d\right)^2,
  \qquad\lambda_1=1,
```

where only the specified divisors are used. The main term after expansion and (10) is $`D c_f/P_F`$ times

```math
\sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}
  =\sum_s\varphi(s)y_s^2,\qquad
y_s=\sum_{d:\ s\mid d}\lambda_d/d.
```

Here $`[d,e]`$ denotes least common multiple, $`\varphi`$ Euler's totient and $`s`$ uses the same divisors. We used the independence of the test residues by the Chinese remainder theorem. With $`\mu`$ the Möbius function take

```math
G=\sum_s 1/\varphi(s),\qquad
y_s=\mu(s)/(G\varphi(s)).
```

By inversion this gives $`\lambda_1=\sum_s\mu(s)y_s=1`$ and $`|\lambda_d|\le d`$. The quadratic form equals $`1/G`$. All moduli in (10) are at most $`T^{3\kappa}`$ and the total loss from its errors is negligible even after summing polynomially many polynomial coefficients.

We have $`G\ge\frac12\prod_{p\in\mathcal Q}(1-1/p)^{-1}`$. Indeed after normalization the full product has independent inclusions with probabilities $`1/p`$.
The expected logarithm of the resulting product is at most $`\sum_{p\le \exp L}(\log p)/p\le L+O(1)`$, so Markov gives the bound. This proves (11).

## 3. The two estimates

Weight (11) by $`2^{|F|}/(DZ)`$. The resulting bound is a fixed constant times the probability of $`F`$ under independent inclusions of rates $`2/(p+1)`$ for $`p\in\mathcal P`$. This law is dominated up to a bounded factor by the full law in Lemma 1 on sets omitting $`p\notin\mathcal P`$. Indeed omitting those primes costs a bounded factor by the reciprocal bound.
It follows that the mass in (9) is $`O(\mathbb E[1_\mathcal G W(F)^2]/M)`$ by (8), hence $`O(1/M)`$ by Lemma 1.

Fix the sum $`v_1+v_2+v_3=u`$. If $`u\notin\mathcal M^*`$ the convolution vanishes. Otherwise apply the bound (8) with $`W`$ replaced by $`M`$. Expand each $`2^{|R(v_i)|}`$ as a sum over divisors $`b_i`$ of $`P_{R(v_i)}`$. By (7) we retain only $`b_i\le T^\kappa`$. For each triple of divisors, drop all other tests except the bounds on the first two rows and the three required divisibilities. Apply (10) in two rows with modulus $`[b_1,b_2,b_3]\le T^{3\kappa}`$.

We may now remove the size cutoffs in the sum of the residue fractions. At each $`p`$ this sum contributes the expected product

```math
\prod_{i=1}^3(1+1_{\{\pi_p(v_i)=0\}})
```

under two uniform independent residues and the third fixed by $`u`$. It is at most $`1+3/p+4/p^2`$, since each pair is independent uniform. The product of these bounds is $`O(Z^3)`$. Thus the convolution is

```math
\ll (M/(D Z))^3 D^2 Z^3,
```

as required. Bounding twofold sums instead would allow the two residues to agree up to sign at every prime, with no pair independence.
