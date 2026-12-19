# Unrestricted speeds at polynomial normalized height

[Main results and proof index](README.md)

All the [main statements](README.md#1-statements) extend to arbitrarily large positive integer speeds, keeping the hypotheses on $`D`$, gcds and speed ratios within individual triples. We give the reduction. In particular a finite exponent $`\mu`$ still entails a polynomial bound on $`D`$.

## 1. Truncating raw multiplicities

For a list $`U`$ of at most $`3N`$ distinct positive integers we need

```math
\sum_{a,b\in U}\frac1{H(a,b)}\le N^{1+o(1)},
  \qquad H(a,b)=\frac{\max(a,b)}{\gcd(a,b)}.
```

Here is an elementary trace proof. At $`H(a,b)\in[L,2L)`$ with $`1\le L\le N^2`$ use the symmetric zero-one adjacency matrix on $`U`$, allowing loops. A closed walk of length $`2k`$ gives successive reduced ratios $`a_i/b_i`$ of height at most $`2L`$ with $`\prod_i a_i=\prod_i b_i`$. For fixed $`k`$ choose the starting vertex and all numerators. Then all denominators divide one integer of polynomial size. Thus the trace of the $`2k`$-th power is at most $`N^{1+o(1)}(2L)^{2k}`$. Taking roots bounds the operator norm, and the number of ordered pairs in this range is at most $`L N^{1+1/(2k)+o(1)}`$. Sum over dyadic $`L`$, bound the larger heights trivially and let $`k`$ be arbitrarily large.

Use radius $`R=1/N`$. For two hits at $`x,y`$ with distinct centers, let $`M_x`$ count all hits from $`U`$ at the first center, including the given one. Then

```math
\int\sum_{\substack{x,y\in U\ \mathrm{hits}\\
\mathrm{distinct\ centers}}} M_x\, dt
  \le N^{o(1)}.
```

Indeed a hit at $`b`$ with the first center gives a hit at speed $`(x,b)`$ with that center at radius $`R/H(x,b)`$. Its joint occurrence with the distinct $`y`$-center costs at most $`4 R^2/H(x,b)`$ by the [pair bound](../ratio-root/unequal.md#2-pair-and-variance-bounds). Sum over $`x,b,y`$ and use the trace estimate.

## 2. Recovering three estimates at the original speeds

Take the [construction of common times](arcs.md#2-lifting-the-first-pair) at $`\rho=1`$ on a large family in the unrestricted setting. For the time construction on each triple use the divided speeds $`X=x/G,Y=y/G,Z=z/G`$ and time $`G t`$. All hit and numerator conditions are the original ones. Uniform time stays uniform under multiplication by $`G`$. At each fixed $`x,y`$ the number of possible $`G`$ is subpower, since $`G=(x,y)/j`$ with $`j\le N^{o(1)}`$. The same holds at each other pair. Thus we may sum over these choices when applying the pointwise fixed-pair density bound. In detail $`X m_y-Y m_x`$ is a nonzero integer of polynomial size for each such $`G`$, so it has only subpower many possible divisors $`|c|`$.

To truncate as in [Arcs §3](arcs.md#3-pointwise-control-after-truncation), replace the numerator gcd cutoffs by $`M_x,M_y\le K_0`$ from §1, taking $`U`$ to be the union of all three lists. The cost is at most $`N^{o(1)}/K_0`$ using that pointwise bound. Truncate the full distinct-center count as before. In the final displacement estimates sum over $`G`$ at each of the three pairs, with the normalized displacements and speeds as above. The pair gcd and speed assumptions in this setting allow the use of [the displacement argument](separation.md#3-all-three-divisor-estimates) directly. We therefore obtain all three estimates on the original lists and all three coefficient sizes, only decreasing weights.

## 3. Selecting a common rational scale

Consider any family of weight $`N^{2-o(1)}`$ with the three estimates. Suppose $`D`$ is polynomial and the three pair gcds are at most $`G N^{o(1)}`$. We can retain large weight where one rational scaling sends every label to an integer of polynomial size.

Indeed let $`b_{xy}`$ denote the total weight at $`x,y`$ and put $`b_y=\sum_x b_{xy}`$. Then

```math
\sum_{x_0,y} b_{x_0 y} b_y
  =\sum_y b_y^2\ge N^{3-o(1)}.
```

Since $`b_{x_0 y}`$ is subpower, some $`x_0`$ has neighbors $`y`$ carrying total weight $`N^{2-o(1)}`$. Restrict to their triples. The ratios $`y/x_0`$ have polynomial height since $`H(x_0,y)`$ is bounded by the normalized height of any witnessing triple. Hence all the labels on this restriction have ratios to $`x_0`$ of polynomial height by the same argument for $`x,y`$ and $`y,z`$.

Write these ratios as $`n_i/d_i`$ in lowest terms with index $`i`$ running over labels. For any two roles we can fix $`(d_i,d_j)`$ on a large restriction. In fact if $`m_b`$ counts labels whose denominators are divisible by $`b`$, the weight $`W_b`$ with this gcd equal to $`b`$ is at most $`N^{o(1)}m_b^2`$ by the pair bound. Since $`\sum m_b\le N^{1+o(1)}`$ we can fix one $`b`$ by the argument at the start of [Arcs](arcs.md#1-preparing-the-labels). Fix the three pair gcds successively.

For each triple of labels $`i,j,k`$, put $`L=\operatorname{lcm}(d_i,d_j,d_k)`$. Then

```math
e_i=\frac{d_i}{\operatorname{lcm}((d_i,d_j),(d_i,d_k))}
```

divides both $`L n_j/d_j`$ and $`L n_k/d_k`$, and is coprime to $`L n_i/d_i`$. Indeed each prime contributing to $`e_i`$ has strictly higher valuation in $`d_i`$ than in either other denominator. Thus $`e_i`$ divides the gcd of the other two speeds divided by the triple gcd, since this ratio is unchanged by common scaling. It follows that $`e_i`$ is subpower. The same holds in all roles. Consequently all three denominators can be fixed globally at subpower cost. Multiplication by this common $`L/x_0`$ proves the assertion.

## 4. Conclusion

Failure of either main theorem gives a large weighted family with a coefficient defect or obeying (9), using [the choice of weights](growth.md#3-the-weighted-and-reciprocal-statements) for the distinct-value claims. Apply §§2–3. The scaling and restrictions preserve the normal coefficients and the upper bounds on weights including (9). The resulting family of polynomial height is impossible by [the growth argument](growth.md).
