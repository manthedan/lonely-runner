# At the transition both prices contribute

Candidate synthesis. The finite estimate [L1–5](blueprint.md) is independent of the optimizers. For the two numerical conclusions we use [A1–7](../beyond/blueprint.md), [D1–8](../consecutive/blueprint.md), and the arithmetic calculation in [J3–10](../scattered/optimum.md), independently reviewed in [Pricecheck §§11–17](../../r3/pricecheck/blueprint.md). No input from the exceptional-budget extensions K and V.

## T1. Two families

Let $`H_g=\{N-gi:1\le i\le m\},\ g=1,2`$, with N even for $`g=2`$. Let $`m\to\infty,\ m=o(N)`$. Use the definition of $`\pi_k`$ from L1, including exactly k insertions outside the scaled integer grid, with $`k=o(m)`$. Put

```math
b=\log 2-1/2,\qquad
\rho_1=4b/\pi^2,\qquad
\rho_2=8b(1-\sigma)/\pi^2,
```

where $`\sigma`$ is the saving in A2. Then with **no growth hypothesis** on k beyond the one above, uniformly over prescribed Q allowing the insertion count,

```math
\pi_k=\rho_g\,m^2/N^2+M_k+o(m^2/N^2). \tag{12}
```

The possibly much larger term $`M_k`$ in (12) is the **finite** price in L1. Its evaluation retains all exceptional totients. Formula (12) is an immediate consequence of L1 and the two integral results.

Moreover for a list to be within $`o(m^2/N^2)`$ of this optimum, it is necessary and sufficient that the predicted integral choices be present at all but $`o(m)`$ sites, and that the sum of the individual $`C_q`$'s of the exceptions be $`M_k+o(m^2/N^2)`$. Indeed L5 turns a near minimizer into an integral near minimizer by removing at most $`2k`$ rows. Apply the integral stability theorem, then A7 or its D8 version on the original list to obtain the equivalence. This is an absolute error condition even when $`M_k`$ dominates.

## T2. The crossover with an explicit constant

Assume also $`H_*=\log\log\log N=o(k)`$. Put $`R=\log(N/k)`$, $`B=k^2R/N^2`$, and $`C=\prod_{p}(1+1/(p(p-1)))`$. For the free-step classes listed below,

```math
\inf_Q\pi_k = \rho_g m^2/N^2+(K_g+o(1))B+o(m^2/N^2).
```

| depths | allowed Q | $`C K_g`$ | required prime product |
|---|---|---:|---:|
| consecutive | any | $`3024966/5245085`$ | 210 |
| consecutive | odd | $`41127/60500`$ | 105 |
| even | any or odd | $`3\cdot41127/(2\cdot60500)`$ | 105 |

For prescribed Q in the stated class, $`M_k=(K_g+o(1))B`$ iff Q is eventually divisible by the last column. In particular when $`m/(k\sqrt R)\to\lambda\in(0,\infty)`$, the limiting ratio to B is $`\rho_g\lambda^2+K_g`$ and the same prime condition is necessary and sufficient. When $`B=o(m^2/N^2)`$, necessity for the **total** leading price is not asserted. In the special family with even gaps, the prime 2 is useless for $`M_k`$ since every hole is even.

## T3. Locate the k selected sites

Here we detail why J's limiting calculation still applies with the specified sites and without its old condition $`m=o(k\sqrt R)`$. Work directly on $`M_k`$. It is $`O(B)`$ even with no eligible primes, by taking $`1\le i\le k`$ and the elementary harmonic sum. Uniformly for these terminal regions

```math
w_q\gg\frac{d}{N^2}\,\frac{\varphi(q)}q\log(eN/d),\quad d=N-q.
```

Indeed use the unit count with error $`O(\tau(q))`$ from $`\max(d,N^{1/3})`$ to N and partial summation, as in U7. The resulting log factor is comparable to the displayed one since $`d=o(N)`$. The classical bounds $`\tau(q)=N^{o(1)}`$ and $`\varphi(q)/q\gg1/\log\log N`$ make the errors negligible.

For any k sites and any assignment, $`A_q(j)\ge 2^{-j}`$. Apply [U8](../scattered/blueprint.md) to their logarithmic totient losses with location coefficient $`1/4`$. Since $`\sum j\le k`$, the geometric mean argument U9 gives

```math
\sum w_q A_q(j_q)/B\gg
\exp\big(-H_*/k+(4k)^{-1}\sum\log_+(d/k)\big).
```

The constants absorb the bounded cost for the k smallest depths. Thus any minimizing sequence loses at most $`O(k/\log T)`$ sites outside $`i\le Tk`$. This argument uses no approximation to the full price. It is valid even if $`m^2/N^2`$ exceeds B.

## T4. The local arithmetic distribution and two prices

For fixed T the candidate interval $`i\le Tk`$ is entirely available for large parameters. With $`x=i/k`$, [J4](../scattered/optimum.md) gives the normalized objective on any selected sites in this interval as

```math
\frac2k\sum x\,Y_i A_{q_i}(j_i)+o_T(1),
  \qquad Y_i=g\,\varphi(q_i)/q_i.
```

The uniform summed error follows exactly as in J4, since replacing $`i`$ by $`gi`$ changes its logarithm by $`O(1)`$. For $`g=1`$, J5's independent-prime limit applies. For $`g=2`$ the factor 2 cancels from $`Y_i`$, and the odd-prime divisibility data are those of $`N/2-i`$. Thus J5 applies to just the odd primes with the same tail bound. In the average weighted by $`1/Y`$ the normalization changes from C to $`2C/3`$, while the distribution of eligibility at each odd prime is unchanged.

Use J6's inequality for selecting one position and j rows, dropping the $`O(k/\log T)`$ sites only in the lower bound. The price $`\nu`$ and the two expected integrals $`\bar r=\bar b`$ are those of J8, using the odd case for $`g=2`$. The weight normalizer $`C'`$ is C or $`2C/3`$ as above. Thus $`a=1/(C'\bar r)`$, $`K_g=(1-\nu)/(C'\bar r)`$, with the same strict gap if a required prime is missing. For the upper bound use J10's choices on the compact, then let T grow slowly, always $`Tk\le m`$. Row counts need only sum to at most k in $`M_k`$. Any unused row can be filled in L3. This proves T2. At the explicit transition the previous additive $`O(m^2/N^2)`$ estimate alone would be insufficient.
