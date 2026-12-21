# Divisor concentration with small dependence on slack

[Main results and proof index](README.md)

The probability estimates for dual integers lose a profile slack proportional to $`\log q`$. Here we obtain an arbitrarily small exponential dependence on this slack. We also keep the harmonic factor from omitting the prime divisors of a specified integer.

## 1. Statement

Use the [parameters and bins](profiles.md#1-parameters-and-profile). Write $`\mathcal A`$ for the set of primes in the first $`m`$ bins that do not divide a positive integer $`W\le X^{C_0}`$, where $`C_0`$ is fixed. For $`T\subset\mathcal A`$ let $`T_0`$ be its part in the first $`m_0`$ bins. For any finite set $`S`$ of primes write

```math
\mathcal C(S)=\sup_{z\in\mathbb R}
\Pr\left(\sum_{p\in S}\epsilon_p\log p\in[z,z+1]\right)
```

using independent fair bits. In particular $`\mathcal C(\varnothing)=1`$. Call $`T`$ admissible with slack $`B\ge0`$ if

```math
\left|T_0\cap\bigcup_{i\le t}\mathcal P_i\right|
  \ge1.7 t-B\quad(1\le t\le m). \tag{1}
```

The right side continues growing through the empty last bins.

**Lemma.** For any $`\tau>0`$ and all sufficiently large $`X`$ at each fixed $`q`$,

```math
\sum_{\substack{T\subset\mathcal A\\\mathrm{admissible}}}
\mathcal C(T_0)\prod_{p\in T}\frac2p
\prod_{p\in\mathcal A\setminus T}(1-1/p)
  \ll_\tau e^{\tau B}\prod_{p\mid W}(1-1/p). \tag{2}
```

The bound is uniform in the slack. The constants may depend also on the fixed parameter choices, with no dependence on $`q`$ or $`W`$. The same right side holds on replacing $`\mathcal A`$ on the left by any subset. In fact adjoining another available prime can only increase the sum. An admissible $`T`$ stays admissible with or without it, and adding the prime reduces the maximum concentration by at most a factor of two. The two choices together thus contribute a factor at least $`(1-1/p)+(2/p)/2=1`$.

As in the [harmonic sum over patterns](../grid-pairs/entropy.md#2-a-harmonic-sum-over-patterns), take independent Poisson counts in each bin of means $`\sum_{p\in\mathcal A\cap\mathcal P_i}2/(p-1)`$. Within each bin draw that many independent primes with replacement with weights $`1/(p-1)`$. We allow repeated primes and give each occurrence its own bit. For (2) it suffices to show the following estimate on the part in the first $`m_0`$ bins, under the stated Poisson law,

```math
\mathbb E\left[\mathbf1_{\mathrm{admissible}}\mathcal C(T_0)\right]
  \ll_\tau e^{\tau B}/L. \tag{3}
```

Indeed retain just draws without repetitions and multiply by

```math
\prod_{p\in\mathcal A}\left(e^{2/(p-1)}(1-1/p)\right)
  \ll L\prod_{p\mid W}(1-1/p).
```

The last estimate follows from the prime reciprocal estimate. Primes below all bins and through $`Z`$ are from a fixed finite set, and $`\sum_{p\mid W,\ p>Z}1/p=o(1)`$ at fixed $`q`$ by the size of $`W`$.

## 2. A high-moment bound for an individual scale

Normalize prime logarithms as $`x_i=(\log p_i)/L`$. Write $`\rho`$ for the probability measure of the sum of the selected $`x_i`$ under the fair bits, using only draws in the first $`m_0`$ bins. Below we condition on the counts and integrate over the draws within each bin. Let $`n_{\le j}`$ be the cumulative counts of these draws through bin $`j`$, taking zero in bins above $`m_0`$.

We give the details of the modification of the [high-moment argument for random digits](../grid-pairs/entropy.md#1-random-digits). Use the same smoothing kernel $`\psi`$ with smooth transform equal to one on $`[-1,1]`$ and supported on $`[-2,2]`$. Put $`\psi_R(x)=R\psi(Rx)`$ and

```math
F_k=(\psi_{\exp k}-\psi_{\exp(k-1)})*\rho,\qquad
1\le k\le K_*=\lfloor\log(c_* L)\rfloor.
```

We will use two fixed even moments $`b`$ and error parameters $`\beta>0`$. Take $`c_*`$ small enough for both and to have $`K_*\le m`$. When estimating each increment it suffices to use the first $`2k`$ draws in order of bins, or all if fewer. Indeed the remaining bits convolve the increment with a probability measure, so cannot increase its supremum. Denote the retained bin counts by $`n_i'`$.

For either choice of moment, and a fixed integer $`C_b`$ depending also on $`\beta`$, put $`k'=\max(0,k-C_b)`$ and $`b_0=-\log(2^{-b}\binom b{b/2})`$. For $`k>C_b`$ the conditional estimate we need is

```math
\mathbb E_{\mathrm{draws}}\|F_k\|_\infty
  \ll_{b,\beta} e^{-k}
  +(1+k)^{C'_b} e^{3k/b}
\exp\left(\frac1b\max_{(d_i)}
\sum_{i=1}^{k'}\left(d_i-(1-\beta)n_i'\max(d_i\log2,b_0)\right)\right).
\tag{4}
```

The maximum is over nonincreasing integers $`b\ge d_1\ge\cdots\ge d_{k'}\ge0`$. The finitely many earlier increments cost a constant.

Here are the checks for (4). The one-draw Fourier estimate (3) in the [cited proof](../grid-pairs/entropy.md#elementary-prime-estimates-and-fourier-decay), with $`L`$ in place of its $`U`$, has only an additional $`o(1)`$ here. In fact through bin $`m_0`$ the omitted prime divisors of $`W`$ have total weight $`O_{C_0}((\log X)^{-9})`$, since they exceed $`Y`$. Each full bin has weight $`1+O(1/\log Y)`$, using the varying lower bin endpoint for this bound. Thus its normalized transform changes by $`o(1)`$ uniformly. In particular, taking $`X`$ large after the two moments and error parameters, the same small bound on the transform at $`M_b e^i<|t|\le2b c_* L`$ holds for a sufficiently large fixed $`M_b`$.

For clarity, the [high even moment calculation](../grid-pairs/entropy.md#a-high-even-moment) uses $`b`$ frequencies of absolute size in $`[e^{k-1},2e^k]`$. At bin $`i\le k'`$ take $`d_i`$ equal to $`b`$ minus the rank of the binary rows with dot product against these frequencies of magnitude at most $`M_b e^i`$. These ranks increase weakly. The fraction of such rows is bounded both by $`2^{-d_i}`$ by projection, and by $`e^{-b_0}`$ by the antichain bound after sign changes. For this take $`C_b`$ so large that $`2M_b e^{k'}<e^{k-1}`$. The small transform bound on the other rows makes the full factor at most $`\exp(-(1-\beta)\max(d_i\log2,b_0))`$. The possible successive bases of the nested spans and their times of appearance have polynomial count in $`1+k`$ for fixed $`b`$. In any record the frequency volume is $`O_{b,\beta}(\exp(\sum_{i\le k'}d_i))`$, by completing those independent rows to a square integer matrix as in that calculation. These estimates give the pointwise $`b`$th moment. For the supremum, the reduced measure uses at most $`2k`$ digits of size at most one. A mesh on $`[-1,2k+1]`$ of spacing at most $`e^{-3k}`$ costs $`O((1+k)e^{3k})`$ points. Outside the interval and in the interpolation error the cost is $`O(e^{-k})`$ by rapid decay and the derivative bound $`O(e^{2k})`$. This gives (4).

## 3. Late scales and early scales

First fix a small $`\beta>0`$ with $`a=(1-\beta)1.7>1/\log2`$, then take $`b`$ so large that $`(a-1/\log2)b_0>8`$. Under (1) the truncated counts still satisfy $`\sum_{i\le j}n_i'\ge1.7j-B`$ for every $`j\le k'`$. By summation by parts against the nonincreasing weights $`w_i=\max(d_i\log2,b_0)`$, the sum inside the maximum in (4) is at most

```math
\sum_{i\le k'}(d_i-a w_i)+O_b(B)\le-8k'+O_b(B).
```

It follows from (4) that for a sufficiently large **fixed** $`C_3`$ the sum of the conditional expected supremum norms at $`k>C_3(1+B)`$ is bounded on (1). Fix $`C_3`$ independently of $`\tau`$.

For $`k\le C_3(1+B)`$ we instead use the Poisson law, without imposing (1). Take another $`0<\beta<.1`$ and even $`b`$, to be chosen depending on $`\tau`$. Drop $`b_0`$ in (4). Monotonicity of the $`d_i`$ bounds the exponent after division by $`b`$ by

```math
\max_{0\le j\le k'}\big(j-(1-\beta)(\log 2)n_{\le j}\big).
```

Indeed the bound with the truncated cumulative counts follows by summation by parts. Wherever truncation changes a count, the expression using $`2k`$ is negative and cannot give a larger maximum.

The Poisson mean of $`n_{\le j}`$ is $`2\min(j,m_0)+O(1)`$, uniformly by the reciprocal prime estimate and the omitted weight bound. For every $`\sigma>0`$ it is at least $`2(1-\sigma)j-O(1)`$ for $`j\le m`$ once $`X`$ is sufficiently large at fixed $`q`$. Thus

```math
\begin{aligned}
  \mathbb E\exp\left(\max_{0\le j\le k'}
    \big(j-(1-\beta)(\log 2)n_{\le j}\big)\right)
  &\le\sum_{j=0}^{k'}e^j
    \exp\big((2^{\beta-1}-1)\,\mathbb E n_{\le j}\big)\\
  &\ll (k+1)e^{O(\beta+\sigma)k}.
\end{aligned}
```

Choose $`\beta,\sigma`$ small and $`b`$ large so that this exponential rate together with $`3/b`$ in (4) is less than $`\tau/(2C_3)`$. The polynomial factors and summation over these early scales can then be absorbed in $`O_\tau(e^{\tau B})`$.

Combining the two ranges and adding the bounded initial smoothing gives

```math
\mathbb E[\mathbf1_{\mathrm{admissible}}
\|\psi_{\exp K_*}*\rho\|_\infty]\ll_\tau e^{\tau B}.
```

By [the nonnegative smoothing comparison](../grid-pairs/entropy.md#elementary-prime-estimates-and-fourier-decay), the maximum mass on an interval of length $`1/L`$ is at most a fixed multiple of this smoothed norm divided by $`L`$. This follows by using a nonnegative Schwartz majorant with transform supported where the smoothing multiplier is one, scaled by $`\exp K_*\asymp L`$. Rescaling the digits back proves (3), hence (2).
