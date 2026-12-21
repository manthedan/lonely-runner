# Return times up to and beyond the Lonely Runner radius

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals of the Lonely Runner problem cover nearly all times. A return means that all but a little less than half the speeds are close to zero at one time. We bound the measure of the return times at the full radius $`1/N`$ up to a factor $`N^{o(1)}`$. For lists of moderate normalized height we get smaller losses and, below a quadratic threshold, the same fixed rational grid as at much finer tolerances.

## 1. Results

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers of arbitrary size, with

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\ \text{for every }v\in V)\longrightarrow0.
```

Here $`\|\cdot\|`$ is distance to the nearest integer and $`t`$ is uniform. Throughout, keep the original $`N`$ on sublists.

Use either setting from [the fixed grid theorem](../period-grid/README.md).

* In general take $`m=\lfloor0.51N\rfloor+1`$ and $`\beta=1/2`$.
* If $`\sup_{a\ge1}|V\cap a[CN]|=o_C(N)`$ for every fixed $`C>0`$, one may take $`m=\lceil0.749N\rceil`$ and $`\beta=0.50023`$. Here $`a[CN]`$ denotes the first $`\lfloor CN\rfloor`$ positive multiples of $`a`$.

Let $`B`$ be the $`m`$th smallest speed and $`G`$ the largest positive integer dividing at least $`m`$ speeds. These exist for large $`N`$. Write $`M=B/G`$. Fix $`0<\epsilon<0.01`$, and set

```math
\mathcal R_\rho=\{\theta\in\mathbb R/\mathbb Z:
\#\{v\in V:\|v\theta\|>\rho\}\le(\beta-\epsilon)N\}.
```

**Theorem 1.** There are positive constants $`c,C,K`$ depending only on the setting and $`\epsilon`$ such that for all sufficiently large $`N`$ and every $`0<\rho\le N^{-1/2}`$,

```math
\boxed{\displaystyle
  c\frac{\rho}{M}\le|\mathcal R_\rho|\le
  \frac{\rho}{M}\big(1+N\rho(\log N)^K\big)^C
  \exp\!\left(C\frac{\log N}{\log\log N}\right).}
```

If $`M\rho^2\le cN`$, we may replace the exponential factor by $`(\log N)^C`$. If $`M\rho\le cN`$, we may replace the entire factor after $`\rho/M`$ by $`C`$.

In particular at $`\rho=1/N`$ the order of the measure up to $`N^{o(1)}`$ is $`1/(NM)`$ at **all** heights. The loss is at most a fixed power of $`\log N`$ for $`M\le cN^3`$ and at most a constant for $`M\le cN^2`$. These improvements also hold at $`M=O(N^3)`$ and $`M=O(N^2)`$ respectively when $`\rho=o(1/N)`$.

In the upper bounds we prove a covering by arcs of radius $`C\rho/B`$, with at most $`G`$ times the corresponding factor many arcs after adjusting constants.

**Theorem 2.** In the range $`M\rho\le cN`$, including $`\rho=0`$, the covering has a common grid. There are fixed positive integers $`D,K_1`$, with $`q=G/\gcd(G,D)`$, for which

```math
\mathcal N_{\rho/(DB)}(q^{-1}\mathbb Z)
\ \subseteq\ \mathcal R_\rho
\ \subseteq\ \mathcal N_{K_1\rho/B}((K_1G)^{-1}\mathbb Z).
```

Here $`\mathcal N_\delta`$ is the closed $`\delta`$-neighborhood modulo one. For each $`\theta\in\mathcal R_\rho`$ at least $`m-(\beta-\epsilon)N`$ of the speeds satisfy

```math
vr=\operatorname{round}(v\theta)
```

for the nearest point $`r`$ of the upper grid. A common sublist and a stronger statement for simultaneous returns are given in [the lattice argument](lattice.md).

The earlier [fixed grid theorem](../period-grid/README.md) gives the common grid at unrestricted height for $`\rho\le1/(N(\log N)^K)`$ with a sufficiently large constant $`K`$. We use that theorem at these fine tolerances. We do not know whether the constant-factor bound holds at unrestricted height for every $`\rho=o(1/N)`$.

## 2. Proof map

1. [Lattices of returns](lattice.md) chooses one canonical sublist. Each surviving set of returning speeds supports only boundedly many linearly independent vectors of rounded phases. This proves Theorem 2.
2. [Sampling at all heights](sampling.md) bounds the number of arcs. If too many possible returns survive some sampled tests, a new random test has a positive chance of decreasing that number by a factor of order $`\log N/(\log\log N)^2`$. A collision of translates would otherwise give a return at the earlier fine tolerance.
3. [Two returns at a time](pairs.md) proves the stronger estimate below the cubic threshold. A small sample detects common divisors of both the speeds and the two-by-two minors formed with a rounded phase. Many distinct directions on the sample would force a large intersection on which a three-column determinant has to vanish.

## 3. A test for linear height

The measure alone detects linear normalized height as in [the finer grid result](../period-grid/grid.md#3-further-consequences), now even somewhat above the clearance radius. For some fixed $`\gamma>0`$ and any sequence $`0<\rho\le N^{-1+\gamma}`$ we have

```math
|\mathcal R_\rho|\gg\rho/N
  \quad\Longleftrightarrow\quad M=O(N).
```

Indeed in the forward direction the general bound first gives $`M\ll N^{1+C\gamma+o(1)}`$. Taking $`(C+1)\gamma<1`$ and $`\gamma<1/2`$ yields $`M\rho=o(N)`$, so the constant-factor upper bound gives $`M\ll N`$. The converse follows from the lower bound.

As usual, $`M=O(N)`$ implies that for every $`T_N\to\infty`$ there is a sublist still almost covering whose maximum divided by its gcd is at most $`N T_N`$. Use the simultaneous cutoff in [the lattice argument](lattice.md#1-a-common-cutoff) with both losses tending to infinity slowly enough. Conversely any such sublist at a **fixed** normalized height $`O(N)`$ contains at least $`m`$ speeds eventually by the same argument, so $`M=O(N)`$.

## 4. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_rank.py
```

[The script](check_rank.py) tests 3,025 three-column matrices and 105,370 residual determinants, 7,992 packing comparisons and 357,899 cyclic collisions. It also checks the primitive-column criterion at 71,875 moduli and columns, and 24 instances of identical vectors of minors. These tests illustrate the finite calculations. The proofs do not require the tests.
