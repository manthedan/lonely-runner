# Lifting the residue groups

[The first system](dense.md) · [Result](README.md)

## 1. The finer rows

At a middle vertex $`u`$ consider one of the groups of legs $`(p,z)`$ obtained in [High degree §3](dense.md#3-the-common-residues), taking $`-(p-1)\le z\le0`$. Introduce

```math
w=\frac{u-z}{p},\qquad T'=P T.
```

For every leg in this group the two equations (12) and congruence (17) give

```math
q w-u_*=I'+O(P^{o(1)}/T),\qquad
p I'=I-J_p-q z,\qquad I'\in\mathbb Z. \tag{22}
```

In fact $`q u-p u_*=I-J_p+O(P^{o(1)}/X)`$ and the numerator in the formula for $`I'`$ is divisible by $`p`$. Multiplication by $`p`$ will recover the original branches even after we have forgotten this group.

Partition $`[0,1)`$ into equal cells of width comparable to $`1/T'`$. Represent each $`w`$ by its cell center in (22), with $`I'`$ unchanged. In a cell there are only subpower many groups for a fixed $`p`$. Indeed $`u`$ is then specified modulo one to within $`\lesssim1/T`$, so use the left local count from [High degree §1](dense.md#1-systems-of-paired-rows) and $`u-z=p w`$ before rounding. Each $`u,p`$ leaves at most one $`z`$ in that cell.

The groups number $`\asymp_*P^{s+J-a}`$ in all. Take a dyadic scale $`P^\Delta`$ of groups per cell carrying the full exponent of the group count. We now have

```math
\asymp_*P^{s'}\text{ cells},\qquad s'=s+J-a-\Delta.
```

At each cell take as edges the legs of its groups, with label $`q`$ and target the old endpoint $`u_*`$. These edges number $`\asymp_*P^{s+J}`$ with repetitions.

## 2. Removing repetitions

Merge occurrences at the same cell, $`q`$ and $`u_*`$. The integer $`I'`$ is unique by (22). At each cell and label $`q`$ only subpower targets are possible by the old endpoint local count. At given endpoint, label and branch, only subpower cells are possible by (22). The following bounds concern edges **before** merging.

* At a cell and label $`q`$, each group supplies only subpower many edges since $`u,q`$ fix the selected edge up to subpowers and $`p,z`$ then fix the unrestricted branch up to subpowers. Thus the multiplicity is $`\lesssim P^\Delta`$.
* At a cell, label and endpoint, one of $`\lesssim P^j`$ old unrestricted edges at $`u_*`$ fixes $`p,v,J_p`$. At this $`p`$ there are only subpower groups in the cell, and again the middle label fixes the selected edge up to subpowers. Thus the multiplicity is also $`\lesssim P^j`$.
* At $`u_*`$ alone the count is $`\lesssim P^{j+\rho}`$, by choosing its unrestricted edge and then any selected edge at $`v`$. At a prescribed $`q`$ this improves to $`\lesssim P^{j+t}`$.

Keep a dyadic multiplicity scale $`P^b`$ retaining the full exponent of the total count with repetitions, using $`b`$ afresh for this exponent. Then $`0\le b\le\min(\Delta,j)`$.
The resulting graph, denoted by $`Q`$, has $`\asymp_*P^{s+J-b}`$ merged edges. Its degrees are bounded up to subpowers by $`P^{j_Q}`$ and $`P^{\rho_Q}`$ on the left and right respectively, with

```math
j_Q=a+\Delta-b,\qquad \rho_Q=J-b.
```

These bounds are attained on average since $`s'+j_Q=s+\rho_Q=s+J-b`$. The multiplicity at a fixed right label is $`\lesssim P^{j+t-b}`$ by the last bound above. Thus this multiplicity saves a power by $`\rho>t`$, and $`j_Q\ge a\ge J-2\omega>0`$, $`\rho_Q\ge\rho`$.

## 3. Edges returning to the middle

Use a second graph $`B`$ on the same finer cells, going back to the old middle vertices $`u`$. Each group from §1 gives just one edge. Use all groups of the retained cells, independently of the cuts on the edges in $`Q`$. The label is $`p`$, and the branch before rounding is exactly $`-z`$, so

```math
p w-u=-z+O(P^{o(1)}/T).
```

This graph has $`\asymp_*P^{s+J-a}`$ edges. The degree upper exponents are

```math
j_B=\Delta,\qquad \rho_B=J-a,
```

since at one $`u`$ each group uses $`\asymp_*P^a`$ of its $`\lesssim P^J`$ legs. Again $`s'+j_B=s+\rho_B=s+J-a`$. At a fixed label the left multiplicity is subpower by §1. The same holds on the right for a fixed label and branch, which specify the group there. At given $`u,p`$ the legs number $`\lesssim P^{j+t}`$ by the old right multiplicity. Thus the edge multiplicity there is $`\lesssim P^{j+t-a}`$, saving a power against $`P^{\rho_B}`$, and $`\rho_B\ge \rho`$ since $`a\le j`$.

In either graph we may prune low degrees separately so that every vertex in use attains the stated degree exponent. The upper bounds on the vertex counts with the displayed identities permit iterative pruning with sufficiently small thresholds up to subpowers. Both sides preserve their count exponents $`s',s`$.

## 4. Choosing the graph for a second count

For $`F\in\{Q,B\}`$ put $`g_F=2(j_F+\rho_F)-s'`$. Then

```math
\begin{aligned}
  g_Q&=3a+3\Delta-4b+J-s,\\
  g_B&=3\Delta+J-a-s,\\
  \max(g_Q,g_B)&\ge (3g_Q+g_B)/4\\
  &=2a+3(\Delta-b)+J-s\\
  &\ge 3J-4\omega-s\ge 10-3\beta-20\beta_0-k.
\end{aligned} \tag{23}
```

We used (18) and (21). Choose a maximizing graph, writing $`g'`$ for the maximum. Its left degree exponent is positive. In fact the only issue would be $`\Delta=0`$ for $`B`$, in which case $`b=0`$ and $`g_Q-g_B=4a>0`$.

Apply [Candidates](../active-lifts/candidates.md#1-the-records) a second time with this graph in both roles. Its proof uses only the stated degree hypotheses, equations with integral branches and local counts, with resolutions $`T',T`$ in place of $`T,X`$. The degree identity there is automatic in a single graph. The rank comparisons are

```math
g'\ge 7-23\beta_0>.10,\qquad
g'-(2+\beta-k)\ge 8-24\beta_0>0,
```

by $`k+\beta\le 3+\beta_0`$ from (4) and (23). Indeed $`T'\asymp_*P^{k+4-\beta}`$ so the exponent of $`P^6/T'`$ is $`2+\beta-k`$, and $`P^4/T'`$ saves a power as well. The size $`W'`$ for this count satisfies

```math
\frac{(W')^2}{T'}\lesssim P^{4-k+\beta-2g'}
  \lesssim P^{k-16+7\beta+40\beta_0}
  \lesssim P^{47\beta_0-13}\lesssim P^{1.10}.
```

Here $`k+7\beta\le3+7\beta_0`$ by (4). Both right exponents are at least $`\rho>.70>2(.10)`$. Thus [Candidates §§3–4](../active-lifts/candidates.md#3-candidates-at-one-vertex) yields one rational per right vertex of height at most $`P^7`$ meeting the prescribed branch congruence at $`\gtrsim P^{s+\rho_F}`$ edges.

## 5. Restoring the assignments

If $`F=B`$, the value at $`u`$ is congruent to $`z\bmod p`$ on the assigned edges. It therefore matches every leg in each corresponding group by (17). There are $`\gtrsim P^{s+\rho_B+a}=P^{s+J}`$ such matches. They give $`\gtrsim P^s`$ middle vertices each with one value matching $`\gtrsim P^J`$ legs. This gives (19) by [High degree §2](dense.md#2-using-one-graph-in-both-roles).

If $`F=Q`$, denote the assigned value at $`u_*`$ by $`u_*^\circ`$, so $`u_*^\circ\equiv-I'\bmod q`$ on the assigned edges. Restore all the copies of these edges. This gives $`\gtrsim P^{s+\rho_Q+b}=P^{s+J}`$ legs. Given the old edge with label $`p`$ at $`u_*`$, return to $`v`$ with value

```math
f=p u_*^\circ-J_p.
```

By (22), for the other edge of each restored leg we have

```math
f\equiv-p I'-J_p\equiv-I\bmod q. \tag{24}
```

There are $`\lesssim P^{s+j}`$ choices of the old edge at $`u_*`$, each accounting for $`\lesssim P^\rho`$ legs. Keep $`\gtrsim P^{s+j}`$ such edges with $`\gtrsim P^\rho`$ legs each. At $`v`$ each resulting $`f`$ satisfies (24) on $`\gtrsim P^\rho`$ incident edges, since a pair of old edges determines a leg.

There are only subpower many such popular values at one $`v`$. Indeed two different values have only subpower many common matches by their nonzero cross determinant and the fixed-branch bound. For $`M`$ popular values and total $`S`$ matches, Cauchy–Schwarz gives $`S^2\lesssim P^\rho(S+M^2)`$, while $`S\gtrsim M P^\rho`$. This proves the assertion. Select a most frequent $`f=v^\circ`$ at each $`v`$ among the values returned from $`u_*`$. This retains $`\gtrsim P^{s+j}`$ old edges with $`p u_*^\circ-v^\circ=J_p`$. Omit edges where $`p`$ divides the denominator of $`u_*^\circ`$, losing only subpower many per left vertex by the old label bound and polynomial height. We then have $`v^\circ\equiv-J_p\bmod p`$ as well. This is (19) since both old roles use the same graph, with rational heights below $`P^{12}`$. The contradiction in [High degree §1](dense.md#1-systems-of-paired-rows) finishes the proof.
