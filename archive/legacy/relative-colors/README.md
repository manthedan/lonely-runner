# Conditioning on some of the colors of a progression family

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Consider a family of progression lattices with arbitrary horizontal colors. Some of the lattices can obey stronger individual hypotheses than others. We prove an independence statement for their colors even after seeing every color in the remaining lattices and counts of sparse hits. As a consequence we can keep the arbitrary selections in all one-dimensional progressions while studying mixed moments involving higher-dimensional progressions.

## 1. Ordinary and colored observations

Use time uniform modulo $`N!`$. Use the ordinary [presentations](../progressions/bases.md#1-presentations), noncomparable in pairs on every subsequence, with fixed dimensions, shrinking reduced bases $`B`$ of determinant $`1/N`$, integral speed rows $`a B`$ and integral offsets $`h`$. In each factor the columns in original coordinates are

```math
(Bj,N((aBj+h^\top k)t+n),k),\qquad (j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

As there, for every fixed bound on $`|Bj|+|k|`$ only the zero index $`(j,k)`$ can give speed zero eventually. Record ordinary frames with principal levels and arbitrary deterministic horizontal colors at all rational columns in the [moving frame convention](../index-colors/observations.md), with colors allowed to depend on $`N`$ and the layer. As usual a color can include all the tests on rational multiples on its line. Integrality conditions on original vertical coordinates are read on the ordinary levels.

Call a **restriction** the linear part of one presentation or the part with the single offset $`h^\top k_0`$ for one fixed primitive layer vector $`k_0`$. A line in column coordinates uses the restriction with no offset on layer zero, and the restriction to its layer direction otherwise. Distinguish any collection of restrictions satisfying the individual [hypotheses of Colored factors §1](../colored-factors/README.md#1-presentations). This includes all restrictions in horizontal dimension one. Only distinguished restrictions require these hypotheses.

Write $`\mathcal G`$ for the colors on lines using the distinguished restrictions and $`\mathcal T`$ for the remaining colors. Take joint limiting laws and extend by the countably many structured data of [the horizontal approximations](../colored-factors/one.md#1-splitting-a-horizontal-test), including any further prescribed fixed-complexity polynomial nilmanifold tests. Write $`\mathcal Z`$ for these structured observations and the ordinary data of all the factors. This includes the coefficient observations from [simultaneous reduction](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series). Increasing systems of observations can be taken as in [Centering §3](../three-marks/centering.md#3-deduction-of-the-theorem).

For the count data $`\mathcal D`$ use the [outside counts of Dilation events §1](../dilation-events/README.md#1-observations). In particular every tested list has size $`O(N)`$ and meets the fixed rational windows in $`o(N)`$ labels. Explicitly for each fixed $`C`$ and each factor its intersection with

```math
\left\{(a B j+h^\top k)/s : |Bj|+|k|\le C,\quad
(j,k,s)\text{ integral},\quad 1\le s\le C\right\}
```

has size $`o_C(N)`$. Count raw hits, or retain at most one speed at each center, using masks $`r_v`$ on numerators modulo the speed $`v`$ with $`r_v(bn)\le r_v(n)`$ for every positive integer $`b`$. Use any fixed bounded range of deterministic label intervals for $`N(vt-n)`$. Lists of size $`O(N)`$ can be partitioned into boundedly many with at most $`N`$ labels each, preserving the masks. There are no height or energy requirements at this stage.

**Theorem 1.** In these joint limiting laws, for any bounded $`F`$ measurable in $`\mathcal Z\vee\mathcal G`$,

```math
\mathbb E[F\mid\mathcal Z,\mathcal T,\mathcal D]
  =\mathbb E[F\mid\mathcal Z]. \tag{1}
```

The lines of $`\mathcal G`$ have independent color laws under this conditioning. Each such law uses just its own restriction's ordinary and structured data to evaluate the color probabilities, with the chosen line specified in that restriction. The statement permits countably many factors and observations, with all hypotheses checked on each finite subsystem.

## 2. Proof of Theorem 1

We give the details needed to use [the record argument](../dilation-events/record.md) with restrictions of both kinds. Work with finite systems and compact frame chart tests. Before testing, merge all prescribed color patterns along each rational line, using one primitive representative per line. At a target line of $`\mathcal G`$ split the pattern bit into its limiting horizontal approximation and the centered residual, by [the single-restriction construction](../colored-factors/one.md#5-conditional-bits). We show the residual cancels against ordinary weights, structured tests, and arbitrary horizontal patterns at the other lines including $`\mathcal T`$, multiplied by a bounded function of finitely many counts. Additional structured tests on the target line are allowed. One may use [evaluations at a fixed grid](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors) for the coefficient observations, so those tests use only the corresponding horizontal arguments together with ordinary levels.

Here is where the individual hypotheses enter.

* [The coprimality calculation](../dilation-events/record.md#1-coprime-numerators) for an outside count uses the ordinary first moment alone. This holds on all factors together. The rational window condition supplies the coincidence input as in [the count argument](../colored-factors/moments.md#1-coincidences-in-fixed-windows). With bounded horizontal coordinate and fixed layer, a reduced basis gives a box of volume $`O(N)`$. Every fixed rational dilate intersected with the positive integers lies in some enlarged rational window. Thus no factor needs the individual colored condition in this calculation.
* Use [the extra blocks of primes](../dilation-events/record.md#3-the-family-of-dilations) and the same cuts, in particular the two unit tests at the target and one assigned block for each nontarget position. The lower bound on the probability of each cut, and its asymptotic independence of the fixed integrand, use only product Haar measure on the ordinary frames at the finer levels. In the latter assertion one first projects the entire fixed integrand, including arbitrary colors and the bounded function of counts, onto all ordinary levels, then approximates it by finitely many. This step does not assume any independence of the colors.
* [The target lists](../colored-factors/merge.md#3-reading-the-target-bits) now use just its distinguished restriction. Indeed a fixed unimodular change followed by omitting irrelevant offsets gives that restriction, and preserves whether a column of the given layer is primitive. At dilation $`q`$ the original primitive target index $`(j,n,k)`$ has primitive source representative $`(qj,n,qk)`$ by the unit condition $`(n,q)=1`$. The second unit test on $`j_1`$ separates these representatives at different dilations. With the two possible signs grouped, the bits throughout the lists are independent conditionally on this one restriction's structured and ordinary data, by the single-restriction theorem. Importantly, at this step we use the marginal law in that restriction alone. All the full-frame information needed to select a position is included later in the record.
* [The record for the other positions](../colored-factors/merge.md#4-a-short-record-of-the-remaining-positions) needs only the bounded-window first moment at each factor. In fact at any position with vertical integer divisible by an assigned $`p\mid q`$, exchange $`p`$ for an unused prime of the same dyadic interval. The same original horizontal input at the new dilation occurs in an enlarged ordinary window. This records a bit once for all such uses and gives exactly the same entropy bound for arbitrary horizontal patterns on $`\mathcal T`$. Here $`O(N)`$ indices suffice in a given bounded horizontal window, each with expected number of hits $`O(1/N)`$ unless it is the zero index on layer zero, which cannot contribute a nonzero column with bounded vertical position.
* The extra [record for outside counts](../dilation-events/record.md#4-the-extra-record) uses the unchanged coprimality calculation above. Its entropy and the error due to changes of retention involve the lists alone. In particular the total record entropy divided by the number of dilations tends to zero with the lower prime cutoff tending to infinity, for a fixed number of extra blocks. [The information inequality](../dilation-events/record.md#5-conditioning-on-the-record) therefore gives cancellation on sending that cutoff to infinity, the chart error to zero, and then the number of extra blocks to infinity, in that order. This proves the assertion for retained counts. [Independent thinning](../dilation-events/record.md#6-raw-counts-by-thinning) includes raw counts as well since all thinned lists still satisfy the rational window condition.

Replace the bits of $`\mathcal G`$ successively by their limiting horizontal approximations. The previous replacements are structured tests up to arbitrarily small $`L^1`$ error. Thus every error term has just the isolated residual treated above, with no restriction on the colors of $`\mathcal T`$. The product of the replacement functions gives the conditional expectation in (1), with the same answer after omitting $`\mathcal T,\mathcal D`$. This proves (1) and the product statement by finite patterns and bounded approximation. For increasing systems, test first against the fixed finite observations on both sides and include the single-restriction approximations at every later stage. The product expression remains unchanged, so the identities pass to the limit.

## 3. Sparse moments

Now take a list $`W`$ of at most $`N`$ distinct positive integers satisfying

```math
\max W\le N^{4/3+o(1)},\quad E_+(W)=o(N^3),\qquad
\#\{(v,w)\in W^2:\max(v,w)/(v,w)\le JN\}=o_J(N^2)
```

for each fixed $`J>0`$, with $`(v,w)`$ the gcd and $`E_+`$ the additive energy. Require the same upper bound $`N^{4/3+o(1)}`$ on absolute speeds in every fixed observed window. Elect the least speed at every center $`n/v`$ within $`W`$. Use arbitrary deterministic label intervals $`I_v,J_v`$ inside a fixed bounded range of $`N(vt-n)`$, including empty intervals. Write $`X_I,X_J`$ for the elected counts, $`Y_{I,J}`$ for ordered elected pairs at distinct centers in these tests. Take joint weak limits with single means tending to $`m_I,m_J`$. Use the same letters for limiting counts.

In Theorem 1 distinguish all restrictions in dimension one, and any additional eligible restrictions. Write $`\mathcal H=\mathcal Z\vee\mathcal G`$. Choose a rational plane of columns in any one remaining factor, or one rational line in each of two such factors. Let $`\mathcal P`$ record arbitrary horizontal colors on the chosen plane or lines, including rational multiples. Use fixed choices in local charts or choices measurable in $`\mathcal Z`$.

**Theorem 2.** In the above joint laws,

```math
\mathbb E[X_I\mid\mathcal H,\mathcal P]=m_I,\qquad
\mathbb E[Y_{I,J}\mid\mathcal H]=m_I m_J. \tag{2}
```

More generally for any bounded $`D`$ measurable in $`\mathcal Z\vee\mathcal T`$,

```math
\mathbb E[Y_{I,J}D\mid\mathcal H]
  =\mathbb E[Y_{I,J}D\mid\mathcal Z]. \tag{3}
```

Thus testing the conditional pair moment against one further color in $`\mathcal T`$, in addition to all the observations of a distinguished family, reduces to testing with the latter family's ordinary and structured data. Formula (3) by itself gives no factorization of the right side for a general $`D`$.

**Proof.** A fixed rational window has $`O(N)`$ pair sums by the reduced basis bounds, first at each fixed layer and denominator. Cauchy–Schwarz would give energy $`\gg N^3`$ for a positive-density intersection with $`W`$, so the window condition of Theorem 1 holds. Use $`X_I,X_J,X_{I\cap J}`$ in $`\mathcal D`$. Indeed the least-speed masks are monotone under multiplication, and

```math
Y_{I,J}=X_I X_J-X_{I\cap J}
```

holds for all sufficiently large $`N`$ and in the joint limits. The [relative moment bounds](../relative-grid/README.md#3-application-to-almost-covers) give uniform integrability, and for all the ordinary and structured data give

```math
\mathbb E[Y_{I,J}\mid\mathcal Z]=m_I m_J,\qquad
\mathbb E[X_I\mid\mathcal Z,\mathcal P]=m_I.
```

For the latter use [the two-column formula](../centered-rank-two/conditioning.md#2-changing-the-sparse-hypotheses) on a basis of the saturated plane or the two primitive lines as in [the plane consequence](../pair-sparse/README.md#1-statement). The factors supplying colors outside $`\mathcal G`$ have horizontal dimension at least two. One can use fewer positions by dropping tests. If a plane includes distinguished lines, apply this argument to just its remaining colors. The identity requires no joint mark that depends on the chosen positions of colors from $`\mathcal G`$.

Theorem 1 says that $`\mathcal G`$ is conditionally independent of $`\mathcal D\vee\mathcal T`$ given $`\mathcal Z`$. This gives (3) by testing against bounded functions of $`\mathcal H`$ and truncating the integrable pair count. It gives (2) in exactly the same way, taking $`D=1`$ for the pair and including the remaining plane colors for the single. This proves the theorem.

## 4. A mixed conditional identity

Take as distinguished all restrictions of some whole factors, including all factors of horizontal dimension one, and no others. Let $`\mathcal U`$ consist of their ordinary and structured data and their arbitrary colors. In any of the remaining factors take selected positive labels from finitely many fixed layers in bounded boxes, without repeats. Use a separate election within each of those factors. Write $`T_f`$ for the structural winning count on these layers with bounded deterministic label intervals of scaled error and bounded deterministic horizontal weights. For a second family $`T_g`$ one may use the same or other factors with their fixed elections.

Then in limiting laws,

```math
\begin{aligned}
  \mathbb E[X_I T_f\mid\mathcal U]&=m_I\mathbb E T_f,\\
  \mathbb E[X_I T_f T_g\mid\mathcal U]&=m_I\mathbb E[T_f T_g].
\end{aligned} \tag{4}
```

The same formulas hold with $`\mathcal U`$ replaced by $`\mathcal H`$ and the expectations on the right replaced by conditional expectations given $`\mathcal Z`$. For the pair, if $`\mathcal Z_0`$ denotes ordinary and structured data in the distinguished factors only, then

```math
\mathbb E[Y_{I,J}T_f\mid\mathcal U]
  =\mathbb E[Y_{I,J}T_f\mid\mathcal Z_0]. \tag{5}
```

In particular, the sharp unconditioned identity
$`\mathbb E[Y_{I,J}T_f]=m_I m_J\mathbb E T_f`$
from [the relative estimates](../relative-grid/README.md#3-application-to-almost-covers) need only be strengthened to $`\mathcal Z_0`$ for it to hold conditional on all of $`\mathcal U`$.

Here are the details. On compact charts all structural terms are read on finitely many columns of enlarged bounding windows. A smaller-speed competitor at a tested center also lies in the enclosing symmetric error window. In the limit a coincidence is on the same rational line as in [the structural election argument](../pair-sparse/products.md#2-reading-products-on-columns). Thus each winning contribution uses just colors on one line, with real errors and vertical congruences known from $`\mathcal Z`$. Variable intervals are included by recording both endpoints as horizontal colors, with boundary events null by summing the single-hit lengths in an arbitrarily fine mesh. Any two lines in one factor are contained in a rational plane. Therefore (2) applies termwise to one or two such contributions. The one-line conditional color law and the two-line product law given $`\mathcal Z`$ use only data in the contributing factors, by [the law on one or two lines](../pair-incidence/README.md#2-conditional-independence). These statements concern sums of contributions, so the rules for choosing columns can use just charts in the contributing factors.

The full raw bounding windows are $`\mathcal Z`$-measurable and have finite second moments in the limit. Indeed this follows from [pair intensities](../pair-incidence/positions.md) for independent positions. For proportional positions on layer zero, primitive intensity along their multiples costs at most a fixed constant times $`\sum_{k\ge1} k/k^{d+1}`$ by grouping pairs according to the maximum absolute multiplier $`k`$. Here $`d\ge2`$. On any nonzero layer the multiplicities of collinear pairs are bounded by the layer choices. Thus the raw window bound and (2) permit summing and removing compact cutoffs by domination in the limiting law, both for (4) and for (3) with $`D=T_f`$. No finite untruncated third moment convergence is used.

The remaining factors' ordinary and structured data are independent of $`\mathcal Z_0`$ by [the joint coefficient law](../nil-marks/coefficients.md#3-the-limiting-measure) with approximations and increasing systems taken separately within each factor. By (1) the conditional distribution of the distinguished colors given $`\mathcal Z`$ uses only $`\mathcal Z_0`$. This gives (4) on projecting to $`\mathcal U`$. Likewise the projection of any $`\mathcal Z`$-measurable integrable quantity to $`\mathcal U`$ equals its projection to $`\mathcal Z_0`$. Applying this to the right side of (3) gives (5).

In particular we may take all one-dimensional progressions with their offsets as the distinguished factors. On the remaining factors take also the [simultaneous system for triples of lines](../three-marks/centering.md#3-deduction-of-the-theorem). For one-time occupancy indicators on any three distinct lines in those factors the conditional law given $`\mathcal H`$ factors with its ordinary three single probabilities given $`\mathcal Z`$, by (1) and [the three-line argument](../line-probabilities/finite.md#1-columns-and-occupied-lines). Thus the first three conditional occupancy calculations there can all retain the distinguished selections.

The distinction between (4) and (5) concerns conditioning with additional colors from higher-dimensional factors. The latter does not assert an explicit formula for two sparse hits conditional on those colors.
