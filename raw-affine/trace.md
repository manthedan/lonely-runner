# Divisibility along rational ratios

[Main results and proof index](README.md)

For nonzero reals $`u,v`$ let $`H(u/v)=\max(|a|,b)`$ if $`u/v=a/b`$ in lowest terms with $`b>0`$. For irrational ratios set the height to infinity. Throughout, power savings and subpower costs refer to $`N\to\infty`$.

## 1. A kernel estimate

On any set of at most $`N^C`$ nonzero reals, with $`C`$ fixed, the symmetric matrix

```math
G(u,v)=\frac{1_{H(u/v)\le N^C}}{H(u/v)}
```

has $`\ell^2`$ operator norm $`N^{o(1)}`$ or smaller. This also bounds submatrices, with the two vertex sets allowed to overlap. Any further entrywise restrictions cost nothing by nonnegativity.

For an even, fixed integer $`k`$ expand the trace of $`G^k`$ in closed walks. Write the successive ratios as $`a_i/b_i`$. We have

```math
\prod_i |a_i|=\prod_i b_i,\qquad |a_i|,b_i\le N^C.
```

With the signed numerators fixed, there are at most $`N^{o(1)}`$ choices for all denominators, by applying the divisor bound to a number at most $`N^{Ck}`$. All ratios and the starting vertex determine the walk. Bounding the weight by $`\prod_i |a_i|^{-1}`$, the sum over the numerators costs $`O_C(\log N)^k`$. Hence $`\|G\|^k\le\operatorname{tr}(G^k)\le N^{C+o(1)}`$. Let $`k`$ be arbitrarily large.

## 2. Divisor lists at starting vertices

Fix $`\epsilon,C>0`$. Use two sets $`U,V`$ of at most $`N`$ nonzero reals, in separate copies, and $`N^\epsilon/2\le H\le N^C`$. At each $`u\in U`$ prescribe a list of positive integers at least $`N^\epsilon`$. Join it to $`v\in V`$ if

```math
\frac uv=\frac ab,\quad \gcd(a,b)=1,\quad b>0,\quad
H\le\max(|a|,b)\le2H,\quad
d\mid a+b\ \text{or}\ d\mid a-b\quad\text{for some listed }d.
```

**Lemma.** There are $`\xi,\gamma>0`$, depending only on $`\epsilon,C`$, for which lists of size at most $`N^\xi`$ give at most $`N^{1-\gamma}H`$ edges for large $`N`$.

It suffices to exclude sequences with subpower list sizes and $`\ge N^{1-o(1)}H`$ edges. Otherwise taking $`\xi,\gamma\to0`$ gives just such a sequence. The first estimate, with $`C`$ enlarged, gives

```math
\sum_{u\in U}\deg(u)^2+\sum_{v\in V}\deg(v)^2
  \le N^{1+o(1)}H^2.
```

Indeed the adjacency matrix is bounded entrywise by $`2HG`$, and we can apply it and its transpose to vectors of ones. Deleting vertices above a suitable degree $`H N^{o(1)}`$ keeps at least half the edges by the square bound. For example use twice the sum of squares divided by the number of edges.

Choose a large fixed $`k`$ divisible by $`64`$. The trimmed graph has $`\ge H^k N^{-o(1)}`$ closed walks of length $`k`$ starting in $`U`$, since their number is the sum of $`k`$-th powers of the singular values of its bipartite adjacency matrix and the largest singular value is at least the number of edges divided by $`N`$.

## 3. Counting the same walks

For each walk write consecutive signed ratios as $`a_i/b_i`$ as before, using the direction of travel. At odd $`i`$ we have the divisibility at the current vertex. Fix an array of positive integers for the walk satisfying

```math
|a_i|=\prod_j c_{ij},\qquad b_i=\prod_j c_{ji},\qquad c_{ii}=1.
```

Such an array exists by matching copies of each prime between the two products in §1. Primitivity excludes diagonal matches.

Call $`i`$ poor if $`\prod_{j>i}c_{ij}c_{ji}<H^{1/2}`$. Given the starting vertex and all earlier ratios, the factors of $`|a_i|,b_i`$ from $`j<i`$ have respective products dividing $`\prod_{j<i} b_j`$ and $`\prod_{j<i}|a_j|`$. There are $`N^{o(1)}`$ choices for these two products, and the number of pairs of positive integers with product $`<H^{1/2}`$ is at most $`H^{1/2}N^{o(1)}`$. Thus a poor step has at most $`H^{1/2}N^{o(1)}`$ choices, including the sign. Other steps have at most $`HN^{o(1)}`$ choices by trimming. Specifying the poor odd steps in advance therefore bounds walks with at least $`k/4`$ of them by

```math
N^{1+o(1)}H^{k-k/8}.
```

In every other walk at least $`k/4`$ odd indices have future product at least $`H^{1/2}`$. Choose one orientation, rows or columns, where at least $`k/8`$ of them have future product at least $`H^{1/4}`$. Use rows first. A subset $`I`$ of these indices satisfies

```math
|I|\ge k/64,\qquad \prod_{j>i,\ j\notin I}c_{ij}
  \ge H^{1/32}\quad(i\in I).
```

Indeed select candidates independently with probability $`1/2`$. Given that a candidate is selected, at least half its total future logarithmic weight remains in expectation on unselected indices. With probability at least $`1/3`$ it retains at least a quarter of the total. Some choice therefore has at least $`k/48`$ selected successes. Discarding failures only increases the retained weights.

Fix the signs, the orientation, $`I`$, and dyadic intervals for all array entries. There are $`N^{o(1)}`$ such data. The product of the upper endpoints of the intervals is $`O_k(H^k)`$. Pay $`N`$ for the starting vertex. Fill all entries except $`c_{ij}`$ with $`i\in I`$, $`j>i`$, $`j\notin I`$, at the cost of their upper endpoints.

Fill the remaining rows in increasing order of $`i\in I`$. At each, the earlier ratios are fully known, since every unset entry has both indices at least $`i`$. This determines the actual divisor list. The denominator $`b_i`$ is known, since no omitted column belongs to $`I`$. The fixed part of $`|a_i|`$ must be coprime to any successful $`d`$ by the divisibility and primitivity. Thus for each list entry and choice of sign in the divisibility, the remaining row product is prescribed modulo $`d`$. If its upper-endpoint bound is $`Q`$, there are at most

```math
N^{o(1)}(1+Q/N^\epsilon)
```

choices for all its entries by the divisor bound on each possible product. Since $`Q\ge H^{1/32}`$ this saves at least $`N^{\epsilon/40}`$ over the bound $`Q`$ for large $`N`$. The column orientation uses the same argument interchanging numerator and denominator, with the signed numerator fixed.

Consequently these walks number at most $`N^{1+o(1)-k\epsilon/2560}H^k`$. For sufficiently large fixed $`k`$ both upper bounds contradict the lower bound in §2. This proves the lemma.
