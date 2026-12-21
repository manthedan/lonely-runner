# Polynomial tests and simultaneous multiples in Lonely Runner almost covers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For almost covers with large pair heights, [Integer multiples near the origin](../affine-rays/README.md) gives a centered progression in which most small horizontal indices produce a selected speed after multiplication by a bounded integer. We prove this even after testing the index with any polynomial sequence on a fixed nilmanifold. One multiplier bound also works for all fixed systems of nonproportional linear forms, including every nonempty subset sum of a tuple of any fixed length.

Two further results concern planar boxes and a condition ensuring that only $`o(N)`$ indices in a fixed neighborhood fail. The conclusions are necessary conditions for almost coverage. The Lonely Runner conjecture remains open.

## 1. The progression

Use a sequence of lists of at most $`N`$ distinct positive integers bounded by $`N^C`$ for fixed $`C`$. Suppose

```math
\Pr_t(\|vt\|>1/N\text{ for every speed }v)\to0,\qquad
\#\{(v,w):\max(v,w)/\gcd(v,w)<N^{\mu-\eta_N}\}=o(N^2),
```

where $`t`$ is uniform modulo one, $`\eta_N\downarrow0`$ and

```math
\mu>b_*=2.702762943\ldots.
```

Here $`b_*`$ is the [four-omission exponent](../four-omissions/README.md#1-weighted-triples). For example take $`\mu=2.7028`$. We use this exponent throughout, including in the proof of [Integer multiples](../affine-rays/README.md#1-the-result). The substitution in the [moment arguments](../four-branches/README.md#2-applications) uses the weighted triple power saving there and $`b_*>2.70`$. We retain the strict inequality for mixed third moments and the structural mass bound.

Use the [minimal prefix and speed scale](../central-layers/offsets.md#1-choosing-the-speed-scale). Split this prefix into a list $`W`$ with $`o(N^3)`$ additive quadruples and a structural list in [progression classes](../progressions/horizontal.md#1-classes-and-rational-layers). Keep the centered layers. In each class use a horizontal basis $`P=P_N`$ with shrinking columns and determinant $`1/N`$. Its central speed form is $`\Phi(j)=b_Nj`$ for an integral row $`b_N`$ and indices $`j\in\mathbb Z^d`$. It is injective on each fixed bounded window of $`Pj`$ for sufficiently large $`N`$. The class may also use rational indices of fixed denominator on each part. Denote its set of actual positive speeds assigned to centered layers by $`U_N`$, using the [diagonal prefix convention](../affine-rays/README.md#1-the-result). Take subsequences for all these choices.

**Theorem.** On a further subsequence there is one class of dimension $`d\ge2`$ with the following property. For every $`\eta>0`$ there are $`\alpha>0`$ and a positive integer $`T`$ such that, putting

```math
A_N(j)=1_{\{\exists a\in\mathbb Z,\ 1\le|a|\le T,\
a\Phi(j)\in U_N\}},
```

we have

```math
\limsup_N\frac1N\sum_{\|Pj\|\le\alpha}
(1-A_N(j)-\eta)\,\Psi_N(Pj,j,g_N(j)\Gamma)\le0.
```

Here $`g_N`$ is any sequence of polynomial maps of bounded degree into the group of a fixed rational nilmanifold $`H/\Gamma`$. The second argument of $`\Psi_N`$ is the index in $`\widehat{\mathbb Z}^{\,d}`$, recording every fixed congruence. The tests are any bounded equicontinuous family of nonnegative functions on this product of the closed ball, profinite indices and nilmanifold. All choices of tests, degrees and coefficients can follow the choice of $`\alpha,T`$.

For example a test may weight a fixed residue class by a nonnegative trigonometric polynomial in several real polynomials of the index, with phases varying with $`N`$. The [proof by coefficient observations](coefficients.md) uses the same rational changes of time and prime choices as the earlier argument. The extra information is the restriction of a polynomial to one line. Two independent lines retain independent restriction data.

## 2. Consequences

* [Counting with restrictions](counting.md) obtains a proportion at least $`(1-\eta)^m-o(1)`$ of successes for $`m`$ pairwise nonproportional forms on tuples in a positive-density box with all outputs inside the ball. Arbitrary restrictions on other tuples of forms are allowed if their combined weight has positive density and each restricting matrix has row span avoiding every tested form. The same $`\alpha,T`$ work for all fixed systems. Taking all nonempty subset sums of $`r`$ indices gives $`m=2^r-1`$. The multipliers can differ at the different sums.
* The same [counting theorem](counting.md#1-several-requirements-at-a-single-index) can require several power dilates of each resulting speed to have one color and to win at most a prescribed fraction of their centers in that color. Fix the number of colors, length of the power list and bound on winning fractions before choosing $`\alpha,T`$.
* [Planar lists](planar.md) gives the polynomial and counting results in a box of volume $`N^{1+o(1)}`$ whose speed form has size at least $`N^{1+\epsilon}`$, with only $`o(N)`$ labels on the long axis. This needs no polynomial bound on the generators or separate height hypothesis. A finite alternative for general planar lists gives monochromatic solutions to partition-regular systems on the actual planar columns.
* [Exact supply](single.md) applies in either setting. Keep the least speed at each rational center, electing separately in $`W`$ and in each structural class. In every class whose complement has limiting winning mass at most $`3/2+10^{-9}`$, there are fixed $`\alpha,T`$ with only $`o(N)`$ failures in the entire ball. Winning mass is the mean count of winning hits $`|vt-n|\le1/N`$ at uniform time, so a class with winning mass at least $`1/2-10^{-9}`$ suffices. This argument uses [the strict line bound](../core-gaps/line.md). The older [integrated argument](../central-layers/line.md) suffices when the complement has mass strictly below $`3/2`$.

## 3. Finite checks

Use Python 3.10 or later with the standard library.

```sh
python3 -IB check_coefficients.py
python3 -IB check_counting.py
```

[The coefficient checks](check_coefficients.py) verify finite versions of restriction to two lines, rational changes of a line parameter, and the change of time for numerator divisibility. [The counting checks](check_counting.py) verify translation directions for tuple restrictions and planar lifting of equations. These illustrate the arithmetic steps only. They do not verify the limiting arguments.
