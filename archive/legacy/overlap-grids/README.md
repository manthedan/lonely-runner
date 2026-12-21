# Almost coverage on three overlapping grids forces additive energy

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For a set of at most $`N`$ distinct positive integer speeds write

```math
\begin{aligned}
  p_N(V)&=\Pr_{t\bmod 1}(\|vt\|>1/N\text{ for every }v\in V),\\
  E(V)&=\#\{(a,b,c,d)\in V^4:a+b=c+d\}.
\end{aligned}
```

Use uniform time and positive integer steps $`g`$, with $`g[L]=\{gk:1\le k\le L,\ k\in\mathbb N\}`$.

## 1. Statement

**Theorem.** There are absolute $`c,\eta>0`$ such that for all sufficiently large $`N`$, if all but at most $`cN`$ members of $`V`$ lie in

```math
g_0[N^{4/3+\eta}]\ \cup\ g_1[N^{4/3+\eta}]\ \cup\ g_2[N^{4/3+\eta}],
```

then $`p_N(V)\ge c`$ or $`E(V)\ge cN^3`$. One can require the energy lower bound on the intersection with a single one of the three grids, with an adjusted constant.

The steps can have arbitrary heights and common factors. In particular no separation or multiplicity condition is imposed on the overlaps. The result does not exclude almost covers of high additive energy and does not prove that one grid suffices for almost coverage.

We prove the sequential version. Suppose $`p_N(V)\to0`$, $`E(V)=o(N^3)`$, and the grids have lengths $`N^{4/3+o(1)}`$ with $`o(N)`$ exceptions. Such exceptions can be dropped by the union bound. A list of energy $`o(N^3)`$ will be called sparse. A bounded union of sparse lists is sparse, by the triangle inequality for the $`L^4`$ norm of the exponential sums, taking disjoint sublists first. Thus a contradiction also proves the single-intersection version, by taking putative counterexamples with $`c,\eta\downarrow0`$.

We use [the argument with separate projections](../three-masks/README.md) with two changes. We assign the speeds in order of remaining **raw common mass**. This guarantees a single-count estimate in one direction between every pair. For the reverse direction, the cost of the speeds belonging to both grids is bounded by the difference of two common masses. The final bound [uses no simultaneous triple estimate on the three distinct families](balance.md).

## 2. Preparing the grids

Pass to an almost-covering sublist on a grid of fixed polynomial length by [the polynomial reduction](../fixed-height/README.md) and divide out its step $`b`$. A speed $`gk`$ divisible by $`b`$ becomes a multiple of $`g/\gcd(g,b)`$ with index at most $`k`$. Thus the new list remains on three grids of the original length bound. Sparsity and misses are preserved under division. Use only nonempty grids, duplicating one if necessary. Their steps are now polynomially bounded.

