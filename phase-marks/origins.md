# Observing the angle together with the agreement profile

[Statements](README.md) · [Relations](relations.md)

## 1. An intrinsic real origin

Use [the hidden coordinates](../prime-layers/short.md#1-phase-and-lattice), combining physical and real hidden coordinates by $`v\mapsto(Lv,\bar v)`$ on $`U_\mathbb R`$. The drift $`u`$ satisfies $`Lu=1`$ and $`\bar u=0`$. In the chosen component lift let $`Y`$ be the typical hidden location of a point of $`C`$ with finite label $`\lambda`$. Use $`Y_\infty`$ for its real hidden part in $`U_\mathbb R/\mathbb Ru`$.

At each place $`\ell`$ including infinity let $`J_\ell`$ be the invariant list of at most $`r`$ primes from [the list construction](../prime-layers/choices.md#1-lists-fixed-throughout-the-process). Put

```math
d_\ell=\prod_{p\in J_\ell}p^{v_p(a)},\qquad
\tau_\ell=\mathcal L_\omega
(Y_\ell\mid\lambda\equiv j\bmod d_\ell).
```

All valuations are finite almost surely. Take the intrinsic symmetric convex body $`K^0_\infty`$ of $`\tau_\infty`$ by [the real construction](../tight-erosion/windows.md#1-local-shapes). The probability is absolutely continuous by conditioning at a positive-mass label residue.

Take the first positive integer $`m`$ such that

```math
B_m=\{y:\tau_\infty(y+mK^0_\infty)>1/2\}
  \quad\text{has positive }\tau_\infty\text{-mass}.
```

It exists by exhaustion. The set is bounded since any two such translates intersect. Use the barycenter of the restriction to $`B_m`$ normalized to probability as the real hidden origin. Write $`o_\infty\in U_\mathbb R`$ for its lift with physical coordinate zero.

**Theorem 4.** In the data measure $`\nu`$ draw $`\Phi`$ from the normalized singular part. For any selected nonzero rational row $`w`$ form the angle

```math
\chi_w(\Phi-\pi(o_\infty,0)), \tag{13}
```

where $`\chi_w`$ is the standard circle character after applying $`w`$. Jointly observe

* the data through $`\mathscr I_0`$ of [row absolute continuity](../phase-rows/README.md#3-congruences-and-real-evaluations), in particular all valuations of $`a`$,
* the scalar $`s\,wu`$,
* the full sequence of prime returns of $`w`$, using a positive integer multiplier to clear its denominator.

The measure of these observations and (13) is absolutely continuous relative to

```math
(e^{-|s|}\nu)|_{\mathscr I_0}\ \times\
\text{Lebesgue}\ \times\ \bigotimes_p\operatorname{Bernoulli}(1/p)
\ \times\ \text{circle Haar}. \tag{14}
```

The conclusion is unchanged by arbitrary shifts of the finite hidden origins. Such a shift multiplies the angle by a root of unity and the reference circle measure is preserved by each of these countably many factors.

## 2. The finite origins

We construct a transported kernel for a finite hidden origin $`o_f`$. At each finite place $`\ell`$ take the cosets of $`M_\ell(z)`$ maximizing $`\tau_\ell`$-mass. The coset space is countable and discrete, so there are finitely many maximizers and at least one. Use uniform Haar probability on their union, independently at the different places, also independently of $`\Phi`$ given $`z`$.

This gives a finite adèle almost surely. Indeed for almost every $`(\omega,j)`$ one can take a typical position $`Y`$ with label $`j`$ for which the [actual point assertion of (7)](../phase-fibers/local.md#1-uniformity-and-actual-marks) holds simultaneously for every fixed multiplier, by disintegrating the typical point law. This assertion concerns the positions in the chosen lift. It applies here by [absolute continuity of the two-coordinate marginal](../phase-fibers/exchange.md#1-the-array-and-the-full-product). Fix such a witness, without including it in the kernel. For all sufficiently large $`\ell`$, the coset containing $`Y_\ell`$ has $`\tau_\ell`$-mass greater than half. Otherwise pass to an infinite sequence of exceptional places. Since $`|J_\ell|\le r`$, all valuations of $`a`$ are finite and only finitely many exceed one, on a subsequence $`d_\ell=m d`$ with $`m`$ fixed and $`d`$ squarefree of least prime tending to infinity, allowing $`d=1`$. This contradicts the cited assertion. Now $`Y_\ell`$ and $`M_\ell(z)`$ are integral at all sufficiently large places, as required.

All constructions are measurable using rational bases and countable tests of cosets, which can be indexed by rational vectors after removing repeats.

## 3. Transport

In (2), write the affine change of $`\Phi`$ as multiplication by $`q/d`$ followed by translating the hidden coordinates by $`c`$. Use the same translation for the local laws. Recall [the argument giving the phase change](../prime-layers/phase.md#1-conditioning-and-transport). The hidden positions are restricted to the selected label residue and scaled into the common smaller cell from either side. Identify the chosen ergodic lifts there by a fixed hidden translation in a joining. Thus the source positions restricted to $`j\bmod d`$ go to the target positions restricted to $`j'\bmod q`$ by the stated affine map in joint law. Their projections to the smaller cell have the same transformed label. This translation, placed at physical coordinate zero, gives the affine change of the phase in the joint law.

At any place $`\ell`$ let $`v`$ denote the part of $`a/d`$ supported on $`J_\ell`$, using the full valuation at every prime of that list. Compare the source law given $`j\bmod dv`$ with the target law given $`j'\bmod qv`$. This is just one further common residue restriction, so the local positions still correspond by the same map. As in [the proof of (8) for the local module](../phase-fibers/local.md#2-a-compact-module), these are precisely $`\tau_\ell`$ on the two sides, since primes off the list do not affect this marginal. The argument applies equally to the list at infinity.

Consequently the real origin and the law of the finite origin transform by the same affine map, since the local shapes scale by $`q/d`$. This applies to the product construction in §2. The conditional law of

```math
\Psi=\Phi-\pi(o_\infty,o_f)
```

is therefore carried by multiplication by $`q/d`$ exactly. This kernel assertion requires no unique choice of the intervening translation. We use $`\Psi`$ itself as the auxiliary datum in (4).

## 4. A real direction independent of the drift

On the event $`\Psi\in F_z`$, take its lift $`V`$. Then

```math
V_\infty\notin\mathbb R u \tag{15}
```

almost surely. Indeed in a fixed real ergodic component, $`o_\infty`$ has only countably many possible values, indexed by an integer and a residue in the definition of $`\tau_\infty`$. The phase at the initial time has Haar probability in the chosen lift by [the lattice argument](../prime-hidden/coordinates.md#3-a-bounded-density). Its real representative avoids every translate of $`\mathbb R u`$ by one of those values plus a rational vector, simultaneously. This uses [the rank bound](../tight-erosion/windows.md#2-dimension-one-is-impossible) $`r\ge2`$ and ordinary Lebesgue measure on a real fundamental box. Changing to any other time translates the real coordinate along $`\mathbb R u`$ up to rational correction. Thus the avoidance holds simultaneously at all first points. It passes to the pairs by counting, then to the singular part by restriction. This proves (15), since the finite origin cannot affect the real coordinate except by a rational correction.

On this event (13) is $`e(wV_\infty)`$ times a root of unity. Since $`s\ne0`$ almost surely, (15) makes $`su,V_\infty`$ linearly independent and both scale by $`q/d`$. Thus [Corollary 3 on real vectors](../phase-rows/tests.md#3-real-vectors-carried-by-the-pair) gives (14), using the whole return sequence. The final root of unity is harmless as noted above.

On $`\Psi\notin F_z`$ apply Theorem 2 to the single variable $`\Psi`$. At integral rows this gives the extra independent reference factor of Haar measure on $`S`$ in [the return argument](../phase-rows/tests.md#2-the-reference-law). Indeed $`s\,v_\infty u`$ and the return indicators are $`\mathscr I`$-measurable. Under $`\mathsf V`$ their joint law with the base data through $`\mathscr I_0`$ is dominated in the sense of absolute continuity by the first three factors in (14), by that argument. The base field here can be taken before adding $`\Psi`$. Division of the scalar observation by any prescribed positive integer preserves Haar measure of $`S`$, and division of the real evaluation preserves Lebesgue null sets. Hence we can clear the row denominator, partitioning according to the multiplier used. Applying the standard character to the scalar solenoid gives circle Haar probability. Again (13) differs by only a root of unity. This completes the proof of Theorem 4.
