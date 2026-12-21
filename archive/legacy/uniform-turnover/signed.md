# Signed counts and ties between two groups

[Main results and proof index](README.md)

Use the masks and retained intervals of [the change estimate](weighted.md). Assign a weight $`w_q`$ to every retained center of reduced denominator $`q`$, the same for every reduced numerator at that denominator. For some fixed $`\lambda>0`$ assume

```math
\lambda\le|w_q|\le1.
```

Let $`W(t)`$ be the sum of the weights of the retained intervals containing $`t`$, and $`X(t)`$ the ordinary count. One may in particular give each speed its own weight. Indeed the masks make the choice of the retained speed at a center depend only on its reduced denominator.

**Theorem.** The support of every limiting distribution of $`W`$ has no gap of length greater than one between two of its points.

**Corollary.** Give each retained interval a sign, depending only on the reduced denominator. Write $`X_+,X_-`$ for the two counts. If both $`\Pr(X_+>X_-)`$ and $`\Pr(X_->X_+)`$ are at least $`a>0`$, then for large $`N`$,

```math
\Pr(X_+=X_-)\gg_a1.
```

Indeed $`W=X_+-X_-`$ is integer valued, and the laws are tight since $`|W|\le X`$ and $`\mathbb E X\le2`$. If the tie probability tends to zero along a subsequence, a further weak limit has a gap of length at least two.

For example, partition an almost cover into two groups each missing at least $`a`$ of the time circle on its own. At every center of the full list keep the widest interval and assign its speed's group sign. Outside an exceptional set of measure $`o(1)`$, a miss by either group implies a hit by the other group in the retained list. Consequently the two numbers of retained hits are equal and positive on a set of measure bounded below in terms of $`a`$.

## 1. A hypothetical gap

We adapt [the proof for ordinary counts](gap.md). Fix $`\Delta>1`$ and $`a>0`$. Suppose there is a weak limit of $`W`$ with support points $`r<R`$ satisfying $`R-r\ge\Delta`$, zero probability in $`(r,R)`$ and at least $`a`$ probability on each side, including the endpoints. Choose such a sequence with smallest possible limit of the *unsigned* mean $`M=\mathbb E X`$.

To justify the choice, take candidate sequences whose limiting means tend to the infimum. The candidate limit laws have first absolute moment at most two, so are tight. The endpoints are bounded by $`2/a`$ in absolute value since there is mass at least $`a`$ on either side. Pass to a weak limit and converging endpoints among these candidates. Each compact subinterval of the limiting open gap has an open neighborhood eventually inside the candidate gaps and thus has zero limiting mass. The two closed sides still have mass at least $`a`$, by first enlarging them by an arbitrary positive amount. Move the endpoints out to the nearest support points if necessary. A diagonal sequence realizes this limiting law and the infimum of the means, using increasing $`N`$ and weak approximation to each candidate law with errors tending to zero.

Write $`A=\{W\le(r+R)/2\}`$. Choose $`\eta>0`$ with $`2\eta<\min(\lambda,\Delta-1)`$ such that $`r\pm\eta`$ and $`R\pm\eta`$ are continuity points of the limiting law. Both events

```math
E_+=\{|W-r|<\eta\},\qquad E_-=\{|W-R|<\eta\}
```

have probabilities tending to positive limits. A single change consisting of a positive arrival from $`E_+`$ places the new sum in the compact interval $`[r+\lambda-\eta,r+1+\eta]\subset(r,R)`$. Likewise a single negative arrival from $`E_-`$ places it inside $`[R-1-\eta,R-\lambda+\eta]\subset(r,R)`$. Both of these final events have probability tending to zero. Also any change in membership of $`A`$ by just one interval requires an endpoint value in $`[r+\eta,R-\eta]`$, another event of vanishing probability.

## 2. The dyadic estimates

Use [the notation and estimates in the ordinary proof](gap.md#2-an-upper-bound-for-the-fastest-rows) with $`B,h_j,m_j,s_j`$ all chosen for the unsigned count. Here $`M\ge a-o(1)`$ since one side of the limiting gap is separated from zero. Split the count $`Y_j`$ into $`Y_j^+`$ and $`Y_j^-`$ according to the sign of the weights, still counting each retained interval with weight one. Pass to limits $`\mu_j^\pm`$ of their means. We have $`\mu_j^++\mu_j^-=\mu_j`$.

In (5) there use $`E_\pm`$ and $`Y_j^\pm`$ in the two cases. If the shifted count is positive it consists of arrivals, as in that proof. With at least two changes it is bounded by $`K(K-1)`$. With exactly one change it equals one and the new sum belongs to the corresponding compact subinterval of the gap from §1. Thus the bound becomes

```math
\int_{E_\pm}P_{j-c}Y_j^\pm
  \ll s_{j-c}^p+N^{-\gamma}s_{j-c}+o(1).
```

Equations (6) and (7) and the comparison of neighboring averages there apply to $`Y_j^\pm`$ separately. The variance estimate needs only identical radii and weights at every reduced numerator, and the sign partition preserves this. Changes in $`E_\pm`$ still require at least one change of an interval of the unsigned count. Therefore, with constants depending on the two limiting event probabilities,

```math
\sqrt{\mu_j^\pm}
  \ll z_{j-c}^{p/2}
  +\sum_{l\ge c}2^{-l/2}\sqrt{z_{j-l}}.
```

Adding gives (4) there for $`\mu_j`$. Now [the decay proof](gap.md#3-decay-and-translation-invariance) is unchanged. The single-change condition on $`A`$ from §1 above supplies an $`o(1)`$ term in place of $`2\varepsilon_N`$. Thus

```math
\sup_{|u|\le C h_0}|A\triangle(A+u)|\to0
  \quad\text{for every fixed }C.
```

## 3. Removing the fast speeds

Use [the separation in the ordinary proof](gap.md#4-passing-the-gap-to-the-slower-list), deleting a band of unsigned mean $`o(1)`$. Write $`Y,Z`$ now for the signed weighted sums on the fast and slow lists. Pass to limits of the signed fast mean $`m=\lim\mathbb E Y`$ and of its unsigned counterpart, which is at least $`\sigma>0`$. For either choice $`A'=A`$ or $`A'=A^c`$ and every real interval $`I`$, (10) there gives

```math
\int_F Y=m|F|+o(1),\qquad F=A'\cap\{Z\in I\}.
```

Indeed the slow event can change only if an individual slow interval does. For the enlargement argument split $`Y`$ into its positive and negative parts at the level of the individual weights. Apply the comparison separately to these two nonnegative sums using absolute weights, which are bounded by one and constant at each reduced denominator. Then subtract.

On subsets $`F`$ of $`A`$ we have $`\int_F W\le r|F|+o(1)`$, since $`(W-r)_+\mathbf1_A`$ is bounded and tends to zero in probability. Likewise on subsets of $`A^c`$ we have $`\int_F W\ge R|F|-o(1)`$. Applying the preceding comparison and using the negligible band, for any fixed $`\epsilon>0`$ this gives

```math
\Pr(A,\ Z>r-m+\epsilon)=o(1),\qquad
\Pr(A^c,\ Z<R-m-\epsilon)=o(1).
```

In a further weak limit of $`Z`$, at least the limiting probability of $`A`$ lies at or below $`r-m`$, and at least that of $`A^c`$ lies at or above $`R-m`$. Thus there is a gap of length at least $`\Delta`$ with both side masses at least $`a`$. The unsigned mean has decreased by at least $`\sigma`$, contradicting its minimality.
