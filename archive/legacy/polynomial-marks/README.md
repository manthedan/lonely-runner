# Polynomial tests and a sparse majority in Lonely Runner

**AI-assisted preprint for independent review, 17 December 2026.** Suppose the bad intervals almost cover the circle and no short grid captures a positive proportion of the speeds. Split the list into a part selected from progressions by polynomial tests and a remainder of small additive energy. We prove that the remainder must carry **strictly more than half the speeds**, even after discounting intervals lost at common centers. Neither the heights of the speeds nor the coefficients of the tests have a growth bound.

There are two arguments. First we show that seeing the lattice points for the progressions, with polynomial phases attached to every point, does not change the expected hit count of the sparse remainder. Next we rule out equality in a covering inequality by studying two nearby times. We use how frequently each interval must be replaced when time moves, combined with a lower bound on the autocorrelation of the times that avoid the structured part.

## Results

Take $`N\to\infty`$ and $`V=V_N`$ a set of at most $`N`$ distinct positive integers. Write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}(\|vt\|>1/N\text{ for all }v\in V),
  \qquad E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}.
```

Here time is uniform and the norm is distance to the nearest integer. Each center $`j/v`$ modulo one gets a winning label, the least $`v\in V`$ with that center. Its interval of radius $`1/(Nv)`$ contains all the others at that center. Write $`\omega_v`$ for the fraction of the $`v`$ centers of $`v`$ which it wins, and

```math
M_V(W)=\frac2N\sum_{v\in W}\omega_v.
```

Let $`g[L]`$ be the positive integer multiples $`gj`$ with $`1\le j\le L`$, $`g\in\mathbb Z_{>0}`$.

**Theorem 1.** Suppose $`V=S\sqcup W`$ and

```math
\begin{gathered}
p_N(V)\longrightarrow0,\qquad
  \sup_{g\ge1}|V\cap g[CN]|=o_C(N)\quad\text{for every fixed }C,\\
E_+(W)=o(N^3).
\end{gathered}
```

If $`S`$ admits the polynomial descriptions below, then

```math
\liminf_N M_V(W)>1+\frac1{2500},
  \qquad\liminf_N \frac{|W|}{N}>\frac12+\frac1{5000}.
```

For example one may take a bounded union of arithmetic progressions of length $`O(N)`$ with arbitrary steps and translates, keeping in each progression those indices $`j`$ passing any fixed number of tests such as

```math
\{\alpha_N j^2+\beta_N j+\gamma_N\}\in I_N,
```

with arbitrary intervals $`I_N`$ in the unit interval. Higher bounded degrees and Boolean combinations are allowed, as is approximation to any fixed tolerance at complexity depending on the tolerance. To apply this example the sparse energy and grid hypotheses still have to hold.

**Theorem 2.** For the lattice observations of [Progressions](../progressions/README.md), first-moment independence of the sparse winning count holds with all offsets in every horizontal dimension, including one, and all polynomial phases on the original horizontal and layer indices. The phases may be observed jointly at all lattice points, including rational columns with fixed denominators. The exact joint-limit formulation is in [Polynomial phases §1](polynomial.md#1-observations-and-statement). One may use this result without any covering or grid assumption. The condition $`E_+(W)=o(N^3)`$ is equivalent to progression sparsity, by [Progressions, proof §1](../progressions/README.md#1-separating-the-speeds).

## Polynomial descriptions

For each $`\eta>0`$, on a further subsequence of every subsequence, allow a fixed finite number of presentations as in [Bases §1](../progressions/bases.md#1-presentations). Each presentation uses

```math
(j,k)\in\mathbb Z^d\times\mathbb Z^r,\quad
x=B j,\quad |x|,|k|\le C,\quad
v=a x+h^T k\in\mathbb Z.
```

Here $`d\ge1`$, $`r\ge0`$, $`C<\infty`$ are fixed, $`B`$ is an oriented basis of determinant $`1/N`$ with columns tending to zero, and $`a`$ is a nonzero linear functional. The speed formula is integral on the whole index lattice. The shortest nonzero relation $`a B j+h^T k=0`$ in the scaled coordinates $`(B j,k)`$ tends to infinity. Use pairwise noncomparable horizontal bases in the sense of Bases (1), with noncomparability persisting on subsequences. The data $`B,a,h`$ can vary with $`N`$.

In each such presentation select positive speeds using Boolean combinations of boundedly many tests of the following types, all polynomials having bounded degree.

* A real polynomial in $`(j,k)`$ satisfies a strict or weak inequality.
* The fractional part of a real polynomial in $`(j,k)`$ belongs to an interval.

All coefficients and endpoints may vary with $`N`$. The union of the selected lists must differ from $`S`$ in at most $`\eta N`$ terms in symmetric difference. All fixed complexity bounds may depend on the subsequence and $`\eta`$.

### Ordinary arithmetic progressions

To see the example, a nonconstant step $`g`$ gives the horizontal basis $`B=1/N`$ and $`a(x)=gNx`$. Pass to subsequences on which any two steps have bounded reduced ratio or reduced height tending to infinity. Within each class of bounded ratios take the common gcd of the absolute steps. Each step becomes a bounded nonzero integral multiple of this gcd. Use one layer per translate. If there is a bounded relation involving layers, apply the integral layer change in [Bases §1](../progressions/bases.md#1-presentations) and absorb one layer into the horizontal lattice by bounded index enlargement. Repeat, passing to subsequences as necessary. There is no nonzero pure horizontal relation.

For clarity, through these changes an individual original progression still has a fixed layer after extraction, with horizontal index $`q_N+b j`$ in the new basis, $`q_N=O(N)`$ integral and $`b`$ a bounded nonzero integer. A bounded index enlargement only multiplies the old horizontal step by its index in the new coordinates. Absorption of a fixed layer adds a translate of bounded physical size. Thus the original index is recovered by an affine formula after a congruence test modulo $`|b|`$, which itself is a phase interval test. The range of indices and the selection tests remain of the required types. Different classes stay noncomparable. Zero steps contribute only boundedly many speeds, absorbed by using a smaller tolerance first.

## Proofs and checks

1. [Affine offsets over a one-dimensional base](plane.md) completes the unmarked first-moment estimate. The proof uses the additive energy of determinant-$`p`$ matrices and completion of inverse sums.
2. [Polynomial phases](polynomial.md) proves Theorem 2 by adjoining coefficient spaces to the unipotent flow and averaging over prime lifts.
3. [Forcing a strict majority](application.md) proves Theorem 1, including degenerating polynomial inequalities, the speed cutoff and the autocorrelation step.

The [finite checks](check.py) test algebra and constants. They do not certify the limit arguments. These results build on the AI-assisted preprints [Progressions](../progressions/README.md), [Scale mass](../scale-mass/README.md) and [Two nearby times](../short-relations/moments.md). Theorem 1 places a substantive restriction on $`S`$. It does not handle arbitrary subsets of the progression windows, bound the energy of a general almost cover from above, or resolve the Lonely Runner Conjecture.
