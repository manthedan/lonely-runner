# Repair with an unbounded tail of speeds

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

## 1. Statement

Take sets $`V_N`$ of at most $`N`$ distinct positive integers. Suppose

```math
\Pr_t(\|vt\|>1/N\text{ for all }v\in V_N)\to0,\qquad
  \lim_{C\to\infty}\limsup_{N\to\infty}|V_N\setminus[1,CN]|/N=0. \tag{1}
```

Here $`t`$ is uniform modulo one, and the norm is distance to the nearest integer. These are almost coverage and tightness. For clarity, tightness need not imply a fixed bound on the largest speed divided by $`N`$.

**Theorem.** Suppose on every subsequence with weak limit

```math
\frac1N\sum_{v\in V_N}\delta_{v/N}\ \longrightarrow\ F(x)\,dx
```

there is some $`\gamma>0`$ with

```math
\int_1^\infty x\log^{1+\gamma}(2+x)F(x)\,dx<\infty. \tag{2}
```

Then for **every** $`T_N\to\infty`$ there are sets of positive integers $`W_N`$ with

```math
V_N\cap[1,NT_N]\subseteq W_N\subseteq[1,NT_N],\qquad
|W_N\mathbin{\triangle} V_N|=o(N),\qquad
\max_t\min_{w\in W_N}\|wt\|<1/N
```

for all sufficiently large $`N`$.

**Stronger form.** In place of (2) it suffices that every limiting profile satisfy

```math
\sum_{j\ge0}\left(\int_{2^j}^{2^{j+1}} xF(x)\,dx\right)^{1/2}<\infty.
```

The [adaptive proof](weighted.md) uses a different price for each range of speeds and counts primitive columns more heavily when their vertical coordinate is small. This covers some profiles for which every logarithmically weighted first moment diverges.

Weak limits are available after extraction by (1), and $`0\le F\le1`$ by comparison with full intervals. For instance a uniform bound on $`N^{-1}\sum_{v\in V_N}(v/N)^{1+\alpha}`$ for some $`\alpha>0`$ suffices by truncation. Even that example allows adding or removing $`o(N)`$ arbitrary speeds to obtain lists satisfying (1) and (2), subject to the size bound. The hypotheses concern limiting mass. The same theorem applies after dividing all speeds by a common integer and restoring it. Adjoining the discarded speeds at the end if desired gives a strict cover containing the original list.

Under a fixed bound $`CN`$ the [elementary removal proof](../primitive-removal/README.md) has the stronger conclusion that every addition can be made within the same bound. The cost $`o(N)`$ leaves a question about the exact budget in both results. The moment hypothesis here is used in controlling all the large returns at once.

## 2. Organization

Suppose there is a sequence on which repair inside $`[1,NT_N]`$ requires at least $`\epsilon N`$ additions, for fixed $`0<\epsilon<1`$. Restrict $`V_N`$ to this interval, which does not change (1) or any limiting $`F`$. Extract with limit $`F`$ and fix $`\gamma>0`$ from (2). Put

```math
w(x)=(1+x)\log^{1+\gamma/2}(2+x).
```

The [input construction](input.md) gives a probability law on lattice bases marked by residue and polynomial data. It can be singular with respect to the usual law of these bases. The crucial information is a bound on the **sum** of the distributions of the horizontal data over all primitive vectors in the open strip. This bound is a constant times

```math
w(x)\,dx\,dJ\,d\nu,
```

where $`J`$ is a profinite integer and $`\nu`$ is the probability law of the one-variable polynomial data. At these vectors there is positive conditional probability of missing all the relevant multiples.

The [perturbation](perturb.md) gives absolutely continuous approximations. It keeps the bound on the sum uniformly even when the dimension of the space of polynomial data grows. The real deformation narrows the original strip at bounded distances. A second estimate handles the new vectors allowed far away. The [final comparison](comparison.md) uses (2) to control the resulting sums. On one hand there must be a hit with probability one under every approximation. On the other, the original law gives strictly positive probability of no hits. The estimates show these are incompatible.

We use the [horizontal transport construction](../shifted-diagonal/transport.md#1-reading-a-horizontal-index) for the original grid. All coefficient and lattice laws here are taken on subsequences as there. No hypothesis on residues, joint selection patterns or uniformity norms of $`V_N`$ is imposed.

## 3. Checks

Run the following with Python 3.10 or newer.

```sh
python3 -IB check_moment.py
python3 -IB check_weighted.py
```

The checks test finite instances of the bounds. They do not establish the limiting result.
