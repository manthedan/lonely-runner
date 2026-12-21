# Pairing rational candidates at the right vertex

[The four-step count](counts.md) · [Graph parameters](graphs.md)

Here is a refinement of [Active Lifts, Candidates §§3–4](../active-lifts/candidates.md#3-candidates-at-one-vertex). The two graphs $`A,U`$ may coincide. We use the notation of that argument, with $`p`$ for its label $`h_i`$. In particular a leg starting at $`u`$ uses a right vertex $`v`$, an endpoint $`u_*`$, distinct primes $`p,q\asymp_* P`$ and branches $`I,J_p`$ satisfying

```math
q u-v=I+O(P^{o(1)}/X),\qquad
p u_*-v=J_p+O(P^{o(1)}/X).
```

Thus $`T=P X`$, and all scales are polynomial in $`P`$. At a right vertex each fixed label and branch has subpower multiplicity in either graph. In particular fixing its residue modulo that label is also sufficient for this bound since the branches are $`\lesssim P`$ in absolute value.

Use $`\asymp_*P^s`$ middle vertices of degree $`\asymp_*P^j`$ in $`A`$, with $`\lesssim P^{s+j-\theta}`$ right vertices. At every right vertex the degree is $`\lesssim P^\theta`$ in $`A`$ and $`\lesssim P^\rho`$ in $`U`$. Put $`J=j+\rho`$. A reduced candidate $`x=n/b`$ at $`u`$ has

```math
1\le b\lesssim W,\qquad |n-bu|\lesssim W/T,\qquad
W^2/T\lesssim P^{1+\omega}
```

for $`\omega\ge0`$. It matches the leg if $`p\nmid b`$ and $`qx-I\equiv-J_p\bmod p`$.

**Lemma.** Suppose

```math
2\omega<\theta,\qquad \omega<\rho,\qquad
\omega<1.
```

If $`\gtrsim P^{s+2J}`$ ordered pairs of legs from a common middle vertex have a candidate matching both, then at each of $`\gtrsim P^s`$ vertices $`u`$ there is a candidate matching $`\gtrsim P^J`$ legs.

## 1. Retaining all matches on a candidate band

Take $`\gtrsim P^s`$ vertices each giving $`\gtrsim P^{2J}`$ pairs as in the hypothesis. At each such $`u`$ let $`D_x`$ be the number of legs matching candidate $`x`$. By [Candidates (15)](../active-lifts/candidates.md#3-candidates-at-one-vertex),

```math
\sum_x D_x^2\gtrsim P^{2J},\qquad
\sum_x D_x\lesssim P^{J+\omega}.
```

Indeed the first bound counts the actual pairs. For the second the candidates matching any fixed leg satisfy a linear congruence of index $`p`$ on $`(b,n)`$ in a centered parallelogram of area $`\lesssim W^2/T`$. If the points span, triangulate the convex hull to count them. If all lie on one line through zero there is at most one reduced fraction. This proves the bound without any further condition on $`\omega`$.

Take a common dyadic band attaining the first exponent on $`\gtrsim P^s`$ vertices. After subsequences use $`\asymp_* P^m`$ candidates per vertex with $`D_x\asymp_* P^{J-\tau}`$. Then

```math
0\le \tau,\qquad 2\tau\le m\le\tau+\omega.
```

This uses the upper bound $`P^J`$ up to subpowers on the legs per vertex. The conclusion holds if $`\tau=0`$, so assume $`\tau>0`$. We now count **all incidences of these candidates with their matching legs**, irrespective of which pairs originally supplied the candidates. Their total count is

```math
\asymp_*P^{s+J+m-\tau}. \tag{A}
```

## 2. The right rational value

At an incidence set $`y=qx-I=a/c`$ in lowest terms. We have

```math
1\le c\lesssim W,\qquad |a-c v|\lesssim W/X,\qquad
y\equiv-J_p\bmod p. \tag{B}
```

For a fixed leg the map $`x\mapsto y`$ is injective. When $`q\mid b`$ both size bounds in (B) improve by a factor $`\asymp_*P`$ because the fraction $`qx-I`$ cancels $`q`$. The area for $`(c,a)`$ divided by $`p`$ is then

```math
\lesssim W^2/(X P^3)\lesssim P^{\omega-1}.
```

Thus at most one such rational arises per leg by the same lattice argument. Discard these incidences at negligible cost against (A), since $`m-\tau\ge\tau>0`$. On every remaining incidence we also have

```math
y\equiv-I\bmod q. \tag{C}
```

Choose $`\delta>0`$ sufficiently small that $`\rho-\tau-\delta>0`$ and $`2(\omega+\delta)<\theta`$, possible since $`\tau\le\omega`$. Discard every incidence for which $`y`$ matches fewer than $`P^{\rho-\tau-\delta}`$ edges in $`U`$ at $`v`$ by the congruence in (B), always with unit denominator. This costs

```math
\lesssim P^{s+j} P^m P^{\rho-\tau-\delta}
  = P^{s+J+m-\tau-\delta},
```

by first fixing the edge of $`A`$ and the candidate at its middle vertex.

Fix an edge of $`U`$ at $`v`$ with label $`p`$. The number of possible surviving values of $`y`$ at this edge is at most

```math
\lesssim P^{\omega+\tau+\delta}. \tag{D}
```

Indeed a second edge with label $`p'\ne p`$ gives a second congruence of the form (B). The combined lattice has index $`p p'`$, giving at most $`\lesssim 1+W^2/(X P^2)\lesssim P^\omega`$ rational values. There are $`\lesssim P^\rho`$ choices for this second edge, and each surviving value matches $`\gtrsim P^{\rho-\tau-\delta}`$ choices with $`p'\ne p`$, since at fixed $`p`$ only subpower many branches and edges can match it.

## 3. Counting pairs at a leg

Count a leg together with two different surviving values $`y,y'`$ at that leg. There are $`\lesssim P^{s+J}`$ legs in total. By Cauchy and (A) the count with ordered values is

```math
\gtrsim P^{s+J+2(m-\tau)}.
```

We used injectivity at fixed leg, and the diagonal costs just the remaining incidence count.

For an upper bound first fix the edge in $`U`$, with at most $`\lesssim P^{s+j-\theta+\rho}`$ choices. Use (D) twice. For the two values, (C) forces $`q`$ to divide a nonzero cross determinant of polynomial size. Each of its subpower many prime possibilities fixes $`I`$ modulo $`q`$, leaving only subpower many choices of the edge in $`A`$. Comparison gives

```math
\theta+2(m-\tau)\le 2(\omega+\tau+\delta).
```

Since $`m\ge2\tau`$, this contradicts $`2(\omega+\delta)<\theta`$ and proves the lemma.
