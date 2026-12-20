# A bound on repeated character frequencies

[Result](README.md) · [The digit](place.md) · [Concentration](concentration.md)

Use [the sampling and notation in (2)–(5)](place.md#2-the-digit-at-a-pair). In particular the pair measure before weighting is $`\nu`$. The component law before counting pairs and after fixing the index and thresholds will be called the ordinary law. We count coincidences among the different possible choices of $`q`$ for the same $`z,i,p`$.

## 1. A component test at the sampled scale

Use the lattice $`\Gamma`$, dual $`\Gamma^*`$, norm $`\|\cdot\|_*`$ and intrinsic number $`a_B>0`$ from [the small pairing estimate](../prime-layers/short.md#1-phase-and-lattice). For $`B\ge1`$ and $`a_*>0`$ fixed, mark at each component $`\omega`$ those primes $`r_1\in[P,2P)`$ for which the component after dilation by $`r_1`$ has $`a_B\ge a_*`$ and a nonzero dual row $`d`$ satisfying

```math
\|d\|_*\le B,\qquad |du|\le B/P. \tag{6}
```

Evaluate all three tests in the dilated component. Denote the number marked by $`N_i(\omega)`$. The expected count under the ordinary law is

```math
\mathbb E N_i\ll_{B,a_*} m_i/P\ll_{B,a_*}1/i \tag{7}
```

by invariance and [the small pairing bound](../prime-layers/short.md#2-a-count-in-a-time-interval).

**Claim.** The counts $`N_i(\omega')`$ at the target of (3) are tight for the weighted measures (2). That is, their weighted upper tails tend uniformly to zero in the limit as the threshold grows.

Indeed truncate the component density of $`\nu`$ on $`|s'|\le2R`$ relative to the ordinary law at any large constant $`D`$, discarding the components above that threshold. The cost in the limit is arbitrarily small by [target marginal control](../prime-layers/change.md#1-pair-measure), since the unweighted measure is finite and absolutely continuous in this marginal. At fixed $`i`$ the weighted target measure is bounded by

```math
\frac{4P}{m_i}\sum_{q\in[P,2P)}1_{\{a'\in qK\}}\,d\nu(z') \tag{8}
```

on that window, with a sum over primes. This follows from the fixed-prime calculation there. The sum has second moment $`O_R(1/i)`$ under $`\nu`$, by the upper bound by product pairs and independence of distinct prime divisibilities under Haar on $`K`$. Where the density is bounded by $`D`$, the $`\nu`$-mass with $`N_i(\omega')>L`$ is $`O_{B,a_*}(D/(iL))`$ by (7). Thus by Cauchy–Schwarz the weighted mass after truncation is

```math
\ll_{R,B,a_*} \frac{P}{m_i}\frac{\sqrt D}{i\sqrt L}
  \ll_{R,B,a_*}\sqrt{D/L}.
```

Averaging in $`i`$ and then taking $`L`$ large proves the claim. This estimate lets us keep a bounded number of coincidences despite choosing the scale with the aid of the observed pair.

## 2. Multiplicity

Use an integral basis of $`\Gamma`$ to take the representative $`x=(x_\infty,x_f)`$ of a phase in the half-open unit box times $`K_f`$. Fix an integer $`m\ge1`$ and $`B\ge1`$. At each target consider the nonzero rational rows $`d_q`$ such that

```math
m d_q\in(\Gamma'_q)^*,\qquad \|m d_q\|_{*,q}'\le B, \tag{9}
```

with subscript $`q`$ referring to the target. A character of row $`d_q`$ pulls back by [phase transport](../prime-layers/phase.md#1-conditioning-and-transport) to a constant of modulus one times the character with row

```math
d=(q/p)d_q.
```

Under (5) this row has $`\|m d\|_*\le2B`$. The finite character of $`m d`$ on $`K_f`$ is trivial away from $`l`$ since $`qK_\ell\subseteq pK_\ell'`$ for $`\ell\ne l`$. It kills $`pK_{l,0}`$ at $`l`$. Since $`l>m`$ for large $`J`$, the finite character of $`d`$ therefore has the form

```math
\psi(x_f)e\big(k\gamma_p(x_l)/l\big),\qquad
e(t)=\exp(2\pi i t), \tag{10}
```

where $`k\in\mathbb F_l`$ and $`\psi`$ is trivial on $`mK_f`$. There are $`m^r`$ possibilities for $`\psi`$. We absorb the sign of the finite character in $`k,\psi`$.

**Lemma 3.** For any $`\epsilon>0`$ we may restrict the weighted data to a measurable set losing limiting mass at most $`\epsilon`$ with the following properties.

* Equation (5) holds. In source integral basis coordinates the real rows of all pullbacks in (9) are in a fixed bounded box.
* For fixed $`z,i,p`$ and any choice of a residue $`b_q\bmod q`$ at each $`q\ne p`$ of that block, each $`k`$ in (10) occurs for at most a bounded number of retained primes $`q`$. This counts a prime if even one row in (9) gives that $`k`$. The bound may depend on $`\epsilon,B,m,R`$ and the fixed process and thresholds.

**Proof.** Impose the good events used in Lemma 2 including the simultaneous larger window assertions at both ends. For the source bound the coordinates of all rows of norm at most $`2B`$, possible at arbitrarily small cost by finite dimensionality and source marginal control. Require the following further conditions at the target.

1. We have $`a_B\ge 2a_*`$ with $`a_*`$ sufficiently small, and the hidden coordinates above $`M`$ are in a single coset of the product of their modules with probability $`1-o(1)`$. This uses $`a_B>0`$, [tail approximation](../prime-layers/choices.md#2-large-primes-appearing-together) and target marginal control. The tolerance can be taken deterministic and tending to zero sufficiently slowly.
2. We have $`N_i(\omega')\le L`$ with $`L`$ sufficiently large by §1.
3. The sampled $`q`$ has at most $`L`$ other primes $`v`$ in the block with $`q,v\in J_\ell`$ for some $`\ell\le4P`$. In fact the sum of these counts over $`q`$ is at most $`r^2\pi(4P)\ll_r m_i`$ with $`\pi`$ the prime-counting function. Use the bound by product pairs given the invariant lists at fixed $`p,q`$ as in [the pair law](../prime-layers/change.md#1-pair-measure), then average the uniform choices and enlarge $`L`$ if necessary.

These conditions together have the stated cost by fixing the bounds in order.

We first bound the multiplicity of a nonzero row $`d`$ itself. Fix a retained prime $`q`$ giving this row. Suppose another retained prime $`v`$ gives the same row, so

```math
d_q/v=d_v/q.
```

Exclude from this comparison the at most $`L`$ other primes in condition 3. The processes at the two targets are $`D_q X_0+b_q`$ and $`D_v X_0+b_v`$. Thus the second comes from the first by a change as in (3) with input prime $`q`$, new prime $`v`$ and prescribed residues $`b_q,b_v`$. In particular the two larger windows, dilating the first by $`v`$ and the second by $`q`$, agree up to finite translation in $`K`$.

The comparison [(11)–(12) for the intermediate component](../prime-layers/change.md#2-the-intermediate-component) now holds deterministically for these two targets. Indeed $`v`$ avoids the discarded lists by its own retention, the larger window assertion holds for **every** such $`v`$ at the first target and $`q`$ does not use the exceptional place since we excluded the shared lists. The real body in the larger window is $`v`$ times that at the first target. Its finite modules are $`v`$ times those at the first except at the exceptional place, where the module is $`q`$ times that at the second. The lower bound on $`a_B`$ in that window is $`2a_*-o(1)`$. To see the uniformity, ignore the finite places above $`M`$ in its defining overlap. The remaining average equals the corresponding average at the first target. Restoring the high places costs $`o(1)`$ by the simultaneous concentration in the larger windows away from the exceptional place, and by condition 1 at the second target for that place.

Consequently

```math
m d_q/v=m d_v/q
```

is a nonzero integral dual row of the larger window and satisfies (6) there by (9) and the real scaling. For large $`J`$ the prime $`v`$ is therefore marked at the first target. Condition 2 gives at most $`L`$ such choices, proving a bound $`1+2L`$ for the total multiplicity of $`d`$.

Finally, for given $`k,\psi`$ the finite character fixes $`d`$ modulo $`\Gamma^*`$. This follows from integrality on $`K_f`$ of the difference. Only boundedly many rows in one such coset belong to the fixed source box, since in the chosen basis the dual lattice is the integer lattice. Including the $`m^r`$ possible $`\psi`$ proves the lemma.
