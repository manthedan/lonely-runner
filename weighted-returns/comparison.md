# Using the same avoidance at both times

[Main results and proof index](README.md)

We finish the [line assertion](README.md) using the notation of [the resonant argument](resonant.md). Use $`O=W_r\cup W_f`$ and precisely the [retained centers of §3](resonant.md#3-keeping-the-intervals-we-will-count). Put

```math
M=\frac2N\sum_{v\in O}\beta_v,\qquad
S(h)=\sum_{v\in O}\beta_v\min(vh,2/N).
```

Choose a small absolute constant $`\delta>0`$ as specified below. Take $`0<\delta_0<\delta/2`$ independently of the fixed factor $`b\ge1`$. By (R) we have $`M\le1+\delta`$ for large $`N`$.

Use independent uniform $`t`$ on the circle and $`m'`$ on the integers in $`[0,H)`$. Let $`F`$ be the set of $`t`$ missed by the ordinary core, of measure $`\pi_N`$. On $`F`$ some original winner from $`O`$ hits at actual time $`t+m'\vartheta`$ except on an event of probability $`o(1)`$, by almost coverage, the discards and the shift errors for the core. We will choose an event $`E`$ inside $`F`$ on which almost all these times also have a **retained** hit. The need to keep this property for both times motivates the use of the same avoidance conditions twice.

## 1. Excluding large weights

At a projected center $`z`$ let $`\Lambda_z(t)`$ be the sum of $`1/q_v`$ over all active tests of $`W_r`$ at $`t`$ with displacement zero, **before** the extra deletions involving the core. Write $`\Lambda(t)=\sum_z\Lambda_z(t)`$. Each speed supplies at most $`q_v v`$ centers per period of length $`2/(Nv)`$ before weighting, so $`\int\Lambda\le2`$.

Fix a large integer $`J_0`$, put $`\lambda=1/J_0`$ and call $`z`$ heavy at $`t`$ if $`\Lambda_z(t)>\lambda`$. Let $`E`$ require both of the following conditions.

* $`t\in F`$, $`\Lambda(t)\le J_0`$ and $`t`$ is outside the exceptional set for more than one active slope per center from [the clipping argument](resonant.md#5-clipping-the-profiles).
* At each heavy center, $`m'`$ avoids every active test whose modulus has only prime factors at least $`P`$.

There are at most $`J_0/\lambda`$ heavy centers under the first restriction, so the second involves at most that many towers at any prime. Denote the ideal probability of this decision by $`e(t)`$, including the time restrictions. We will take $`J_0\to\infty`$ sufficiently slowly after obtaining the estimates for each fixed $`J_0`$.

By [the tower estimates and interval comparison](towers.md), the probability of $`E`$ is $`\int e+o(1)`$. At each eligible $`t`$, (3) there gives $`e(t)\ge\exp(-4\Lambda(t))`$. Thus by Jensen over $`F`$ and then discarding the ineligible times,

```math
\Pr(E)\ge\pi_N\exp(-8/\pi_N)-2/J_0-o(1), \tag{6}
```

interpreting the expression at zero by continuity.

Active tests at heavy centers with a prime below $`P`$ can be ignored at cost $`o(1)`$. Indeed at each such center all the tests use one tower per prime. A match implies one prescribed residue for some $`p<P`$ modulo the least power of $`p`$ exceeding $`L^6`$, by the [valuation strip](resonant.md#1-a-gap-for-denominators-and-errors). Its probability is at most $`L^{-6}+1/H`$. Thus such hits under the time restrictions cost at most $`(J_0/\lambda)P(L^{-6}+1/H)=o(1)`$ for fixed $`J_0`$.

## 2. The tests removed because of core speeds

A resonant winner removed in [§3](resonant.md#3-keeping-the-intervals-we-will-count), if it hits at actual time, gives an active matched test at $`t`$ up to the $`o(1)`$ shift error. At its projected center $`z`$, some core speed $`u\le b v`$ with the same slope gives a center as well. In particular $`uz`$ is integral, and

```math
|t-z|\le1/(Nv)\le b/(Nu).
```

On $`E`$ we have already accounted for heavy centers. At any remaining center the probability in $`m'`$ of **any** active match is at most $`(1+A/H)\lambda`$, by the individual bounds $`1/q_v+1/H`$ and $`q_v\le A`$. The integral in $`t`$ of the number of possible centers in the last display is at most $`2b`$, by summing over the core speeds. Thus the probability of an omitted hit on $`E`$ is $`O(b\lambda)+o(1)`$. There are no such deletions in $`W_f`$. It follows that on $`E`$ we have a retained outside hit with error tending to zero as $`J_0`$ grows slowly.

## 3. The comparison at two times

Let $`E_h`$ require $`E`$ at both $`(t,m')`$ and $`(t+h,m')`$, with ideal probability $`e_h(t)`$. Let $`Z_h`$ be the event that a single retained interval of $`O`$ contains $`t+m'\vartheta`$ and $`t+h+m'\vartheta`$, using one real lift. We claim, uniformly for $`h\ge0`$,

```math
\Pr(E_h\cap Z_h)
  \le (M-S(h))\Pr(E_h)+o(1). \tag{7}
```

The second avoidance doubles the allowed number of towers, which stays bounded for each fixed $`J_0`$. In particular $`\Pr(E_h)=\int e_h+o(1)`$ by the interval comparison.

Every retained resonant interval also survives in its separate slope election with the extra core rule. After the shift comparison, at a total cost $`o(1)`$, a hit at the two times requires a matched test at $`x=t+h/2`$ of the narrowed length, still active at $`t`$ on the original length. Heavy centers at $`t`$ are excluded up to the error in §1. At every other center all narrowed tests form a union on a single tower at each prime. Its ideal probability is $`p_{z,h}(x)\le\Lambda_z(t)\le\lambda`$.

Apply [the union estimate (2)](towers.md) to this union with the avoidance in $`E_h`$. The additive errors sum after integration to $`o(1)`$ since $`\int\Lambda\le2`$. In the main terms take the union bound over the remaining centers and dominate their sum of ideal probabilities by $`Q_{\lambda,h}(t+h/2)`$, including also the clipped heavy terms. We obtain a bound for the resonant contribution of

```math
\int e_h(t) Q_{\lambda,h}(t+h/2)\,dt+o(1)
  \le \Pr(E_h)\int Q_{\lambda,h}
  +O(\lambda^{1/4})+o(1)
```

using [the centered estimate (5)](resonant.md#5-clipping-the-profiles). By [(4)](resonant.md#4-centers-after-shifting),

```math
\int Q_{\lambda,h}\le
  \sum_{v\in W_r}\beta_v(2/N-vh)_++o(1).
```

For the far contribution use [the narrowing estimate](far.md#4-narrowing-with-fixed-masks) at $`t+h/2`$ with the decision of $`E_h`$, translated in $`t`$. Its upper bound is

```math
\Pr(E_h)\sum_{v\in W_f}\beta_v(2/N-vh)_++o(1).
```

Adding gives (7) up to the additional $`O(\lambda^{1/4})`$ error. All estimates for fixed $`J_0`$ are uniform over the indicated decisions and in $`h`$. We may now take $`J_0\to\infty`$ sufficiently slowly throughout §§1–3.

## 4. The comparison forces core coverage

Suppose along a subsequence that $`\pi_N`$ stays bounded away from zero. Then so does $`\Pr(E)`$ by (6). On $`E`$ we have $`Z_0`$ except with probability $`o(1)`$, so $`M\ge1-o(1)`$ by (7). In particular $`|O|\ge(1/2-o(1))N`$, so $`|C|\le .51N`$ eventually. By the [common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers) we have $`\pi_N\ge p_*`$ for an absolute $`p_*>0`$. Thus $`\Pr(E)\ge p_*\exp(-8/p_*)/2=:p_0`$ eventually.

Let $`K_h`$ count retained intervals of $`O`$ containing exactly one of the two actual times. On $`E_h`$ both actual times have a retained outside hit up to exceptional probability $`o(1)`$, by §2 and translation invariance. If $`Z_h`$ fails there must be at least two membership changes. Therefore

```math
(S(h)-\delta)\Pr(E_h)
  \le \tfrac12\mathbb E K_h(K_h-1)+o(1).
```

As in [the retained comparison](../projection-cuts/turnover.md#1-a-comparison), fix an integer $`I>2/p_0`$, choose $`a>0`$ with $`S(a)=2\delta`$, and average at $`h=ju`$ for $`1\le j<I`$ with $`u`$ uniform on $`[a,2a]`$. Here $`S(ja)\in[2\delta,2I\delta]`$ by monotonicity and concavity, and $`\delta<1/4`$ suffices for the choice of $`a`$. The [product estimate](../uniform-turnover/product.md) with $`\gamma=1/10000`$ gives

```math
\mathbb E_u\Pr(E_{ju})\ll (2I\delta)^\gamma+o(1)
```

since the actual time is uniform. The implied constant is absolute. Use

```math
Z=\sum_{j=0}^{I-1}1_E(t+ju,m'),\qquad Z(Z-1)\ge2(Z-1)
```

and average to get $`2(Ip_0-1)\ll I^2(2I\delta)^\gamma+o(1)`$, impossible for sufficiently small fixed $`\delta>0`$. This proves $`\pi_N\to0`$.

## 5. Passing to the line

For each $`v\in C`$, $`a'_v=v r_v`$ is integral and $`|v\vartheta-a'_v|\le D/(NH^*Y^2)=o(1/N)`$. Using independent uniform $`t,u\in[0,1)`$, replace $`v(t+u\vartheta)`$ by $`v t+u a'_v`$. The change costs $`o(1)`$ in union measure by summing the individual errors. The resulting integer forms almost cover the two-torus. By [the common direction theorem](../torus-lines/README.md#the-direction-that-almost-covers), some single direction retains almost coverage. It contains at least $`\lfloor .51N\rfloor+1`$ speeds by the same measure bound, since a primitive integer linear form is uniform on the circle. Writing the common slope $`a'_v/v=D r'`$ gives exactly the asserted line.
