# A positive fraction of the speeds on one grid

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose a list of at most $`N`$ integer speeds brings at least one runner within $`1/N`$ of the starting point at almost every time. We show that a fixed positive fraction of the speeds share one divisor, with all the corresponding quotients below $`N^{3.702}`$. The divisor is allowed to depend on the list. The speeds may be arbitrarily large.

## 1. Statement

Let $`V`$ be a set of at most $`N`$ distinct positive integers, let $`\theta`$ be uniform modulo one and write

```math
X_N(\theta)=\#\{v\in V:\|v\theta\|\le1/N\},\qquad p_N(V)=\Pr(X_N=0).
```

Here $`\|\cdot\|`$ is distance to the nearest integer. For $`g\in\mathbb N`$ and real $`L\ge1`$ let $`g[1,L]=\{gj:j\in\mathbb N,\ 1\le j\le L\}`$.

**Theorem.** There are absolute constants $`c,\eta>0`$ such that for all sufficiently large $`N`$, if $`p_N(V)<c`$ then

```math
\boxed{\displaystyle
  \max_{g\ge1}|V\cap g[1,N^{3.702-\eta}]|\ge cN.} \tag{1}
```

In particular $`\Pr(X_N\ge cN)\ge 2N^{-4.702+\eta}`$, by taking $`\|g\theta\|\le N^{-4.702+\eta}`$ at a witnessing divisor $`g`$. All the speeds in the intersection hit simultaneously at these times.

