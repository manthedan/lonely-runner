# Exterior products at a shared grid step

[Main results and proof index](README.md)

Use the data, masks, pair caps and parameter conventions of [the separate-grid exterior estimate](../near-linear-pairs/exterior.md#1-exterior-estimate). Every score under consideration has pair heights exceeding $`N^{1+\lambda}`$ for some fixed $`\lambda>0`$. The upper bound sought is (2) there, the product of means summed over the retained Cartesian products, plus $`o(1)`$.

## 1. Arrangements involving a fixed grid class

Call one grid position A. Suppose its labels have representations

```math
v=G n/d,\qquad 1\le d\le N^{o(1)},\quad
1\le n\le N^{1+o(1)} \tag{1}
```

for a fixed positive integer G of polynomial size. Splitting by the $`N^{o(1)}`$ denominators gives grid pieces of step $`a=G/(G,d)`$ and length $`N^{1+o(1)}`$ or less. A label with several representations is assigned to just one.

An **aligned** ordinary position uses $`N^{o(1)}`$ disjoint pieces each contained in a translate

```math
u+G[-N^{1+o(1)},N^{1+o(1)}]. \tag{2}
```

The integers in brackets give the index range, and one may take u to be a label of the piece. We allow any designation of whole products of assigned pieces, keeping a disjoint union of Cartesian products. The following arrangements give the upper bound.

1. One ordinary position is aligned and the last position is ordinary, with a fixed translate exclusion at step G, as in [Growing (1)](../near-linear-pairs/growing.md#1-statement).
2. One ordinary position is aligned and the last position uses $`N^{o(1)}`$ grid pieces, with pairwise separation of the two grid steps on every retained product at height $`N^\rho`$ for some fixed $`\rho>0`$. Require the translate exclusion on the ordinary labels against these latter steps, as in the separate-grid exterior estimate. These restrictions may depend on the latter step as there.

3. Both ordinary positions are aligned. On every designated product of pieces assume no equality

```math
b_1u_1+b_2u_2+b_3G=0,\qquad
0<|b_1|,|b_2|\le N^\rho,\quad |b_3|\le N^{1+\rho} \tag{3}
```

for integers with both first coefficients nonzero, where $`\rho>0`$ is fixed.

The first hypothesis on the last position also gives the corresponding exclusion relative to $`G/(G,d)`$ in (1), at a smaller fixed exponent. Indeed splitting the indices of a candidate translate modulo $`(G,d)`$ gives subpower many translates at step G.

## 2. The short coefficients

Use the proof of [the separate-grid exterior estimate §2](../near-linear-pairs/exterior.md#2-pair-conditions-and-weights), including the pair cutoffs on the original labels. In every arrangement we can exclude $`\mathcal U=0`$ directly. Failure as $`\tau\downarrow0`$ would supply positive expected score along a sequence on triples satisfying a relation with nonzero coefficients of height $`N^{o(1)}`$. Denote it by

```math
m_1v_1+m_2v_2+m_3v_3=0,
```

where $`v_3`$ is at A and $`v_1`$ is aligned.

For cases 1–2 the possible values of $`v_2`$ are in $`N^{o(1)}`$ translates as in (2). Indeed fix the coefficients, d, and the piece of $`v_1`$. Differences of such $`v_2`$ are rational multiples of G with denominator dividing $`|m_2|d`$ and absolute value relative to G at most $`N^{1+o(1)}`$. Split the numerators modulo $`|m_2|d`$. In case 1 the translate exclusion makes the number of such labels $`o(N)`$. In case 2 each other grid step b satisfies $`H(b,G)\ge N^{\rho-o(1)}`$ on an allowed product, since $`H(a,G)=N^{o(1)}`$.

Thus the spacing by $`\operatorname{lcm}(b,G)`$ gives at most $`O(1+N^{1-\rho+o(1)})`$ labels per grid and translate, again $`o(N)`$ in total. The pair cap excludes positive expectation in either case. In case 3 the relation gives (3) after clearing d, which is impossible.

## 3. Changing the labels

Apply the six exact gcd tests, the subpower divisors $`a_i`$ of the winner expansions and the common division by $`g'`$ as in [the separate-grid argument §3](../near-linear-pairs/exterior.md#3-modified-labels-and-exact-pair-gcds). Its support and height conclusions hold. In cases 1–2 the [weaker trilinear estimate](../near-linear-pairs/trilinear.md#7-a-weaker-separation-hypothesis) applies at one designated pair, namely the two nonaligned partners required in §1. In case 1 this pair consists of A and the last ordinary position. In case 2 it consists of the last grid and the aligned ordinary position.

For case 3 the modified grid step of A is

```math
a'=a/(a,a_3 g'),\qquad H(g'a',G)=N^{o(1)}
```

by the multiples count at the original piece and (1). The notation $`H(b,c)`$ here denotes reduced height, distinct from the multiplier scale H. Thus each of the modified ordinary lists $`w_i=v_i/(a_i g')`$ can be split into subpower many translates

```math
x_i+a'[-N^{1+o(1)},N^{1+o(1)}],
```

where $`x_i`$ is a modified label. Indeed the differences in (2) are multiples of G, so the possible denominators relative to $`a'`$ after modification divide the reduced denominator of $`G/(a_i g' a')`$, a subpower. This splitting concerns individual supports and preserves primitivity of every support triple.

Condition [Translates (2)](translates.md#1-setting) holds with parameter $`\rho'=\min(.001,\rho/10)`$. Otherwise substitute $`x_i=(u_i+G j_i)/(a_i g')`$ and multiply the resulting relation by $`a_1a_2g'`$ and the denominator of $`g'a'/G`$. The first two coefficients are nonzero of size at most $`H^{\rho'} N^{o(1)}`$ and the coefficient of G has size at most $`N^{1+o(1)}H^{\rho'}`$. Since $`H\le N^{1/3+o(1)}`$ this gives (3). Thus [the proposition for translates](translates.md#1-setting) applies. Its estimate for the absolute value of the integral suffices here, since the two terms of Filter (11) incorporating the grid residual and grid center add to its left-hand side before any absolute values are needed.

In all three cases the terms with at least two centers are unchanged. Complete the argument of [the separate-grid estimate §4](../near-linear-pairs/exterior.md#4-integral-comparison) by summing the power errors. In the absolute majorant comparison and in restoring the winner means, first recombine any disjoint auxiliary splittings of the modified supports, keeping the original products fixed. The total geometric approximation cost is unchanged. This proves the assertions.
