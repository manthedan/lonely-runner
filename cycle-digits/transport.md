# Exact transport between cycles

[Main results and proof index](README.md)

## 1. Assigned lifts

Take a [lifted cycle of Lemma 2](cycles.md#2-two-records). Write its successive lifted rows as $`u_0,u_1,u_2,u_3`$ with the first row repeated at the end. A leg between two such rows, written $`u,\widetilde u`$, with labels $`q,h`$ and branches $`I,J`$ at their shared right vertex satisfies

```math
q u-h\widetilde u=I-J+O(P^{o(1)}/X).
```

Solve

```math
A u_0^\circ-B u_2^\circ=C,\qquad
A' u_0^\circ-B' u_2^\circ=C'.
```

The common denominator of the two solutions in lowest terms together is $`D`$ divided by the gcd in (4), by Cramer's rule. Thus it has size $`\asymp_*P^4`$, and we denote it by $`d`$. The determinant $`D`$ is coprime to all eight labels because the two products of four primes in the determinant use disjoint lists. It is also coprime to $`r,p`$.

Each solution has denominator exactly $`d`$ by either equation and coprimality. By (2) and the determinant size they differ from the two lifted rows by $`\lesssim1/T`$. Extend the assignments to the two intermediate rows by imposing the exact identities

```math
q u^\circ-h\widetilde u^\circ=I-J. \tag{5}
```

They are consistent by elimination. Each intermediate denominator divides both $`h_1 d`$ and $`h_2 d`$ for two distinct adjacent labels $`h_1,h_2`$, hence divides $`d`$, and equality again follows by coprimality. The error at either intermediate row is also $`\lesssim1/T`$ from the incident equation. Thus each lifted leg is compatible with the assigned fraction in the same sense as an original leg.

## 2. Original values

At a lifted row $`u`$ defined by the original leg $`x,x'`$ with branches $`I_r,I_p`$, use the integers $`L,L'`$ in [Active Lifts, Systems §1](../active-lifts/systems.md#1-the-vertices). We have

```math
p u=x+L+O(P^{o(1)}/X),\quad r u=x'+L'+O(P^{o(1)}/X),
  \qquad p L'-r L=I_r-I_p.
```

Set

```math
x^\circ=p u^\circ-L,\qquad (x')^\circ=r u^\circ-L'.
```

The approximations satisfy (1) and the exact identity $`r x^\circ-p (x')^\circ=I_r-I_p`$ proves compatibility of the extra leg. In particular if $`x^\circ=a/d`$, the new numerator is $`r p^{-1}a\bmod d`$. The denominators remain $`d`$ since $`(rp,d)=1`$.

For each lifted leg of (5), write $`I_x,J_x`$ for the original branches at labels $`q,h`$ in the first projection. If $`\widetilde L`$ is the digit at the other end, [Systems (7)](../active-lifts/systems.md#1-the-vertices) gives

```math
p (I-J)=I_x-J_x+q L-h\widetilde L.
```

Hence $`q x^\circ-h\widetilde x^\circ=I_x-J_x`$. This also holds for the other projection, using $`r`$ instead of $`p`$. In both projections all denominators are $`d`$ and coprime to the eight labels. These integer identities apply without dividing by any residual, even if the rational values equal the original positions.

We have transfers in the sense of [§1](README.md#1-the-graph-and-a-move). One transfer comes from at most subpower many lifted cycles, since the four original legs with labels $`(r,p)`$ prescribe the four lifted rows, and the labels then prescribe the lifted edges up to subpowers. Conversely the assignments on any one of the original cycles here are unique. Indeed elimination around the cycle gives two equations with the same nonzero determinant up to sign. Thus by (3) the number of first cycles occurring in the transfers is

```math
\lesssim K^2 P^{2(4-k)}\lesssim P^8. \tag{6}
```

## 3. Two prescribed legs

A useful multiplicity bound holds both in a lifted system and in the original graph. At an assigned starting row prescribe the two cycle legs there, both read outwards. Then there are $`\lesssim1`$ possible cycles of the kind counted here, considering only this graph.

Indeed the two rows reached have prescribed assigned values $`a_1/d,a_3/d`$ by (5) or its original analogue. Any two-leg completion between them gives two products $`A_*,B_*`$ of two of the remaining labels each, with

```math
A_* a_1\equiv B_*a_3\bmod d,\qquad
(A_*,B_*)=1,\qquad 0<A_*,B_*\lesssim P^2.
```

The symmetric box for this index-$`d`$ lattice has area $`\lesssim P^4`$. In rank two use triangulation and $`d\asymp_*P^4`$, and in rank at most one use coprimality, to obtain $`\lesssim1`$ choices.

The products fix the four labels up to bounded multiplicity. The equations at the two remaining legs then prescribe the middle row up to subpowers, since its two distinct prime multiples are fixed to the bin precision. More explicitly, the nearest integers to the two prime multiples of the difference of two possible rows are exactly proportional, by $`P/Y`$ saving a power. Coprimality then fixes the row on the circle to within $`\lesssim1/X`$ in the original graph and $`\lesssim1/T`$ in the lifted graph. Use the respective local bounds and the subpower left multiplicity at a label.
