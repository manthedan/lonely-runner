# Spans inside the conditioning set

[Main results and proof index](README.md)

## 1. Shortening the intervals

Use the conditions of Theorem 2 in the main note. Give the retained center $`n/v`$ length $`\ell_v=2/(Nv)`$. The limiting total mass $`m`$ is at least one by the first moment inside $`F`$. Choose a common clipping level $`L`$ by continuity, with

```math
a_v=\min(\ell_v,L),\quad \sum v\alpha_v a_v\to1,\qquad
z_v=(\ell_v-a_v)/2.
```

One can use the minimum of one and the actual mass as the sum at each $`N`$. Let $`X`$ count the centered intervals with lengths $`2z_v`$ and write $`\xi_N=\mathbb E_F(X-1)_+`$. We prove

```math
1\le m-1+1/2-\limsup_N\xi_N. \tag{5}
```

We use lengths $`s\ell_v`$ for $`s\in[1,T]`$, $`1<T\le2`$. As in [the span calculation](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion), discard contained intervals, ordering the surviving centers and taking the spans between consecutive centers. For almost every $`s`$ the endpoints and centers follow the same order. Lift the intervals periodically to the line. The union on any span consists of the two adjacent halves truncated at the span ends. In the following assertions, repeated equalities of length cause no problem since there is only one retained label per center.

Let $`D_N(s)`$ be the conditional probability of a miss on $`F`$ by the expanded intervals. The conditional length of the overlapping spans in $`F`$ is

```math
1-D_N(s)+sD_N'(s)+o(1).
```

Indeed on gap spans the two covered portions have lengths $`s\ell_v/2`$ and $`s\ell_w/2`$, canceled by the derivative term at the exposed ends except for portions meeting $`\partial F`$.
The end portions are disjoint up to their endpoints, so this boundary cost is $`O(\#\partial F/(p_0N\min Y))=o(1)`$. The identity holds off finitely many exceptional $`s`$ for each $`N`$, and $`D_N`$ is piecewise linear. Thus the average over $`[1,T]`$ of the displayed expression tends to one for each fixed $`T`$, since $`0\le D_N(s)\le D_N(1)=o(1)`$ and the derivative integrates by parts.

On overlapping spans first charge the portion at distance at most $`s z_v`$ from either endpoint of label $`v`$. This costs at most the conditional measure of the union of those shortened intervals. By the first moment and monotonicity of their excess, this is at most

```math
s(m-1)-\xi_N+o(1).
```

The first moment error is uniform for $`s`$ in the fixed range since interval tests may vary.

## 2. Smearing the rest near the shorter interval

Use ordered centers $`c=n/v`$, $`c'=n'/w`$ with forward separation $`y=c'-c`$. Put $`A=\max(\ell_v,\ell_w)`$ and $`h=\min(\ell_v,\ell_w)`$. The remaining charge on such a span, averaged uniformly in $`s`$, is bounded in ordinary length by

```math
K_{vw}(y)=\mathbb E_s
1_{\{s(A-h)/2\le y\le s(A+h)/2\}}
(y-s(z_v+z_w))_+. \tag{6}
```

The restriction on $`y`$ follows from noncontainment and overlap. To keep the conditioning in this bound, omit from the length being charged all points within $`10/(N\min Y)`$ of $`\partial F`$. This costs $`o(1)`$ in conditional length. Any span still contributing has its entire interval of length $`h`$ centered on the shorter label's center inside $`F`$, since $`y\le 2A`$ and $`T\le2`$.

We may therefore bound the remaining conditional charge by the sum over all ordered retained pairs of the conditional integral of

```math
\frac{K_{vw}(y)}h\,1_{\{|t-c_{\mathrm{short}}|\le h/2\}},
\tag{7}
```

using either center in a tie. The test is restricted to distinct centers. Its arguments are the two scaled errors $`e_v=N(vt-n), e_w=N(wt-n')`$ since

```math
y/A=(\ell_v e_v-\ell_w e_w)/(2A).
```

It has support in a fixed error box, as both centers are within $`2A+h/2`$ of $`t`$ and the shorter one within $`h/2`$.

In the variable $`y/A`$ the function $`K_{vw}(y)/h`$ is uniformly bounded in supremum and total variation for fixed $`T`$. For $`h\ge A/2`$ this follows directly in (6). Otherwise substitute $`u=y/s`$ to obtain for positive $`y`$

```math
K_{vw}(y)=
  \frac1{T-1}\int_{(A-h)/2}^{(A+h)/2}
  \frac{y^2}{u^3}(u-z_v-z_w)_+
  1_{\{u\le y\le T u\}}\,du.
```

The integrand has bounded supremum and variation and the interval of integration has length $`h`$. Use zero on the negative half-line. Uniform upper mesh approximation of (7) follows since one coefficient in $`y/A`$ has absolute value $`1/2`$. On each mesh square of side $`\delta`$ the oscillation contributed by the first factor is bounded by its variation over an interval of length at most $`2\delta`$ about the value at the square center. Along each mesh row in the direction of that coefficient such intervals have bounded overlap. The discontinuities of the indicator cost an additional $`O_T(\delta)`$ in total area error.

## 3. The cost of the overlap test

Use (4) of the main note. The change of variables from the two scaled errors to $`y`$ and $`t-c_{\mathrm{short}}`$ has absolute inverse Jacobian $`N^2vw`$. Integrating (7) in these variables therefore gives a cost at most

```math
\sum_{v,w} vw\alpha_v\alpha_w
\int_0^\infty K_{vw}(y)\,dy+o(1).
```

The integral is $`\mathbb E_s[s^2]\,a_v a_w/2`$. Indeed after subtracting $`s(z_v+z_w)`$ the upper endpoint in (6) becomes $`s(a_v+a_w)/2`$ and the positive part of the lower endpoint is $`s|a_v-a_w|/2`$ by the common clipping rule. Thus this total cost is at most $`\mathbb E_s[s^2]/2+o(1)`$.

Combine the two charges in §1 and §2, take a subsequence attaining the upper limit of $`\xi_N`$, and then let $`T`$ decrease to one. This proves (5). In particular if $`m=3/2`$, then $`\mathbb E_F X\to1/2`$ and $`\xi_N\to0`$.
