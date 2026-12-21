# Diffuse speed lists and nested replacements in almost covers

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Replace selected integers $`j\le CN`$ by $`g_j j`$, where the multipliers form a chain under divisibility. The order of the indices is arbitrary. The chain may be as long as the list and may use primes of any size. We prove that if such replacements account for more than a quarter of an almost cover by a fixed positive margin, some short progression of multiples contains a positive fraction of the speeds. This works for any fixed number of these families and for countable families with a tight tail.

Our main estimate bounds the second factorial moment of one list on the event of missing another. The observed list may have unrestricted heights. The list defining the event must be spread out over speed scales and satisfy a condition on how many labels are needed to witness certain greatest common divisors.

## 1. Definitions

All lists consist of distinct positive integers. Let $`N\to\infty`$ and take uniform time $`t\in\mathbb R/\mathbb Z`$. For a list $`S`$ put

```math
F_S(t)=\mathbf1_{\{\|st\|>1/N\ \text{for all }s\in S\}},
  \qquad p_N(S)=\mathbb E F_S.
```

Here the norm is distance to the nearest integer. An almost cover has $`p_N(S)\to0`$. Keep the original $`N`$ throughout, including on sublists.

At each center $`n/v`$ modulo one given by a label $`v\in V`$, the smallest label giving that center wins. Write $`\omega_v`$ for the fraction of numerators modulo $`v`$ that win. Set

```math
M_V(W)=\frac2N\sum_{v\in W}\omega_v,\qquad
m(V)=M_V(V).
```

Thus $`m(V)`$ adds the lengths of the winning intervals. Their union has measure $`1-p_N(V)`$. For $`B>0`$ write $`[B]=\{1,\ldots,\lfloor B\rfloor\}`$.

## 2. Replacements

Call $`S`$ a chain of replacements with bounds $`C,D`$ if each $`s\in S`$ is written $`s=g_s b_s`$ with positive integers such that

* the $`g_s`$ are totally ordered by divisibility,
* $`b_s\le CN`$, and any one value of $`b_s`$ occurs at most $`D`$ times.

Allow unions of finitely many such chains with fixed bounds. Also allow approximation at every tolerance. Precisely, for each $`\epsilon>0`$, all but at most $`\epsilon N`$ labels of $`S`$ must admit a partition into at most $`k_\epsilon`$ chains with bounds $`C_\epsilon,D_\epsilon`$ fixed independently of $`N`$ for all sufficiently large $`N`$.

**Theorem A.** Suppose $`|V|\le N`$, $`p_N(V)\to0`$, and

```math
\sup_{g\ge1}|V\cap g[CN]|=o_C(N)
  \quad\text{for each fixed }C>0. \tag{1}
```

For every $`S\subset V`$ admitting the indicated approximation,

```math
\boxed{\displaystyle
  \liminf M_V(V\setminus S)\ge\frac32,\qquad
  \limsup |S|/N\le\frac14.} \tag{2}
```

The other speeds are unrestricted. In particular, if at least $`(1/4+\delta)N`$ labels admit such an approximation for fixed $`\delta>0`$, then for some fixed $`C`$ and all sufficiently large $`N`$, a grid $`g[CN]`$ contains at least $`N/C`$ members of $`V`$. This follows by diagonalization if the latter conclusion fails.

For a fixed number of chains with fixed bounds the last assertion holds uniformly for all large $`N`$ and sufficiently small $`p_N(V)`$, with constants depending only on those bounds, the number of chains and $`\delta`$. The proof is by the same sequential contradiction. For example it applies when each multiplier is a primorial and the assigned indices are distinct in $`[N]`$. A separate conclusion in [Examples](examples.md) treats a list almost entirely assembled from one chain, allowing unlimited index multiplicity there.

## 3. The general condition

A list $`S`$ is diffuse in speed if

```math
\sup_{B>0}|S\cap[B,2B]|=o(N). \tag{3}
```

This also gives the estimate with $`[B,CB]`$ for any fixed $`C>1`$. Write $`\nu_p`$ for the prime valuation. For a finite set $`\mathcal P`$ of primes let $`r(S,\mathcal P)`$ be the maximum size $`a`$ of an array of distinct labels $`s_1,\ldots,s_a\in S`$ and distinct $`p_1,\ldots,p_a\in\mathcal P`$ with

```math
\nu_{p_i}(s_i)<\nu_{p_i}(s_l)\qquad (l\ne i). \tag{4}
```

