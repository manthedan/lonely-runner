# A quarter outside the grid interval with parity bias

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

A tight almost cover may select even and odd labels at different rates. We give a stability criterion using individual divisibility counts that allows this bias to vary with position. The same quarter threshold was proved for [unbiased divisibility counts](../scalar-frames/README.md#2-results). For a result allowing all congruence biases, see [the five-percent threshold](../boundary-drift/README.md).

## 1. Statement

Write $`[m]=\{1,\ldots,m\}`$. Let $`V_N`$ consist of at most $`N`$ distinct positive integers and $`g=g_N`$ be any positive integer. Define

```math
p_N(V_N)=\Pr_{t\in\mathbb R/\mathbb Z}
\big(\|vt\|>1/N\text{ for every }v\in V_N\big),
  \qquad A_N=\{j\in\mathbb N:gj\in V_N\},
```

where time is uniform and $`\|\cdot\|`$ denotes distance to the nearest integer. For a bounded open interval $`I\subset\mathbb R_{>0}`$ and a positive integer $`r`$ put

```math
L_N(r,I)=\#\{j\in A_N:j/N\in I,\ r\mid j\}.
```

**Theorem.** Suppose

```math
\begin{aligned}
  p_N(V_N)&\longrightarrow0,\\
  \lim_{C\to\infty}\limsup_N |V_N\setminus g[\lfloor CN\rfloor]|/N
  &=0,\\
  \limsup_N |V_N\setminus g[N]|/N&\le1/4.
\end{aligned}
```

Assume for every fixed $`r,I`$, with $`d=\gcd(r,2)`$,

```math
L_N(r,I)=\frac{d}{r}L_N(d,I)+o(N). \tag{1}
```

Then $`|V_N\triangle g[N-1]|=o(N)`$. By [sharp template stability](../template-stability/README.md#1-theorem), with an absolute $`K`$, for all sufficiently large $`N`$,

```math
|g[N-1]\setminus V_N|\le
  \log^* N+K+K N\sqrt{p_N(V_N)}. \tag{2}
```

Here $`\log^*`$ counts iterations of the natural logarithm until the value is at most one.

For example (1) requires $`L_N(4,I)=L_N(2,I)/2+o(N)`$ and $`L_N(6,I)=L_N(2,I)/3+o(N)`$. It puts no restriction on the relative counts of odd and even labels by themselves. We assume no joint distribution for selection of multiples.

## 2. A finite consequence

Fix a constant $`C\ge1`$. For some integers $`Q,N_0`$ the following holds at every $`N\ge N_0`$ and every $`g`$. Suppose

```math
p_N(V_N)\le1/Q,\qquad
|V_N\setminus g[\lfloor CN\rfloor]|\le N/Q,\qquad
|V_N\setminus g[N]|\le(1/4+1/Q)N.
```

In (1) require absolute error at most $`N/Q`$ for $`r\le Q`$ and intervals $`(j/Q,k/Q)`$ with $`0<j<k\le Q^2`$ integral. Then (2) holds. Furthermore if $`|V_N|=N-1`$, there exists $`t`$ with $`\|vt\|\ge1/N`$ for every $`v\in V_N`$.

Indeed choose a fixed positive proximity threshold on $`|g[N-1]\setminus V_N|/N`$ sufficient for sharp template stability and the [replacement theorem](../bounded-height/replacement.md#statement). If no $`Q,N_0`$ forced this threshold, take counterexamples with $`Q,N\to\infty`$. Approximating fixed endpoints by mesh endpoints costs $`O(N/Q+1)`$ by distinctness, so (1) holds. This contradicts §1. The cited theorems then give both claims, without an effective value for $`Q`$.

## 3. Proof guide

The labels not divisible by $`g`$ number $`o(N)`$ by tightness. Discarding them costs $`o(1)`$ in coverage probability and division of the remaining speeds by $`g`$ preserves uniform time probabilities.

* [Stability with a parity bias](parity.md) treats the resulting unit grid. A hole above half the interval is matched to its first selected multiple. This bounds the upper-half deficit by crediting specific portions of the exterior mass. Odd labels below half must be present up to a negligible error.
* [Weighted windows for even inputs](window.md) combine transverse tests of a label and of the pair consisting of that label and its double. The resulting lower-half deficit bound is incompatible with the total size unless all the exterior mass lies on even labels between $`N`$ and $`2N`$. In that case the full lower half follows and [the lower-half criterion](../half-interval/README.md#1-two-criteria) applies.

## 4. Finite checks

Compile [the checker](check_angles.cpp) with assertions enabled, using a C++17 compiler with signed 128-bit integers. Run it on [the supplied weights](angles.txt).

```sh
g++ -O3 -std=c++17 check_angles.cpp -o check_angles
./check_angles < angles.txt
```

It verifies 525 weighted tests on three overlapping parameter ranges, enclosing the bounded part by interval subdivision and the infinite tail by a rational comparison.
