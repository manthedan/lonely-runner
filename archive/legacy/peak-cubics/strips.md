# Counting coefficient triples in several covers

[Main results and proof index](README.md)

Keep the [records and notation](README.md#1-statement) with the coefficient groups of the [bridge lemma](bridge.md). Write $`N=H^n`$ with $`n>2`$ and $`R=NH^\beta`$. For this chapter use positions $`i=1,2,3`$, with lists $`U_i`$.

## 1. A common step and length

Suppose all three lists have covers by translates of $`q[-L,L]`$ for the same positive integers $`q,L`$. Assume polynomial bounds for $`q,L`$. Write

```math
M=\max(q,R/L).
```

Take bounds $`H^{\eta_i+o(1)}`$ on the numbers of translates in each role. Put $`\eta_1<1`$, without any ordering requirement on the other exponents. Then

```math
1\lesssim
  \frac{H^{1+\eta_1}}{M}
\prod_{i=2,3}\left(1+\sqrt{H^{1+\eta_i}/N}\right), \tag{S1}
```

and with $`k`$ as in the bridge lemma we have

```math
H^k\lesssim H^{3+\eta_1+\eta_2+\eta_3}/M. \tag{S2}
```

Use the [strip argument](../strip-covers/README.md#2-assigning-the-three-lists-to-cells). Assign a single cell to each label from the covers, so within a cell all labels are congruent modulo $`q`$ and differ by at most $`2qL`$. Use the coefficient groups of the bridge lemma, which carry weight $`\gtrsim N^2`$. The [residue pruning (3)](../strip-covers/README.md#2-assigning-the-three-lists-to-cells) in the two positions $`2,3`$ is valid with these assignments and keeps a large family. Its cost bound is uniform at each fixed pair of labels before using their opposite coefficients.

For each triple of cells take the span of its remaining coefficient triples. [Ranks at most two](../strip-covers/README.md#3-ranks-at-most-two) cost $`\lesssim H^{\eta_1-1}`$ at each fixed pair in positions $`2,3`$, since only the cells of $`U_1`$ are summed.
Hence weight $`\gtrsim N^2`$ remains in rank three. In particular there must still be $`\gtrsim H^k`$ distinct signed triples, by the upper weight $`\lesssim N^2/H^k`$ per triple.

By [the rank three count](../strip-covers/README.md#4-rank-three) each cell triple of rank three uses $`\lesssim H^3/M`$ coefficient triples. The constant factor in the real strip width is harmless. This proves (S2). For cells $`A,B`$ in positions $`2,3`$ the same argument gives at most

```math
\lesssim Q(A)Q(B),\qquad Q(A)=\sqrt{|A|+|A|^2/H}
```

solutions at each coefficient triple and fixed first cell. Since $`\sum_{A\text{ in }U_i} Q(A)\lesssim\sqrt{N H^{\eta_i}}+N/\sqrt H`$ by Cauchy–Schwarz, and each record costs $`\lesssim1/H`$, summing proves (S1).

## 2. Two lists containing long sections

Suppose for some polynomially bounded $`q\ge1`$ and fixed $`0\le\gamma<1`$ the difference sets of two lists, say $`U_1,U_2`$, each contain $`\gtrsim L`$ elements of

```math
q[1,L],\qquad L\asymp_* N/H^\gamma.
```

We show this is impossible when $`\beta>3/2`$. For each of the two lists a maximal disjoint packing as in [strip covers, Corollary 2](../strip-covers/README.md#1-statement) gives a cover by $`\lesssim H^\gamma`$ translates of $`q[-L,L]`$. In particular one translate for each contains $`\gtrsim L`$ labels of that list.

Choose a signed coefficient triple $`(a,b,c)`$ from the bridge lemma with $`(c,q)\lesssim1`$. Indeed for any fixed $`\epsilon>0`$, triples with $`(c,q)>N^\epsilon`$ cost negligible weight by summing the opposite divisor bound over divisors of $`q`$, then one may send $`\epsilon`$ slowly to zero.
Use the selected translates for the first two lists to form a subset $`P`$ of $`a\cdot U_1+b\cdot U_2`$ with

```math
|P|\gtrsim H L,\qquad
P-P\subset q[-L',L'],\quad L'\lesssim H L.
```

In fact use all pairs from the two translates. The number of representations of any sum is at most $`\lesssim1+L/H\lesssim L/H`$, since the pair gcd $`(a,b)`$ is subpower and $`L\gtrsim H`$.

By the bridge lemma §1, $`|P+c\cdot U_3|\lesssim NH^{k-1}`$. Take a maximal disjoint family of translates $`P+c z`$ with $`z\in U_3`$. Its size is at most $`\lesssim H^{k-2+\gamma}`$. By maximality every label $`z'`$ in this position satisfies $`c(z'-z)\in P-P`$ at some selected $`z`$. Thus $`z'-z`$ is a multiple of $`q/(q,c)`$ of size $`\lesssim q L`$. Since $`(c,q)\lesssim1`$, the third list has a cover by $`\lesssim H^{k-2+\gamma}`$ translates of $`q[-L,L]`$.

Apply (S1) with $`\eta_1=\eta_2=\gamma`$ and $`\eta_3=k-2+\gamma`$. Since $`M\gtrsim H^{\beta+\gamma}`$, this gives

```math
1\lesssim H^{1-\beta}
  \left(1+H^{(k-1+\gamma-n)/2}\right).
```

This is impossible for $`k\le3,\ \gamma<1,\ n>2,\ \beta>3/2`$.
