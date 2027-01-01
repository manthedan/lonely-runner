# How many speeds can reach a prescribed distance?

**1. Question.** Keep every mover and consider all times at which every distance is at least 1/n. How many speeds fail to reach a given threshold even at their own best time? This question uses different times for different speeds.

**2. Proof dependencies.** For a sufficiently small fixed fraction of changes to a dilated progression, [Steps 1–4](../replays/midnight_clearance/blueprint.md) use [strict triple coverage](../replays/midnight_window/blueprint.md) when there are at least $`n^{19/20}`$ changes. In the other range they use [the lift and difference estimates](../replays/midnight_local/blueprint.md) on the full safe set. A standard index failing to reach 1/6 must be divisible by every missing order selected there.

**3. Counting.** Steps 5–7 give the bound $`\theta n+O(1+\min(r,n^{19/20}))`$ on the number strictly below $`\theta`$, simultaneously for $`0<\theta\le1/6`$. With one change the list of speeds 2 through n attains the leading term. Attainment at the actual speed need not decide the equations with arbitrary real labels.

[Exact checks](../replays/midnight_clearance/results.txt) · [Inputs and scope](../replays/midnight_clearance/sources.md)
