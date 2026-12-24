# Wave 68B · Two-level clearance and the limits of periodic transport

**Strict clearance.** For $`k\ge16`$, let $`N=k+1`$ and let $`B`$ be the power of two with $`2B<N\le4B`$. If the two highest adjacent dyadic levels together carry more than half the speeds, then $`L(V)>1/N`$ whenever $`k`$ is even or $`7N>16B`$. Either level alone may be below half. The argument compares hit counts over the same numerator classes on two different shells. An infinite family has exactly one expected hit on every protected shell, so mixing their means alone misses this result.

At $`N=2M`$ with $`M=2^S,\ S\ge3`$, strict clearance even holds when at most $`M`$ speeds lie deeper than $`S-3`$. At $`k=2M-1`$ this allows the protected band to contain only $`M-1`$ speeds. The sharp minimum number of outsiders needed to cover the first three shells immediately to the right is $`M+1`$. For the first shell at $`N=3^s,\ s\ge2`$ the corresponding minimum beyond depth $`s-2`$ is $`(N+1)/2`$. These are sharp statements about the specified samples. Continuous clearance can still hold after a sample cover.

**Strict transport.** The verifier omits the target Fourier sample throughout. An alternating sum of the other diagonal samples gives a lower bound at dyadic orders and an upper bound at orders congruent to two modulo four. A separate prefix test after erasing the target computes feasibility of uniform slack. The sample order for the gap bound is independent of the transport modulus.

| Speeds in Wave 67C order | Threshold | Lower bound order | Sum mod 4 | Sum mod 8 |
|---|---|---|---|---|
| 1–5 | 99/600 | 1024 | Pass | Cut 16 |
| 1–6 | 99/700 | 1024 | Pass | Cut 32 |
| 1,2,3,4,6,9 | 1/7 | 32 | Pass | Pass |
| 1,2,3,4,7,9 | 1/7 | 32 | Pass | Pass |
| 1,2,3,4,8,12 | 1/7 | 64 | Pass | Pass |
| 1,3,4,5,6,9 | 1/7 | 512 | Pass | Cut 24 |
| 2,3,4,5,6,9 | 1/7 | 32 | Pass | Pass |

Each pass gives block totals $`P_{ij}\ge1/(1024n)`$ and slack $`\Delta_h/n>0`$ in every odd block. Individual kernel coefficients may be signed. Every displayed cut persists for all sum moduli divisible by eight. The critical versions of the first two cases still admit positive mod-4 matrices with zero slack.

**General obstruction.** For $`(1,2,5,6,7,8)`$ at $`99/700`$ every dyadic sum refinement fails. For $`(3,4,7,11)`$ at $`1999/10000`$, even arbitrary finite refinements of coordinate parity require total negative block mass above $`1/20000`$. A 29-state proof branches on identifications of heavy frequencies. Both examples have positive gaps.

**Scope.** THM_W68B_SHELL_TRANSPORT and BARRIER_W68B_PARITY_REFINEMENT are AUDITED. OPEN_W68B_REMAINING retains the odd two-level range $`2B<N\le16B/7`$ and the general strict-gap question. The existence of a positive dyadic sample bound is equivalent to strict clearance. No uniform proof of positivity for all residual sets is claimed.

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` here. The standalone replay checks the finite calculations. The infinite arguments are in the numbered blueprint.
