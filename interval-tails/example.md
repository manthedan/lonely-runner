# Vanishing projection weights with a divergent mixed third moment

[Main results and proof index](README.md)

## 1. Three sparse lists

The power condition in [the mixed estimate](moments.md#4-a-product-with-no-truncation) cannot simply be replaced by $`w=o(1)`$, even by $`\omega=o(1)`$ in the notation of [Projection Cuts](../projection-cuts/README.md#1-the-projection-theorem). We construct $`X,U,V`$ as there, with $`U,V`$ measurable in $`Gt`$, satisfying

```math
\mathbb EX+\mathbb EU+\mathbb EV=o(1),\qquad
\mathbb E[XUV]\longrightarrow\infty.
```

All three counts use disjoint lists with a combined $`o(N)`$ speeds, with at most one positive weight per center even in the union. In particular these are triples of distinct centers. Every two distinct speeds have reduced pair height greater than $`N^6`$ for large $`N`$.

Use the construction in [Distinct Tails, the endpoint example](../distinct-tails/sharp.md) with integer $`L\to\infty`$ and

```math
N=\lceil L^2(\log L)^{1/4}\rceil,\qquad D=L^{16}.
```

Let $`G`$ be a prime tending to infinity with $`G=o(\sqrt{\log L})`$. For $`v=a+Db`$ use only

```math
1\le a\le L,\quad L<b\le2L,\quad (a,b)=1,\quad G\nmid v.
```

Split $`(L,2L]`$ into three successive intervals of equal length, open on the left and closed on the right. Assign each $`v`$ by its $`b`$ to one of the three lists. At uniform $`x`$ modulo one let $`T_i(x)`$ count, on list $`i`$, all

```math
|vx-m|\le1/N,\qquad v/\gcd(v,m)>2L^2.
```

Define $`X(t)=T_1(t)`$, $`U(t)=T_2(Gt)`$, $`V(t)=T_3(Gt)`$. Thus the second and third lists actually use speeds $`Gv`$. The restriction on the numerator depends only on its gcd with the actual speed, since $`v\mid Gv`$.


The primitive rows are nonparallel, so for two different rows the gcd of the base speeds divides a nonzero determinant of absolute value at most $`2L^2`$. The gcd of the actual speeds is at most $`2GL^2`$ and the larger speed is at least $`DL`$, giving the claimed height. Furthermore, any common center after multiplication by $`G`$ must have reduced denominator dividing **both base speeds**, hence at most $`2L^2`$. The centers from the second and third lists retain denominator greater than $`2L^2`$ under that multiplication, and the same holds for the first list by coprimality to $`G`$. This proves disjointness of retained centers.

Each count has mean at most $`2L^2/N`$. For the first list $`\omega=1/G`$, since all orders are $`G`$. Yet

```math
\overline X(x)=\frac1G\sum_{j\bmod G}X((x+j)/G)\ \ge\ \frac{T_1(x)}G.
```

Indeed given a hit at $`m/v`$ choose the unique branch $`j`$ with $`G\mid m+vj`$. The new numerator $`(m+vj)/G`$ has the same gcd with $`v`$ and the error is divided by $`G`$. Thus

```math
\mathbb E[XUV]\ge G^{-1}\mathbb E[T_1T_2T_3]. \tag{9}
```

## 2. The common large values

In each sufficiently large dyadic interval $`[Q,2Q)`$ with $`2Q\le\sqrt L`$ use those $`q`$ with $`\varphi(q)/q\ge1/5`$ and $`G\nmid q`$. There are $`\gg Q`$ such $`q`$ by [the good denominator count](../distinct-tails/sharp.md#1-many-nonparallel-rows-on-a-congruence), dropping at most $`2Q/G`$ multiples of $`G`$.

For each unit $`r\bmod q`$ and $`s\bmod q`$, in **each** of the three blocks of $`b`$ there are $`\gg L^2/q`$ retained rows with $`ar+bs\equiv0\bmod q`$. Indeed the same calculation as in that denominator count applies. The block supplies $`\gg L`$ integers $`b`$ coprime to $`q`$ by complete periods. Summed over these $`b`$ the number of primitive solutions is

```math
\frac Lq\sum_b\frac{\varphi(b)}b+O(L\log L)\gg L^2/q,
```

using Cauchy–Schwarz and $`\sum_{b\le2L} b/\varphi(b)\ll L`$. Since $`G\nmid q`$, excluding $`G\mid a+Db`$ loses at most $`1+L/(qG)`$ choices per $`b`$.


As in [the endpoint times argument](../distinct-tails/sharp.md#2-the-times), put $`\rho=1/(4LN)`$. For each $`q,r,s`$ take

```math
\|x-r/q\|\le \rho,\qquad \|Dx-s/q\|\le \rho.
```

These events are disjoint by rational spacing. Each has measure $`4\rho^2+O(\rho/D)`$ by counting full periods in the first interval. Every row on the congruence hits since $`(a+b)\rho<1/N`$. Exclude times within $`1/(NDL)`$ of any rational of denominator at most $`2L^2`$, costing $`O(L^4/(NDL))=o(\rho^2)`$ even per event. All these hits now pass the numerator condition.

Thus (9) gives

```math
\mathbb E[XUV]\gg
  \frac1G \sum_q q\varphi(q)\rho^2 (L^2/q)^3
  \gg \frac{(L^2/N)^2\log L}{G}\longrightarrow\infty.
```

The means and second moments are bounded by (2) and the trivial mean bound. Consequently $`\mathbb EX\,\mathbb E[UV]=o(1)`$. The unbounded discrepancy comes from rare large counts, with no contradiction to factorization for bounded tests.
