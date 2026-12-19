# Selecting blocks and testing actual misses

[Main results and proof index](README.md)

## 1. Sole winners with no structural hit

Use [the grid of sole winners](../all-sole/README.md#1-the-theorem) with a slightly smaller allowed exponent $`B_0<B`$. The strict inequalities in [the choice of exponent](../residual-grid/README.md#1-statements) allow this. We use the following detail of its proof.

There are constants $`\rho,\zeta>0`$, an almost cover $`U\subseteq V`$ on a grid $`g[N^C]`$ for fixed $`C`$, a sparse part $`W\subseteq U`$ with additive energy $`o(N^3)`$, and a set $`A_0\subseteq W\cap d_0[N^{B_0}]`$ with

```math
|A_0|\ge\rho N,\qquad
d_\zeta(v)<N^{1-\zeta}\quad(v\in A_0).
```

On an event of probability at least $`2\rho/N`$ for each $`v\in A_0`$ the sole active elected interval in $`U`$ has label $`v`$ **and no member of $`U\setminus W`$ hits**. Also

```math
\lim_{\lambda\downarrow0}\limsup_N
N^{-1}|\{v\in U:\omega_v<\lambda\}|=0. \tag{6}
```

Indeed in [the reduction to counts](../all-sole/counts.md#2-partition-into-two-sparse-lists) use as the score on each sparse label its sole-win score with the extra requirement $`e=T=0`$. Failure of the asserted grid still gives the same three partition hypotheses by assigning labels with this restricted score at least the chosen threshold to the remainder of the good list, after the short grids have been assigned. In that argument the event used to show (2) there already has $`e=T=0`$. It therefore contributes to precisely this restricted score. The rest of the proof uses only the partition hypotheses, so the same contradiction applies. In the finite lists use the actual absence of hits in the entire complementary list $`G\sqcup P`$, since the contribution of omitted classes tends to zero by their raw means. Condition (6) is the survivor property in [the first reduction](../all-sole/counts.md#1-reduction). Restoring the step preserves these statements, and preserves additive energy.

Thus on a set $`E`$ of probability at least $`2\rho^2`$ every active label of $`U`$ lies in $`W`$, all are at a single center, and the elected label is in $`A_0`$. Indeed any hit gives a winning hit at its center since the longest interval is elected.

## 2. Removing small exceptional sets

Fix the tolerance $`\eta`$ in [the theorem](README.md#1-statement). Apply [the partition](partitions.md#1-the-partition) to the divided speeds $`v/g`$, writing

```math
e_v=\Pr_n\{\kappa(v/g)\ne\kappa(D_{v/g}(n))\}.
```

Take its parameters with

```math
\sum_{v\in U}e_v\le \eta\rho^2 N/100.
```

Remove from $`E`$ all times with any crossing hit, and all times on which a label with $`e_v>\eta/2`$ hits. The first cost is at most $`2\eta\rho^2/100`$ and the second at most $`4\rho^2/100`$, by the raw first moment. All remaining times have every hit in one cell.

Remove times with a hit by a label of $`U`$ with $`\omega_v<\lambda`$ for a sufficiently small fixed $`\lambda>0`$, at cost at most $`\rho^2/10`$ by (6). Also remove times with more than $`M`$ raw hits for a sufficiently large fixed integer $`M`$, at cost at most $`\rho^2/10`$ since their expectation is at most two. Finally

```math
\sum_{v\in W} a_V(v)=o(N^3)
```

by Hölder, as in [the original additive restriction](../residual-grid/README.md#2-a-limit-lemma). Explicitly the sum is bounded by $`E(W)^{1/4} E(V)^{3/4}`$ for additive energies by integration of the respective exponential sums. Remove times hit by labels in $`W`$ with $`a_V(v)`$ above a sufficiently slowly vanishing multiple of $`N^2`$. This costs $`o(1)`$.

On the resulting event, of probability at least $`\rho^2`$, all active labels qualify for the original tests in (1) with suitable constants. For the degree test, let $`v_0\in A_0`$ be the elected speed at the center. For every active $`v`$ the numerator and denominator of $`v/v_0`$ in lowest terms divide $`Q`$. In particular

```math
H(v_0,w)\le Q H(v,w)
```

by multiplying reduced ratios. Thus $`d_{\zeta/2}(v)\le d_\zeta(v_0)+1<N^{1-\zeta/2}`$ eventually. Also $`v`$ is a multiple of $`d=d_0/(d_0,Q)`$, and

```math
v\le Qd_0 N^{B_0}\le dQ^2 N^{B_0}\le dN^B
```

eventually by (4). All these tests are in original units.

## 3. Retaining positive individual contributions

Use a deletion procedure within this event. Take $`\alpha=\rho^2/8`$. For any label hitting on a positive measure below $`\alpha/N`$, discard all those times. For any label elected on a positive measure below $`\alpha/N`$, discard all times of this election. Repeat until neither deletion applies. A label can cause each kind of deletion at most once. The total cost is at most $`2\alpha`$. Ignore null sets throughout.

Take $`R`$ to be the labels hitting on positive measure in the final event and $`A`$ the elected ones on positive measure. Intersect $`R`$ with the partition cells and keep the nonempty intersections $`R_i`$. Write $`E_i`$ for the times retained in that cell. The partition property gives $`R_i\subseteq b_i\{a:a\mid Q\}`$ after restoring $`g`$. Each $`v\in R_i`$ hits on at least $`\alpha/N`$ measure of $`E_i`$. Each $`v\in A\cap R_i`$ is elected on at least this much. Consequently

```math
2|A\cap R_i|/N\ \ge\ \Pr(E_i)
\ \ge\ \alpha |R_i|/(MN).
```

Since the retained events have total probability at least $`\rho^2/2`$, we have $`|R|\ge\rho^2N/4`$. All the asserted lower bounds now follow by choosing $`c>0`$ sufficiently small, independently of $`\eta`$.

## 4. Arbitrary unions of blocks

For a union $`S`$ of selected blocks, the gain $`p_N(U\setminus S)-p_N(U)`$ is exactly the probability that the set of active raw labels of $`U`$ is nonempty and contained in $`S`$. It is at most $`2u`$. A contribution within a single block $`R_i`$ has mass $`m_i`$ and includes $`E_i`$. These contributions are disjoint. Thus their sum has the lower bound in (2) after decreasing $`c`$ if necessary.

If there are two active centers in $`S`$, the raw pair bound of [the partition argument](partitions.md#2-comparing-cells-with-hits) gives cost at most $`2u^2`$. If there is only one active center in $`S`$ yet more than one block is active, some hit in $`S`$ is crossing. Its total cost is at most

```math
\frac2N\sum_{v\in S}e_v\le\eta u.
```

This gives the other upper bound in (2). For $`v\in R_i\subseteq S`$, use its contribution on $`E_i`$ and divide by $`p_N(U\setminus S)\le p_N(U)+2u`$ for the conditional lower bound. The exception to the single-center statement comes only from a full miss or a pair of distinct active centers in $`S`$. All these event arguments refer to ordinary label hits and thus remain valid when the least speed is elected again after a deletion.
