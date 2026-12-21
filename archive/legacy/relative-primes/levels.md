# Frequent changes in a prime valuation

[Main results and proof index](README.md)

## 1. The primes to keep

Suppose [Theorem 1](README.md#1-relative-gcds) fails and use [Windows §1](windows.md#1-choosing-one-reference-label) to arrange (5). Write $`L=\log N`$ and, for each prime $`p`$,

```math
g_p=\nu_p(v_0),\qquad
\eta_p=N^{-1}\#\{v:\nu_p(v)\ne g_p\},\qquad
\mathcal F=\{p:\eta_p\ge L^{-3}\}.
```

Then

```math
\sum_p\eta_p\ll L,\quad |\mathcal F|\ll L^4,\quad
  \frac1N\sum_v\sum_p|\nu_p(v)-g_p|\log p\ll L, \tag{6}
```

since the inner sum equals $`\log(A_v B_v)`$. By (4) we may discard all times at which a pair of hits at different centers both have valuations different from $`g_p`$ for some $`p\notin\mathcal F`$. The cost is $`O(\sum_{p\notin\mathcal F}\eta_p^2)=O(L^{-2})`$.

For $`x,y,z`$ in the list put $`u=(x,y)/(x,y,z)`$ and let $`u_{\mathcal F}`$ be its part supported on $`\mathcal F`$. We show that the event of a triple at three different centers with $`d\ge J`$ and $`u_{\mathcal F}\ge N^\delta`$ has probability $`o(1)`$ for every fixed $`\delta>0`$.

## 2. Weighted level sum

Otherwise apply [Windows §2](windows.md#2-a-narrow-event-of-bounded-multiplicity) with label test $`u_{\mathcal F}\ge N^\delta`$ and $`B`$ tending to infinity slowly enough that $`Q=L^{o(1)}`$. Sum over ordered triples of hits at this narrower radius $`T/(QN)`$ with three different centers. We prove

```math
Q^2\mathbb E\left[1_{\{R_{T/Q}\le K\}}
  \sum_{x,y,z}\log u_{\mathcal F}\right]
  \ll_K L/Q+\sqrt Q\, L^{.54}\log L. \tag{7}
```

This is $`o(L)`$, contradicting the transferred lower probability $`\gg Q^{-2}`$.

Fix a prime $`p\in\mathcal F`$. Let $`\rho_{2,e}`$ count ordered pairs of different labels with $`\min(\nu_p(x),\nu_p(y))=e`$, divided by $`N^2`$, and $`\rho_{1,f}`$ count labels $`z`$ with $`\nu_p(z)=f`$, divided by $`N`$. For $`e=f+j`$, $`j\ge1`$, the expected number of triples in (7) with these two levels, restricted to $`R_{T/Q}\le K`$ and multiplied by $`Q^2`$, is

```math
\ll_K \rho_{2,e}\rho_{1,f}/Q+
  \sqrt{Q\rho_{2,e}\rho_{1,f}}\,p^{-.49j}. \tag{8}
```

This is the single-prime bound of [Gcd primes, Levels](../gcd-primes/levels.md), before the summation that uses polynomial height.

For clarity, truncate the pair count at $`K^2`$. Its mean is $`O(\rho_{2,e}/Q^2)`$ by (4), and it is a function of $`p^e t\bmod1`$. Count singles at level $`f`$ only at labels among the first $`K`$ in increasing order of all labels offering their center. All earlier such labels hit as well, so neither operation loses triples on the restricted event. The mean single count is $`O(\rho_{1,f}/Q)`$. Its conditional expectation given $`p^e t\bmod1`$ has variance

```math
\ll_K (\rho_{1,f}/Q)p^{-.98j}.
```

Indeed each allowed reduced denominator supplies all its reduced centers and these project to all reduced centers of the image denominator with constant multiplicity. At an image center all preimage centers differ by multiples of $`p^{-e}`$, with denominator of $`p`$-valuation at most $`f`$. Thus at most $`p^f`$ preimages occur, with at most $`K`$ labels each and weight $`p^{-e}`$ per label, using projected intervals periodized with multiplicity. Apply [Projection cuts (3)](../projection-cuts/scales.md) at exponent $`.02`$ and weight bound $`K p^{-j}`$. Now (8) follows by conditioning the product of counts and using Cauchy.

Multiply (8) by $`j\log p`$ and sum. The first terms cost $`O(L/Q)`$ by the last bound in (6), since $`j\le|\nu_p(x)-g_p|+|\nu_p(y)-g_p|+|\nu_p(z)-g_p|`$. For the second terms

```math
\sum_{f\ge0}\sqrt{\rho_{2,f+j}\rho_{1,f}}
  \ll\sqrt{\eta_p}.
```

Use Cauchy on $`f\ne g_p`$, then for $`f=g_p`$ use $`f+j\ne g_p`$, which forces some change in the pair. Summing $`j`$ geometrically, the remaining cost divided by $`\sqrt Q`$ is at most a constant times

```math
\sum_{p\in\mathcal F}\sqrt{\eta_p}\ p^{-.49}\log p
  \ll \sqrt L\left(\sum_{p\in\mathcal F}p^{-.98}\log^2 p\right)^{1/2}
  \ll L^{.54}\log L.
```

For the last step sum the eventually decreasing function over the first $`O(L^4)`$ integers by (6). This proves (7).
