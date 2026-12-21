# Two unrestricted speeds against a selected rank-two progression

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We estimate scores on triples of distinct return centers when one speed comes from a two-dimensional progression. The other two lists may be anywhere in the same speed range. We retain their actual pair probability, so even a large common divisor between those two speeds is allowed. As an application one can add an arbitrary selection in the progression to a sparse list with a fixed power saving in additive energy, below speed exponent $`15/11`$, and still have a positive fraction of uncovered time.

## 1. Results

Take $`\epsilon>0`$ fixed and $`N\to\infty`$. Use

```math
N^\epsilon\le H,\qquad L_1 L_2=N,\qquad
L_{\min}=\min_i L_i\ge H^{1+\epsilon},\qquad
s\in\mathbb Z^2\ \text{primitive},\quad \max_i |s_i|L_i\asymp NH.
```

Take three lists $`X,Y,Z`$ of $`O(N)`$ distinct positive integers each, permitting overlaps between lists. Require

```math
v\asymp NH\quad(v\in X\cup Y\cup Z),\qquad
z=s\cdot j_z,\quad j_z\in\mathbb Z^2,\quad |j_{z,i}|\le C L_i
  \quad (z\in Z). \tag{1}
```

Here and below size constants are fixed. Call a list sparse if its additive energy, the number of ordered equal sums $`v_1+v_2=v_3+v_4`$, is $`o(N^3)`$.

At uniform time $`t\bmod1`$ a hit at $`v`$ consists of an integer $`n`$ with $`N(vt-n)\in I_v`$, for an interval in a fixed bounded range. Use a common lift of time. The center is $`n/v`$ modulo one. Give each hit a weight $`F_v(n)\in[0,1]`$ depending only on $`v`$ and $`(v,n)`$, where parentheses denote gcd. The intervals and weights may depend on the role. Write $`U_v`$ for the weighted hit indicator, with mean

```math
m_v=\frac{\lvert I_v\rvert}{N}
\mathbb E_{n\bmod v} F_v(n).
```

In particular the weights can select the smallest speed at each center, with competitors outside the given list allowed. Put

```math
P(x,y)=\mathbb E\left[U_x U_y\,
  1_{\{\text{different centers}\}}\right].
```

Let $`S`$ be the sum of measurable periodic scores on triples of hits in the three roles at three different centers. Require each score to be nonnegative and at most the product of the three weights. At each time, fixing the hits in any two positions must leave at most a fixed constant total score over the remaining position.

**Theorem 1.** If at least one of $`X,Y`$ is sparse, then

```math
\mathbb E S\le
  \left(\sum_{x\in X,\ y\in Y}P(x,y)\right)
  \left(\sum_{z\in Z}m_z\right)+o(1). \tag{2}
```

This is an upper bound for scored triples. It makes no lower bound assertion for the scores. All intervals may be translated in the stated range, and the third position may use any selection of the indicated labels.

**Corollary 2.** Suppose in addition that for every fixed $`J`$ the number of pairs $`(x,y)`$ with $`\max(x,y)/(x,y)\le JN`$ is $`o(N^2)`$. Then

```math
\mathbb E S\le
  \left(\sum_x m_x\right)\left(\sum_y m_y\right)
  \left(\sum_z m_z\right)+o(1).
```

Indeed [the marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) applies as in [the interval version](../critical-triples/cuts.md#1-the-comparison), using the actual gcd weights. We explain the use of this estimate for arbitrary masks in [the pair estimates](pairs.md).

**Corollary 3.** Suppose $`H\le N^{4/11-\epsilon}`$. Let $`W`$ consist of positive integer speeds $`v\asymp NH`$ with additive energy at most $`N^{3-\kappa}`$ for some fixed $`\kappa>0`$. For $`Z`$ as in (1), if $`|W\cup Z|\le N`$ then

```math
\liminf_{N\to\infty}
\Pr\{\|v t\|>1/N\ \text{for every }v\in W\cup Z\}>0. \tag{3}
```

The full union need not satisfy an energy saving. We may also allow $`o(N)`$ additional arbitrary labels and a common positive integer dilation. See [the application](cover.md) for the version with tight speed ratios.

## 2. Proof guide

Write $`\lesssim`$ for upper bounds allowing a factor $`H^{o(1)}`$ and $`\asymp_*`$ for comparisons in both directions at this precision. All the scales are polynomially bounded in $`H`$.

* [Pairs](pairs.md) pays for the large gcds of the ordinary pair by projection. When both ordinary labels have short rational lifts to the progression, the [rational enlargement estimate](../box-mesh/README.md) applies. The remaining problem has a label with no such lift.
* [Transfer](transfer.md) converts the scored triples into harmonic sums. A cutoff on the common factor of the three multipliers keeps at least one large reduced denominator relative to the multiplier at the progression.
* [The exceptional set](cells.md) uses [the Fourier decomposition](../small-cells/README.md) and [the shared-sample estimate](../shifted-strips/README.md). Off this set all terms are negligible together.
* [Rational vectors](arcs.md) identify the main term. At a [nonzero offset](offsets.md) from a rational time, oscillation between parallel slices of the box gives a saving for the label without a short lift.
* [The remaining integral](remainder.md) uses a third moment after removal of a single center. [Completion](finish.md) accounts for the divisibility weights and identifies the real integral.

The general single-grid problem and the Lonely Runner conjecture remain open.

## 3. Finite checks

Run [the exact checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checks include 73,062 pair displacement tests, 15,129 tests of the new periods and 7,623 comparisons for the squared masks. They exercise the change of normal at 6,217 triples and the common-factor cutoff with 19,082 nontrivial divisor terms. They also test 10,500 offset phases including both signs of the harmonics, 4,360 lift fibers, 25,792 grid terms and 19,044 terms in projected measures. These are tests of finite identities. The arguments above supply the analytic bounds and limiting steps.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
