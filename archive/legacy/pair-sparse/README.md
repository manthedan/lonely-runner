# One sparse winning hit beside arbitrary observations on a rational plane

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose we see two returns of a progression, together with arbitrary data attached to their pair of indices. These data can include every selection decision on the rational plane they span. We show that, even after seeing these data, the expected number of winning returns from a sparse list of speeds is unchanged. The proof lifts the two observed columns simultaneously and estimates a sum of sparse counts at dilated times.

## 1. Statement

Take at most $`N`$ distinct positive speeds $`W\subset[1,N^C]`$, $`C`$ fixed, with

```math
E_+(W)=o(N^3),\qquad
\#\{(v,w)\in W^2:H(v,w)<N^{\mu-\eta_N}\}=o(N^2)
```

for some $`\eta_N\to0`$ and $`\mu\ge b_*=2.704189443\ldots`$ as in the [five-prime estimate](../three-omissions/applications.md#1-at-the-endpoint). Here $`H(v,w)=\max(v,w)/\gcd(v,w)`$ and $`E_+`$ counts additive quadruples. Elect winners in a list $`C_0`$ of $`O(N)`$ distinct positive integer speeds containing $`W`$, allowing $`C_0=W`$. Write $`R_v(n)`$ for the indicator that no smaller speed of $`C_0`$ has the center $`n/v`$ modulo one. For arbitrary intervals $`I_v\subset[-K,K]`$ with $`K`$ fixed let

```math
X(t)=\sum_{v\in W}\sum_{n\in\mathbb Z}R_v(n)1_{\{N(vt-n)\in I_v\}},
  \qquad \mu_X=\frac1N\sum_v |I_v|\frac1v\sum_{n\bmod v}R_v(n).
```

We use uniform time modulo $`N!`$ and allow the intervals to be empty. Arbitrary sublists keep the original winner masks.

Use any of the observations $`Z`$ in [the pair incidence theorem](../pair-incidence/README.md#1-presentations-and-observations) with all speeds on fixed bounded windows of polynomial size as required by [conditional pair moments](../marked-pairs/README.md#1-the-result). Use the same columns as in [pair incidence](../pair-incidence/README.md#2-conditional-independence). They are two independent extended columns in one local frame chart, with $`d\ge2`$ required only if both layers are zero, or one nonzero column in each of two distinct factors, at arbitrary fixed layers in both cases. At the original horizontal indices observe **any joint deterministic mark** $`H_N(j_1,j_2)`$ with values in a fixed compact metrizable space. It may depend on the two fixed layers, but does not use the original vertical integers.

**Theorem.** In any joint limit with $`\mu_X\to m`$,

```math
\mathbb E[X\mid Z,b_1,b_2,H]=m. \tag{1}
```

The criterion on pair heights concerns $`W`$ alone. In particular it need not hold between $`W`$ and the progressions or within the progressions. There is no covering assumption.

The statement for a fixed column pair in a local integral chart is equivalent to the corresponding incidence formula. More explicitly, integrate a bounded continuous test of the observations and pair in compact charts, summing over the eligible pairs with bounded positions and a horizontal weight in $`[0,1]`$. Its limiting integral against $`X-\mu_X`$ is zero. This assertion yields (1) by testing continuous functions of the mark. The chosen pair can also be specified measurably using $`Z`$ in a limiting law by a countable partition into charts and column choices. All fixed finite collections of marks at a single pair can be regarded as one joint mark, so countably many are allowed by exhaustion.

**Plane consequence.** In particular we can observe arbitrary colors on all lines in one rational plane, at all its integral columns and with any fixed denominators subject to the congruence conditions. Use a basis of the saturated plane as the two chosen columns. Every horizontal argument at a rational combination of these columns is the corresponding rational combination of $`j_1,j_2`$. The possible tests for vertical integrality are already in $`Z`$. Thus every finite list of colors is a joint mark in (1). For horizontal dimension one use a plane not contained in the zero layer. In two different factors the same conclusion holds on one line in each factor. A countable collection of ordinary or polynomial observations can be retained whenever every finite subcollection is available in one such system, by conditioning on increasing finite subcollections. In particular this includes countably many polynomial nilmanifold tests by [joint reduction of each finite collection](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series).

The theorem asserts a first moment in this enlarged conditioning. It does not assert the conditional second moment there.

[Two selected counts](products.md) gives the conditional mixed third moment for one sparse winner and two arbitrary structural selections. This conclusion does not need a height test on the selected speeds. [The planar variant](planar.md) treats speeds in a common planar box with no upper bound on the generators.

## 2. Proof

* [Fixed numerator residues](residues.md) permit a fixed congruence in the existing conditional first and second moments before observing the arbitrary marks.
* [Shifts](shifts.md) average away the sparse labels of low valuation. At the threshold valuation the shifted counts use disjoint numerator residues. Greater valuations survive a projection onto fewer observations.
* [Prime dilations](dilations.md) give a conditional deviation bound with arbitrary observation-dependent coefficients on the dilates. The same bound applies to sublists varying with the dilate.
* [The comparison](comparison.md) applies the simultaneous lift to the two structural columns alone. There is no third lifting condition. At one source pair, sum over primes before dropping the common horizontal mark in absolute values. Then estimate the sum conditionally on all ordinary and polynomial levels.

## 3. Finite checks

The arguments above are independent of the following diagnostics. Run them with Python 3 and its standard library, keeping assertions enabled.

```sh
python3 -IB check_batches.py
python3 -IB check_shifts.py
```

* [Batch checks](check_batches.py) use the five primes through eleven and all 511 nonempty subsets of the first nine positive integers. They verify the square bounds for losses and the collision and union estimates, covering 32,574 shared denominators and 1,400 speed ties.
* [Shift checks](check_shifts.py) test 118,400 nonzero digits and 25,400 high-valuation shifts, including 2,746 and 2,833 changes of winner masks respectively. They verify 148,776 two-center lifts at three choices of common valuation, with 5,712 compatible residue pairs before the valuation choices.
