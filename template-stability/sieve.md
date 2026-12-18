# A sieve within the remaining window

[Main results and proof index](README.md)

Use [the local tests](inverse.md) and [the count of exceptional indices](scales.md), in particular (14). We have $`h/2\le m\le r=o(n)`$. In all that follows restrict to the paired holes with $`d\le D_*=A_1 m\log(2m)`$. There are $`m+o(m)`$ of them and $`H(q)\le1`$ except at $`o(m)`$ of them.

## 1. A short sieve

Write $`Z_*=2D_*`$ and

```math
f_*(q)=\prod_{p\mid q,\ p\le Z_*}(1-1/p)^{-1}.
```

As in (6), for any interval of length $`D`$ among the $`q`$,

```math
\sum f_*(q)^2\ll D+\log^2(2m). \tag{15}
```

Fix any integer $`K\ge1`$. Apart from $`o_K(m)`$ possible $`q`$ in the window, the following holds simultaneously for every $`m/K\le Y\le Z_*`$ and interval $`I\subset [1,Y]`$ of length at least $`Y/10`$,

```math
\#\left\{F\in I\cap\mathbb Z:
  \left(F,q\prod_{p\le K}p\right)=1\right\}
  \gg \frac{Y}{f_*(q)\log(2K)}. \tag{16}
```

The implied constant is absolute.

Indeed take $`Z=\log^4 m`$ and sieve first by the primes up to $`Z`$ dividing $`q`$ or at most $`K`$. Eventually $`K\le Z`$. For this set of primes $`\mathcal P`$, inclusion-exclusion through an odd order $`s\asymp\log\log Z`$ gives a lower bound

```math
|I|\left(\prod_{p\in\mathcal P}(1-1/p)
  -O((\log Z)^{-3})\right)-O((2Z)^{s+1}).
```

To see the error bound, take the implied constant in $`s`$ sufficiently large. The omitted product terms have absolute sum at most $`\sum_{j>s}T^j/j!`$ with $`T=\sum_{p\le Z}1/p=O(\log\log Z)`$ by Mertens. Using $`j!\ge(j/e)^j`$ gives the asserted bound. The rounding error is $`m^{o(1)}`$. The product is both $`\gg1/\log Z`$ and $`\gg1/(f_*(q)\log(2K))`$.

Since all $`F`$ are positive and at most $`Y`$, the remaining cost is at most $`Y\sum_{Z<p\le Z_*,\,p\mid q}1/p`$. The sum of these reciprocal sums over the entire window is

```math
\ll D_*/Z+\log\log Z_*.
```

This follows by counting multiples. Thus the reciprocal sum exceeds $`(\log Z)^{-2}`$ at only $`o(m)`$ places. This proves (16).

## 2. Controlling the multipliers

At such a paired hole take $`Y=\min(Y_q,Z_*)`$, which is still at least $`2d`$. We can take $`L\ll m`$ in (5). In fact when $`D_*<n/10`$ we have $`d+F<n/2`$, so the bound $`k'd'+F<q`$ in [the local inequality](inverse.md#2-the-local-inequality) excludes every insertion paired at $`d'\ge d`$. Only $`m+o(m)`$ others need be counted. When $`D_*\ge n/10`$ we have $`r\le m+O(\log n)+u=O(m)`$ by (12) and (8).

There is an absolute constant $`A_2`$ such that

```math
Y_q=kd\le A_2 m f_*(q) \tag{17}
```

except at $`o(m)`$ holes in the window. To prove this, first require $`d\ge\eta m`$ for a fixed $`\eta>0`$. Apply (16) to $`d<F<3Y/4`$ with no extra primes, using the proof of (16) with $`K=1`$ and lower endpoint $`\eta m`$ in place of $`m`$. This gives $`M(q,Y)\gg Y/f_*(q)`$ outside $`o_\eta(m)`$ exceptions, with absolute constant. Hence when $`H(q)\le1`$ and $`Y>A_2 m f_*(q)`$, (5) gives a contribution $`\gg d/f_*(q)`$ for $`A_2`$ sufficiently large. The count of such holes is $`o(m)`$ after taking limits. Indeed the count with $`d/f_*(q)<\delta m`$ is $`O(\delta^2 m/\eta)`$ by (15) on dyadic bands starting at $`\eta m`$. The remaining count is $`o_\delta(m)`$ by (2). Send $`\delta`$ to zero, then $`\eta`$ to zero, discarding at most $`\eta m`$ holes at the lower endpoint.

This proves (17) with $`Y`$ in place of $`Y_q`$. If $`Y=Z_*`$ and the resulting inequality holds, then $`f_*(q)\gg \log(2m)`$. By (15) over the whole window there are $`o(m)`$ such holes. This proves (17).

The following bounds now hold for each fixed $`K\ge2`$. Outside $`O(m/K)+o(m)`$ holes in our window,

```math
f_*(q)\le K,\qquad k\le K,\qquad
kd\le A_2 K m. \tag{18}
```

The constants in the $`O`$ terms are absolute. For $`2^j K<f_*(q)\le2^{j+1}K`$ use (17) and then (15) on $`d\le A_2 m 2^{j+1}K`$. Divide by $`(2^j K)^2`$ and sum over $`j\ge0`$. For $`k>K`$ split instead at $`2^j\le f_*(q)<2^{j+1}`$ and use (15) on $`d\le A_2 m2^{j+1}/K`$. Summation gives the same bound.

## 3. The final test

Fix a sufficiently large absolute $`B_0`$. By (18) and (8) there are $`\gg m`$ paired holes in the window with

```math
m/2\le d\le A_2 B_0 m,\qquad f_*(q)\le B_0,\qquad H(q)\le1.
```

Take a large integer $`K`$ fixed independently of $`n`$. Test instead

```math
d<F<5d/4,\qquad (F,q\prod_{p\le K}p)=1,\qquad 2/3<x<3/4.
```

The number of choices of $`F`$ is $`\gg m/\log(2K)`$ at each such hole outside $`o_K(m)`$ exceptions by (16) with $`Y=5d/4`$. We still have $`xF<d`$ and $`x>d/Y_q`$. The retained template speeds miss, and a fraction at least $`\exp(-2)`$ of the lifts avoid all zero obstructions.

By the restriction in [the local inequality](inverse.md#2-the-local-inequality), a paired insertion can give a nonzero obstruction only at $`d'<d`$, hence inside our window. If it satisfies (18), write it as $`w=k'(n-d')`$. Its obstruction would require

```math
k'(d-d')\equiv eF\bmod q,\qquad |wx-ne|\le q,
  \qquad 1\le e\le k'.
```

Both sides of the congruence are $`O_K(m)=o(n)`$ and $`q\sim n`$, so they are equal. Since $`F>d`$ this gives $`0<e<k'`$, contradicting $`k'\mid eF`$ and $`(k',F)=1`$.

The remaining insertions cost in total $`O(m/K)+o_K(m)`$ in normalized $`x`$ length at each hole, by (18), (8) and the nonzero estimate with $`C_Y`$ replaced by $`1`$. The available length is $`\gg m/\log(2K)`$ with absolute constant. For a sufficiently large fixed $`K`$ this leaves $`\gg_K m`$ at each of $`\gg m`$ holes. By disjointness in (4) and $`n/q\ge1`$, we obtain $`n^2p_n(V)\gg_K m^2`$, contradicting (2). This proves [the theorem](README.md#1-theorem).
