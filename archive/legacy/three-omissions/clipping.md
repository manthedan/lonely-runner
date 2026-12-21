# Exact bounds on the central slice

[Main results and proof index](README.md)

## 1. Clipping and the constants

Take the uniform probability on $`\sum_{i=0}^{k-1}x_i=k/2`$ in $`[0,1]^k`$. We bound the means of the two types of costs in [the three-omission proof](branches.md#3-two-estimates-for-the-good-column-bound). Also use the one-word cost $`c_s`$ for $`\ell=2`$ omissions as in [the two-omission proof](../branches/branches.md#1-threshold). In general $`s`$ has $`k-\ell+1`$ bits, and

```math
c_s(x)=\min_{0\le i_0<\cdots<i_{\ell-1}<k}
\sum_{j=0}^{\ell-1}|x_{i_j}-s_{i_j-j}|.
```

Write $`U_k`$ for the two-omission bound and $`M_k`$ for the three-omission bound, the latter covering both one-word and two-word costs. The [exact replay](check_clipping.py) gives the following upper bounds.

| $`k`$ | $`U_k`$ | $`M_k`$ |
| --- | --- | --- |
| 6 | $`29695004953/63360000000`$ | |
| 7 | $`1924897644547/4709600000000`$ | |
| 8 | $`40104870516717/108236800000000`$ | $`7063228433/10080000000`$ |
| 9 | | $`5078021051/8064000000`$ |

Each cost is the minimum of affine functions, so its conditional mean is bounded by the cost at the vector of conditional means. We use three elementary partitions. In each, average also over the $`k!`$ permutations of the coordinate labels. The cell boundaries have measure zero.

## 2. Orders and the midpoint split

For a section at total $`\xi\in(0,k)`$ write

```math
A_k(\xi)=\sum_{a=0}^k (-1)^a\binom ka (\xi-a)_+^{k-1}.
```

The density of the sum of $`k`$ independent uniform coordinates is $`A_k(\xi)/(k-1)!`$ by inclusion-exclusion. In particular $`b_k=A_k(k/2)/(k-1)!`$.

Let $`P_r`$ be the integral over $`0\le t\le1`$ of the probability, on this section, that $`r`$ specified coordinates exceed $`t`$. Translation of those coordinates by $`-t`$ and inclusion-exclusion on upper bounds give

```math
A_k(\xi)P_r=
  \sum_{a=0}^r\sum_{b=0}^{k-r}
(-1)^{a+b}\binom ra\binom{k-r}b
\int_0^1(\xi-a-b-(r-a)t)_+^{k-1}\,dt.
```

By inclusion-exclusion for at least $`j`$ occurrences, the $`j`$th largest coordinate among $`m`$ specified coordinates has mean

```math
\sum_{r=j}^m(-1)^{r-j}\binom{r-1}{j-1}\binom mr P_r.
```

The plain partition by increasing order uses $`m=k,\ \xi=k/2`$.

In the split partition also specify that $`n`$ coordinates are below $`1/2`$, $`1\le n<k`$. Write each coordinate as $`x_i=(y_i+\sigma_i)/2`$ with $`0\le y_i\le1`$ and $`\sigma_i\in\{0,1\}`$. Then $`\sum_i y_i=n`$ and the weight for $`n`$ is proportional to $`\binom kn A_k(n)`$. For the ordered means take $`\xi=n`$, using $`m=n`$ on the lower group and $`m=k-n`$ on the upper, then scale back to $`x_i`$. The orders within the two groups are jointly uniform by the separate permutation symmetries.

## 3. Orders of distances to the midpoint

For this partition number the ordered positions from one. Before imposing the sum, let

```math
2x_i-1=\sigma_i z_i,\qquad
\sigma_i\in\{-1,1\},\qquad 0\le z_1\le\cdots\le z_k\le1.
```

Signs are independent and uniform and the spacings $`v_i=z_i-z_{i-1}`$, with $`z_0=0`$, $`z_{k+1}=1`$, are uniform on the simplex $`v_i\ge0,\ \sum v_i=1`$. For a list $`t`$ of length $`n`$ write $`F(t)`$ for the density at zero of $`\sum_{i=1}^n t_i v_i`$ with $`n`$ uniform simplex coordinates. Take

```math
t_i=\sum_{j=i}^k \sigma_j\quad (1\le i\le k+1).
```

Then $`\sum t_i v_i=\sum(2x_i-1)`$, so the weights of the sign lists on the central slice are proportional to $`F(t)`$. For a positive-weight list the conditional mean of $`v_i`$ is

```math
\frac{F(t_1,\ldots,t_{k+1},t_i)}{(k+1)F(t)}.
```

Indeed duplicating the $`i`$th coefficient corresponds to splitting $`v_i`$ into two nonnegative parts. Integration over the split inserts a factor $`v_i`$, with the density normalizations differing by $`k+1`$. This gives the ordered conditional means of all the $`x_i`$.

Here are direct recurrences for the densities. Sort $`t`$, put $`a=\min t,\ b=\max t`$, and let $`t^-,t^+`$ be the lists after removing the largest and smallest entry respectively. Write $`Q(t)`$ for the probability that $`\sum_i t_i v_i>0`$. It is zero if $`b\le0`$ and one if $`a\ge0`$ and $`b>0`$. For $`a<0<b`$ use

```math
\begin{aligned}
  Q(t)&=\frac{bQ(t^+)-aQ(t^-)}{b-a},\\
  F(t)&=(n-1)\frac{Q(t^+)-Q(t^-)}{b-a}.
\end{aligned}
```

For the first recurrence cut the simplex along the point of value zero on the edge joining the two extreme vertices and the face spanned by all other vertices. The pieces have volume fractions $`b/(b-a)`$ and $`-a/(b-a)`$ next to the largest and smallest vertices respectively. The new zero vertex does not affect the positive probability, by conditioning on its simplex weight. For the second recurrence fix the middle $`n-2`$ coordinates and integrate in the weight of the last coordinate. The linear form runs over an interval of slope $`b-a`$. Testing that this interval crosses zero gives the difference of the two endpoint indicators. Integrating over the middle coordinates gives $`Q(t^+)-Q(t^-)`$ with the factor $`n-1`$ from the simplex densities.

All full lists used for $`F`$ have at least three nonzero entries, since consecutive original coefficients differ by one and $`k\ge6`$. Thus the endpoint equalities in the density calculation occur on null sets of middle coordinates. If $`a\ge0`$ or $`b\le0`$ the density at zero vanishes, since at least two nonzero coordinates must simultaneously carry vanishing weights. This also verifies the continuity needed in passing from the ordinary uniform law to the section.

## 4. Evaluation

Encode a word by the integer $`\sum_g2^g s_g`$. Round each conditional mean to units of $`10^{-7}`$. For every cost the error is at most $`\ell/(2\cdot10^7)`$, included in the bounds in Section 1. Complementing a word, or both words in a pair, preserves the averaged cost by complementing the coordinates. Reversal also does so except for the two-word cost at $`k=8`$, where the last gap can repeat.

* For two omissions use signed distances at $`k=6,7`$ and the midpoint split at $`k=8`$.
* For three omissions use the plain partition on pairs of words differing in at least two bits. The largest bounds occur at $`(3,15)`$ for $`k=8`$ and $`(14,62)`$ for $`k=9`$.
* For three omissions and one word the plain partition suffices except at $`3,7,14,30`$ for $`k=8`$ and $`7,30`$ for $`k=9`$, up to symmetry. Use the midpoint split on these exceptions other than word $`7`$. Use signed distances for word $`7`$.

For the finite minimum process the gaps in order. To append the $`(j+1)`$st extra in gap $`g`$ add the distance at slot $`g+j`$ to the cost for $`j`$ extras using gaps through $`g`$, or only through $`g-1`$ when $`g`$ cannot repeat. Compare with keeping the previous cost for $`j+1`$ extras. For speed the replay processes batches of up to 1500 independent 40-bit fields. Costs fit below the guard bit. The guard bit plus a difference tests its sign without any borrow across fields. Reduction modulo $`2^{40}-1`$ sums final costs since $`1500\cdot3\cdot10^7<2^{40}-1`$.

For the extra check on word $`7`$ we group permutations. There are $`a=3`$ initial ones followed by zeros. For $`j`$ omissions at ones and $`\ell-j`$ at zeros, take the $`j`$ largest coordinates in the first $`a+j-1`$ slots and the $`\ell-j`$ smallest in slots numbered at least $`a+j`$, numbering from zero. These are exactly the ranges of possible choices. Indeed in an increasing selection of $`j`$ slots from the prefix, slot $`i_l`$ has $`i_l-l\le a-1`$, and the reverse reasoning applies to the suffix. Hence one can permute the first $`a`$ and last $`k+1-\ell-a`$ coordinates separately. The replay averages over the choices of these groups and the ordering of the intervening $`\ell-1`$ positions.
