# Small differences of modular fractions

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove that a collection of short fractions with many different denominators expands under subtraction modulo a large integer. This gives a strict upper bound of $`2.70`$ for the remaining scale exponent in the conditional sparse pair problem in **every** fixed horizontal dimension.

## 1. Sums of modular fractions

Let $`N\to\infty`$ and let $`M`$ be a positive integer with $`M=N^{\mu+o(1)}`$ for a fixed $`\mu\ge2.70`$. Let

```math
0.992\le\alpha\le1.
```

Consider $`\Omega\subset\mathbb Z/M\mathbb Z`$ with $`|\Omega|=N^{\alpha+o(1)}`$. Suppose each $`x\in\Omega`$ has a chosen representation

```math
x\equiv y(x)=A_x/C_x\pmod M,\qquad
(A_x,C_x)=(C_x,M)=1,\qquad
|A_x|\le N^{\alpha+o(1)},\quad C_x=N^{\alpha+o(1)}.
```

The errors are uniform, and each positive denominator occurs at most $`N^{o(1)}`$ times.

**Theorem 1.** Then

```math
\liminf \log_N|\Omega-\Omega|>1.
```

In particular the residues cannot all be contained in a generalized arithmetic progression of fixed rank and volume $`N^{1+o(1)}`$. This follows since subtracting such a progression from itself increases its volume by at most a constant factor for fixed rank.

For one application take height $`H\to\infty`$ and $`H^{1+o(1)}`$ different denominators through $`H`$, with reduced fractions of numerator magnitude at most $`H`$. For modulus $`M=H^{\lambda+o(1)}`$ with fixed $`\lambda\ge2.70/0.992`$ and all denominators coprime to $`M`$, the difference set has lower exponent strictly greater than $`1/0.992`$ relative to $`H`$. Indeed discard denominators smaller than $`H^{1-o(1)}`$ with a sufficiently slow loss and apply the theorem with $`N=H^{1/0.992}`$. Distinct fractions give distinct residues since $`\lambda>2`$.

## 2. Proof of Theorem 1

Assume to the contrary that $`|\Omega-\Omega|\le N^{1+o(1)}`$ on a subsequence. Put columns at $`z\in\Omega`$, with an entry $`y(h+z)`$ in the row $`h`$ when $`h+z\in\Omega`$. Column differences between two fixed rows have prescribed residues modulo $`M`$.

1. [An additive determinant](determinant.md) uses polynomials of bounded individual degrees invariant under a common translation. Differentiating the columns as in the [gradient method](../branches/normals.md) gives short dependencies that annihilate the **squared denominators**, or a bound on vanishing orders.
2. [Equations on few positions](orders.md) uses bounded-order arcs through the actual columns. The first homogeneous parts satisfy vanishing conditions on a common linear space. [Section integrals](sections.md) give the resulting thresholds.
3. [Counting squares](packing.md) improves the exclusion of short dependencies by bounding sums of two candidate rows and then counting representations by two squares. [Ranks on subsets](rank.md) converts the exclusion into a bound on the number of residues needed to recover a column.
4. [Local records](local.md) makes these choices at three successive primes. On many incidences the record omits a specified row label and still allows recovery of one of its differences when the label is supplied. [Comparing two columns](comparison.md) then contradicts rational spacing by separating pairs of denominators with large gcd.

This proves the theorem. The proof uses only the additive table from §1, without hypotheses on the factorization of $`M`$ or on the rank of any containing progression.

## 3. The conditional pair application

Use [the setting and integral reduction](../slope-standard/README.md#1-statement) for at most $`N`$ distinct positive sparse speeds of additive energy $`o(N^3)`$, with intervals depending on labels and a possible containing list for the election at each center. The question is whether the conditional expectation of ordered winning pairs at distinct centers given the ordinary observations is the product of the two single means.

**Theorem 2.** If the formula fails, take the single factor, sublist and common divisor from that reduction. Write $`N^{\mu+o(1)}`$ for the common speed scale after division by the divisor. Then

```math
\mu<2.70.
```

This removes the dimension or width condition for this bound in [the digit argument](../slope-digits/README.md#1-statement). Lower exponents remain open.

Suppose $`\mu\ge2.70`$. Use [the reduction to scores](../slope-digits/README.md#3-from-a-discrepancy-to-scores) and [the central comparison](../slope-digits/README.md#4-central-scores). These steps work under $`\mu>17/7`$ as there, leaving only [the positive coefficient problem](../slope-digits/README.md#2-the-coefficient-problem). In that problem the [weighted estimate](../ordered-slots/README.md#1-weighted-triples) gives $`1-\alpha<0.00694`$.

Choose a pair $`v,w=N^{\mu+o(1)}`$ from the divided sublist with total weight at least $`N^{-o(1)}`$. The primitive relations are

```math
a v+b w=c z,\qquad
|a|,\ |b|,\ c=N^{\alpha+o(1)},
```

with $`z`$ in a set of structural labels whose difference set has size $`O(N)`$. Indeed $`z=|b_*j|`$ for an integral row $`b_*`$ and a fixed horizontal lattice window $`\|Bj\|\le R`$. Taking signs, the differences lie in the image of the radius $`2R`$ window, which has $`O(N)`$ points by the determinant and shrinking basis. By [the denominator count](../slope-digits/repeat.md#1-entropy-of-the-slopes) at one summand we may keep $`N^{\alpha-o(1)}`$ distinct $`c`$ with $`(c,w)\le N^{o(1)}`$. Also $`(a,c)\mid w`$ since the relations are primitive.

Put $`g=(v,w)=N^{o(1)}`$, $`V=v/g`$, $`W=w/g`$. Fix $`e=(c,W)`$ at subpower cost by the divisor bound. Take the reduced fractions

```math
A/C=ga/c,\qquad M=W/e.
```

Indeed $`e\mid ga`$ by the equation and $`(V,W)=1`$. Writing $`u=(ga,c)`$ gives $`e\mid u`$, $`u=N^{o(1)}`$ and $`(C,M)=1`$, since at every prime dividing $`W/e`$ the full prime power of $`c`$ was removed. The relation $`u(VA-zC)=-wb`$ implies

```math
A/C\equiv V^{-1}z\pmod M,
```

since $`(u,W)=e`$.

Here $`M=N^{\mu+o(1)}`$, $`C=N^{\alpha+o(1)}`$, and each reduced denominator occurs at most $`N^{o(1)}`$ times. Distinct reduced fractions cannot give the same residue, since their cross products have exponent at most $`2\alpha<\mu`$. Thus after removing repetitions the set $`\Omega`$ of residues satisfies all hypotheses of Theorem 1. Its difference set has size $`O(N)`$ by the formula for the residues, a contradiction.

## 4. Checks

Use Python 3.10 or later with assertions enabled in this directory, next to [ordered-slots](../ordered-slots/README.md).

```sh
python3 -IB check_sections.py
python3 -IB check_translate.py
```

[The first script](check_sections.py) evaluates the three rational integrals used in the proof by the [earlier exact volume code](../ordered-slots/check_volume.py). [The second](check_translate.py) checks the exponent margins and illustrates the identities on finite examples. It tests 61,319 basis products, 80 nonsingular column determinants with the required divisor of order 11, 267,946 changes of modulus including 38,639 with nontrivial common factor removed, and 806 support patterns. The minimum incidence margin in (1) of the comparison is $`221/250000`$. The scripts also accept a path to the ordered-slots directory as first argument.

OpenAI Codex and collaborating AI agents developed this argument and its checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
