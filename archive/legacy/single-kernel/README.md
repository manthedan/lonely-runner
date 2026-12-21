# Arbitrary index colors in the presence of short relations

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

In a progression we can color the indices in any manner, for instance by recording membership in an arbitrary set of speeds. We prove the sparse first and second moment formulas with these colors in a setting allowing several short independent relations between the progression steps. The relations can be much shorter than the critical length of [the preceding result](../shorter-colors/README.md). We bound the product of the scaled lengths by a power of the shortest side. We keep a lower bound on independent relations outside their span.

## 1. Setup

Use the [presentations and observations](../ray-colors/README.md#1-setup) of the arbitrary index color theorem. In each of finitely many presentations choose a reduced basis $`B`$ in horizontal dimension $`d\ge1`$, with determinant $`1/N`$ and column lengths $`1/L_i`$ tending to zero. The matrix of unit columns and its inverse are bounded. Thus $`\prod_i L_i\asymp N`$. The linear functional $`a`$ has $`a B`$ integral. With a fixed number $`r`$ of integral offsets in a column $`h`$ the extended lattice at time $`t`$ has points

```math
(Bj,N((aBj+h^Tk)t+n),k),\qquad
(j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

Keep the principal congruence levels and arbitrary deterministic colors at the indices $`(j,k)`$ in each factor, as in the [moving frame model](../index-colors/observations.md). The colors take values in a fixed compact metrizable space and do not depend on $`n`$. Rational indices can also be colored. Write $`\mathcal O`$ for the limiting joint observation.

In a factor either prescribe no relations, or take a primitive integer matrix $`Z`$ of size $`d`$ by $`s`$, meaning its columns span a saturated lattice of rank $`s`$, with

```math
1\le s\le d-2,\qquad a B Z=0.
```

Writing $`z_i`$ for its columns in order of increasing $`M_i=|B z_i|`$, require

```math
\begin{aligned}
  &M_1\to\infty,\qquad
    \operatorname{vol}_s(BZ)\gg P:=\prod_{i=1}^s M_i,\\
  &P=o\big((\min_i L_i)^{d-s-1}\big),
\end{aligned} \tag{1}
```

where volume means the Euclidean volume of the parallelepiped spanned by the columns. The matrices and lengths may vary with $`N`$. For example in horizontal dimension three, with three sides comparable to $`N^{1/3}`$, we may prescribe a primitive relation of any diverging scaled length $`o(N^{1/3})`$.

**Stronger range.** With the [averaging argument](averages.md), one can instead take

```math
1\le s\le d-1,\qquad P\le (\min_i L_i)^{d-s-\eta} \tag{1a}
```

for any fixed $`\eta>0`$. Keep the divergence and volume assumptions in (1). In the preceding example this permits a scaled length up to $`N^{2/3-\varepsilon}`$ for any fixed $`\varepsilon>0`$. We give both proofs. The proof for (1) works directly on each regular matrix of relations. The stronger range uses the qualitative Bessel inequality of Tao and Ziegler to combine translations from several independent matrices.

Write $`c`$ for the combined integral row of all steps and offsets, of length $`b`$, and use $`L_j=1`$ in each offset position. Let $`\mathcal H\subset\mathbb Z^b`$ be the direct sum of the prescribed relation lattices in the horizontal blocks, extended by zero elsewhere. Suppose some fixed $`\delta>0`$ satisfies, for large $`N`$,

```math
z\in\mathbb Z^b,\quad cz=0,\quad
|z_j|\le\delta N L_j\ \text{for all }j
  \quad\Longrightarrow\quad z\in\mathcal H.
\tag{2}
```

This is a condition on **all** the factors together. The earlier critical-length condition is the case $`\mathcal H=0`$.

## 2. Moment formulas

Let $`W_{\mathrm{sp}}`$ be a set of at most $`N`$ positive integers with $`E_+(W_{\mathrm{sp}})=o(N^3)`$, where $`E_+`$ counts ordered solutions of $`x+y=z+w`$. At a rational center $`n/v`$ keep only the least speed having that center in $`W_{\mathrm{sp}}`$ or in a prescribed containing list. Use these winning choices throughout. At fixed $`K>0`$ allow arbitrary intervals $`I_v,J_v\subset[-K,K]`$, including empty ones, for each label. Let $`A`$ count winning hits from $`W_{\mathrm{sp}}`$ with $`N(vt-n)\in I_v`$, and $`Y`$ count ordered pairs of distinct winning hits with respective errors in the two families in order. Take uniform time modulo $`N!`$ and write $`\mu_I,\mu_J`$ for the individual means.

**Theorem.** Under the preceding assumptions, with either (1) or its extension (1a), in any joint weak limit with converging means,

```math
\mathbb E[A\mid\mathcal O]=\lim\mu_I.
```

For this estimate there is no bound on the size of the speeds. For the pair estimate additionally assume the [polynomial size and height hypotheses](../marked-pairs/README.md#1-the-result). Thus $`W_{\mathrm{sp}}`$ and every fixed bounded window of each presentation have polynomially bounded speeds, and

```math
\#\{(v,w)\in W_{\mathrm{sp}}^2:\max(v,w)/\gcd(v,w)<N^{\beta-\eta_N}\}
  =o(N^2)
```

for some $`\eta_N\downarrow0`$, with $`\beta=2.71397957871768\ldots`$ as in [Compatible branches](../branches/README.md#1-a-bound-for-weighted-triples). Then

```math
\mathbb E[Y\mid\mathcal O]=\lim\mu_I\mu_J.
```

Both conclusions allow countably many factors if the hypotheses hold on each finite subsystem.

As a consequence, [the almost-cover exclusion](../shorter-colors/README.md#6-application-to-almost-covers) holds with these assumptions on the relations in place of its relation hypothesis, still requiring polynomial bounds throughout fixed windows. Indeed the two formulas supply the moment estimates needed by [the general avoidance argument](../conditional-gap/README.md#3-conditional-moments). On each fixed finite approximation the index colors can record membership, any further common speed cutoff, and the bins for the scaled shift as there. Passing to a common speed prefix changes none of (1)–(2). The same progression avoidance input applies since these are still selections in bounded windows.

## 3. Proof map

1. [Transverse integer directions](geometry.md) controls the lattice available for changing one index while keeping a second index and several relations fixed.
2. [Sampling frames with prescribed relations](frames.md) unfolds the uniform law of phases satisfying just the prescribed relations. The horizontal index matrix $`T=(J,H)`$ of a frame now obeys $`JW=Z`$ for an auxiliary integer matrix $`W`$. We compare the total contribution of the regular matrices $`W`$ with the ordinary Haar mass.
3. [Cancellation on a line](colors.md) uses Cauchy–Schwarz inside each affine matrix class. A term orthogonal to nilmanifold tests cancels whenever its argument has no proportional counterpart.
4. [Passage to the actual phases](transfer.md) applies the smoothing and prime moment arguments, now on the subtorus determined by the prescribed relations.
5. [Averaging over relation matrices](averages.md) proves the extension (1a) by enlarging the range of increments at the distinguished index.

## 4. Arithmetic checks

The [standard-library script](check_kernel.py) checks 480 constrained frame changes with complementary minors, 23,338 pairs of residue matrices satisfying $`JW=Z`$ and 2,300 translated square identities, including the exact multiset sums and Parseval identities used for the averaged directions. These tests illustrate the finite identities. The limiting estimates rely on the proofs above.

```sh
python3 -IB check_kernel.py
```
