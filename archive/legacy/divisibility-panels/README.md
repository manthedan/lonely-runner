# A prime-power restriction on divisibility in almost covers

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take at most $`N`$ distinct positive integer speeds $`V=V_N`$, with no upper bound on their sizes. Put

```math
p_N(V)=\Pr_t\big(\|vt\|>1/N\text{ for every }v\in V\big),
```

where time is uniform modulo one and $`\|\cdot\|`$ is distance to the nearest integer. We call $`p_N(V)\to0`$ almost coverage.

## 1. The theorem

For each $`N`$ choose a probability law on finitely many positive integer divisors $`D`$, with

```math
\sup_{D\text{ in the support}}\ \sum_{\ell\mid D,\ \ell\ \mathrm{prime}}\frac1\ell=o(1).
\tag{1}
```

For example one may choose a random prime tending uniformly to infinity. For a set of labels $`S`$ let $`d(S)=\Pr(D\mid v\text{ for every }v\in S)`$. Say $`a\in(0,1)`$ is a **divisibility frequency** for this sequence of lists if there is such a law with

```math
\sum_{v\in V}|d(\{v\})-a|=o(N),\qquad
\sum_{v,w\in V}|d(\{v,w\})-a^2|=o(N^2).
\tag{2}
```

The law can depend on the whole list. Only one- and two-label tests occur in (2).

**Theorem.** On any almost cover, every divisibility frequency is the reciprocal of a prime power at least three. Moreover, if any frequencies exist, there is **one prime** $`q`$ such that every frequency is $`q^{-j}`$ for some positive integer $`j`$.

For instance, a list with frequency $`1/6`$ has $`\liminf p_N(V)>0`$. One can realize (2) by taking all $`k`$-subsets of $`6k`$ large primes and using the products of the subsets as speeds, with $`N=\binom{6k}{k}`$. Arbitrary extra factors coprime to these primes are allowed if distinctness is preserved. Sample a uniform prime from the collection. Two independent uniform subsets have intersection size of mean $`k/6`$ and variance $`O(k)`$ by sampling without replacement. Thus (2) holds. The theorem also excludes simultaneous frequencies $`1/3`$ and $`1/4`$.

The conditions are restrictive. Even on a sequence without a positive fraction on any grid $`g[1,CN]`$ of fixed linear length, a frequency need not exist. For example one can take $`N`$ distinct primes greater than $`N^2`$. The theorem leaves open both the general [single-grid question](../mixed-subcover/README.md) and the case of a lone frequency $`1/3`$.

## 2. Why prime powers enter

Elect the least speed at each rational center. For $`R>0`$ let $`X_R`$ count the elected intervals hit at radius $`R/N`$, meaning $`|N(vt-n)|\le R`$ with winning numerator $`n`$. Write $`M_R=\mathbb E X_R`$. Fix a law satisfying (1)–(2). We prove the following without assuming almost coverage.

* In any subsequential limit of this finite random set of hits, retaining all the numbers $`d(S)`$ on its subsets, those numbers are $`a^{r(S)}`$ for a simple matroid rank $`r`$. The mean count of ordered independent $`k`$-tuples is $`m^k`$ where $`m=\lim M_R`$. The key is to test hits by divisibility by several independent draws of $`D`$. See [the projection and rank argument](rank.md).
* If $`1/a`$ is not a prime power, the [matroid growth rate theorem](https://arxiv.org/pdf/1410.7676#page=2) forces quadratic growth in rank. We deduce a [subquadratic bound on triangles](growth.md) by repeatedly contracting points and counting mergers of parallel classes.
* Multiplying time by many different primes transports triangles to wider windows. A triangle that had positive probability in a bounded window would contradict the subquadratic bound. The [transport proof](transport.md) needs uniform integrability only for squares of counts.

Consequently when $`1/a`$ is not a prime power, for fixed $`R>0`$ and $`K>0`$,

```math
\limsup_{N\to\infty}
  \left(\mathbb E\big[(X_R)_2\min(K,(X_R-2)_+)\big]-M_R^3\right)\le0,
  \qquad (x)_2=x(x-1).
\tag{3}
```

## 3. Deducing the theorem

First (2) precludes any grid $`g[1,CN]`$ containing a positive fraction of the speeds, with $`C`$ fixed. On such a fraction both the average of the single probabilities and the average of the pair probabilities would equal $`\Pr(D\mid g)+o(1)`$. Indeed if $`D\nmid g`$, any multiple of $`D`$ on the grid has its index divisible by a prime of $`D`$, costing $`o(N)`$ labels by (1). This would give $`a=a^2`$.

By [pruning small reduced pairs](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) we may therefore remove labels costing $`o(1)`$ in original winning mass so that for each fixed $`J`$,

```math
\#\{(v,w):\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
```

on the remaining list. Re-elect the winners there. Condition (2) passes to sublists with $`N`$ unchanged. Almost coverage passes too, since any new miss was either an old miss or covered by a removed original winner. The [one-displacement bound (2)](../short-relations/moments.md#3-proof-of-the-theorem) now forces the left-hand difference in (3) at $`R=1,\ K=13/2`$ to be at least $`8/17-o(1)`$. This proves the prime-power restriction.

To exclude $`a=1/2`$, a draw of $`D`$ divides $`|V|/2+o(N)`$ labels with probability tending to one, in the sense of convergence after division by $`N`$. This follows by computing the first two moments from (2). Take a fixed number $`s`$ of independent draws with $`2^{-s}<1/4`$. Their lcm divides $`2^{-s}|V|+o(N)`$ labels with the same concentration, by raising the containment probabilities to power $`s`$. Fix choices with all these estimates. Each cut removes winning mass at most $`1+o(1)`$, since each label contributes at most $`2/N`$. Apply the [simultaneous projection cuts theorem](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) to these divisors with speed cutoff $`\max V`$. The allowed losses can be chosen coprime to the lcm by (1), taking sufficiently slowly growing factorials. This would give almost coverage on fewer than $`N/3`$ labels, contradicting the union bound.

Finally, the lcm of two independent draws from laws with frequencies $`a,b`$ satisfies (1) and has containment probabilities equal to the products. Thus $`ab`$ is a frequency too. The prime-power restriction on this product proves the common-prime assertion.

## 4. Finite checks

Run the [exact tests](check.py) with assertions enabled.

```sh
python3 -IB check.py
```

The tests check finite examples of the rank and contraction arguments, the projective-plane polynomial and the transport counts. The asymptotic inputs and the growth rate theorem enter through the proofs above.
