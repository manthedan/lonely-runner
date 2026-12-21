# A grid alternative for arbitrary speeds

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

In an almost cover, suppose a fixed number of grids of length $`O(N)`$ account for slightly less than half the speed budget or more. We prove that one of the given steps suffices for almost coverage after arbitrarily slowly growing relaxations. The other speeds can have arbitrary size and arithmetic structure. The result also uses the actual lengths of the winning intervals when these give a stronger bound.

Write

```math
p_N(U)=\Pr_{t\in\mathbb R/\mathbb Z}
\big(\|vt\|>1/N\ \text{for all }v\in U\big)
```

with uniform time and distance to the nearest integer. Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers, with $`p_N(V)\to0`$ as $`N\to\infty`$. This is an almost cover. At each rational center $`n/v`$ keep only the least speed giving it in $`V`$, which wins that center. Let $`\omega_v`$ be the fraction of centers won by $`v`$ and put

```math
M_V(E)=\frac2N\sum_{v\in E}\omega_v\le 2|E|/N.
```

This is the sum of the lengths of the winning intervals of $`E`$ in the original election. Write $`g[L]`$ for $`\{gj:1\le j\le L,\ j\in\mathbb N\}`$.

## 1. The grid alternative

For a positive integer step $`g=g_N`$ put

```math
D_g(C)=\{v\in V:v\le CNg,\ g/\gcd(g,v)\le C\}.
```

This is the part of the list on rational multiples of $`g`$ of bounded denominator and linear size when measured in units of $`g`$. Call two steps separated if $`\max(g,h)/\gcd(g,h)\to\infty`$.

**Theorem A.** There is an absolute $`\delta>0`$ with the following property. Partition

```math
V=W\sqcup\bigsqcup_i U_i
```

into a remainder and finitely or countably many classes with pairwise separated steps $`g_i`$. Assume the following conditions.

1. Each class has limiting density $`\rho_i=\lim |U_i|/N`$ and is tight at its step, meaning

```math
\lim_{C\to\infty}\limsup_N |U_i\setminus D_{g_i}(C)|/N=0.
```

The family is tight as well, meaning $`\lim_{K\to\infty}\limsup_N\sum_{i>K}|U_i|/N=0`$.
2. For every fixed $`i`$ and $`C`$, we have $`|W\cap D_{g_i}(C)|=o(N)`$.

Then at least one of these conclusions holds.

* There is an $`i`$ with $`\rho_i>.51`$ and $`p_N(U_i)\to0`$.
* $`\liminf_N M_V(W)\ge1+2\delta`$. In particular $`\liminf_N |W|/N\ge1/2+\delta`$.

One sufficient condition for assumption 2 is additive energy $`E_+(W)=o(N^3)`$, where the energy counts ordered solutions of $`w_1+w_2=w_3+w_4`$ in $`W`$. Indeed $`D_{g_i}(C)`$ lies on one grid of length $`O_C(N)`$ by clearing the bounded denominators, so a subset of size $`\gg N`$ would have energy $`\gg N^3`$ by Cauchy–Schwarz. The theorem needs no lower bound on the reduced heights of pairs of speeds.

For instance, take arbitrary subsets of separated grids $`g_i[C_iN]`$, with $`C_i`$ any fixed finite constants, and an additive-energy $`o(N^3)`$ remainder. If the remainder has winning mass at most $`1+\delta`$, then one of the original subsets already almost covers, allowing its index to vary with $`N`$ if the densities do not converge. Only tightness of the tail is required. This follows by extracting limits on any subsequence. To see the statement about the index, minimize uncovered measure at each $`N`$ over the subsets, of which only finitely many are nonempty.

## 2. A finite family given in advance

**Theorem B.** Take arbitrary positive integer steps $`g_1,\ldots,g_k`$ with $`k`$ fixed. Separation is unnecessary. Suppose for a fixed $`C`$ the complement

```math
E=V\setminus\bigcup_{i=1}^k D_{g_i}(C)
```

satisfies $`\limsup M_V(E)\le1+\delta`$. For every $`R_N\to\infty`$ and every sequence of positive integers $`L_N`$ eventually divisible by each fixed positive integer, we have

```math
\min_{1\le i\le k}
p_N\left(\{v\in V:v\le R_N N g_i,\
  g_i/\gcd(g_i,L_N)\mid v\}\right)
  \longrightarrow0. \tag{1}
```

Thus one can use a step from the given family. In particular the hypothesis holds if all but at most $`(1/2+\delta/2+o(1))N`$ speeds belong to $`\bigcup_i g_i[CN]`$. Both parameters in (1) may grow arbitrarily slowly subject to the stated conditions.

