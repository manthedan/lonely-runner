# Applying the determinant to paths

[Main results and proof index](README.md)

Use the [second range](README.md#2-organizing-the-proof), $`h\le G^2`$, and the same [band and admissibility cut](direct.md#1-a-uniform-divisor-bound). Throughout this range

```math
\log(x/G)\ \ge\ L+\frac{C_d-1}{4}S + A_N J-O(1). \tag{1}
```

Indeed $`\log G\ge\tfrac12\log h\ge S/4`$. The determinant can now absorb a bounded number of edge coefficients in each row. We will use $`P=Q=H^3`$ in the [weighted lemma](sieve.md#1-either-a-height-bound-or-one-common-integer). Its first alternative is impossible since $`3+6d<(C_d-1)/4`$. In each use the modulus is $`x/G`$ at the **starting** pair $`x,y`$.

## 1. The opposite coefficient

For any fixed $`\zeta>0`$ the weight with $`C_z>H^\zeta`$ is $`o(N^2 B_0^{-100})`$. Otherwise choose $`x,y`$ with at least $`B_0^{-101}`$ of this weight on a subsequence and keep $`C_z`$ in a dyadic band $`T/2<C_z\le T`$ retaining at least $`L^{-3}`$. The proof in [the direct application](direct.md#2-the-range-of-larger-coefficients) applies with the same lemma inputs, since $`u_z\le|c|\le H`$. The weight on the lemma's second alternative is at least $`L^{-4}`$ and is bounded above by $`H^{-\zeta+o(1)}`$ by admissibility, a contradiction. Thus we can impose $`C_z\le H^{o(1)}`$ by decreasing $`\zeta`$ sufficiently slowly.

## 2. The other two coefficients

At fixed $`x,y`$ we claim that lists of $`H^{o(1)}`$ choices for $`C_y`$ suffice outside the allowed deletion. Swapping $`x,y`$ gives the same conclusion for $`C_x`$.

For fixed $`\zeta>0`$ retain only edges whose $`C_y`$ has total weight below $`H^{-\zeta}`$ at that pair $`x,y`$. We show the weight of this family is $`o(N^2 B_0^{-100})`$. Otherwise, on a subsequence, discard $`C_y<H^{\zeta/2}`$, costing at most $`N^2 H^{-\zeta/2}`$ by the weight restriction. The remaining mass $`M_0`$ is at least $`N^2 B_0^{-101}`$.

At each $`x`$ regard the family as a weighted graph between the other two positions, allowing parallel edges carrying different relations. Take paths

```math
y,\ z,\ y',\ z'
```

of three edges, with their product weights. Repetitions are permitted. The weighted sum over all $`x`$ and paths is at least $`(M_0/2)(M_0/(4N^2))^2`$. Indeed prune vertices of degree below $`M_0/(4N^2)`$ until stable, losing at most $`M_0/2`$ in all the graphs, then count from each middle edge.

Write $`b_i,c_i`$ for the ordinary and progression coefficients of edge $`i`$ in the order of the path. Let

```math
r=C_{y'}=|b_2|/u_{y'}
```

refer specifically to the second edge. By multiplying the successive congruences at $`x`$ we have

```math
b_1 c_2 b_3 y+c_1 b_2 c_3 z'\equiv0\pmod x. \tag{2}
```

At fixed $`x,y`$ the sum of path weights with a specified $`r`$ is at most $`1/r`$. Indeed after the first edge the opposite divisor bound at $`x,z`$ applies to the second, and continuations have weight at most one.

Call a start $`x,y`$ substantial if it has path weight at least $`L^{-1}`$. These starts account for at least $`N^2 B_0^{-305}`$ total weight for large $`N`$. At each substantial start keep $`T/2<r\le T`$ retaining at least $`L^{-3}`$ weight. Thus $`T\ge H^{\zeta/2}`$. Use the row of $`z'`$ and

```math
y_{\mathrm{lemma}}=y/G,\qquad
c_{\mathrm{lemma}}=r,\qquad
U_{\mathrm{lemma}}=\operatorname{sgn}(b_2)c_1 u_{y'} c_3,\qquad
A_{\mathrm{lemma}}=b_1 c_2 b_3,\qquad
f_{\mathrm{lemma}}=f/G.
```

The progression term in (2) is divisible by $`G=(x,y)`$, so integrality holds. The weight at a single index after normalization is at most $`2L^3/T`$ and we may take $`B=6`$ again. Thus there is a nonzero $`D=D(x,y)`$ of size at most $`\exp(L^3)`$ such that

```math
r\mid D b_1 c_2 b_3
```

on at least $`1/L`$ of the selected normalized weight. As $`(b_2,c_2)\mid x`$, this gives $`r\mid D b_1 x b_3`$. Altogether such paths carry weight at least $`N^2 L^{-6}`$, using just one $`D`$ per substantial start.

Now the [two path bounds](../slope-path/arithmetic.md#3-recovering-the-two-ordinary-coefficients) apply. With the first edge fixed, $`(r,D b_1 x)>H^{\zeta/2}`$ costs at most $`H^{-\zeta/2+o(1)}`$ on the next two edges, by admissible divisors and the opposite divisor estimate. Otherwise $`r`$ is a divisor of $`|b_3|`$ times a positive integer through $`H^{\zeta/2}`$. Fix the third edge, which fixes the pair $`x,y'`$. Thus there are at most $`H^{\zeta/2+o(1)}`$ such choices of $`r`$ by admissibility of its divisor part. They cost at most $`H^{-\zeta/2+o(1)}`$ on the second edge by the restriction to small loads, and the first edge costs at most one. Summing gives at most $`N^2 H^{-\zeta/2+o(1)}`$ in total, impossible. Taking $`\zeta\downarrow0`$ slowly proves the claim by listing the remaining choices.

## 3. Finishing by entropy

We can now use [the conditional entropy bound](../slope-path/entropy.md) without the old restriction $`\log H=o(\log N)`$. We detail why that restriction is immaterial.

* The label sizes are polynomial in $`N`$ with $`\log N=O(S^{2000})`$. The set of frequent primes and the deletion costs in §1 there have precisely the same bounds. The admitted divisor count in [our direct argument](direct.md#1-a-uniform-divisor-bound) still applies to all the nonzero integers in the last step, in particular the products of coefficients and speeds.
* The estimate on the three conditional entropies of $`(u_x,u_y,u_z)`$ in §2 there uses only the pair caps, fixed-slope estimate, prime support bounds, the linear relation and the coefficient bound $`H`$. Multiple edges on the same triple do not affect these estimates. In particular the probability of equal slopes is bounded by the same maximum load, and the nonzero two-row determinants still have size at most $`2H^2`$.
* Sections 1 and 2 above supply exactly the three required coefficient lists. Each coefficient vector at a pair fixes the remaining speed and therefore the edge, with the sign convention of the main statement. Thus the weight bound $`1/h`$ gives the same conditional entropy lower bound.

In particular [§3 there](../slope-path/entropy.md#3-counting-the-remaining-coefficients) gives, on the retained portion with probability proportional to weight,

```math
3\mathbb E\log h
  \le (1-\eta/2)\mathbb E\log(u_xu_yu_z)
  +\mathbb E\log(C_x C_y)+o(S)
```

for a fixed $`\eta>0`$. We have enlarged the first term to include every position. Since $`h\ge u_i C_i`$ in each position, the left side less the two $`C`$ terms is at least $`\mathbb E\log(u_xu_yu_z)`$ and at least $`\mathbb E\log h\ge S/2`$. This is the final contradiction.
