# Applying the comparison to a sparse remainder

[Statement and proof index](README.md)

## 1. The simpler choice

Use [the degree set](../many-grids/README.md#2-a-criterion-in-measure)

```math
D_\xi(V)=\{v\in V:
\#\{w\in V\setminus\{v\}:H(v,w)\le N^{1+\xi}\}\ge N^{1-\xi}\}.
```

With the fixed absolute $`\xi`$ of that criterion, on any almost cover failing single-grid concentration, there is a subsequence on which $`A=D_\xi(V)`$ has $`p_N(A)`$ bounded below. Then $`B=V\setminus A`$ satisfies (3), by counting at most $`N^{1-\xi}+1`$ eligible neighbors per label at every height up to $`N^{1+\xi}`$. This suffices for the digit comparison by itself.

## 2. Removing additive structure

There is a stronger choice in which $`B`$ has $`o(N^3)`$ additive energy and every label has many neighbors of intermediate height. Let $`b`$ be the height exponent of [Intermediate pairs](../medium-pairs/README.md#1-the-obstruction). We use its proof below.

Start with a subsequence of almost covers witnessing failure. Thus for some $`H_N\to\infty`$ and some $`\varepsilon>0`$ the minimum of $`p_N(V\cap g[NH_N])`$ over $`g\ge1`$ stays at least $`\varepsilon`$. All sublists inherit this lower bound.

Write

```math
r_v=\frac1{N^2}\#\{(x,y,z)\in V^3:x+y=z+v\}.
```

On a further subsequence take a weak limit of $`N^{-1}\sum_{v\in V}\delta_{r_v}`$ on $`[0,1]`$. Choose $`\kappa_N\downarrow0`$ through positive continuity points of this limit, so slowly that for $`J=\{v\in V:r_v\ge\kappa_N\}`$ the ratio $`|J|/N`$ tends to the limiting mass on $`(0,1]`$. Put $`U=V\setminus J`$, so the additive energy $`E(U)`$ is at most $`\kappa_N N^3=o(N^3)`$.

Every sparse sublist $`W`$, meaning $`E(W)=o(N^3)`$, meets $`J`$ in $`o(N)`$ labels, even on further subsequences. Indeed by the Fourier integral and Hölder, as in the [proof of the uniform criterion](../medium-pairs/README.md#3-the-limit-argument),

```math
N^2\sum_{v\in W}r_v\le E(W)^{1/4}E(V)^{3/4}=o(N^3).
```

Thus $`W`$ contains $`o(N)`$ labels with $`r_v\ge\kappa`$ for any fixed $`\kappa>0`$. The remaining part of $`J`$ has arbitrarily small upper density on taking a sufficiently small continuity point $`\kappa`$.

## 3. Adding labels of low intermediate degree

For each $`\xi>0`$ put

```math
B_\xi=\left\{v\in U\setminus D_\xi(V):
\#\{w\in U:N^{1+\xi}<H(v,w)\le N^b\}\ge \xi N\right\},
  \qquad A_\xi=V\setminus B_\xi.
```

We claim $`\liminf_N p_N(A_\xi)>0`$ for some fixed $`\xi>0`$. Suppose otherwise. Pass diagonally to $`\xi=1/j\to0`$ and lists $`A_\xi`$ which almost cover, with $`N^{-1/j}\to0`$.

Apply the [polynomial reduction](../fixed-height/README.md) to these $`A_\xi`$ and keep an almost-covering sublist in $`G_0[N^{C_0}]`$ for an absolute $`C_0`$. Divide by $`G_0`$. Apply the [limit argument in Intermediate pairs](../medium-pairs/README.md#3-the-limit-argument), in particular its lemma for the pruned sparse list $`W`$. We identify $`W`$ with the corresponding original labels when testing membership or height. Energy and pair heights are unchanged under common division. Delete its $`o(N)`$ labels in $`J`$. The rest lies in $`U`$.

The labels of $`W`$ in $`D_\xi(V)`$ project after division to $`N^{o(1)}`$ grids of length $`N^{1+o(1)}`$, by [the anchor argument](../many-grids/README.md#4-neighbors-and-uniform-thresholds). The anchors may be taken before any deletions. For $`v\in W`$ outside $`D_\xi(V)`$, membership in $`A_\xi`$ now means there are fewer than $`\xi N`$ choices of $`w\in U`$ at the tested intermediate heights. There are at most $`N^{1-\xi}+1`$ at the lower heights. Thus only $`o(N^2)`$ pairs from this remainder to $`W`$ have height at most $`N^b`$.

These are precisely the two hypotheses (4) of the cited lemma. It gives an almost cover on a single grid of length $`NH_N`$. Scaling back contradicts the original lower bound. This proves the claim and yields the stronger split with $`A=A_\xi`$, $`B=B_\xi`$ and a fixed positive lower bound on $`|F|`$.

## 4. Arbitrary sublists in a minimal almost cover

One may first minimize the limiting cardinality divided by $`N`$ among almost-covering sublists of a sequence witnessing failure, allowing passage to subsequences. More precisely take the infimum of attainable limits, and choose a diagonal sequence approaching this infimum with the uncovered probability tending to zero. This is possible by choosing the indices strictly increasing at each stage and retains the failure lower bound. On this new sequence, again denoted $`V`$, for each $`\alpha>0`$ there is a $`\gamma(\alpha)>0`$ with

```math
p_N(V\setminus C)\ge\gamma(\alpha)
  \quad\text{for every }C\subseteq V,\quad |C|\ge\alpha N
```

eventually. Otherwise a further subsequence after deleting such $`C`$ almost covers, with a subsequential size limit smaller by at least $`\alpha`$, a contradiction.

In particular for **any** such $`C`$ satisfying (3), take $`A=V\setminus C`$ and $`B=C`$. The same penalty and digit conclusions follow uniformly in the choice of $`C`$ when (3) is uniform. The cardinality penalty selects a linear number of speeds from $`C`$, all enjoying the prescribed amplification, with the same election in $`V`$. For instance any linear sublist outside a fixed $`D_\xi(V)`$ works, including any such sublist confined to one longer grid.

The $`\xi`$ in §3 gives a linear set of labels having no popular representations at the threshold $`\kappa_N`$, having few low-height neighbors in the entire minimal list and having many intermediate-height neighbors in $`U`$. Thus even after imposing all these restrictions the amplification test applies on any part of positive relative size.
