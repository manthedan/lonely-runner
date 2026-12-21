# Three simultaneous large values

## 1. Statement

Use the scales and smoothness assumptions of [Theorem 2](lifts.md#1-setup), including $`c=\tau/(20\lceil 2/\tau\rceil)`$. Assume also

```math
h P^2\le H^{-2\tau} M^2.
```

Let $`V_2,V_3`$ be two sets as in that theorem with $`V_i\subset[Y/2,Y]`$. Use the same $`Y=Nh`$ and assume

```math
\gcd(v,w)\le h\qquad(v\in V_2,\ w\in V_3).
```

Write $`B_{i,p}`$ for their sums. For a third set $`V_1\subset[1,Y]`$ of at most $`N`$ integers with coefficients of magnitude at most one, define

```math
D_p(s)=\frac1N\sum_{\substack{v\in V_1\\p\nmid v}} c_v
\sum_{n\in\mathbb Z}\psi_1(pn/M)e(n v s),
```

where $`\psi_1`$ is smooth with uniform bounds as there, supported away from zero. All three sets can have separate smooth functions and separate complex coefficients. In $`D_p(p t)`$ the multiplier $`m=pn`$ is divisible by $`p`$, in the other two sums $`m`$ is prime to $`p`$.

**Theorem 3.** Set $`\delta=c/20`$. For each prime $`P\le p\le2P`$, let $`\mathcal T_p`$ be the set of $`t`$ on the circle where all three of

```math
\begin{aligned}
  &\sup_{|\xi|\le1}|D_p(p(t+\xi/X))|,\\
  &\sup_{|\xi|\le1}|B_{2,p}(t+\xi/X)|,\qquad
    \sup_{|\xi|\le1}|B_{3,p}(t+\xi/X)|
\end{aligned}
```

are at least $`H^{-\delta}`$. Then

```math
\sum_{P\le p\le2P}|\mathcal T_p|
  \ll H^{-c/4}\frac M N. \tag{1}
```

Equivalently the total number of cells of length comparable to $`1/X`$ meeting these sets, counted separately at each prime, is $`O(H^{-c/4}hM^2)`$. For this form enlarge the shift bounds by a fixed factor throughout. The proofs of Theorem 2 and [its rational alternative](lifts.md#4-a-rational-alternative-for-the-original-sums) use only bounded shifts.

## 2. Common support for the first position

Put

```math
D^*(s)=\sup_{p,\ |\xi|\le1}|D_p(s+p\xi/X)|.
```

We have

```math
\int (D^*)^2\ll H^{o(1)}\frac M{NP}. \tag{2}
```

Indeed for any fixed $`U\subset V_1`$ take the sum

```math
\frac1N\sum_{v\in U}c_v\sum_n
\psi_1(\alpha Pn/M)e\left(nv s+\alpha Pn v\xi/X\right),
  \qquad 1\le\alpha\le2,\quad|\xi|\le1.
```

The squared supremum in $`(\alpha,\xi)`$ is bounded by a constant times the sum of the integrals over that rectangle of the squared derivatives of orders $`(0,0),(1,0),(0,1),(1,1)`$, by applying the one-dimensional Sobolev inequality twice. Differentiating preserves the uniform coefficient bounds since $`|n|\ll M/P`$ and $`v\le Y`$. Every frequency $`n v`$ is nonzero, so has multiplicity $`H^{o(1)}`$ by the divisor bound. Integrating also in $`s`$ and using Parseval therefore costs $`O(H^{o(1)}|U| M/(N^2 P))`$.

First take $`U=V_1`$. To subtract the missing labels, use the same estimate separately with $`U=\{v\in V_1:p\mid v\}`$ and bound the maximum squared by the sum of the squares. The sizes of these sets sum to $`O(N)`$ since $`P\ge H^\tau`$ and $`Y\le H^{C+1}`$. This proves (2).

## 3. Simultaneous lifts

Take $`0\le s<1`$. Choose the same shortest line for both $`V_2,V_3`$. Exclude their exceptional sets from Theorem 2 and also all arcs

```math
|s-b/q|\le C_1 H^{c/2} P/X,\qquad q\le h,
```

where $`C_1`$ is a sufficiently large fixed constant. The excluded measure is

```math
\ll H^{-c}\frac M{NP}+h^2 H^{c/2}\frac P X
  \ll H^{-c}\frac M{NP},
```

by the extra scale assumption. At any other $`s`$ at most one of $`V_2,V_3`$ satisfies (4) in [the rational alternative](lifts.md#4-a-rational-alternative-for-the-original-sums). If both did, (5) there would supply a common primitive generator $`(q,b)`$ with $`q`$ dividing at least one label of each set. The gcd assumption gives $`q\le h`$, contrary to the arc exclusion.

For $`t=(s+j)/p`$, $`0\le j<p`$, it follows that the number of pairs $`(p,j)`$ with $`t\in\mathcal T_p`$ is at most

```math
P^2 H^{-c/2+\delta}
```

at each nonexcluded $`s`$, by testing the position failing (4). Also $`D^*(s)\ge H^{-\delta}`$ is necessary, so the support in $`s`$ has measure $`O(H^{2\delta+o(1)} M/(NP))`$ by (2).

Integrate with $`dt=ds/p`$, using the trivial $`O(P^2)`$ at excluded points. This gives

```math
\sum_p |\mathcal T_p|
  \ll (H^{-c}+H^{-c/2+3\delta+o(1)})\,\frac M N,
```

as required.
