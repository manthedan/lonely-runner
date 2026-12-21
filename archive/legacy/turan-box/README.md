# Sparse harmonic spectra with large values at zero

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We examine a possible Fourier criterion for the almost-cover problem. A nonnegative polynomial with small mean and a large value at zero is an exact obstruction to that criterion. The examples below include sparse lists with all reduced pair heights large, even at polynomial height.

## 1. The criterion

For a set $`V`$ of at most $`N`$ distinct positive integers put

```math
L=\lfloor N/3\rfloor,\qquad
\theta=4/5,\qquad
\Lambda(V)=\{\pm kv:v\in V,\ 1\le k<L\}.
```

Consider the proposed inequality

```math
P(0)\le
  \left(1+\frac{L-1}{\theta}\right)\int P
  + C L\,\|P_-\|_2 \tag{1}
```

for every real trigonometric polynomial with spectrum in $`\Lambda(V)\cup\{0\}`$. We use the probability circle and $`P_-=\max(0,-P)`$. The constant $`C`$ must stay bounded along the lists under consideration.

For motivation, let

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for all }v\in V)
```

with $`t`$ uniform and distance to the nearest integer. If (1) holds for some sublist $`W\subset V`$ with $`|V\setminus W|=o(N)`$, then $`\liminf p_N(V)>0`$. Indeed put

```math
K_L(t)=L^{-1}\left|\sum_{j=0}^{L-1}\exp(2\pi i jt)\right|^2,\qquad
P(t)=N^{-1}\sum_{v\in W} K_L(vt)-K_L(1/N)/N.
```

By multiplying the sum inside $`K_L`$ by $`\exp(-\pi i(L-1)t)`$ and pairing opposite phases, all its cosines are nonnegative and nonincreasing for $`0\le t\le1/N`$. Hence $`P_-`$ vanishes on the hit set of $`W`$. With $`c_N=K_L(1/N)/N\to9/(4\pi^2)>1-\theta`$,

```math
P(0)-\left(1+\frac{L-1}{\theta}\right)\int P
  =\frac{L-1}{\theta}\left(c_N-(1-\theta)\frac{|W|}N\right)
  \gg L,\qquad
\|P_-\|_2\le c_N\sqrt{p_N(W)}.
```

This gives the implication since $`p_N(W)\le p_N(V)+2|V\setminus W|/N`$.

For polynomial height lists there is a simpler statement on the exact positive cone. After deleting $`o(N)`$ labels, choose a prime $`p\in[L,1.1L]`$ dividing none of the remaining labels. This is possible by averaging over the primes, since each original label has a bounded number of prime factors in that interval. Averaging a polynomial on the remaining spectrum over the $`p`$-grid gives precisely its mean. For $`P\ge0`$ this proves $`P(0)\le p\int P`$, stronger than (1). The stability term in (1) would have to allow a small negative part in the ordinary circle norm.

## 2. Two obstructions

Write $`H(v,w)=\max(v,w)/\gcd(v,w)`$ and count ordered additive quadruples by $`E_+(V)=\#\{a+b=c+d:a,b,c,d\in V\}`$. Take $`N=2m^2`$ with $`m\to\infty`$.

**Theorem 1.** There are sets $`V\subset[N^4]`$ with $`|V|\le N`$ such that

```math
E_+(V)=o(N^3), \qquad
\min_{v\ne w\ \mathrm{in}\ V} H(v,w)/N\to\infty. \tag{2}
```

All the labels are comparable, meaning $`\max V/\min V=O(1)`$. Yet on $`\Lambda(V)\cup\{0\}`$ there is a nonnegative polynomial with mean one and $`P(0)=N/2`$. Thus even the exact positive version of (1) fails before any deletion.

**Theorem 2.** For **every prescribed** sequence of integers $`s_N=o(N)`$ with $`s_N\ge0`$ there are sets $`V\subset[N^4]`$ with $`|V|\le N`$ satisfying (2) such that for every $`W\subset V`$ with $`|V\setminus W|\le s_N`$ there is a real polynomial with spectrum in $`\Lambda(W)\cup\{0\}`$ satisfying

```math
\int P=1,\qquad P(0)=(1/2-o(1))N,\qquad \|P_-\|_2=o(1). \tag{3}
```

The little-oh bounds are uniform in $`W`$. In particular (1) fails even after an arbitrary deletion of the prescribed size.

This second theorem permits a spread of speeds. Its quantifier order leaves open a version with $`o(N)`$ deletions chosen at a rate depending on the particular sequence of lists. Both constructions have [miss probability bounded away from zero](construction.md#5-miss-probability).

## 3. Proofs and checks

[The construction](construction.md) shows how the directions of a two-dimensional integer box can be turned into sparse speed lists while retaining all difference frequencies. It proves Theorem 1. [Dilation averages](averages.md) prove Theorem 2 by averaging over many scales and paying for the missing frequencies in squared norm.

Run the finite checks using Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
