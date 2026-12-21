# The normalized height cutoff

[Main results and proof index](README.md)

## 1. A fixed grid

We prove [Theorem 1](README.md#1-results). We use the simultaneous restrictions and ratio bounds summarized in [the fixed grid argument for prime conditions](../return-primes/grid.md#1-two-simultaneous-restrictions). These inputs hold in the same two settings here and do not require a prime condition.

Every almost-covering sublist has at least $`m`$ speeds for large $`N`$, so $`B,G`$ exist. There is a fixed $`C_0`$ such that

```math
N/50\le 2m-N\le M=B/G\le N^{C_0}.
```

The lower bound counts multiples of $`G`$ among the first $`m`$ speeds. For the upper bound use [the polynomial height reduction](../fixed-height/README.md) to get a sublist still almost covering with maximum at most $`N^{C_0}`$ times its gcd. Its maximum is at least $`B`$ and its gcd at most $`G`$.

For any integer $`D`$ put

```math
q=G/\gcd(G,D),\qquad W_D=\{v\in V:v\le DB,\ q\mid v\}.
```

As $`D\to\infty`$ through factorials, $`W_D`$ still almost covers by the cited simultaneous restrictions since at most $`N-m`$ rows fail each initial test. Thus there is a fixed $`D`$ with $`|W_D|\ge m`$ for large $`N`$, by contradiction along $`D=i!`$. This proves the lower inclusion of (1). The middle one follows from $`N-m\le bN`$.

For the upper inclusion and the count at the rounded point, if no fixed choice works take failures along $`K=i!`$, $`i\to\infty`$, $`N>K^3`$. Write $`\theta\in\mathcal R_\rho(b)`$ for each offending angle. Let

```math
X=\min(KL^K,\exp(\sqrt{\log N})),
  \qquad L=\log(3+M/N^2).
```

Then $`X=N^{o(1)}`$, $`X\to\infty`$ and $`\log L=o(\log X)`$ by the polynomial bound on $`M`$.

Take $`D_i\to\infty`$ through factorials with $`D_i\le X`$. Use $`W_{D_i}`$ divided by $`q_i=G/\gcd(G,D_i)`$ and replace $`\theta`$ by $`q_i\theta`$. The divided list still almost covers, and its maximum $`U`$ satisfies

```math
U\le D_i^2 M,\qquad
\log\log\big(3\max(2,U/N^2)\big)=o(\log X)
```

by the preceding bounds. Also $`U`$ is polynomially bounded in $`N`$. The progression hypothesis in the second setting passes to the divided list by multiplying any progression back by $`q_i`$. Since $`\rho\le1/(NX)`$, at most $`bN`$ of these speeds fail the new near test.

Apply [the transfer (2)](transfer.md) and undo the multiplication. We obtain a rational $`r`$ and a sublist $`W\subseteq V`$ still almost covering for which every $`v\in W`$ with $`\|v\theta\|\le\rho`$ has

```math
vr\in\mathbb Z,\qquad |v(\theta-r)|\le\rho.
```

This gives at least $`m-bN`$ such speeds. With $`s`$ the reduced denominator of $`r`$, apply the simultaneous restrictions on $`W`$ as in [the upper inclusion proof](../return-primes/grid.md#2-the-upper-inclusion). With $`L_i=\lfloor\sqrt i\rfloor!`$, at least $`m`$ speeds are divisible by $`s/\gcd(s,L_i)`$ and satisfy $`v|\theta-r|\le i\rho`$. Indeed the starting size restriction is $`v\le\rho/|\theta-r|`$ when $`\theta\ne r`$, and may be omitted at equality. The former case forces $`\rho>0`$ by the positive count. Each starting test has at most $`bN`$ failures in $`W`$.

Thus $`B|\theta-r|\le i\rho`$ and $`s\mid L_i Q`$, where $`Q`$ is the lcm of the divisors occurring at least $`m`$ times in $`V`$. The cited ratio bound gives $`Q/G`$ a bounded integer, so $`s\mid KG`$ for large $`i`$.
 The distance bound is less than half a grid spacing since $`B/G\ge N/50`$ and $`N>K^3`$. This contradicts the chosen failures. The measure estimates follow by counting intervals in (1), which are disjoint within each grid for large $`N`$.

## 2. A common sublist for sampling

Fix $`\epsilon,\beta`$ as in Theorem 2. There are fixed positive integers $`K,D`$ with $`|W_D|\ge m`$ for which, writing

```math
W=W_D,\qquad u_v=v/q,\qquad
\rho_*=\frac1{KNL^K},\qquad L_0=KG/q\le KD,
```

we have, for all large $`N`$ and $`0\le t\le\rho_*`$,

```math
\#\{v\in W:\|u_v x\|>t\}\le(b-\epsilon/2)N
  \quad\Longrightarrow\quad
\operatorname{dist}(x,L_0^{-1}\mathbb Z)\le Kqt/B. \tag{3}
```

To prove this, otherwise take failures at $`D=i!`$, $`K=D^D`$, $`N`$ arbitrarily large as $`i\to\infty`$. Then $`W_D`$ still almost covers. Its corresponding parameters satisfy

```math
B\le B_W\le DB,\qquad q\le G_W,\quad G_W\mid Q,\qquad
L_W=\log(3+B_W/(G_W N^2))\le L+2\log D.
```

Apply Theorem 1 to the sequence $`W_D`$ at the angle $`x/q`$. For its fixed constant $`K'`$ we have $`K'L_W^{K'}\le K L^K`$ and $`K'G_W\mid KG`$ eventually, since $`L\ge\log 3`$ and $`Q/G`$ is a bounded integer. This gives (3), a contradiction.

For $`\theta\in\mathcal R_\rho(\beta)`$ write

```math
U_\theta=\{v\in W:\|v\theta\|\le\rho\}.
```

Then $`|U_\theta|\ge m-\beta N\ge\delta N`$ with $`\delta=\epsilon/4`$. Also at least $`\delta N`$ of these speeds have $`v\ge c_0B`$ for $`c_0=1/(2K)`$. Indeed apply (3) with $`x=2Kq\rho_*/B`$ and $`t=\rho_*`$. Its distance to the grid is $`x`$, since $`B/q\ge N/50`$ and $`L_0`$ is bounded. Thus more than $`(b-\epsilon/2)N`$ speeds in $`W`$ fail the test, all exceeding $`c_0 B`$.

At all tolerances in Theorem 2, the intervals of radius $`\rho/(DB)`$ about $`q^{-1}\mathbb Z`$ lie in $`\mathcal R_\rho(\beta)`$ since $`N-m\le\beta N`$ and all speeds of $`W`$ pass. They are disjoint for large $`N`$. This proves the lower bound of (2).
