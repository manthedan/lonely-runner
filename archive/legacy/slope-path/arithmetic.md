# A divisibility test along three edges

[Main results and proof index](README.md)

## 1. Common divisors from a determinant

Fix $`\epsilon>0`$. Suppose $`x,y`$ are positive integers of polynomial size in $`N`$, with $`x/(x,y)\ge N^{1+\epsilon}`$. Let $`\mathcal Z`$ be an integer progression of bounded rank and volume $`O(N)`$. Consider an arbitrary family of solutions

```math
A y+B z\equiv0\pmod x,\qquad z\in\mathcal Z,\qquad
0<|A|, |B|\le N^{o(1)}.
```

There is a nonzero integer $`D`$ of size $`N^{O(1)}`$, common to all the solutions, with

```math
B\mid AD. \tag{1}
```

The size bound is uniform in $`x,y`$ and the progression. All subpower errors are uniform as usual.

Write $`z=L j`$ with $`L`$ a fixed integer row and $`j`$ consisting of a one and the zero-based digits of the progression. Every square minor on these rows is $`O(N)`$ by the product of the widths. Choose a fixed integer $`K>1/\epsilon`$. Use the [descending-degree determinant](../slope-sieve/sieve.md#2-selecting-columns-in-descending-degree), with rows formed of

```math
B^k j^\top\quad(0\le k\le K),\qquad
B^k A\quad(0\le k<K).
```

Select independent columns in descending degree, considering the $`A`$ column first within each degree. If an $`A`$ column of degree $`k`$ is skipped, its dependence on strictly higher columns can be cleared with a nonzero coefficient $`D`$ of polynomial size by minors. Dividing each row of this dependence by $`B^k`$ gives (1).

Otherwise take a nonzero maximal minor $`\Delta`$ of the selected columns. Expanding in blocks of equal-degree digit columns gives $`|\Delta|\le N^{K+1+o(1)}`$. Replace each selected $`B^k A`$ column by $`B^k(yA+Bz)`$ in increasing order of degree. The added part belongs to the rational span of selected higher columns, which are still unchanged. Thus the new determinant is $`y^K\Delta`$ and is divisible by $`x^K`$. Hence $`(x/(x,y))^K\mid\Delta`$, impossible by the size bound. This proves (1), with no requirement of many different $`B`$.

## 2. Weighted triples

Take the lists and relation of [Theorem 1](README.md#1-statements), writing the two ordinary positions as $`x,y`$ and the progression position as $`z`$. Write $`a,b,c`$ for their respective signed coefficients. Use the normalization

```math
u_x=\frac{(y,z)}{(x,y,z)},\qquad C_x=|a|/u_x
```

and likewise at $`y,z`$. These are positive integers by primitivity. Put $`w`$ for the normalized weight. At a fixed pair of labels in any two positions the total weight is at most one, the total with $`m\mid C_i`$ opposite the pair is at most $`1/m`$, and at a fixed slope of the two coefficients the total with $`m`$ dividing the opposite coefficient is at most $`1/m`$. We give the normalization in [the application](README.md#2-reduction-to-one-band).

Consider a band

```math
S/2\le\log h\le S,\qquad \log N\le S^{2000},\qquad
H=e^S=N^{o(1)},\qquad S\to\infty.
```

Set $`B_0=\log S`$. Assume the total weight in the band is at least $`N^2 B_0^{-2}`$. Our aim is a contradiction. We may delete total weight $`o(N^2 B_0^{-100})`$ a bounded number of times.

Call a positive integer through $`H`$ admissible if its part on primes up to $`P=\exp((\log S)^2)`$ is at most $`\exp(\sqrt S)`$. Require every $`C_i`$ to be admissible. Indeed at a fixed pair the weight lost is at most

```math
\exp(-\sigma\sqrt S)\prod_{p\le P}(1-p^{-1+\sigma})^{-1},
  \qquad \sigma=(\log S)^{-2},
```

using the opposite divisor estimate. This suffices since the logarithm of the product is $`O(\log\log P)`$ by the reciprocal prime bound. Every positive integer through $`N^{O(1)}`$ has at most $`H^{o(1)}`$ admissible divisors. There are at most $`\exp(\sqrt S)`$ small-prime parts, then at most $`S/(\log S)^2`$ prime factors with repetition chosen from $`O(S^{2000})`$ primes.

At fixed $`x,y`$, use (1) with $`A=b`$ and $`B=c`$. Primitivity gives $`(b,c)\mid x`$, so $`c\mid xD`$. Consequently $`C_z`$ lies on a list of admissible divisors of $`xD`$ of size $`H^{o(1)}`$. The opposite divisor estimate thus allows us to impose

```math
C_z\le H^{o(1)} \tag{2}
```

uniformly. Indeed beyond any fixed power of $`H`$ there is a power saving, and we let this power decrease sufficiently slowly.

## 3. Recovering the two ordinary coefficients

We claim that at fixed $`x,y`$, lists of $`H^{o(1)}`$ choices for $`C_y`$ suffice outside the allowed deletion. By symmetry we shall have the same for $`C_x`$.

Fix $`\zeta>0`$ and restrict to the triples for which the weight at $`x,y`$ with this value of $`C_y`$ is below $`H^{-\zeta}`$. For each $`x`$ view the family as a bipartite graph between the other two positions, with edge weights $`w`$. Take all paths of length three from $`y`$ to a progression label,

```math
y,\ z,\ y',\ z'.
```

Allow repetitions. Write $`b_i,c_i`$ for the coefficients at the ordinary and progression positions of edge $`i`$, respectively. The three congruences modulo $`x`$ give

```math
b_1c_2b_3 y+c_1 b_2 c_3 z'\equiv0\pmod x.
```

Apply (1) to all these paths at the fixed start $`x,y`$. It follows that $`b_2\mid b_1c_2b_3 D`$. Since $`(b_2,c_2)\mid x`$, we have

```math
C_{y'}\mid b_1 b_3 xD, \tag{3}
```

where $`C_{y'}`$ refers to the **second** edge.

Suppose this restricted family has mass $`M_0\ge N^2 H^{-o(1)}`$ on a subsequence. Delete edges incident to vertices of current weighted degree below $`M_0/(4N^2)`$ until stable. The cost is at most $`M_0/2`$ over all anchors. In each remaining graph the sum of products of weights on three-edge paths, added over all anchors, is at least

```math
(M_0/2)(M_0/(4N^2))^2=N^2 H^{-o(1)}.
```

The paths with $`(C_{y'},b_1xD)>H^{\zeta/2}`$ have total weight at most $`N^2 H^{-\zeta/2+o(1)}`$. Indeed after the first edge, $`b_1xD`$ is fixed. Each eligible gcd is an admissible divisor of $`|b_1xD|`$, and the opposite divisor estimate at $`x,z`$ applies to the second edge. Third-edge choices cost at most one.

In the remaining paths, (3) gives

```math
\frac{C_{y'}}{(C_{y'},b_1xD)}\mid b_3.
```

Now fix the **third** edge. There are at most $`H^{\zeta/2+o(1)}`$ choices for $`C_{y'}`$, by listing admissible divisors of $`|b_3|`$ and multiplying them by positive integers through $`H^{\zeta/2}`$. By the restriction on the load of each choice at $`x,y'`$, the sum of the weights of the second edges over all these $`z`$ is at most $`H^{-\zeta/2+o(1)}`$. First-edge choices then cost at most one. Hence these paths also have total weight at most $`N^2 H^{-\zeta/2+o(1)}`$, a contradiction.

Thus for each fixed $`\zeta>0`$ the low-load triples save a power of $`H`$. Choose $`\zeta\downarrow0`$ sufficiently slowly and list all remaining values. The pair bound gives the required list size. This proves

```math
\#\{(C_x,C_y):\text{retained at }x,y\}\le H^{o(1)}. \tag{4}
```
