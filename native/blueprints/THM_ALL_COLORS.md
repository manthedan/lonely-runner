# THM_ALL_COLORS

[THM_ALL_COLORS](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_LAYER_NORMALIZATION]. Use the [Relative Colors §1](../../archive/legacy/relative-colors/README.md#1-ordinary-and-colored-observations) setting of finitely or countably many pairwise noncomparable presentations, at uniform time modulo $`N!`$. Thus in one factor the original frame has columns

```math
M(j,n,k)=(B j,N((a B j+h^\top k)t+n),k),\qquad
(j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r,
```

where $`\det B=1/N`$, reduced basis columns shrink, speed coefficients are integral, and nonzero relations have $`|B j|+|k|\to\infty`$. Fixed dimensions may differ by factor. Include ordinary observations at all principal levels. Include **all** horizontal colors $`\mathcal C`$ on rational columns, with arbitrary $`N`$-dependent deterministic bits of the original horizontal input, allowing separate layers and all rational multiples. Use one joint color per rational line. Vertical integrality and fixed congruences use ordinary levels.

Step 2 [uses Step 1]. Take outside counts $`\mathcal D`$ as in [Dilation Events §1](../../archive/legacy/dilation-events/README.md#1-observations). Each list of at most $`N`$ distinct positive integers must meet each fixed rational window in $`o(N)`$ labels, meaning the set of positive integers of the form $`(a B j+h^\top k)/s`$ with $`|B j|+|k|,s\le C`$ and $`j,k,s`$ integral, $`s\ge1`$. Count raw hits or use zero-one numerator masks of period the label, nonincreasing on multiplication and retaining at most one label per center. Error intervals for $`N(vt-n)`$ may vary by label in a fixed bounded range. Use joint limiting laws with countably many tests.

Step 3 [uses Steps 1–2]. Extend any such limit as in Relative Colors by countably many polynomial nilmanifold observations, including any prescribed ones of fixed complexity per test. Let $`\mathcal Z`$ consist of all these structured data and the ordinary observations. Then

```math
\mathbb E[F\mid\mathcal Z,\mathcal D]=\mathbb E[F\mid\mathcal Z]
  \qquad(F\text{ bounded, measurable in }\mathcal Z\vee\mathcal C).
\tag{1}
```

Conditional on $`\mathcal Z,\mathcal D`$, the line colors within and across the factors are mutually independent. Their conditional probabilities use only the ordinary and structured data of their own restriction, with the line there specified. **No extra hypothesis on lengths of relations, dimensions, divisibility or heights is imposed.** In particular all the conditionings in [Slope Colors Theorem 1](../../archive/legacy/slope-colors/README.md#1-statement) for lists of additive energy $`o(N^3)`$ can include $`\mathcal C`$.

Step 4 [uses THM_COLOR_RECORD_INPUT]. The [record argument](../../archive/legacy/relative-colors/README.md#2-proof-of-theorem-1) needs one local assertion. For each restriction to the linear part, or to one offset $`h^\top k_0`$ for primitive $`k_0`$, use the marginal law of this restriction alone with its levels and structured observations. In the former case use columns of layer zero, in the latter columns of **any nonzero integer layers** in the one-offset frame. Need conditional independence on any finite list of distinct rational lines there, with the limiting probabilities of the [horizontal approximants](../../archive/legacy/colored-factors/one.md#1-splitting-a-horizontal-test). The restriction used for a given target never mixes these two cases.

Step 5 [uses THM_PRIME_COLOR_INPUT, INPUT_AFFINE_COLORS]. For layer zero this follows already from [Prime Colors](../../archive/legacy/prime-colors/README.md#1-setting-and-theorem) for $`d\ge2`$, and [Colored Factors, One §5](../../archive/legacy/colored-factors/one.md#5-conditional-bits) for $`d=1`$. Prime Colors also handles the single layer one. We reduce every finite nonzero-layer test to that case.

Step 6 [uses Step 4]. Use a chart in the one-offset frame, now writing $`h`$ for its offset and $`D=d+1`$. Let $`k_i\ne0`$ be the fixed integer layers of the primitive columns tested on this chart, $`Q=\operatorname{lcm}_i|k_i|`$, $`m_i=Q/k_i`$, and $`R=\operatorname{diag}(I_D,Q)`$. Replace $`h`$ by $`Qh`$ at the same time. The new presentation has frame

```math
M'=R^{-1}MR.
```

It has no nonzero relation on bounded windows since a relation gives one in the original by multiplying its layer by $`Q`$. Original full-level ordinary data are recoverable from those of $`M'`$. Indeed an ordinary representative of the latter uses the basis change

```math
\Gamma'=\begin{pmatrix}U&b'\\0&1\end{pmatrix}.
```

Add a linear column combination to its offset so that $`b'`$ becomes divisible by $`Q`$, using $`U^{-1}\bmod Q`$. This uses only a fixed finite level and bounded choices. Then $`R\Gamma'R^{-1}`$ is an integral basis change, and the original representative is $`R(M'\Gamma')R^{-1}`$, with level $`l`$ read from level $`Ql`$. Rechart to the original section. All these operations hold in the limit by first using compact frame charts with null boundaries and bounded changes of basis, then exhausting them.

Step 7 [uses Step 6]. Before recharting, a source column with original indices $`(j_i,n_i,k_i)`$ corresponds in the new system to

```math
(m_i j_i,m_i n_i,1).
```

In the matched local bases the map on its column coordinates $`c_i`$ is $`c_i\mapsto m_iR^{-1}c_i`$. It is integral, and different lines give different points on layer one. Its horizontal function $`f_N(j_i)`$ becomes

```math
f'_{i,N}(j')=1_{\{j'\in m_i\mathbb Z^d\}} f_N(j'/m_i).
```

This also treats sign, all the tests at multiples combined on one line, and tests with original horizontal integrality imposed. Keeping $`Q`$ fixed throughout this limit is essential.

Step 8 [uses Step 7, THM_PRIME_COLOR_INPUT]. In a bounded index box take the decomposition $`f_N=g_N+r_N`$ of [One §1](../../archive/legacy/colored-factors/one.md#1-splitting-a-horizontal-test). Thus $`g_N`$ is approximable in box $`L^2`$ at measure $`1/N`$ per index by fixed-complexity polynomial nilmanifold tests, and $`r_N`$ is orthogonal in the limit to every such test. The same split works under Step 7. For $`g_N`$ use rational substitution and the fixed congruence gate. For $`r_N`$ pair with a test of $`j'`$ and substitute $`j'=m_i j`$ in the sum. Enlarge fixed boxes and use the zero extension. On compact charts the $`L^2`$ errors still tend to zero with the tolerance since a fixed index has vertical hit measure $`O(1/N)`$. Thus [Prime Colors, Frames §1](../../archive/legacy/prime-colors/frames.md#1-the-test-to-be-averaged) gives conditional mean exactly the transformed approximation on those columns.

Step 9 [uses Steps 6–8]. In that application the structured data in the new presentation may include the original structured data. Read original horizontal evaluations in matched bases at rational columns $`R^{-1}c`$, with unchanged horizontal argument. To read full coefficient observations use the finite sets of evaluations with enlarged period levels from [Frames §1](../../archive/legacy/prime-colors/frames.md#1-the-test-to-be-averaged), equivalently [this interpolation](../../archive/legacy/ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors). These are allowed fixed-complexity marks. Include these data on the countable chart refinement. The conditional product formula in the new system projects to the old one: each transformed approximant at the chosen column is the old approximant there, measurable in the original structured and ordinary data. We only use a separate enlarged conditioning per finite test. This proves Step 4.

Step 10 [uses Steps 4–9, THM_COLOR_RECORD_INPUT]. For clarity, in [Merging §3](../../archive/legacy/colored-factors/merge.md#3-reading-the-target-bits) the dilated target entry at multiplier $`q`$ comes from a primitive column with original coordinates $`(q j,n,q k)`$. Primitivity uses $`(n,q)=1`$. In the one-offset restriction the layer is $`q l`$ for a fixed $`l\ne0`$, so the required bits are readings at rational multiples in Step 7. The unit test on $`j_1`$ at primes in the pool outside $`q`$ separates these lines over different $`q`$. Group signs within a list. The pool is finite before the limit in $`N`$ and each list is almost surely finite. Hence, by countable partition, Step 4 applies to **all** entries of these lists conditional on that restriction alone. It is unnecessary to know which entry is ultimately selected under this conditioning.

Step 11 [uses Step 10, THM_COLOR_RECORD_INPUT]. Use all restrictions as distinguished in Relative Colors §2. The cuts there use only ordinary Haar levels, the record of all other positions only bounded-window first moments, and the count record only the outside condition and the same ordinary input. The information bound therefore cancels each isolated centered residual. Successively replacing the line patterns by their approximants gives (1) and the conditional product law, first on finite cylinders and then on the increasing systems.

Step 12 [uses Steps 2–3,11, THM_SLOPE_MOMENTS_INPUT]. A list with energy $`o(N^3)`$ meets the outside condition by Cauchy on the $`O_C(N)`$ pair sums of a fixed rational window. In one common election the distinct-center pair statistic is the product of two interval counts minus the intersection count, so its conditioning extends by (1) and truncation. For different masks use [Slope Colors §2](../../archive/legacy/slope-colors/README.md#2-proof-of-corollary-2) as written: common-center count is measurable after adding countably many interval tests via the logarithmic error phase. Thus the conditional means are unchanged, the distinct-center second moment is the product, and the conditional covariance is the mean common-center count. No condition on coincidences is required.
