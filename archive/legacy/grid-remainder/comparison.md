# When the grids leave a hole

[Main results and proof index](README.md)

## 1. Families of tests

Let $`V`$ be a set of at most $`N`$ positive integer speeds and $`W\subseteq V`$. Write $`M=M_V(W)=2\sum_{v\in W}\omega_v/N`$ for the total length of the intervals won by $`W`$ in the election on $`V`$. Put

```math
F=\{t:\|vt\|>1/N\ \text{for all }v\in V\setminus W\}.
```

Assume $`p_N(V)\to0`$. Suppose $`V\setminus W`$ can be approximated by a finite collection of grids to each fixed tolerance, subject to the following two conditions.

* For each $`\epsilon>0`$, all but at most $`\epsilon N`$ of these speeds can be assigned to a fixed finite number of grids $`g_i[CN]`$, with $`C`$ fixed at this tolerance. The steps may vary with $`N`$.
* For each such step, condition (1) of [the first moment](moment.md#1-setup) holds on $`W`$. Thus for every fixed $`D`$, only $`o_D(N)`$ members of $`W`$ are at most $`DNg_i`$ with $`g_i/\gcd(g_i,v)\le D`$.

It suffices to have these conditions for all sufficiently large $`N`$ at each tolerance. Steps with bounded reduced ratios can be merged on subsequences. Indeed extract so that each pair has fixed reduced ratio or its height tends to infinity. The former condition is an equivalence relation. Replace every class by its gcd, changing the length bounds by fixed factors. The second condition persists because the old steps are bounded multiples of the new ones. This also permits rational multiples with bounded denominators in place of grids, by dividing each step by its gcd with a common denominator.

**Lemma.** For every fixed $`\gamma>0`$ there is a $`\delta(\gamma)>0`$ such that if $`\liminf\Pr(F)\ge\gamma`$ then

```math
\liminf M\ge1+\delta(\gamma).
```

No additive-energy hypothesis is needed.

## 2. Two times

Let $`F_u=F\cap(F-u)`$ for $`u\ge0`$. Write

```math
S(u)=\sum_{v\in W}\omega_v\min(vu,2/N).
```

Let $`Z_u`$ count the intervals won by $`W`$ containing $`t,t+u`$ with the same real lift of their center. Uniformly in $`u\ge0`$ we have

```math
\mathbb E\,1_{F_u}Z_u=(M-S(u))\Pr(F_u)+o(1). \tag{1}
```

Indeed the interval in the scaled error $`N(vt-n)`$ is $`[-1,1-Nvu]`$, interpreted as empty when necessary. Thus $`\mathbb EZ_u=M-S(u)`$. With a fixed finite approximation to $`F`$, the [two-time formula](shifts.md#1-phase-classes) applies after merging steps as above. The change in $`F_u`$ costs at most $`4\epsilon`$ in probability. Since $`Z_u\le Z_0`$ and $`\mathbb E Z_0^2=O(1)`$, it costs $`O(\sqrt\epsilon)`$ in the left side. Send $`\epsilon`$ to zero. The subsequence argument applies to any choice of $`u=u_N`$, giving uniformity.

At a time in $`F`$, except on a set of probability $`o(1)`$, there is a hit from a winner in $`W`$. The least speed sharing a center supplies an interval covering the intervals of every other speed at that center. Taking $`u=0`$ in (1) now gives $`M\ge1-o(1)`$ when $`\liminf\Pr(F)\ge\gamma`$.

Suppose $`M\le1+\delta`$ on a subsequence, where $`\delta>0`$ is fixed and small. On $`F_u`$ both times have a hit from $`W`$ winners except with probability $`o(1)`$ uniformly in $`u`$. When this happens but $`Z_u=0`$, at least two retained intervals change their membership. Write $`K`$ for the number containing exactly one of the two times, counting real lifts. It follows from (1) that

```math
(S(u)-\delta)\Pr(F_u)
  \le\tfrac12\mathbb E_t K(K-1)+o(1). \tag{2}
```

Use [the product estimate for changes](../uniform-turnover/product.md) in the [retained-center convention](../uniform-turnover/weighted.md). The global winner masks on $`W`$ meet its hypotheses. At a center $`n/v`$ a smaller speed competes if it is a multiple of $`v/\gcd(v,n)`$, so retention is nonincreasing under divisibility of the gcd. There is at most one retained interval at each center. Thus, uniformly for positive $`h`$ and $`u`$ averaged on $`[h,2h]`$,

```math
\mathbb E_{u,t}K(K-1)
  \ll S(h)(S(h)^{1/10000}+N^{-1/10000}). \tag{3}
```

Choose a fixed integer $`J>2/\gamma`$ and take $`h>0`$ with $`S(h)=2\delta`$, possible by continuity and $`S(2/N)=M`$. For $`1\le j<J`$ one has $`2\delta\le S(jh)\le2J\delta`$ by monotonicity and concavity. Average (2) at displacement $`ju`$ with $`u`$ uniform on $`[h,2h]`$. The coefficient on the left is at least $`S(jh)/2`$. Applying (3) at $`jh`$ gives

```math
\mathbb E_u\Pr(F_{ju})\ll (2J\delta)^{1/10000}+o(1).
```

On the other hand $`R=\sum_{j=0}^{J-1}1_F(t+ju)`$ satisfies $`R(R-1)\ge2(R-1)`$. Sum over pairs of times and average to get

```math
2(J\gamma-1)\le C J^2(2J\delta)^{1/10000}+o(1)
```

for an absolute $`C`$. This is impossible for sufficiently small $`\delta`$ depending only on $`\gamma`$. This proves the lemma.

## 3. An absolute lower bound for the hole

Here is a sufficient condition for an absolute value of $`\gamma`$. Suppose the parts of $`V\setminus W`$ belong to pairwise separated grid classes with a tight tail as in [the main theorem](README.md#1-the-grid-alternative). Let $`\rho_i`$ be the limiting size of each class divided by $`N`$, and suppose $`\rho_i\le .51`$ for every class. Each class may consist of any number of sublists provided it can itself be approximated up to $`\epsilon N`$ losses in fixed rational multiples of its step through $`C_\epsilon N`$. Use the [common-start measure bound](../uniform-turnover/transfer.md#1-a-common-comparison), with constant $`0<p_*<1`$. Each fixed class has avoidance probability at least $`p_*-o(1)`$ by deleting $`o(N)`$ possible excess labels.

For each fixed prefix the probability of missing it differs by $`o(1)`$ from the product of its classes' miss probabilities. Indeed approximate each of these finitely many classes to arbitrary accuracy by one grid after clearing bounded denominators, and use [independence](../grid-independence/README.md). In that product at most four factors have $`\rho_i\ge1/4`$. For the smaller ones, the limiting lower bounds $`1-2\rho_i`$ from the union bound are at least $`\exp(-4\rho_i)`$. Thus the limiting lower bound for each prefix is at least

```math
\gamma_0=p_*^4 e^{-4}>0.
```

The remaining parts cost at most twice their normalized total mass. Tightness gives $`\liminf\Pr(F)\ge\gamma_0`$ as claimed.
