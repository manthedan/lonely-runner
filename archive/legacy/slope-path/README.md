# Three edges and one progression

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We exclude subpower central relations among hits at three different centers when the speeds in one position belong to a progression, and the other two speeds have large reduced numerator and denominator. In the remaining range of the conditional sparse pair problem this singles out a specific exponent for the coefficients.

## 1. Statements

Take three lists of $`O(N)`$ distinct positive integers per list, of size $`N^{O(1)}`$ in magnitude. Denote their positions by $`x,y,z`$. The third list lies in one integer generalized arithmetic progression of bounded rank and volume $`O(N)`$.

More generally the proof works when each $`z`$ has an expression $`z=L j_z`$, with $`L`$ an integral row with a bounded number of entries and $`j_z`$ integral columns such that every square minor of the matrix of rows $`j_z^\top`$ is $`O(N)`$. For a progression include a coordinate one along with the digits. Another example is

```math
z=|b_*j|,\qquad j\in\mathbb Z^d,\qquad \|Bj\|\le R
```

with fixed $`d,R`$, $`\det B=1/N`$, $`\|B\|\to0`$ and integral row $`b_*`$. Choose signs in representing $`z`$. The needed minors follow as in [the sieve application](../slope-sieve/README.md#2-coefficients-of-positive-exponent), by applying exterior powers of $`B^{-1}`$ to bounded vectors.

At uniform time $`t`$ modulo one use hits $`|xt-n_x|\le K/N`$ for fixed $`K>0`$, and likewise at the other positions. Give each ordered triple a nonnegative measurable periodic score, supported on three hits with pairwise distinct centers $`n_i/x_i`$ modulo one. Use one common real lift of time. At any time and any pair of labels, in any two positions, require the sum of scores over all completions to be at most $`K`$.

**Theorem 1.** For each participating triple assume one primitive integer relation, with $`abc\ne0`$,

```math
ax+by+cz=0,\qquad h=\max(|a|,|b|,|c|)=N^{o(1)}
```

uniformly, such that the score is supported on $`a n_x+b n_y+c n_z=0`$. Assume

```math
\min\left(\frac{x}{(x,y)},\frac{y}{(x,y)}\right)
  \ge N^{1+\epsilon}
```

for some fixed $`\epsilon>0`$. If the least $`h`$ tends to infinity, the sum of the expected scores tends to zero. The same holds at arbitrary minimum height if one of the lists has additive energy $`o(N^3)`$.

**Theorem 2.** Keep the three lists and scoring rules but omit the requirement of an assigned relation. Suppose instead that one list has additive energy $`o(N^3)`$ and, uniformly on the participating triples,

```math
x,y=N^{\mu+o(1)},\qquad z\le N^{\mu+o(1)},\qquad
(x,y)\le N^{o(1)},\qquad 1<\mu\le2.
```

Use the actual vector

```math
(x,y,z)\times(n_x,n_y,n_z)
```

at each scored hit. Divide by the positive gcd of its entries to obtain the primitive coefficients. For every fixed $`\delta>0`$ the total expected score where **any** of the three absolute primitive coefficients falls outside

```math
[N^{\mu-1-\delta}, N^{\mu-1+\delta}]
```

tends to zero. In particular the gcd used to divide the vector is at most $`N^{o(1)}`$ outside vanishing score, by a sufficiently slow choice of $`\delta\downarrow0`$.

This applies to the [single-witness comparison](../slope-digits/README.md#3-from-a-discrepancy-to-scores) on an [integrally normalized list](../slope-standard/README.md#1-statement) whenever $`1<\mu\le2`$, using fixed error radii and a fixed count cutoff. The pair gcd restriction can be imposed by (3) of the integral reduction and the distinct-center bound. The exponent above is necessary for any significant contribution there. Controlling its contribution remains open.

## 2. Reduction to one band

Use $`N'=\lfloor N/(1+K)\rfloor`$, partitioning each list into a bounded number of lists of size at most $`N'`$, and rename $`N'`$ as $`N`$. This puts the hit radii within $`1/N`$. Powers are unchanged, allowing a smaller positive $`\epsilon`$ or $`\delta`$ if necessary.

In Theorem 1 put $`w`$ equal to $`N^2`$ times the expected score divided by a sufficiently large fixed constant. Use [primitive congruences](../xi/test.md#2-a-fixed-slope-and-the-vector-bound) with the speeds themselves as one-coordinate vectors. This gives all the weight bounds in [the arithmetic argument](arithmetic.md#2-weighted-triples), including $`w\le1/h`$. In the sparse case each bounded-height relation contributes $`o(N^2)`$ weight by [the mixed energy estimate](../xi/marked.md#2-two-kinds-of-labels). We may therefore take the minimum height tending to infinity.

Every pair has ratio height at least $`N^{1+\epsilon/2}`$. Indeed $`H(x,y)=\max(x,y)/(x,y)`$ is at most $`2hH(x,z)`$ on solving for $`y`$ from the relation, and similarly with $`y,z`$. Thus [small central relations](../rescaled-triples/README.md#1-statement) exclude $`\log h\le(\log N)^{1/2000}`$.

Suppose positive limiting score mass remains on a subsequence. For the rest use bands $`S/2\le\log h\le S`$ with $`S`$ a power of two. Some band has at least $`N^2(\log S)^{-2}`$ weight since the sum of these proportions over the remaining bands is $`o(1)`$. In particular $`\log N\le S^{2000}`$, $`H=\exp(S)=N^{o(1)}`$ and $`S\to\infty`$.

* [Divisibility along paths](arithmetic.md) uses a determinant at a fixed pair of ordinary labels. It gives short lists for both normalized coefficients at this pair by counting paths of three edges through the progression position.
* [Conditional entropy](entropy.md) compares the three possible pairs. For each pair involving the progression position, paying for a single additional coefficient suffices. The two costs together leave a strict gap.

This proves Theorem 1.

## 3. The full coefficient exponent

For Theorem 2 the three entries of the actual vector are nonzero since the centers differ. Each has size at most $`N^{\mu-1+o(1)}`$ by the hit radii. For any fixed $`\tau>0`$ we may also require all three to have magnitude at least $`N^{\mu-1-\tau}`$ outside vanishing total score. Indeed at each pair at least one speed has exponent $`\mu`$. The [pair parametrization](../xi/test.md#1-uniform-upper-bound) and the completion cap bound the cost at that pair by $`N^{-2-\tau+o(1)}`$, by counting the nonzero displacement integers in the smaller range.

Consequently it suffices to exclude positive limiting mass with maximum primitive coefficient $`h\le N^{\mu-1-\delta/2}`$, taking $`\tau`$ sufficiently small. The primitive relation there is unique up to sign at each triple. Two independent ones would have nonzero cross product an integer multiple of the primitive speed vector of height $`N^{\mu+o(1)}`$, whereas their cross product has size at most $`2N^{2\mu-2-\delta}`$. Here $`\mu\le2`$.

If along a subsequence some fixed positive fraction of this mass lies above a fixed positive power of $`N`$ in $`h`$, impose all displacement lower bounds with $`\tau\downarrow0`$ sufficiently slowly. Choose a dyadic band retaining at least $`N^{2-o(1)}`$ normalized weight and pass to limiting exponents. Every absolute primitive coefficient then has exponent $`\alpha`$ with $`0<\alpha\le\mu-1-\delta/2`$. The [opposite divisor bound](../xi/test.md#2-a-fixed-slope-and-the-vector-bound) for $`|c|/u_z`$ gives a bound $`N^{o(1)}/m`$ for the total weight with $`m\mid c`$ at each fixed $`x,y`$, by summing over the possible $`(m,u_z)\le (x,y)`$. Some such pair has weight at least $`N^{-o(1)}`$. The [positive-exponent sieve](../slope-sieve/README.md#2-coefficients-of-positive-exponent) gives $`\mu\le1+\alpha`$, a contradiction. The cited argument applies unchanged with the square-minor condition of §1.

We can now retain positive limiting mass with $`h=N^{o(1)}`$ by a diagonal choice, contradicting Theorem 1. This proves Theorem 2.

## 4. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_path.py
```

The [checker](check_path.py) tests 605 determinant identities with repeated coefficients and 106,272 three-edge paths with both outcomes of the gcd split. It also verifies the primitive vector calculation in 91,125 examples, including 32,142 cases where all entries are nonzero and have a nontrivial common divisor. These computations illustrate the algebra. The counting and entropy bounds are proved above.

OpenAI Codex and collaborating AI agents developed this argument and its checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
