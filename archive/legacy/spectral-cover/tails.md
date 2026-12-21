# Absolute Fourier tails for three full counts

[Main results and proof index](README.md)

Use only (1) of [the setup](README.md#1-deleting-prime-ranges). Consider coefficients $`c_{v,k}`$ on the nonzero harmonics, possibly from different assignments in the three positions, satisfying

```math
|c_{v,k}|\le\min(N^{-1+o(1)},O(1/|k|)). \tag{5}
```

Sum absolute products over

```math
a x+b y+d z=0,\qquad a b d\ne0.
```

For **distinct** labels and any fixed $`\delta>0`$, the part on which

```math
H=\max(|a|,|b|,|d|)>N^{1+\delta}
```

is $`O(N^{-\xi})`$ for some $`\xi>0`$. The entire sum on distinct labels is at most $`N^{o(1)}`$.

## 1. Counting beyond the basic height

For any $`L\ge N`$ the number on distinct labels with $`H\le L`$ is at most

```math
N^{2+o(1)}L+N^{3-\mu+o(1)}L^2. \tag{6}
```

Indeed fix the labels and include the origin among the coefficient vectors. If these vectors span the plane, take all integer solutions in the plane inside the same box, including any with zero components. Their number is $`O(L^2 N^{-\mu+o(1)})`$. To see this, triangulate their convex hull using all these points. Every triangle has area at least half the length of the primitive normal $`(x,y,z)/\gcd(x,y,z)`$ by its nonzero integral cross product. There are at least the number of points minus two triangles, and the total area is $`O(L^2)`$. Sum over the at most $`N^3`$ triples.

If instead all nonzero vectors counted at this triple lie on one line and there is at least one, take the primitive generator of height $`H_*`$. Each triple with $`H_*>N`$ contributes at most $`2L/N`$. For $`H_*\le N`$ divide the heights into dyadic intervals with upper end $`D\le N`$. By [the raw count](../raw-relations/README.md#1-statements) there are at most $`N^{2+o(1)}D`$ primitive generators with labels in the interval, and $`O(L/D)`$ multiples per generator. This proves (6).

## 2. Weighted tails

On $`L<H\le2L`$, the second largest absolute coefficient is at least $`L N^{-o(1)}`$ by the speed comparison. Thus for $`N\le L\le N^2`$, the weighted sum on this band by (5) and (6) is at most

```math
N^{1+o(1)}/L+N^{2-\mu+o(1)}.
```

This suffices upon dyadic summation. For $`H\le N`$, the raw count and the first bound in (5) give the subpower total.

For $`L\ge N^2`$, fix a smallest absolute coefficient, say $`|a|`$, and its sign. Summing its weight up to $`2L`$ costs $`O(\log L)`$. At each choice and each triple of distinct labels, the remaining two coefficients have at most $`O(1+L N^{-\mu+o(1)})`$ possibilities, by their linear equation and the gcd bound. Their product weight is at most $`N^{o(1)}L^{-2}`$. Thus summing all these bands over all triples costs

```math
\sum_{L=N^2,\,2N^2,\ldots}
N^{3+o(1)}L^{-2}(\log L)
(1+L N^{-\mu+o(1)})=O(N^{-1+o(1)}),
```

where the scales double. This proves both assertions.

## 3. Exactly two labels

Suppose $`x=y\ne z`$. Then

```math
a+b=j z/g,\qquad d=-j x/g,\qquad
g=(x,z),\quad j\ne0.
```

For $`k\ne0`$ we have

```math
\sum_{\substack{a+b=k\\a b\ne0}}\frac1{|a b|}
  \ll\frac{\log(2+|k|)}{|k|}.
```

Indeed for positive $`k`$ use partial fractions on $`1\le a<k`$ and on $`a>k`$ and then symmetry. This bounds the absolute sum over the three coefficients at fixed labels by $`N^{-2\mu+o(1)}`$, summing over $`j`$ with (5) and (1). The sum over exactly two labels is therefore negligible. The same estimate without the logarithm applies to distinct-label terms in quadratic moments by summing the matched frequencies alone.
