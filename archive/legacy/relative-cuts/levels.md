# Sampling the levels of frequent primes

[Statement](README.md#1-statement) · [Comparison tests](reference.md#3-two-comparisons)

Work on the reference rectangle. Write $`L=\log N`$, $`g_p=\nu_p(v_0)`$, $`f_p(v)=\nu_p(v)`$. With labels counted separately in the three lists put

```math
\eta_p=N^{-1}\#\{v:f_p(v)\ne g_p\},\qquad
\mathcal F=\{p:\eta_p\ge L^{-3}\}.
```

As in [Relative Primes](../relative-primes/levels.md#1-the-primes-to-keep),

```math
\sum_p|f_p(v)-g_p|\log p=\log(A_v B_v)\le 2CL,\qquad
\sum_p\eta_p=O_C(L),\qquad |\mathcal F|=O_C(L^4). \tag{5}
```

For a triple $`x,y,z`$ let $`u=(y,z)/(x,y,z)`$ and $`u_{\mathcal F}`$ be its part on $`\mathcal F`$.

**Lemma.** Let $`\nu`$ be any restriction of the expected score measure on the reference rectangle, possibly varying with $`N`$. Suppose for some fixed $`\delta,\epsilon>0`$ that

```math
\nu\{u_{\mathcal F}\ge N^\delta\}\ge\epsilon. \tag{6}
```

There is a sequence of rectangles of the second kind in [the comparison tests](reference.md#3-two-comparisons) with $`\nu`$-mass bounded below.

## 1. Which levels to use

At each $`p\in\mathcal F`$ use levels $`e`$ with

```math
\min_v f_p(v)< e\le \max_v f_p(v).
```

Discard levels with $`e>g_p`$ for which fewer than $`\kappa N`$ labels are divisible by $`p^e`$, where $`\kappa>0`$ will be sufficiently small. Give each level mass $`\log p`$. Write $`n_{p,e}`$ for the number of divisible labels. The sum of $`n_{p,e}\log p`$ over all levels above the reference is $`O_C(NL)`$ by (5). Thus the retained levels above the reference have total mass $`O_C(L/\kappa)`$. For the discarded levels the integral against $`\nu`$ of the mass of levels dividing both $`y,z`$ is

```math
\ll_{K,R}\sum_{\mathrm{discarded}}\frac{n_{p,e}^2}{N^2}\log p
  \ll_{C,K,R}\kappa L,
```

using the pair bound. Consequently on a set in (6) of $`\nu`$-mass at least $`\epsilon/2`$ the retained levels satisfying

```math
f_p(x)<e\le\min(f_p(y),f_p(z)) \tag{7}
```

have mass at least $`3\delta L/4`$, choosing $`\kappa`$ small.

For every pair $`y,z`$, the retained levels that fail to divide both have mass at most $`O_C((1+1/\kappa)L)`$. Indeed below or at the reference the cost is at most $`\log B_y+\log B_z`$, and above it we have bounded the entire mass.

## 2. Detecting the outside label

Select each retained level independently with probability $`1-\exp(-\log p/L)`$. Let $`q`$ be the lcm of the selected prime powers, with empty lcm one. Take the inside labels $`y,z`$ to be all multiples of $`q`$. Take $`x`$ exactly when for some selected level $`(p,e)`$ the difference $`j=e-f_p(x)`$ is positive and either

```math
p^j\ge L^8,\quad\text{or}\quad
p\le L^8\ \text{ and }\ |e-g_p|\le L^{1/10}. \tag{8}
```

For any fixed $`x`$, this extra test loses $`o(L)`$ mass among the levels of (7). At a lost level $`j=O(\log L)`$ and $`|f_p(x)-g_p|\ge L^{1/10}/2`$ for large $`N`$. Thus there are $`O_C(L^{9/10})`$ possible primes by (5), each losing at most $`8\log L`$ mass.

The probability of both inside conditions for any pair is bounded below by a positive constant depending only on $`C,\kappa`$, by the last bound in §1. It is independent of selections among levels of (7). On the set of mass at least $`\epsilon/2`$ in §1, the probability of detecting $`x`$ from (7) and (8) is at least $`1-e^{-\delta/2}`$. Thus the expected $`\nu`$-mass of the random rectangle is bounded below.

## 3. The projection test

For any accepted $`x`$, the integer $`q/(q,x)`$ is divisible by $`p^j`$ for its witnessing level. For uniform $`k\bmod q`$ the probability that $`q/(q,x)\mid k`$ for at least one accepted $`x`$ is at most

```math
|\mathcal F|L^{-8}
  +\sum_{\substack{p\le L^8\\\exists\ \mathrm{selected}\ e:\ |e-g_p|\le L^{1/10}}}\frac1p.
```

For the first term use the least power of each witnessing prime that reaches $`L^8`$. The expectation of the second term is

```math
\ll L^{-9/10}\sum_{p\le L^8}\frac{\log p}{p}
  \ll L^{-9/10}(\log L)^2=o(1),
```

even summing over integers instead of primes. By Markov the entire bound is $`o(1)`$ with probability tending to one. Since $`\nu`$ has bounded mass we may choose a realization both satisfying this bound and capturing a fixed positive mass in §2. This proves the lemma.
