# Spreading the scalars

[Scalar actions](actions.md) · [Short relations](records.md)

We are in $`R_m`$ with $`m`$ at least a fixed power of $`q`$. The set $`P`$ has size $`\asymp_*\sqrt m`$, projects to at least $`\gtrsim\sqrt e`$ residues at every divisor $`e`$ of $`m`$ and satisfies (9) for the normalized scalars. Put $`L=\lambda_0^{-1}\Lambda`$. The uniform measure on $`L`$ still satisfies (8) because normalization is by a unit.

## 1. A lower bound from multilinear sums

There are $`\gtrsim m^{3/4}`$ residues expressible as a bounded sum of bounded products from $`L`$. Here bounded means in terms of the fixed exponents.

For clarity we detail the use of [Bourgain's theorem as stated by Bourgain and Garaev, Lemma 1](https://arxiv.org/pdf/1309.1124#page=5). Let $`k`$ be its number of sets and $`\epsilon_0>0`$ its divisor cutoff for exponent $`\gamma/32`$. For a character of order $`e\mid m`$ with $`e\ge m^{1/4}`$, consider the law of a random element of $`L`$ projected to $`R_e`$. For every $`b\mid e`$ with $`b>e^{\epsilon_0}`$ each class modulo $`b`$ has mass at most $`b^{-\gamma/2}`$, by (8). The same holds for $`b=e`$.

Draw $`k`$ independent samples of size $`n=\lfloor e^{\gamma/8}\rfloor`$ from this projected law, with replacement. Except with probability $`O(k n^2 e^{-\gamma/2})`$ there is no repetition within any sample. Also, except with probability smaller than any fixed negative power of $`e`$, each indicated residue class modulo $`b`$ has empirical frequency less than $`b^{-\gamma/32}`$ in every sample. Indeed the threshold count $`n b^{-\gamma/32}`$ grows at least as a power of $`e`$, and the mean is smaller by a power. Use the binomial tail bound and sum over at most $`k e^2`$ tests.

On success we have sets of size above $`e^{\gamma/32}`$ meeting all requirements of the theorem. It bounds each normalized multilinear character sum by a fixed negative power of $`e`$ up to a constant, since the character is primitive at that order. The unrestricted expectation of this empirical sum is the original average on $`k`$ independent draws from $`L`$. Bounding the error events by their probability proves a fixed power saving there too, uniform over the characters in question.

Now take a sum of a sufficiently large fixed number of independent copies of this random product. Every character of order at least $`m^{1/4}`$ has expectation of modulus at most $`m^{-1}`$. There are at most $`m^{1/4+o(1)}`$ characters of smaller order by the divisor bound. Parseval gives collision probability $`\lesssim m^{-3/4}`$, proving the support claim. By [closure](actions.md#1-finding-a-set-of-small-doubling) every element of this support satisfies the action bound in (9), with a uniform subpower loss.

## 2. An upper bound from the projections

In contrast, at most $`\lesssim\sqrt m`$ scalars $`u\in R_m`$ can have $`|P+uP|\lesssim |P|`$ for any specified subpower loss. Each such scalar has at least $`\gtrsim m^{3/2}`$ solutions of

```math
a+ub=a'+ub',\qquad a,b,a',b'\in P
```

by Cauchy–Schwarz. For any $`e\mid m`$, each fiber of $`P\bmod e`$ has size $`\lesssim |P|/\sqrt e`$, since adding $`P`$ to the fiber gives disjoint translates in at least $`\gtrsim\sqrt e`$ classes within $`P+P`$.

Group the solutions by $`e=(b-b',m)`$. They require $`a\equiv a'\bmod e`$ and then there are exactly $`e`$ choices of $`u`$. For fixed $`a,b`$ the two fiber bounds allow $`\lesssim |P|^2/e`$ pairs $`a',b'`$. This includes $`e=m`$. Thus the total number of solutions summed over all scalars is $`\lesssim |P|^4\lesssim m^2`$, proving the upper bound. The contradiction with §1 completes the proof of [Theorem 2](README.md#2-a-spectral-theorem).