The [pair theorem](../return-pairs/README.md#1-statement) gives a shorter grid, with exponent strictly below $`2.702`$, containing at least $`N\exp(-C\log N/\log\log N)`$ speeds. Here we obtain a constant fraction on a longer grid. A grid of length $`N^{1+o(1)}`$ with $`N^{1-o(1)}`$ speeds would be a further step, equivalent to a [third moment bound](../grid-inverse/README.md) at exponent $`1-o(1)`$. The Lonely Runner Conjecture remains open in this argument.

Choose fixed exponents

```math
2.70<b'<b<2.702,\qquad b+1<B<3.702,\qquad \eta=3.702-B,
```

where $`b'`$ is given by [the weighted triple threshold](../return-pairs/threshold.md), valid for all fixed positive lower exponents on the relation height. These choices are used throughout.

## 2. From almost coverage to two kinds of speeds

Suppose (1) fails for this $`\eta`$. Taking $`c\downarrow0`$ gives a sequence with $`N\to\infty`$,

```math
p_N(V)\to0,\qquad
  \sup_g|V\cap g[1,N^B]|=o(N). \tag{2}
```

Pass to [almost covering sublists of fixed polynomial height](../fixed-height/README.md), dividing each sublist by its common divisor. Uniform measure is preserved under integer multiplication, and any grid after division gives a grid of the same length before division. Thus (2) persists and we have $`V\subset[1,N^C]`$ for a fixed $`C`$.

Define the reduced height $`H(v,w)=\max(v,w)/\gcd(v,w)`$. By [the deletion in Theorem 1 of the scale estimate](../scale-mass/README.md), we may suppose

```math
\#\{(v,w)\in V^2:H(v,w)\le LN\}=o_L(N^2)
  \qquad\text{for each fixed } L. \tag{3}
```

Indeed (2) excludes positive proportions in grids of every fixed linear length. The labels removed have total retained mass $`o(1)`$ in the old list, counting only the longest interval at each rational center. Only points in these removed winning intervals can newly miss. Keep the original $`N`$ throughout.

Use the [progression decomposition](../progressions/README.md#1-separating-the-speeds) and the [grouping and merger of the parts](../rank-cutoff/README.md#2-reduction-and-progression-classes). These steps require no minimization over almost covering prefixes. On subsequences we have $`V=W\sqcup S`$ with the following properties.

* The sparse part $`W`$ has additive energy $`E_+(W)=o(N^3)`$, where energy counts ordered quadruples satisfying $`x_1+x_2=x_3+x_4`$.
* The structural part $`S`$ is exhausted up to arbitrarily small limiting proportions by finite collections of disjoint progression parts. Each fixed part has positive limiting proportion and lies in a progression of bounded rank and volume $`O(N)`$. Group parts by equivalence of their horizontal bases. Within each class any finite collection admits one joint lattice presentation, with shrinking horizontal mesh of covolume $`1/N`$ and bounded horizontal and layer coordinates. All labels in fixed enlarged windows are polynomially bounded by [the slab estimate](../structured-mass/README.md#2-the-mass-bound). The zero layer in horizontal dimension one has negligible selection by (2).

Elect the least speed at each center $`n/v`$ separately in $`W`$ and in each structural class. At the original radius the elected intervals cover the same set as the full list. We will also use intervals common to two times. For these, least speeds at a common center still give the longest intervals.

## 3. Proof of the contradiction

Here is the arithmetic step that makes a constant fraction possible. In a product of three hit counts, the third height

```math
\frac{\max(x,y,z)}{\gcd(x,y,z)}
```

can be small on many triples even when (2) holds. We need a bound on suitably capped scores supported at three distinct centers. The target is the product of the three raw means.

* [Varying widths](widths.md) gives this bound for high triples on any rectangle of labels, using the strict inequality $`b>b'`$.
* [Projection to a common divisor](sparse.md) gives the same bound on rectangles where two labels are multiples of $`G`$ and the third fails a slightly weakened divisibility test. This uses [concentration of projected hits](../projected-hits/README.md).
* To charge the product only once, [remove such rectangles successively](entropy.md#6-from-score-estimates-to-a-law-on-triples). Positive excess would leave a law on low triples, with bounded pair densities, for which divisibility shared by two roles is almost always shared by the third. The [entropy argument](entropy.md) already forces a positive proportion on a grid at every exponent above $`2b-1`$. The [coefficient congruence](volume.md) exploits the short linear relations on the remaining triples to lower that threshold to $`b+1`$. This contradicts (2).

Consequently the [sparse estimates](sparse.md#2-applications-to-sparse-lists) hold under (2). With (3) we obtain [conditional moments and a dilation bound](inputs.md). In particular the limiting mean $`m`$ of the sparse elected count at the original radius satisfies $`m\ge1`$. The [height estimate for active layers](crossing.md) gives a stronger pair bound when one label lies in a structural layer. This is used in the [mixed moment](mixed.md) with two sparse hits.

For $`s=3/8`$ and $`s=1/8`$, choose a displacement $`\tau`$ at which the expected number of raw intervals covering the initial time and lost by $`\tau`$ is $`s`$. At the midpoint keep the intervals common to both endpoints. Write $`H,D`$ for the limiting sparse and structural elected counts at these new widths and $`h,t`$ for their means. The two-argument $`H(v,w)`$ always denotes pair height. Use a common subsequence with all the required joint laws and limiting means.

By [counting the last departure](basic.md#2-a-bound-on-the-probability-of-no-common-interval), almost coverage yields

```math
\Pr(H+D=0)\le s^2/2. \tag{4}
```

Indeed on the event in (4) all initial intervals depart. At the step where the last one leaves, some new interval must cover the time tested, apart from misses on a finite mesh. Summing the expected products of departure increments and cumulative arrivals gives (4) as the mesh is refined.

The [line calculation](common.md) gives the mixed factorial moments through order three and additional identities for individual line indicators. The sparse cubic is bounded by $`(2-s-t)^3`$. At $`s=3/8`$ an [integer polynomial inequality](basic.md#3-a-lower-bound-on-the-common-structural-mean) now forces $`t>1/2`$. The structural mean can only increase when we decrease the displacement to the one at $`s=1/8`$. There we have

```math
h\ge m-1/8\ge7/8,\qquad 1/2\le t\le15/8-h,\qquad
\Pr(D=0)\ge 5/8-t/2
```

by [turnover of the structural intervals](turnover.md). On this entire domain the [line probability inequalities](profiles.md) give $`\Pr(H+D=0)>1/128`$, contradicting (4). This proves (1).

## 4. Exact checks

Run the [certificate verifier](check_common.py) with [its data](common.txt), the [finite arithmetic tests](check_entropy.py) and the [coefficient checks](check_volume.py) from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_common.py
python3 -IB check_entropy.py
python3 -IB check_volume.py
```

The first check is part of the proof. It uses integer and rational arithmetic on ten parameter boxes, 256 selectors and 1,459 rectangles for the line probabilities. The least of the 600 global controls above the required threshold is $`1887852583193/6400000000000000`$. The other two checks illustrate the [arithmetic estimates](entropy.md#8-finite-checks) and [coefficient argument](volume.md) on finite examples.