An equivalent qualitative consequence is that for each $`\epsilon>0`$ some fixed $`C'`$ suffices to give $`\min_i p_N(D_{g_i}(C'))\le\epsilon`$ for all sufficiently large $`N`$. Indeed the sets in (1) lie inside $`D_{g_i}(\max(R_N,L_N))`$, and one may diagonalize with arbitrarily slow parameters. Conversely every fixed $`D_{g_i}(C')`$ is eventually included in the corresponding set in (1).

In (1) the largest speed divided by the displayed common divisor is at most $`R_N L_N N`$. For any prescribed divergent factor $`T_N`$ one can choose $`R_N L_N\le T_N`$ eventually. This gives an almost-covering sublist of normalized height at most $`NT_N`$ under the finite-family hypothesis.

## 3. Proofs

For Theorem A first suppose all $`\rho_i\le.51`$. By [the absolute hole bound](comparison.md#3-an-absolute-lower-bound-for-the-hole) the event of missing all $`U_i`$ has limiting lower probability at least an absolute $`\gamma_0>0`$. This uses [independence for arbitrary grid selections](../grid-independence/README.md). Apply [the comparison lemma](comparison.md#1-families-of-tests) with $`\gamma_0`$, taking $`2\delta`$ at most its positive gain. Its key input is that the mean count of winners from $`W`$ is unchanged on conditioning on the grid misses at two times. The [first moment proof](moment.md) uses the relative condition on $`W`$ only in excluding coincidences of centers. The [shift argument](shifts.md) deals with the joint tests at several times.

Otherwise fix $`i`$ with $`\rho_i>.51`$. For a fixed sufficiently large integer $`C`$, more than $`.51N`$ speeds in $`U_i`$ are in $`D_{g_i}(C)`$ eventually. Put

```math
Q=g_i/\gcd(g_i,C!),\qquad B=CN g_i.
```

These speeds are multiples of $`Q`$ and do not exceed $`B`$. Apply [simultaneous restrictions](../uniform-turnover/README.md#1-simultaneous-restrictions) to get an almost cover on the speeds

```math
v\le R_N B,\qquad Q/\gcd(Q,L_N)\mid v.
```

For fixed integer values $`R,L`$ these constraints imply $`v\in D_{g_i}(D)`$ for $`D=\max(RC,C!L)`$. At any fixed $`D`$ only $`o(N)`$ speeds outside $`U_i`$ belong to this set. For $`W`$ this is assumed. For any other fixed class use tightness and

```math
|D_{g_i}(D)\cap D_{g_j}(D')|=o_{D,D'}(N).
```

Indeed each set is in a grid through $`O_{D,D'}(N)`$ at a step obtained by division by a bounded factor. The new steps remain separated, and the intersection consists of multiples of their lcm. Sum over a finite prefix and use the tight tail. Taking $`R_N,L_N`$ to grow sufficiently slowly, with factorials for $`L_N`$, therefore leaves only $`o(N)`$ speeds outside $`U_i`$. Deleting them costs $`o(1)`$ in uncovered measure. This proves the first conclusion of Theorem A.

For Theorem B pass to any subsequence. Extract so that each pair of steps is separated or has fixed reduced ratio. Keep a representative of each class of fixed ratios. Each original $`D_{g_i}(C)`$ is contained in $`D_g(C_0)`$ for its representative $`g`$ and a fixed $`C_0`$. This follows by multiplying the bounded rational ratios, and $`k`$ is fixed.

Pass further to have limiting densities of $`D_g(D)`$ at all positive integer $`D`$ for the representatives. Let $`D_N\to\infty`$ sufficiently slowly that $`|D_g(D_N)|/N`$ tends to the increasing limit of these densities for each $`g`$. Also ensure the pairwise intersections at $`D_N`$ have size $`o(N)`$, by the fixed-bound intersection estimate. Assign their union disjointly to the representatives in any order, and let $`W`$ be its complement. This partition meets both hypotheses of Theorem A and $`W\subseteq E`$ eventually. Thus one class alone almost covers. All but $`o(N)`$ members of this class lie in the corresponding set in (1), since every fixed denominator divides $`L_N`$ eventually and the class is tight. The resulting upper bound for the minimum in (1) holds on a further subsequence of each starting subsequence, as required.

## 4. Finite checks

The proofs are analytic. The [finite checks](check_remainder.py) test coincidence counting, prime preimages for retained intervals, the phase classes and the two-time comparison on small cases. Run from this directory with Python 3.10 or newer.

```sh
python3 -IB check_remainder.py
```
