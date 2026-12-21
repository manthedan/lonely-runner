# Simultaneous rational approximations and returns at arbitrary height

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals in the Lonely Runner problem cover almost all times. Consider a time at which most phases are close to rationals of bounded denominator, allowing a different denominator at each speed. We prove that a single rational direction accounts for an almost-covering sublist under the scale separation below. An application reduces the loss in counting approximate returns at the full radius $`1/N`$ for speeds of arbitrary sizes.

## 1. Results

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers. For uniform $`t`$ modulo one and distance $`\|\cdot\|`$ to the nearest integer, assume

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V)\to0.
```

We call this an almost cover. Keep $`N`$ unchanged on sublists. Use either of the following settings.

* In general take $`m_0=\lfloor0.51 N\rfloor+1`$ and $`b=1/2+\kappa`$ for the absolute $`0<\kappa<.001`$ of [the uniform departure comparison](../uniform-turnover/transfer.md#1-a-common-comparison).
* If $`\sup_{a\ge1}|V\cap a[CN]|=o_C(N)`$ for every fixed $`C>0`$, take $`m_0=\lceil0.749N\rceil`$ and $`b=0.50023`$. Here $`a[CN]`$ denotes the first $`\lfloor CN\rfloor`$ positive multiples of $`a`$.

Write $`B`$ for the $`m_0`$th smallest speed and $`G`$ for the largest integer dividing at least $`m_0`$ speeds. They exist for large $`N`$ by [the common-start bound](../torus-lines/README.md#the-direction-that-almost-covers) and [the sparse progression bound](../scale-mass/README.md#6-one-scale-must-carry-a-majority), respectively in these settings. Let $`\operatorname{den}(r)`$ denote the reduced positive denominator of a rational $`r`$.

**Theorem 1.** Take a real $`\psi`$, a positive integer $`Q`$ and $`X\to\infty`$ with

```math
X=N^{o(1)},\qquad
\log(3Q)+\log\log N=o(\sqrt{\log X}).
```

Assume that for all but at most $`bN`$ speeds there is a rational $`a_v/d_v`$ of denominator at most $`Q`$ with

```math
|v\psi-a_v/d_v|\le1/(NX).
```

Then some sublist $`W\subseteq V`$ and rational $`r`$ satisfy

```math
\begin{aligned}
  p_N(W)&\to0,\qquad |\psi-r|\le1/(BNX^{1/2}),\\
  |v(\psi-r)|&\le1/(NX^{1/2})\quad (v\in W),\\
  vr&=a_v/d_v
    \quad\text{on every such approximated speed in }W.
\end{aligned}
```

The denominators of $`G r`$ and all $`vr`$ for $`v\in W`$ are at most $`\exp(o(\sqrt{\log X}))`$. If at most $`(b-\epsilon)N`$ speeds fail the initial test for fixed $`0<\epsilon<.009`$, then

```math
\boxed{\operatorname{den}(G r)\ll Q^{1/\epsilon}.}
```

For example one may use $`X=\exp(\sqrt{\log N})`$ and any fixed power of $`\log N`$ for $`Q`$. The same rational $`r`$ need not work at different choices of $`\psi`$.

**Theorem 2.** Fix $`0<\epsilon<.009`$ and $`0<\xi\le1/2`$. For $`\beta=b-\epsilon`$ put

```math
\mathcal R_\rho(\beta)=
  \{\theta\in\mathbb R/\mathbb Z:
\#\{v\in V:\|v\theta\|>\rho\}\le\beta N\}.
```

There are constants $`c,C>0`$ such that for all sufficiently large $`N`$ and all $`0<\rho\le N^{-\xi}`$,

```math
\boxed{\displaystyle
  \frac{c\rho G}B\le|\mathcal R_\rho(\beta)|
  \le \frac{\rho G}B(1+N\rho)^C
  \exp\big(C\sqrt{\log N}\big).}
```

The upper bound comes from a covering by arcs of radius $`C\rho/B`$, with at most $`G`$ times the two final factors many arcs, adjusting $`C`$ if necessary.

At $`\rho=1/N`$ this improves the [earlier all-height estimate](../return-rank/README.md#1-results) with loss $`\exp(O(\log N/\log\log N))`$. At smaller normalized heights [the two-return estimate](../height-grid/README.md#1-results) can give a smaller loss. These results concern necessary properties of almost covers. The Lonely Runner conjecture remains open.

## 2. Proof map

1. [Fourier estimates for congruences](spectral.md) encodes prime digits into fair bits so that large frequency order forces large polynomial degree. A decision tree estimate then bounds the high-order Fourier tail.
2. [Simultaneous congruence tests](congruence.md) compares avoidance on a short interval of integer shifts with avoidance on the entire period, whose length can greatly exceed the interval. It uses a low-degree polynomial approximation on binary encodings of the prime residues.
3. [One rational direction](transfer.md) bounds the outside hits even after conditioning on these congruence tests. Averaging over a full period and a fractional shift gives integral forms on a two-torus, where the common-start theorem applies.
4. [Counting returns](sampling.md) uses the denominators of Theorem 1 to handle many collisions in a thin box. Sampling at successively coarser tolerances gives a geometric sum for the number of speed tests.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_orders.py
```

[The script](check_orders.py) verifies 8,178 nonzero combinations of the encoding rows and 42,825 erasures, checks ambiguous decoding intervals, and reconstructs the original partial assignments from 32,496 decision tree records. It also computes 2,256 exact Fourier energies by order and checks the digit charges on 108 congruence systems. These are finite illustrations of the proofs.
