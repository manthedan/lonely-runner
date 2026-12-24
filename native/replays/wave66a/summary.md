# Wave 66A · Short grids force positive clearance measure

**THM_W66A_GRID_COMPLEXITY** is audited. Let $`N=|V|+1`$ and fix $`0<\varepsilon<1`$.
For all sufficiently large $`N`$, every positive integer speed set with $`L(V)\le1/N`$ needs at least

```math
\frac{\varepsilon N}{2(C+2)\log N}
```

dilates of $`\{1,\ldots,\lfloor(1-\varepsilon)N\rfloor\}`$ to cover it.
Here $`C\ge1`$ is an integer exponent from **THM_POLYNOMIAL_HEIGHT_MAJORITY** at tolerance $`1/2`$.
Below this grid count, the measure of times with clearance strictly above $`1/N`$ is at least
$`\varepsilon(1-\varepsilon)/(1600N^C\log N)`$. Each exceptional singleton costs at most one grid.

**THM_W66A_PRIME_WINDOW** supplies the finite estimate. Given more than $`51N/100`$ speeds in $`g[W]`$, take $`A=1/(N^2W)`$.
Each prime $`200\le p<N`$ missing from the reduced numerators of $`v/g`$ up to $`100/A`$ supplies at least $`(p-1)A/200`$ good measure on disjoint samples.
The core has no nonzero hits even at $`p=N-1`$. A numerator above the cutoff costs less than $`1/(100N)`$ in the zero term.
If a grid supplies a witness with index below $`p`$, the reduced numerator of its step divided by $`g`$ divides that witness numerator and contains $`p`$.
This limits each contributing grid to $`C+2`$ interval primes eventually, even for primorial steps.

**Scope and assurance.** The general LRC remains open. No bridge remains for this grid bound.
The majority theorem supplies no numerical exponent or effective threshold here. The prime count uses the classical prime number theorem.
Both new cards are AUDITED.
The standalone verifier checks finite arithmetic and adversarial families. It does not verify the asymptotic inputs.
