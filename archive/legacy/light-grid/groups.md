# Concentrating the small ratios

[Main results and proof index](README.md)

The following argument gives a quantitative link between the pair term in [the integral estimate](spans.md) and the largest number of labels in one short progression of multiples. Its input is the [weighted GCD graph argument](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure). Losses in the constants of that argument affect the length of the progression.

## 1. A bounded collection of progressions

For $`v\in V`$ let $`\alpha_v`$ be the fraction of its $`v`$ centers $`k/v\bmod1`$ at which it is the least speed present. Fix $`0<\tau<1`$, put $`U=\{v\in V:\alpha_v\ge\tau\}`$ and note that

```math
p_N(U)\le p_N(V)+2\tau. \tag{1}
```

In fact the intervals of the least speeds at each center have the original union. Those whose labels lie outside $`U`$ have total length at most $`2\tau`$.

Fix also $`J\ge1`$, $`\eta>0`$. There are boundedly many progressions of the form $`g[AN]`$ such that, with at most $`\eta N^2`$ exceptions, every ordered pair in $`U^2`$ with $`H(v,w)\le JN`$ lies together in one of the progressions. Here $`A`$ and the number of progressions depend only on $`\tau,J,\eta`$.

To see this, take **any** graph of at least $`\eta N^2`$ such ordered pairs. The [dyadic summation after (5)](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure), with $`y=0`$ and $`Z=1`$, gives two dyadic parts supporting $`\gg_{J,\eta}N^2`$ graph edges. Indeed the parts of small relative size contribute arbitrarily little. On the chosen parts we have $`vw/\gcd(v,w)^2\le J^2N^2`$.

Use the dense case of the GCD graph argument there, keeping the surviving edges before (4). It supplies $`\gg_{J,\eta}N^2`$ edges and positive integers $`z_1,z_2`$ for which

```math
\frac{z_1z_2}{\gcd(z_1,z_2)^2}\ll_{J,\eta}1.
```

This quotient is the factor $`F`$ of that argument, since the unfixed prime valuations in the two bases agree. For $`i=1,2`$ there is a scale $`D_i`$ such that on every surviving edge the endpoint on side $`i`$ has the form

```math
z_i r/s,\qquad s\mid z_i,\quad s\asymp D_i,\quad r\ll N/D_i
```

with constants depending only on $`J,\eta`$. In particular each side has $`\gg_{J,\eta}N`$ endpoints.

Each $`D_i`$ is bounded in terms of $`\tau,J,\eta`$. Indeed [the retained mass calculation](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) bounds the total length assigned to these endpoints by a constant times the natural density of integers with a divisor in $`[c D_i,C D_i]`$ for fixed $`c,C>0`$. For a given $`r`$, all the centers are of the form $`m/(z_i r)`$ with $`m`$ divisible by one of the allowed $`s`$. Each distinct center contributes at most $`2 C D_i/(Nz_i r)`$ and we can sum over $`r\ll N/D_i`$. The density tends to zero as $`D_i\to\infty`$, whereas the assigned length is $`\gg_{J,\eta}\tau`$ by the definition of $`U`$.

Take $`z=\gcd(z_1,z_2)`$ and a fixed integer $`L_0`$ divisible by all the possible $`s`$. Then $`g=z/\gcd(z,L_0)`$ divides every endpoint since $`z`$ divides $`L_0`$ times that endpoint. Both $`z_i/g`$ are bounded, so a single $`g[AN]`$ contains all these edges.

Start with all pairs in question, remove the pairs lying in this one progression, then repeat while at least $`\eta N^2`$ edges remain. Each step removes at least a fixed positive multiple of $`N^2`$ edges. This proves the assertion.

## 2. A packing inequality

For $`0\le b\le 1`$, $`d>0`$ write

```math
S_d(b)=k(2d)^2+(b-2dk)^2,\qquad
k=\lfloor b/(2d)\rfloor.
```

This is the largest sum of squares of nonnegative numbers of total at most $`b`$ each at most $`2d`$. To maximize the sum, move mass from the smaller to the larger of any two entries strictly between the endpoints until one reaches an endpoint.

For any fixed $`d>0`$, enlarge $`A`$ by a factor depending only on $`\tau,J,\eta`$. If every progression of the enlarged size contains at most $`dN`$ labels from $`V`$, then for **any** weights $`0\le x_v\le2/N`$ on $`U`$ of sum $`b\le1`$ we have

```math
\sum_{\substack{v,w\in U\\H(v,w)\le JN}} x_vx_w\le S_d(b)+8\eta. \tag{2}
```

In detail, suppose there are at most $`K\ge1`$ progressions from Section 1. We can take $`0<\eta<1`$ and $`A\ge1`$. Whenever two of them have at least $`\lambda N`$ labels of $`U`$ in common, with $`\lambda=\eta/(2K^2)`$, merge the two into a single progression. If their steps are $`g_1,g_2`$ and the current length bound is $`BN`$, their common labels are multiples of $`\operatorname{lcm}(g_1,g_2)`$ up to $`\min(g_1,g_2) BN`$. Hence both ratios $`g_i/\gcd(g_1,g_2)`$ are at most $`B/\lambda`$. A progression with step $`\gcd(g_1,g_2)`$ and length bound $`B^2N/\lambda`$ suffices.

There are fewer than $`K`$ mergers. At the end discard every label lying in at least two of the resulting progressions. This discards at most $`K^2\lambda N`$ labels and hence at most $`\eta N^2`$ pairs incident with them. The remaining progressions restricted to the surviving labels are disjoint, so their weights have total at most $`b`$ and each is at most $`2d`$. Their internal pair weight is at most $`S_d(b)`$, and the two sets of exceptional pairs contribute at most $`8\eta`$. This proves (2).
