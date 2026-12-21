# Divisors for three original coefficients

[Main results and proof index](README.md)

Use the [common coordinates](coordinates.md) and notation of [the grouping argument](classes.md). The two pairs involving $`x`$ have both the pointwise and integrated bounds one after the fixed normalization of [pair congruences](../rescaled-triples/congruences.md). The third pair will receive a larger bound during the argument. Write $`i,j,l`$ for distinct positions, so $`a_i`$ denotes one of the coefficients $`a,b,c`$ at $`x,y,z`$.

## 1. Initial estimates with two pairs

Apply [the prime support count](../rescaled-triples/factors.md#1-prime-supports), with the following details. As there we put

```math
V_i=\frac{d_i X_i}{b_i Q_i},\qquad
P_i=b_i d_i Q_i |(X_i)_1|,\qquad Z=\exp(T^{32}),
```

where $`X_i/Q_i`$ represents the group center. Discard labels with zero first coordinate. The enumeration by boxes, denominators and group factors costs at most $`N\exp(T^{31})`$ in each position. This follows by summed volume at most $`n\exp(T^{30})`$, $`n=N/m`$, $`b_i\le m e^{6J}`$, $`d_i\le e^J`$ and $`Q_i\le\exp(T^{14})`$. The first axis is common with length parameter $`L_1\ge\exp(T^{100})`$. Each label costs at most $`N`$ weight since each belongs to a bounded pair. Proportional vectors on participating pairs are excluded by exactly the same reduced-height argument.

Thus we can assume the following, losing $`o(N^2B^{-200})`$ weight.

* No label has a common prime above $`Z`$ between $`b_i`$ and $`|(X_i)_1|`$. For the products $`P_i`$ attached to labels,

```math
\log (P_i)_{\le Z}\le T^{65},\qquad \log(b_i)_{\le Z}\le T^{36}.
```

The subscript restricts prime factors, retaining multiplicities.
* Let $`\mathcal P_0`$ consist of primes through $`T^{200}`$ and primes through $`Z`$ occurring in the products of at least $`N/T^{80}`$ labels in one position. Then $`|\mathcal P_0|\le T^{201}`$. At either pair involving $`x`$ we exclude a common prime outside $`\mathcal P_0`$. For primes up to $`Z`$ this uses at most $`O(T^{65})`$ candidate primes per first label, each with fewer than $`N/T^{80}`$ partners. For primes above $`Z`$ use the product count and the two factors of $`1/p`$ as in the cited estimate.

The [minor count](../rescaled-triples/factors.md#3-bounding-the-remaining-factor) also holds with the same $`\exp(T^{32})`$ loss. For a pair of boxes take the union of their axes with missing coordinates set to zero. For a nonzero minor using axis one at least one of the other entries is nonzero. Sum the gcd bound using that entry. The pair counts for this argument are summed over the boxes, at a cost already allowed by the summed volume.

Now apply [the pointwise completion estimate](centers.md), using its §5 with $`\mathcal P_0`$ in place of $`\mathcal P`$. That step uses only the above estimates and the vector congruence at $`x,z`$. We have obtained a pointwise bound

```math
K=\exp(T^{.75})
```

at $`y,z`$. Hence at all three pairs the total weight is at most $`K`$ and both [congruence estimates](../rescaled-triples/congruences.md) hold with right hand side $`K/u`$ for divisibility by $`u`$.

At the third pair we can therefore discard shared primes above $`Z`$, since the old cost of this step multiplied by $`K`$ remains negligible. This leaves at least $`N^2 B^{-50}`$ weight.

## 2. A partition to control shared primes

Use the probability law proportional to the remaining weights and natural logarithms throughout. We recall the elementary identity for a binary observation $`E`$ and any two variables $`Y,Z'`$,

```math
I(Y;Z')-I(Y;Z'\mid E)=I(Y;E)+I(Z';E)-I((Y,Z');E).
\tag{1}
```

Here $`I`$ denotes mutual information and the conditional quantity includes the average over both children. The right hand side is at least $`I(Y;E)+I(Z';E)-H(E)`$ with $`H`$ denoting entropy. If an event of probability $`s>0`$ implies a condition on $`Y`$ of probability $`a`$, then $`I(Y;1_E)\ge s\log(1/a)`$, since the conditional law on that event has relative entropy at least $`\log(1/a)`$ against the original law. We write $`H(E)`$ for the entropy of an event's indicator, so $`H(E)\le s\log(e/s)`$.

Initially $`I(y;z)=O(T^{.75})`$, since $`H(y),H(z)\le\log N`$ and no pair has weight above $`K`$. Recursively split by events as follows. At a node take any prime $`p\le Z`$ with marginal probabilities $`a',b'`$ of occurring in the products at $`y,z`$, respectively, and joint probability $`s`$ satisfying

```math
0<a',b'\le T^{-500},\qquad s>(a'b')^{3/5}.
```

Use the event of joint occurrence. By (1) the drop in $`I(y;z)`$ is at least

```math
s\left(\log(1/(a'b'))-\log(1/s)-1\right)\gg H(E).
```

Here $`\log(1/s)<\tfrac35\log(1/(a'b'))`$ while $`\log(1/(a'b'))\ge1000\log T`$. Both children have strictly smaller support so the procedure terminates.

The sum of the split entropies, weighted by the probability of reaching each node, is the entropy of the final cell index, by the chain rule. The same weighted sum of the drops in mutual information is bounded by its initial value by telescoping. Thus the cell index has entropy $`O(T^{.75})`$. By Markov, cells of probability below $`\exp(-T^{.78})`$ cost at most $`O(T^{-.03})`$ of the weight. There are at most $`\exp(T^{.78})`$ surviving cells.

In each such cell take $`\mathcal P`$ to consist of $`\mathcal P_0`$ together with all primes through $`Z`$ having conditional marginal probability above $`T^{-500}`$ of appearing in the product at either $`y`$ or $`z`$. Then $`|\mathcal P|\le T^{566}`$ by the individual bounds in §1. At $`y,z`$ remove any remaining overlap outside $`\mathcal P`$. Indeed for each prime still in question the stopping condition gives

```math
s\le(a'b')^{3/5}\le T^{-100}\sqrt{a'b'}.
```

Summing over the primes gives a total conditional loss $`O(T^{-35})`$ by Cauchy and the two individual support bounds. We have now removed common primes outside $`\mathcal P`$ on all three pairs.

## 3. Normalized divisors in a cell

Use the valuations and factors of [the vector congruence](../rescaled-triples/congruences.md#2-vector-identities),

```math
s_i(p)=\min_r v_p((V_i)_r),\quad
k_i(p)=\left(\min_{j\ne i}s_j(p)-s_i(p)\right)_+,\quad
C_i=|a_i|\prod_p p^{-k_i(p)}.
```

In a surviving cell put

```math
D_i=\prod_{p\notin\mathcal P}p^{(-s_i(p))_+},\qquad
U_i=\prod_{p\in\mathcal P}p^{k_i(p)}.
```

Outside $`\mathcal P`$ at most one of the three valuations is nonzero, since every such prime divides the corresponding $`P_i`$. Therefore $`|a_i|=D_i U_i C_i`$ with $`D_i`$ determined by the individual label within this cell. As in [the two-factor comparison](../rescaled-triples/factors.md#2-the-three-factors), $`D_i`$ divides $`b_i Q_i`$ and agrees with $`b_i`$ above $`Z`$, so

```math
|\log(D_i/m)|\le T^{38},\qquad |a_i|/D_i\le\exp(T^{39}).
\tag{2}
```

We may assume

```math
C_i\le\exp(2T^{.88}).
\tag{3}
```

For the part supported on $`\mathcal P`$ use the vector congruence at each fixed opposite pair, with the loss $`K`$. The weight with this part larger than $`\exp(T^{.88})`$ is at most

```math
K \exp(-\sigma T^{.88})\prod_{p\in\mathcal P}(1-p^{-1+\sigma})^{-1},
  \qquad \sigma=\frac1{566\log T}.
```

The logarithm of the product is $`O(\log\log T)`$ by the prime reciprocal bound through $`T^{566}`$ and counting at most $`T^{566}`$ further terms. Thus the loss is negligible even after summation over all cells and pairs.

The remaining part of $`C_i`$ divides every minor of the two integer vectors $`d_j X_j,d_l X_l`$ by [the same divisibility calculation](../rescaled-triples/factors.md#3-bounding-the-remaining-factor). In that minor argument take dyadic bands $`(R,2R]`$ from $`R=\exp(T^{.88})/2`$ through $`\exp(T^{39})`$, using (2). If the weight in such a band at a fixed opposite pair exceeds $`\exp(-T^{.82})`$, there are at least

```math
R\exp(-T^{.82})/K
```

distinct divisors in the band of a specified nonzero minor involving coordinate one. Use tuples of $`k=\lceil T^{40}\rceil`$ of them as in the cited proof. Each least common multiple is at most $`(2R)^k\le\exp(T^{81})`$ and has at most $`R^{1-\eta/2}`$ divisors through $`2R`$, for $`\eta=1/4000`$. Since $`T^{.82}+\log K=o(\log R)`$, there are at least $`R^{k\eta/3}`$ distinct least common multiples. Thus the same count bounds the number of exceptional pairs by $`N^2\exp(-T^{36})`$. This absorbs the weight $`K`$ per exceptional pair. The allowance $`\exp(-T^{.82})`$ per other pair also suffices after summing over $`O(T^{39})`$ bands and at most $`\exp(T^{.78})`$ cells. This proves (3).

## 4. The slopes

At each original pair $`x_j,x_l`$, call a slope $`a_j/a_l`$ light if its total weight **over all cells** is at most $`\exp(-T^{.85})`$. Keep a most frequent pattern of light positions $`I`$, where $`i\in I`$ refers to the slope opposite $`i`$. This keeps at least one eighth of the weight. At each pair there are at most $`K\exp(T^{.85})\le\exp(T^{.86})`$ slopes that are not light. On the edges with $`i\notin I`$ we may assume

```math
U_i\le\exp(T^{.88}).
```

Indeed $`U_i\mid a_i`$. The fixed-slope congruence gives the same smooth-divisor bound as in §3, now summed over the indicated slopes, pairs and cells.

Remove cells whose remaining weight is below $`N^2\exp(-T^{.79})`$, losing negligible weight by their number. At least $`N^2 B^{-55}`$ weight remains. We can apply [the entropy estimate](entropy.md) in each such cell with its own family of primes. It leaves at least $`N^2 B^{-60}`$ weight satisfying

```math
D_i\mid a_i,\qquad 0\le\log(h/D_i)\le T^{.92}
\tag{4}
```

in all three positions. This is the input to [the final regrouping](regrouping.md).
