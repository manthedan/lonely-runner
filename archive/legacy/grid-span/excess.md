# Positive excess for short intervals

[Main results and proof index](README.md)

A second moment strictly larger than the first does not by itself force a positive probability of double hits. Rare events with high multiplicities could account for the difference. Here the second moments on *neighboring* intervals rule that out.

## 1. Statement

Consider lists $`W`$ with at most $`N`$ speeds and

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \quad(J\text{ fixed}). \tag{1}
```

For each $`v`$ select numerators $`E_v`$ modulo $`v`$ by a rule depending only on their gcd with $`v`$, with no rational center selected twice. Use any lengths $`0\le d_v\le 2/(Nv)`$ and let $`X`$ count the resulting intervals centered at $`n/v`$ for $`n\in E_v`$, with these lengths.

**Lemma.** If $`\liminf\int X>0`$, then

```math
\liminf\int (X-1)_+>0. \tag{2}
```

All integrals use uniform time modulo one. In particular for these lists a positive mass of intervals cannot be asymptotically disjoint. The assertion applies to any choice of the shorter lengths, including lengths left after clipping.

## 2. A common speed range

Suppose, to the contrary, that the excess tends to zero along a subsequence. This holds also on every subfamily and after any shortening. First assume that for some fixed $`C\ge1`$ a speed range $`[A,CA]`$ carries mass bounded below along a further subsequence. Here $`A`$ may vary. Discard intervals with $`d_v<2h`$, where $`h=\epsilon/(NA)`$ with $`\epsilon>0`$ sufficiently small and fixed. Since there are at most $`NCA`$ centers on that range, this costs at most $`2C\epsilon`$. We retain a mass bounded below. As $`d_v\le2/(NA)`$, after extraction the number of remaining centers times $`h`$ tends to some $`\lambda>0`$.

For each integer $`k`$ let $`X_k(t)`$ count the remaining centers whose interval

```math
[n/v+kh,n/v+(k+1)h)
```

contains $`t`$. In particular $`X_0+X_1`$ is a translate of the count using centered lengths $`2h`$, so its excess tends to zero. The [marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) gives, for any fixed $`k,l`$,

```math
\int X_k\to\lambda,\qquad
\int X_k X_l\to\lambda^2+\mathbf1_{k=l}\lambda. \tag{3}
```

Indeed the distinct-center kernel is the intersection length of two cells with the indicated offsets. At signed center difference $`x`$ it is a triangle of height $`h`$ centered at $`(k-l)h`$ and integral $`h^2`$. Split into its two signs, reversing the ordered pair for the negative sign. In units of the larger original length $`2/(N\min(v,w))`$ its support is bounded. On division by the smaller original length its height and variation are bounded as well, since $`v,w\in[A,CA]`$. Thus the product term is the square of the number of centers times $`h^2`$, up to $`o(1)`$. The same-center term is the stated diagonal.

Write $`Y_k=1_{\{X_k>0\}}`$ and $`R_k=X_k-Y_k`$. By translation $`\int R_k=o(1)`$ and $`\int Y_k Y_{k+1}=o(1)`$ for every fixed $`k`$. Hence (3) gives

```math
\int R_k^2\to\lambda^2,\qquad
\int R_k R_{k+1}\to\lambda^2.
```

For the first identity use $`X_k Y_k=X_k`$. For the second, both mixed terms involving one $`R`$ and one $`Y`$ tend to zero by the $`L^1`$ bound. It follows that $`\|R_k-R_{k+1}\|_2\to0`$. By the triangle inequality this holds for every fixed pair of indices. Thus for any $`k\ne l`$ the entire limit $`\lambda^2`$ in (3) comes from $`R_k R_l`$, and $`\int Y_k Y_l\to0`$.

Choose a fixed integer $`J>1/\lambda`$. By the first two terms of inclusion and exclusion the union of the $`J`$ events $`Y_1,\ldots,Y_J`$ has lower limiting measure at least $`J\lambda>1`$. This proves the contradiction on a common speed range.

## 3. Dispersed scales

The only remaining possibility is that the mass in any range $`[A,CA]`$ tends uniformly to zero for each fixed $`C`$. We may assume $`\int X\to\mu>0`$. Split at a median speed for the mass and delete a neighborhood of the median of multiplicative radius tending sufficiently slowly to infinity. The lost mass tends to zero, so the two sides each have mass tending to $`\mu/2`$ and the ratio of the smallest fast speed to the largest slow speed tends to infinity.

Write $`X_s,X_f`$ for the two counts. The set $`D=\{X_s>0\}`$ has measure tending to $`\mu/2`$ by the assumed vanishing excess. Its number of boundary points is at most $`2N`$ times the largest slow speed, so [averaging inside a set with few boundary points](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points) gives

```math
\int_D X_f\longrightarrow\mu^2/4.
```

Yet on $`D`$ one has $`X_f\le(X-1)_+`$. This is the final contradiction.

## 4. Strictness at full uncovered probability

In [the span estimate](spans.md) suppose $`P=1`$ and $`m=3/2`$. Choose $`b=1`$, so the centered lengths $`2z_v=\ell_v-a_v`$ have mass tending to $`1/2`$. Apply the lemma to these intervals. Their excess has lower limit at least some $`\eta>0`$. At every $`s\ge1`$ the excess for the corresponding lengths $`2s z_v`$ is at least as large by monotonicity. The near-center cost can be bounded by the **union** of those intervals, since the spans have disjoint interiors. Thus in (3) of the span estimate one may use $`s(m_N-b_N)-\eta/2`$ for all large $`N`$.

All other charges are unchanged. The saving survives integration against $`ds/s^3`$ and division by $`1-1/T`$, since $`(1-T^{-2})/(2(1-1/T))\to1`$. With $`q=0`$ the conclusion is $`1\le m-b+b^2/2-\eta/2<1`$. Hence the endpoint $`m=3/2`$ is impossible when $`P=1`$.
