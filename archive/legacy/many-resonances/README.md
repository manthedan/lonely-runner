# Separated groups with a fixed allowance for other speeds

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The [many-direction theorem](../period-many/README.md) finds a single almost-covering group if the omitted speeds have negligible total winning length. We allow an explicit **fixed positive** amount of winning length outside the groups. If every group has at most $`(1/2-\kappa)N`$ speeds, this forces a positive fraction of the speeds onto one grid of length $`O(N)`$. No assumption is made on the omitted speeds. We also relax the spacing needed to find a single almost-covering group in the negligible case. For a bounded number of groups any fixed positive power in the lcm ratio suffices.

## 1. Statement

Let $`V`$ consist of at most $`N`$ distinct positive integers with

```math
p_N(V)=\Pr_t\big(\|vt\|>1/N\text{ for every }v\in V\big)\longrightarrow0,
```

where $`t`$ is uniform modulo one. At each rational center $`z`$ modulo one with some $`vz\in\mathbb Z`$, elect the smallest such $`v\in V`$. Its winning interval has length $`2/(Nv)`$. Write $`M_V(A)`$ for the sum of these lengths over centers with winner in $`A\subseteq V`$, using the election on $`V`$ throughout. Let $`g[1,L]=\{gj:1\le j\le L,\ j\in\mathbb Z\}`$.

Take disjoint nonempty groups $`W_1,\ldots,W_n`$ in $`V`$ with union $`W`$. Write $`B_i=\max W_i`$ and take rational numbers $`r_i`$ of reduced denominators $`s_i`$. Let

```math
\begin{gathered}
H_{ij}=1+\frac{N\min(B_i,B_j)}{\operatorname{lcm}(s_i,s_j)}
  \quad(i\ne j),\qquad
H_*=\max_i\sum_{j\ne i}H_{ij}.
\end{gathered}
```

Assume for some fixed $`0<\delta<1`$ that

```math
\sum_{i=1}^n\sum_{v\in W_i}\log\operatorname{den}(v r_i)=o(N\log N),
  \qquad H_*\le N^{1-\delta+o(1)}. \tag{1}
```

Here $`\operatorname{den}`$ denotes the positive reduced denominator. All data may vary with $`N`$ and all losses are uniform. In particular $`n\le1+H_*`$.

Use any one of the following bounds. A return family $`P`$ consists of $`n_P`$ groups with distinct $`r_i`$ and a common real $`\theta_P`$. Write $`R_P=1+\max_{i\in P}N B_i|\theta_P-r_i|`$.

* With spacing alone, $`\sum_{i\ne j}H_{ij}\le N^{1-\delta+o(1)}`$.
* In one return family $`P`$, $`n_P R_P\le N^{1-\delta+o(1)}`$. Here $`H_{ij}\le1+2R_P`$ by rational spacing, so the bound on $`H_*`$ is automatic.
* In two return families $`P,Q`$ partitioning the indices, put $`H_{PQ}=\sum_{i\in P,j\in Q}H_{ij}`$ and assume

```math
\max(n_P R_P,n_Q R_Q,\sqrt{n_P R_P H_{PQ}},\sqrt{n_Q R_Q H_{PQ}})
  \le N^{1-\delta+o(1)}.
```

For example, the first case allows $`n^2\le N^{1-\delta}`$ and $`\operatorname{lcm}(s_i,s_j)\ge n^2 N^\delta\min(B_i,B_j)`$. The second allows $`B_i|\theta_P-r_i|\le N^{-\sigma}`$ when $`n\le N^{\sigma-\delta}`$ and $`\delta\le\sigma\le1`$.

**Theorem 1.** Fix $`0<\kappa\le1/10`$ and put $`\lambda=\kappa^2/1000`$. Suppose

```math
\limsup_N\max_i |W_i|/N\le1/2-\kappa,\qquad
  \limsup_N M_V(V\setminus W)\le\lambda. \tag{2}
```

Then for some constant $`C`$ and all sufficiently large $`N`$ there are at most $`C`$ positive integers $`g_\ell`$ with

```math
M_V\left(W\cap\bigcup_\ell g_\ell[1,CN]\right)\ge\lambda. \tag{3}
```

In particular at least $`\lambda N/(2C)`$ speeds are in one of these grids. The constant $`C`$ can be taken to depend only on $`\kappa,\delta`$. We give no effective value for it. The hypotheses with vanishing loss in (1) include exact divisibility of every member by the corresponding $`s_i`$.

For example, if every group has size at most $`2N/5`$, the allowance in (2) is $`1/100000`$ independently of the number of groups. In particular, in an almost cover containing only $`o(N)`$ speeds on any grid of length $`O(N)`$, at least this much winning length must remain outside such groups in the limit. For any fixed $`\kappa`$ in the theorem the analogous lower bound is $`\kappa^2/1000`$.

