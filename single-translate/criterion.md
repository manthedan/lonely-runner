# A one-sided form of the shortened interval criterion

[Theorems](README.md) · [Application](cover.md)

## 1. Sufficient moments

Use the hypotheses and notation of [the shortened interval criterion](../raw-common/README.md#1-criterion), including the preparation of the lists and polynomial bounds on fixed windows. Briefly, $`W`$ is sparse, $`P`$ comprises the higher-dimensional progression classes and $`G`$ the one-dimensional classes. The interval at a center goes to the smallest speed there, electing within $`W`$ and within each class of $`P`$ separately. At zero displacement and the four displacements of that criterion let $`x,y`$ count the winning intervals of $`W,P`$ covering both times. Write $`h=\mathbb E x,r=\mathbb E y`$ for the limiting means, $`e`$ for the initial $`G`$-hit indicator and $`g_*=\mathbb E e`$. At zero displacement use $`X,T,m,r_0`$ for $`x,y,h,r`$. For clarity $`g_*`$ denotes the quantity called $`g`$ in the criterion.

It suffices to have the two **upper bounds** in the limiting law

```math
\mathbb E (x)_2 y\le h^2 r,\qquad
\mathbb E (x)_3\le
  \left(\lim\frac2N\sum_{v\in W}a_v\right)^3,
  \qquad a_v=(1-N\tau v/2)_+, \tag{29}
```

where $`\tau`$ is the displacement. Here $`(x)_j`$ is the falling factorial. No mixed identity at shifted or off-center tests is needed for two sparse positions and a structural position. As in the criterion, it suffices to find these inputs along further subsequences.

To verify this substitution use [the free color argument](../free-colors/README.md) for all conditional statements of [the setup](../mixed-subcover/setup.md#2-counts-and-conditioning) other than its (5) and (6), omitting every application of (5) to displacements. We check which moments remain.

* The preliminary conditional means (3) of [the criterion](../raw-common/README.md#2-counts-and-a-preliminary-bound) and the prime average $`g_*<1\Rightarrow m\ge1`$ use only these retained statements. For the preliminary bound (5) there, the [integer inequalities](../mixed-subcover/edges.md#1-an-upper-bound-on-the-one-dimensional-hit-probability) give lower bounds for $`(X)_3+2(X)_2 T`$ on the two events $`e=0,1`$. Its unconditional upper bound $`w^3+2m^2r_0`$ follows from (29), where $`w=\lim 2|W|/N`$. This yields exactly the same preliminary bound. Thus [tightness of the scaled velocities](../raw-common/README.md#3-common-intervals) follows under the contradiction assumption $`g_*<1`$.
* In [the midpoint law](../raw-common/laws.md#1-the-midpoint-and-the-earlier-indicator) retain the line probabilities $`Z=(p_i)`$ independent of $`e`$, their indicators $`I_i`$ summing to $`y`$, conditional independence on any three different lines given $`Z,e`$, the conditional mean $`h`$ of $`x`$ even after specifying two such indicators and $`\mathbb E[(x)_2\mid Z,e]=h^2`$. Keep the weighted structural pair identity there. To justify the passage use [the midpoint calculation](../positive-grid/common.md#2-the-finite-line-calculation) and [sorted exhaustion](../line-probabilities/limit.md#2-sorting-the-probabilities) with $`e`$ retained, omitting the second row of the midpoint formula (1) and the products $`(x)_2y_j`$ at finite stages. Indeed the weighted structural pair identity uses no sparse label. The exhaustion uses just the square bounds for the counts and the conditional formulas with at most one sparse and two line positions or a sparse pair alone, as explained in [the conditional substitution](../free-colors/README.md#3-adding-the-colors-and-passing-to-the-counts). For the two probability bounds in [the midpoint proof](../raw-common/laws.md#2-starting-outside-the-one-dimensional-union) the departure and arrival products have total degree two, and turnover uses structural positions alone. This gives (6) of the criterion.
* In (7) of the criterion, $`\mathbb E (x)_2(y+e)\le h^2(r+g_*)`$ now suffices, since its coefficient in the lower bound for the miss probability is $`-1/4`$. Thus (8) and the reduction to the final parameter boxes are unchanged.

## 2. The final comparisons

In [the profile argument](../raw-common/checks.md#2-two-uses-of-the-same-local-inequality) use $`t=r+g_*`$ and $`q=2(h-1)_+`$. The local polynomial contains $`+\beta(x)_2Y_*`$ with a nonnegative $`\beta`$, both when $`Y_*=y`$ and when $`Y_*=y+e`$. The [coefficient rows](../positive-grid/common.txt) have minimum $`\beta`$ equal to $`6732486/10^8`$. The quadratic interpolation changes the vector $`z`$ only. In particular the mixed term keeps its sign across the whole parameter range.

For $`Y_*=y`$ use the local inequality on $`e=0`$. On $`e=1`$ the conditional lower bound for $`\mathbb E (x)_2 y`$ is $`rq`$, by $`(x)_2\ge 2x-2`$, nonnegativity and the conditional first moments of $`y,xy`$. Consequently

```math
\mathbb E[1_{\{e=0\}}(x)_2 y]\le h^2r-g_* r q.
```

For $`Y_*=y+e`$ use $`\mathbb E (x)_2(y+e)\le h^2t`$ unconditionally. These are the precise bounds used in both comparisons (9) there, and in (10) the first upper bound again applies with coefficient $`1/4`$ on the cost side. This completes the substitution. The [global certificate](../raw-common/checks.md#3-covering-the-parameters) still forces $`g_*=1`$, giving (2) by the same one-dimensional argument.
