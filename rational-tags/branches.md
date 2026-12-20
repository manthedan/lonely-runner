# Rational values at two prime preimages

[Main results and proof index](README.md)

Suppose (3) holds. A rational has height at most $`H`$ if in lowest terms its positive denominator and absolute numerator are at most $`H`$. In a congruence of rationals we require all denominators to be units. Write

```math
p x-b=I+O(P^{o(1)}/Y),\qquad
r b-z=L_a+O(P^{o(1)}/Q)
```

for the integer branches of an edge and of a vertex $`a=(r,b)`$ at $`z`$.

## 1. The unrestricted graph twice

Use [Active Lifts, Systems §1](../active-lifts/systems.md#1-the-vertices). In each system $`(r_1,r_2)`$ take a right vertex for each $`v=(z,a_1,a_2)`$ and one edge of label $`p`$ for every common neighbor $`(p,y)`$ counted there. With witnesses $`x_1,x_2`$ for that neighbor, the left vertex is specified by $`(y,x_1,x_2)`$. Its representative $`u`$ in $`[0,1)`$ is obtained by dividing $`y+M`$ by $`r_1r_2`$, where $`M`$ is the simultaneous residue in $`[0,r_1r_2)`$ of the two nearest integers to $`r_i x_i-y`$ modulo $`r_i`$.

Denote the right representative also by $`v`$. In the notation here the cited construction gives

```math
\begin{aligned}
  p u-v&=J_p+O(P^{o(1)}/X),\\
  r_{3-i}v-b_i&=L_i'+O(P^{o(1)}/Y),\\
  r_{3-i}J_p&=I_i+p L_i-L_i',
\end{aligned} \tag{5}
```

where $`L_i`$ is the nearest integer to $`r_{3-i}u-x_i`$, and $`I_i`$ is the original branch at $`x_i`$. The $`L_i'`$ are fixed at the right vertex. Local counts are subpower at resolution $`T`$ on the left and $`X`$ on the right. At a given label, multiplicity is subpower on the left and $`\lesssim P^t`$ on the right, dropping to subpower there for a fixed branch. These arguments need only the spacings, the incidence tolerances and the cap at a fixed original bin and label. In particular $`y`$ can vary over an arbitrary set at resolution $`Y`$.

The total number of left vertices over the systems is at most

```math
\sum_y M(y)^2\lesssim P^{k+1+c'}
```

by (1), since each $`(x,r)`$ has subpower choices of $`y`$. Keep at least half the systems each with $`\lesssim P^{k-1+c'+e}`$ left vertices.

Fix one such system. Retain a dyadic left degree band preserving the edge exponent, and prune both sides as in [Finer Rows, Graphs §3](../finer-rows/graphs.md#3-one-system-of-two-primes). Each side has a degree upper bound whose product with its vertex count is comparable to the edge count up to subpowers. Thus the pruning at a sufficiently small subpower fraction of those degrees preserves the edge exponent. For left count $`\asymp_*P^s`$ and left degree $`\asymp_*P^l`$ we have

```math
\begin{aligned}
  s+l&=k-2t-D+e+\rho=k-t+c+e,\\
  l&\ge1-t-(c'-c)\ge2/3.
\end{aligned}
```

The fixed left and right degree exponents in this argument refer to subsequences. All conclusions up to subpowers are uniform over the retained systems, since otherwise we could choose violating systems and pass to such subsequences.

Use [Active Lifts, Candidates §§1–2](../active-lifts/candidates.md#1-the-records) with this graph in both roles. Each leg from a middle left vertex passes through the right side to an endpoint on the left. Each path consists of two legs with all four labels distinct. Put $`J=l+\rho`$. There are $`\asymp_* P^{s+2J}`$ paths by the degree bounds and $`\rho>t`$. The exponent over endpoint pairs satisfies

```math
g=2J-s=3l+3t+c+2D-e-k>10/3-k\ge1/3.
```

Thus $`P^6/T`$ saves a power against $`P^g`$, and $`P^4/T`$ saves a power against one. The cited rank count and (11) there give the candidate scale

```math
W\lesssim P^{4-g},\qquad W^2/T\lesssim P^{k-4/3}\le P^{5/3}.
```

Both degree lists coincide, so condition (13) there is automatic. The use of upper exponent $`5/3`$ is valid by [Finer Rows, Ranges §3](../finer-rows/ranges.md#3-the-candidate-parameter), since $`5/3<2`$.

## 2. Choosing a single candidate

We claim that at $`\gtrsim P^s`$ middle vertices each has a candidate matching $`\gtrsim P^J`$ legs. To prove it, suppose this fails. By the cited candidate argument we can assign one candidate per path on $`\gtrsim P^{2J}`$ paths each at $`\gtrsim P^s`$ middle vertices, matching on both legs. At a middle vertex $`u`$ the candidate vectors are primitive $`(b,n)`$ with

```math
1\le b\lesssim W,\qquad |n-bu|\lesssim W/T.
```

Here $`b`$ is temporarily a denominator. A leg with first label $`q`$, branch $`I_0`$, and second label $`p`$, branch $`J_p`$, matches if $`p\nmid b`$ and

```math
n\equiv b z_0\bmod p,\qquad
z_0=(I_0-J_p)/q\bmod p.
```

Use the two simultaneous bands of [Anchor Determinants, Groups §§2–3](../anchor-determinants/groups.md#2-the-common-candidate-problem) with $`\omega=2/3`$. To detail the counts, group all legs at $`u`$ by $`(p,z_0)`$. A group has size $`\lesssim P^l`$ because the first edge fixes $`J_p\bmod p`$, leaving subpower choices. Keep common group size exponents $`a_i\le l`$ on the two sides $`i=1,2`$ of assigned paths. Within each band count all matches for each candidate, including matches outside the assigned paths. Choose common match exponents $`J-\tau_i`$ and exponent $`m`$ for the number of candidates in these two bands. These dyadic choices preserve both the middle vertex and path exponents after discarding vertices supporting too few of the paths.

A single leg matches $`\lesssim P^\omega`$ candidates by the index-$`p`$ lattice count in [Candidates §3](../active-lifts/candidates.md#3-candidates-at-one-vertex). Indeed the symmetric parallelogram containing the vectors has area $`\lesssim P^{1+\omega}`$, and in rank one primitivity suffices. Counting the assigned paths and all the matches gives

```math
\tau_1+\tau_2\le m,\qquad m-\tau_i\le\omega,\qquad
0<\tau_i\le\omega.
```

A zero loss on either side would give the claim.

Put $`H_i=J-a_i`$. The key comparison is

```math
H_i\ge\rho>t+1/2\ge3/4>\omega.
```

On side $`i`$ there are $`\asymp_*P^{H_i}`$ different groups since that band carries $`\gtrsim P^J`$ legs, and each candidate in the chosen bands belongs to $`\gtrsim P^{H_i-\tau_i}`$ of their distinct index-$`p`$ sublattices. Two groups share at most one such vector. Indeed the determinant of two shared vectors would be divisible by an integer $`\asymp_*P^2`$ even for the same prime and different residues, whereas its size is $`\lesssim P^{1+\omega}`$. Primitivity and positive $`b`$ conclude the assertion.

Counting pairs of groups gives $`m+2(H_i-\tau_i)\le2H_i`$ on both sides. Hence $`\tau_1=\tau_2=\tau`$ and $`m=2\tau`$. Side one would give $`\gtrsim P^{H_1+\tau}`$ incidences between its lattices and $`\asymp_*P^{2\tau}`$ primitive vectors in this parallelogram. This contradicts [Clique Rows, Theorem 1](../clique-rows/README.md#1-incidences) since $`H_1>\tau`$ and $`\omega<1`$. This proves the claim.

## 3. The assignments

By [Candidates §4](../active-lifts/candidates.md#4-corresponding-right-values) at $`\gtrsim P^{s+l}`$ middle edges the individual candidate gives a rational right value $`v^\circ`$ of height at most $`P^7`$ with

```math
v^\circ\equiv-J_p\bmod p
```

for $`\gtrsim P^\rho`$ edges at $`v`$. There are $`\lesssim P^\rho`$ middle edges at any one right vertex. We therefore obtain such a value at each of $`\gtrsim R P^{-D+e}`$ right vertices in the system, choosing one value per vertex. Over all systems this gives $`\gtrsim R P^{2-D}`$ right vertices.

With $`f_{v,i}=r_{3-i}v^\circ-L_i'`$ we have

```math
r_1 f_{v,1}-L_{a_1}=r_2 f_{v,2}-L_{a_2}=g_v,\qquad
f_{v,i}\equiv-I_i\bmod p \tag{6}
```

on the matching edges, where all the rationals have height $`\le P^{20}`$. The congruences follow by (5). For the equality, both integers $`r_i L_i'+L_{a_i}`$ approximate $`r_1 r_2 v-z`$ within $`\lesssim1/Q`$. In particular all the matched edges at the vertex use the same two values. They now enter [a graph over the whole family of systems](budget.md).