By [pruning](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), deleting speeds of total winning length $`o(1)`$, arrange that

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \quad(J>0\text{ fixed}). \tag{1}
```

Indeed no $`g[CN]`$ with fixed $`C`$ contains a positive fraction of the list in units of $`N`$, by sparsity and Cauchy–Schwarz on pair sums.

We may assume $`|V|=N`$ at this stage by adding speeds in one of the grids, extending its length to at least $`\lceil N^{4/3}\rceil`$. To check this, pick the required number uniformly without replacement from its first $`\lceil N^{4/3}\rceil`$ positions excluding existing labels. The new set has expected energy $`O(N^{8/3}+N^2)`$. Quadruples with four distinct indices contribute $`O((N^{4/3})^3 (N/N^{4/3})^4)`$ and those with a repetition cost $`O(N^2)`$ in any realization. For any fixed polynomially bounded $`v`$ there are at most $`JN^{1+o(1)}`$ labels $`w`$ with pair height at most $`JN`$, since $`\gcd(v,w)`$ divides $`v`$ and $`w/\gcd(v,w)\le JN`$. Thus the expected number of new pairs in (1) is $`o(N^2)`$, also when both labels are added. By diagonal choice take a realization giving sparsity and (1) simultaneously for each fixed $`J`$. Adding speeds preserves almost coverage.

We enlarge each grid by a subpower factor in length, also allowing its step to decrease. Let $`D_N=N^{o(1)}`$ be the integer of [the projection corollary](../projected-hits/cuts.md). For an original step $`g`$ and length $`L`$ use nested sets

```math
C_r=\{v\in V:\ g_r\mid v,\ v\le B_r\},\qquad
g_r=g/\gcd(g,D_N^r),\quad B_r=gL(\log N)^r.
```

Take $`0\le r\le J_N`$ with $`J_N\to\infty`$ sufficiently slowly that $`(D_N\log N)^{J_N}=N^{o(1)}`$. For each grid choose $`r<J_N`$ with $`|C_{r+1}\setminus C_r|=o(N)`$. Delete the union of these three differences and restrict all sets to the survivors. We still have $`N-o(N)`$ labels. Call the three chosen sets $`C`$ with parameters $`G=g_r,B=B_r`$ their enlarged grids. Each has $`B/G\le N^{4/3+o(1)}`$. Each surviving label outside such a set satisfies

```math
G/\gcd(G,D_N)\nmid v\quad\text{or}\quad v>B\log N. \tag{2}
```

## 3. Conditioning in one direction

An inside family is any subset of one enlarged grid. Use its own election of the least speed at each rational center. Its counts and events involving a fixed finite number of displacements are measurable in $`Gt\bmod 1`$. This holds also for raw interval changes. Boolean combinations of the tests in [the last-departure argument](../three-masks/mesh.md) have $`O(NB)`$ boundary points at fixed mesh size, since one speed $`v`$ contributes $`O(v)`$ boundaries at each test.

Take an outside sublist satisfying (2), with any winner masks of an election on a containing list, and let $`Z`$ be a single count as in [the marginal laws](../three-masks/README.md#2-single-counts-and-marginal-laws). Then for any such inside event $`A`$,

```math
\mathbb E[Z 1_A]=\mathbb E Z\,\Pr(A)+o(1). \tag{3}
```

Split the outside list by (2). For the divisibility failure use [the projection corollary](../projected-hits/cuts.md) with the inside residue. For the remaining labels use [the fast-speed estimate](../relative-grid/outer.md#2-faster-speeds) with the inside boundary bound. Specifically, smooth the outside count at radius $`r=1/(NB\sqrt{\log N})`$. This costs $`o(1)`$ against the inside event since the boundary neighborhood has measure $`O(1/\sqrt{\log N})`$ and the count has bounded second moment. The centered upper and lower comparisons of the cited proof now have radii $`r(1\pm O(1/\sqrt{\log N}))`$ and weight $`O(1/\sqrt{\log N})`$ per center, giving concentration. All marks depend on the gcd and have total weight at most one at a center. A later arrival is a bounded scaled interval test at the later time, so translate the inside indicator by the same change of origin. Both arguments are uniform over the displacements at fixed mesh size.

The limiting proportion of labels on each enlarged grid is at most $`1/2`$. Otherwise the outside raw mean is bounded below one by a fixed margin. Pair the outside winner count with the inside miss by (3). Almost coverage forces the enlarged grid itself to almost cover. This contradicts sparsity by [the fixed linear grid theorem](../relative-grid/README.md#1-statement) after dividing its step.

## 4. Ordering the three families

Choose $`\tau`$ by $`\sum_{v\in V}\min(v\tau,2/N)=2/5`$. At each stage choose a remaining enlarged grid maximizing the sum of $`(2/N-v\tau)_+`$ over its unassigned members. Assign them to it. Use all three stages, permitting an empty family. Denote the enlarged grids in the resulting order by $`C_i`$, the assigned families by $`V_i`$, $`i=0,1,2`$. Elect separately in the three families.

Pass to subsequences for joint laws and limits. Write

```math
H_i=\lim\sum_{v\in V_i}(2/N-v\tau)_+,\qquad
s_i=\lim\sum_{v\in V_i}\min(v\tau,2/N).
```

Then $`H_0\ge H_1\ge H_2\ge0`$, $`\sum H_i=8/5`$, $`\sum s_i=2/5`$, $`H_i+s_i\le1`$. For $`i<j`$ the entire later family satisfies (2) relative to the earlier grid. In the opposite direction put $`Y_{ij}=V_i\cap C_j`$. At stage $`i`$ the unassigned members of $`C_j`$ still included both $`Y_{ij}`$ and $`V_j`$. Consequently

```math
\ell_{ij}=\lim\sum_{v\in Y_{ij}}(2/N-v\tau)_+
  \le H_i-H_j. \tag{4}
```

This comparison uses the raw weights before any family election. The [pair and displacement estimates](pairs.md) exploit (3) and (4), and the [final inequality](balance.md) contradicts them.

## 5. Exact check

Run the [integer certificate](check.py) with Python 3.10 or later, assertions enabled.

```sh
python3 -IB check.py
```

The [verification](balance.md#3-verification) ends with 119 leaves including the discarded simplices.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
