# Marked harmonic triples at exponent $`3/8`$

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We give an asymptotic formula for a weighted sum over integer vectors $`m`$ perpendicular to triples of speeds. A product of primes divides one coefficient and is coprime to a second. No restriction on the common divisor of the three coefficients is needed.

## 1. The formula

Take $`N\to\infty`$. Use $`\lesssim,\gtrsim,\asymp_*`$ for comparisons up to $`N^{o(1)}`$ factors and $`[\cdot]`$ for limiting exponents in base $`N`$ after passing to subsequences. Assume

```math
H=N^{3/8+o(1)},\qquad P_i\asymp_*H,\qquad
1\lesssim h_i\lesssim H,\qquad Y_i=N h_i,
```

with at least two $`h_i\asymp_*H`$. Let $`V_i\subset[Y_i/2,Y_i]`$ consist of at most $`N`$ distinct positive integers. Use smooth complex profiles $`\psi_i`$ with every fixed derivative bounded by a subpower, supported in a common fixed compact subset of $`\mathbb R\setminus\{0\}`$.

For fixed $`0<\kappa<.01`$, call a role ordinary if no grid $`g[1,N^{1+\kappa}]`$, $`g`$ a positive integer, contains at least $`N^{1-\kappa}`$ of its labels. All grid indices are integral. A collection of roles has the plane exclusion if no progression

```math
\{a s+b t:\ |s|\le I,\ |t|\le J\},\qquad
(2I+1)(2J+1)\le N^{1+\kappa}
\tag{1}
```

with integral steps, nonnegative integer lengths and integer indices contains at least $`N^{1-\kappa}`$ labels in each role of the collection.

Require roles 1 and 2 ordinary and either of the following conditions.

* **O.** Role 3 is ordinary and roles 2,3 have the plane exclusion.
* **G.** Role 3 is contained in one grid $`g[1,N^{1+o(1)}]`$ and all three roles together have the plane exclusion.

Let $`c(\mathbf v)`$ be an average of products $`\prod_i c_{i,v_i}`$ with individual coefficients of size $`\lesssim1`$. On its support require $`(v_i,v_j)\lesssim1`$ for all $`i\ne j`$, using parentheses for gcd. This support condition concerns only the averaged coefficients.

**Theorem 1.** There exist a fixed $`k`$, bounded open intervals $`I_1,\ldots,I_k`$ with disjoint closures inside $`(0,\infty)`$, and $`u_*>0`$, depending at most on $`\kappa`$. For any fixed exponents

```math
d_i\in\omega I_i,\quad \omega>0,\qquad
u=\sum_i d_i\le u_*,
```

form products $`d=\prod_i p_i`$ of primes $`p_i\asymp_* N^{d_i}`$, with arbitrary weights $`|\zeta_d|\lesssim1`$. Then for some $`c_*>0`$,

```math
\begin{aligned}
  &\frac{N}{H}\,\frac1{N^3}
    \sum_{\mathbf v\in V_1\times V_2\times V_3}
    c(\mathbf v)\!
    \sum_{\substack{m\in\mathbb Z^3\\m\cdot\mathbf v=0}}
    \prod_i\psi_i(m_i/P_i)
    \sum_{\substack{d\mid m_1\\ (d,m_2 v_2 v_3)=1}}\zeta_d\\
  &\qquad=\frac1{N^3}\sum_{\mathbf v}
    c(\mathbf v)\,(v_1,v_2,v_3)\,\mathcal K(\mathbf v)
    \sum_{(d,v_2 v_3)=1}\zeta_d\frac{\varphi(d)}{d^2}
    +O(N^{-c_*}).
\end{aligned}
\tag{2}
```

Here $`\varphi`$ is Euler's totient, we use the Fourier transform with exponent $`-2\pi i x s`$, and

```math
\mathcal K(\mathbf v)=\frac{\prod_i P_i}{H^3}
\int_{\mathbb R}\prod_i
\widehat\psi_i\!\left(-\frac{v_i P_i}{N H^2}s\right)ds.
```

The power saving can depend on the fixed exponents and data. It can be taken uniform over families specified by common bounds above. One can use prime pools varying over $`p_i`$ for which the exponents stay in a fixed compact subset of the allowed open region, by dyadic partition and subsequence compactness. More precisely every accumulation point of the tuples of exponents must be in the region with $`u\le u_*`$. There are only logarithmic factors from such partitions and the separated intervals assure unique factorization on each product block.

## 2. Proof

* [Unequal angular parameters](angles.md) records the high-count implications needed when the lengths of the lists can reach exponent $`11/8`$.
* [Expansion](expansion.md) applies [Rational Products](../rational-products/README.md) to three residuals. Every other term can be treated separately for each prime product and its divisors. Here the subpower calculation is a proof by contradiction as the **total exponent** of the product tends to zero.
* [One central term](single.md) proves the reduction to arcs from a grid in role 3.
* [The signed comparison](grid.md) retains all reduced numerators on a grid arc until after return to short remaining multipliers.
* [Finite checks](checks.md) test the arithmetic identities.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
