# A uniform uncovered fraction for the recurrent part

[Main results](README.md) · [Conditional means](means.md)

Suppose interval lengths $`\ell`$ are given by the extra marks. Use the ordered cosets of [the conditional mean theorem](means.md#3-passing-to-all-the-blocks). Write $`w_i`$ for the mean multiplicities contributed by the positive blocks, indexed in decreasing order, breaking ties by the first coset index. Suppose

```math
\sum_i w_i\le2,\qquad w_i\le1\text{ for all }i. \tag{12}
```

These hypotheses apply in a hard cover of total mean $`m\le2`$ by [the block covering bound](../prime-ratios/coverage.md#1-the-classes-to-be-removed). Let $`Y`$ be the union of all positive blocks.

## 1. Conditioning on rates

Work conditionally on the list of intensity measures for the blocks on the extra marks. Conditional on this list each block retains its factorial product pairs. Here are the details. The random ordering of tied cosets is preserved in law by each residue projection, since the bijection preserves the rates, and block membership is likewise preserved. The intensity lists are unchanged on projection. For any fixed indices the component intensities are the given measures times Lebesgue measure in time and Haar measure on $`K`$, by the rate preservation on all mark sets and all residues. For countably many cosets use monotone convergence in the component.

Apply [the marked product argument](../prime-atoms/transfer.md#3-a-product-formula-with-one-class-marked) with indicators of the selected block at both endpoints and any additional bounded nonnegative function of the list. The law with the random ordering has the original marginal, so the domination required there holds. Explicitly, the bounded pair density in the real gap with these weights and any endpoint length tests is constant on each half-line by inserting the normalized count of agreement primes and projecting. All the added tests are preserved on retained pairs. Averaging over long separations identifies the constants by component rates. This gives the product assertion on disintegration, using a countable determining family. We will only need times and lengths in this assertion.

By [Theorem 1](README.md#2-conditional-intensities) each block still has its specified conditional first intensity given all other positive blocks. Indeed the identity holds in the real components with these prescribed rates, and we can integrate over those components. Write $`\nu_i`$ for the length intensity measure of block $`i`$, so $`w_i=\int\ell\,d\nu_i`$.


## 2. Keeping a gap when adding a block

For a collection $`D`$ of blocks let $`r_D`$ be the conditional probability, given the list in §1, that its intervals all miss zero. When adding a block $`B`$ outside $`D`$, the conditional first moment gives

```math
r_{D\cup B}\ge (1-w_B)r_D. \tag{13}
```

This follows by bounding the probability of a $`B`$ hit by its mean given $`D`$ on the event of a $`D`$ miss.

We need a second estimate for blocks close to weight one. Put

```math
d_B(s)=\int\min(s,\ell)\,d\nu_B,\qquad
d_D(s)=\sum_{i\in D} d_i(s) \qquad (s\ge0).
```

For the two test times $`0,s`$, let $`X_0,X_s`$ be their $`B`$ cover counts and let $`L,R`$ count $`B`$ intervals covering just the first or just the second time, respectively. Then

```math
L\le LR+(X_0-1)_+ + 1_{\{X_s=0\}}.
```

Indeed $`R\ge1`$ suffices by the product term. If $`R=0`$ and $`X_s>0`$, at least one interval is common, giving $`L\le X_0-1`$. Otherwise $`L\le X_0`$ suffices.

Use this inequality on the event $`E`$ that $`D`$ misses both times. It has probability at least $`r_D-d_D(s)`$ by counting arrivals. Given $`D`$ the expected number $`L`$ is $`d_B(s)`$ and the expected value of $`(X_0-1)_+`$ is $`w_B-1+\Pr(X_0=0\mid D)`$, at most $`\Pr(X_0=0\mid D)`$. Also $`\mathbb E LR=d_B(s)^2`$ by the product pair formula since the two types of intervals are disjoint. Thus

```math
2r_{D\cup B}
  \ge d_B(s)\big(r_D-d_D(s)-d_B(s)\big). \tag{14}
```

Here the two miss probabilities after adding $`B`$ use stationarity. We may take rational $`s`$ first and use continuity of $`d_i(s)`$ to take any $`s`$ after disintegration.


## 3. Two large blocks suffice

A single block has miss probability at least $`1/8`$. Use (13) if its weight is at most $`1/2`$, and otherwise take $`D`$ empty and $`d_B(s)=1/2`$ in (14). Such a choice is possible because $`d_B`$ is continuous and increases from zero to $`w_B`$.

For two blocks of weights above $`31/32`$ take $`s`$ with $`d_1(s)+d_2(s)=1/16`$. Call the block with larger $`d_i(s)`$ the block $`B`$, and take the other alone as $`D`$. By (14),

```math
r_{D\cup B}\ge \frac12\,\frac1{32}
  \left(\frac18-\frac1{16}\right)=\frac1{1024}.
```

There are at most two blocks above $`31/32`$. If their number is $`j=0,1,2`$, the remaining blocks have individual weights at most $`31/32`$ and sum at most $`2-31j/32`$. Thus their product of $`1-w_i`$ is at least

```math
(1/32)^{2-j}\,\frac{15}{16}.
```

Indeed for any two weights strictly between the endpoints, moving as much of the smaller as possible to the larger can only lower the product. Apply first to finite lists and pass to the limit. Use (13) to add these remaining blocks, taking decreasing limits of miss events. For all three values of $`j`$ we get

```math
\Pr(Y\text{ misses zero}\mid\text{list})
  \ge\frac{15}{16384}. \tag{15}
```

In a hard cover every such miss requires a hit by the residual process. Its conditional mean multiplicity is $`m-\sum_i w_i`$. Thus

```math
\sum_i w_i\le m-\frac{15}{16384}
```

almost surely. In particular a cover cannot consist solely of points having recurring real gaps.
