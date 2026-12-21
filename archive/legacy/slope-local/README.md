# The first two conditional moments for sparse speeds

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Record the lattices describing the returns of a family of arithmetic progressions, with offsets and finite congruence data. For a sparse set of speeds, count the hits at different centers. We prove that the first two factorial moments of this count in the limit are unchanged by conditioning on the recorded lattices. The speeds and progression coefficients may grow arbitrarily fast. The proof deals in particular with the case where, after division by a common factor, the speeds are just above the length scale of the progression.

## 1. Statement

Let $`N\to\infty`$ and let $`W_N`$ be a set of at most $`N`$ distinct positive integers with

```math
E_+(W_N)=\#\{(v_1,v_2,v_3,v_4)\in W_N^4:v_1+v_2=v_3+v_4\}=o(N^3).
```

Equivalently $`W_N`$ meets each generalized arithmetic progression of fixed rank and volume $`O(N)`$ in $`o(N)`$ elements, uniformly at fixed bounds, by [separation of the speeds](../progressions/README.md#1-separating-the-speeds).

At a center $`m/v`$ elect the least speed admitting it, in $`W_N`$ or in a prescribed containing list. Keep the election when restricting labels or errors. Write $`\omega_v`$ for the fraction of numerators modulo $`v`$ elected at $`v`$. For two families of intervals $`I_v,J_v\subset[-K,K]`$, possibly empty, varying with $`v,N`$ and with $`K`$ fixed, let $`X_I`$ count elected hits in $`W_N`$ satisfying $`N(vt-m)\in I_v`$. Write $`Y_{I,J}`$ for the count of ordered pairs of elected hits at different centers for the two interval families in order, and put

```math
\mu_I=N^{-1}\sum_{v\in W_N}\omega_v|I_v|,\qquad
\mu_J=N^{-1}\sum_{v\in W_N}\omega_v|J_v|.
```

Take uniform time $`t`$ modulo $`N!`$. Use the [ordinary observations](../progressions/bases.md#observations) on any finite or countable family of presentations with pairwise noncomparable bases on every further subsequence, in the sense of [Bases (1)](../progressions/bases.md#1-presentations). Each factor has fixed dimensions $`d\ge1`$, $`r\ge0`$, a matrix $`B`$ tending to zero with determinant $`1/N`$, a real row $`a_*`$ with $`b=a_*B`$ integral and a column $`h`$ of $`r`$ integer offsets. Its extended lattice consists of

```math
(Bj,N((b j+h^\top k)t+n),k),\qquad
(j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

Eventually on each fixed bounded range of $`(Bj,k)`$, the speed $`b j+h^\top k`$ vanishes only at $`(j,k)=0`$. The observation $`Z_N`$ consists of these ordinary lattices with offsets and all fixed principal congruence levels. Its limit $`Z`$ has the product Haar law.

**Theorem 1.** For every bounded continuous test $`F`$ of finitely many factors and levels,

```math
\begin{aligned}
  \mathbb E[X_I F(Z_N)]&=\mu_I\,\mathbb E F(Z_N)+o(1),\\
  \mathbb E[Y_{I,J} F(Z_N)]&=\mu_I\mu_J\,\mathbb E F(Z_N)+o(1).
\end{aligned} \tag{1}
```

The counts in (1) are uniformly integrable. In every joint weak limit in which the means converge, denoting the limiting counts by the same letters, we have

```math
\mathbb E[X_I\mid Z]=\operatorname{Var}(X_I\mid Z)=\lim\mu_I,\qquad
\mathbb E[Y_{I,J}\mid Z]=\lim\mu_I\mu_J.
```

This removes the height conditions in [Conditional second moments](../joint-moments/README.md#1-statement) and the tail hypothesis in [A tail criterion](../cusp-pairs/README.md#1-statement). The [ordinary grid theorem](../grid-witness/README.md#2-conditional-second-moments) uses only sparsity on progressions of rank one when all horizontal dimensions are one. Formula (1) concerns ordinary observations. It leaves open arbitrary selection marks and the full conditional distribution of $`X_I`$. It requires no covering hypothesis and does not settle the exact Lonely Runner conjecture.

## 2. The remaining scale

Consider one linear factor of horizontal dimension $`d\ge2`$, with $`b=a_* B`$, $`\gamma=\gcd(b)`$ positive. Let

```math
\begin{gathered}
M=N X,\quad X\to\infty,\quad X=N^{o(1)},\qquad
\|a_*\|\le M,\quad \gamma=o(X),\\
V\subseteq [M/C,CM]\cap\mathbb Z,\quad
|V|\le N,\qquad E_+(V)=o(N^3),
\end{gathered}
```

where $`C\ge1`$ is fixed. Assume

```math
\begin{aligned}
  (v,\gamma)&\le X^{o(1)}\quad\text{uniformly on }V,\\
  (v,w)&\le X^{o(1)}\quad\text{uniformly outside }o(N^2)
    \text{ pairs among those with }(v,w)\le X^2.
\end{aligned} \tag{2}
```

Use uniform time modulo one. Elect within $`V`$ and let $`A_q`$ count winning hits of radius $`1/(qN)`$ in phase, with $`q\ge1`$ real. Put

```math
\mathcal L(t)=\{(Bj,qN((b j)t-n)):j\in\mathbb Z^d,\ n\in\mathbb Z\},
```

and write $`S_q(R)`$ for the event that this lattice has a nonzero vector of norm at most $`R`$.

**Theorem 2.** For all fixed $`R,K>0`$,

```math
\lim_{q\to\infty}\limsup_N
q^2\,\mathbb E\left[(A_q)_2\,\mathbf1_{\{A_q\le K\}}\,
  \mathbf1_{S_q(R)}\right]=0, \tag{3}
```

where $`(a)_2=a(a-1)`$.

## 3. Proof index

First work in horizontal dimensions at least two. The [reduction to exponent one](../slope-flags/README.md#1-results) supplies, from any failure of the second formula in (1), a single normalized linear factor and list as in §2, except for (2). The failure holds with the common interval $`[-1,1]`$ and the internal election on this list.

1. [Comparing the individual scales](scale.md) and [localizing the orders](orders.md) retain a failure and arrange (2) after a further common division. The key scale for a label is its reduced numerator relative to the coefficient gcd, divided by $`N`$.
2. [Small relations](central.md) and [projection at a fixed speed](projection.md) exclude low primitive coefficients in the presence of a structural hit. A quotient by the span of the short horizontal vectors of speed divisible by one sparse label replaces a determinant that required a fixed power gap above $`N`$.
3. [Prime factors of the long coefficients](support.md) controls the divisors unavailable to the dual sieve. An integer here could be much larger than every fixed power of $`X`$. We count its relevant prime divisors through a rank loss in one or two projected structural positions.
4. [Completing the sieve](dual.md) gives the remaining changes to [the dual argument](../slope-dual/README.md#3-proof-of-theorem-2) and its [extension to all dimensions](../slope-flags/README.md#2-how-to-handle-more-short-coordinates), proving Theorem 2.
5. [Joint observations](joint.md) applies the prime lift to rule out the retained failure. It also gives the product argument including factors of horizontal dimension one.

## 4. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_projection.py
python3 -IB check_scales.py
python3 -IB check_support.py
```

The [projection checks](check_projection.py) test 2,524 direct edges and 51,420 three-edge paths, including nontrivial cancellation and shared divisors. The [scale checks](check_scales.py) cover 28,640 shift selections, 1,128 conditional laws, 358,750 rounded power cuts, 1,450 prime products and 14,276 renormalized pairs. The [support checks](check_support.py) test 3,024 systems of rank one or two after taking the quotient, 7,646 nonzero minors and 1,000,336 nonzero determinants in boxes. These checks illustrate finite steps. The limiting arguments are proved in the text.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