Use zero for an empty array. For nonempty $`S,\mathcal P`$ the maximum is at least one. Equivalently it bounds the size of every inclusion-minimal subcollection witnessing the gcd on $`\mathcal P`$ of any nonempty sublist of $`S`$. Indeed each essential label has a prime with a unique minimum, and any array in (4) is minimal for its own minima.

Use dyadic blocks $`P=2^j`$ and allow arbitrary fixed sets $`\mathcal P_j`$ of primes in $`[P,2P)`$, possibly empty. The condition we need is that for some such choice

```math
\sum_j\sum_{p\in\mathcal P_j}\frac1p=\infty,
  \qquad
  \lim_{\substack{j\to\infty\\\mathcal P_j\ne\varnothing}}
  \limsup_{N\to\infty}
  \frac1N\min_{\substack{S'\subseteq S\\r(S',\mathcal P_j)\le P^{1-\eta}}}
|S\setminus S'|=0
  \quad\text{for some }0<\eta<1. \tag{5}
```

The sublist may depend on the block. We first fix the primes, then let $`N`$ tend to infinity. We also prove the following more general form of Theorem A.

**Theorem B.** Under the hypotheses on $`V`$ in Theorem A, (2) holds for any $`S\subseteq V`$ satisfying (3) and (5).

The proof of [Theorem A from Theorem B](examples.md#1-chains) uses only counting. The [speed-scale theorem](../scale-mass/README.md) already gives an upper bound of $`0.47`$ in (2) under (3) alone. Here the argument also gives a lower bound on the original winning mass of the complement.

## 4. Pair estimates given a missed list

Let $`|S|,|V|\le N`$ and suppose $`S`$ satisfies (3) and (5). Take $`U\subseteq V`$ satisfying

```math
\#\{(v,w)\in U^2:\max(v,w)/\gcd(v,w)\le J N\}
  =o_J(N^2)\quad (J>0\ \text{fixed}). \tag{6}
```

For any family $`\mathcal R`$ of ordered pairs of different labels in $`U`$, use the winning numerators of $`V`$. For a pair $`(v,w)\in\mathcal R`$ let $`Y_{vw}`$ indicate two such winning hits with

```math
N(vt-n_v)\in I_{vw},\qquad N(wt-n_w)\in J_{vw},
```

where both intervals lie in a fixed $`[-K,K]`$. The choice of intervals may vary with the pair and $`N`$. For large $`N`$ the numerator at each speed is unique at a fixed real lift of $`t`$. The winning centers are distinct. Put $`Y=\sum_{\mathcal R}Y_{vw}`$.

**Theorem C.** In this setting

```math
\boxed{\displaystyle
  \mathbb E[Y F_S]\le e^{-m(S)}\mathbb E Y+o(1),\qquad
  \mathbb E Y=\frac1{N^2}\sum_{\mathcal R}
  \omega_v\omega_w|I_{vw}|\,|J_{vw}|+o(1).} \tag{7}
```

Under (3) alone, $`p_N(S)=e^{-m(S)}+o(1)`$. The conditional upper bound is one-sided, and the lists may even intersect. We need no almost covering, energy bound, restriction on shared centers, or separation between the speeds of $`U`$ and $`S`$ in (7).

### Proofs

1. [Counts on a diffuse list](void.md) gives the void probability, a first moment on the missed set and uniform control of averages over prime-power translations.
2. [Many dilations](clocks.md) uses a joint Poisson calculation for the misses at prime multiples of time. The number of clocks sharing one point is controlled by (4) after discarding a small common set.
3. [Removing low valuations](erasure.md) partitions the ordered pairs finitely many times, reducing the problem to one with compatible prime valuations.
4. [Lifting the pairs](lifts.md) proves (7) by prime averaging. A bound on the target count gives a bound on the lifted pairs by ordering the valuations. The use of the [uniform tail theorem for distinct returns](../cluster-pairs/README.md#1-the-theorems) avoids a hypothesis on the third moment.
5. [The last speed range](pressure.md) applies the pair theorem to the intervals covering the remaining missed set. This proves Theorem B, with a stronger bound when some of the remaining speeds are much slower.
6. [Examples and limitations](examples.md) proves Theorem A and explains the distinction between a lower bound on additive energy and one that persists after deletions.

These results leave open the unrestricted inverse problem and the Lonely Runner conjecture.

## 5. Reproduction

The finite scripts use Python 3.10 or later with assertions enabled.

```sh
for f in check_*.py
do
    echo "$f"
    python3 -IB "$f" || exit 1
done
```

The checks exercise the arithmetic identities used by the proofs. They do not verify the limiting arguments.
