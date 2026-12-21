# Independence of colored progression factors

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Consider several progressions observed at the same random time. We allow a separate arbitrary selection on every layer of each progression. We give conditions for the limiting observations, including the selections, to be independent across progressions. The short-relation tests are imposed on each progression separately. The argument uses [one-factor cancellation](one.md) and extends the [information argument for grids](../grid-independence/entropy-shifts.md) to arbitrary horizontal ranks.

## 1. Presentations

Take finitely many [presentations](../progressions/bases.md#1-presentations), noncomparable in pairs on every subsequence. In factor $`i`$, temporarily suppress $`i`$. Let $`d\ge1`$ denote the horizontal dimension, $`D=d+1`$, and $`r\ge0`$ the number of offsets. Fix these dimensions. Use a reduced horizontal basis $`B`$ of determinant $`1/N`$ with column lengths $`1/L_j\to0`$, the matrix of unit columns and its inverse bounded. In particular $`\prod L_j\asymp N`$. Take a real row $`a`$ with $`aB`$ integral and an integral column $`h`$ of length $`r`$. The extended lattice at time $`t`$ has columns

```math
M_N(t)(j,n,k)=(Bj,N((aBj+h^T k)t+n),k),
  \qquad (j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

Use time uniform modulo $`N!`$. Observe all principal congruence levels and a deterministic color of each original index $`(j,k)`$ in a compact metrizable space. The colors can vary with $`N`$ and do not use $`n`$. We allow colors at rational indices too, in the [moving frame convention](../index-colors/observations.md). Write $`\mathcal O_i`$ for this observation in a joint limit.

In each factor check the following conditions on the horizontal presentation alone and, separately, with one offset $`h^T k_0`$ for each fixed primitive vector $`k_0\in\mathbb Z^r`$. Call these the **restrictions** of the presentation. The choice of condition and constants may depend on the fixed restriction. We do not test relations involving several offsets with growing coefficients.

Each restriction must satisfy one of the next two conditions, using $`h`$ temporarily for its offset data.

**Critical length, possibly with prescribed relations.** Let $`c=(aB,h^T)`$ and extend the $`L_j`$ by ones at offset positions. For some constant $`\delta>0`$ and all large $`N`$ require

```math
z\in\mathbb Z^{d+r},\quad cz=0,\quad
|z_j|\le\delta N L_j\text{ for all }j
  \quad\Longrightarrow\quad z\in\mathcal H.
```

One can take $`\mathcal H=0`$. Alternatively take the prescribed horizontal relation lattice of [Short relations §1](../single-kernel/README.md#1-setup), extended by zeros on the offsets. Thus it has a basis $`(z_i,0)`$, $`1\le i\le s\le d-1`$, with $`aB z_i=0`$, spanning a saturated integer lattice. Require

```math
M_i=|B z_i|\to\infty,\qquad
\operatorname{vol}_s(Bz_1,\ldots,Bz_s)\gg P=\prod_i M_i,\qquad
P\le(\min_j L_j)^{d-s-\eta}
```

for some fixed $`\eta>0`$, taking the minimum over the horizontal positions. When $`d=2,s=1`$ one can use $`P=o(\min(L_1,L_2))`$ instead.

**One translated progression.** For $`d=r=1`$ put $`g=aB\ne0`$. Require only

```math
Q=\max\left(\frac{|g|}{\gcd(g,h)},\frac{|h|}{N\gcd(g,h)}\right)
  \longrightarrow\infty.
```

Thus there is no nonzero relation at bounded scaled length $`|(Bj,k)|`$ in an individual factor. Indeed a bounded layer vector can be fixed on a subsequence and is zero or a fixed multiple of a primitive vector. Now use the volume bound on the prescribed basis or the primitive relation in the translated case. In particular for $`d=1`$ with **any** fixed number of offsets, absence of bounded scaled relations is both necessary and sufficient for the conditions of this section once noncomparability is given.

## 2. Joint observations

**Theorem 1.** In every joint limit the $`\mathcal O_i`$ are mutually independent. In particular for bounded continuous tests $`F_i`$ on the colored observation spaces,

```math
\mathbb E_t\prod_i F_i(\mathcal O_{i,N}(t))
  -\prod_i\mathbb E_t F_i(\mathcal O_{i,N}(t))\to0.
```

One can also use bounded-window events at continuity sets, including hits and avoidance for arbitrary index subsets.

More precisely one can extend a limiting law by countably many fixed-complexity polynomial nilmanifold observations, including any prescribed ones. Given these data and all ordinary frames with levels, colors on distinct rational lines within and across factors are mutually independent, with conditional laws determined by the data in their own factor. Here the ordinary frames are used to specify the lines and their coordinates. On one line take the joint color of all rational multiples. The assertion for prescribed positions in fixed charts extends by countable partition to ordinary-measurable positions.

## 3. Outside counts

Use the hypotheses of Theorem 1. Take at most $`N`$ distinct positive integer speeds $`W`$. Retain only centers won by a speed in $`W`$, electing the least speed at each rational center in $`W`$ or in a prescribed containing list. The election precedes all interval restrictions. At a retained center $`n/v`$ test

```math
N(vt-n)\in I_v
```

for deterministic intervals $`I_v\subseteq[-K,K]`$ with $`K`$ fixed. Write $`X_N`$ for the count. Its mean is $`\mu_I=N^{-1}\sum_{v\in W}\omega_v |I_v|`$ with $`\omega_v`$ the fraction of centers won by $`v`$. For two such families $`I_v,J_v`$, let $`Y_N`$ count ordered pairs of distinct winning hits, using $`I_v`$ at the first and $`J_w`$ at the second. Take limits of the means on the subsequences in use. Put $`\mathcal O=\bigvee_i\mathcal O_i`$.

**Theorem 2.** Suppose for each factor and every fixed positive integer $`C`$,

```math
\left|W\cap
  \left\{\frac{a B j+h^T k}{s}:\ |Bj|+|k|\le C,\
j\in\mathbb Z^d,\ k\in\mathbb Z^r,\ 1\le s\le C,\ s\in\mathbb Z\right\}
\right|=o_C(N). \tag{1}
```

Then in every joint limit

```math
\mathbb E[X\mid\mathcal O]=\lim\mu_I.
```

There is no height or additive energy condition in this assertion.

**Theorem 3.** Suppose $`W`$ has additive energy $`o(N^3)`$, so in particular (1) holds. Suppose also that $`W`$ and the speeds of every fixed observation window are polynomially bounded in $`N`$, and

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)<N^{2.702-\eta_N}\}=o(N^2)
```

for some $`\eta_N\downarrow0`$. Then in every joint limit

```math
\mathbb E[Y\mid\mathcal O]=\lim\mu_I\mu_J.
```

This uses [the weighted exponent 2.702](../ordered-slots/README.md#1-weighted-triples). Both moment assertions hold for countably many factors if their hypotheses hold for every finite subfamily.

For example, take arbitrary selections in finitely many progressions $`g_i(K_i+[C N])`$, where $`K_i`$ are positive integers with $`K_i/N\to\infty`$. Assume the steps have pairwise diverging reduced ratios. Thus Theorem 1 gives independence of all the marked observations, and Theorem 2 gives a conditional first moment for any outside list satisfying (1). This permits joint relations even between the steps alone, for instance three steps $`n,n+1,2n+1`$ with $`n\to\infty`$.

## 4. Proof and checks

1. [Cancellation in one factor](one.md) obtains a horizontal shear by an actual translation of time. Averaging it transfers cancellation on one line from a comparison measure to the given system.
2. [Combining the factors](merge.md) proves Theorem 1. Many integer dilations give distinct lines at a target position. Every other requested position repeats its horizontal value at many dilations by exchanging primes of comparable size.
3. [The count argument](moments.md) verifies the inputs for the first and second moment proofs, including the rational-window condition and the shift argument with prescribed relations.

Run the finite diagnostics with

```sh
python3 -IB check_factors.py
```

[The script](check_factors.py) checks 15,750 shear identities, 150 conditional row probabilities, 19,800 target positions and 62,544 exchanges of comparable primes. These are finite examples of individual steps. The limiting claims are proved in the chapters above.
