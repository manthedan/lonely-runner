# Actual races above the window threshold

All symbols refer to [W1–5 and E1–2](blueprint.md). The cost here counts *speeds*. The earlier covering cost counts common divisors with reciprocal weights. The two costs have different purposes.

**C1. Unrestricted example.** Given any $`\epsilon>0`$, there are primitive lists with $`N-1`$ movers and intervals $`s=1/(8N)`$ where the exterior W clears strictly everywhere, every one of the m outsiders is nonsmall,

```math
m\le M(\log M)^{\gamma+\epsilon},\qquad
  \sup_{x\in I}p(x)\le \exp(-(\log M)^{c_\epsilon})
```

for some $`c_\epsilon>0`$ and all sufficiently large N in the sequence. The lift $`k=0`$ still clears the entire window. These examples refute a larger logarithmic power for the uniform fraction estimate and the $`1/\log(2+m)`$ scale there. They do not refute ordinary existence.

**C2. Geometry.** Take $`N=J^2`$ for integers J tending to infinity through multiples of four, and $`I=[1/J-1/(16N),1/J+1/(16N)]`$, so $`M=J/\sqrt8`$. For a positive integer R of at most fixed logarithmic growth use the directions

```math
1\le A,B\le R,\quad (A,B)=1,\qquad a=AJ+B,\quad j=A.
```

There are $`\asymp R^2`$, since noncoprime pairs cost at most $`R^2\sum_{d\ge2}1/d^2`$. Set $`X=4JR`$. Use the same family $`\mathcal B`$ of squarefree integers $`b\in[X,2X]`$ in every direction. All primes used exceed $`2R^2`$ and divide none of the a. This excludes at most $`O(R^2\log X)`$ specified primes beyond the cutoff. By [D1](multiples.md) this is allowed. Set $`Q=\operatorname{lcm}(\mathcal B)`$ and add $`Qa/b`$ for each direction and each b.

**C3.** The speeds are distinct since the fractions are reduced and the map $`(A,B)\mapsto AJ+B`$ is injective for $`R<J`$. Throughout I,

```math
|ax-A|\le R/J+(JR+R)/(16N)<2R/J<b/N<1/2.
```

The contact is strictly bad exactly when $`b\mid ak+A`$. In particular $`k=0`$ misses all. At each prime dividing Q the residue for that direction is unique, and any two directions use distinct residues, since the nonzero cross determinant $`AB'-A'B`$ has magnitude at most $`R^2`$. No assumption of independent directions is warranted.

**C4. Negative dependence.** Let f be the hit probability for one direction, equal to the density of multiples of $`\mathcal B`$. At a prime, the target indicators of different directions are mutually exclusive. Across primes assignments are independent. Conditional on the vector of indicators for one direction, the probability of avoiding all earlier directions is increasing in that vector. Indeed each 1 removes every other possible target at that prime, while each 0 uses the uniform law on the remaining residues, independently. The event of a hit in the new direction is increasing in that same vector of independent bits. Two increasing functions on independent bits have nonnegative covariance, by conditioning and induction from one bit. The probability of avoiding all directions is at most $`(1-f)^{\#\text{directions}}`$, by multiplying the conditional probabilities. The argument also works when an earlier avoidance has zero probability.

**C5.** Take $`R=\lfloor(\log J)^{h+\delta}\rfloor`$ with $`0<3\delta<\epsilon`$. Apply D1 with the t of E1 at $`\rho=J(t)`$, where $`J(\cdot)`$ denotes the rate function, distinct from the integer J. Then

```math
f\ge(\log J)^{-2h+o(1)},\qquad
m\ll J(\log J)^{3h+3\delta-J(t)}=J(\log J)^{\gamma+3\delta}.
```

C4 gives C1, for instance with $`c_\epsilon=\delta`$. The exponent h is in the interior of the tradeoff because $`0<t<u<1`$.

