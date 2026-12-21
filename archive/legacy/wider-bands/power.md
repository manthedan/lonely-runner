# A fixed positive exponent for all three results

[Theorems](README.md) · [Assembly](assembly.md) · [Covering](cover.md)

## 1. Strengthening

There is one **absolute** $`\xi>0`$ for which Theorems 2 and 3 hold with $`1\le R\le N^\xi`$ in place of $`R=N^{o(1)}`$. The same $`\xi`$ works in Theorem 1 for every fixed $`C`$.

We use an additional input, [the one-multiplier theorem, Theorem 2](../one-multiplier/README.md#1-statement). Let $`\epsilon_*>0`$ be any sufficiently small exponent allowed there with $`C_0=24`$ and $`\mu_0=2+1/200`$. Take

```math
0<\xi<\min(1/1000,\epsilon_*/2),
  \qquad 0<\epsilon<\min(1/10000,\epsilon_*/10).
```

Use the latter as the exceptional exponent in [Assembly](assembly.md#1-rectangles-admitting-polynomial-normalization). The argument of that chapter is unchanged once we supply (7) and (12) at this width.

In [the repeated-center estimate (5)](relations.md#1-geometry-and-repeated-centers), the common neighbor calculation now has $`O_J(N^{2\xi})`$ choices of numerator differences. Consequently the ordered edge count is at most $`N^{3/2+\xi+o(1)}`$, by Cauchy–Schwarz on degrees. Their contribution to (5) is $`O(N^{-1/2+2\xi+o(1)})`$ at fixed $`J`$, giving (5) as before. All ensuing deletions apply. In (6) now $`h\gg N^{1-\xi}`$ and $`M/G\gg N^{2-\xi}`$.

## 2. The high triples

Use [the individual charges and cutoff in the proof of (7)](relations.md#2-triples-above-the-quadratic-range), through the step leaving central scores on $`\mathcal H`$ with $`D\le N^4`$ and $`h\le LN`$. On these scores $`b=\pm a`$. Restrict also to $`\max(w_x,w_y,w_z)\le N^\epsilon`$, writing $`\mu_*`$ for the resulting expected scores. We prove that $`\mu_*`$ has total mass $`o(1)`$, in place of the argument using (8).

First, for each triple,

```math
\mu_*(x,y,z)\le 8K^2/(N^2 h). \tag{19}
```

Indeed divide by $`G`$ and put $`v'=v/G`$. At any central hit $`v'\times n=j b`$ with nonzero integral $`j`$ and $`|j|\le 2KD/(Nh)`$. For a fixed $`j`$ the possible numerator vectors are translates of one of them by integral multiples of $`v'`$, since $`v'`$ is primitive. Thus the total length per period in the divided time is at most $`2K/(ND)`$, by the fastest speed. This proves (19).

For each fixed pair $`y,z`$ and positive integer $`s`$ we have

```math
N^2\sum_{x:\,s\mid b_1}\mu_*(x,y,z)
  \ll N^{\epsilon+o(1)}/s. \tag{20}
```

In fact $`s\mid b_1`$ requires $`s\mid w_x r`$ by the first component of $`v'\times n`$, with $`r`$ as in (4). Thus $`r`$ is a nonzero multiple of $`s/f`$ for some $`f\mid s`$ of size at most $`N^\epsilon`$. For fixed $`f`$, (4) and the cap bound the left side restricted to these displacements by $`O(f/s)`$, counting only the nonzero multiples. Summing costs at most $`O(N^\epsilon\tau(s)/s)`$. The first component $`b_1`$ is nonzero on the support, so $`s\le LN`$ suffices.

If $`\mu_*`$ has mass bounded below on a subsequence, apply [the normalization in Assembly §1](assembly.md#1-rectangles-admitting-polynomial-normalization) with $`\chi=\mu_*`$. In the resulting rectangle there are at most $`N^{3\epsilon+o(1)}`$ group products. On each, scale the labels into $`[N^{24}]`$ by the common rational multiplier, and transfer the same weights on the relabeled triples. The relation $`b`$, the height $`D`$ and the estimates (19)–(20) are unchanged.

Apply the one-multiplier theorem with the first component of $`b`$ as the opposite multiplier, permuting positions there. Indeed $`D\gg N^{2+1/100}`$ implies $`D\ge N^{\mu_0}`$ eventually, and

```math
N^{1-\epsilon_*}\le h\le N^{1+\epsilon_*}.
```

Use weights $`N^2\mu_* /(1+8K^2)`$, which are at most $`1/h`$ by (19) and satisfy the required divisibility bound $`N^{\epsilon_*}/s`$ by (20). Partition any lists of size $`O(N)`$ into boundedly many pieces of size at most $`N`$. Thus the $`\mu_*`$ mass on each group product is $`O(N^{-\epsilon_*})`$. Their sum vanishes since $`3\epsilon<\epsilon_*`$, contradicting the positive lower mass of the rectangle. This proves (7).

## 3. The lower triples and the covering statements

Keep the same quadratic range $`M/G\le N^{2+1/100}`$ and the same division, exact gcd and heavy-group cutoff as in [the polynomial estimate](quadratic.md#1-statement-at-polynomial-height). In (13) use the lower bound $`M'\gg N^{2-\xi}`$. Everywhere that $`\delta`$ bounds the excess exponent of the **length** or a Fourier cutoff in [the matrix estimate](matrix.md#2-an-estimate-in-interval-coordinates) and [the phase calculation](quadratic.md#2-separating-the-large-coordinate), use $`\delta'=12/1000`$. Indeed $`M'R/N\le N^{1+1/100+\xi}`$ fits that length bound. At $`|n|>N^{\delta'}`$ the same integration by parts is valid since $`W/(NQ)\gg N^{-\xi}`$ and $`\delta'>\xi`$. In particular the tail is smaller than any prescribed power of $`N^{-1}`$ by choosing the fixed derivative order sufficiently large.

The two error exponents per common divisor in [quadratic §4](quadratic.md#4-summing-the-nonzero-phases) are now

```math
\delta'-1/20,\qquad -1/4+1/20+25\delta'/4.
```

Both remain strictly below $`-1/200`$ after adding $`1/100`$ for the number of common divisors. This proves (12) and hence the strengthened Theorem 3 by Assembly.

In [the covering argument](cover.md) every fixed enlargement or dilation of a band uses a fixed constant times $`R`$, already permitted by the implied constant in (3) of [Relations](relations.md#1-geometry-and-repeated-centers). The error $`O(R/N)`$ in the translation test still vanishes, and each fixed linear grid meets the fixed family of bands in $`O(1+R)=o(N)`$ labels. Thus Theorem 2 holds with this $`\xi`$. Theorem 1 follows with the same $`\xi`$ by taking $`U`$ empty, since failure of a positive lower bound would give an almost-covering subsequence.
