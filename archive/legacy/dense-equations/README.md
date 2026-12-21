# Almost coverage forces small pair heights or a dense three-term equation

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

If a list leaves very little time uncovered, either many pairs have bounded height relative to a fixed power of the number of runners, or **one equation with bounded integer coefficients holds on a positive fraction of the possible input pairs**. In the second case the additive energy is a positive fraction of the cubic scale. The constants are absolute and ineffective.

Let $`V`$ be a set of at most $`N`$ distinct positive integers of arbitrary size. Write

```math
\begin{aligned}
  p_N(V)&=\Pr_t(\|vt\|>1/N\text{ for all }v\in V),\\
  H(x,y)&=\max(x,y)/\gcd(x,y),\\
  E(V)&=\#\{(x,y,z,w)\in V^4:x+y=z+w\}
\end{aligned}
```

for uniform time on the circle and distance to the nearest integer. Let $`\beta=2.71397957871768\ldots`$ be the exact constant of [Compatible branches, Theorem 1](../branches/README.md#1-a-bound-for-weighted-triples).

## 1. The dichotomy

**Theorem.** There exist absolute constants $`0<\delta<1/2`$, $`B,C<\infty`$ and $`N_0`$ such that whenever $`N\ge N_0`$ and $`p_N(V)<\delta`$, at least one of the following holds.

1. At least $`\delta N^2`$ ordered pairs have $`H(x,y)\le N^{\beta-\delta}`$. Moreover some integer $`g\ge1`$ has

```math
\#\{v\in V:g\mid v,\quad v\le g N^{\beta-\delta}\}
\ \ge\ N\exp(-C\log N/\log\log N).
```

2. There is a primitive integral triple $`(a,b,c)`$ with $`abc\ne0`$, $`\max(|a|,|b|,|c|)\le B`$ such that at least $`\delta N^2`$ ordered triples in $`V^3`$ satisfy

```math
ax+by+cz=0,\qquad
\min(H(x,y),H(x,z),H(y,z))>N^{\beta-\delta}.
```

In particular an almost cover, meaning $`p_N(V)\to0`$, with $`E(V)=o(N^3)`$ satisfies conclusion 1 for all large $`N`$. This removes the quantitative rate of energy decay in [Long paths](../long-paths/README.md) and [Divisor paths](../divisor-paths/README.md). The theorem does not establish separation at $`1/N`$.

## 2. Proof

At any fixed polynomial height $`V\subset[1,N^{C_*}]`$ the [central score argument](proof.md) gives the two alternatives without the grid statement. Indeed, if there were no such constants, choose counterexamples with $`\delta=1/j`$, $`B=j`$ and $`N`$ increasing to infinity. These lists satisfy the hypotheses of that argument. It gives a fixed bounded equation on a subsequence with $`\gg N^2`$ solutions, all three pair heights above $`N^{\beta-1/j}`$, which contradicts failure of conclusion 2.

At polynomial height the grid statement follows with a constant depending on the fixed height exponent and the pair density. Take a speed $`x`$ with at least $`\delta N`$ partners from conclusion 1. Among the divisors of $`x`$ one value $`g=\gcd(x,y)`$ occurs for at least $`N\exp(-O(\log N/\log\log N))`$ partners. This follows by [counting prime factors](../long-paths/README.md#1-main-theorem). All such $`y`$ satisfy $`y/g\le N^{\beta-\delta}`$.

Now take the absolute $`C_*`$ from [Fixed height, Theorem 1](../fixed-height/README.md). Every almost cover has a sublist which still almost covers, using the original $`N`$, and which lies in $`[1,N^{C_*}]`$ after division by its gcd. Apply the polynomial-height result with its fixed constants. Restoring the common factor preserves the pair heights and homogeneous equations and scales the grid step by that factor. Restoring the other speeds preserves all lower bounds on counts.

For clarity about the margin, if general-height counterexamples existed for every smaller $`\delta`$ with the same $`B,C`$, take such a sequence with $`\delta\downarrow0`$. The fixed-margin pair conclusion implies the required pair conclusion with the smaller margin. In the equation conclusion the new threshold $`N^{\beta-\delta}`$ is larger. If it removes even half the solutions, some one pair position contributes a fixed positive multiple of $`N^2`$ pairs below or at this new threshold, since a pair determines its completion. Count gcds on the normalized sublist as before to get the grid. Choose $`C`$ large enough from the outset for one sixth of the fixed pair density too. Otherwise the remaining solutions give conclusion 2. Either outcome contradicts the choice of counterexamples.

## 3. Additive consequences

Conclusion 2 implies $`E(V)\ge\delta^2 N^3`$. Indeed, for $`r(s)=\#\{(x,y)\in V^2:ax+by=s\}`$,

```math
\sum_{z\in V}r(-cz)\le\sqrt{N\sum_s r(s)^2}\le\sqrt{N E(V)}.
```

The second moment counts coincidences $`a(x-x')=b(y'-y)`$, so the last inequality follows by Cauchy–Schwarz on the two scaled difference counts. In particular, if conclusion 1 fails then $`V`$ contains a subset $`U`$ with

```math
|U|\gg N,\qquad |U-U|\ll |U|.
```

Use the [four-step graph argument](../long-paths/README.md#3-consequence-for-a-positive-fraction-of-the-list) with any fixed $`K>\delta^{-2}`$. All constants are absolute.

There is also a useful restriction on which triples can supply the second conclusion. If $`W\subset V`$ has $`E(W)=o(N^3)`$, the triples meeting $`W`$ contribute $`o(N^2)`$ solutions to any one such equation, uniformly in the nonzero coefficients. For example for $`x\in W`$ the second moment just used is at most $`\sqrt{E(W)E(V)}`$ and $`E(V)\le N^3`$. The other positions follow by permutation. In the proof we give a restriction for triples with varying coefficients too.

## 4. Proof map and checks

* [The proof at polynomial height](proof.md) separates the three ranges of coefficients. The [long-path reduction](../long-paths/reduction.md) controls coefficients as large as a fixed positive power. We use [paths with unequal gcds](../freeze/README.md) at intermediate sizes. [Three retained hits](../rescaled-triples/README.md) and [one discarded hit](../mixed-triples/README.md) treat the slowest growth.
* The [finite checks](check_equations.py) test the transfer across pair thresholds, the common-factor normalization and the mixed energy inequalities on finite sets. Run the following with assertions enabled.

```sh
python3 -IB check_equations.py
```
