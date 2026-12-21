# Shifted patterns on a tight grid

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`A_N`$ be a set of at most $`N`$ distinct positive integers. Assume tightness and almost coverage,

```math
\lim_{C\to\infty}\limsup_N\frac{|A_N\setminus[1,CN]|}N=0,\qquad
\Pr_\theta(\exists k\in A_N:\|k\theta\|\le1/N)\longrightarrow1,
```

where $`\theta`$ is uniform modulo one and $`\|\,\cdot\,\|`$ denotes distance to the integers. As usual we may first discard $`o(N)`$ labels and divide by a common factor. The results below then concern the reduced list.

## 1. The shifted test

Let $`u_N=o(N)`$ be any integers. Use $`1\le j<N`$ and $`s=j/N`$. At $`0\le t\le1`$ say that the test succeeds by $`T`$ if

```math
mj+nu_N\in A_N,\qquad |mt+n|\le s
  \quad\text{for some }1\le m\le T,\ n\in\mathbb Z. \tag{1}
```

**Theorem.** For uniform $`t`$ on $`[0,1]`$,

```math
\lim_{T\to\infty}\limsup_N\frac1N
\sum_{\substack{1\le j<N\\(j,u_N)=1}}
\Pr_t(\text{failure by }T)=0. \tag{2}
```

In particular $`u_N=1`$ tests all $`j`$. A [local consequence](windows.md#1-shrinking-intervals) gives almost coverage near every fixed rational $`a/q`$ even on the shrinking scale $`a/q+x/(qN)`$ with $`x`$ in a compact interval outside $`[-1,1]`$. The bits in (1) are read jointly from the actual set. No equidistribution in residue classes or restriction on which patterns can occur is required.

The following sharper formulation explains the primitive condition. Pass to a subsequence on which $`u_N\to\upsilon`$ in $`\widehat{\mathbb Z}`$. Take $`j`$ uniformly among $`1\le j<N`$ and consider **any** subsequential limit of

```math
\left(j/N,j,\big(1_{A_N}(mj+nu_N)\big)_{m\ge1,\ n\in\mathbb Z}\right)
\ \longrightarrow\ \left(s,\alpha,(b_{m,n})_{m\ge1,\ n\in\mathbb Z}\right)
```

in distribution, using the profinite topology for $`j`$. Then $`s,\alpha`$ are independent uniform variables in $`(0,1),\widehat{\mathbb Z}`$. On the event

```math
E=\{(\alpha,\upsilon)\text{ primitive}\}
  =\{\alpha\not\equiv0\bmod p\text{ at every prime }p\mid\upsilon\}
```

almost surely

```math
[0,1]\ \text{is covered up to a null set by }
\{t:|mt+n|\le s\}\quad (b_{m,n}=1). \tag{3}
```

If $`\Pr(E)=0`$ this assertion is empty. To deduce (2) in all cases, suppose it fails. Choose a violating sequence $`T,N\to\infty`$ and pass to these limits, bounding failure from above by failure at any fixed cutoff with the primitive condition tested only at finitely many primes. These are continuity events after adjoining independent $`t`$, since their boundaries lie in a finite union of null sets $`|mt+n|=s`$. Let the prime and multiplier cutoffs tend to infinity.

## 2. Control of exceptional times

Let $`0<\lambda\le1`$. Assume also

```math
\sup_N\frac1N\sum_{k\in A_N}(k/N)^\lambda<\infty. \tag{4}
```

For $`0<\lambda<1`$, almost surely on $`E`$ the uncovered set in (3) has upper box dimension at most $`1-\lambda`$, if nonempty. For $`\lambda=1`$ a finite set of the displayed intervals almost surely covers **every** $`t`$ on $`E`$. In this case one may replace the probability in (2) by the indicator that some $`t`$ fails by $`T`$.

Indeed write $`f(x,J)\,dx\,dJ`$ for the weak limit on compact boxes of

```math
\frac1N\sum_{k\in A_N}\delta_{(k/N,k)}
```

after further extraction, with $`dJ`$ additive Haar probability on $`\widehat{\mathbb Z}`$. Comparison with the full list of indices gives $`0\le f\le1`$, and $`\int f\le1`$. Condition (4) gives $`\int x^\lambda f<\infty`$ by truncation. The [tail estimate](tail.md#3-position-weight) shows that

```math
\sum_{m\ge1}\ \sum_{n=-m-1}^1 m^{\lambda-1} b_{m,n}
  <\infty
```

almost surely on $`E`$. Only these $`n`$ can contribute.

For $`\lambda<1`$ the $`\delta`$-neighborhood of the uncovered set in $`[0,1]`$ has length at most

```math
\sum_{m\ge1}\sum_{n=-m-1}^1 2\min(\delta,1/m)b_{m,n}
  \ll \delta^\lambda
```

by (3). Indeed its intersection with a covering interval is confined to the endpoint strips. This proves the dimension claim. For $`\lambda=1`$ the union is finite and closed, so (3) gives full coverage. For fixed $`T`$ the event of full coverage is a continuity event in the pattern and $`s`$, except at finitely many thresholds in $`s`$, one for each possible nonempty pattern. This follows by maximizing over $`t`$ the minimum of $`|mt+n|`$ among its present indices. Thus the preceding limiting argument applies also to the stronger version of (2).

## 3. Argument

At bounded height, [a direct progression argument](../rough-grid/transfer.md#1-the-test) gives stronger uniformity in growing residue classes. Here we handle tightness without a fixed cutoff. We use the [single-factor color theorem](../colored-factors/README.md#2-joint-observations), with the [line functions](../scalar-frames/staircase.md#1-line-functions) before any divisibility hypothesis. The proof has three parts.

* [Transport](transport.md) places the joint pattern from the original horizontal indices on the same coefficient spaces as the ordinary random lattice. Only the law of each separate restriction is identified. The transported joint law can be singular.
* [Tail](tail.md) bounds the total expected contributions at large $`m`$ after approximating the second profinite coordinate. The primitive-pair correction at untouched primes is important for an unrestricted profile $`f`$.
* [Comparison](comparison.md) smooths the transported law, uses almost coverage and lets the smoothing vanish. A zero probability of missing along a single line survives transport back to the original array.

## 4. Checks

Run `python3 -IB check_shifted.py` with Python 3.10 or later. The [script](check_shifted.py) checks 9,384 high-prime and 343,312 low-prime residue cells and 50 telescoping identities from the tail argument. It also tests 138,000 time identities, 46,000 common divisors and 42,000 residue weights from the [local applications](windows.md). These checks illustrate the finite calculations.
