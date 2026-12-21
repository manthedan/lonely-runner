# Strict repair under divisibility by moduli with bounded prime exponents

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

This extends [strict repair with divisibility conditions](../divisor-repair/README.md) to moduli with arbitrarily many distinct prime factors. The proof uses a bounded exponent at each prime. In particular every squarefree modulus is allowed.

**Theorem.** Let $`V_N`$ be a set of at most $`N`$ positive integers. Assume almost coverage and tightness,

```math
\Pr_t(\|vt\|>1/N\text{ for every }v\in V_N)\longrightarrow0,
  \qquad
  \lim_{C\to\infty}\limsup_N |V_N\setminus[1,CN]|/N=0,
```

where $`t`$ is uniform modulo one and the norm denotes distance to the nearest integer. Suppose every subsequence has a further subsequence with finite sets $`\mathcal D_j`$ of positive integers, $`j\ge j_0`$, satisfying

```math
\sup_j |\mathcal D_j|<\infty,\qquad
  \sup_{j,\ d\in\mathcal D_j,\ p\text{ prime}}\nu_p(d)<\infty,
  \qquad
\sum_{j\ge j_0}\sum_{d\in\mathcal D_j}\frac{2^j}{d}<\infty.
```

Here $`\nu_p`$ denotes the exponent at $`p`$. Assume on this further subsequence, for every fixed $`j\ge j_0`$,

```math
\#\{v\in V_N:2^j\le v/N<2^{j+1},\ d\nmid v\text{ for all }d\in\mathcal D_j\}=o_j(N).
```

Then for every $`T_N\to\infty`$ there are sets of positive integers $`W_N`$ with

```math
V_N\cap[1,NT_N]\subseteq W_N\subseteq[1,NT_N],\qquad
|W_N\mathbin{\triangle} V_N|=o(N),\qquad
\max_t\min_{w\in W_N}\|wt\|<1/N
```

for all sufficiently large $`N`$.

