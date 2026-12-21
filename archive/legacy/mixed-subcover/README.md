# An almost cover on a single grid beyond exponent 4/3

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For a nonempty list $`V`$ of at most $`N`$ distinct positive integers put

```math
M(V)=\frac{\max V}{\gcd V},\qquad
p_N(V)=\Pr_\theta(\|v\theta\|>1/N\text{ for every }v\in V).
```

Time $`\theta`$ is uniform modulo one, and $`\|\cdot\|`$ denotes distance to the nearest integer. Write $`a[L]=\{a,2a,\ldots,\lfloor L\rfloor a\}`$ for a positive integer $`a`$. A sequence with $`p_N(V)\to0`$ is an almost cover.

## 1. The theorem

**Theorem.** There is an absolute $`\xi>0`$ with the following property. Suppose $`N\to\infty`$, $`M(V)\le N^{4/3+\xi}`$ and $`p_N(V)\to0`$. For **every** prescribed $`H_N\to\infty`$,

```math
\min_{a\ge1} p_N\big(V\cap a[N H_N]\big)\longrightarrow0.
\tag{1}
```

Equivalently, with the **same** $`\xi`$ for every $`\epsilon>0`$, there are constants $`C,c>0`$ and $`N_0`$ such that

```math
N\ge N_0,\quad M(V)\le N^{4/3+\xi},\quad p_N(V)<c
  \quad\Longrightarrow\quad
p_N(V\cap a[CN])<\epsilon\quad\text{for some }a\ge1.
\tag{2}
```

