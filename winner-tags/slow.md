# Three pairs of bounded height

[Theorem and proof guide](README.md)

Use

```math
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)},\qquad
g[L]=\{g i:1\le i\le L,\ i\in\mathbb Z\}.
```

We show for each fixed $`J`$ that the probability of an elected triangle with $`H(v_i,v_j)\le JN`$ for all pairs tends to zero. This step works for any fixed exponent $`M`$.

## 1. Keeping the selected pairs

Suppose such triangles occur with probability bounded below along a subsequence. Select just one of them at every time where possible. Each label has mass at most $`2R/N`$ in each position for this subprobability law. Each pair atom has mass at most $`4R^2/N^2`$ by the distinct-center estimate.

We first restrict to positive mass where both labels in a specified pair lie in $`g[CN]`$ for some positive integer $`g=g_N`$ and some fixed $`C`$. We give details because a grid with many labels in the full list need not yet carry any selected pair.

Retain edges of mass at least $`\delta/N^2`$ in the specified pair marginal, for small fixed $`\delta>0`$. They number $`\gg N^2`$. By [Scale Mass §1, dyadic summation](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) at $`y=0`$, all but an arbitrarily small multiple of $`N^2`$ pairs of height $`\le JN`$ lie in a bounded number of pairs of dyadic parts. Indeed the contribution from pairs with one part of size less than $`\eta N`$ saves $`\eta^{1/2-1/q}`$ for $`q=5/2`$. Thus a dyadic pair carries $`\gg N^2`$ retained edges.

Use the dense case of that same argument on these edges. Its parameter $`T_0`$ can be taken as $`J^2 N^2`$ since $`vw/(v,w)^2\le H(v,w)^2`$. On $`\gg N^2`$ of the retained edges it gives integers $`z_1,z_2`$ with $`H(z_1,z_2)=O(1)`$ and

```math
v_i=z_i r_i/s_i,\qquad
s_i\mid z_i,\quad s_i\asymp D_i,\quad r_i\ll N/D_i
  \qquad (i=1,2)
```

for positive integer $`r_i,s_i`$ and common scales $`D_i`$ on each side. In the cited proof the ratio of the $`z_i`$ in lowest terms has product of numerator and denominator equal to the bounded factor $`F`$.

If either $`D_i`$ tends to infinity, all these labels on that side together win only $`o(1)`$ total hit mass by [Scale Mass §2, retained mass](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), multiplied by the fixed $`R`$. The estimate uses the full original election. This contradicts $`\gg N^2`$ selected edges of individual mass at least $`\delta/N^2`$. Hence both scales are bounded. Fix $`s_1,s_2`$ retaining $`\gg N^2`$ edges. The two integers $`z_i/s_i`$ have bounded reduced ratio. Taking their gcd as $`g`$ puts both labels in the required grid on a set of positive mass.

Apply this first to the pair in positions one and two, then within the retained law to the pair in positions two and three. The two grids have $`\gg N`$ common labels by the marginal bound in position two. Their steps therefore have bounded reduced ratio, by counting multiples of their lcm in the grids. Taking the gcd of the steps puts all three labels on $`g'[C'N]`$ for one positive integer $`g'`$ and a fixed $`C'`$.

## 2. An integer relation

Write $`v_i=g' w_i`$ on the grid. At the three hits put $`d_{ij}=w_i n_j-w_j n_i`$. These integers are nonzero by distinctness, and bounded by $`2C'R`$ in absolute value by the hit conditions. Hence a positive mass satisfies one fixed equation

```math
d_{23}w_1+d_{31}w_2=d_{21}w_3.
```

There are $`\gg N^2`$ different label pairs satisfying this together with the tag equation, by the pair atom bound.

Use the three sets of points in $`\mathbb Z\times A_N`$ with first coordinate respectively $`d_{23}w,d_{31}w,d_{21}w`$ and second coordinate $`a(g'w)`$. Call these sets $`A,B,C`$. Each has size at most $`N`$, projects injectively to $`\mathbb Z`$ and has $`o(N)`$ points with any single second coordinate. Yet there are $`\gg N^2`$ pairs from $`A,B`$ with sum in $`C`$.

For completeness, the [dense sum argument](../panel-fourier/subspaces.md#1-a-large-subset-in-a-small-subspace) gives $`A'\subset A`$ with $`|A'|\gg N`$ and $`|A'-A'|=O(N)`$ here. Join the pairs just counted. Call a pair of left points poor if they have fewer than $`\beta N`$ common neighbors. A random right neighborhood has expected size $`\ge cN`$ for some $`c>0`$ and expected number of ordered poor pairs at most $`\beta N^2/c`$, since $`|B|\ge cN`$. For sufficiently small $`\beta`$ there is a neighborhood $`U`$ of size at least $`cN/2`$ containing at most $`|U|^2/16`$ poor pairs, by Markov and the size bound. Keep as $`A'`$ the members poor with at most $`|U|/4`$ others. Any two members have $`\gg N`$ common nonpoor partners in $`U`$, giving $`\gg N^3`$ paths of length four between them, with repetitions allowed. The difference of the endpoints is an alternating sum of four elements of $`C`$. Once the first endpoint is fixed the four sums determine the path. Choosing a single endpoint pair for each difference gives the bound by $`|C|^4`$.

The same [sumset estimate](../panel-fourier/subspaces.md#1-a-large-subset-in-a-small-subspace) gives $`|(M+1)A'|=O_M(N)`$ for the repeated sumset, since the argument with a minimizing subset and repeated additions works in every abelian group. But the set $`\{M a:a\in A'\}`$ has $`|A'|`$ distinct elements by the first coordinate and all its second coordinates vanish. Adding $`A'`$ to it supplies a disjoint translate for every different second coordinate in $`A'`$. Their number tends to infinity by (1), a contradiction.
