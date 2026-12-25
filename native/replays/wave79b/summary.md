# Wave 79B · Two analytic engines for the one-list grid argument

The two proofs, direction lemma and principal barrier are **AUDITED**. The full grid input remains **DRAFT_MAIN_REPO**.

- **Rough planar sieve, Steps 1–34.** The bound is $`D^\eta(D+V/D)`$ for arbitrary rough prime powers and unrestricted ellipse shape. A shared prime leaves a unit chart on the residual projective line. Extending by zero preserves the last-lift sum and counts each refinement once. This yields a uniform shared-divisor error and the direction-concentration lemma.
- **Ordinary spectrum, Steps 35–76.** All powers use $`N`$. The gcd cut acts only on labels, with Cauchy over their divisors before completion. At fixed $`\rho_0`$, equal and unequal rational parts cost at most $`M^2 N^{-2\rho_0}`$ and $`M^2 N^{4j\rho_0-\epsilon_{\mathrm{pair}}}`$ up to subpowers. The argument sums the Poisson tails over exact rational difference fibers. A large assigned band forces a translated progression of length $`\lesssim N`$ containing $`\gtrsim N`$ labels.
- **Principal exception, Steps 77–78.** For prime $`q=M`$, $`N=q^3`$, the actual cut leaves principal density at least $`1/768`$ at length $`q`$. At small offsets the proof uses the resulting label concentration, with no length bound. Weighted prime multipliers are excluded.

The exact verifier checks finite algebra and the density regression. It does not certify the analytic estimates. The spectral proof rederives the ordinary estimates using the classical bounds specified in Steps 67–68.

**OPEN_W79B_GRID_ASSEMBLY** records the remaining audit of the downstream joins, including inverse hits, the branch-parity question at $`n=5`$, prime paths and properness. No existing card is promoted.
