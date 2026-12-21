# A common sample of speeds for all short sums

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals in the Lonely Runner problem almost cover the time circle. We find a set of speeds $`T`$ of positive density and a sample of only $`O(\sqrt{\log N})`$ other speeds that can represent **every signed sum of at most $`N`$ terms from $`T`$**. The coefficients can vary with the sum, but each sampled speed has a fixed coefficient bound. These bounds add up to $`O(N)`$. Many disjoint samples work for the same $`T`$, allowing arbitrary deletions even among the target speeds.

## 1. The common samples

Let $`V`$ be a set of at most $`N`$ distinct positive integers. For uniform $`t`$ modulo one and distance $`\|\cdot\|`$ to the nearest integer write

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V).
```

A hit by $`v`$ means $`\|vt\|\le1/N`$. Write $`p_v`$ for the probability that $`v`$ gives the only hit in $`V`$. Such times are called private. For any finite set $`U`$ of integers define

```math
\mathcal B_N(U)=\left\{\sum_{u\in U} n_u u:
n_u\in\mathbb Z,\quad\sum_{u\in U}|n_u|\le N\right\}.
```

**Theorem 1.** For every $`\alpha>0`$ there are $`c,\delta>0`$, $`C<\infty`$ and $`N_0`$ with the following property for $`N\ge N_0`$ and $`p_N(V)<\delta`$. There is a target set $`T\subseteq V`$ satisfying

```math
|T|\ge (.51-\alpha/4)N,\qquad
\sum_{v\in V\setminus T}p_v\le\alpha.
```

There are at least $`\lfloor cN/\sqrt{\log N}\rfloor`$ pairwise disjoint samples $`S_i\subseteq V\setminus T`$. For each sample there are positive integers $`H_{i,s}`$ for $`s\in S_i`$ such that

```math
\begin{aligned}
  |S_i|&\le C\sqrt{\log N},\qquad
    \sum_{s\in S_i} H_{i,s}\le CN,\\
  \mathcal B_N(T)&\subseteq
    \left\{\sum_{s\in S_i}a_s s:
    a_s\in\mathbb Z,\ |a_s|\le H_{i,s}\right\},
    \qquad
    L_i:=\sum_{s\in S_i}H_{i,s}s\le C\sum_{v\in V}v.
\end{aligned}
```

All speeds in the original list may have arbitrary sizes.

After deletion of fewer labels than the number of samples, an entire sample survives. Even if the deleted set includes some of $`T`$, the same sample represents all the original targets. Adding $`L_i`$ gives nonnegative representations with caps $`2H_{i,s}`$. In particular for every $`v\in T`$ the whole progression

```math
L_i+jv,\qquad -N\le j\le N,
```

is obtained this way with the same sample and central term. The translation may vary between samples. By [the private mass bound](../essential/README.md#1-results), for sufficiently small $`\alpha,\delta`$ the total private mass on $`T`$ is bounded below absolutely. This extends the [progression conclusion](../essential/README.md#1-results) for individual private labels to a simultaneous conclusion. It does not prove the Lonely Runner Conjecture.

## 2. Proofs and further results

The [application to almost covers](applications.md) proves Theorem 1 along any sequence with $`p_N(V)\to0`$, with constants along that sequence. The stated uniform version follows by contradiction. Otherwise for one $`\alpha`$ choose failing lists with $`C=j`$, $`c=\delta=1/j`$ and $`N`$ increasing to infinity. The fixed constants for the resulting sequence give the required samples for all large $`j`$.

The application uses [the sampling argument for returns at arbitrary height](../return-orders/sampling.md) on a common sublist of low miss probability. Even after any preliminary deletion of up to $`(b-\epsilon)N`$ speeds from that sublist, a sample of size $`O(\sqrt{\log N})`$ drawn from the rest works for the signed sums of **all remaining speeds**. Here $`b>1/2`$ comes from the return estimate. Successive deletions of whole samples then give Theorem 1.

The main ingredient is an additive statement independent of coverage.

**Theorem 2.** For any fixed $`A\ge1`$, suppose $`U`$ is a nonempty finite set of positive integers with $`\max U/\gcd U\le N^A`$. Then for sufficiently large $`N`$ there is a sample $`S\subseteq U`$ and positive integral caps $`H_s`$ with

```math
|S|\ll_A\log N,\qquad \sum_{s\in S} H_s\ll_A N,\qquad
\mathcal B_N(U)\subseteq
  \left\{\sum_{s\in S} a_s s:a_s\in\mathbb Z,\ |a_s|\le H_s\right\}.
```

There is no additional bound on $`|U|`$.

[The sampling lemma](sample.md) proves Theorem 2 and its refinement given an initial sample with few simultaneous approximate returns. Working modulo the largest speed after normalization, we add tests at successively smaller tolerances. A weighted count of the returns keeps the total of the reciprocal tolerances at $`O(N)`$. Fourier inversion on the cyclic group then gives the representations, and the largest speed handles the final correction in the integers.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_sample.py
python3 -IB check_deletions.py
```

[The sample checks](check_sample.py) cover 73,788 residual minors, 2,880 cyclic convolutions, 818 lists and 34,374 signed sums using fixed small test parameters. [The deletion checks](check_deletions.py) additionally enumerate nonnegative sums on 511 lists and test all 9,109 deletion sets of size below five for a particular family of disjoint samples. These illustrate the integer calculations separately from the limiting proof.
