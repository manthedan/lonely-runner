# The final comparison

[Main results and proof index](README.md)

[Two tags](tags.md) gives strict margins in (17). We return to individual sequences sufficiently far in the outer family, so these margins hold with fixed positive gaps and we still have the original power assignment bound.

## 1. Four steps within a triple

Use the graph of (15) in both roles in the [four-step argument of Path Repetitions](../path-repetitions/alternative.md#2-excluding-a-single-plane-per-pair). Now the left count, degree and right degree exponents are respectively

```math
S=k-e,\qquad 1,\qquad \rho_*=\rho-b.
```

Within the triple the right multiplicity at a fixed label is subpower. Put $`J_*=1+\rho_*`$. The path exponent becomes

```math
G_*=2J_*-S=G+e-2b>g=3+\beta-k
```

since $`G-g\to0`$ in the outer limit and we have (17). Thus records at endpoint pairs for which the available records span three dimensions are negligible by triangulation. We obtain [Candidates (11)–(12)](../active-lifts/candidates.md#1-the-records), since $`G_*>0`$ and $`P^4/T`$ saves a power. We have

```math
W^2/T\lesssim P^{5+\beta-k-2G_*}
  \lesssim P^{1.70}.
```

Indeed using $`G_*>g`$ gives an exponent below $`k-1-\beta`$ with outer limit at most $`5/3`$.

For clarity, the same residue grouping and second lift work at the reduced right degree. Use [Anchor Determinants, High §1](../anchor-determinants/high.md#1-reaching-the-common-setting) and [the group count](../anchor-determinants/groups.md#3-matching-on-both-sides). The bounds on the right size used in this first count are positive degree and a power gap at fixed label. If the required assignments are not already obtained, there is a group exponent

```math
J_*-.70\le a\le1.
```

Here too use [Clique Rows, Theorem 1](../clique-rows/README.md#1-incidences) as in Path Repetitions. If both group exponents $`a_i`$ are smaller, both $`H_i=J_*-a_i`$ exceed $`.70`$ and hence the two candidate loss exponents. Their equality to a common $`\tau>0`$ then gives the excluded planar configuration on the first side, with $`H_1>\tau`$ and area $`\lesssim P^{1.70}`$.

Lift the groups of the larger exponent to resolution $`T'=PT`$ as in [Finer Rows, Lifting §§1–4](../finer-rows/lift.md#1-the-finer-rows). The larger four-step exponent of the two graphs satisfies

```math
g'\ge 2a+J_*-S
  \ge 3J_*-1.40-S
  =3J-1.40-k+e-3b.
```

The outer limit of this lower bound is at least $`3.60-k-1/9`$, by (12), (16), (17). In particular we may use $`g'>3.45-k`$, positive and strictly larger than $`2+\beta-k`$. The winning graph has positive left degree exponent since $`a>0`$ and the graph $`Q`$ wins at zero cell multiplicity exponent as in the cited argument. Both right degrees have exponents at least $`\rho_*>1/2`$ and a power gap at fixed label.

Thus the second use of Candidates gives assignments, since

```math
(W')^2/T'\lesssim P^{4+\beta-k-2g'}
  \lesssim P^{k+\beta-2.90}\lesssim P^{.45}.
```

Use [Lifting §5](../finer-rows/lift.md#5-restoring-the-assignments) to return the assignments to the triple graph.

## 2. Returning to original labels

There is now one rational per lifted vertex within each triple, with

```math
q u^\circ-v^\circ=I,\qquad v^\circ\equiv-I\bmod q
```

on $`\gtrsim P^{S+1}`$ edges, using the integer branch of $`q u-v`$ in the first system $`(r,p)`$. Heights are at most $`P^{12}`$ as in the cited restoration. These bounds are uniform over the selected triples by taking a worst sequence. Prune low degrees to retain the positive degree exponents $`1,\rho_*`$ on the two sides. The total count of assigned edges is $`\gtrsim KP^{3+A}`$ by (13)–(15).

Use [Active Lifts, Dense §§3–4](../active-lifts/dense.md#3-class-sizes-at-the-second-bins), keeping the assignments within each triple until ambiguity is removed. We check why the extra multiplicity does not affect those steps.

At each assigned triple right vertex the induced classes at the two original bins of its first system have size $`\gtrsim P^{\rho_*}`$. Indeed one original edge determines the label, of subpower multiplicity at this vertex. The class calculation uses exactly the first system's representatives by construction. Declare classes large at exponent $`\gamma`$ strictly between $`1/2`$ and $`\rho_*`$. There are $`\lesssim P^{1-\gamma}`$ large classes per original bin by the intersection bound there, and $`\lesssim KP^{2-2\gamma}`$ original edges lie in two such classes. Each such edge as a second-label edge occurs in $`\lesssim P^2`$ first-system edges, each of these in $`\lesssim P^A`$ triples by [the endpoint multiplicity](tags.md#2-new-edges). Thus discarding ambiguity costs a negligible number of the assigned edges.

After this discard retain again left degree exponent one within the triples by the total left count. The original second-label edge determines the induced assignment at its row. Each possible row value occurs for $`\gtrsim P`$ labels there from one triple left vertex, and different values have disjoint supports. There are therefore subpower many values at each row. Edges where a system prime divides a relevant denominator cost $`\lesssim KP^{2+A}`$ by the original row count and polynomial heights as in the cited proof.

Project away $`s`$, now keeping $`\gtrsim KP^3`$ distinct first-system edges. The induced values on each original pair are fixed, since they use the second-label edges. At the original common bin the two values agree and satisfy the required congruences by [Systems (10)](../active-lifts/systems.md#2-returning-assignments-to-the-rows). The last paragraph of [Dense §4](../active-lifts/dense.md#4-at-the-original-common-bin) thus gives a contradiction. Indeed $`\gtrsim KP^2`$ original pairs give classes of size $`\gtrsim P`$ at the common bin by counting partners. There are only subpower many such classes there. Keeping one value per vertex retains $`\gtrsim KP`$ original edges satisfying the exact assignment and class equations, impossible by the fixed power assignment hypothesis.

This proves [Theorem 1](README.md#1-main-result).
