# Products on rational sets at the multiplier endpoint

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A divisibility condition on one multiplier and its exclusion on another allow both lists of frequencies to contain many points in translated arithmetic progressions. The two lists still need to avoid short progressions **starting at zero**. The proof uses an estimate for walks on a residue group times a real coordinate and a separate count for very short remaining multipliers.

## 1. Statement

Use the setup of [Product Residuals §§1–2](../product-residuals/README.md#1-hypotheses), keeping the joint high-count exclusion for roles 2 and 3. Thus

```math
P=N^{3/8+o(1)},\qquad
Y=N^{11/8+o(1)},\qquad
X=Y P,\qquad K=X P/N
```

and $`V_i\subset[Y_i/2,Y_i]`$ consists of at most $`N`$ distinct positive integers with $`1\le Y_i\le Y`$. Replace the dispersion condition by

```math
|V_i\cap g[1,N^{1+\kappa}]|<N^{1-\kappa}
  \quad(i=1,2,\quad g\in\mathbb Z_{>0})
\tag{1}
```

for fixed $`0<\kappa<.01`$. Brackets in (1) give integer indices. We make no separate dispersion assumption on $`V_3`$. Take $`0<\tau<.01`$ and use just the deterministic subtraction (2) of Product Residuals.

Allow individual multiplier lengths $`P_i=N^{3/8+o(1)}`$. Write $`\lesssim,\gtrsim,\asymp_*`$ for comparisons up to $`N^{o(1)}`$ factors, and $`[\cdot]`$ for limiting exponents to base $`N`$ after passing to subsequences.

**Theorem 1.** For some fixed $`k`$ and positive bounded open intervals $`I_1,\ldots,I_k`$ with disjoint closures in $`(0,\infty)`$ the following holds. Take fixed exponents $`d_i\in \omega I_i`$ for some $`\omega>0`$ with $`u=\sum d_i`$ sufficiently small. Use arbitrary pools of primes $`p_i\asymp_* N^{d_i}`$, with all labels in the second and third roles coprime to all primes in these pools. Write $`d=\prod p_i`$ and take weights $`|\zeta_d|\lesssim1`$. Set

```math
H_d(t)=R_1(dt;P_1/d),\qquad
B_d(t)=\sum_{b\mid d}\mu(b)R_2(bt;P_2/b),\qquad
\mathcal S(t)=\sum_d\zeta_d H_d(t) B_d(t).
```

There is a power saving

```math
\int |R_3(t;P_3)|\,|\mathcal S(t)|\,dt\le N^{-c}P/N
\tag{2}
```

eventually for some fixed $`c>0`$. As in Product Residuals one can instead impose coprimality to each $`d`$ on the respective labels in roles 2 and 3, placing $`R_3`$ inside the sum over $`d`$ and inside the absolute value.

The intervals and the upper threshold on $`u`$ can be chosen in terms of $`\kappa,\tau`$ only. The final $`c`$ may depend on the fixed exponents and the exclusions on the lists. Here and below a limiting exclusion can be imposed by uniform bounds over sequences, in which case one gets a common saving over them by subsequence contradiction.

## 2. Proof outline

1. [Small amplitudes](diagonal.md) reduces to a potential counterexample on a union of rational arcs.
2. [On the arcs](ordinary.md) removes long sums using ordinary character estimates. We obtain a short list of moduli. Its size is subpower relative to $`N`$ but possibly large compared with the product of primes.
3. [The square estimate](square.md) keeps primitive numerators until the last step of a projection. Its input and output carry both a finite residue and a real frequency.
4. [Two short multipliers](ratios.md) uses the divisibility conditions to produce a long denominator of a multiplier ratio. Large values on many inverse branches require that denominator to divide too many differences.
5. [Finite checks](checks.md) test the identities used here.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
