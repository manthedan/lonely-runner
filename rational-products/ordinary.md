# On the arcs

[Statements](README.md) · [Small amplitudes](diagonal.md) · [The square estimate](square.md)

Keep $`E`$ of (5), (7) from [the diagonal](diagonal.md). Work with $`i=1,2`$ and any product or subproduct $`l`$, allowing one, so $`l=N^{o(1)}`$. There are only $`N^{o(1)}`$ choices. We first work entirely up to losses $`N^{o(1)}`$.

## 1. A common geometry

We detail the assignment inputs. On a subset of (7) of measure $`\gtrsim P/N`$ suppose

```math
|R_i(lt;P_i/l)|\gtrsim1.
```

At the transformed angle use the assigned fraction

```math
l a/q=a'/q'\bmod1,\qquad q'=q/(q,l)
```

in reduced form, with offset $`l\theta`$. This image set still has measure $`\gtrsim P/N`$ since the map preserves Haar probability.
 Its covering cost is $`\lesssim P/N`$. In this use one can fix $`(l,q)`$ by pigeonhole, and take a measurable representative preimage if needed.

By [Common Steps, Overlaps §2 and Steps §1](../common-steps/steps.md#1-one-role), writing $`S=Q/P`$ we have

```math
Y_i P_i W\gtrsim1,\qquad
W\asymp_*\frac1{NQ},\qquad
1\lesssim S\lesssim Y_i/N.
\tag{8}
```

Moreover for some fixed $`g\asymp_* S`$, on a further restriction still of measure $`\gtrsim P/N`$, we have $`g\mid q'`$ and $`\gtrsim N`$ labels on a translate of step $`g`$ and length $`\lesssim N`$.

Here and below we use the indicated proof of Common Steps beyond its stated parameters. Its natural-cell and overlap estimates use only the square and elementary central bounds and $`P/N`$ saving a power. For its character argument, put $`H=N^{3/8+o(1)}`$ large enough to bound the lengths and $`Y_i/N`$. Use $`N'=\min(N,\lfloor Y_i\rfloor)\asymp_* N`$ as there, by the square estimate. We have $`N'\ge H^{5/2+1/20}`$ and $`H`$ is power bounded in $`N'`$. These are the scale checks in [Common Steps, Steps §1](../common-steps/steps.md#1-one-role), including the $`1\le Y_i/N'\le H`$ convention. The central width $`N^\tau`$ is a fixed positive power up to subpower changes, with disjoint arcs. In that proof the width cutoff is used only at bounded-exponent-zero offsets, for the smallness of the omitted multiples above the cutoff, and for (5) in [Wiener Cubics, Residual §3](../wiener-cubics/residual.md#3-rational-assignments). The same checks hold here. All estimates use the normalized tests at a single scale, with at most the original subpower bounds.

By (5) each $`t\in E`$ admits a choice of $`l`$ as above in each of these roles.
 Indeed $`\mathcal S`$ has subpower many terms of polynomially bounded size, and the factors $`H_d,B_d`$ are themselves subpower bounded there. Thus (8) applies for both roles after fixing choices by pigeonhole.

After discarding at most one quarter of $`E`$ in measure we can also suppose on what remains that

```math
\text{for some }g\in\mathcal G,\quad
g\mid q,\qquad g\asymp_* S,\qquad |\mathcal G|\lesssim1.
\tag{9}
```

In fact take the candidate steps supplied in role 1 allowing subpower tolerances on the step, length and population. For any such tolerances the number of steps is subpower by counting pairs of distinct labels and using the divisor bound on their differences. If a uniform choice to give (9) did not exist, pass to a subsequence with a fixed positive exponent tolerance still leaving at least one quarter uncovered. On that part the previous argument with role 1 gives an eligible step by $`q'\mid q`$, a contradiction. Equivalently, first take any fixed positive tolerances and then decrease them to zero sufficiently slowly.

## 2. No large subtraction in either row

Apart from a set of measure $`\ll N^{-c} P/N`$ for some fixed $`c>0`$ we have

```math
|Z_i(lt;P_i/l)|\le N^{-c}
  \qquad(i=1,2)
\tag{10}
```

simultaneously in $`l`$. Otherwise some $`l`$ has a lower bound $`\gtrsim1`$ on measure $`\gtrsim P/N`$ by subsequence selection. The corresponding centers in the original variable give arcs of radius $`\lesssim1/(Y_i P_i)`$ at denominators $`\lesssim (Y_i/N)P`$ with a set of $`\lesssim P`$ denominators. These follow by the central envelope computation in [Product Residuals §2](../product-residuals/reduction.md#2-central-envelopes-and-single-rows), since each $`l`$ is subpower. In particular the cost is $`\lesssim P/N`$. By [Overlaps §2](../common-steps/overlap.md#2-separation-and-overlaps) the centers must agree with $`a/q`$ except on negligible measure.
 Equality forces $`Y_i/N\asymp_* S`$ by the radii and (8). Each denominator in (7) accounts for measure $`\lesssim1/N`$ so there are $`\gtrsim P`$ such denominators. Fix $`g`$ in (9) over $`\gtrsim P`$ of them. Each gives $`\gtrsim N/P`$ labels divisible by $`q'=q/(q,l)`$ and hence by $`g/(g,l)`$. Any label is used with at most subpower multiplicity by the divisor bound at $`lv`$. Thus $`\gtrsim N`$ labels lie on the grid of step $`g/(g,l)`$ and length $`\lesssim N`$, contrary to (1).

## 3. Long remaining multipliers

In the full row write the *original* multiplier $`m`$ for $`l`$ times the one at the transformed angle. Thus the row is

```math
G_i(lt;P_i/l)=\sum_{l\mid m}\psi_i(m/P_i)F_i(m t).
```

Split into signs and values of $`f=(|m|,q)`$. Put

```math
r=q/f,\qquad |m|=f n,\qquad n\asymp P_i/f,\quad (n,r)=1.
```

After the temporary label restriction below, for every fixed $`\alpha>0`$, the sum of the pieces with $`P_i/f\ge N^\alpha`$ is $`O(N^{-c_\alpha})`$ outside a set of measure $`O(N^{-c_\alpha}P/N)`$ on $`E`$, simultaneously in $`l`$, with some $`c_\alpha>0`$. This assertion is about the smooth sums on each piece before taking absolute values.

We give the details as the qualification about smooth sums matters. First for small offsets at the scale of the list we can make a restriction on the labels in the full row. Put $`U=Y_i P_i W\gtrsim1`$. When $`U\asymp_*1`$ retain only labels satisfying

```math
(v,q')\le B q'/(P_i/l)
\tag{11}
```

for a suitable $`B\asymp_*1`$. Here $`q'\asymp_* q`$ in the sense of subpower comparison. The multiples of $`q'`$ are negligible in the full row by (10) if the cutoff applies at its center, and by counting otherwise.
 The other omitted labels are negligible by Poisson summation in the full row, taking $`B`$ larger than twice the maximum normalized offset plus two and using increasingly large fixed derivative orders, as in [Wiener Cubics (4)](../wiener-cubics/residual.md#3-rational-assignments). This gives fixed power errors. When $`U`$ grows by a power, use all labels.

Now use [Joint Large Values, Assignments §4](../joint-large-values/assignments.md#4-a-single-ordinary-test) as in the proof recalled in §1. We explain its application to the split pieces. Fix $`(q,l)`$ at subpower cost. The transformed multiplier $`m'=m/l`$ has

```math
(|m'|,q')=f/(q,l),\qquad
  \frac{P_i/l}{(|m'|,q')}\asymp_* P_i/f.
```

In fact $`q'`$ is coprime to $`l/(q,l)`$. If the claimed estimate fails, we have contributions $`\gtrsim1`$ from one sign and a dyadic band of the gcd on measure $`\gtrsim P/N`$, at a remaining length growing by a power. The precise gcd within that band can vary from point to point. These are exactly the data after the initial split in [Assigned Angles §2](../assigned-angles/assignment.md#2-character-decomposition). The normalized assignment mass and cost at the transformed angle follow from (7)–(8), since $`l=N^{o(1)}`$ and the denominator change is fixed. One can increase $`U`$ to one if necessary at subpower cost. The restriction (11) uses the permitted Möbius expansion before the dual estimate. Thus only the low-frequency principal alternative remains. As in Common Steps this requires $`U\asymp_*1`$ and $`b\mid q'`$ with

```math
(P_i/l)b\,\#\{v\text{ retained}: b\mid v\}\gtrsim q' N.
```

Then (11) implies $`b\asymp_* S\asymp_* Y_i/N`$ and $`\gtrsim N`$ labels in its grid of length $`\lesssim N`$, contradicting (1). This proves the estimate for long remaining multipliers.

Eventually one can use a common threshold $`P_i/f\le L_*=N^{o(1)}`$ for the retained short pieces, independent of $`l,t`$. Indeed first use thresholds $`N^\alpha`$ with fixed $`\alpha\downarrow0`$, then slow the decrease so the union of exceptional sets and all pointwise errors above, even after summing over products, are bounded by $`D^{-100}P/N`$ and $`D^{-100}`$ respectively. This uses $`D=N^{o(1)}`$. In the retained short pieces undo (11). Every label it excluded is divisible by a divisor of $`q'`$ of size $`\gtrsim S\asymp_*Y_i/N`$ when that restriction is used. Thus (1) bounds their total number by $`N^{1-\kappa+o(1)}`$. Only subpower many multipliers are retained at any fixed $`q`$, so the cost is negligible.

We conclude that after deleting at most one more quarter of $`E`$, throughout the remainder each of the first two residuals at any $`l`$ can be replaced by

```math
\sum_{\substack{m:\ l\mid m\\ P_i/(|m|,q)\le L_*}}
\psi_i(m/P_i) F_i(mt)
\tag{12}
```

at cost $`O(D^{-90})`$. All row factors being replaced are bounded by $`D^{o(1)}`$ for $`H_d`$ and by a subpower of $`N`$ in general. In fact the product computation can use the bounds for $`H_d,B_d`$ in (5), replacing within each $`B_d`$ first. Hence the resulting error in $`\mathcal S`$ is $`O(D^{-80})`$. We still write $`E`$ for this set. We have kept (7)–(9), and $`|E|\gtrsim_D P/N`$.
