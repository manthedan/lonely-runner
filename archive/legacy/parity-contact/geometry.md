# Contact at an endpoint

[Result](README.md) · [Averaging](average.md)

This chapter is deterministic. Use a locally finite family of intervals $`I_x`$ with positive lengths $`L_x`$ and centers $`s_x`$. Require only finitely many intervals to meet each compact set, also after doubling the lengths. Each interval has a color zero or one. Write $`N_1`$ for the ordinary count and $`N_{2,j}`$ for the count of color $`j`$ with **doubled** lengths and the same centers. Put

```math
\mathcal D(W)=\int_W \left(|N_1-1|+|N_{2,0}-1|+|N_{2,1}-1|\right).
```

## 1. One interval

Fix $`0<\epsilon<1/32`$. For a root $`x`$ write $`s=s_x`$, $`L=L_x`$ and set

```math
W_x=[s-L/2,s+5L/4],\qquad J=[s+L/2,s+L].
```

**Lemma 2.** If $`\mathcal D(W_x)<\epsilon L`$, there is an interval $`y`$ of the opposite color with

```math
I_y\cap J\ne\varnothing,\qquad L_y\ge L/8,\qquad
|s_y-s-(L+L_y)/2|\le\epsilon L. \tag{2}
```

Let $`j`$ be the color of $`x`$. The doubled $`x`$ covers all of $`J`$. Apart from a set of length at most $`\mathcal D(W_x)`$, each point of $`J`$ belongs to an ordinary interval of the other color. Indeed a point outside the ordinary intervals contributes to the first error. An ordinary interval of color $`j`$ covering a point in the interior of $`J`$ there gives a doubled overlap with $`x`$.


Suppose all the opposite-color intervals meeting $`J`$ have lengths less than $`L/8`$. After doubling, they are inside $`J^+=J+[-3L/16,3L/16]\subset W_x`$. Their total doubled length is at least $`2(|J|-\mathcal D(W_x))`$, whereas the doubled count of that color has integral on $`J^+`$ at most $`|J^+|+\mathcal D(W_x)`$. This would give $`3\mathcal D(W_x)\ge L/8`$, a contradiction.

Take a resulting $`y`$ of length at least $`L/8`$ and write $`u`$ for its left endpoint, $`r=s+L/2`$. If $`u<r-\epsilon L`$, its overlap with $`x`$ in ordinary lengths is at least $`\epsilon L`$. If $`u>r+\epsilon L`$, consider

```math
[u-\epsilon L,u]\subset J.
```

Both doubled intervals cover this segment, since $`L_y/2\ge L/16`$. Neither ordinary interval covers any interior point of the segment. Such a point is either uncovered or covered by a third interval giving doubled excess in one of the colors. This costs at least $`\epsilon L`$ in $`\mathcal D(W_x)`$, again impossible. This proves (2).

## 2. Summing lengths

Take $`0<a<M/256`$. Let $`R_\epsilon`$ sum $`L_x`$ over roots with $`|s_x|\le M`$ admitting a distinct partner $`y`$ with

```math
L_x,L_y\in[a,M],\qquad L_y\ge L_x/8,\qquad
|s_y-s_x-(L_x+L_y)/2|\le\epsilon L_x.
```

Count the root only once, without requiring a particular color.


Set $`I=[-M,M]`$, $`I'=[-9M/10,9M/10]`$. Let $`T`$ be the integral on $`I'`$ of the ordinary count restricted to lengths outside $`[8a,M/32]`$. Let $`Q`$ be the number of ordinary intervals of length above $`M`$ meeting $`I`$. Then

```math
R_\epsilon
  \ge |I'|(1-Q)-T-
  \left(1+\frac{7}{2\epsilon}\right)\mathcal D(I). \tag{3}
```

It suffices to consider $`Q=0`$. Except on length at most $`T+\mathcal D(I)`$, each point of $`I'`$ lies in an ordinary interval $`I_x`$ with $`8a\le L_x\le M/32`$. We have $`W_x\subseteq I`$, using $`9/10+(1/2+5/4)/32<1`$. If Lemma 2 applies, its partner has length at least $`a`$ and at most $`M`$ by $`Q=0`$, so $`x`$ is counted in $`R_\epsilon`$.

For the other such roots take a minimal subcover of the union of their $`W_x`$ by these same intervals. Its multiplicity is at most two. Indeed among any three meeting at one point, the two reaching the extreme left and right ends together cover the third, or one contains the other two. By minimality this is impossible. Each chosen interval has length $`7 L_x/4\le 7\mathcal D(W_x)/(4\epsilon)`$. The union therefore costs at most $`7\mathcal D(I)/(2\epsilon)`$ in length. This gives (3).
