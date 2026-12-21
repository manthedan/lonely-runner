# Auxiliary rank and row estimates

## 1. Stronger rank averaging without exceptions

We use the [rank lemma notation](../coprime-thirds/rank.md)

```math
L_Q(x)=\min(Qx-1,(Qx-1)/(Q-1)).
```

For a prime $`p`$ and three rows in $`[0,1]`$ indexed by $`\mathbf F_p`$, the hypothesis

```math
L_Q(x_i^A)+L_Q(x_j^B)+L_Q(x_{i+j}^C)\le1
```

on every pair **without exceptions** implies the same inequality for the three row averages for $`2\le Q\le 2p`$. This cutoff is sharp, for instance with three binary rows whose supports are sum-avoiding intervals of total size $`p+1`$.

Write $`z=L_Q(x)`$ and sort each row in nonincreasing order from index zero. By Cauchy–Davenport any three entries in the sorted rows whose indices sum to at least $`p-1`$ have sum at most one. Let $`a\ge b\ge c`$ be the three counts of positive entries. Use the [packing formulation](../coprime-thirds/rank.md#2-reformulation-as-a-packing), now with $`T=2p-1`$. Specifically, give each positive entry capacity one, each other entry capacity $`1/T`$ and multiply third-row capacities by $`w\in[1,T]`$. A unit placed on a triple as above containing $`r`$ positive entries saves $`r-1`$. It suffices to save

```math
a+b+wc-p.
```

Indeed the sum of the three rows of $`z`$ with these capacities as coefficients is then at most $`p`$, by bounding all remaining entries by one or zero according to sign. With $`T`$ replaced by $`Q-1`$ and $`w`$ by $`\min(w,Q-1)`$ the sum can only decrease. In each row the resulting expression is a multiple between $`1`$ and $`Q-1`$ of the sum of $`(Qx-1)/(Q-1)`$, so dominates $`p L_Q(\bar x)`$.

Let $`d=a+b+c-p`$. Unless otherwise specified take $`w=1`$. If $`d\le0`$ we are done. If $`c<d/2`$, put $`s=a+b-p>c`$. Pair the last $`s`$ positive entries in each of the first two rows in reverse order. Their index sums equal $`p-1`$. For $`c=0`$ take $`w=T`$ and use any $`s`$ different third entries, saving $`s`$. Otherwise take $`w=s/c`$ and use all positive third entries equally, saving $`2s`$.

Suppose $`c\ge d/2`$. At $`d=1`$ pair every nonpositive entry with the last positive entry in each other row. All such index sums are at least $`p-1`$. Take weight $`1/T`$ per triple for a total savings of one, since the number of nonpositive entries is $`2p-1`$.

For $`d\ge2`$ count depths backwards from zero on the last positive entry of each row. Three positive entries are usable if their depths sum to at most $`d-2`$. At $`d=3`$ take the three permutations of depths $`(1,0,0)`$ at weight $`1/2`$ each. Otherwise take $`l=\lceil d/2\rceil`$ disjoint triples of depths zero through $`l-1`$ with sums at most $`\lceil 3(l-1)/2\rceil\le d-2`$, using the [rank lemma permutations](../coprime-thirds/rank.md#3-packing-when-all-rows-have-long-positive-parts). Each unit of weight saves two, as needed.


## 2. Applying rank estimates

Suppose three subsets of a finite cyclic group avoid all solutions of $`x+y=z`$ that are primitive at a specified set of primes dividing the order. Use one input from each of the first two sets and require the result in the third. If every tested prime is at least seven and at least $`Q`$, and every other prime is at least $`Q/2`$, then

```math
L_Q(\alpha_1)+L_Q(\alpha_2)+L_Q(\alpha_3)\le1
```

for their three densities.

Indeed this inequality holds pointwise on permitted triples of labels for the three indicators, since $`L_Q(1)=1`$ and $`L_Q(0)=-1`$. Average one prime digit at a time from top digit to bottom of each prime power. For a top digit over fixed lower labels, the equation is the sum equation in that prime field up to a fixed translation, which is absorbed into one row. If the digit has a lower digit at this prime, there are no exceptions once the lower labels pass all remaining tests. Thus Section 1 applies. At the bottom digit of a tested prime the single disallowed input pair is $`0,0`$, so use the [one-exception rank lemma](../coprime-thirds/rank.md#1-the-rank-lemma). At every other digit use Section 1. This proves the claim by induction. Negation of an input handles differences in place of sums. One can also stop early and get the corresponding inequality for the conditional densities over any remaining permitted triple of labels.

## 3. A row test

If $`U,V,W\subseteq\mathbf Z/7`$ each have at least three entries and no triple in $`U\times V\times W`$ can sum to zero except $`0+0+0`$, then

```math
U=V=W=\{0,a,2a\}
```

for some nonzero $`a`$. To verify this, loop over the $`128^2`$ choices of the first two sets. The third set must avoid all $`-u-v`$ for $`(u,v)\in U\times V`$ other than $`(0,0)`$. Whenever at least three choices survive and the first two sets have at least three elements each, [the checker](rows.py) verifies that the set of survivors and the two given sets have the stated form.

## 4. Counting the rare positions

All prime factors of $`h`$ are at least thirteen. For uniform $`x\in\mathbf Z/h`$ put

```math
\rho_x=\prod_{p\mid\gcd(x,h)}(1-1/p).
```

Write $`F(c)`$ for the following upper bound on $`\Pr(\rho_x\le c)`$. For every prime at least thirteen independently, include the factor $`p/(p-1)`$ with probability $`1/p`$ in a product. This dominates $`1/\rho_x`$ by the Chinese remainder theorem. Enumerate all choices at the first ten primes with their exact probabilities. Given product $`z`$ there, use the conditional upper bound

```math
\min(1,M(cz)^{100}),
```

where $`M`$ bounds the hundredth moment of the remaining product. The [checker](rows.py) computes $`M`$ by multiplying

```math
1+\frac{(p/(p-1))^{100}-1}p
```

through $`10^4`$, skipping the first ten primes, rounding the running product upwards to a multiple of $`10^{-12}`$ after each step, and multiplying by $`9900/9800`$ at the end. Indeed the logarithm of the tail product of moments is at most

```math
\sum_{j>10^4}\frac{100}{j(j-1)(1-100/10^4)}=100/9900,
```

by $`e^u\le1/(1-u)`$ for $`0\le u<1`$. The same exponential bound gives the stated tail factor. Weighting the conditional bounds by the enumerated probabilities defines $`F`$.
