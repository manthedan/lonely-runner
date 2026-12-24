# Wave 67C · Strict clearance from several valuation levels

For $`k\ge4`$, strict LRC holds if more than half the speeds have maximal 2-adic valuation. Exactly half suffices when $`k`$ is a power of two. Wave 66C gave the universal sufficient threshold $`(3k-1)/4`$ for the size of that level.

## Why the threshold changes

Mix all dyadic shells of reduced denominators $`2^{R+1},\ldots,2^{R+s}`$ by giving equal weight to the retained grid points. With $`B=2^s`$ and $`2^wB<k+1`$, the top $`w+1`$ valuation levels are automatically safe. Each remaining speed costs at most $`2B/((B-1)(k+1))`$ in failure probability. The same construction works for every prime with the corresponding powers.

For the top level alone and $`m\ge2`$ speeds below it, the result is $`L(V)>1/(2m+2)`$, or $`L(V)>1/(2m+1)`$ when $`m`$ is a power of two. At the sharp first-moment boundary a cover would have to hit every point exactly once. Comparing the first two shells rules this out. The family in Step 7 has $`k=2M-1`$ and only $`M/2`$ top speeds. Every old peak fails, yet protecting the top two levels gives a strict witness fraction of at least $`1/(M-2)`$.

## What the transport proves

For full tents of radius above $`1/4`$, the zero frequency block has an absolutely summable inverse. It lifts a finite balanced matrix to a signed, position-dependent lattice inequality. A centered rank-one correction to the uniform matrix realizes the exact gap per block. The grid count provides an independent lower bound on the gap in the regimes above.

Requiring nonnegative block totals gives an exact descending-prefix test. The table records one failing prefix length or a pass at coordinate parity alone. Adding the sum modulo four passes all seven, even with the gap divided equally among the odd blocks.

| Speeds | Threshold | Coarse prefix | Refined |
| --- | --- | --- | --- |
| `[5]` | 99/600 | 4 | Pass |
| `[6]` | 99/700 | 6 | Pass |
| 1,2,3,4,6,9 | 1/7 | 4 | Pass |
| 1,2,3,4,7,9 | 1/7 | 4 | Pass |
| 1,2,3,4,8,12 | 1/7 | Pass | Pass |
| 1,3,4,5,6,9 | 1/7 | 5 | Pass |
| 2,3,4,5,6,9 | 1/7 | Pass | Pass |

The fine coefficients may be signed. On the three Wave 66C convolution obstructions the constructed lifts must depend on position. For these finite cases the positive gaps are certified by exact integration. At their critical thresholds `[5]` and `[6]` have zero gap, as do the five specified failing half-shifts at 1/7.

## Scope and replay

`THM_W67C_BAND_TRANSPORT` and `BARRIER_W67C_ONE_BIT` are `AUDITED`. `OPEN_W67C_RESIDUAL_GAP` retains the missing general strict-slack argument. The full conjecture and the general Wave 66C bridge remain open.

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` here. The standalone replay checks the counting laws, 16,086 small endpoint sets, the two-level family, integral lower bounds, all seven exact block spectra and mixers, and a further order-two projection of each signed lift. The infinite inverse and the general counting arguments are proved in the blueprint.
