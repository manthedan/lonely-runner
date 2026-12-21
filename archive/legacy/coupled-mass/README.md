# Progressions after deleting more than five eighteenths of the speeds

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We improve the fraction in [the structural mass bound](../structured-mass/README.md) from $`19/80`$ to $`5/18`$. The extra information comes from following the two lists separately at two times. We know mixed third moments of the numbers of common, departing and arriving intervals. The joint distribution at a single time is the same for both displacements used in each certificate.

## 1. The result

For a set $`V`$ of distinct positive integers define

```math
\begin{aligned}
  p_N(V)&=\Pr_t(\|vt\|>1/N\text{ for all }v\in V),\\
  H(v,w)&=\max(v,w)/\gcd(v,w),\\
  E(V)&=\#\{(v,w,x,y)\in V^4:v+w=x+y\}.
\end{aligned}
```

Time is uniform modulo one and $`\|\cdot\|`$ denotes distance to the nearest integer. Let $`b_*=2.704189443\ldots`$ be the [five-prime exponent](../three-omissions/README.md#1-weighted-triples).

**Theorem.** Fix $`\mu>b_*`$ and an integer $`k\ge3`$. There are constants $`0<\delta<1/100`$, $`C<\infty`$ and $`N_0`$ with the following property. If $`N\ge N_0`$, $`|V|\le N`$ and $`p_N(V)<\delta`$, at least one of the following holds.

1. There are at least $`\delta N^2`$ ordered pairs from $`V`$ of height at most $`N^{\mu-\delta}`$, and some positive integer $`g`$ satisfies

```math
|V\cap g[1,N^{\mu-\delta}]|
  \ge N\exp(-C\log N/\log\log N).
```

Here $`g[1,L]`$ denotes the positive multiples of $`g`$ up to $`gL`$.
2. Every $`W\subseteq V`$ with $`|V\setminus W|\le(5/18+\delta)N`$ satisfies

```math
E(W)\ge\delta N^3.
```

Each such $`W`$ contains at least $`\delta N^2`$ increasing $`k`$-term arithmetic progressions, with every pair of entries on each progression of height greater than $`N^{\mu-\delta}`$.

One may take $`\mu=2.7042`$. Throughout the proof we use the [five-prime substitutions](../three-omissions/applications.md#1-at-the-endpoint). In the prior mass and cubic estimates the exponent enters through the conditional and mixed moments. The strict margin here suffices for both.

In outcome 2 a bounded union of bounded-rank progressions of volume $`O(N)`$ capturing more than $`5N/18`$ labels follows by repeated use of [the energy criterion](../progressions/README.md#1-separating-the-speeds). As long as at most $`5N/18`$ labels have been taken, the remainder has a further positive fraction in one bounded-rank progression of volume $`O(N)`$. The size of this fraction is uniform since the energy bound is fixed. Here a generalized arithmetic progression is a translate of the image of an integral box under an integer linear map, with rank the number of sides and volume the number of index vectors.

The constants are ineffective. A grid in the first outcome can still be far longer than linear. Neither outcome settles the conjecture.

## 2. The mass bound

As in [the earlier split](../structured-mass/README.md#2-the-mass-bound), suppose first that $`V=W\sqcup S`$ has polynomial height and

```math
p_N(V)\to0,\qquad E(W)=o(N^3),\qquad
\#\{(v,w)\in V^2:H(v,w)<N^{\mu-\eta_N}\}=o(N^2)
```

for some $`\eta_N\to0`$. Suppose that for each fixed $`\epsilon>0`$, all but $`\epsilon N`$ labels of $`S`$ lie in a bounded number of generalized arithmetic progressions of bounded rank and volume $`O(N)`$, with parameters allowed to depend on $`\epsilon`$. It suffices to have such descriptions on further subsequences of each subsequence.

In each list separately, keep only the longest interval at each rational center $`n/v`$ modulo one. It comes from the least speed having that center. Write $`X,T`$ for the retained counts at a uniform time in $`W,S`$, respectively.

**Claim.** Under these hypotheses

```math
\boxed{\liminf_N\mathbb E T>5/9,\qquad
  5/18<\liminf_N |S|/N\le\limsup_N|S|/N<1/2.} \tag{1}
```

The lower bound on size follows from the mean, as each label contributes at most $`2/N`$. The upper bound on size follows from [strictness of the sparse mass](../dilation-mean/README.md#1-the-theorem).

For the first assertion, suppose the structural mean tends to a limit at most $`5/9`$ on a subsequence. [Minimize on speed prefixes](shift.md#1-choosing-a-prefix), staying within this class of examples. On the resulting sequence take joint limits including the means, and now write $`X,T`$ for the limiting counts, $`m,t`$ for their means and $`M=m+t`$. By [the mass argument through (5)](../structured-mass/README.md#2-the-mass-bound),

```math
3/2\le M\le2,\qquad
\mathbb E[X(X-1)(X-2)]\le(2-t)^3-6(m-1)(2-M).
```

The cubic estimate holds also for $`m\le1`$, as is clear from the [underlying upper bound](../conditional-gap/README.md#2-winners-holes-and-a-cubic-upper-bound).

At two times, [the six counts](shift.md#3-the-six-counts) satisfy the mixed moment identities there by the [two selection theorems](../level-pairs/README.md#1-statements). Their endpoint pairs have the law of $`(X,T)`$ and positive total almost surely. [The integer inequalities and parameter comparison](counts.md) give a contradiction, proving (1).

Finally use [the reduction to polynomial height and arbitrary deletions](../structured-mass/README.md#3-arbitrary-heights-and-arbitrary-deletions) verbatim with $`5/18`$ in place of $`19/80`$. Indeed a counterexample sequence would give a deletion of size at most $`(5/18+o(1))N`$ with complement of energy $`o(N^3)`$ in the reduced list. Splitting the deleted set and merging its sparse remainder into the complement gives the situation just excluded, with $`S`$ contained in the deletion.

## 3. Exact checks

Run the [seven certificates](check_coupled.py) with Python 3.10 or later, with assertions enabled.

```sh
python3 -IB check_coupled.py
```

The data are embedded in the checker. It verifies the integer inequalities on a finite box and the signs of the differences needed for the tails. It also checks the Bernstein coefficients on all parameter rectangles. The [verification argument](counts.md#2-checking-all-integer-vectors) explains why these tests suffice.
