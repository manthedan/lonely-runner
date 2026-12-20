# Consequences for selected rows

[Results](README.md) · [Proof of absolute continuity](exchange.md)

## 1. The local tests

We prove Corollary 2. For each prime $`p`$ let $`B_p`$ be the event that the two inclusions and the index condition in the definition of a return hold. This event belongs to $`\mathscr I_0`$. Indeed, test at each finite place $`\ell`$ the corresponding conditions on $`K_\ell(X)`$ and $`K_\ell(D_pX)`$. At $`\ell\ne p`$ one needs equality, and at $`\ell=p`$ the two inclusions with the indicated index. These tests suffice by taking local closures and the Chinese remainder theorem.

For fixed $`\ell`$ both modules scale by $`q/d`$ under (1) outside the preserved finite list $`J_\ell`$ of [users of that place](../phase-returns/probes.md#1-location-tests). Indeed restricting to a residue away from that list leaves the local marginal unchanged up to scale and translation, hence scales the intrinsic module exactly. Use the same argument at $`D_p X`$ since its change is by the same scalar with integral translations before and after. This proves the claim about $`B_p`$ by a countable intersection. The test of

```math
v_p/p\in K_p^*(D_p X)
```

is a generator by local continuity and the same scaling rule at $`p`$. On $`B_p`$ this is exactly the additional condition on an integral row for a return. Define $`T_p(z,v)`$ to be its indicator multiplied by $`1_{B_p}`$.

For $`\nu`$-almost every datum

```math
\sum_{p:B_p\ {\mathrm{fails}}}1/p<\infty. \tag{8}
```

To see this first work in ordinary component law. Over $`Y<p\le\exp(e^H)`$ of [the array estimate](../phase-sequences/profiles.md#1-two-arrays), the reciprocal sum of failures tends to zero in probability. Indeed primes omitted from the array have total reciprocal weight $`o(1)`$. With probability tending to one the entire upward array is valid. On it the one-label index at $`p`$ equals $`p`$ except on a set of vanishing reciprocal weight in probability by (13) there. On each successful edge, the scaled module is enlarged by index $`p`$ at that place only, giving $`B_p`$.

This proves (8) since the estimate applies to arbitrary $`m\to\infty`$ and $`H`$ tending to infinity with $`m=o(H)`$, where $`Y=\exp(e^m)`$. If the infinite sum diverged on positive measure, for each lower cutoff a sufficiently large $`H\ge m^2`$ would give a sum larger than one on a fixed positive measure. Transfer to $`\nu`$ by [absolute continuity of the component marginal](../phase-fibers/exchange.md#1-the-array-and-the-full-product).

## 2. The reference law

At a fixed datum as in (8), under the finite row probabilities of $`\mathsf V_z`$, the $`T_p`$ are independent of one another. On $`B_p`$ the module $`p K_p^*(D_p X)`$ has index $`p`$ in $`K_p^*(X)`$, giving probability $`1/p`$. Else the indicator is zero. Thus their law is the ordinary independent law of rates $`1/p`$ conditioned on zero at the omitted places, an event of positive probability by (8).

Also $`s v_\infty u`$ is $`\mathscr I`$-measurable, using the unchanged drift under (1) and bounded continuous functions of that scalar. Its law for real row volume gives zero mass to Lebesgue null sets, since $`s\ne0`$ almost everywhere and $`u\ne0`$. This scalar and the finite tests use separate coordinates. Thus any null set in the asserted product reference measure gives a null event under $`\mathsf V`$ in $`\mathscr I`$ by taking sections. By Theorem 1 it holds on no positive-measure selection of integral rows. This proves the joint absolute continuity.

The agreement set $`\{p:p\mid a\}`$ is $`\mathscr I_0`$-measurable since at each fixed prime this test is preserved off that prime. Its reciprocal sum is almost surely finite by Haar domination of the displacement on every bounded window. Independent returns of rates $`1/p`$ therefore meet it finitely often. Apply the corollary and use countability in measurable rational bases to obtain the simultaneous assertion for all rows.

## 3. Real vectors carried by the pair

**Corollary 3.** Take any fixed number $`k`$ of measurable vectors $`V_i(z)\in U_\mathbb R`$ carried under (1) to $`(q/d)V_i(z)`$, allowing auxiliary randomness as in §1 of the [setup](README.md#1-setup). On their event of linear independence, the joint conclusion of Corollary 2 holds with the $`k`$ real observations

```math
(w V_i)_{i=1}^k
```

in place of $`s\,wu`$ and $`k`$-dimensional Lebesgue measure. One can use any measurable nonzero rational row here, using that same row for the evaluations and clearing its denominator for the return sequence.

Indeed bounded continuous functions of these evaluations on real rows satisfy (2). For independent vectors the linear map of row spaces onto $`\mathbb R^k`$ is surjective, so the proof in §2 applies. For rational rows first use an integral multiple on each event where a given positive integer clears the denominator, then undo that fixed scaling of the evaluations and exhaust the integers.

For instance sample two phases conditionally independently from the normalized singular part. On the event that they lie in the same [phase class](../phase-fibers/lifts.md#1-unique-representatives), their uniquely lifted difference has a real coordinate $`V`$ carried exactly to $`(q/d)V`$. This event is preserved and has positive conditional probability wherever the singular part is present. Thus on $`V\ne0`$, almost surely every nonzero rational row evaluates $`V`$ to an irrational number. On $`V\notin\mathbb R u`$ the joint law of $`wV,s\,wu`$ is absolutely continuous for every selected nonzero rational row. These statements do not assume that the phase is atomic or settle whether a singular interaction occurs.
