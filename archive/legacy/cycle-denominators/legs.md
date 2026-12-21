# Choosing the incoming legs

[Main results and proof index](README.md)

## 1. Their contribution to the cycle count

Take the cycles of [Cycle Digits, Lemma 3](../cycle-digits/degrees.md#2-two-orientations-at-each-row), retaining their simultaneous dyadic bands on subsequences. The leg (2) is in the group at $`m`$ specified by $`h`$ and $`C/q\bmod h`$. Call a leg small if the group has size $`\lesssim P^{1/3}`$, with a common subpower allowance chosen as follows.

There is one fixed leg position, including its orientation, where all the retained cycles use small legs. Indeed the exponents there satisfy

```math
a_i^-+a_{i+1}^+\le H_{i+1}^+=2/3
```

by [Cycle Digits (14)](../cycle-digits/degrees.md#3-counting-after-a-shift). Take either of these two outgoing leg positions with exponent at most $`1/3`$, using slack to include its entire dyadic band. In the rest of the proof $`u`$ denotes the position at the **end** of this leg.

A set of legs of size smaller than $`P^{2+k+J}`$ by a fixed power contributes a power-saving fraction of all the cycles at this position. Indeed take one leg in such a set, then the other leg at $`m`$, with $`\lesssim P^J`$ choices. Their distinct final labels impose two independent congruences at $`m`$ with $`\lesssim P^g`$ possible assigned fractions by [Cycle Digits (11)](../cycle-digits/degrees.md#2-two-orientations-at-each-row). By the [two-leg completion bound](../cycle-digits/transport.md#3-two-prescribed-legs) each choice costs only subpowers. Now $`2+k+2J+g=26/3`$.

## 2. An exclusion at the right vertices

At any $`v`$ consider the lifted edges there with labels $`q`$ and branches $`I`$ in $`qm-v=I+O(P^{o(1)}/X)`$. The class of a rational $`f`$ of height at most $`P^{20}`$ consists of these edges with

```math
f\equiv-I\bmod q \tag{3}
```

using a unit denominator. The height is the maximum absolute numerator and positive denominator in lowest terms. Distinct classes have only subpower many edges in common by the nonzero cross determinant and the [fixed-branch bound](../active-lifts/systems.md#1-the-vertices).

**Claim.** Choosing one class at each $`v`$ cannot cover $`\gtrsim RP^3`$ edges in all systems, where $`R\asymp_*K P^{-2t}`$. Indeed we could then keep that many with $`\gtrsim P^\rho`$ covered edges at each retained $`v`$, by the total count of vertices. On each covered edge separately with class value $`f`$, give its lifted row the value $`(f+I)/q`$. We use no consistency between different values at a row.

By [Active Lifts, Systems §2](../active-lifts/systems.md#2-returning-assignments-to-the-rows) the projected second edges with label $`q`$ belong to classes in the corresponding original bins, with polynomial heights below $`P^{1000}`$. Do this in both positions of every lift. As in [Active Lifts, Dense §3](../active-lifts/dense.md#3-class-sizes-at-the-second-bins), these classes have size $`\gtrsim P^\rho`$ since each projected edge there has subpower multiplicity at $`v`$. Use a threshold $`P^\eta`$ with $`\eta=1/2+t+.05<\rho`$. At each original bin there are $`\lesssim P^{1+t-\eta}`$ classes above this threshold by the same intersection bound, since $`2\eta>1+t`$. Edges belonging to more than one such class cost $`\lesssim RP^{2(1+t-\eta)}P^2`$ lifted edges, negligible since $`2(1+t-\eta)=.90`$. Here a projected second edge occurs in $`\lesssim P^2`$ tuples by choosing the first label among $`\lesssim P^{1-t}`$ and the partner at the first bin among $`\lesssim P^{1+t}`$ edges.

Thus at each retained original second edge $`(x,q)`$, its class value is fixed, hence the assigned $`x^\circ`$ is fixed by [Systems (10)](../active-lifts/systems.md#2-returning-assignments-to-the-rows). For this one second edge exclude from the first labels $`\ell`$ those dividing the denominator of **its** $`x^\circ`$. This costs $`\lesssim1`$ first labels and $`\lesssim P^{1+t}`$ tuples per second edge, hence $`\lesssim KP^2`$ tuples in all, negligible.
The remaining ordered pairs $`(\ell,q)`$ give definite classes at their first bins by the same formula, with both partners in the same class. As in [Active Lifts, Dense §4](../active-lifts/dense.md#4-at-the-original-common-bin), each pair has fewer than $`P^{1-\xi}`$ partners by the exclusion on $`\Omega`$, with fixed $`\xi>0`$. With $`\lesssim RP^2`$ pairs this proves the claim.

## 3. A bounded area for the right assignments

Suppose now that $`f=c/b`$ in (3) is restricted at $`v`$ to a centered parallelogram of area $`\lesssim P^{2-\epsilon}`$ in $`(b,c)`$ for fixed $`\epsilon>0`$. Use primitive pairs with $`b>0`$. We claim that for any fixed $`\epsilon'>0`$, the total number of legs at all $`v`$ matching a common $`f`$ there, with class size $`\ge P^{\epsilon'}`$, is smaller by a power than

```math
RP^{3+\rho}\asymp_* P^{2+k+J}. \tag{4}
```

Use legs with distinct edge labels as always. They determine at most one such $`f`$, since the cross determinant for two choices would have size $`\lesssim P^{2-\epsilon}`$ and be divisible by both primes.

If the full exponent were attained, take a common dyadic class size $`P^\theta`$ up to subpowers giving it. We have $`\epsilon'\le\theta\le\rho`$. We can assume $`\gtrsim P^{2\rho}`$ legs per participating $`v`$, which therefore has $`\asymp_*P^{2\rho-2\theta}`$ of these classes. Indeed a fixed label has subpower multiplicity in a class and the classes do not share a leg. There are $`\gtrsim RP^{3-\rho}`$ such $`v`$ including systems. For $`\theta=\rho`$, picking one class per such $`v`$ contradicts §2.

Otherwise set $`\tau=\rho-\theta`$. There are $`\lesssim P^{2\tau}`$ primitive vectors and $`\lesssim P^\rho`$ distinct lattices (3) of prime index in $`\mathbb Z^2`$ at this $`v`$, with $`\gtrsim P^{\rho+\tau}`$ incidences. Each lattice arises only subpower many times by the fixed-branch bound. This contradicts [Clique Rows, Theorem 1](../clique-rows/README.md#1-incidences), since $`0<\tau<\rho`$ and the area satisfies the required bound. This proves the claim for the stated windows.

## 4. Deleting exceptional legs

Set

```math
A=2-g,\qquad \Delta_*=(4-g-j)/2=3/2-g/2+t.
```

In particular $`4/3\le A\le5/3`$ and $`\Delta_*\le4/3+t<2`$. Consider a scale $`\delta\ge0`$ and primitive pairs satisfying

```math
1\le b\lesssim P^{2+A-\delta},\qquad
|bm-c|\lesssim P^{-2-\delta}. \tag{5}
```

A leg (2) matches this fraction if $`h\nmid b`$ and $`q c\equiv C b\bmod h`$. We retain only small legs and make further deletions. We can require all the following on subsequences with scale exponents interpreted as limits.

1. For $`\delta>1/3`$ every fraction (5) at a row $`m`$ matches at most $`\lesssim P`$ remaining legs.
2. For $`\delta>A/2`$ no remaining leg at $`m`$ matches any such fraction.
3. For $`\delta>\Delta_*`$ no row $`m`$ with remaining legs has such a fraction.

To see the first assertion fix $`\delta>1/3`$ and a threshold $`P^{1+\epsilon}`$ with $`\epsilon>0`$. At each $`m`$ and fraction (5) matching at least this many legs, use all those incidences. Discard incidences with $`q\mid b`$ at a cost $`\lesssim P^\rho`$ per fraction by the old degrees, negligible since $`\rho<1`$. Discard also the first lifted edges at which that fraction matches fewer than $`P^{\epsilon/2}`$ legs. These cost $`\lesssim P^{j+\epsilon/2}`$ incidences per fraction.

Writing $`I`$ for the branch on a remaining first edge, assign

```math
f=q c/b-I
```

at $`v`$. Its denominator is $`b`$. The first edge satisfies (3) and so does the second by the matching congruence and $`C=I-I_2`$ with second branch $`I_2`$. In particular its class has size at least $`P^{\epsilon/2}`$. Writing the new numerator as $`c'`$, we have

```math
|b v-c'|\lesssim P^{-1-\delta}
```

by (5), the first edge equation and $`X\asymp_*P^{5-g}`$. Thus at $`v`$ the area exponent is $`1+A-2\delta<2`$. Each of these legs determines at most one $`f`$ by §3, hence at most one fraction at $`m`$. Thus the incidence count saves a power against (4) and removing all legs of the original high counts costs this same saving.

For $`\delta>A/2`$ there is at most one fraction in (5) by its cross determinant, since the area exponent $`A-2\delta`$ is negative. The first assertion permits us to discard all its remaining matching legs at negligible cost.

Finally for $`\delta>\Delta_*>A/2`$, at a row with a fraction (5) every remaining leg fails to match. Thus the fraction at the endpoint $`u`$ given by

```math
\frac{q c-C b}{h b}
```

has $`h`$ dividing its reduced denominator. This holds also if $`h\mid b`$ by primitivity and $`q\ne h`$. By (2) the absolute value of $`h b u-(q c-C b)`$ is $`\lesssim P^{-1-\delta}`$. Thus the reduced pairs lie in a parallelogram of area $`\lesssim P^{4-g-2\delta}`$ and number at most $`\lesssim1+P^{4-g-2\delta}`$ at fixed $`u`$, by triangulation and primitivity. Each pair fixes $`h`$ up to bounded multiplicity by divisibility. There are only $`\lesssim P^\rho`$ legs ending at that $`u`$ with this $`h`$, by the old labeled edge bound and right degree. Since $`4-g-2\delta<j`$, summing over $`\lesssim P^2 K`$ endpoints proves the required saving for the third deletion.

For clarity, in these three deletions one can start with fixed positive slack in all strict exponent inequalities. Use finitely many thresholds on (5), since those sets decrease with $`\delta`$, absorbing any subpower factors by first decreasing $`\delta`$ slightly. This costs a power saving against (4). Then send all slacks to zero sufficiently slowly so the total number of lost cycles remains negligible by §1. For the second deletion keep a small fixed slack in the first threshold, since $`1<J`$. The three properties now hold with the stated limiting conventions, and apply to any sequence of scales away from the respective boundaries.
