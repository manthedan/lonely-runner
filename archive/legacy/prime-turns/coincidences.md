# Repeated dual vectors under a change by two primes

[Results](README.md) · [The lattice changes](transport.md)

## 1. The rational subspace obstruction

Use [the family of lattices](transport.md#3-a-common-family-of-extensions), and fix measurable integral bases of the source lattice $`\Gamma`$. Heights below are in these bases. Let $`m`$ be the number of primes in the chosen block. For a rational subspace $`V\subset U`$ write $`V_\ell`$ for the reduction of $`V\cap\Gamma`$ modulo $`\ell`$ inside $`\Gamma/\ell\Gamma`$. It has dimension $`\dim V`$ by saturation.

**Lemma.** Fix $`A>0`$ and $`\delta>0`$. With probability tending to one no nonzero proper rational subspace $`V`$ satisfies all three conditions.
* The Euclidean covolume of $`V\cap\Gamma`$ in its span is at most $`P^A`$.
* For at least $`\delta m`$ of the primes $`p`$ we have $`V_p\subset H_p`$.
* For at least $`\delta m`$ of the primes $`q`$ we have $`T_q\subset V_q`$.

These two sets of primes may overlap. The subspace may use the whole array.

Suppose the contrary with probability bounded below along a subsequence and make a measurable choice by enumeration on that event. Choose a fixed integer $`k>A`$ and sample $`k`$ primes for $`D`$ and $`k`$ for $`Q`$ as in the transfer lemma. With conditional probability bounded below they all fall in the indicated sets. Indeed $`m\to\infty`$ in probability and the draws are uniform without replacement. Thus with probability bounded below these inclusions hold together with (2) of the transfer lemma.

On this event $`\Lambda(D,Q)\cap V`$ contains $`V\cap\Gamma`$ and contains a subgroup of index $`Q`$ over it. For each $`q\mid Q`$ take a lift in $`V\cap\Gamma`$ of a nonzero member of $`T_q`$ and divide it by $`q`$. This belongs to the new lattice and has order $`q`$ modulo the old one. The orders are coprime. Hence the covolume in the subspace is at most $`P^{A-k}`$. There is a nonzero vector of Euclidean size at most $`C_r P^{(A-k)/r}`$ there by the convex body theorem. Indeed a ball of more than the covolume has two points congruent modulo that lattice by integration on a fundamental domain.

The Euclidean and intrinsic norms in the chosen source basis have comparison constants bounded in probability, since the source law is fixed. Also $`Q/D\le2^k`$. Thus a nonzero vector of arbitrarily small intrinsic norm occurs in the target with probability bounded below. This contradicts its fixed law and positive shortest length.

## 2. A deterministic choice of rows

We use this elementary observation. Let $`m`$ rows in $`\mathbb Z^r`$ be indexed by primes $`p\in[P,2P)`$, allowing some to be absent. Suppose for at least $`\delta m`$ present rows $`a_p`$ we have

```math
0<|a_p|\le BP,\qquad
a_p\bmod p\ne0,\qquad \ker(a_p\bmod p)=H_p,
```

and each of these rows annihilates $`T_q`$ modulo $`q`$ for at least $`\delta m`$ primes $`q`$ of the block. Here $`B`$ is fixed. Then for large $`P`$ a forbidden subspace as in §1 exists with $`A=r^2+1`$ and a new positive fraction depending only on $`r,\delta`$.

To see this, take thresholds $`\delta_r=\delta`$, $`\delta_{t-1}=\delta_t\delta^t/(4r)`$ for $`t=r,\ldots,2`$. Choose the least $`t`$ for which some $`t`$-dimensional rational row space $`W`$ contains at least $`\delta_t m`$ of the specified rows. Select $`t`$ of these rows independently with replacement. The expected fraction of common $`q`$ neighbors is at least $`\delta^t`$ by Jensen. The probability of linear dependence is at most $`t\delta_{t-1}/\delta_t`$ if $`t\ge2`$, and zero if $`t=1`$. Indeed condition successively on the previous rows and enlarge their span to dimension $`t-1`$ if necessary. Thus there is a basis of $`W`$ among these rows with at least $`\delta^t m/2`$ common neighbors.

Let $`V`$ be the annihilator of $`W`$. Outside the prime divisors of one nonzero $`t\times t`$ minor of this basis, its reductions have full row rank. There are only $`O_{r,B}(1)`$ such exceptional primes in the block by the bound on that minor. On the remaining common neighbors, $`T_q\subset V_q`$ by dimension, so $`t<r`$. Every specified row in $`W`$ gives $`V_p\subset H_p`$ at its own prime. Finally solve the selected $`t`$ equations by the same minor and clear denominators. This gives $`r-t`$ independent integer vectors in $`V`$ with coordinates $`O_{r,B}(P^t)`$ by Cramer's rule. Their covolume bounds that of $`V\cap\Gamma`$ from above. This proves the observation.

## 3. Nonconcentration in a fixed coordinate

Use a prime pair $`p\ne q`$ of the block. Write $`\Lambda(p,q)^*`$ for the rational rows integral on the lattice in (2). Thus

```math
b\in\Lambda(p,q)^*
\quad\Longleftrightarrow\quad
\begin{cases}
  a=pb\in\Gamma^*,\\
  a\bmod p\ \text{annihilates } H_p,\\
  a\bmod q\ \text{annihilates } T_q.
\end{cases} \tag{3}
```

Indeed the lattice contains $`p\Gamma`$, and modulo it the additional generators are lifts of $`H_p`$ and $`p/q`$ times lifts of $`T_q`$, by CRT.

**Dual assertion.** For every fixed $`B`$,

```math
\mathbb E\,\frac1m\sum_p\max_{\alpha\in\Gamma^*/p\Gamma^*}
  \frac1m\#\{q\ne p:\exists b\in\Lambda(p,q)^*,\
0<\|b\|_*\le B,\ pb\bmod p=\alpha\}
\ \longrightarrow\ 0. \tag{4}
```

First treat $`\alpha=0`$, when $`b\in\Gamma^*`$. The condition at $`q`$ ensures that $`b/q`$ belongs to the dual lattice of the extension $`X_q`$ on the event of the transfer lemma at $`D=1,Q=q`$. Its norm there is at most $`B`$, and its pairing with $`u`$ has absolute value at most $`B/q`$. The probability of such a row tends to zero for a random $`q`$ in the block. In fact that component has the original law. In it finitely many rows have bounded norm and no nonzero rational row kills the drift. This uses rational independence of the drift coordinates from [the direction theorem](../prime-hidden/tubes.md#3-splitting-into-rational-cosets).

For nonzero $`\alpha`$, discard an arbitrarily small probability on which the dual norm bound does not give a chosen fixed Euclidean bound. For each $`p,\alpha`$ there are now only boundedly many possible $`a`$ in (3), since they lie in a ball of radius $`O(p)`$ in a fixed residue class modulo $`p`$. If the maximum in (4) is bounded below at a positive fraction of $`p`$, at each such prime choose one row realizing a fixed positive fraction of the $`q`$. Then §2 and §1 exclude this event with probability tending to one. Boundedness proves (4).

**Primal assertion.** For every fixed $`B`$,

```math
\mathbb E\,\frac1m\sum_q\max_{\alpha\in\Gamma/q\Gamma}
  \frac1m\#\{p\ne q:\exists v\in\Lambda(p,q),\
0<\|v\|\le B,\ qv\bmod q=\alpha\}
\ \longrightarrow\ 0. \tag{5}
```

If $`\alpha=0`$, then $`v\in\Gamma`$ with $`v\bmod p\in H_p`$. Its image $`v/p`$ in the projection at $`p`$ has bounded norm there and $`|L(v/p)|\le B/p`$. The projection has the original law and physical evaluation kills no nonzero element of $`U`$. This excludes the case as before.

Otherwise choose $`c_q=qv`$ nonzero modulo $`q`$ realizing a positive fraction of $`p`$ at a positive fraction of $`q`$, with the same bounded choice argument. Repeat the row selection of §2 in the primal space, now using $`c_q\bmod q`$ spanning $`T_q`$, with neighbors the $`p`$ for which $`c_q\bmod p\in H_p`$. Take $`V`$ to be the span of the selected independent columns. Its dimension is less than $`r`$ by a nonzero minor and the existence of a positive fraction of common neighbors. For each common neighbor outside that minor's divisors, $`V_p\subset H_p`$. Each specified $`q`$ in the span gives $`T_q\subset V_q`$. The selected columns have length $`O(P)`$, enough for the required covolume bound. Again §1 excludes the event.
