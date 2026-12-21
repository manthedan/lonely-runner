# A direct product bound by random prime tests

[Main results and proof index](README.md)

Use [the notation of the projection argument](projections.md), assuming $`Q`$ itself has at most $`(1-\delta)N/2`$ nonmultiples, with $`0<\delta<1`$ fixed. We prove the following bound for $`0<\beta<1`$ and $`R\ge2`$,

```math
p(\{v\in V:D_v\le R\})\ll_{\delta,\beta} u(P)+(\log R)^{-\beta}.
```

This shorter proof avoids Boolean Fourier analysis. See [the width argument](width.md) for a stronger exponent.

## 1. Adding a sparse set of primes

Here and below suppose $`Q`$ itself has at most $`(1-\delta)N/2`$ nonmultiples. For a modulus $`H`$ set

```math
f(H)=p(V\cap H\mathbb Z).
```

Take any $`G\mid Q`$ and $`G_1\mid G`$. Suppose each speed divisible by $`G_1`$ but failing $`G`$ has defect $`b=G/(G,v)`$ with a prime divisor in a fixed set $`\mathcal S`$. Write $`w=\sum_{p\in\mathcal S}1/p`$. Then for $`0<\eta<1`$,

```math
f(G)\ll_{\delta,\eta} f(G_1)+w^{1-\eta}. \tag{8}
```

It suffices to treat $`0<w\le1`$ since $`w=0`$ is immediate. At modulus $`G`$ project the additional speeds, separating $`b\le N/2`$ from $`b>N/2`$. For a short center the union probability of active tests is at most $`w`$, by its one common residue at each prime. Use the whole probability here, with no clipping. As in [the projection argument, §2](projections.md#2-a-rough-modulus-and-its-projected-counts) this is a sum of indicators of concentric intervals with nonnegative weights totaling at most $`w`$ and depending only on the reduced denominator $`q`$ of the center. The radii $`b/(Na)`$ are at most $`1/(2q)`$ so the sum over all short centers has variance $`O_\eta(w^{1-\eta})`$ by the weighted version of [Koukoulopoulos, Maynard and Yang, Theorem 2](https://arxiv.org/pdf/2404.14628v2#page=3) in [the support argument, §2](../center-frequency/support.md#2-rounding-inside-one-dyadic-band). Its mean is at most twice the number of short speeds divided by $`N`$.

To obtain the weighted bound with several widths at the same denominator, independently for each denominator select one radius with probabilities equal to its weights divided by $`w`$, choosing no radius with the remaining probability. This keeps the first and second moment bounds for the random integral in the cited argument.

For a single long row the conditional expected raw count is $`b^{-1}\sum_h1_{|ax-h|\le b/N}`$. Put $`\omega=\delta/100`$. Enlarge the radius by $`\omega`$ and convolve the resulting periodic function of $`ax`$ with a Fejér kernel having integral at least $`1-\omega`$ on $`[-\omega,\omega]`$, then divide by $`1-\omega`$. Its degree $`D_\delta`$ can be fixed by the geometric sum formula. This majorizes the original sum termwise. Since $`b>N/2`$ the new mean is at most $`(1+2\omega)/(1-\omega)`$ times the old one. Each nonconstant Fourier coefficient at harmonic $`ma`$ is $`O(1/(b|m|))`$ by interval integration, and vanishes for $`|m|>D_\delta`$.

For fixed $`m\ne0`$ take long rows with $`2^{i-1}N<b\le2^i N`$, $`i\ge0`$. The multiplicity of each frequency $`ma`$ is at most $`w2^i N`$, by counting multiples of primes in $`\mathcal S`$ and since $`v`$ is determined by $`a,b`$. There are at most $`N`$ rows, so by orthogonality this part of the sum has norm $`O(\sqrt{w2^{-i}}/|m|)`$. Summing over $`i,m`$ gives variance $`O_\delta(w)`$ for the whole long majorant.

The joint majorant has mean at most $`(1+\delta/8)(1-\delta)`$. Testing it against the miss at $`G`$, measurable in $`Gt`$, gives

```math
f(G)\le f(G_1)+(1-\delta/2)f(G)
  +O_{\delta,\eta}(\sqrt{f(G)w^{1-\eta}}).
```

Absorption gives (8).

## 2. A bound on the whole product

Take $`T=\log R`$ sufficiently large and put

```math
Y=T^{200},\quad J=\lceil 2\log T\rceil,\qquad
\pi=8J(\log Y)(\log T)/T.
```

Thus $`\pi<1`$. Let $`G_1`$ be the part of $`Q`$ on primes $`\ge Y`$, and let $`G`$ consist of $`G_1`$ times the full powers in $`Q`$ of a random subset $`\mathcal S`$ of the primes $`p<Y`$ dividing $`Q`$. Include each such prime independently with probability $`\pi`$.

By [the rough estimate (3)](projections.md#2-a-rough-modulus-and-its-projected-counts), $`f(G_1)\ll_\delta u(P)+T^{-2}`$. In (8) every speed divisible by $`G_1`$ but failing $`G`$ has a defect divisible by some prime in $`\mathcal S`$. We have

```math
\mathbb E w=\pi\sum_{p\mid Q,\ p<Y}1/p
  \ll \pi\log Y\ll(\log T)^4/T.
```

Taking $`H_J`$ as in [the layer estimate](layers.md#1-a-bound-on-all-prime-powers), we conclude by (10), (8) and Jensen that

```math
\mathbb E f(H_J)\ll_{\delta,\eta} u(P)+T^{-2}
  +((\log T)^4/T)^{1-\eta}
```

for any $`0<\eta<1`$.

If $`H_J\mid v`$, then $`D_v\mid W^J`$ and no selected prime divides $`D_v`$. Each prime dividing this defect is below $`Y`$ and contributes at most $`4J\log Y`$ to $`\log D_v`$. Thus for a given $`v`$ with $`D_v>R`$, survival requires avoiding selection of at least $`T/(4J\log Y)`$ fixed distinct primes. This has probability at most

```math
\exp(-\pi T/(4J\log Y))=T^{-2}.
```

Deleting all survivors of defect $`>R`$ increases the miss by at most $`2/N`$ per deletion. In expectation this costs at most $`2T^{-2}`$. The remaining list is a subset of the one in the claim. This proves the claim when $`Q`$ itself has at most $`(1-\delta)N/2`$ nonmultiples, by taking $`\eta<1-\beta`$.
