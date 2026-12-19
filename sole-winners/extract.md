# Locating a grid with many sole winners

[Statement and proof index](README.md)

## 1. The extraction

In either of the [two settings](inputs.md#1-lists) use

```math
q_v=\frac N2 \Pr\big(v\text{ wins and hits, no other winner hits}\big),
```

where the election and all tests in this display are in $`V`$. In the second setting require also $`e=0`$ and take only $`v\in W`$. The $`q_v`$ are not affected by the partition $`W=A\sqcup B`$.

We claim that for some $`c,\xi>0`$ and all sufficiently large indices there is a grid $`d[N^\beta]`$ containing at least $`cN`$ labels of $`W`$ with $`v\notin D_\xi(V)`$ and $`q_v\ge c`$. We allow the constants to depend on the sequence in the second setting. In the first setting we will obtain uniformity for fixed polynomial exponent.

If the claim fails, take $`\xi_N,c_N\downarrow0`$ on a diagonal where no such grid exists. We can use $`\xi_N=c_N=1/j`$ and choose $`N`$ sufficiently large that $`N^{-1/j}\to0`$. Then

```math
U=\{v\in W\setminus D_{\xi_N}(V):q_v\ge c_N\}
  \quad\text{satisfies}\quad
  \sup_d |U\cap d[N^\beta]|=o(N).
```

The part of $`W`$ in $`D_{\xi_N}(V)`$ lies on $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$ by [the anchor argument](../many-grids/README.md#4-neighbors-and-uniform-thresholds).

Include this part and also the first $`J_N`$ of the [short grid blocks](../grid-blocks/local.md#1-blocks) of $`W`$ in $`A_0`$, for $`J_N`$ tending to infinity sufficiently slowly. Thus $`A_0`$ still lies on $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$. The block property ensures that on every further subsequence, every such single grid meets $`W\setminus A_0`$ in $`o(N)`$ labels. Indeed a violation with fixed positive density would give that lower bound after each fixed number of blocks. This last step accommodates grids whose exponent approaches one more slowly than $`\xi_N`$.

Set $`A_1=U\setminus A_0`$, $`A=A_0\sqcup A_1`$ and $`B=W\setminus A`$. The three list conditions in [the inputs](inputs.md#1-lists) hold. Take the counts there. At finite size the event

```math
e=0,\qquad X=0,\qquad Y=1
```

has probability at most $`(2/N)\sum_{v\in B}q_v+o(1)=o(1)`$. In the first setting we allowed deletion of labels of total original winning mass $`o(1)`$ while preserving the original election. The exceptional probability is at most this mass. In the second setting, when $`e=0`$ the active winners from $`W`$ are exactly the active winners in $`V`$.

In a joint limiting law this is the hypothesis of [Lemma 1](pressure.md), and the [common interval argument](mesh.md) then gives a contradiction. This proves the claim.

For the first setting at fixed polynomial exponent one can start the diagonal even with an additional parameter requiring $`E(V)\le c_N N^3`$ and $`p_N(V)<c_N`$ in place of the limiting assumptions. If no constants work, the resulting sequence satisfies the limiting assumptions and the same contradiction applies. The winning test can be made on all of $`V`$ since exhibiting labels in $`W`$ suffices.

## 2. A list of arbitrary height

For an almost cover of arbitrary height with $`E(V)=o(N^3)`$ take a polynomial-grid almost-covering sublist by [the fixed-height theorem](../fixed-height/README.md). Divide by its grid step and apply the first setting to that list. In the preceding diagonal use $`D_{\xi_N}(V)`$ in the original units before deletion. The anchor argument still puts the survivors after division on $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$, because only the surviving labels must be polynomially bounded. Multiply the final grid step back. Thus for arbitrary height the sole-winner conclusion holds in an almost-covering sublist with the degree test still in the original list. Dividing by a common step preserves all the joint probabilities used for the winner test, since it corresponds to multiplying uniform time by an integer. This argument does not give sole wins against all deleted speeds.

## 3. Simultaneous amplification

Let $`L`$ be the list in which the sole wins are certified, $`R_*`$ the selected labels, and $`S\subseteq R_*`$. Write $`u=|S|/N`$. Test the event $`g_S=1`$ of no elected hit in $`L\setminus S`$ with the election of $`L`$. One can also demand in this event that the structured list $`G`$ has no ordinary hit in the second setting, since that was imposed in $`q_v`$. Let $`\chi_v`$ be the elected hit indicator in $`L`$. Simultaneously for every $`S`$,

```math
\begin{aligned}
  2cu&\le\Pr(g_S=1)\le2u+p_N(L),\\
  \Pr(\chi_v=1\mid g_S=1)
  &\ge\frac2N\frac{c}{2u+p_N(L)}
    \qquad(v\in S).
\end{aligned} \tag{13}
```

Indeed the sole-winner events are disjoint and retained in the new event for every member of $`S`$. The upper bound just counts every possible hit from $`S`$ plus the full miss.

Except for at most $`p_N(L)+2u^2`$ of unconditional measure, each selected time has exactly one active winner from $`S`$. In fact the expected ordered pair count is at most $`4u^2`$ by the [distinct-center pair bound](../divisibility-panels/rank.md#1-sampling-divisors) for two equal scaled radii. This bound is uniform even before taking limits. For comparison, [general conditional amplification](../digit-gaps/README.md#1-amplification-on-a-common-set-of-times) selects a sublist by optimization and needs no sparsity hypothesis.
