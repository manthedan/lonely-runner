# Shared centers at unrestricted return scales

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

If almost all winning length receives credit for a return, the return time lies close to a fixed rational grid. We allow any fixed factor of shared credit, any number of rational directions and arbitrary speed heights. The tolerance can be a sufficiently small constant times $`1/N`$. The allowance for uncredited length depends on the factor and can be very small.

## 1. The grid bound

For a set $`V`$ of at most $`N`$ distinct positive integers put

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}\left(
  \|vt\|>1/N\text{ for every }v\in V\right),
  \qquad S_\rho(\theta)=\{v\in V:\|v\theta\|\le\rho\},
```

with uniform $`t`$ and distance to the nearest integer. At each rational center $`z`$ modulo one the smallest $`v\in V`$ with $`vz`$ integral wins length $`2/(Nv)`$. Let $`M_V(A)`$ denote the total length won by $`A\subseteq V`$, and $`M(A)=M_A(A)`$. For fixed $`b\ge1`$ let $`C_b(V,S)`$ be the length of those wins for which there is **no** $`w\in S`$ at the same center with $`w\le bv`$.

**Theorem.** There are absolute $`\eta,c>0`$ such that for each fixed $`b\ge1`$ there are $`\delta_b,\lambda_b>0`$ and an integer $`K_b\ge1`$ with the following property. Take $`N`$ sufficiently large and $`p_N(V)\le\eta`$. With $`m=\lfloor .51N\rfloor+1`$, let $`B`$ be the $`m`$-th smallest speed and $`g`$ the largest integer dividing at least $`m`$ speeds. They exist. Take

```math
D=\operatorname{lcm}(1,\ldots,\lfloor b\rfloor),
  \qquad 0\le\rho\le c/(DN).
```

If $`C_b(V,S_\rho(\theta))\le\delta_b`$, the nearest point $`r`$ of $`(K_b g)^{-1}\mathbb Z`$ to $`\theta`$ is unique and

```math
|\theta-r|\le \rho/B,\qquad
M_V\big(U_r(\theta,\rho)\big)\ge\lambda_b,\qquad
U_r(\theta,\rho)=\{v\in V: vr\in\mathbb Z,\ |v(\theta-r)|\le\rho\}.
```

In fact the set

```math
\{v\in V:jv\in U_r(\theta,\rho)
\text{ for some integer }1\le j\le b\}
```

has at least $`m`$ members, and its own miss probability is at most $`1/2`$. The measure per period of the times satisfying the charge bound is at most $`2K_b g\rho/B`$.

This is an upper inclusion. The [larger allowance above one](../weighted-returns/README.md#2-a-fixed-grid) comes with a smaller range of tolerances. A bound above one at the present scale for unrestricted directions remains open.

## 2. Proof

Write

```math
S^{\downarrow b}=\{v\in V:jv\in S
\text{ for some integer }1\le j\le b\}.
```

The [competition inequality](elections.md) shows for arbitrary $`S\subseteq V`$ that

```math
C_b(V,S)\ge\psi_b(M(V\setminus S^{\downarrow b})),\qquad
\psi_b(x)=\frac{x^2}2\,2^{-6b/x}\quad(x>0),
  \qquad \psi_b(0)=0.
```

For $`b=1`$ this also bounds the original winning mass $`M_V(A)`$ below in terms of $`M(A)`$ for every $`A`$. The proof splits the competitors at random, using correlation of decreasing functions of independent prime valuations. It needs no covering hypothesis.

Let $`\epsilon>0`$ be small enough that $`4\epsilon`$ is below the threshold of the [torus theorem for a common start](../torus-lines/README.md#the-direction-that-almost-covers) and $`200\epsilon\le1/2`$. Take

```math
\delta_b=\psi_b(\epsilon),\qquad
\lambda_b=\psi_1(1/(2b)).
```

We use $`c=\epsilon`$ and $`\eta\le\epsilon`$ sufficiently small that $`B,g`$ exist and $`Q/g`$ is bounded by an absolute integer $`L`$, where $`Q`$ is the lcm of all positive integers dividing at least $`m`$ speeds. These facts follow from the common-start theorem and [the uniform ratios](../uniform-turnover/simultaneous.md#2-uniform-ratios). The latter applied on almost covers gives the asserted uniform bound for small enough $`\eta`$ by contradiction with a sequence for which $`p_N(V)\to0`$ and $`Q/g\to\infty`$.

Put $`S=S_\rho(\theta)`$ and $`T=S^{\downarrow b}`$. The competition inequality yields $`M(V\setminus T)\le\epsilon`$ by monotonicity. Hence $`p_N(T)\le2\epsilon`$ by the union bound on the intervals elected in $`V\setminus T`$.

For every $`v\in T`$ choose $`j\le b`$ with $`w=jv\in S`$, and put $`r_v=\operatorname{round}(w\theta)/w`$. Then $`Dv r_v`$ is integral and $`|v(\theta-r_v)|\le\rho/j`$. For independent uniform $`t,x`$ on $`[0,1)`$, replace $`v(t+xD\theta)`$ by $`vt+xDv r_v`$. The initial time is uniform conditionally on $`x`$. The change in hit probability at any label, counted by symmetric difference, is at most $`2D\rho`$. Thus the integral forms $`(v,Dv r_v)`$ leave uncovered measure at most $`4\epsilon`$ on the two-torus. By the common-start theorem there is one $`r`$ with at least $`m`$ speeds $`v\in T`$ on $`r_v=r`$, and those forms leave uncovered measure at most $`200\epsilon`$. Call their labels $`T_0`$. Since $`t+xDr`$ is uniform modulo one, $`p_N(T_0)\le1/2`$.

In particular $`B|\theta-r|\le\rho`$, and $`\operatorname{den}(Dr)`$ divides $`Q`$. Take $`K_b=D L!`$. Then $`r\in(K_b g)^{-1}\mathbb Z`$. At least $`2m-N`$ multiples of $`g`$ are at most $`B`$, so $`B/g>N/50`$. This proves uniqueness for large $`N`$ and gives the measure bound by summing lengths around the grid points.

Finally each $`v\in T_0`$ has its chosen $`w=jv\in U_r(\theta,\rho)`$. Every center in the election on $`T_0`$ thus has at least $`1/b`$ of its width in the election on $`U_r(\theta,\rho)`$. Consequently

```math
M(U_r(\theta,\rho))\ge M(T_0)/b\ge 1/(2b).
```

Apply [the competition inequality at $`b=1`$](elections.md#1-statement) for the original winning mass. Also $`T_0\subseteq U_r(\theta,\rho)^{\downarrow b}`$, giving the claimed size and miss bounds.

## 3. Finite checks

Run [the diagnostic](check_competition.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_competition.py
```

It checks the split identity on prime valuations and the cost of multiple competitors at centers of small systems. The asymptotic input in the grid statement is the common-start theorem and the bound on the ratios of the common divisors.
