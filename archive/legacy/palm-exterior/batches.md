# A common selection across primes

[Theorems](README.md) · [Comparison](comparison.md)

## 1. Centering the interior counts

Continue with [Comparison (4)](comparison.md#3-lifting-the-remaining-hits). All expectations here are in the joint limiting laws at fixed blocks of primes. The terms with $`M_p`$ passed to the limit by $`T_pM_p\le L`$ and uniform integrability of the sparse products.

Write $`a_{i,p}=\mathbb E Y_{i,p}\le\mu_{Y_i}`$. Replace $`Y_{i,p}`$ by $`a_{i,p}`$ first. Dropping $`M_p`$ in the limiting law and using the single sparse mean against an arbitrary selection from [Cuts §1](cuts.md#1-conditioning-by-one-sparse-count) gives

```math
p\,a_{i,p}\mathbb E[X_{i,p}T_p M_p]
  \le \frac{\mu_{X_i}\mu_{Y_i}\mu_T}{p}.
\tag{1}
```

For the centered errors take $`\epsilon>0`$ and exclude primes as in [the estimate for batches of prime dilates](../free-colors/README.md#2-a-pair-of-columns-before-adding-the-distinguished-colors), applied to the election on $`V`$. This removes a set of finite reciprocal sum by the [loss bound](../pair-sparse/dilations.md#1-removing-a-set-of-primes-of-finite-reciprocal-sum). The same exclusions work for every row and every restriction to high labels, since they all retain these masks. At distinct remaining primes the conditional covariances given $`\mathcal Z`$ have size $`O(\epsilon^2)`$, and the conditional variances are bounded. Hence for $`k`$ such primes and any $`\mathcal Z`$-measurable coefficients of absolute value at most one,

```math
\mathbb E\left[\left|\sum_p c_p(Y_{i,p}-a_{i,p})\right|
  \ \middle|\ \mathcal Z\right]
  \ll\sqrt k + k\epsilon.
\tag{2}
```

By [Cuts §1](cuts.md#1-conditioning-by-one-sparse-count) this bound is available under weighting by **any one** restricted exterior count. We explain how to use one weighting count for all the primes, without losing a factor for the number of restrictions.

## 2. A batch in one octave

Take $`k`$ primes from $`[Q,2Q)`$. For row $`i`$ partition the exterior hits in the enclosing interval $`[-A/Q,A/Q]`$ according to the subset $`S`$ of primes at which they belong to $`X_{i,p}`$. These tests use only the label and scaled error, including the valuation restrictions. They split each interval into a bounded number of pieces at fixed $`k`$. Split further into individual interval counts $`Z_{i,S,j}`$, keeping the same mask. Thus

```math
X_{i,p}=\sum_{S\ni p,j}Z_{i,S,j},\qquad
\sum_{S,j}\mathbb E Z_{i,S,j}\le 2A r_i/Q.
\tag{3}
```

Now enumerate every candidate structural column in the same enclosing interval, including the test $`m\mid l`$ but ignoring selection. Write $`F_*`$ for their number. It has mean $`O(1/Q)`$. All their ordinary data and the cutoffs $`M_p`$ are observable in $`\mathcal Z`$. In fact the count at time $`pt`$ is read on the rational columns of denominator $`p`$, with vertical integrality and residue read at a fixed finer level. Equivalently one specifies the original horizontal indices multiplied by $`p`$ and the offsets on the multiplied layer.

For a candidate column $`z`$ let $`u_z`$ be its scaled error and $`D_z`$ its horizontal selection bit. Then

```math
T_p=\sum_{z=1}^{F_*}D_z\,1_{\{u_z\in J/p\}}.
```

These formulas hold jointly in the limit. Enumerate on local lattice charts with null boundaries, initially on compact sets with bounded count. Keep the selection bits in a further joint limit and then exhaust the charts. All finitely many membership tests are continuity tests almost surely for the ordinary data. A column uses the same bit wherever it occurs.

For a piece $`Z_{i,S,j}`$ the sum of the centered terms at this piece has absolute value at most

```math
2Q\,\mathbb E\!\left[
  Z_{i,S,j}\sum_{z=1}^{F_*}
  \left|\sum_p 1_{\{p\in S\}}\frac{p}{2Q}M_p
1_{\{u_z\in J/p\}}(Y_{i,p}-a_{i,p})\right|
\right].
\tag{4}
```

Indeed $`D_z`$ is common to the inner sum. We took the absolute value **after** summing over primes, and only then used $`D_z\le1`$. Now (4) uses only the exterior weighting count, ordinary data and interior counts. Under this weighting apply (2) to each term of the outer sum. Its coefficients are measurable in the ordinary data. We get

```math
(4)\ll Q\,\mathbb E Z_{i,S,j}\cdot\mathbb E F_*
\,(\sqrt k+k\epsilon).
```

This also proves integrability of the upper bound. Sum by (3) and $`\sum_i r_i\le1`$. The absolute error for a complete batch, including the factors $`p`$ in [Comparison (4)](comparison.md#3-lifting-the-remaining-hits), is $`O((\sqrt k+k\epsilon)/Q)`$.

## 3. Removing all cutoffs

In each dyadic interval form as many complete batches as possible. An incomplete batch costs $`O(k/Q)`$ by the same proof. These costs are summable over dyadic $`Q`$ at fixed $`k`$. A complete batch contributes at least $`k/(2Q)`$ to $`H`$. Thus after division by $`H`$, as the blocks grow and their minimum prime tends to infinity, the total centered error has upper limit $`O(k^{-1/2}+\epsilon)`$.

The uncentered bound (1) sums after normalization to at most $`\sum_i\mu_{X_i}\mu_{Y_i}\mu_T`$. The [removed rectangles](cuts.md#4-the-remaining-rows) contribute the corresponding products with total upper error at most $`\delta`$. All those products together give exactly $`\mu_X\mu_Y\mu_T`$ by disjoint partition of the ordered label pairs. The other errors in [the comparison](comparison.md) have upper limit $`O_{K,L}(\delta^{1/4})`$ after normalization. Take $`k`$ arbitrarily large and $`\epsilon,\delta`$ arbitrarily small at fixed cutoffs. This proves [Cuts (1)](cuts.md#2-a-bounded-comparison).

The expression on the left passes to the joint law since $`K,L`$ are fixed and $`X`$ is uniformly integrable. Increase both cutoffs and use monotone convergence. The resulting upper bound is an equality for the full box by [the weighted law](cuts.md#1-conditioning-by-one-sparse-count) and the constant conditional interior mean. Apply the upper bound to a selection and to its complement, giving equality for each. This proves [Theorem 1](README.md#1-the-mixed-moment) for common intervals on the layer. For varying intervals sandwich by rounding both endpoints to a fixed mesh, splitting into the finitely many interval types. The upper and lower structural means differ by $`O(\text{mesh})`$. Send the mesh to zero to obtain the assertion in full.
