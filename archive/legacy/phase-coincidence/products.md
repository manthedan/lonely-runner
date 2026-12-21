# How many subproducts can lie in one dyadic interval?

[Main theorem](README.md) · [Application](comparison.md)

Here is an estimate for subsets of a random collection of primes. It applies simultaneously after arbitrary deletions of the primes. The threshold in this problem uses the strict inequality $`2\log 2>1`$.

## 1. Statement

Use $`H=\log\log T`$ tending to infinity. Fix $`0<\epsilon<1/10`$, $`H_0=(1-2\epsilon)H`$ and an integer $`J`$ so large that $`\Delta=H_0/J\le\epsilon H/4`$. Use prime blocks

```math
B_j=\{p\ge H^2:(j-1)\Delta<\log\log p\le j\Delta\},
  \qquad 1\le j\le J.
```

In each block take $`s_j=2\Delta+o(H)`$ independent draws, with replacement, each prime having probability proportional to $`1/p`$ on that block. Draws in different blocks are also independent. Regard the result as a list $`R`$ indexed by positions. The $`o(H)`$ may be any deterministic bounds of the stated order. All estimates are uniform over the corresponding sizes.

**Lemma 1.** Except on probability at most $`e^{-6H}`$ for large $`T`$, for every sublist $`D\subseteq R`$ and every $`u>0`$ we have

```math
\#\{F\subseteq D:u\le\prod_{p\in F}p<2u\}
  \le 2^{|D|}\exp(-H_0+|R\setminus D|/2+\epsilon H). \tag{3}
```

## 2. Many simultaneous collisions

Fix the indices of $`D`$ and put $`m_j`$ equal to the number omitted at block $`j`$. Write $`m=\sum m_j`$. Take $`k=\lceil20/\epsilon\rceil`$ independent uniform subsets of $`D`$, chosen before drawing the primes. Use bits $`b_{a,i}`$ for membership of position $`i`$ in subset $`a`$. The differences of their logarithmic sums from that of the first subset form the vector

```math
\sum_{i\in D}u_i\log p_i,\qquad
u_i=(b_{2,i}-b_{1,i},\ldots,b_{k,i}-b_{1,i})
\in\mathbb R^{k-1}.
```

We bound the probability that this vector has maximum norm at most one, including randomness of the primes.

For $`j=J,\ldots,1`$ let $`V_j`$ be the span of the columns from blocks $`J`$ down through $`j`$, of dimension $`r_j`$ and codimension $`d_j=k-1-r_j`$. Put $`r_{J+1}=0`$. Only boundedly many sequences of such spaces occur, since the column set is finite for fixed $`k`$. For a fixed sequence the probability of realizing it is at most

```math
\prod_{j=1}^J 2^{-d_j(s_j-m_j)}. \tag{4}
```

Indeed each column in block $`j`$ must belong to $`V_j`$. Its preimage under the bit-difference map is a subspace of codimension $`d_j`$ in $`\mathbb R^k`$. At most $`2^{k-d_j}`$ binary vectors are in it by projecting onto a choice of free coordinates.

Given the bits, choose a basis greedily in descending block order. At block $`j`$ this chooses $`r_j-r_{j+1}`$ pivots. Condition on all primes at nonpivots. The logarithm at each pivot must lie in an interval of bounded length depending only on $`k`$, by inverting a nonsingular minor of the pivot columns. Each prime in block $`j`$ has logarithm in any prescribed interval of that length with probability

```math
\ll_k \exp(-(j-1)\Delta).
```

In fact the reciprocal prime sum over a bounded logarithmic interval is $`O_k(1/\log p)`$ at its first prime $`p`$ by the prime counting bound. The whole block has reciprocal sum $`\Delta+o(H)`$ by Mertens' estimate. Independence gives the conditional upper bound

```math
C_k\exp\left(-\Delta\sum_j(j-1)(r_j-r_{j+1})\right)
  = C_k\exp\left(-\Delta\sum_{j=2}^J r_j\right). \tag{5}
```

Multiply (4) and (5). At each $`j\ge2`$ the total cost in the negative logarithm apart from constants is at least

```math
\Delta r_j+d_j(s_j-m_j)\log 2
\ \ge\ (k-1)(\Delta-m_j/2)-o(H).
```

Indeed $`(s_j-m_j)\log 2\ge(s_j-m_j)/2`$, $`s_j/2=\Delta+o(H)`$ and $`r_j+d_j=k-1`$. Thus summing over the boundedly many choices of spaces bounds the collision probability by

```math
\exp\big(-(k-1)(H_0-\Delta-m/2)+o(H)\big). \tag{6}
```

## 3. Taking the maximum

For any realized primes, failure of (3) for our $`D`$ implies that all $`k`$ subsets land in a single witnessing interval with conditional probability greater than

```math
\exp(k(-H_0+m/2+\epsilon H)).
```

This forces the collision above, as $`\log 2<1`$. Thus by (6) the logarithm of the probability of such a failure is at most

```math
H_0-m/2+(k-1)\Delta-k\epsilon H+o(H).
```

There are at most $`2^{2H+o(H)}`$ choices of the indices of $`D`$. The sum of the failure probabilities is below $`e^{-6H}`$ by the choices of $`k,J`$. This proves the lemma.

## 4. Unordered sets

For a set $`R`$ of distinct primes with $`s_j`$ in each block, put $`P_R=\prod_{p\in R}p`$. Then

```math
\sum_R\frac1{P_R}\le
  \prod_j\frac{(\sum_{p\in B_j}1/p)^{s_j}}{s_j!}
  =\exp\big((2-2\log 2)H_0+o(H)\big). \tag{7}
```

Use independence of the ordered draws and Stirling's formula. If summing only over sets failing (3) for some choice, we can insert a factor $`e^{-6H}`$ on the right. Indeed the property is invariant under reordering, and allowing repeated primes only increases the weighted upper bound. We may sum over all permitted vectors of sizes, absorbing their polynomial number into the $`o(H)`$.
