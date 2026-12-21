# Stability through four times the runner count from 63 divisibility tests

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We give a criterion for almost coverage by a list on a grid of length $`4N`$, allowing some speeds outside the grid. It uses only the counts of individual labels on intervals of indices. We test whether any of 63 specified classes occur too often. There is no assumption on joint patterns of membership. A separate [sampling theorem](transfer.md) works with arbitrary selections at every fixed height.

## 1. Result

Take at most $`N`$ distinct positive integer speeds $`V`$ and put

```math
p_N(V)=\Pr_\theta(\|v\theta\|>1/N\text{ for all }v\in V),
```

with uniform time modulo one and distance to the nearest integer. Allow any positive integer step $`g`$ and write

```math
A=\{1\le j\le4N:gj\in V\},\qquad
r=|g\{1,\ldots,N-1\}\setminus V|.
```

For $`P\ge63`$ let $`Q`$ be the product of all primes up to $`P`$ and put $`H_Q=\varphi(Q)/Q`$. The part of an integer supported on those primes is $`m`$ precisely when the integer has the form $`mj`$ with $`\gcd(j,Q)=1`$, for $`1\le m\le63`$. This class has natural density $`H_Q/m`$. For each such $`m`$ compare its normalized selection count with the ordinary selection count on the same interval. Set

```math
\Delta_m(A;P)=\sup_{I\subseteq[0,4]}
  \left(
  \frac{m}{N H_Q}
\#\{j:(j,Q)=1,\ mj\in A,\ mj/N\in I\}
  -\frac1N\#\{v\in A:v/N\in I\}
\right)
```

using all intervals $`I`$.

**Theorem.** There exist absolute $`P_0\ge63`$, $`\eta>0`$ and $`K<\infty`$ with the following properties. Fix any $`P\ge P_0`$. For all sufficiently large $`N`$ depending only on $`P`$, assume

```math
|V\setminus g A|\le \frac{\eta N}{Q^2},
  \qquad \max_{1\le m\le63}\Delta_m(A;P)\le\eta. \tag{1}
```

* If $`p_N(V)\le\eta/Q^2`$, then

```math
r\le\log^*N+K+K N\sqrt{p_N(V)}.
```

In particular, along an almost cover with (1) for fixed $`P`$, the list differs from $`g\{1,\ldots,N-1\}`$ by $`o(N)`$ speeds.
* If $`|V|=N-1`$, there is a time with $`\|v\theta\|\ge1/N`$ for every $`v\in V`$.

Here $`\log^*`$ counts iterations of the natural logarithm until the value is at most one. The constants in (1) are existential. If desired each supremum in (1) can be tested on a fixed finite mesh with a smaller tolerance. Round outwards and bound the increase of the ordinary term by twice the mesh size plus $`2/N`$.

For example, with $`o(N)`$ arbitrary outliers it suffices that for every fixed $`d\ge1`$ and interval $`I`$ the proportion of labels divisible by $`d`$ agree locally with $`1/d`$ in the sense

```math
\#\{v\in A:v/N\in I,\ d\mid v\}
  =d^{-1}\#\{v\in A:v/N\in I\}+o(N).
```

Indeed for a single fixed $`P\ge P_0`$ use inclusion-exclusion at the finitely many divisors $`d=me`$ with $`e\mid Q`$. This gives normalized discrepancy tending to zero on each fixed interval. The mesh observation gives (1). This hypothesis allows biases between different unit residues. More generally a single primorial cutoff $`Q`$ suffices in (1), and the counts there are one-sided.

The [previous height-three result](../scalar-three/README.md) used a condition on approximants for fixed patterns of multiples. We replace that condition here by [Szemerédi's theorem](https://arxiv.org/pdf/math/0404188#page=3) applied in ordinary arithmetic progressions, together with a coprimality estimate. The finite prices and the treatment of the lowest indices are also changed.

## 2. Limiting form

We first prove a statement with $`N`$ and $`P`$ both tending to infinity. Suppose

```math
N/Q^2\to\infty,\qquad Q^2 p_N(A)\to0,\qquad
|A|\le N,\qquad \max_{1\le m\le63}\Delta_m(A;P)\to0. \tag{2}
```

We claim that $`A`$ differs from $`\{1,\ldots,N-1\}`$ in $`o(N)`$ places.

On a further subsequence of any subsequence take a weak limit

```math
N^{-1}\sum_{v\in A}\delta_{v/N}\ \longrightarrow\
F(x)\,dx,\qquad 0\le F\le1,\qquad\int_0^4F\le1.
```

The density bound follows by comparison with the unrestricted grid. By (2), for every fixed interval $`I\subseteq[0,4]`$ and $`1\le m\le63`$,

```math
\limsup_N\frac{m}{N H_Q}
\#\{j:(j,Q)=1,\ mj\in A,\ mj/N\in I\}
  \le\int_I F.
```

Also the number of $`j`$ with $`(j,Q)=1`$ and $`j/N\in I`$ is $`(|I|+o(1))N H_Q`$, by counting each of the $`\varphi(Q)`$ classes.

Write

```math
h=1/16,\quad M=\int_0^h(1-F),\quad
D=\int_h^1(1-F),\quad T=\int_1^4 F.
```

We have $`T\le M+D`$. We will use two estimates.

1. [The sampling theorem](transfer.md#1-the-test) and [the price calculation](prices.md) give $`99999D\le86126T`$. The multiplier cutoff is 63 since $`4/s<64`$ for $`s>h`$.
2. [The estimate near zero](small.md) gives $`M\le11hT/5`$, by testing times close to fractions with denominator prime to $`Q`$.

Since

```math
\frac{86126}{99999}+\frac{11}{80}<1,
```

we have $`M=D=T=0`$. Thus $`F=1_{(0,1)}`$ almost everywhere. Counting in $`[0,1]`$ gives the claim on each extracted subsequence and therefore on the original sequence.

## 3. Passing to fixed tests

Take $`\alpha>0`$ small enough for both [sharp template stability](../template-stability/README.md#1-theorem) and [the replacement theorem](../bounded-height/replacement.md#statement). We show that for some $`P_0,\eta`$ as in §1, (1) and $`p_N(V)\le\eta/Q^2`$ imply $`r\le\alpha N`$ for all sufficiently large $`N`$ depending on $`P`$.

Otherwise, using $`\eta=1/i`$ and requiring $`P\ge\max(63,i)`$, choose $`P=P_i`$ and arbitrarily large counterexamples with this $`P`$. Take $`N\ge iQ^2`$. Each discarded speed costs at most $`2/N`$ in hit probability, and multiplication of uniform time by $`g`$ preserves its law. Thus

```math
p_N(A)\le3/(iQ^2).
```

Now (2) holds. The limiting conclusion contradicts $`r>\alpha N`$.

Template stability gives the first assertion of the theorem. For $`|V|=N-1`$ failure of the clearance conclusion implies $`p_N(V)=0`$. Thus $`r\le\alpha N`$, and the replacement theorem gives a contradiction.

## 4. Replay

Run the [checker](check_prices.py) with Python 3.10 or later, assertions enabled, and a C++20 compiler available as `c++`.

```sh
python3 -IB check_prices.py
```

The program checks [the table](prices.txt) by a rational interval sweep and a [finite subset search](cover.cpp). It verifies the comparisons of constants as well. The asymptotic implications are proved in the text.
