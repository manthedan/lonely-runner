# Conditioning on the outside hits

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For an almost cover split into a few progression parts and an outside list, one can ask which progression labels remain essential once the outside hits have been observed. Here we show that observing the whole collection of outside counts does not change the laws of the arbitrary colors once the ordinary and structured data are given. We allow hits before and after electing winners. No additive-energy or height bound is required.

## 1. Observations

Use the [presentations and hypotheses of Colored factors](../colored-factors/README.md#1-presentations) with fixed dimensions, horizontal bases $`B`$, rows $`a`$, offsets $`h`$ and time uniform modulo $`N!`$. Thus one can use any fixed number of one-dimensional progressions with offsets, subject to absence of relations at bounded scaled length within each factor and noncomparability across factors. Higher dimensions use the conditions in that reference. We retain all ordinary levels and arbitrary horizontal colors. Take joint limits and extend by the structured data as in [the colored observation theorem](../colored-factors/README.md#2-joint-observations). Write $`\mathcal Z`$ for the ordinary frames with levels and all these structured observations, and $`\mathcal O`$ for the additional colors.

Take any finite or countable family of lists $`W=W_N`$ of at most $`N`$ distinct positive integers. Impose [the local sparsity condition](../colored-factors/README.md#3-outside-counts) on each list. Explicitly, for every factor and every fixed integer $`C\ge1`$ require

```math
\left|W\cap
  \left\{(aBj+h^Tk)/s: |Bj|+|k|\le C,\quad
j\in\mathbb Z^d,\ k\in\mathbb Z^r,\ 1\le s\le C,\ s\in\mathbb Z\right\}
\right|=o_C(N).
```

In each list use a count

```math
X_N(t)=\sum_{v\in W}\sum_{n\in\mathbb Z}
r_v(n)1_{\{N(vt-n)\in I_v\}},
  \qquad I_v\subseteq[-K,K], \tag{1}
```

with deterministic intervals and $`K`$ fixed separately for each count. We allow either of the following conventions.

* **Raw hits.** Use $`r_v=1`$ everywhere.
* **Retained hits.** Use zero-one functions $`r_v`$ of period $`v`$ satisfying $`r_v(bn)\le r_v(n)`$ for all positive integers $`b`$, with at most one retained speed at any center $`n/v`$. In particular one can elect the least speed at each center, with any containing list of competitors, before applying the interval tests.

Every count is tight by its bounded first moment. The lists can overlap and may include repetitions of the same list with different tests. Write $`\mathcal D`$ for the observations of their limiting counts.

**Theorem 1.** In every joint limit, with the structured extension as above,

```math
\mathbb E[F\mid\mathcal Z,\mathcal D]
  =\mathbb E[F\mid\mathcal Z] \tag{2}
```

for every bounded $`F`$ measurable in $`(\mathcal Z,\mathcal O)`$. In particular, given $`\mathcal Z`$ and all the outside counts, the colors on distinct rational lines within and across the factors are still mutually independent. Their conditional laws are the ones obtained on their own restrictions in Colored factors. The data $`\mathcal Z`$ themselves can carry information on outside counts.

One can prescribe countably many additional structured tests at the outset, or use countably many factors with the hypotheses checked on each finite subsystem. We prove (2) on finite tests with all the required observations included and then use finite cylinders. The same statement allows deterministic bounded weights $`w_v`$ multiplying the summands of (1). Indeed quantize them to a finite mesh, using empty intervals to restrict to any part while leaving all masks unchanged. The error is uniformly small in first moment by the union estimate with multiplicity.

The proof uses a [record of the hits under dilations](record.md). A point seen at dilation $`q`$ with numerator divisible by $`p\mid q`$ is already present at the smaller dilation $`q/p`$. One short record there specifies its contribution for all primes in an interval. We handle changes in the winner by orthogonality. For raw counts, independent thinning of the lists reduces to the retained assertion even when the unretained counts have large tails.

## 2. Simplifying an almost cover

Let $`V`$ consist of at most $`N`$ distinct positive integer speeds. Call it almost covering if

```math
\Pr_t(\|vt\|>1/N\text{ for every }v\in V)\to0.
```

Suppose $`V`$ is a disjoint union of an outside list $`W`$ as in §1 and finitely many parts $`U_i`$. Each part is obtained by choosing arbitrary original indices in a fixed bounded window

```math
|j_l|\le C L_l,\quad |k|\le C,
```

of the corresponding factor and using their positive speeds $`aBj+h^Tk`$. The windows can be enlarged to use a common integer $`C`$. Call a selection **structured** if on each fixed layer its indicator is approximable in box $`L^2`$, to each fixed accuracy for all sufficiently large $`N`$, by functions of fixed nilmanifold complexity as in [the horizontal decomposition](../colored-factors/one.md#1-splitting-a-horizontal-test). The measure on the box is $`1/N`$ per index.

**Theorem 2.** Given an almost cover as above, on a further subsequence of any subsequence one can replace the $`U_i`$ by structured selections in the same windows, keeping $`W`$ and obtaining an almost cover with $`|U_i'|\le |U_i|`$ for each $`i`$. For this assertion exclude the layer $`k=0`$ in horizontal dimension one. Replacements are allowed to use different speeds in the windows. One may also replace only some parts, leaving the rest unchanged. The dimension-one exclusion concerns only the parts being replaced.

If the allowed layers of a part are nonzero and no two are proportional over $`\mathbb Q`$, one can take $`U_i'\subseteq U_i`$ for that part. In particular this applies to a single translate at a nonzero layer. If removing any positive fraction along a further subsequence destroys almost coverage, the original selection on each such part is itself structured on the extracted subsequence.

Even with homogeneous one-dimensional layers among the parts being replaced, for every fixed $`\epsilon>0`$ one can make such replacements with upper limiting miss probability at most $`\epsilon`$. Alternatively one can keep almost coverage in full with at most $`\epsilon N`$ additional speeds in total, still using the original $`N`$ in the hit test. The complexity bounds in these versions can depend on $`\epsilon`$.

The [replacement proof](replacement.md) optimizes on all multiples of a single horizontal and layer vector together. Optimizing each label in isolation could destroy coverage when two labels alternate on the same rational line.

## 3. Checks

Run

```sh
python3 -IB check_records.py
```

[The checks](check_records.py) test the prime interval records, designation of the least prime, the bound for changes of winner, the thinning identity and simultaneous selection on multiples. The arguments in the two chapters give the limiting estimates.
