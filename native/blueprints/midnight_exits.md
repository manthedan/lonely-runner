# Counting strict rational times through denominator 6n

**1. Set-up.** Here n includes the stationary runner, every speed is an integer between 1 and 3n and K counts reduced fractions modulo one through denominator 6n with every distance strictly above 1/n. All counts use the same list. The two arguments are in the [numbered proof](../replays/midnight_exits/blueprint.md).

**2. Odd inverses.** Steps 1–7 count trials with an odd inverse r and top denominator q just below 2n. Valuations at 2 and 3 separate three possible low labels. If |V| ≤ n + o(n) and K=o(n²), a fixed interval [sn,2sn] with 2/3 ≤ s < 1 must omit linearly many integers. This rules out the proposed near-filling mechanism.

**3. A finite test for each interval.** Steps 8–14 separate the top centers from intervals based at low orders. Let U count reduced top centers with any strict point in their interval, and E count low pairs whose interval contains at least one strict point. These are the failed low intervals. It suffices to test seven rational parameters in each low interval, retaining those within the denominator limit. The resulting estimates are
$`(U+E)/13\le K\le145U+23E.`$
Thus the density question reduces to giving a quadratic lower bound for U+E on the required class.

**4. Why the count remains open.** Steps 15–23 include a 40-runner test for the individual samples. In a family at unbounded size, one speed can serve linearly many indices in each of several roles. That family also has quadratically many strict witnesses elsewhere. It obstructs a uniqueness argument. It does not disprove the density bound.

[Exact checks](../replays/midnight_exits/results.txt) · [Inputs and scope](../replays/midnight_exits/sources.md)

[Further independent review of the amendments](../replays/midnight_exits/recheck.md)
