# Consequences of the count

[Main results and proof index](README.md)

## 1. An additive list in one position

Suppose [Theorem 2](README.md#1-the-count) fails. By [the conclusion on degrees](sums.md#3-differences-at-one-prime), we have an extremal family with $`e=0`$ at some $`h\in(0,1]`$, all three coefficient exponents $`h`$ and all three occupied row sizes subpower.

Weight these primitive records by $`1/H`$. The total weight is $`N^{2+o(1)}`$, and the weight on $`n\mid c`$ at fixed $`x,y`$ is at most $`N^{o(1)}/n`$ because each possible $`c`$ there occurs subpower many times. The same holds at every pair. There is at most one equation up to sign on a given ordered triple. If $`W`$ or $`Z`$ has size larger than $`N`$, use $`\max(N, |W\cup Z|)=N^{1+o(1)}`$ in these weight estimates and the results below.

Fix $`x,y`$ carrying total weight at least $`N^{-o(1)}`$ and take $`c>0`$. We have $`N^{h+o(1)}`$ distinct $`c`$ there. Keep one record for each and restrict to $`(c,y)`$ subpower, since the number of possible $`c`$ with $`(c,y)\ge N^\epsilon`$ is at most $`N^{h-\epsilon+o(1)}`$ by summing over the divisors of $`y`$. In particular $`(a,c)`$ is subpower since it divides $`y`$ by primitivity.

Write $`g=(x,y)`$, $`X=x/g`$, $`Y=y/g`$. Thus $`[Y]=\mu`$ and

```math
-g a\equiv c X^{-1} z\pmod Y. \tag{19}
```

For the fixed-rank case apply [the modular fraction theorem](../slope-sieve/README.md#1-statements) with modulus $`Y`$, numerators $`-g a`$, denominators $`c`$ and the progression for $`Z`$ multiplied by $`X^{-1}`$ modulo $`Y`$. Its volume exponent is at most one and $`(g a,c)`$ is subpower. It gives $`\mu\le1+h\le2`$, impossible.

For the other case $`\mu\ge2.70`$ recall that the triple gcd is subpower by (1) and $`[x]=[y]=\mu`$. The primitive label vector thus has height exponent $`\mu`$. By [the weighted bound for reordered slopes](../ordered-slots/README.md#1-weighted-triples) on the family before fixing $`x,y`$,

```math
5\mu+1.510477(1-h)\le13.510477.
```

In particular $`h>0.992`$.

Use the [denominator reduction](../slope-translate/README.md#3-the-conditional-pair-application) in (19). On retaining $`N^{h+o(1)}`$ denominators fix $`d=(c,Y)`$ by the divisor bound. We have $`d\mid g a`$. Write $`b=(g a,c)`$, $`A=-g a/b`$, $`C=c/b`$, $`M=Y/d`$. Thus $`d\mid b`$ and both $`b,d`$ are subpower. Since $`(b,Y)=d`$ we have $`(b/d,M)=1`$. Also $`(C,M)=1`$, so

```math
A/C\equiv X^{-1}z\pmod M.
```

Each $`C`$ occurs only subpower many times, $`[C]=h`$, and the reduced fractions with distinct denominators have distinct residues since $`2h<\mu=[M]`$. This gives a residue set $`\Omega`$ with $`|\Omega|=N^{h+o(1)}`$ and $`|\Omega-\Omega|\le N^{1+o(1)}`$ by (1). But [the difference theorem](../slope-translate/README.md#1-sums-of-modular-fractions) gives a strictly larger lower exponent for $`|\Omega-\Omega|`$. This contradiction proves Theorem 2.

## 2. An additive list in two positions

For [Corollary 3](README.md#2-three-lists-at-a-common-scale), suppose the saving fails. We may use [the raw count](../raw-relations/README.md#1-statements) on $`W\cup Z`$ by the additional hypotheses. Thus there is a family of count exponent $`2+h`$ at a height exponent $`h\le1`$ with $`x,y`$ from $`Z`$ and $`z`$ from $`W`$. By dividing out common factors we may suppose the family primitive, adjusting $`h`$ accordingly. If $`h=0`$, fix the coefficients at subpower cost. The count is at most

```math
\sqrt{|Z|}\,\big(E(W)E(Z)\big)^{1/4}
```

by Cauchy–Schwarz on the representations for one label of $`Z`$ and then on weighted differences of labels from the two lists. This saves a power since $`E(Z)\le |Z|^3`$.

Thus $`h>0`$. Take a regular full restriction, as in [the comparable-label projection](../raw-relations/rows.md#3-a-projection). If all three row exponents are zero, the coefficient exponents equal $`h`$ by (7). Apply §1 using one position from $`W`$ and one from $`Z`$ for the fixed pair, the remaining position from $`Z`$ for the varying label. The whole argument there uses only the degree, size, gcd and additive conditions once this family is obtained. This gives the same contradiction.

Otherwise the same comparable-label projection gives all three degree exponents equal and positive. Take ordered pairs of distinct completions $`z_1,z_2\in W`$ at $`x,y,c`$, and eliminate $`y`$. The cited projection gives $`N^{2+h+o(1)}`$ distinct records on $`x,z_1,z_2`$ at height exponent $`h`$, primitive or otherwise. This contradicts Theorem 2 and proves the corollary.

## 3. Interval counts

Under the same hypotheses as Corollary 3 take either assignment of one list to two positions and the other list to the remaining position. In position $`i`$ at each label $`v`$, use a trigonometric series with zero constant coefficient and with coefficients $`f_{i,v,k}`$ at the nonzero frequencies $`k`$ satisfying

```math
|f_{i,v,k}|\le\min(N^{-1+o(1)},O(1/|k|)).
```

In particular these may be Fourier coefficients of an indicator of a bounded number of intervals of total length at most $`N^{-1+o(1)}`$ with the mean subtracted, multiplied by arbitrary bounded factors.

For some fixed $`\delta>0`$, the sum of

```math
|f_{1,x,a} f_{2,y,b} f_{3,z,c}|
```

over distinct $`x,y,z`$ in the assigned lists and $`ax+by+cz=0`$ with $`abc\ne0`$ is $`O(N^{-\delta})`$. Indeed [the Fourier tail bound](../spectral-cover/tails.md) on the union permits restricting $`H`$ to $`N^{1+o(1)}`$ for this assertion. If no power saving held, the parts with $`H\le N^{1+1/j}`$ would retain exponent at least zero for every fixed $`j`$, so we could let $`j`$ tend to infinity slowly along a subsequence. Each product costs at most $`N^{-3+o(1)}`$, giving at least $`N^{3-o(1)}`$ records, contrary to Theorem 2 or Corollary 3.

Equivalently, if $`f_{i,v}`$ denotes the resulting function on the circle, one may integrate the products $`f_{1,x}(xt)f_{2,y}(yt)f_{3,z}(zt)`$ over uniform time and sum over distinct labels, with a power saving even after taking absolute values of the integrals. This follows by finite truncation and convergence in $`L^3`$ by the Hausdorff–Young inequality with summable $`3/2`$ powers of the coefficients. The conclusion concerns mixed triples. A count wholly on the additive list may behave differently.
