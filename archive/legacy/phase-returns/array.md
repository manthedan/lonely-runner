# Several primes together

[Results](README.md) · [Returns](returns.md)

## 1. The array

Use the [array lemma](../phase-lists/windows.md#1-the-array), taking $`H=\log\log T`$ and $`I_*`$ all primes in $`[H^2,T]`$. Thus for a cutoff $`M\le H`$ tending to infinity sufficiently slowly and $`A_0`$ consisting of infinity and the finite primes through $`M`$, remove from $`I_*`$ the following primes $`p`$:
* those belonging to $`J_{A_0}`$,
* those belonging to $`J_\ell`$ for some $`\ell\le\sqrt{2p}`$.

Here $`J_A`$ are the [invariant user lists](../prime-layers/choices.md#1-lists-fixed-throughout-the-process) and $`J_\ell`$ denotes the single-place case. The remaining list is $`I`$. The omissions have reciprocal sum $`o(1)`$ uniformly, by $`|J_A|\le r|A|`$.

With probability tending to one there are primes $`l(p)>M`$ with $`p\in J_{l(p)}`$ such that, for every $`p\in I`$ and every squarefree product $`v`$ of primes of $`I`$ coprime to $`p`$,

```math
\begin{split}
pK_\ell(D_vX)&\subseteq K_\ell(D_{pv}X),\\
[K_\ell(D_{pv}X):pK_\ell(D_vX)]&=\ell^{1_{\{\ell=l(p)\}}}
  \qquad(\text{all finite }\ell).
\end{split} \tag{8}
```

In particular $`l(p)`$ is determined by the comparison at $`v=1`$ on this event. No more than $`r`$ primes have a given value.
**Lemma 3.** For each fixed $`k`$ and $`B\ge1`$, with probability tending to one, simultaneously for every squarefree product $`d`$ of at most $`k`$ primes of $`I`$,

```math
K_\infty(D_d X)=dK_\infty(X),\qquad
|a_B(D_d X)-a_B(X)|=o(1). \tag{9}
```

In this and subsequent high probability events the tolerance may be chosen deterministic.

**Proof.** Throughout these changes the joint low marginal at $`A_0`$ is exactly preserved up to translation and scaling, since every prime used lies outside its invariant list. This gives the real equality. It also gives equality of the overlaps when one omits the tests for membership of differences in the modules at $`\ell>M`$.

We show that the omitted tests on two independent locations cost $`o(1)`$ uniformly. At the starting component the joint tail law is close to Haar probability on a single coset of the product module by tail approximation, with probability tending to one as in [the larger windows proof](../prime-layers/choices.md#2-large-primes-appearing-together).

Use the common parent $`D_D X`$ with $`D=\prod_{p\in I_*}p`$ and the choices in [the array proof](../phase-lists/windows.md#2-a-random-comparison). Take a random set $`A`$ of high places by independent fair coins. At the edge from $`D_vX`$ to $`D_{pv}X`$ in (8), compare their hidden laws on $`A`$ in common coordinates, using a common hidden origin before restricting to the chosen zero labels in the parent. Let $`\Delta_{p,v}(A)`$ be the total variation distance.
We have, simultaneously in $`p,v`$ with probability tending to one,

```math
\mathbb E_A\,1_{\{l(p)\notin A\}}\Delta_{p,v}(A)=o(1). \tag{10}
```

Indeed this is [the single-label comparison (6)](../prime-layers/choices.md#2-large-primes-appearing-together) transferred through other restrictions. The index at label zero of $`p`$ in the parent is the same $`l(p)`$ as in (8). The estimate at this label is simultaneous over $`p`$, by a common uniform translation of the parent. Its log posterior law on every prescribed subset of places is unchanged when conditioning on any other labels in the array, by [posterior invariance](../prime-channels/posteriors.md#2-an-invariant-of-each-label). The total variation here is the integral of $`(1-e^{-W})_+`$ at the conditioned law, with $`W`$ that log posterior ratio. Thus there is no union bound over $`v`$.

For fixed $`d`$ use a chain adjoining its factors one by one. On the event that $`A`$ omits all $`l(p)`$ for $`p\mid d`$ we can sum (10), with total $`o(1)`$ uniform in $`d`$. Off those places the initial and final modules in the common coordinates agree by (8). A point outside the initial tail coset at any other place is detected by $`A`$, while avoiding all the exceptions, with probability at least $`2^{-k-1}`$. Thus the final law stays within the coset off the exceptions with probability $`1-o(1)`$, uniformly.
At each exceptional place the marginal is close to Haar probability on a coset of its module, simultaneously for all places and all restrictions by [the individual comparison](../phase-lists/windows.md#3-the-overlap-statistic). There are at most $`k`$ exceptions per product. Thus two independent samples have their difference in the whole tail module with probability $`1-o(1)`$. This proves (9).

## 2. The upper bound for returns

Here we prove the upper bound in (3) without the frequency identity (1). Fix $`\epsilon>0`$. Require $`a_B>\delta`$ for a small fixed $`\delta>0`$, at arbitrarily small cost. For a fixed integer $`k\ge1`$ work where (8) and (9) hold.

Suppose a row $`w`$ as in (3) has more than $`(1+\epsilon)H`$ returns. There are at least

```math
\prod_{j=0}^{k-1} ((1+\epsilon)H-rj)
```

ordered choices of $`k`$ such primes with distinct places $`l(p)`$. For each resulting product $`d`$ we have

```math
w/d\in\Gamma^*(D_dX). \tag{11}
```

Indeed dividing the new modules by $`d`$ leaves the original modules except at the indicated places. At $`l(p)`$ the new divided module is $`K_{l(p)}(D_pX)/p`$, by adjoining $`p`$ first in (8). The return condition gives integrality there.
The row in (11) has norm at most $`B`$ in the enlarged component by (9), with absolute physical pairing at most $`B/d`$. Also $`a_B(D_d X)\ge\delta/2`$. The probability that such a row exists, at any one prescribed $`d`$, is at most $`C_{B,\delta}/d`$ by [the small pairing estimate](../prime-layers/short.md#2-a-count-in-a-time-interval) applied at $`D_dX`$, whose law is ordinary. The constant is independent of $`k`$. Sum over all prescribed ordered choices in $`I_*`$, allowing them regardless of membership in $`I`$. The expected count is at most

```math
C_{B,\delta}\bigg(\sum_{p\in I_*}1/p\bigg)^k
  \le C_{B,\delta}(H+O(1))^k.
```

The upper limiting probability of the stated excess on the retained event is therefore at most $`C_{B,\delta}(1+\epsilon)^{-k}`$. Send $`k`$ to infinity, then $`\delta`$ to zero. This proves the upper bound.