For example put $`P_j=\prod_{p\le\sqrt j}p`$ and take $`d_j=P_j q_j`$ with a prime $`q_j`$ comparable to $`2^j j^{3/2}/P_j`$. For large $`j`$ these are squarefree and have unboundedly many distinct prime factors. Existence follows from [elementary prime bounds](../divisor-repair/transversal.md#1-elementary-counts) since $`\log P_j=O(\sqrt j)`$. Allowing all their multiples in the respective shells gives limiting masses comparable to $`j^{-3/2}`$, which are summable while their square roots are not. This example compares tail conditions alone.

## 1. Setup

Suppose by contradiction that at least $`\epsilon N`$ new labels below the cutoff are required on a subsequence, and take horizontal limits. Use [the ordinary and singular input laws](../remote-repair/proof.md), with weight $`(1+x)^{-2}`$ for primitive active columns, and the additional reservations in [the row change](choice.md). In its notation $`T`$ is a large dyadic integer, $`D=D(T)>T^{12}`$ and $`J_{\max}=D+\lceil2\log T\rceil`$. Use the changed row law there and the resulting [estimate for high columns](count.md), based partly on [a rectangle count](rectangle.md).

For each stage perform the [coefficient and real changes](../remote-repair/proof.md#4-changing-the-law) with parameters

```math
\eta=\frac1{100T},\qquad \tau=2^{-D},
  \qquad x'=a x+\beta y,\qquad y'=y/a+u x',
```

where $`1-2\eta\le a\le1-\eta`$, $`|\beta|\le\eta\delta/8`$, $`|u|\le\tau`$, and $`\delta=\epsilon/16`$. Use independent uniform parameters and the coefficient change at stage $`T`$, independent also of the changed row given all original data. The joint changed law is absolutely continuous, since the row conditions at each stage affect only finitely many primes and finite digits, and the real widths are positive.

Almost surely under the changed law some primitive column $`c`$ has

```math
x'_c>0,\qquad m=L(x'_c,J'_c,Z'_c)<\infty,\qquad |m y'_c|<1. \tag{1}
```

Here $`L`$ records the first prefix of multiples on which a selection is certain. Its **last** multiplier has positive conditional selection probability. Indeed the probability of no earlier selection was strictly positive and becomes zero on including this multiplier. Thus at the column $`v=m c`$ the single-label probability $`G(x'_v,J'_v,Z'_v)`$ is positive. By the original hypothesis, the horizontal marking input and absolute continuity, this requires $`d\mid J'_v`$ for some modulus of shell $`j`$ whenever $`x'_v`$ belongs to a sufficiently high shell $`j`$.

## 2. The cost of large positions

Suppose $`H/2\le x'_v<H`$ with $`H=2^{j+1}`$ in such a shell, and $`|y'_v|<1`$. Then $`|y_v|\le a(1+\tau H)`$. If $`j<D/2`$ this is less than one, and if $`D/2\le j<J_{\max}`$ it is less than $`10T^2`$. Also $`0<x_v<2H`$ for large $`T`$ by the formula for $`x'_v`$. Therefore [the high column estimate (6)](count.md) applies.

For $`j\ge J_{\max}`$ condition on everything except $`u`$. For any modulus $`d`$ of this shell the columns with $`d\mid J'_v`$ form a sublattice of index $`d`$. All candidates lie in

```math
|x_v|\le 2H,\qquad |y_v|\le 2\tau H.
```

If the lattice points of this rectangle span dimension two, their number is $`O(\tau H^2/d)`$. Indeed triangulate their convex hull using all the points, with every nondegenerate triangle of area at least $`d/2`$. Each candidate requires $`u`$ in an interval of length at most $`4/H`$. If instead all points lie on one line, the centers $`-y_v/(a x'_v)`$ of those intervals are identical. This gives a single interval of length at most $`4/H`$ irrespective of the number of multiples. Thus the total probability per shell and modulus is

```math
O(H/d+1/(\tau H)).
```

The first terms are summable and the second sum from $`J_{\max}`$ on is $`O(T^{-2})`$. Combining these estimates, (1) with $`x'_v`$ above any fixed sufficiently large cutoff has probability tending to zero as the cutoff tends to infinity after $`T`$.

## 3. The distribution of a single changed index

In a fixed original compact window $`0<x_c\le R,\ |y_c|<1`$ and for a primitive column $`c`$, the distribution of $`J'_c`$ given the original data is dominated by

```math
C_R W_T(J')\,d\mu_{J_c,M}(J'), \tag{2}
```

where $`\mu_{J_c,M}`$ is the uniform law on $`J_c+M\widehat{\mathbb Z}`$ and

```math
W_T(J)=4^{\#\{p:T<p\le T^4,\ p\mid J\}}
\prod_{p>T^4,\ p\mid J}
  \left(1+\frac{C_1(1+\log p)^2}p\right).
```

One may choose $`C_1`$ absolute, and the $`L^2`$ norms of $`W_T`$ for additive Haar probability are uniformly bounded by the elementary estimates

```math
\sum_{T<p\le T^4}1/p=O(1),\qquad
\sum_p (1+\log p)^2/p^2<\infty.
```

Indeed at the retained primes the subsequent digits project uniformly. For $`T<p\le T^4`$ outside $`M`$ apply [the unit argument](../divisor-repair/divisor.md#4-the-cost-on-a-single-horizontal-index). Partition by the set of these primes dividing the output. On this set the paired exclusions cost at most a factor two per prime by [the conditioning estimate](choice.md#5-paired-exclusions). The initial exclusions themselves also cost at most two per prime for divisibility, before using higher digits. This accounts for the base four in the first factor of $`W_T`$. On the remaining primes of this range the projection is uniform on units by independent unit scalings of each row, which preserve every exclusion. The corresponding factor $`\prod_{T<p\le T^4}(1-1/p)^{-1}`$ is bounded.

At $`p>T^4`$ we have independence and only the exclusions involving the very short vertical coordinates. If $`s_p`$ directions are excluded, and the direction annihilating $`c`$ is available, the probability of $`p\mid J'_c`$ equals $`1/(p+1-s_p)`$. On that event subsequent digits are uniform. The relative density on units is at most $`(1-1/p^2)^{-1}`$ and that on multiples of $`p`$ is at most $`1+C_1(1+\log p)^2/p`$, as required. When the annihilator is excluded, the density on units is $`(1-1/p)^{-1}`$. We check that the product of these latter costs is bounded, uniformly in the stage.

Use the dyadic blocks $`I\le j<2I`$ of the second rule of [individual exclusions](choice.md#4-initial-changes-at-individual-primes). There is at most one ordinary primitive vector $`c_*`$ involved per block. Its determinant with $`c`$ is nonzero for large $`T`$ since the reservations exclude such a short vertical coordinate in our compact window. Its absolute value is at most

```math
R+2^{4BT+(\log(2I))^3}.
```

For $`c`$ to have excluded annihilator due to that block, $`p`$ must divide this determinant. The sum of reciprocals of these affected primes is therefore at most

```math
O_{R,B}\left((T+(\log(2I))^3)
\min(T^{-4},2^{-\sqrt{\log I}})\right).
```

This is bounded even after summing over all dyadic $`I`$. For example use the geometric mean of the two bounds inside the minimum and sum the resulting convergent series in $`\log I`$. This proves (2) as stated.

## 4. Bounded positions

For (1) with $`m x'_c`$ bounded, $`|m y_c|<1`$ for all sufficiently large $`T`$ as in §2. The gap around the original vertical axis ensures $`x_c>0`$ and $`x'_c\le x_c\le2x'_c`$. Thus these old roots are active in a fixed compact window. Here we can repeat the [compact comparison](../divisor-repair/divisor.md#6-the-comparison) verbatim. In detail, the law of the old active roots weighted by $`(1+x_c)^{-2}`$ is dominated by a fixed multiple of $`d\sigma`$. In the changed law use (2) and the usual coefficient kernel, both preserving their reference probabilities after pulling the factor $`C_R W_T`$ outside at the output. Integration in the real coordinate then costs a fixed factor by the near-identity contraction. The new weighted marginal on this window is consequently bounded by $`O_R(W_T(J))\,d\sigma`$.

In particular the indicators of first forced hits for bounded $`m`$ have uniformly small approximation errors when approximated by continuous functions in $`L^2(d\sigma)`$ on compact windows. The multipliers here are bounded in terms of the window for $`m x'_c`$ since the original gap gives $`x'_c\ge\delta/2`$. Each fixed projection of the change tends to the identity. In the original law the event $`L(x_c,J_c,Z_c)=m`$ with $`|m y_c|<1`$ is null by the missing-time input comparison. Therefore the bounded positions contribute probability tending to zero. With §2 this contradicts (1), proving the theorem.

## 5. Finite checks

Run the [illustrative checks](check_factors.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_factors.py
```

These tests check the local density formula for prime powers with missing directions, the exact average on complete first-coordinate progressions, conditioning on overlapping prime pairs and the partial inclusion-exclusion bounds. The proofs above are written arguments and have no formal verification.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
