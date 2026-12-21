# Rational assignments at arbitrary polynomial heights

[Main results and proof index](README.md)

Two facts about one list are needed for the bounded values. We keep the height explicitly in each. The changes concern the possible overlap of centers and the pullback of a single Fourier value.

## 1. A single multiplier

Write $`Y=N h`$, $`X=Y M`$, $`K=h M^2`$, with $`1\le h\le N^C`$ and $`1\le M\le N^{1-\epsilon}`$ for fixed $`C,\epsilon>0`$. Then [Assigned Peaks Lemma 1 and Theorem 2](../assigned-peaks/README.md#1-pullback-of-a-family-of-arcs) still hold at these scales, with the constants allowed to depend on $`C`$. In particular for any list $`V\subset[1,Y]`$ of at most $`N`$ integers with no $`N^{1-\kappa'}`$ labels in any translated progression of length at most $`N^{1+\kappa'}`$, for fixed $`\kappa'>0`$, put

```math
F(t)=N^{-1}\sum_{v\in V} c_v e(vt),\quad |c_v|\lesssim1.
```

For some fixed $`c>0`$ the event of a multiplier $`|m|\asymp_* M`$ with $`|F(mt)|\ge N^{-c}`$ has assignment ratio $`\lesssim N^{-c}`$, where the ratio of $`S`$ is

```math
\mathcal A(S;X,K)=\sup_{\mathcal F}
  \frac{X|S\cap\mathcal C(\mathcal F)|}
{K+\sum_{(q,U)\in\mathcal F}q U}. \tag{12}
```

The finite families here use positive integer denominators $`q`$, real $`U\ge1`$ and the union $`\mathcal C`$ of the arcs of radius $`U/X`$ about all fractions of the prescribed denominators.

To see the change to the lemma, take its family of $`\lesssim h`$ bins at resolution $`1/Y`$ and its set $`\mathcal D`$ of denominators $`q\asymp Q`$ at width $`U/X`$, with

```math
(\#\mathcal D)QU\lesssim K.
```

For measure $`\gtrsim M/N`$ there is a fraction of one of these denominators within $`\lesssim U/X`$ of $`t`$ and some $`|m|\asymp_*M`$ with $`mt`$ in the bins. The proof there through (3) still gives $`\gtrsim h`$ bins with $`\gtrsim M`$ different denominators at each bin center $`s`$ satisfying

```math
\|q s\|\lesssim Q U/Y,\qquad Q U\lesssim h M.
```

Indeed at each such bin we need $`\gtrsim M^2`$ pairs of a multiplier and one of its branches by the width of each preimage. For fixed $`q`$ and integer numerator in the last distance, the congruence on the branches allows $`\lesssim M`$ such pairs. Summing the extra $`O(N^{o(1)}QU/Y)`$ choices of numerator per denominator contributes $`\lesssim M K/Y=o(M^2)`$ up to subpowers.

The distance bound persists on the whole bin, adjusting the implicit bound. View the denominators themselves as labels of an interval count with common radius $`N^{o(1)}QU/Y`$. Its raw mean is $`\lesssim M^2/N`$, smaller than $`M`$ by a power. If $`M`$ grows by a fixed power then, except on a set of measure

```math
\lesssim (M^2/N)^2 M^{-3}=M/N^2,
```

the required $`\gtrsim M`$ incidences force $`\gtrsim M`$ of them at a single center. This follows from [Raw Center Tail, Theorem 1](../raw-center-tail/tail.md#1-statement) applied at half the incidence threshold, with arbitrarily small exponent parameter and a polynomial upper bound on the list size. The logarithm in that estimate is subpower. The exceptional measure is negligible against the total bin measure $`\gtrsim1/N`$. For $`M\asymp_*1`$ a single incidence suffices.

Thus $`\gtrsim h`$ bins are covered by fractions of reduced denominators $`e\lesssim Q/M`$ at distance $`\lesssim U/Y`$. Each such $`e`$ divides $`\gtrsim M`$ of the $`q`$, so there are $`\lesssim\#\mathcal D/M`$ possibilities by divisors and $`\sum eU\lesssim h`$. This proves the lemma. The [Fourier deduction](../assigned-peaks/README.md#2-large-fourier-values) uses only this conclusion, polynomial frequencies, Parseval, the derivative bound and divisors of nonzero differences. It applies verbatim. Thus the small exponent permitted for the individual peak threshold is uniform even as the exponent of $`M`$ approaches zero.

## 2. Assigning a residual

Use one role of [Centers §2](centers.md#2-the-subtraction) at $`D\ge H^\gamma`$, and put $`M=M_i\asymp_*D`$, $`Y=Y_i=Nh`$, $`X=YM`$, $`K=h M^2`$. The weight on this role may be supported on a sublist $`V`$ with the selection in (7) still determined by the full list. In the following assertion only $`[M]\in(0,1/2)`$ and a polynomial upper bound on $`h\ge1`$ are needed for the one-list estimates, subject to the same small width exponent as in (7).

Suppose on a set of measure $`\gtrsim M/N`$ we have $`|R_i|\gtrsim1`$ and a measurable choice of a reduced fraction at each point with

```math
t=a/q+\theta\bmod 1,\quad q\in\mathcal D\subset[Q,2Q],
  \qquad X|\theta|\asymp_* U,\quad U\ge1,\quad
(\#\mathcal D)Q U\lesssim K. \tag{13}
```

Then there is a positive integer $`g\lesssim h`$ such that $`\gtrsim N`$ labels of $`V`$ lie in a translate of $`g[-L,L]`$ with $`L\lesssim N`$. On a subset of measure $`\gtrsim M/N`$ we have

```math
g\mid q,\qquad q\asymp_* g M,\qquad
|\theta|\asymp_*1/(N q). \tag{14}
```

Here are the changes to [Common Steps §1](../common-steps/steps.md#1-one-role). The arcs from (13) have cost $`\lesssim M/N`$. By the overlap proof of (8), we may discard the points where a different center of (7) is present, costing $`\lesssim H^{3\eta}(M/N)^2`$. At $`[U]>0`$ the assigned center itself contributes negligibly to the subtraction by Poisson decay, so $`|G_i|\gtrsim1`$. At $`U\asymp_*1`$ instead use the lower bound $`\gtrsim1`$ for $`G_i`$ after omitting the multiples of $`q`$. Indeed these are exactly the terms subtracted if the center was selected. Otherwise their total is $`\lesssim H^{-\eta}`$ by the denominator threshold.

The two transformed alternatives at this stage are given by [Power Heights, Projection §§2–3](../power-heights/projection.md#2-reduction-to-a-single-band), with the complex label weights as in [Wiener Cubics, Residual §3](../wiener-cubics/residual.md#3-rational-assignments). More explicitly, use the ordinary test with $`L_0=L=M`$. For $`[U]>0`$ use the full list $`V`$. When $`U\asymp_*1`$ use

```math
V_q=\{v\in V:(v,q)\le B q/M\}
```

with a common sufficiently large subpower $`B`$. The lower bound after omitting the multiples is all that is needed to pass to this restriction by Poisson decay on the other omitted labels. In this case we do not need a lower bound on the original $`G_i`$. This is the restriction in [Common Steps §1](../common-steps/steps.md#1-one-role). The coefficient cut in the transform is a sum over divisors of $`q`$ dividing $`v`$, with subpower coefficients by Möbius inversion. The bounded label weights are common to all moduli before this cut, so Cauchy on each label uses their supremum bound. The remaining hypotheses on the scales of the completed transform are $`K/Y=M^2/N`$ smaller than one by a power, and $`4j\rho<1-2[M]`$ after a fixed moment $`j`$ and then a sufficiently small positive tolerance $`\rho`$ are chosen, as in [Relative Heights §2](../relative-heights/inputs.md#2-available-range). No progression exclusion has been applied.

For clarity, in the first alternative some multiplier $`m\asymp_* M`$ in absolute value with $`(m,q)\asymp_* M`$ gives a large individual Fourier value on the indicated sublist. The grid argument of Common Steps gives $`\gtrsim N^2`$ label pairs with difference divisible by $`g=q/(m,q)`$ and of size $`\lesssim Y/U`$. In the second, $`U\asymp_*1`$ and $`\gtrsim N`$ labels on the indicated sublist are multiples of a divisor $`g\mid q`$ with $`g\asymp_*Q/M`$. In both alternatives the statement holds for $`\gtrsim K/(QU)`$ denominators contributing $`\gtrsim q U/X`$ measure apiece. Only subpower many $`g`$ are possible, by divisors of nonzero differences or labels. Thus there are $`\lesssim M`$ such denominators, giving $`g U\gtrsim h`$. The population of the progression forces $`g U\lesssim h`$. Fixing one $`g`$ now proves both conclusions.

The assertion also gives (14) if the hypotheses use the ratio (12) at least $`\gtrsim1`$ for a set with $`|R_i|\gtrsim1`$. Indeed (8) gives a measure bound $`\lesssim M/N`$ and hence a witnessing family of cost $`\lesssim K`$ in (12). Reduce fractions, losing at most subpowers by divisors, take a measurable choice and split denominator sizes and actual offsets into dyadic bands. Offsets with $`X|\theta|`$ below a sufficiently small subpower may be discarded by the cost bound. The remaining subpower offsets can use $`U=1`$. These steps give (13).

## 3. One central position

For $`i\ne j`$ we claim

```math
\Pr\{\min(|Z_j|,|R_i|)\ge H^{-c}\}
  \ll H^{-c}D/N \tag{15}
```

for some fixed $`c>0`$. We need only treat $`D\ge H^\gamma`$. Suppose instead that both values are $`\gtrsim1`$ on measure $`\gtrsim D/N`$ along a subsequence. Discard points in overlapping arcs of role $`j`$, costing $`\lesssim H^{6\eta}(D/N)^2`$ by [the unweighted calculation](centers.md#2-the-subtraction). We have an assignment to reduced fractions with

```math
q\lesssim h_j D,\quad \nu_{j,q}\gtrsim1/D,
  \quad |\theta|\lesssim1/(Y_j D)
```

by Poisson decay. There are $`\lesssim D`$ possible denominators, so the cost with the displayed widths is $`\lesssim D/N`$.

Apply the one-role argument to $`R_i`$ with this assignment. We detail the width issue since the natural resolution of role $`i`$ can be much coarser. Take dyadic ranges $`q\asymp Q`$, $`|\theta|\asymp W`$ retaining measure $`\gtrsim D/N`$. We may discard offsets smaller than a sufficiently large negative power of $`N`$ by the polynomial size of the denominator range. With $`X=Y_i M_i`$, $`K=h_i M_i^2`$ we have $`X W\gtrsim1`$ by [Common Steps, Arc Overlaps §§1–2](../common-steps/overlap.md#1-natural-widths-of-the-residuals). Indeed after discarding points in overlapping arcs of role $`i`$, its large residuals are covered by $`\lesssim K`$ cells of width $`1/X`$ by Parseval with one derivative for $`G_i`$, and by the same Poisson bound as above for $`Z_i`$. If $`X W`$ were smaller than one by a power we would have $`\gtrsim K/(XW)`$ distinct assigned centers meeting these cells up to enlargement, giving $`\gtrsim K/(XW)^2`$ unequal nearby pairs. Their total is $`\lesssim K^2/(X(XW)^2)`$ by the unequal fraction bound in (8) and cost $`\lesssim D/N`$. This is impossible.

We therefore have exactly (13) with $`U=\max(1,X W)`$. By (14) the assigned denominator is divisible by a fixed $`g\asymp_*Q/D`$ on measure $`\gtrsim D/N`$, and $`W\asymp_*1/(NQ)`$. Hence $`Q\gtrsim h_j D`$, so $`g\asymp_* h_j`$. Each denominator accounts for measure $`\lesssim1/N`$, so there are $`\gtrsim D`$ of them. Each divides $`\gtrsim N/D`$ labels of role $`j`$, giving $`\gtrsim N`$ labels divisible by $`g`$ by the divisor bound. This contradicts (5).

By (11) and (15) every integral containing two residuals and one central factor saves a power over $`D/N`$. Indeed use (11) with $`0<b<c/5`$. At lower levels use $`H^{3b}`$ on the event of (15), and outside that event use the small factor and (8) on the other two. Summing as in (6) leaves only the integral of $`R_1R_2R_3`$.
