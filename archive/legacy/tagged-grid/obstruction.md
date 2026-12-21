# The triangle obstruction

[Results](README.md) · [Partitions](planes.md)

## 1. A failing sequence

Let an almost cover fail (2) in the [statement](README.md#1-single-grid-theorem). Use a subsequence on which the minimum there stays bounded below at one prescribed $`L_N\to\infty`$. For an original label $`v\in V`$ denote by $`\omega_v`$ the proportion of numerators modulo $`v`$ for which it is the least speed in $`V`$ at the given center. Write

```math
D_\xi(V)=\{v\in V:\#\{w\in V\setminus\{v\}: H(v,w)\le N^{1+\xi}\}
  \ge N^{1-\xi}\}.
```

Use [Middle Band, Products §1](../middle-band/products.md#1-the-sparse-lists). That argument does not use the lower pair exponent of its final theorem. It removes a negligible winning probability and takes an almost-covering sublist with polynomial speed heights after common division. Its mixed case is excluded at arbitrary heights. Consequently on a subsequence we have the following.

* A list $`W`$ of surviving divided labels has $`E_+(W)=o(N^3)`$. Use winners in $`W`$ and shortened symmetric intervals $`|N(vt-n)|\le r_v`$, $`0\le r_v\le1`$. Count ordered triples of winning hits with distinct centers when there are at most $`K`$ enclosing winners at radius $`1/N`$, for fixed $`K`$. Denote this expected measure by $`\mu`$. Let $`\pi`$ be the product measure of the raw single masses $`2r_v/N`$.
* For a product $`Q`$ of three sublists and fixed $`\beta>0`$, letting $`L`$ denote triples with all pair heights greater than $`N^{1+\beta}`$, we have a positive lower bound for $`\mu(Q\cap L)-\pi(Q)`$.
* The original fractions $`\omega_v`$ at surviving labels obey

```math
\lim_{\tau\downarrow0}\limsup_{N\to\infty}
N^{-1}\#\{v\ \text{surviving}:\ \omega_v<\tau\}=0.
```

Use the scores restricted to $`L`$. Their total is bounded by $`K^3`$ and the pair cap is $`K`$. The marks may be taken identically one for the upper bounds. Apply [the partition statement](planes.md#1-partition-statement), using the polynomial heights of $`W`$ and leaving the scoring election unchanged. We get disjoint products obeying O or G with positive excess on their union.

Apply [Middle Band, Products §3](../middle-band/products.md#3-removing-neighbors-of-small-height) on those products. In the two ordinary positions the original vertices in $`D_{\xi}(V)`$ can be omitted at arbitrarily small total loss for sufficiently small fixed $`\xi>0`$. Indeed at $`\xi=\xi_N\downarrow0`$ the divided survivors in this set lie on subpower many grids of near-linear length by sampling anchors in the full list. The ordinary exclusions at a fixed exponent and the subpower product count then give $`o(N)`$ such vertices across those positions. The fixed $`\xi`$ follows by diagonalization and the cap. Omit also the labels with original $`\omega_v<\tau`$ for sufficiently small fixed $`\tau>0`$ in every position using the third property above. Thus for the remaining union $`\mathcal U`$ we still have

```math
\mu(\mathcal U\cap L)>\pi(\mathcal U)+\eta_0
\tag{18}
```

for some fixed $`\eta_0>0`$.

## 2. Moving the lower exponent

Choose absolute $`2.70<B<b<2.702`$ as in [Middle Band, Height](../middle-band/height.md), in particular $`B`$ above its central threshold. Use the preliminary cuts of [Blocks §1](blocks.md#1-the-estimate-for-exact-blocks) at fixed mesh width $`\Delta`$ small enough that rounding all masses costs less than $`\eta_0/10`$. The preliminary comparisons are charged to the rounded product $`\pi'`$ separately on their removed labels, with aggregate additive error $`o(1)`$. We retain a subpower number of blocks with the required band comparisons and $`D_i/G\lesssim1`$.

For some fixed $`11/8<A<B`$ the aggregate expected score on the retained blocks with $`D_*\le N^A`$ is eventually at most their $`\pi'`$-mass plus $`\eta_0/10`$. Otherwise select $`A_j\downarrow11/8`$ and successively larger $`N_j`$ on which this bound fails. Taking only the blocks below the chosen cutoff at each $`N_j`$ gives (5) uniformly. The orders and the exclusion exponent are inherited from the products in (18), and the original cap holds on any such restriction. Proposition 3 contradicts this selection. Thus $`A`$ may depend on the failing sequence, including the fixed excess and product exclusions. The comparison for this $`A`$ only needs the indicated fixed tolerance.

On the blocks $`D_*>N^B`$, use [Middle Band, Height §3](../middle-band/height.md#3-the-upper-cutoff) to bound the score by their raw product mass plus at most $`\eta_0/10`$ for large $`N`$. For clarity, its shortest-relation comparison for length $`>C_{\delta}N`$ uses no exclusions. Its remaining argument uses the central bound at length below $`N`$ by a fixed power and the plane inverse theorem at length $`N^{1+o(1)}`$. The necessary inputs are the pair gap, the pair cap, the top two band comparison, $`D_i/G\lesssim1`$, sparse energy, and the common three-role progression exclusion on the products. Both O and G supply that exclusion, with no upper restriction on $`D_*`$ in this use. The comparison of the product charges is over entire disjoint blocks.

It follows that the family

```math
N^A<D_*\le N^B \tag{19}
```

retains positive score excess over its raw product. Indeed the other charges and the retained product masses are bounded together by $`\pi'(\mathcal U)`$ plus the errors just listed. Choose any fixed $`a_0\in(11/8,A)`$. On (19) all pair heights are in $`[N^{a_0},N^b]`$ with ratios $`N^{o(1)}`$, since they are $`D_*N^{o(1)}`$ uniformly.

By [Middle Band, Height §4](../middle-band/height.md#4-what-remains) the ordered triples witnessing the excess can even be restricted to shortest nonzero relation lengths between $`N^\lambda`$ and $`C N`$ for some $`\lambda>0`$ and fixed $`C`$. This optional strengthening applies since the positive mass at subpower length is excluded by the original caps and sparse labels.

## 3. Uniform constants

Take the vertices used in (19), scaled back to their original units. Their additive energy is $`o(N^3)`$ and their original winning fractions are at least $`\tau`$. The contributing triples each have at least two vertices outside $`D_\xi(V)`$. Pair heights are unchanged by the scaling.

Use [the edge selection and triangle argument](../middle-band/README.md#2-proof-and-a-stronger-form). Each unordered pair across all placements has total score measure $`O_K(N^{-2})`$. Greedily selecting triangles and discarding all triples incident to any of their three edges produces $`\gg N^2`$ edge-disjoint triangles. For each fixed $`\theta>0`$ choose a subinterval of $`[a_0,b]`$ of length at most $`\theta/2`$ carrying the minimum height exponents of $`\gg_\theta N^2`$ of them. All their edges lie in $`[N^{a_0},N^b]\cap[R,RN^\theta]`$ for one $`R`$ at each $`N`$. The graph made of these edges contains $`\gg_\theta N^3`$ triangles by the triangle removal lemma as used there, and no edge has both ends in $`D_\xi(V)`$. Only these edge and vertex conditions are needed on the new triangles.

In fact we have the following stronger version of [Theorem 1](README.md#1-single-grid-theorem). Fix $`\theta,\delta>0`$. For some $`\xi_*,c,C>0`$ and $`11/8<a<b`$ the test giving (1) need only count triangles in each $`[N^a,N^b]\cap[R,RN^\theta]`$ on

```math
\{v\in V:\omega_v\ge c,\
\#\{(x,y,z)\in V^3:x+y=z+v\}<\delta N^2\},
```

with at least two vertices outside $`D_{\xi_*}(V)`$.

Otherwise take a counterexample sequence with $`a=11/8+1/j,\ c=\xi_*=1/j,\ C=j`$ at increasing sizes. This is an almost cover failing (2) at length multiplier $`j`$ along that sequence, since every such grid meets $`V`$ in at most $`.51 N`$ labels, and [the common-start bound](../uniform-turnover/transfer.md#1-a-common-comparison) bounds the miss of any such sublist below by a positive constant.

Apply §§1–2 and the triangle argument above. Eventually $`a<a_0`$, $`c<\tau`$ and $`D_{\xi_*}(V)\subseteq D_\xi(V)`$. All but $`o(N)`$ of the extracted vertices meet the additive condition as well. Indeed, writing $`W_*`$ for their full set, the total number of those solutions with $`v\in W_*`$ is at most

```math
E_+(W_*)^{1/4}E_+(V)^{3/4}=o(N^3)
```

by Fourier inversion and Hölder. Deleting $`o(N)`$ vertices can destroy only $`o(N^3)`$ triangles. This contradicts the test at the interval just selected. Taking, for instance, $`\theta=3`$ and $`\delta=1`$ proves (1) with absolute constants for the unrestricted triangle count.

Finally, if $`g`$ witnesses (1), [the transfer for every sublist](../many-grids/README.md#5-the-same-grid-for-every-sublist) applies since $`|V\setminus g[CN]|<.49N`$. For prescribed $`L_N\to\infty`$, let $`k`$ be maximal with $`k!\le\sqrt{L_N}`$ and put $`b_N=g/(g,k!)`$. Uniformly in $`U\subseteq V`$, for $`s=p_N(U\cap b_N[N L_N])`$ that comparison gives

```math
p_N(U)\ge\min(.02s,\ s\exp(-.98/s))-o(1),
```

with continuous value at $`s=0`$. Thus $`p_N(U)\to0`$ implies $`s\to0`$ using the same grid simultaneously for all such sublists. In particular this proves (2).
