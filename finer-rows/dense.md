# High degree and repeated residues

[Initial ranges](ranges.md) · [Finer rows](lift.md)

We treat $`t<.10`$ in (5), so $`\zeta=\beta-2t>0`$. Use the [high degree construction in Active Lifts §1](../active-lifts/dense.md#1-paired-edges-at-full-count). Start with the entire selected family before any coarse-bin restriction, denoting a first label by $`r`$ and its bin by $`y`$, and the other by $`q`$ with bin $`b`$. We recall the count, using the same convention as there on uniform subpower factors.

## 1. Systems of paired rows

Combine two pairs at the same $`y,q`$ with different first labels $`r_1,r_2`$. This gives $`\gtrsim R P^3`$ tuples by Cauchy–Schwarz on $`y,q`$, since at fixed $`y,q,r`$ the multiplicity is $`\lesssim P^t`$. In one system $`r_1,r_2`$, use [the lift of the two rows](../active-lifts/systems.md#1-the-vertices). Each tuple is an edge with prime label $`q`$ and integer branch $`I`$ satisfying

```math
q u-v=I+O(P^{o(1)}/X).
```

The local counts at resolutions $`T,X`$ are subpower on the left and right respectively. At a given label the edge multiplicity is subpower at the left and $`\lesssim P^t`$ at the right, where specifying a branch as well gives subpower multiplicity. These facts use only coprimality, spacing and the original multiplicity bound, as in the cited calculation. The upper bound on left vertices in any system is $`\lesssim K`$, by $`R P^{2t}\asymp_*K`$. The total right count over all systems is $`\lesssim R P^{2+\zeta}`$ by [the coarse-bin square estimate](../active-lifts/dense.md#1-paired-edges-at-full-count).

Thus after dyadic selection and pruning as there, we can retain systems supporting $`\gtrsim R P^3`$ tuples in aggregate. In each system there are $`\asymp_*P^s`$ left vertices, of degrees $`\asymp_*P^j`$, and the right degrees are $`\asymp_*P^\rho`$, with

```math
s\le k,\qquad j\ge1-2t,\qquad
\rho\ge1-\zeta>.70,\qquad J=j+\rho\ge 2-\beta. \tag{18}
```

We may work system by system, taking a sequence of systems with worst loss to ensure uniformity, exactly as in that construction.

Our goal is one rational assignment per left and right vertex, of height at most $`P^{12}`$, satisfying

```math
q u^\circ-v^\circ=I,\qquad
v^\circ\equiv-I\bmod q \tag{19}
```

on $`\gtrsim P^{s+j}`$ edges. That suffices by [High degree §§3–4](../active-lifts/dense.md#3-class-sizes-at-the-second-bins). Indeed prune low degrees again to maintain (18) on the remaining vertices. For that argument replace the lower exponent $`.749`$ for the projected class sizes by $`1-\beta_0>.70`$, and use $`P^{.70}`$ as the large class threshold. The count of large classes at one bin is now $`\lesssim P^{.30+t}`$ since $`1+t<1.40`$. The ambiguity cost is $`\lesssim R P^{.60+2t}P^2`$, negligible against $`R P^3`$. The remaining deletion uses $`3t<1`$, and the projected rational heights are well below $`P^{1000}`$. Thus the argument gives a contradiction to (3) for $`t>0`$ and to (1) at $`t=0`$.

## 2. Using one graph in both roles

Use [Candidates §§1–2](../active-lifts/candidates.md#1-the-records) with this graph in both roles. A leg from the middle vertex $`u`$ uses the edge $`q`$ with branch $`I`$ to $`v`$, then back to an endpoint $`u_*`$ via a prime $`p\ne q`$ and branch $`J_p`$ at that edge. Thus it satisfies (12) of [Graphs](graphs.md#3-one-system-of-two-primes). In [the finer construction](lift.md) the edges at $`u`$ and $`u_*`$ are called selected and unrestricted respectively, by analogy with (12). Here both come from the same selected graph. The number of legs at $`u`$ is $`\asymp_*P^J`$. The hypotheses hold by (18), with the degree identity of Candidates (13) automatic and

```math
g=2J-s\ge4-2\beta-k>\max(0,3+\beta-k).
```

Thus we have precisely the bounds (16) and the matching criterion (17) of [Counts §2](counts.md#2-mixed-four-step-paths), now in this system.

If one can take a candidate at each of $`\gtrsim P^s`$ middle vertices matching $`\gtrsim P^J`$ legs there, [Candidates §4](../active-lifts/candidates.md#4-corresponding-right-values) gives (19). In fact this step works for any single prescribed rational of height at most $`P^8`$ per such middle vertex, since the proof only uses the cross determinant bound on intersections and the divisors of the prescribed denominators. All right values produced have height below $`P^{12}`$.

We therefore have $`\gtrsim P^{s+2J}`$ retained paths each giving a candidate matching both its legs, by the other conclusion of [Candidates §2](../active-lifts/candidates.md#2-a-candidate-on-two-legs). Use just one such candidate per retained path.

## 3. The common residues

Keep $`\gtrsim P^s`$ vertices $`u`$ each supporting $`\gtrsim P^{2J}`$ retained paths. At each such vertex let $`D_x`$ be the number of legs matching a candidate $`x`$. By [the lattice bound in Candidates §3](../active-lifts/candidates.md#3-candidates-at-one-vertex),

```math
\sum_x D_x\lesssim P^{J+\omega}.
```

Select candidates at a common dyadic scale $`D_x\asymp_*P^b`$ carrying $`\gtrsim P^{2J}`$ **actual paths assigned to them** at each of $`\gtrsim P^s`$ vertices. Here $`b`$ denotes the exponent of the leg count. Take a common dyadic scale $`P^m`$ for the number of selected candidates there, keeping this vertex count. These choices use only polynomial bounds. Then

```math
b< J,\qquad m+b\le J+\omega. \tag{20}
```

Indeed $`b=J`$ would give the single-candidate conclusion already excluded.

Keep $`\gtrsim P^J`$ first legs appearing in $`\gtrsim P^J`$ assigned paths each, by the full count and degree bounds. Each of these legs matches at least $`\gtrsim P^{J-b}`$ selected candidates, since for each such candidate at most $`\lesssim P^b`$ second legs are possible. Group the retained first legs at $`u`$ by their pair $`(p,z)`$ from (17). Select a dyadic group size $`P^a`$ retaining $`\gtrsim P^J`$ legs, again with a common scale at $`\gtrsim P^s`$ vertices.

Distinct candidates can match in common at only subpower many pairs $`(p,z)`$, since $`p`$ divides a nonzero cross determinant of polynomial size and their common residue is determined. At each $`u`$ count a leg together with two distinct matching candidates. By (20) this gives

```math
3J-2b\le 2m+a,\qquad a\ge J-2\omega. \tag{21}
```

Also $`a\le j`$ by the branch bound. Indeed after choosing the edge at $`u`$, the pair $`(p,z)`$ determines $`J_p\bmod p`$, hence the remaining edge up to subpowers. We use the groups of size $`P^a`$ in a [second lift](lift.md).
