# A mixed third moment for families of prime dilates

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For two sparse lists and one arbitrarily marked progression we bound the discrepancy from the product of the three means. We use many prime dilates of one sparse list in a single interval of prime sizes. They can have large common-center correlations between dilates. Our estimates impose no grouping condition on the second sparse list.

## 1. Statement

Fix $`0<\epsilon<1/3`$, put $`\tau=\epsilon/100`$ and take

```math
\mathcal P\subset[P,2P]\text{ a set of primes},
  \qquad k=|\mathcal P|\ge P^{2/3+\epsilon}.
```

Use $`P`$ large and fixed before taking $`N\to\infty`$. Work in joint limiting laws, taking time uniform modulo $`N!`$ at finite size.

Use lists $`B,V`$ of distinct positive integers, each of polynomial height and additive energy $`o(N^3)`$, with

```math
|B|\le N/k,\qquad |V|\le N.
```

Use least-speed election at each center separately in each list. We can use elections inherited from sparse containing lists of at most $`N`$ labels each. A hit at speed $`w`$ and numerator $`n`$ has scaled error $`N(wt-n)`$ and center $`n/w`$ in the real lift. Use intervals in fixed bounded windows, including empty tests.

For $`p\in\mathcal P`$ take the first count on speeds $`pb`$ with $`b\in B`$. Retain at $`pb`$ exactly the numerator mask at $`b`$, so this is the count from $`B`$ at time $`pt`$. At $`b`$ use the error interval $`I_{b,p}`$. Require that

```math
\#\big\{\{p\in\mathcal P:s\in I_{b,p}\}:b\in B,\ s\in\mathbb R\big\}
  \le \exp(P^\tau). \tag{1}
```

The family in (1) can vary with $`N`$. For example we may use arbitrary intervals varying by $`b`$ but common across $`p`$. The second count is on $`V`$ at time $`t`$ with arbitrary error intervals $`I_w`$. Write $`Y_p`$ for the number of ordered pairs of these hits at different centers. Denote the two limiting means by $`m_{1,p},m_2`$.

Let $`T`$ be one marked column count as in [Marked profiles §1](../marked-profiles/README.md#1-counts-and-profiles). Use horizontal dimension $`d\ge2`$, a fixed bounded horizontal box, a fixed layer, one arbitrary selection by horizontal bits, a fixed bounded vertical interval $`J`$ and the numerator condition $`m\mid l`$ for a fixed positive integer $`m`$. The marker speeds at the horizontal indices $`j`$ have the form

```math
v=s_Nj+h_N.
```

At every $`p\in\mathcal P`$ require $`p\nmid m`$ and at least one coefficient, including the offset, nonzero modulo $`p`$.

**Theorem.** There exists $`c=c(\epsilon,d)>0`$ such that

```math
\sum_{p\in\mathcal P}
|\mathbb E[Y_p T]-m_{1,p}m_2\mathbb E T|
  \ll P^{-c}. \tag{2}
```

The constant may depend on the fixed enclosing windows, $`m,d,\epsilon`$. We bound the expectation in limiting laws. No assertion of uniformity in $`P`$ before that limit is made.

The theorem is useful even when each $`b`$ carries a prime from each of many other intervals of prime sizes. In particular no bound on the total number of prime factors of $`b`$ enters.

## 2. One election on the first list

Suppose each $`b\in B`$ is coprime to every prime in $`\mathcal P`$. Use the actual election from $`B`$ for (2). We may instead take the first list to be

```math
\{pb:b\in B,\ p\in\mathcal P\}
```

with one election on this entire list, preserving (2).
Indeed all speeds in this list are distinct and it is sparse as a fixed finite union of dilates, by the Fourier $`L^4`$ triangle inequality. Within $`pB`$ the election uses exactly the mask of $`B`$. An extra loss to a different prime requires the numerator at $`pb`$ to be divisible by $`p`$, of total mean $`O(1/(pk))`$ in the $`p`$ part. The expected loss against the other sparse count at distinct centers and the marked column costs the same order. Bound by the full unmarked column count and use [the conditional pair identity](../slope-colors/affine.md#1-statement) before and after the change. Summing over $`p`$ costs $`O(1/P)`$.

Consequently if the same limiting sparse first list admits such exact forms at arbitrarily large $`P`$, then the discrepancy on the entire list is zero. It suffices to agree up to a count discrepancy of single mean $`o_{P\to\infty}(1)`$ measured by the symmetric difference of the labeled hits, provided both counts use elections as here. In fact each product error away from common centers is bounded by the same order against a fixed full unmarked window. For this comparison restrict to common labels and use the intersection of their two numerator masks and intervals. These masks still meet the monotonicity and one-representative hypotheses of [the conditional identities](../slope-colors/README.md#1-statement).

## 3. Proof and checks

* [Transfer](transfer.md) moves the first list back to $`B`$, broadens the other two tests and introduces a residue condition at $`p`$.
* [Rows](rows.md) treats the residue condition as a vector indexed by observed columns. For each pair of different sparse hits the two vectors have a small inner product with overwhelming probability. We use only the product intensity on pairs. This gives control even when a hit from the first list is rare.
* [Aggregation](aggregate.md) bounds the discrepancy by adding the row vectors and then using cancellation of the centered marker in broad windows.

Run the finite tests with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
