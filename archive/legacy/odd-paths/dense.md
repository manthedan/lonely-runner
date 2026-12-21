# Iterating the dense case

[Main results and proof index](README.md)

[Main result](README.md) · [Graph data](setup.md)

We show that the graph data are impossible if $`\ell\asymp_* L`$,
for every $`b>0`$. This implies in particular that $`f=0,[\ell]=s`$
in (2) is impossible, by the compression in [§2](setup.md#2-compressing-a-row-divisor).

Use [the two-label lift §§1–3](../threshold-cubics/lift.md).
Here is the verification of the hypotheses throughout the iteration.
The step takes

```math
(N,Y,X,K,L)\longmapsto (NL,LY,LX,K,L),
```

with subpower factors always allowed, and with $`h`$ unchanged.
At the current step (18) of that proof applies at resolution $`1/X`$
because $`K L/X=L^2/N\lesssim1`$. The upper degrees of each label-bin
pair can therefore be taken subpower by deleting a small fraction
of edges. The count of triples of two edges to a common bin and
a further shared label is $`\gtrsim K L^3`$ as in §2 there.
For (19) at the bin resolution $`1/Y`$ we use $`K L/Y=L^3/N\lesssim1`$,
which persists at every later step.

Consequently two fixed labels $`p,r\asymp_*L`$ of gcd $`g\lesssim1`$
give the $`\gtrsim K`$ paired edges required in (20) there and the
$`\lesssim K`$ new bins at scale $`1/X`$. By the lifting construction
there are $`\asymp_* K`$ new rows $`u`$ at spacing $`\gtrsim 1/(LX)`$,
each with $`\gtrsim L`$ labels leading to these bins.
In particular $`t=(r/g)u+i/g`$ modulo one for a fixed integer $`i`$,
and each old row $`t`$ supplies only subpower many of these $`u`$.
As in (21) there, $`\|du\|\le Z/(LX)`$ implies $`\|gd t\|\lesssim Z/X`$,
so the occupancy bound (1) carries over with a smaller $`c`$.
Only spacing, occupancy and the stated use of (18) and (19) are
needed for this step, without any bound on the ratio $`h/L`$.

Repeat a sufficiently large fixed number of times that, in powers
of the resulting $`N`$, $`[L]<1/4`$ and $`[h]<1/2`$. Each step incurred at
most subpower losses and a fixed decrease of the positive savings
exponent, which can for instance be halved before rebasing.
Now apply [the even path comparison](../relative-heights/inputs.md#2-available-range)
to the resulting graph with $`\alpha=1/4`$.
All three numbers (3) are then negative at the length chosen in
that comparison. This is impossible.