**C6. Completing the race.** Let W consist of the first $`N-1-m`$ positive integers w with residue in $`[J/4,3J/4]`$ modulo J. These w lie below $`2N`$, and two consecutive ones occur. Their distances to integers at every x in I are at least $`1/4-2N/(16N)=1/8`$. The scaled speeds $`QW`$ therefore clear throughout I. No extra speed is divisible by Q. Every prime of Q is absent from at least one extra speed by squarefreeness of Q and the condition on a. The full list has gcd one. This completes C1 with ordinary safety guaranteed independently.

**C7. Fixed-r threshold.** For each fixed integer $`r\ge1`$, let $`R_0=(\log J/(\log\log J)^{r-1})^{1/2}`$. For any fixed $`z>0`$ take $`R=\lfloor zR_0\rfloor`$. Use C2–4 and C6 with all b formed by a product d of $`r-1`$ different allowed primes between $`(\log J)^{10}`$ and $`X^{1/(2r)}`$, times an allowed prime in $`[X/d,2X/d]`$. Take $`d=1`$ for $`r=1`$. Allowed primes divide none of the a and exceed $`2R^2`$. The excluded primes in the first range cost $`o(1)`$ in reciprocal sum, with negligible count in the second range. By E2 the family size is

```math
\asymp_r X(\log\log X)^{r-1}/\log X.
```

Indeed the reciprocal sum of d is of order $`(\log\log X)^{r-1}`$, by expansion, discarding repeated primes whose squared reciprocals have bounded sum. The largest prime in b identifies d.

**C8.** With Y the hit count in one direction, $`\mathbb EY\asymp_r R_0^{-2}`$. Conditional on a specified b hitting, the expected count including itself is

```math
\sum_{b'}(b,b')/b'\le
  \sum_{d\mid b}\sum_{X\le b'\le2X,\ d\mid b'}d/b'\ll 2^r.
```

Cauchy gives $`f\gg_r R_0^{-2}`$. Hence $`m\asymp_r z^3 JR_0`$ and $`\sup_I p(x)\le\exp(-c_r z^2)`$ for some $`c_r>0`$. Thus even a fixed positive multiple of the W3 second budget, however small, permits nonvanishing loss. With $`z\to\infty`$ arbitrarily slowly up to $`\log\log J`$ the same counts give vanishing survival. With $`z=\log\log J`$ even the $`1/\log(2+m)`$ scale fails. At a fixed z this construction only addresses (1), which predicts survival tending to one.

**C9. Lower scale of the guaranteed surviving fraction.** The $`1/\log(2+m)`$ guarantee itself is of best possible order inside the budgets. For large odd primes up to y together with all smaller odd primes, take one row $`a=2,b=p`$ per prime. Put $`Q=\prod_{3\le p\le y}p`$, $`N=\lceil y^6\rceil`$, $`s=1/(8N)`$, with I centered at $`1/2`$. Use W the first $`N-1-m`$ odd integers. Every w is at most $`2N`$, so $`\|wx\|\ge3/8`$ on I. All rows are small and active, and the conditional surviving fraction everywhere is $`\prod_{3\le p\le y}(1-1/p)\asymp1/\log(2+m)`$ by E2. The list is primitive and has the correct count. This proves sharpness of the window guarantee only.

**C10. Why the atom matters.** None of these conclusions rules out losing a prescribed point already with two rows. For example take $`Q=2`$, $`W=[1,N-3]`$, $`x=1/(N-1)`$ for odd N. W clears this x strictly. The odd speeds 1 and $`N-2`$ each block a different lift strictly, since $`x/2<1/N`$ and $`(N-2)(1+x)/2`$ has distance $`1/[2(N-1)]`$ to an integer for odd N. This is an $`N-1`$ mover primitive race. Yet time $`1/N`$ clears the full list weakly because no speed is divisible by the odd integer N. Compare the exact prescribed-base criterion in Wave 77C.
