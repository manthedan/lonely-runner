# Exchanging two primes

[Statements](README.md) · [Frames](frames.md) · [Sampling](comparison.md)

## 1. The rule in one factor

Write $`\Lambda(H)`$ for the normalized lattice of [Observations §3](observations.md#3-missing-a-fixed-box). For a vector in this lattice its finite coordinates refer to the corresponding linear row of $`\Gamma`$ before real normalization. At a prime $`l`$ take the two subspaces of $`\Lambda(H)/l\Lambda(H)`$

```math
\mathcal H_l=\{s_l=0\bmod l\},\qquad
\mathcal L_l=\{h_l=0\bmod l\}.
```

Call the first a hyperplane and the second a line, to retain the roles in [Aligned Pairs](../aligned-pairs/distinct.md#3-conditional-and-empirical-fractions). Here both have dimension one. In each retained factor and in any ordinary basis chosen measurably from the ordinary lattice, they are a uniform ordered pair of different lines. These pairs are independent across primes and retained factors given the ordinary lattices of the representatives and invariant data, by [Frames §3](frames.md#3-independent-frames).

Take all primes below outside the fixed finite exceptions for the observations under consideration. For different primes $`p,q`$ set $`t=q/p`$. Subtract a finite residue supported at $`p`$ alone, multiply positions and width by $`t`$, then add a finite residue supported at $`q`$ alone. Use integral lifts at both places. The linear parts of the two translations are integral shears congruent to the identity modulo the corresponding prime. In particular they do not change integrality or either of the two directions. Write $`L_p`$ for the preimage of $`\mathcal H_p`$ in $`\Lambda(H)`$. Then the new normalized lattice is exactly

```math
\Lambda'(tH)=\sqrt t\,
\{w/q:w\in L_p,\quad w\bmod q\in\mathcal L_q\}. \tag{5}
```

Indeed at $`p`$ the first finite entry must be divisible by $`p`$. At $`q`$ it can acquire a denominator $`q`$ in the original row, while the second entry must stay integral. Thus multiplication of the original row by $`q`$ clears all denominators and gives exactly the two stated conditions. In real coordinates $`\operatorname{diag}(t,1) A_{tH}=\sqrt t A_H`$.

Every $`v\in L_p`$ survives as $`\sqrt t\,v`$ and lands in the preimage of the **new** hyperplane at $`q`$ by the first-coordinate multiplication. For any third prime $`l`$ the rational lines, identified by (5), retain their hyperplane membership for primitive generators. Indeed in rational row coordinates the two integral modules at $`l`$ are identical and the new first coordinate is multiplied by a local unit. Thus on any transported rational line the change from one primitive generator to the other uses only a local unit at $`l`$.

## 2. Pair measures and agreements

Work on the entire sample including the observations, conditioned on a positive affine-invariant event and a fixed partition as in [Frames](frames.md#2-when-two-lattices-can-be-linked). Include $`dH/H`$ on widths. At a root of finite label in $`K`$ subtract its residue at $`p`$ in §1, then choose the added residue uniformly at $`q`$. For fixed residues the exchange is a measure-preserving bijection between those restrictions, carrying the **whole** source residue in the ordinary cell $`\mathbb R\times K`$ to the target residue there. In fact multiplication by $`t`$ takes $`pK`$ to $`qK`$. Hence summing source residues and averaging target residues gives a multiplier $`p/q`$ on target roots. The same holds for ordered pairs in the same source residue. All membership marks travel unchanged.

Let $`\nu`$ count distinct ordered pairs of $`Z`$ in this cell with the sample and width. In boxes of bounded times and bounded $`|\log H|`$, the finite displacement $`a`$ has bounded density on $`K`$ by conditional product pairs. For primes

```math
\mathcal P_N=[N,\exp((\log N)^2)]\cap\{\text{primes}\},\qquad
A_N=\sum_{l\in\mathcal P_N}1/l
```

and a rational line index $`v`$ in a retained lattice, write $`H_l(v)`$ for the membership indicator of its primitive generator in $`\mathcal H_l`$. Enumerate by factor and length, resolving ties measurably. Write

```math
G_N(v)=\frac1{A_N}\sum_{l\in\mathcal P_N}H_l(v),\qquad
D_N(v)=\frac1{A_N}\sum_{\substack{l\in\mathcal P_N\\a\in lK}}H_l(v).
```

On a common subsequence, in every bounded box,

```math
D_N(v)\rightharpoonup\rho_v\text{ in }L^2(\nu),\qquad
\rho_v\in\{0,1\},\quad\sum_v\rho_v\le1,\qquad
\rho_v(G_N(v)-D_N(v))\to0\text{ in measure}. \tag{6}
```

Here is the application of [Alignment §§2–3](../aligned-neighbors/alignment.md#2-a-weak-limit). All directions are defined, and the set of primes whose exchange might affect $`H_l(v)`$ under transport consists of $`l`$ alone. The normalized count with $`H_l`$ replaced by one in $`D_N`$ tends to one in $`L^2(\nu)`$ by bounded density and prime independence under Haar. Take simultaneous weak limits by countable exhaustion. The limits sum to at most one since in any fixed finite segment of the enumeration at most one line qualifies for all sufficiently large primes almost surely. Within a lattice use nonzero integer determinants, and across lattices use summability of the simultaneous probabilities $`1/(l+1)^2`$ under the frame law. This sample assertion transfers to the pair measures by absolute continuity. Also $`G_N(v)\to1`$ in measure by independent directions. By §1 the weak limits agree exactly on transported lines for every fixed exchange, splitting by source and target indices and using the bijections of pair measures.

On $`\rho_v\ge c>0`$ consider exchanges weighted by $`1_{\{a\in pK\}}/A_N`$ for $`p\in\mathcal P_N`$, averaging $`q`$ over primes in $`(p,2p]`$. Both marginals on fixed boxes are bounded by constant multiples of the pair measure on enlarged boxes up to vanishing mass. This is the calculation at [Alignment (8)](../aligned-neighbors/alignment.md#3-positive-agreement-forces-full-agreement), using the multiplier $`p/q`$ and the bounded displacement densities. If $`H_p(v)=0`$, (5) multiplies primitive length by $`p\sqrt t`$ unless the old generator reduces into $`\mathcal L_q`$. For each indexed line the fraction of such exceptional primes $`q`$ tends to zero almost surely by the independent uniform lines, as in the cited calculation. On the other hand the maximum target length among indices of limit at least $`c`$ is tight by the marginal estimate and summability of the limits. The source length is bounded away from zero in probability. Thus the exchanges with $`H_p(v)=0`$ cost vanishing mass. Their limiting cost is the integral of $`1-\rho_v`$ over $`\rho_v\ge c`$. This proves the binary assertion. On $`\rho_v=1`$ the difference between the full normalized agreement count and $`D_N(v)`$ is nonnegative with vanishing integral, giving the last assertion of (6).
