# Plane incidences

[Theorems](README.md) · [Planar bound](planar.md) · [Short normals](normals.md)

## 1. Turning a discrepancy into a test

Use the notation of [Theorem 2](README.md#1-results). Write $`S`$ for the left side of (2). At each $`v`$ choose $`\gamma_{p,v}=\overline{Z_p(v)}/\max(1,|Z_p(v)|)`$. We have $`|\gamma_{p,v}|\le1`$ and

```math
\sum_p p^{-2}\sum_v|\gamma_{p,v}|^2\le S.
```

On directions $`x\in\mathcal D_{p,3}`$ put

```math
f_p(x)=\frac1{p^2}\sum_{v\in\mathcal D_{p,3}}\gamma_{p,v}
(p1_{\{v\cdot x=0\}}-1).
```

Then

```math
S=\frac1W\sum_{x\in\mathcal X} b(x)\sum_p f_p(x).
\tag{9}
```

The mean of $`f_p`$ over directions is $`O(1/p^2)`$ since $`p(p+1)/(p^2+p+1)-1=-1/(p^2+p+1)`$. The squared norm after subtracting that mean is at most $`p^{-1}\sum_v|\gamma_{p,v}|^2`$ by the [incidence isometry](normals.md#4-the-means-on-the-planes) applied to centered $`\gamma`$. Hence

```math
\sum_p\|f_p\|_2^2\ll P(1+S).
```

On each projective line the mean of $`f_p`$ is $`O(1/p)`$. One normal contributes $`p-1`$ before the weight $`\gamma_{p,v}/p^2`$, while for every other normal the same factor is $`-1/(p+1)`$ by intersection in a single direction.

## 2. Coordinate planes and the shorter boxes

Consider one coordinate plane with the two remaining side parameters of product $`V`$. It has $`O(1+V)`$ primitive points also when some side is below one. Use (1) on a circumscribed ellipse for the restriction of each $`f_p`$ with its line mean subtracted. We may restrict the points further, so we can assign overlaps to a single plane. By Cauchy and the bound for the means, the total absolute contribution in (9) on the plane is

```math
\ll \frac{1+V}{W}
  +\frac{\sqrt{(1+V)(P+V/P)P(1+S)}}{W}.
```

Since $`V\le W/A_3`$, this is $`O(P^{-\kappa}\sqrt{1+S})`$ when $`A_3\ge P^\kappa`$, and $`O(P^\kappa\sqrt{1+S})`$ throughout the theorem.

Take first $`A_1\le P^{1+5\kappa}`$. Then $`A_3\ge P^{90\kappa}`$ by the volume bound. On the remaining points use (5) on the centered tests and add the $`O(1/P)`$ effect of the means. This proves

```math
S\ll_\kappa P^{-\kappa/2}\sqrt{1+S}+1/P,
```

which implies (2).

## 3. Planes through a long axis

Now $`A=A_1>P^{1+5\kappa}`$. Write $`D=A_2`$, $`R=A_3`$, $`B=DR`$. Work off all coordinate planes, so we may assume $`R\ge1`$. Set $`f_p`$ to zero at the first axis direction. This costs $`O(1/P)`$ in (9). Indeed $`|f_p|\ll1`$ pointwise by the formula in §1, and both of the last two nonzero coordinates must be divisible by $`p`$, giving at most $`O(W/p^2)`$ points.

Write $`(x_2,x_3)=g y`$ with $`g>0`$ and $`y`$ primitive. For $`t=1,1/2,1/4,\ldots`$ group the planes according to

```math
t/2<\max(|y_1|/D,|y_2|/R)\le t.
```

There are $`O(Bt^2)`$ such $`y`$ since both coordinates are nonzero. Each plane of parameter $`y`$ has primitive coordinates $`(x_1,g)`$ with $`|x_1|\le A`$, $`1\le g<2/t`$. Thus there are $`O(Wt)`$ points in the group. A nonaxis direction modulo $`p`$ belongs to $`O(1+Bt^2/P)`$ planes in the group, since its last two coordinates specify the direction of $`y`$ and we can use the [planar count](planar.md#1-one-prime). Here and below nonaxis excludes the first axis direction.

In each plane subtract the mean of the restricted tests and use (1) at area $`O(A/t)`$. The sum of their squared norms over planes and primes is at most $`O((1+Bt^2/P)P(1+S))`$ by the multiplicity bound and the deletion of the first axis. Cauchy on the points gives for these centered terms in (9) at scale $`t`$

```math
\begin{aligned}
  &\ll \frac{\sqrt{Wt(P+A/(Pt))(1+Bt^2/P)P(1+S)}}{W}\\
  &\ll \sqrt{1+S}\left(\sqrt{tP^2/W}+\sqrt{P t^3/A}
    +1/\sqrt B+t/\sqrt P\right).
\end{aligned}
```

Here $`1/R\le t\le1`$. The sum of the parentheses is $`O_\kappa(P^{-\kappa/2})`$ when $`R\ge P^\kappa`$ and bounded in general, since the term without $`t`$ contributes $`O(\log(2B)/\sqrt B)`$.

## 4. One more planar bound

The mean on the plane of parameter $`y`$ after the axis deletion is

```math
m_p(y)=\frac{p}{p+1}\frac1{p^2}
\sum_{\substack{v\in\mathcal D_{p,3}\\ v_1=0}}\gamma_{p,v}
(p1_{\{(v_2,v_3)\cdot y=0\}}-1).
```

Indeed average over the $`p`$ representatives $`(x_1,y)`$ with $`x_1\bmod p`$ and one deleted direction. Each $`v`$ with $`v_1\ne0`$ gives zero after this average.

The function $`m_p`$ is bounded by $`O(1/P)`$, has mean $`O(1/P^2)`$ over directions of $`y`$, and has squared counting norm $`O(1/P)`$. Hence its contribution in (9) is always $`O(1)`$. If $`B\ge P^{1+5\kappa}`$, subtract the new means at cost $`O(1/P)`$ and apply (1) to the primitive $`y`$ at area $`O(Bt^2)`$. The number of points per $`y`$ is $`O(A/t)`$. By Cauchy the normalized absolute contribution of the centered part at scale $`t`$ is

```math
\ll\frac{A/t}{W}\sqrt{B t^2(P+B t^2/P)}
  \ll\sqrt{P/B}+t/\sqrt P.
```

Summing over $`t`$ costs $`O_\kappa(P^{-\kappa})`$. This argument sums the absolute values after summing the centered functions over primes, as permitted by (9) since $`b(x)`$ is independent of the prime.

Combining §§2–4 and absorbing terms proportional to $`\sqrt{1+S}`$ proves (2). Explicitly $`S\le a\sqrt{1+S}+b`$ with $`a,b\ge0`$ implies $`S\le 2a+a^2+2b`$ by $`\sqrt{1+S}\le1+\sqrt S`$.
