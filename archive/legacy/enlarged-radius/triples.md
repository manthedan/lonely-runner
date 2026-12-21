# Weighted third moments with a cap on each pair

[Main results and proof index](README.md)

Use $`P\to\infty`$, $`P^{3-\Delta}\le N\le P^4`$, a set $`V\subset[1,NP]`$ of at most $`CN`$ positive integer speeds, and

```math
E(V)\le N^3 P^{-\kappa}
```

for fixed $`C,\kappa>0`$. We require no covering assumption. We use [Prime window](../prime-window/README.md), with the positions of its six prime windows allowed to depend on fixed constants as specified below.

## 1. Statement

For $`i=1,2,3`$ choose marks

```math
W_i(v,m,t)=p_i(v,d)\,\mathbf1_{N(vt-m)\in I_i(v,d)},\qquad
d=(v,m).
```

Here $`m`$ is integral, $`0\le p_i\le1`$ and $`I_i`$ is any interval in $`[-R,R]`$ with $`R>0`$ fixed. Empty intervals are allowed. Use uniform $`t`$ modulo one, and let

```math
M_i=\mathbb E\sum_{v,m} W_i(v,m,t)
  =\frac1N\sum_v\frac1v\sum_{m\bmod v}p_i(v,d)|I_i(v,d)|.
```

In each realization give every ordered triple of hits at **three distinct centers** $`m_i/v_i`$ modulo one a nonnegative measurable weight $`w\le\prod_i W_i`$. Suppose the sum of these weights with any two hits fixed in any two positions is at most $`K`$, for fixed $`K>0`$. The weights may depend on the whole configuration.

**Claim.** For every $`\epsilon>0`$ there is a $`\Delta>0`$ depending only on $`C,R,K,\epsilon`$ such that uniformly

```math
\mathbb E\sum w\le M_1M_2M_3+\epsilon+o(1). \tag{1}
```

At $`N\ge P^{3-o(1)}`$ this gives the upper bound with $`o(1)`$ error alone. Every weak limit of the three counts for disjoint indicator classes, with at most one hit registered per center across the classes, has all mixed factorial moments of total degree three bounded by the products of the limiting means. Indeed we may repeat a class in different positions. For counts on the event that their sum is at most $`K`$, the unmodified factorial count is admissible. Pass to the limit on this finite set of integer count vectors, then let $`K`$ increase.

## 2. Reductions on pairs

Two distinct centers at labels $`v,w`$ contribute at most $`4R^2/N^2`$ in a simultaneous pair count, by the [nonzero displacement bound](../short-relations/moments.md#1-two-nearby-times) with radius $`R/N`$. This also holds with one radius divided by $`a\ge1`$, gaining $`1/a`$, by exactly the same monotone overlap argument.

Use the [deletions of Cap §§1–2](../prime-window/cap.md#1-winners) on the weighted count. Speeds at most $`N`$ cost $`o(1)`$ by Cauchy on their sums and the pair cap. For all other deletions the bounds in that chapter gain at most fixed factors from $`C,R,K`$. In particular removing triples through two short positions costs $`o(1)`$, using the minimum endpoint condition in Cap (2). Use $`L_P,Z_P`$ from Cap for the rest of the proof.

Additionally delete triples involving $`(v,m)>L_P^{12}`$. For a fixed divisor $`a\mid v`$ above this cutoff, the pairs with $`a\mid m`$ have the pair estimate above with the gain $`1/a`$. Indeed the center becomes $`(m/a)/(v/a)`$ and the radius at speed $`v/a`$ becomes $`R/(Na)`$. Each speed has $`O(L_P)`$ divisors, so these deletions also cost $`o(1)`$.

Choose the windows of [Cap §3](../prime-window/cap.md#3-choice-of-windows) with reciprocal masses at least $`A`$ for all large $`P`$. Take $`A`$ so large that

```math
144 K C^2 R^2/\sqrt A <\epsilon,
```

then take $`\Delta>0`$ as in that chapter. The cost of inserting $`\Omega`$ into the remaining weighted count is at most $`\epsilon+o(1)`$ in the lower direction. In fact at a fixed label pair $`x,y`$, the displacement $`d`$ of Cap §4 ranges from $`1`$ to $`2R\cdot R(x,y)`$ and each value costs at most $`4R/(N^2 R(x,y))`$. The same two elementary prime moments as there give the total bound, counting up to six windows and three positions with load $`K`$. For the surviving triples the displacement divides the opposite determinant coordinate, so the one-sided comparison works for the chosen tests.

## 3. Arbitrary gcd masks

We can now discard the bound on the load, keeping the admissibility conditions of Cap and using the upper bound by the product of the marks on the retained triples. First suppose each $`I_i`$ is fixed in its position. Choose a fixed nonnegative smooth majorant $`\chi_i`$ for each interval of positive length, with arbitrarily small excess integral. Zero length costs nothing and can use the zero test. For each mask use

```math
b_{i,v}=\mu_{\mathrm{ar}}*\sqrt{p_i(v,\cdot)},\qquad
A_{i,v}(m)=\left(\sum_{a\mid(v,m),\ a\le L_P^{12}} b_{i,v}(a)\right)^2,
```

where $`\mu_{\mathrm{ar}}`$ is the Möbius function. This is nonnegative and equals the required mask whenever the gcd survives §2. The two bounds of [Transfer (2)](../prime-window/transfer.md#1-a-divisibility-majorant) apply to the expanded coefficients, since $`\sum_{a\mid v}|b_{i,v}(a)|\ll L_P^2`$ and the exceptional fraction at the label is $`O(L_P^{-11})`$.

Apply [Transfer §§2–5](../prime-window/transfer.md#2-the-modified-scales) with these three smooth tests and expanded coefficients. The transfer uses only upper bounds on the sizes of the supports, so the change to $`CN`$ labels gives constant factors. Concretely the normalized masses can now be bounded by $`C`$, or by dividing the lists into a bounded number of parts each of size at most $`N`$ and retaining the original heavy and light classifications and their bounds on each part. All other subpower estimates and energy hypotheses hold, including after the individual changes of label. The kernel in Transfer (6) uses $`\prod_i\chi_i`$ on the three coordinates. Its integrated main term is $`\prod_i(\int\chi_i)/\prod_i a_i`$. After the coefficient sums each factor for the label $`v`$ is nonnegative, being the mean of $`A_{i,v}`$, so the remaining label restrictions may be dropped. The result is an upper bound by

```math
\prod_i\left(\frac{\int\chi_i}N
  \sum_v\mathbb E_{m\bmod v} p_i(v,(v,m))\right)+o(1).
```

For general intervals, round both endpoints outwards on a fixed mesh in $`[-R,R]`$ and separate each mask by the rounded interval assigned to the pair $`(v,d)`$. Apply the preceding argument to the boundedly many products using the same window choices, summing to reconstitute the enlarged first moments. The prime loss in §2 was charged once, before this operation. Let the smooth approximation errors go to zero and then the mesh width go to zero, after the upper limit in $`P`$. This gives (1). Uniformity follows by the argument for arbitrary sequences of marks and weights.