**Theorem 2.** With the same spacing and order hypotheses, if $`M_V(V\setminus W)\to0`$, then $`\min_i p_N(W_i)\to0`$. No size bound on the individual groups is needed. The [proof for vanishing outside mass](zero.md) uses the mixed estimates below and the cubic inequalities from the many-direction theorem.

## 2. Preparing a residual list

To prove Theorem 1, if (3) fails uniformly for these fixed parameters, choose examples on an increasing sequence of $`N`$ where (3) fails with $`C=C_N\to\infty`$, keeping (1), (2) and $`p_N(V)\to0`$. Indeed one can take $`C_N=j`$ at the $`j`$-th example, using errors at most $`1/j`$ in the hypotheses, including the exponents in (1) and any return conditions.

Remove speeds from $`W`$ as follows, always measuring their winning length with the original election. Repeatedly take the remaining members of any grid of length $`C_N N`$ whose remaining members in $`W`$ have winning length at least $`3/C_N`$. There are fewer than $`C_N`$ steps, since the total mass is at most two. Thus this costs at most $`\lambda`$ by failure of (3). Next delete every speed winning less than a fraction $`\lambda`$ of its own centers, at cost at most $`2\lambda`$. On the remaining list every grid of length $`C_N N`$ contains at most $`3N/(2\lambda C_N)`$ speeds. Finally remove $`o(N)`$ speeds so that $`\operatorname{den}(v r_i)\le N^{o(1)}`$ uniformly on the remaining parts of the groups, by (1). This costs $`o(1)`$.

Apply [the reduction preserving the original winners](../weighted-returns/normalization.md#1-the-reduced-list) to the original $`V`$, with parameter $`\exp((\log\log N)^4)`$. This gives an almost-covering list $`V'`$ and a positive integer $`c`$ with $`cV'\subseteq V`$,

```math
0\le M_{V'}(A)-M_V(cA)\le o(1)\qquad(A\subseteq V')
```

uniformly. Its speeds have the representation

```math
v=S a_v/e_v,\qquad
a_v\le N^{C_*},\quad e_v\le J,\quad
\log S\ll J,\quad 2\le J\le\exp((\log\log N)^4), \tag{4}
```

with positive integer $`S,a_v,e_v`$ and a fixed $`C_*`$.

Keep just the members of $`V'`$ whose images under multiplication by $`c`$ remain in the groups. Their miss probability is at most $`4\lambda+o(1)`$. Indeed the original winning length outside the remaining groups is at most this by (2) and the three deletion costs. In $`V'`$ any hit lies in a winning interval and a miss of the kept speeds requires an omitted winner, up to misses of $`V'`$ itself.

With the induced groups use $`c r_i`$, multiply any return parameters by $`c`$ and recompute the maxima $`B_i`$, which decrease by at least a factor $`c`$. Omit empty groups. This preserves the orders and (1), since the new lcm is the old lcm divided by its gcd with $`c`$. Return estimates persist. The exclusion of a positive fraction on any grid of length $`O(N)`$ persists by pulling the grid back with step multiplied by $`c`$.

Apply [the reduction to large reduced ratios](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) to this kept list. This deletes speeds with total winning length $`o(1)`$ in that list, with the same bound on the extra miss probability. Denote the resulting groups by $`U_i`$, their union by $`U`$, and reuse notation for the rational data. Thus

```math
\begin{aligned}
  p_N(U)&\le4\lambda+o(1),\\
  \#\{(v,w)\in U^2:\max(v,w)/\gcd(v,w)\le DN\}
  &=o_D(N^2)\qquad\text{for every fixed }D>0.
\end{aligned} \tag{5}
```

## 3. Proof by common intervals

At a displacement $`\tau\ge0`$ say that a group persists if one interval of one of its speeds contains both $`t`$ and $`t+\tau`$ on the real line. We count groups that persist. We choose $`\tau`$ by controlling the expected number of original intervals lost, as in [the positive fraction theorem](../positive-grid/basic.md).

1. [Fourier estimates](frequencies.md) extend the frequency calculations of the many-direction theorem to (4) and to common intervals. A square of a truncated divisor sum gives positive majorants.
2. [Common intervals](intervals.md) gives the limiting group counts and mixed moments, including the contribution from arbitrarily many small groups. For some $`s\in[2\kappa,1/5]`$ and the limiting number $`Z`$ of persisting groups we obtain

```math
\Pr(Z=0)\le84\lambda+\frac{21}{40}s^2
  \le\frac{273}{500}s^2.
```

3. [Counting groups](count.md) gives a conflicting lower bound $`\Pr(Z=0)\ge11s^2/20`$. We apply a cubic polynomial both to the whole count and on the event that a largest group fails to persist.

This proves (3).

## 4. Exact certificate

Run [the rational checker](check_groups.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_groups.py
```

The [finite calculation](count.md#4-the-exact-certificate) is used only at $`s=1/5`$.
