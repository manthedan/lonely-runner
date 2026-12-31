# A test for almost covers using the original race

**1. The question.** A positive speed v blocks the times within $`1/(Nv)`$ of its rational centers $`n/v`$. A list V of at most N distinct positive integer speeds is an almost cover along a sequence if the fraction $`p_N(V)`$ of times missed by every such interval tends to zero. Can the structure of V be recovered from this hypothesis alone? The following test applies at arbitrary heights. It requires no initial safe time.

**2. Which sublists to test.** Form the table of ordered pair sums. Give each label v the degree

```math
d(v)=N^{-2}\#\{(a,b,c)\in V^3:v+a=b+c\}.
```

Sort by increasing degree, breaking ties by speed. Either the labels above a fixed positive degree already cover to any prescribed accuracy and number more than $`0.51N`$, or a whole interval of majority prefixes has a large simultaneous-hit count and small degree. [The precise alternative](../replays/frontier_cutoff/blueprint.md) uses absolute, ineffective constants. A finite set of candidate ranks suffices to meet the interval.

**3. What to count.** For a majority prefix U, set x by the [raw shortening rule](sprint10_fixed_cutoff.md). At uniform time count all distinct centers hit by the original V in D. At each center the smallest speed in V wins. Count that center in Z if the winner is in U and hits within the shortened radius $`(1-vx)_+/N`$ in phase units. Thus one can test many prefixes with a common time, original winners and cutoff. The second alternative requires

```math
\mathbb E[Z(Z-1)(Z-2)\mathbf 1_{D\le K}]>
  (1+3(2|U|/N-1)/5)^3+1/100.
```

At the same cutoff, recomputing both winners and D on U can only increase the statistic.

**4. Why it matters.** The [main moment bound](../replays/frontier_cutoff/proof/blueprint.md) applies when the part lying in boundedly many generalized progressions at each fixed tolerance misses a positive fraction of times. It uses second moments and a last-departure estimate. The [independent reconstruction](../replays/frontier_cutoff/review/blueprint.md) checks why a single cutoff works even when untruncated third moments do not stay bounded. The sorted test uses pair-sum degrees to approximate the low-energy remainder. No structural partition needs to be supplied to the test.

**5. Open implication.** An upper bound in [the fixed-cutoff question](sprint10_fixed_cutoff.md) on the relevant low-energy prefixes would rule out an almost cover with vanishing median degree. The bound remains open. Neither the tight case nor this implication proves that a single progression covers, or that every ordinary race has a safe time.

**6. Evidence.** See the [review record](../replays/frontier_cutoff/audit_report.md), [proof inputs and failed shortcuts](../replays/frontier_cutoff/sources.md) and [current graph](../claims.jsonl) for `THM_CUTOFF_OR_TIGHT` and `THM_FRONTIER_SORTED_CUTOFF`.

~~~sh
python3 -OB native/reproduce_all.py --wave frontier_cutoff --timeout 300
~~~
