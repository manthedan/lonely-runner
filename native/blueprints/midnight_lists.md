# When bounded lists of ratios miss almost all winning triples

**1. The election.** Fix the cutoff K. At each rational center elect the smallest speed in the original list V, before restricting to the sublist W. Count short hits on W only when the total number D of full winning hits in V is at most K. For the standalone score take V = W and N/2 < |W| ≤ N with the original majority calibration. [Steps 1–4](../replays/midnight_lists/blueprint.md) specify the probabilities and the three integer coefficients determined by distinct winning centers.

**2. Bounded lists.** Suppose W has additive energy o(N³). Give each pair a list of at most B rational coefficient ratios, reversing the ratios when reversing the pair. Steps 5–9 prove vanishing expected gated weight for triples whose actual coefficients match all three lists. One must first restrict to those covered records, then compute loads, and only then discard light ratios. The two successive divisibility estimates apply to these same records. Steps 10–12 and 17 explain the consequence for excess probability when almost all short relations are captured.

**3. An application with arithmetic hypotheses.** Steps 13–19 assume the specified weighted pattern of valuations at large distinct primes. They use [the estimate for bounded lists](../replays/midnight_lists/blueprint.md) and [a projection calculation](../replays/midnight_lists/projection.md) with the variance bound of [Koukoulopoulos, Maynard and Yang, Theorem 2](https://arxiv.org/pdf/2404.14628v2#page=3). An additional lower bound on the size of the valuation data gives the full-height conclusion. [Examples and limits](../replays/midnight_lists/families.md) separate the hypotheses.

**4. Outstanding step.** A general list with small additive energy has no assumed valuation structure or bounded coverage. A uniform upper bound at a fixed cutoff for all such lists remains open.

[Exact checks](../replays/midnight_lists/results.txt) · [Inputs and scope](../replays/midnight_lists/sources.md)

[Further independent review of the amendments](../replays/midnight_lists/recheck.md)
