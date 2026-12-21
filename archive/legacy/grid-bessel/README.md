# A nearly linear subcover with 75.2 percent of the speed budget

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The [height reduction beyond three quarters](../grid-span/README.md) gives an absolute positive margin without specifying its size. We give an explicit threshold using a quantitative packing estimate for intervals of different lengths.

## 1. Result

For at most $`N`$ distinct positive integer speeds $`V=V_N`$, use

```math
p_N(V)=\Pr_t\big(\|vt\|>1/N\text{ for all }v\in V\big)
```

with uniform time modulo one. Keep the same $`N`$ on sublists. At each distinct center modulo one keep the interval of length $`2/(Nv)`$ of the smallest speed $`v`$ giving that center. Write $`M_V(U)`$ for the sum of the lengths kept from $`U\subseteq V`$ by this rule.

**Theorem.** Suppose $`p_N(V)\to0`$ and

```math
\limsup_N M_V(V)\le1.504.
```

Then for every $`T_N\to\infty`$ there are nonempty sublists $`V'_N\subseteq V_N`$ for all sufficiently large $`N`$ such that

```math
p_N(V'_N)\to0,\qquad
\max V'_N/\gcd(V'_N)\le NT_N.
```

In particular the result holds if $`\limsup_N |V_N|/N\le0.752`$, since $`M_V(V)\le2|V|/N`$. The conclusion is a reduction to shorter lists of multiples. The possibility of almost covering at the reduced height remains open.

## 2. Saving the excess in the nearby-time argument

Use [the decomposition of the speeds](../grid-span/decomposition.md) after passage to a subsequence. Write $`S`$ for the grid part, $`F`$ for its ordinary miss indicator, $`P=\lim\int F`$ and $`q=1-P`$. Let $`W`$ consist of the remaining labels after the deletions of vanishing winning mass. Only intervals kept from $`W`$ in the original election are used. Their total mass tends to $`m`$, with

```math
M=m+q\le\limsup_N M_V(V)\le1.504
```

by the [winning mass of the grid part](../grid-span/decomposition.md#2-the-mass-of-the-grid-union). Assume $`P>0`$. By [the nearby-time inequality](../grid-span/anchor.md#1-the-clipping-kernel) we have $`m-1\ge P^2/2`$, so

```math
M\ge1.5+q^2/2,\qquad q<0.09.
```

Set $`\mu=53/100`$ and $`b=m-\mu\in(0,1)`$. For each speed $`v\in W`$ let $`E_v`$ be its retained numerators and use the clipping in the cited inequality:

```math
\ell_v=2/(Nv),\quad a_v=\min(\ell_v,L),\quad d_v=\ell_v-a_v,
  \qquad b_N=\sum_{v\in W}|E_v|a_v\to b.
```

Use $`X`$ for the count at the retained centers with the shortened lengths $`d_v`$, so $`\int X\to\mu`$. Put $`R=(X-1)_+`$. By [the quantitative packing estimate](packing.md#1-statement), since the extracted labels satisfy (1) there,

```math
\liminf_N\int R>e_0=461/100000. \tag{1}
```

We explain the modification to the [nearby-time proof](../grid-span/anchor.md#2-testing-at-nearby-times). At its fixed $`k`$ displacements, write $`H`$ for the indicator that at least one of the displacements lands in $`F`$. Average also over the $`k`$ sampled displacements according to the kernel there and put $`\theta_N=\mathbb E\int (1-H)`$. By the [shifted first moment](../grid-remainder/shifts.md), with the finite approximations of that proof, we have uniformly before the sampling average

```math
\int (1-H) X=\mu\int(1-H)+o(1).
```

Indeed $`H`$ is a Boolean combination of a fixed number of translates of $`F`$ and the intervals counted in $`X`$ are allowed deterministic subintervals at each speed. The bounded second moment of $`X`$ permits the approximation in $`L^2`$. Thus (1) implies

```math
\mathbb E\int H R \ge
  \max(0,e_0-\mu\theta_N)-o(1). \tag{2}
```

The expectation outside integrals denotes the displacement average.

In (2) of that argument, the near-center charge at expansion factor $`s>1`$ need only count the **union** of the intervals of lengths $`s d_v`$ on $`\{H=1\}`$. Every label with $`d_v>0`$ is slow for every sampled displacement. Thus the cost can be reduced by at least $`\int H R`$ at each $`s`$, by monotonicity of the excess under expansion. All other charges and the cancellation remain valid. In particular with

```math
I_T=(1-T^{-2})/2,\qquad J_T=1-1/T
```

we obtain, by [the final averaging there](../grid-span/anchor.md#4-the-ends-and-the-cancellation),

```math
\begin{aligned}
  I_T\left(b_N P_N-\frac{b_N}{k+1}\right)
  &\le (J_T m-I_T)(1-\theta_N)+\tfrac12 b^2\log T\\
  &\qquad -I_T\max(0,e_0-\mu\theta_N)+o(1),
\end{aligned}
```

where $`P_N=\int F`$. Use $`N\to\infty`$ along a subsequence with $`\theta_N\to\theta`$ at the fixed $`k`$. Divide by $`I_T`$ and take $`T\downarrow1`$. As $`0\le m-1\le\mu`$, we have

```math
(m-1)\theta+\max(0,e_0-\mu\theta)
\ \ge\ (m-1)e_0/\mu.
```

The right side is independent of $`k`$. Letting $`k\to\infty`$ now gives

```math
m-1\ge b P-b^2/2 + (m-1)e_0/\mu. \tag{3}
```

## 3. Closing the estimate

Write $`t=1-b=1+\mu-M+q`$. Rearranging (3) and completing a square gives

```math
\begin{aligned}
  M-\frac32
  &\ge tq-\frac{t^2}2+e_0(1-t/\mu)\\
  &= e_0-\frac12(1+\mu-M+e_0/\mu)^2
    +\frac12(q-e_0/\mu)^2.
\end{aligned}
```

On $`1.5\le M\le1.504`$, the first two terms on the last line minus $`M-1.5`$ decrease with $`M`$. At $`M=1.504`$ the difference is still $`45059/5618000000>0`$. This contradiction gives $`P=0`$.

The [finite grid alternative](../grid-span/decomposition.md#4-if-the-grid-part-already-almost-covers) now gives an almost covering sublist of the required height on the extracted subsequence. Apply the same argument along every subsequence and minimize uncovered measure over all eligible nonempty sublists at each $`N`$, as in [the original height reduction](../grid-span/README.md#3-proof). This proves the theorem.

## 4. Exact checks

Run the [arithmetic checks](check_bessel.py) with assertions enabled under Python 3.10 or later.

```sh
python3 -IB check_bessel.py
```

The script verifies the four rational gaps and the first-cell identities in a model on six positions with independent counts of intervals of two lengths. It checks 243 endpoint states. This illustrates the second moment argument. The passage to arbitrary speed scales is in [the proof](packing.md#2-counts-at-a-sequence-of-displacements).
