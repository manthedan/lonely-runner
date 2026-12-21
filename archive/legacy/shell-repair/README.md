# Repair at a sequence of resolutions

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

An almost cover can be repaired using a vanishing fraction of extra speeds when the limiting profile has a sufficiently small tail in the sense below. The tail may include mass at arbitrarily high locations with no finite positive moment. The criterion permits two types of mass, measured separately on the same list.

## 1. The condition on heights

For $`j\ge0`$ put $`S_j=[2^j,2^{j+1})`$. Take measurable $`E_j\subseteq S_j`$. For $`k\ge j`$ partition $`S_j`$ into half-open cells $`I`$ of length $`u_{jk}=2^{j-k}`$, using the left endpoint as origin. Define

```math
C_{jk}=\sum_I
\min\left(u_{jk},\frac{|I\cap E_j|}{u_{jk}}\right).
```

We require

```math
\lim_{J\to\infty}\liminf_{k\to\infty}
\sum_{J\le j\le k} C_{jk}=0. \tag{1}
```

In particular $`\sum_j|E_j|<\infty`$, since $`C_{jk}\ge |E_j|`$. The cells chosen for the first alternative may be different at every resolution. No regularity of the sets or their boundaries is assumed.

Outside these sets we use [the adaptive condition](../moment-repair/weighted.md) on the limiting density $`F`$,

```math
\sum_{j\ge0}
  \left(\int_{S_j\setminus E_j}xF(x)\,dx\right)^{1/2}
  <\infty. \tag{2}
```

**Theorem.** Take sets $`V_N`$ of at most $`N`$ positive integers. Assume almost coverage and tightness, namely

```math
\Pr_t(\|vt\|>1/N\text{ for all }v\in V_N)\to0,\qquad
  \lim_{A\to\infty}\limsup_{N\to\infty}
|V_N\setminus[1,AN]|/N=0.
```

Here $`t`$ is uniform modulo one and $`\|\cdot\|`$ is distance to the nearest integer. Suppose for every subsequential weak limit

```math
\frac1N\sum_{v\in V_N}\delta_{v/N}
  \longrightarrow F(x)\,dx
```

there are sets $`E_j`$ satisfying (1) and (2). For every $`T_N\to\infty`$ there are sets of positive integers $`W_N`$ with

```math
V_N\cap[1,NT_N]\subseteq W_N\subseteq[1,NT_N],\qquad
|W_N\mathbin{\triangle} V_N|=o(N),\qquad
\max_t\min_{v\in W_N}\|vt\|<1/N
```

for all sufficiently large $`N`$.

**Stronger form.** Write $`e_j=|E_j|`$. One may use (1) with $`C_{jk}`$ replaced by

```math
\min\left(C_{jk},(2^k e_j^3)^{1/5}\right).
```

For example $`E_j`$ may consist of $`O(2^j)`$ intervals at arbitrary positions, of total length $`o(2^{-2j/3})`$ per shell. See the [argument using repeated differences](differences.md) for this improvement.

The [proof](proof.md) uses the weighted missed-time construction, a [large-return estimate](../remote-repair/remote.md) for the vertical perturbation, and a choice between buying a whole cell and estimating the probability of a perturbed hit there.

## 2. Examples of the height condition

Suppose each $`E_j`$ can be covered up to a null set by intervals $`I_{ji}\subseteq S_j`$ with

```math
\sum_{j,i}|I_{ji}|<\infty,\qquad
  \liminf_{K\to\infty}
  \frac1K\sum_{0\le j\le K}\sum_i\sqrt{|I_{ji}|}=0. \tag{3}
```

Then (1) holds. In particular it suffices to have boundedly many intervals per shell and summable lengths. More generally for $`L_j`$ intervals of total length $`e_j`$, it suffices that $`\sum_j e_j<\infty`$ and $`L_j e_j\to0`$, since $`\sum_i\sqrt{|I_{ji}|}\le\sqrt{L_j e_j}`$.

To prove the implication from (3), one interval of length $`\ell`$ meets cells of total length at most $`\ell+2u_{jk}`$, and its whole second charge is at most $`\ell/u_{jk}`$. By subadditivity,

```math
C_{jk}\le\sum_i\left(
  |I_{ji}|+\min(2u_{jk}, |I_{ji}|/u_{jk})\right).
```

The sum of the minimum over $`k\ge j`$ is $`O(\sqrt{|I_{ji}|})`$ by splitting at $`u_{jk}=\sqrt{|I_{ji}|}`$. Average $`\sum_{J\le j\le k} C_{jk}`$ over $`K/2\le k\le K`$. The upper bound is

```math
\sum_{j\ge J,i}|I_{ji}|+
  O\left(\frac1K\sum_{j\le K,i}\sqrt{|I_{ji}|}\right).
```

Take the lower limit over $`K`$, then let $`J`$ increase. This proves (1).

For example one may take $`F`$ equal to one on an interval of length $`1/j^2`$ at an arbitrary location in each $`S_j`$ for $`j\ge2`$, zero elsewhere above one. The profile has $`\int x^\alpha F(x)\,dx=\infty`$ for every $`\alpha>0`$ and passes (1)–(2). More generally each such length can be split among $`o(j^2)`$ arbitrarily placed intervals. The example concerns the profile tests alone.

## 3. Finite checks

Run the [resolution tests](check_cells.py) and [weighted correlation tests](check_differences.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_cells.py
python3 -IB check_differences.py
```
