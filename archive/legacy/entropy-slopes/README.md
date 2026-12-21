# Pair correlation, mutual information and Gál sums

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For a sequence of distinct integers we give a sufficient condition for Poissonian pair correlation at almost every dilation. Together with the [examples using several prime intervals](../pair-graded/README.md), it places the transition between sufficient and insufficient energy bounds on the same scale up to constants in an exponent. The argument also gives a short entropy proof of the classical upper bounds for Gál sums.

## 1. Statements

Write $`W_N=\{a_1,\ldots,a_N\}`$ and

```math
\begin{aligned}
  E(W_N)&=\#\{(x,y,z,w)\in W_N^4:x-y=z-w\},\\
  F_{W_N}(t,s)&=\frac1N\sum_{\substack{x,y\in W_N\\x\ne y}}
    \mathbf1_{\|t(x-y)\|\le s/N}.
\end{aligned}
```

Here $`t`$ is uniform modulo one and $`\|\cdot\|`$ denotes distance to the nearest integer. Write $`\log_j`$ for the $`j`$-fold iterated natural logarithm and put

```math
B(N)=\sqrt{\frac{\log_2 N\,\log_4 N}{\log_3 N}}
```

for all large $`N`$.

**Theorem.** Suppose there is a fixed $`c>4\sqrt2`$ with

```math
E(W_N)\ll\frac{N^3}{\log N}\exp(-c B(N)).
```

Then for almost every $`t`$, simultaneously for every $`s>0`$,

```math
F_{W_N}(t,s)\longrightarrow 2s.
```

There is no restriction on the growth of the integers. If each $`W_N`$ lies in an arithmetic progression of length at most $`\exp((\log N)^{1+o(1)})`$, then $`c>2\sqrt6`$ suffices.

The growth condition in the second statement includes any fixed polynomial bound. For comparison [the graded construction](../pair-graded/README.md#1-results) shows that for any $`0<c<2`$ the energy bound does not suffice, even with the growth condition. This leaves a gap in the numerical constants. An energy upper bound here is a sufficient condition. Some sequences with large energies are metric Poissonian, as shown by [Aistleitner, Lachmann and Technau](https://arxiv.org/pdf/1802.02659#page=3).

## 2. Proof map

We refine the local sum over small reduced ratios in [pair concentration](../pair-concentration/README.md). The large ratios will be handled exactly as there, by removing a small set of arcs.

1. [A Gál estimate using mutual information](height.md) bounds the norm of the kernel $`U^{-1}`$ on pairs among $`M`$ rational labels whose reduced ratio has height in $`(U/2,U]`$. The leading parameter is $`\log(M/U)`$. A pair sampled from the leading eigenvector shares at most this much information when the norm is at least one.
2. [A finite model](model.md) encodes all frequent differences using few generators. A system of integer rows records the linear relations to preserve. A randomly chosen prime avoids most unwanted equalities. This applies with no bound on the original integers.
3. [Transfer by Fourier analysis](transfer.md) chooses the prime anew for each range of heights. Its size pays for the zero frequency. Among the nonzero frequencies we lift short paths to rational labels. The saving of $`\log U`$ in the first step compensates for the larger prime needed at height $`U`$.
4. [The classical Gál estimate](gal.md) is a separate consequence of the entropy proof. It recovers the upper exponents $`2\sqrt2`$ and $`2`$ in the general and squarefree cases. The pair correlation argument does not require that corollary.

## 3. From the local sum to almost sure convergence

Fix $`s>0`$ and $`0<u\le1`$. Write $`\zeta=E(W_N)/N^3`$, $`T=\log(e/\zeta)`$ and $`L=\log_2 N`$. Take a small fixed $`\delta>0`$. If $`T>(1+\delta)L`$, then [Theorem 2 on pair concentration](../pair-concentration/README.md#1-results) gives

```math
\Pr(|F_{W_N}(t,s)-2s(1-1/N)|>u)
  \ll_{s,u,\delta}(\log N)^{-1-\delta/2}.
```

Otherwise $`L/2\le T\le(1+\delta)L`$ for large $`N`$ by hypothesis. In this range put

```math
R=(3+\delta)T+L,\qquad
\beta(z)=\sqrt{z\log\log z/\log z}.
```

For the growth-restricted case take $`R=2T+L`$. Apply [the marked arc deletion argument](../pair-concentration/arcs.md) with all weights one and all radius parameters $`s`$, so that the ordered statistic $`F_{W_N}`$ is twice the statistic there. At its initial height cutoff $`G_0`$ with $`\log G_0=C_0 T^2`$, replace just the final local GCD estimate by [(10) of the transfer argument](transfer.md).

Indeed the large-height and distinct-center estimates and the mean loss are unchanged. The remaining common centers contribute at most $`8s/N^3`$ times the sum on the left of (10), by [the individual arc bound](../pair-concentration/arcs.md#1-off-center-pairs). Thus for the trimmed statistic $`F_*`$ from that proof,

```math
\begin{aligned}
  \mathbb E(F_{W_N}-F_*)&\ll_s\zeta^2,\\
  \mathbb E (F_*-2s(1-1/N))^2
  &\ll_s \zeta^2+\zeta\exp((2\sqrt2+o(1))\beta(R)).
\end{aligned}
```

In the unrestricted case $`R\le((3+\delta)(1+\delta)+1)L`$. In the restricted case $`R\le(3+2\delta)L`$. Since $`\beta(L)=B(N)`$, we may choose $`\delta`$ sufficiently small to make $`(2\sqrt2+o(1))\beta(R)\le(c-c') B(N)`$ for some fixed $`c'>0`$. Markov and Chebyshev now give

```math
\Pr(|F_{W_N}(t,s)-2s(1-1/N)|>u)
  \ll_{s,u,\delta} \frac{\exp(-c'B(N))}{\log N}.
```

Both probability bounds are summable on every sequence $`N=\lfloor\lambda^j\rfloor`$ with fixed $`\lambda>1`$, since $`B(\lfloor\lambda^j\rfloor)\ge(\log j)^{1/3}`$ eventually. Borel–Cantelli and [the nesting argument](../pair-concentration/README.md#3-from-the-finite-estimate-to-almost-every-dilation) give the theorem for the full sequence.

## 4. Finite checks

[Entropy diagnostics](check_entropy.py) evaluate (4) and the single-prime bounds at 1,287 small joint laws, including tilted parameters, and check 27 decompositions by conditional entropy. They use floating point arithmetic with a small tolerance. [Model checks](check_model.py) use integer arithmetic for 456 generator examples, 207 finite Fourier identities and a small case of path lifting. These examples are independent of the proof.

```sh
python3 -IB check_entropy.py
# conditional laws 1287 tilted inequalities 10296
# chain decompositions 27 conditional tables 1076
python3 -IB check_model.py
# generator cases 456 distinct-color walks 9180
# modular Fourier identities 207
# ball labels 313 exact edge lifts 5531
```