This strengthens the [fixed linear grid theorem](../relative-grid/README.md#1-statement). The assertion concerns the covering probability of a sublist, with the original $`N`$ throughout. There is no energy hypothesis. The grid can be chosen canonically and simultaneously for every almost-covering sublist, as proved in [§3](README.md#3-a-single-exponent-and-canonical-grids). The constants in (2) are ineffective. A positive measure of times avoiding the original list at the conjectured radius has not been proved.

To see the equivalence, apply (2) at each fixed tolerance. Conversely, failure of (2) at a fixed tolerance supplies a counterexample to (1) at increasing sizes, taking $`C=H_N=j`$, $`c=1/j`$. In (1) the list in the minimum can be divided by $`a`$ to give an almost-covering list of maximum at most $`N H_N`$. Conversely, any almost-covering sublist of reduced maximum at most $`N H_N`$ gives (1) by taking its gcd as the step.

## 2. The limit case

First we prove (1) with the hypothesis $`M(V)\le N^{4/3+o(1)}`$ and consequently (2) with $`\xi`$ allowed to depend on $`\epsilon`$. The converse subsequence argument above uses $`\xi=1/j`$ for this version.

Suppose the left side of (1) is bounded away from zero on a subsequence. Divide by the common gcd of $`V`$, which preserves uniform times under dilation. Every grid for the normalized list scales back to a grid of the same length. All later sublists keep the original $`N`$.

Use [the decomposition and its limiting laws](setup.md). In a minimal almost-covering prefix there are three lists, allowing deletion of intervals with vanishing total winning length.

* $`G`$ consists of the one-dimensional progression classes, including translates. Put $`e=1`$ if there is any hit from $`G`$ and zero otherwise.
* $`P`$ consists of all classes of higher horizontal dimension. Count winning intervals in each class separately and let $`T`$ be their sum.
* $`W`$ is sparse, with additive energy $`o(N^3)`$. Count its internally winning intervals by $`X`$.

We use limiting means $`g=\mathbb E e`$, $`r=\mathbb E T`$, $`m=\mathbb E X`$, and write $`t=r+g`$. Always $`X+T+e\ge1`$ almost surely. The argument proves $`g=1`$.

Suppose $`g<1`$. First $`m\ge1`$ by [prime averaging](setup.md#4-the-sparse-mean). The [boundary inequalities](edges.md) give $`g<3/5`$, justify the necessary displacements by tightness of scaled velocities, and prove $`t>5/9`$. For the last step append $`e`$ to $`T`$ as one additional hit. The defects in the mixed moment identities all have favorable signs in the two-displacement inequalities.

For $`t\ge5/9`$ use the [return-pair prices](../return-pairs/price.md), appending $`e`$ as a deterministic line after conditioning on the one-dimensional factors. Two issues arise at intermediate displacements. The event $`e=1`$ may turn on and off repeatedly, and a product of two sparse counts and a higher-dimensional count is only controlled without conditioning on $`G`$. We give two estimates.

1. [Common intervals](mesh.md) uses the next time with $`e=0`$, sometimes beyond the terminal displacement. A stationary count of the lengths of consecutive runs of ones controls the added cost.
2. [Last sparse departures](impulses.md) groups intermediate steps while $`e=1`$. It isolates the term with two sparse hits and one higher-dimensional hit so that the unconditioned identity suffices.

[The pricing argument](pricing.md) combines these estimates with the integer and profile inequalities of the earlier proof. We add separate lower bounds on the event $`e=1`$ and recompute the global inequalities, keeping the exact changes to the moments. They give a contradiction in the remaining range. This proves $`g=1`$.

Finally $`G`$ is approximable to any tolerance in units of $`N`$ by boundedly many translated progressions of length $`O(N)`$, since each fixed one-dimensional part has such a description. By [the assignment of translates](../affine-subcover/README.md#5-translated-progressions-give-the-required-family) and [Affine reduction, Theorem B](../affine-reduction/README.md#2-transverse-labels), the linear labels in a single factor alone almost cover. As in [the passage back to one grid](../affine-subcover/README.md#4-applying-the-two-time-criterion), the factor is among a fixed finite initial family because it contributes more than $`.51N`$ linear labels. At each fixed assignment bound $`C`$ its zero-layer labels within that bound lie in

```math
\frac{a_0}{\gcd(a_0,C!)}[C\,C!\,N]
```

for an integer step $`a_0`$. Use integer $`C\to\infty`$ sufficiently slowly that $`C\,C!\le H_N`$. Tightness of the assignment gives (1), the desired contradiction.

## 3. A single exponent and canonical grids

Choose once and for all the positive tolerance in the [common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers). By §2 applied at this tolerance there are absolute constants $`\xi,c_0>0`$ and a positive integer $`C_0`$ such that, for all sufficiently large $`N`$,

```math
M(V)\le N^{4/3+\xi},\quad U\subseteq V,\quad p_N(U)<2c_0
  \quad\Longrightarrow\quad
|U\cap a[C_0 N]|>.51N\quad\text{for some integer }a\ge1.
\tag{3}
```

Indeed $`M(U)\le M(V)`$ and any grid sublist below the chosen miss tolerance has more than $`.51N`$ labels by that bound. We take $`2c_0<1`$.

Fix $`V`$ satisfying the height bound. Put

```math
Q=\operatorname{lcm}\{q\ge1:|V\cap q\mathbb Z|>.51N\},
  \quad D=\lceil 50C_0\rceil !,\quad b=Q/\gcd(Q,D),\quad J=b[D C_0 N]
```

with empty lcm equal to one. Every $`a`$ from (3) divides $`Q`$. More than $`.02N`$ terms of $`a[C_0 N]`$ are divisible by any one of the $`q`$ in the lcm, by intersection in $`V`$. Hence $`q/\gcd(q,a)\le50C_0`$, so $`q\mid aD`$ for all of them. Therefore $`b\mid a`$ and $`a/b\le D`$. This proves $`a[C_0N]\subseteq J`$ and

```math
p_N(U)<2c_0\quad\Longrightarrow\quad |U\cap J|>.51N.
\tag{4}
```

This conclusion persists under arbitrary assignments of the covered times. If $`p_N(U)<c_0`$, partition the covered set measurably by assigning each time to any label of $`U`$ that hits. Discard labels assigned measure below $`c_0/N`$. The miss probability is still below $`2c_0`$, so more than $`.51N`$ labels in the same $`J`$ are each assigned at least $`c_0/N`$.

For $`H_N\to\infty`$ put $`k_N`$ maximal with $`k_N!\le\sqrt{H_N}`$ for large $`N`$, and define

```math
b_N'=\frac{b}{\gcd(b,k_N!)},\qquad
s_N(U)=p_N(U\cap b_N'[N H_N]).
```

Uniformly for all these lists and all $`U\subseteq V`$,

```math
p_N(U)\ \ge\
\min\{2c_0,\ .02s_N(U),\ s_N(U)e^{-.98/s_N(U)}\}-o(1),
\tag{5}
```

using zero at $`s_N(U)=0`$. Indeed we may suppose $`p_N(U)<2c_0`$. Apply [quantitative divisor transfer with a height cutoff](../tight-divisor/strength.md#1-keeping-the-heavy-mass) to $`U`$ with $`W=U\cap J`$, divisor $`b`$, bound $`D C_0 N b`$, loss $`k_N!`$ and enlargement $`\sqrt{H_N}/(DC_0)`$. By (4) the outside mass is below $`.98`$. The restricted labels have $`b_N'\mid v`$ and $`v\le\sqrt{H_N}N b\le N H_N b_N'`$. Thus their miss probability is at least $`s_N(U)`$, giving (5) by monotonicity. Uniformity follows by choosing any sequence of violations. This proves (1) with the fixed exponent and the asserted simultaneous version.

## 4. Replaying the checks

Use Python 3.10 or later with assertions enabled, and a C++17 compiler with signed 128-bit integers. From this directory run

    python3 -IB check_edges.py
    python3 -IB check_active.py
    g++ -std=c++17 -O3 check_transfer.cpp -o check_transfer
    ./check_transfer

[Boundary checks](check_edges.py) use rational arithmetic and the [two-displacement data](../coupled-mass/check_coupled.py). [Active-line checks](check_active.py) verify the [additional prices](active.txt). [Global checks](check_transfer.cpp) use the additional prices and the [original data](../return-pairs/certificate.txt). No numerical solver is needed. For the earlier integer, profile and domain checks use [the instructions there](../return-pairs/README.md) and [the two-displacement checks](../coupled-mass/README.md).

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
