# Multiplication by an interval

[Main results and proof index](README.md)

Use the power notation of [the statement](README.md#1-setting). Let $`p\asymp_*P`$ be prime and let $`K\asymp_*P^{1/3}`$ be a positive integer.

**Lemma 3.** Suppose $`S\subset\mathbb F_p^\times`$ has size $`\lesssim K^2`$. There are $`\lesssim K`$ residues $`h\in\mathbb F_p^\times`$ with

```math
\#\{k\in\mathbb Z:0<|k|\le K,\ k h\in S\}\gtrsim K. \tag{4}
```

Here the threshold in (4) is any fixed sequence of size $`\asymp_*K`$. The proof uses the same weighted sum for single edges and for two successive edges.

## 1. A weighted count

For $`\lambda\in\mathbb F_p^\times`$ write $`H(\lambda)`$ for the least maximum norm of a nonzero vector in

```math
\{(a,b)\in\mathbb Z^2:a\equiv\lambda b\bmod p\}.
```

Let $`A`$ be the set in the conclusion, $`M=|A|>0`$, and define

```math
E=\sum_{h,h'\in A}\frac{1_{\{H(h/h')\le K\}}}{H(h/h')}.
```

Count coincidences $`kh=k'h'\in S`$ with $`0<|k|,|k'|\le K`$. By Cauchy and (4) there are $`\gtrsim (M K)^2/|S|\gtrsim M^2`$ such coincidences. At fixed $`h,h'`$ all pairs of multipliers lie on a line through the origin. In fact two independent pairs have determinant a nonzero multiple of $`p`$ with absolute value at most $`2K^2<p`$. The number of possibilities is thus at most $`2K/H(h/h')`$ and is zero if $`H(h/h')>K`$. It follows that

```math
E\gtrsim M^2/K. \tag{5}
```

## 2. Two successive ratios

For some $`1\le R\le K`$ at least $`\gtrsim R E`$ ordered pairs $`h,h'`$ in $`A`$ have $`R/2<H(h/h')\le R`$, by dyadic subdivision. By symmetry and Cauchy there are $`\gtrsim R^2 E^2/M`$ paths of length two with both ratios in this range. Repeated vertices are allowed.

At endpoints $`h,h''`$ put $`\lambda=h/h''`$. Choose one representing pair for each edge, of nonzero integers of absolute value at most $`R`$. The products of the two numerators and two denominators form a vector $`(a,b)`$ of norm at most $`R^2`$ representing $`\lambda`$. These products determine the middle vertex up to $`\lesssim1`$ choices by the divisor bound. The number of nonzero vectors of the indicated size is

```math
\ll R^4/p+
  R^2\,1_{\{H(\lambda)\le R^2\}}/H(\lambda).
```

Indeed in rank two triangulate the points in the square, including zero, using all points as vertices. Each triangle has area at least $`p/2`$. In lower rank use the spacing $`H(\lambda)`$.

Dividing by $`R^2`$ and summing gives

```math
\frac{E^2}{M}\lesssim M^2 R^2/p+
  \sum_{h,h''\in A}\frac{1_{\{H(h/h'')\le R^2\}}}{H(h/h'')}
  \lesssim M^2/K+E.
```

For the second bound the terms beyond height $`K`$ cost at most $`M^2/K`$ altogether. By (5) this implies $`E\lesssim M`$ and hence $`M\lesssim K`$.
