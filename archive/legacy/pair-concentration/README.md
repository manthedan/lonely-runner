# Pair correlation from additive energy with a logarithmic saving

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`W`$ be a set of $`N`$ distinct integers and put

```math
\begin{aligned}
  E(W)&=|\{(x,y,z,w)\in W^4:x-y=z-w\}|,\\
  F_W(t,s)&=\frac1N\sum_{\substack{x,y\in W\\x\ne y}}
    \mathbf1_{\|t(x-y)\|\le s/N}.
\end{aligned}
```

Here $`t`$ is uniform on $`\mathbb R/\mathbb Z`$ and $`\|\cdot\|`$ denotes distance to the nearest integer. We give an argument for the full range of logarithmic exponents above one proposed by [Bloom and Walker after Theorem 6](https://arxiv.org/pdf/1806.07849#page=3) and in their [closing discussion](https://arxiv.org/pdf/1806.07849#page=7). The proof uses no bound on the sizes of the integers.

## 1. Results

**Theorem 1.** Let $`(a_j)_{j\ge1}`$ be any sequence of distinct integers. Write $`W_N=\{a_1,\ldots,a_N\}`$. If for some $`\varepsilon>0`$,

```math
E(W_N)\ll\frac{N^3}{(\log N)^{1+\varepsilon}},
```

then for almost every $`t`$, simultaneously for every real $`s>0`$,

```math
F_{W_N}(t,s)\longrightarrow 2s.
```

In particular the sequence is metric Poissonian. The exponent one itself does not suffice, by [Walker's theorem on the primes](https://arxiv.org/pdf/1702.07365#page=2).

**Theorem 2.** For any finite $`W`$ as above write

```math
\zeta=E(W)/N^3,\qquad T=\log(e/\zeta),\qquad
\Psi(\zeta)=\zeta\exp(C\sqrt{T\log(2T)})
```

for some sufficiently large absolute $`C`$. For $`s>0`$, $`N>4s`$ and $`0<u\le1`$,

```math
\Pr\big(|F_W(t,s)-2s(1-1/N)|>u\big)
  \ll (s+s^2)u^{-2}\Psi(\zeta).
```

Also

```math
\mathbb E |F_W(t,s)-2s(1-1/N)|
  \ll (s+\sqrt s)\sqrt{\Psi(\zeta)}.
```

Thus even $`E(W_N)=o(N^3)`$ gives convergence in $`L^1`$, whether or not the sets are nested.

The condition is also necessary for convergence in probability at every $`s>0`$. Indeed if $`E(W_N)\ge\alpha N^3`$ on a subsequence for fixed $`0<\alpha\le1`$, write $`r(d)`$ for the multiplicity of $`d>0`$ among the ordered differences. Since $`E(W_N)=N^2+2\sum_{d>0}r(d)^2`$, the differences with $`r(d)\ge\alpha N/4`$ have $`\sum r(d)\gg\alpha N^2`$ for large $`N`$ on this subsequence. Fix $`0<s<\alpha/8`$. Each hit on such a difference alone contributes at least $`\alpha/2>4s`$ to $`F_{W_N}`$. The expected contribution from them together is $`\gg\alpha s`$. Thus $`\mathbb E(F_{W_N}-2s)_+\gg\alpha s`$. Convergence in probability to $`2s`$ would force this expectation to vanish, since $`\mathbb E F_{W_N}\to2s`$ and $`(2s-F_{W_N})_+`$ is bounded.

The [finite estimate before applying Chebyshev](arcs.md) permits a different radius and coefficient for every pair. Its [signed extension](arcs.md#3-pair-dependent-signed-intervals) permits arbitrary bounded pair-dependent intervals and complex coefficients, with the same concentration rate. Its proof controls the second moment after removing a small set of marked arcs. Large contributions to the raw second moment from rare rational coincidences are allowed.

## 2. Proof map

1. [The local GCD sum](local.md) uses the random multiplicative function method of [Bloom and Walker](https://arxiv.org/pdf/1806.07849). Restricting the reduced ratios to height at most $`G`$ replaces a dependence on the number of integers by a dependence on $`\log G`$. We give the needed line counting argument.
2. [Two progressions in one range of ratios](progressions.md) treats $`\sqrt G<H\le G`$ when $`G`$ is large. Edges of low difference multiplicity are cheap by the preceding estimate. For the rest a graph decomposition and [Green and Ruzsa's theorem](https://arxiv.org/pdf/math/0505198#page=2) give progressions. A single frequent ratio between two progressions lets us use the [Tao–Vu covering theorem](https://arxiv.org/pdf/math/0701005#page=5) on their joint image. A big reduced numerator must divide a coordinate there, up to a fixed factor. Requiring it also to divide the numerator of a rational center confines all such coincidences to a small set of marks.
3. [The second moment of the remaining arcs](arcs.md) has distinct-center contribution at most the square of the original mean. The same-center terms over large ratios are now summable, leaving just the local GCD estimate up to $`\exp(O(T^2))`$.

## 3. From the finite estimate to almost every dilation

With $`s_e=s`$, $`c_e=1`$ in [Lemma 3](arcs.md), one has $`F_W=2X`$ and $`2\mu=2s(1-1/N)`$. Theorem 2 follows by Markov on $`X-X_*`$ and Chebyshev or Cauchy–Schwarz on $`X_*-\mu`$.

For Theorem 1 fix rational $`\lambda>1`$ and set $`N_j=\lfloor\lambda^j\rfloor`$. For any $`\gamma>0`$ one has $`\Psi(z)\ll_\gamma z^{1-\gamma}`$ for $`0<z\le1`$. Choosing $`\gamma`$ with $`(1+\varepsilon)(1-\gamma)>1`$ gives

```math
\sum_j\Psi(E(W_{N_j})/N_j^3)<\infty.
```

Hence Borel–Cantelli gives the desired convergence along these subsequences, simultaneously for rational positive $`s`$ and rational $`\lambda>1`$, by taking a countable family of thresholds $`u\downarrow0`$. By monotonicity in $`s`$ it holds there for every positive $`s`$, including any radius parameter converging to such an $`s`$.

For $`N_j\le N\le N_{j+1}`$ put $`\rho_j=N_{j+1}/N_j`$. By nesting,

```math
\rho_j^{-1} F_{W_{N_j}}(t,s/\rho_j)
  \le F_{W_N}(t,s)
  \le \rho_j F_{W_{N_{j+1}}}(t,s\rho_j).
```

Since $`\rho_j\to\lambda`$, the limiting bounds are $`2s/\lambda^2`$ and $`2s\lambda^2`$. Letting $`\lambda\downarrow1`$ proves the result.

The same proof applies whenever

```math
\sum_{N\ge1}\frac{\Psi(E(W_N)/N^3)}{N}<\infty.
```

Indeed $`E(W_N)`$ is nondecreasing. For $`N_j\le N<N_{j+1}`$ the normalized energy is at least $`\rho_j^{-3}`$ times its value at $`N_j`$. For any fixed $`D>1`$ and $`0<x,y\le1`$ with $`y\ge x/D`$, $`\Psi(x)\ll_D \Psi(y)`$, by monotonicity near zero and continuity away from it. Summing on these disjoint blocks gives the same geometric subsequence criterion.

## 4. Scope and comparisons

Theorem 1 is a sufficient energy condition. The proof makes no assertion that this condition, or the displayed series test, is necessary. The conditional conclusions needed to control individual speed marks in the lonely runner problem are separate questions.

For comparison see [Bloom–Chow–Gafni–Walker on convergence criteria](https://arxiv.org/abs/1709.02634), [Bloom–Walker, Theorem 6](https://arxiv.org/pdf/1806.07849#page=3), and the explicit exponent in [Bera–Malavika, version 2](https://arxiv.org/pdf/2506.15274v2#page=1). The main distinction of this argument is that the GCD estimate is applied only locally after separating the exact common centers.

## 5. Finite checks

The scripts are independent small examples. They check the counts used by the proof. None of the asymptotic estimates depends on a finite search.

* [Local counts](check_local.py) compare 10,950 slope counts with collinear pairs on 502 integer sets, count 46,461 ratio cases and check the divisor majorant on 28,683 tuples.
* [Progression alignments](check_progressions.py) test 4,706 alignments and 22,347 numerator residues in 50 configurations of two-dimensional boxes.
* [Arc grids](check_arcs.py) enumerate 76,176 center pairs and 5,290 overlap tests, using both centered and one-sided intervals.

Run each with `python3 -IB`. Expected output follows in script order.

```sh
python3 -IB check_local.py
# slope tests 502 sets 10950 slopes 46461 pairs
# moment tests 28683 tuples 500 products
python3 -IB check_progressions.py
# paired boxes 50 alignments 4706 residues 22347
python3 -IB check_arcs.py
# arcs 76176 center pairs 5290 grid and overlap tests
```
