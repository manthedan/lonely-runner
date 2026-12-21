# Ranks, medians and a common division

[Statements](README.md) · [A gap of many digits](digits.md) · [The remaining powers](fixed.md)

## 1. Choosing two parts

Use [the rank variables of Theorem 2](README.md#2-a-necessary-condition-without-1). For each pair of cylinder restrictions the discrepancy has absolute value bounded by a constant times the product of their masses, by [the unmarked conditional moments](../slope-colors/README.md#1-statement) against the enclosing structural count, whose mean is bounded. Refining finite partitions gives the kernel $`K`$ by $`L^1`$ duality. Measurable restrictions can be realized by sublists with limiting measures the restricted measures, preserving the election, as in [the rectangle construction](../marked-annuli/profiles.md#1-choosing-the-two-sublists). Indeed approximate by cylinders in measure and let the approximation index increase sufficiently slowly for all the fixed tests and pairwise comparisons to converge. The product-mass estimate for arbitrary additional sublists bounds the effect of any symmetric difference.

At each fixed $`p`$, every sequence of threshold tests $`\nu_p(w)\le f_N`$ is a rank cut with varying endpoint. The same applies to a cut of $`\beta_N(w)=\min(\nu_p(w),e_{N,p})`$. Empty and full cuts are allowed. On any subsequence with converging endpoint the limiting cut is exact up to null sets since the rank marginals are bounded by Lebesgue measure. Thus the discrepancy on these cuts and all further cylinder restrictions is the integral of $`K`$, by approximation with fixed endpoints and the same product-mass estimate.

Whenever $`K`$ is nonzero on a positive-measure set we can choose two positive-mass parts with nonzero discrepancy such that, up to null sets, **each row of the rectangle has $`K\ne0`$ on at least $`80\%`$ of the column mass, and conversely**. This follows from the cited rectangle construction, by approximation of a set $`K\ge\delta>0`$ or $`K\le-\delta<0`$ and trimming. We may first restrict either range to a specified measurable set if the hypothesis still holds. Realize the parts by sublists $`W_1,W_2`$ as above.

## 2. A median at each prime

Let $`d_{N,p}`$ be a median of $`\beta_N`$ among the rows $`W_1`$, chosen to be an attained value. At each fixed $`p`$ and for both $`i=1,2`$ we have

```math
\lim_{C\to\infty}\limsup_N
  \frac1N\#\{w\in W_i:|\beta_N(w)-d_{N,p}|>C\}=0. \tag{7}
```

First suppose the upper tail for the columns $`W_2`$ fails this. On a subsequence the columns with $`\beta_N>d_{N,p}+C_N`$ have positive limiting mass for some $`C_N\to\infty`$. Against the rows with $`\beta_N\le d_{N,p}`$, all further cylinder restrictions have zero discrepancy by [the gap lemma](digits.md), taking limits of the rank cuts as in §1. Hence $`K=0`$ almost everywhere on this subrectangle. Since it includes at least half the row mass, this contradicts the column property. The lower tail follows by using the rows with $`\beta_N\ge d_{N,p}`$. This proves (7) for the columns. Now a fixed interval $`[d_{N,p}-C,d_{N,p}+C]`$ with $`C`$ large enough contains over half the column mass at all sufficiently large $`N`$. Use those columns against either putative escaping row tail to obtain the other assertion.

## 3. Preserving the election

Take a small $`\delta>0`$. Choose integers $`C_p\ge1`$ by (7), making each upper limiting loss there less than $`\delta 2^{-p}`$ on each sublist. Also choose integers $`A_p\ge1`$ with $`\sum_p p^{-A_p}<\delta`$. Set

```math
b_{N,p}=(d_{N,p}-C_p-A_p)_+,\qquad
D_N=\prod_{p\le P_N} p^{b_{N,p}},
```

with a cutoff $`P_N\to\infty`$ sufficiently slowly. Retain for testing the labels of $`W_i`$ with

```math
|\beta_N(w)-d_{N,p}|\le C_p
  \quad\text{for every }p\le P_N.
```

By diagonal choice the loss is at most $`2\delta N`$ on each side. All retained labels are divisible by $`D_N`$.

Use as election list the **whole** of $`W`$ divisible by $`D_N`$, including the untested competitors there. At a retained label $`w`$, if a removed label could give the center $`n/w`$, then for some $`p\le P_N`$ with $`b_{N,p}>0`$,

```math
\nu_p(n)\ge \nu_p(w)-b_{N,p}+1\ge A_p+1.
```

The ordinary expected count of changed hits is therefore $`O(\delta)`$ by the raw single bound, even summing over all these primes at finite size. This estimate passes to the joint limit by uniform integrability. More precisely, the old hits on the retained labels are a subset of the new ones and the difference has conditional second moment $`O(\delta)`$ given the ordinary observations. This follows by [the two-election covariance formula](../slope-colors/README.md#1-statement), since the shared count of old and new hits is exactly the old count. Thus the change in the mixed moment is $`O(\sqrt\delta)`$ by conditional Cauchy–Schwarz against the enclosing structural count. For the common-center subtraction one can also bound the change by the two changed single counts, since at most one hit per center occurs in each position. The deleted tests themselves cost $`O(\delta)`$ by §1. Hence for sufficiently small $`\delta`$ the discrepancy is still nonzero.

Divide the resulting election list and the progression coefficients by $`D_N`$. For this purpose the single layer can be presented using just the horizontal generators and, for a nonzero layer, that layer's offset as one further generator. The no-relation condition holds by substitution in the original presentation, and is preserved after division. Integral arithmetic, sparseness and the horizontal box conditions are preserved since $`b_{N,p}\le e_{N,p}`$. Multiplying time by $`D_N`$ preserves the time law modulo $`N!`$ and the counts with the same horizontal indices, numerators and election decisions. Thus the divided counts still give this nonzero discrepancy in the limit. On subsequences all required limiting observations may be extracted for the divided system.

## 4. Proof of Theorem 2

Suppose $`K`$ is nonzero on a positive-measure part of the set where (3) fails for the first profile. Restrict that range first to the failing set. Apply §§1–3 and write $`e'_{N,p}`$ for the common coefficient exponent after division. At each fixed $`p`$, eventually $`e'_{N,p}=e_{N,p}-b_{N,p}`$. Pass to a subsequence on which this is eventually a fixed integer or tends to infinity, simultaneously for all primes.

If the exponent is eventually zero, $`c_p=0`$ for the retained labels. If it is eventually a fixed $`k_p\ge1`$, then on dividing each retained label by $`D_N`$ we have

```math
c_p(w)=1_{\{\nu_p(w/D_N)<k_p\}}.
```

In the case tending to infinity use $`k_p=2C_p+A_p+1`$. Indeed for retained labels

```math
\min(\nu_p(w/D_N),e'_{N,p})
  =\beta_N(w)-b_{N,p}\le2C_p+A_p
```

eventually. Thus both bits in the preceding identity are one. In each case where $`k_p`$ is used, $`p^{k_p}`$ divides every new coefficient eventually.

The limiting law of the retained first labels' original ranks is dominated by the restricted first measure in §1, by deletion. Their limiting $`c_p`$ are still the corresponding cuts, by nonatomicity. Thus almost every one of these profiles has

```math
\sum_{p\text{ using } k_p}
1_{\{\nu_p(w/D_N)<k_p\}}/p=\infty
```

in the limiting bit notation. By [the fixed-power support condition](../prime-broad/README.md#2-the-support-condition), with the [height substitution](height.md#2-the-fixed-power-arguments), the discrepancy in the divided system is zero. This is the contradiction. Interchanging the sides proves Theorem 2.
