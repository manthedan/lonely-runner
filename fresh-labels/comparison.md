# A strict comparison gives assignments

[Main results and proof index](README.md)

We use the regularized graph for any one mark of [Projections](projections.md).

**Lemma 2.** If $`l+b\le1/9`$ in the outer limit, then in the same limit

```math
e-2l-2b=F-3l-b\le0. \tag{9}
```

## 1. Comparing the ranks

Suppose instead that the left side of (9) is positive. Return to individual sequences sufficiently far out in the family. Use the regularized graphs, with left count, left degree and right degree exponents respectively

```math
S=s_0-e,\qquad j_*=j-l,\qquad \rho_*=\rho-b.
```

Both degrees have positive exponents by (3), and $`\rho_*>1/2+t`$ with a fixed gap since in the outer limit

```math
\rho_*\ge2/3+2t-1/9=5/9+2t.
```

The bound $`\lesssim P^t`$ at a right vertex and a fixed label saves a power. All the fixed-label and branch bounds of [Active Lifts](../active-lifts/systems.md#1-the-vertices) pass to these graphs since within a triple a row $`u`$ determines $`u'`$ up to subpowers. We use the representatives and branches of the first system.

With $`J_*=j_*+\rho_*`$, (3) and the strict margin give

```math
G_*=2J_*-S=G+e-2l-2b>g.
```

Apply [Rectangles, Finish §1](../rectangles/finish.md#1-four-steps-within-a-triple). Here are the parameter checks with the new left degrees.

The records have exponent at least $`G_*`$ on average per endpoint pair, whereas a three-dimensional box spanned by the records gives an upper exponent $`g=3+\beta-k`$. Both $`G_*>0`$ and $`P^4/T`$ saving a power hold. The first candidate comparison has

```math
W^2/T\lesssim P^{5+\beta-k-2G_*}\lesssim P^{1.70}
```

since substituting $`g`$ gives exponent $`k-1-\beta`$ with limit at most $`5/3`$. As in the cited proof, use [the two groups](../anchor-determinants/groups.md#3-matching-on-both-sides) and [Clique Rows](../clique-rows/README.md#1-incidences) with area exponent $`1.70`$. Unless the assignments are already obtained, there is a group exponent $`a_*`$ with

```math
J_*-.70\le a_*\le j_*.
```

For this argument only the positive degree exponents and a right degree saving at fixed label are needed in addition to the branch and candidate bounds.

The [second lift](../finer-rows/lift.md#4-choosing-the-graph-for-a-second-count) uses resolution $`T'=PT`$. Both right degrees have exponents at least $`\rho_*`$, with the same gap available at a fixed label. The winning graph has positive left degree exponent since $`a_*>0`$ and the graph $`Q`$ wins at zero cell multiplicity exponent. Its four-step exponent satisfies

```math
g'\ge2a_*+J_*-S
  \ge3J-1.40-s_0+e-3l-3b.
```

The outer limit of this lower bound is at least $`3.60-k-1/9`$ because $`e>2l+2b`$ and $`l+b\le1/9`$ there.

Thus $`g'>3.45-k`$, positive and strictly larger than $`2+\beta-k`$, and

```math
(W')^2/T'\lesssim P^{4+\beta-k-2g'}\lesssim P^{.45}.
```

This gives assignments by [Candidates §3](../active-lifts/candidates.md#3-candidates-at-one-vertex), then [restoration](../finer-rows/lift.md#5-restoring-the-assignments) to the graph within the triple. The result in both cases is a rational per vertex of height at most $`P^{12}`$, satisfying [Systems (8)–(9)](../active-lifts/systems.md#2-returning-assignments-to-the-rows) on $`\gtrsim P^{S+j_*}`$ edges. Use common subpower factors by taking a worst sequence of graphs if necessary.

## 2. Removing the extra tag

These assigned edges have total count $`\gtrsim P^{w+s_0+j+L}\asymp_* RP^{3+L}`$ by (6). Prune again to keep the same degree exponents. We check the transfer of [Active Lifts, Dense §§3–4](../active-lifts/dense.md#3-class-sizes-at-the-second-bins).

At an assigned right vertex, in either original position the edges at the second label $`q`$ belong to a single class of size $`\gtrsim P^{\rho_*}`$ at that bin. Indeed one projected edge fixes $`q`$ and its original row, hence the common first bin. This fixes the other row up to subpowers by its two distinct prime labels, and $`u'`$ follows up to subpowers within the triple. Use a large class threshold $`P^\gamma`$ with $`1/2+t<\gamma<\rho_*`$. The class intersection bound in the cited proof gives at most $`\lesssim P^{1+t-\gamma}`$ large classes per bin, so $`\lesssim R P^{2(1+t-\gamma)}`$ projected edges are ambiguous.

Each projected edge accounts for $`\lesssim P^2`$ original paired edges as in the cited proof, each of these for $`\lesssim P^L`$ tagged choices by (5)–(6). This proves the discard costs $`o(R P^{3+L})`$.

Restore left degrees by pruning. The induced rational at an original row is now prescribed by the second-label edge. Each possible value uses $`\gtrsim P^{j_*}`$ distinct labels there, by taking a single tagged row giving that value. The supports of distinct values are disjoint. Thus the number of values per original row is $`\lesssim P^{1-t-j_*}\lesssim P^{t+l}`$. Removing the tuples where either first label divides a relevant denominator costs

```math
\lesssim KP^{2+t+l+L}=o(RP^{3+L}).
```

Indeed each rational has only boundedly many such divisors. At a given original row and first label, choose the second label and then the other edge at the common bin, giving $`\lesssim P^2`$ paired edges. We used $`3t+l<1`$.

Finally forget the extra tag $`s`$ to recover $`\gtrsim RP^3`$ distinct paired edges by (5)–(6). For either original pair the induced value at the first bin is fixed by that pair, because the second-label edge fixes the row value. These two induced values agree, with the required class congruences by [Systems (10)](../active-lifts/systems.md#2-returning-assignments-to-the-rows). The original pair exclusion with its fixed $`\xi>0`$ in this sequence permits fewer than $`P^{1-\xi}`$ partners per pair. This contradicts the $`\lesssim RP^2`$ available pairs, proving Lemma 2.
