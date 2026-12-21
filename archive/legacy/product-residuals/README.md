# Transverse products at multiplier exponent 3/8

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We estimate a cubic integral of smooth sums, with the most concentrated rational contributions removed separately. In the first sum a product of primes must divide a multiplier. In the second sum **all** these primes are excluded from the multiplier. The proof uses [Projective digits](../product-branches/README.md) with several different groups of exponents. The extra conditions on the lists concern the second and third roles only.

## 1. Hypotheses

Let $`N\to\infty`$. Use $`[\cdot]`$ for limiting exponents in base $`N`$, after taking subsequences as needed, and $`\lesssim,\gtrsim,\asymp_*`$ for comparisons up to uniform $`N^{o(1)}`$ factors. Take

```math
[P]=3/8,\qquad [Y]=11/8,\qquad 1\le Y_i\le Y,
  \qquad X=Y P,\qquad K=X P/N.
```

Take three lists $`V_i\subseteq[Y_i/2,Y_i]`$ of at most $`N`$ distinct positive integers. Assume two exclusions.

* **Dispersion.** For a fixed $`\kappa>0`$, assume $`Y_3\ge N^{1+\kappa}`$ and no translated arithmetic progression of length at most $`N^{1+\kappa}`$ contains $`N^{1-\kappa}`$ members of $`V_3`$.
* **Joint high counts.** Use any $`W`$ with $`.37\le[W]\le3/8`$ and any $`A\le W`$ with $`[A]>0`$. Count hits $`|vt-n|\lesssim1/W`$ with an integer $`n`$ in a common lift of time. In each role delete every hit at one of its most populated centers $`n/v`$. Require that no subsequence has

```math
\Pr\big(\text{at least }\gtrsim NA/W\text{ hits remain in each of }V_2,V_3\big)
\gtrsim W/(N A^3).
\tag{1}
```

Here $`\Pr`$ is Lebesgue probability in $`t\bmod1`$. More precisely, this excludes (1) with any subpower factors in the widths, lower bounds on counts and probability. For the lemma one may use (1) as stated, independently of its potential sources.

Use coefficients $`|c_{i,v}|\lesssim1`$ and smooth complex profiles $`\psi_i`$ supported in a common fixed compact subset of $`\mathbb R\setminus\{0\}`$ with all fixed derivatives bounded by subpower factors. Put

```math
F_i(s)=N^{-1}\sum_{v\in V_i}c_{i,v}e(vs),\qquad
G_i(z;W)=\sum_{m\in\mathbb Z}\psi_i(m/W) F_i(mz),
  \qquad e(t)=\exp(2\pi i t).
```

The following rule defines a residual $`R_i=G_i-Z_i`$ at any scale $`W`$ in use. Fix $`0<\tau<.01`$. If there is a reduced $`a/q`$ with

```math
q\le (Y_i/N) W N^\tau,\qquad
\|z-a/q\|\le N^\tau/(Y_i W),
\tag{2}
```

take $`Z_i`$ to be the part of $`G_i`$ with $`q\mid v`$. Otherwise use zero. The fraction, when present, is unique modulo one by spacing, since $`Y_i W/N^2\le N^{-.25+o(1)}`$. We may also use the smaller in modulus of the resulting residual and $`G_i`$, with a fixed tie rule.

## 2. Product of primes

**Theorem 1.** For some fixed $`k`$ and positive bounded open intervals $`I_1,\ldots,I_k`$ with disjoint closures in $`(0,\infty)`$ the following holds. Use any fixed exponents

```math
d_i\in\omega I_i,\qquad \omega>0,\qquad
u=\sum_{i=1}^k d_i\le .001.
```

For each position take any set of primes $`p_i\asymp_*N^{d_i}`$. Assume that all the labels of $`V_2,V_3`$ are coprime to all the primes. Form the products $`d=\prod_i p_i`$ with complex weights $`|\zeta_d|\lesssim1`$, allowing zero. Then for some fixed $`\eta>0`$ we have

```math
\int_{\mathbb T}|R_3(t;P)|\,
  \left|\sum_d\zeta_d R_1(dt;P/d)
\sum_{b\mid d}\mu(b)R_2(bt;P/b)\right|\,dt
  \le N^{-\eta} P/N
\tag{3}
```

eventually, where $`\mu`$ is the Möbius function.

The intervals are chosen for the hypotheses on the lists. More explicitly they can be fixed depending only on $`\kappa,\tau`$. For a given choice of exponents the power saving can depend on the data in (1) and the other asymptotic hypotheses. The exclusion (1) is preserved on sublists. For a variant without the coprimality assumption, place $`R_3(t;P)`$ inside the sum over $`d`$ and inside the absolute value. Use in both the second and third roles only labels coprime to $`d`$, with the deterministic rule in (2). The same bound holds. See [the reduction](reduction.md#1-randomly-selected-lists).

Replacing $`R_i`$ by $`G_i`$ in the integrand would implement the indicated restrictions on the multipliers. This theorem estimates the residual expression. Contributions from the subtracted terms require separate treatment.

## 3. Proof guide

1. [Residual estimates](reduction.md) reduces to bands of comparable amplitudes. We treat prime sets and all profile bounds as fixed in scale while taking $`N\to\infty`$.
2. [A graph estimate](paths.md) uses the primitive integer equation of a walk at every intermediate step. It handles very small exponents with losses relative to the multiplier product.
3. [The transverse test](transverse.md) uses that estimate and a planar moment to force the exponent of the third amplitude to be a fixed positive fraction of $`u`$.
4. [Projecting hits](projection.md) changes the row scale to one at which the contact count is relatively largest. The no-joint-event assumption is used at equality.
5. [Counting subsets](branches.md) gives the incompatible system of [Projective digits, Theorem 2](../product-branches/README.md#2-simultaneous-bounds).
6. [Finite checks](checks.md) test the reductions.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
