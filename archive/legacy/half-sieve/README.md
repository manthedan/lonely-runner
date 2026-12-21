# Half-integer hits in the gaps of a sifted list

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We treat a sparse list obtained by excluding a bounded number of residue classes at each of a growing set of primes. The forbidden classes may vary with the prime and with the runner count. At the scale of an individual hit, the expected number of half-integer hits does not increase asymptotically on requiring the absence of ordinary hits. We identify the possible loss from shared centers. We also obtain a Poisson approximation for the number of distinct ordinary centers hit.

## 1. Lists and theorems

Use $`N\to\infty`$ and $`z=N^{o(1)}`$. For each prime $`p\le z`$ choose a set $`B_p\subset\mathbb Z/p\mathbb Z`$ of size $`b_p\le R`$, $`b_p<p`$, where $`R`$ is fixed. Empty sets are allowed. Assume

```math
D=\prod_{p\le z}(1-b_p/p)^{-1}\longrightarrow\infty.
```

Fix $`0<a<b<\infty`$, and take

```math
V=\{v\in\mathbb N:aND\le v\le bND,\quad v\bmod p\notin B_p
\ (p\le z)\}.
```

Then $`|V|=(b-a+o(1))N`$. These lists have additive energy $`o(N^3)`$ and only $`o_K(N^2)`$ pairs of reduced height $`\max(v,w)/\gcd(v,w)\le KN`$ for each fixed $`K`$. See [the arithmetic estimates](sieve.md#3-sizes-and-sparsity).

Use $`t`$ uniform modulo one. Let $`\mathcal W_0,\mathcal W_1`$ be polygons, or unions of a bounded number of polygons with a bounded number of sides, in $`[a,b]\times[-C,C]`$ for fixed $`C`$. The windows may depend on $`N`$. For $`i=0,1`$ count the pairs $`(v,n)\in V\times\mathbb Z`$ satisfying

```math
n\equiv i\bmod 2,\qquad
(v/(ND),\,N(2vt-n))\in\mathcal W_i. \tag{1}
```

Write $`X,Y`$ for the counts in order. Let $`X_*`$ count just the distinct real centers $`n/(2v)`$ in $`X`$. Let $`Y^\circ`$ count those pairs of $`Y`$ whose center is absent from $`X`$.

**Theorem.** With $`\lambda=\mathbb E X_*`$ the law of $`X_*`$ has total variation distance $`o(1)`$ to the Poisson law of mean $`\lambda`$. Moreover

```math
\mathbb E[1_{\{X=0\}}Y]=\Pr(X=0)\mathbb E Y^\circ+o(1)\le\Pr(X=0)\mathbb E Y+o(1). \tag{2}
```

We have $`\mathbb E X=|\mathcal W_0|/2+o(1)`$ and $`\mathbb E Y=|\mathcal W_1|/2+o(1)`$, where area is used. There is no separation assumption on the two windows.

In particular the probability that all speeds satisfy $`\|vt\|>1/N`$ is at least $`e^{-2(b-a)}-o(1)`$. Indeed take $`\mathcal W_0=[a,b]\times[-2,2]`$ and use $`\lambda\le\mathbb E X`$. Common factors multiplying the entire list are harmless for this conclusion by uniform time.

## 2. Widening one window and narrowing the other

Set $`\tau=\delta/\sum_{v\in V}v`$ with $`\delta>0`$ small enough that $`Nv\tau<1`$ throughout. Then (2) gives

```math
\begin{aligned}
  F_\tau(t)&=1_{\{\|vt\|>(1/N+v\tau)/2\text{ for all }v\in V\}},\\
  Y_\tau(t)&=\sum_{v\in V}1_{\{\|vt-1/2\|\le(1/N-v\tau)/2\}},\\
  \mathbb E[F_\tau(Y_\tau-|V|/N+\delta)]&\le o(1).
\end{aligned} \tag{3}
```

Indeed these use the windows $`|y|\le1\pm N^2D\tau x`$ in (1), and the mean of the second count is exact by uniform time. In general a half-integer hit of one label may force an ordinary hit of a multiple at the same center.

## 3. Proof and checks

1. [A sieve on the two denominators](sieve.md) gives the uniform arithmetic estimates used below, with an elementary truncation argument.
2. [Coordinates at a random time](frame.md) separate numerator parity from the positions of the candidates. We keep small primes in the coordinates and estimate the remaining restrictions jointly on any fixed number of distinct rays.
3. [Counting rays](rays.md) gives the means, the Poisson approximation and (2). All hits on a single ray may depend on one another.

For the finite checks run Python 3.10 or later with assertions enabled.

```sh
python3 -IB check.py
```

The proof is independent of the checks.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
