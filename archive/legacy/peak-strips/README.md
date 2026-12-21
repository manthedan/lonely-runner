# Dilation sampling at a large Fourier value

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Select a multiplier $`p`$ for which a normalized exponential sum is large at $`pt`$. We bound the sum of samples of an arbitrary function at other multiples $`mt`$ of the same angle, provided the reduced denominator of $`m/p`$ is large. We may choose the samples and their phases at each observation. The main restriction is the absence of a dense translated arithmetic progression in the selecting set. An interval gives a sharp obstruction.

## 1. Sampling theorem

Write $`\mathbb T=\mathbb R/\mathbb Z`$ with probability Haar measure and $`e(t)=\exp(2\pi i t)`$. Fix $`C>0`$, $`0<\eta<1/4`$. Take

```math
N^\eta\le P\le N^{1/2-\eta},\qquad
V\subset[1,N^C]\cap\mathbb Z,\qquad |V|\le N.
```

Suppose every arithmetic progression of length at most $`N^{1+\eta}`$ contains fewer than $`N^{1-\eta}`$ labels of $`V`$. For each positive integer $`p\le P`$ fix arbitrary weights $`|b_{p,v}|\le1`$ and put

```math
F_p(t)=N^{-1}\sum_{v\in V}b_{p,v} e(vt).
```

**Theorem 1.** There is $`\delta=\delta(\eta)>0`$ with the following property for sufficiently large $`N`$. There is a measurable $`E\subset\mathbb T`$ of measure at most $`P N^{-1-\delta}`$ such that

```math
\frac1P\sum_{p\le P}\int_{\mathbb T\setminus E}
  \left|\sum_{m\le P}c_{p,m}(t)f(mt)\right|^2\,dt
  \le N^{-\delta}\int_{\mathbb T}|f|^2. \tag{1}
```

Here $`f\in L^2(\mathbb T)`$ and the $`c_{p,m}`$ are arbitrary measurable functions of modulus at most one, supported where

```math
|F_p(pt)|\ge N^{-\delta},\qquad
\operatorname{den}(m/p)=p/\gcd(m,p)\ge N^\eta. \tag{2}
```

All multipliers in (1) are positive integers. The exceptional set may depend on the fixed selecting weights and works simultaneously for all $`f`$ and $`c_{p,m}`$. The same conclusion with an absolute constant in (1) holds for signed nonzero multipliers in the corresponding ranges, by reflection and splitting the two signs.

In particular for any $`W`$ of at most $`N`$ distinct integers of arbitrary height and fixed $`|a_w|\le1`$, put

```math
G(t)=N^{-1}\sum_{w\in W}a_w e(wt).
```

The set of times admitting some $`p\le P`$ satisfying the first test in (2) and

```math
\sum_{\substack{m\le P\\\operatorname{den}(m/p)\ge N^\eta}}
|G(mt)|\ge N^{-\delta/4}
```

has measure at most $`2P N^{-1-\delta/2}`$. This follows from (1) with $`f=|G|`$, by Parseval and Markov's inequality.

We give the [proof](proof.md) and the [interval example](example.md). The proof uses the shared-sample calculation of [Shifted strips §2](../shifted-strips/README.md#2-counting-shared-samples) and the [inverse theorem for simultaneous Fourier values](../paired-peaks/README.md#2-a-quantitative-inverse-for-the-summed-squares). In the shared-sample comparison the new Fourier multipliers can be as large as $`P^2`$. This is the source of the upper bound on $`P`$.

## 2. Finite checks

Run [check.py](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The recorded output covers $`65\,536`$ ordered multiplier quadruples with signed Fourier coefficients, including $`7\,678`$ for which dropping the extra divisibility constraint in (4) strictly increases the nonnegative count. A second test checks the reduced-fraction reconstruction and translated-grid cost on $`234\,256`$ quadruples. The interval test checks both endpoints of the sampling arcs for the upper half of the denominators, covering $`394\,092`$ sample endpoints. These are checks of the finite calculations only.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
