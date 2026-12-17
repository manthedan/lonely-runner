# From approximate returns to a line

[Main results and proof index](README.md)

Let $`V\subset[1,N^{C_0}]`$ consist of at most $`N`$ distinct positive integers for fixed $`C_0`$. Suppose $`p_N(V)\to0`$. Fix $`0<\epsilon<1/2`$. In this chapter let $`X=N^{o(1)}`$ with

```math
\frac{\log X}{\log\log N}\to\infty,\qquad
\#\{v\in V:\|v\theta\|>1/(NX)\}\le(1/2-\epsilon)N. \tag{1}
```

**Proposition.** There exist a rational $`r`$ and a sublist $`W\subset V`$ still almost covering such that each speed on $`W`$ satisfying $`\|v\theta\|\le 1/(NX)`$ has

```math
v r\in\mathbb Z,\qquad |v(\theta-r)|\le1/(NX). \tag{2}
```

We adapt the [earlier transfer](../common-periods/transfer.md). The new inputs are the [sieve for the far counts](sieve.md#2-prescribed-residues-and-far-counts) and a bound for the union of tests of large modulus at a single center.

## 1. Three classes of speeds

Choose positive integers $`J\to\infty`$ so slowly that setting $`Y=X^{1/(4000J)}`$ still gives $`\log Y/\log\log N\to\infty`$. Take $`A`$ with $`\log\log N=o(\log A)`$ and $`\log A=o(\log Y)`$. At each stage $`1\le j\le J`$ write

```math
H^*=X^{3/4}Y^{-10j},\qquad H=\lfloor H^*\rfloor.
```

Use the narrow and wide tests

```math
|v\theta-a/q|\le \frac1{N H^*Y^2},\qquad
|v\theta-a/q|\le \frac{Y^2}{N H^*}
```

respectively, for any reduced rational with $`1\le q\le Y^2`$.

Each wide test implies the next narrow test. Choose a stage with at most $`N/J`$ speeds passing the wide test alone and remove them at cost $`o(1)`$ in covered measure. Call those passing the narrow test resonant and those failing the wide test far. For each resonant speed the approximant is unique by spacing. Write $`q_0`$ for its denominator. Speeds passing the tolerance in (1) are resonant with $`q_0=1`$.

Take

```math
L=\log Y,\quad R=\log L,\quad P=L e^{-\sqrt R}/R^3.
```

Exactly as in [the single-divisor cutoff](../fixed-height/fibers.md#1-exposing-a-divisor), choose $`T\in[R^3,2R^3]`$ so only $`o(N)`$ resonant speeds satisfy

```math
T<\max_{p<P}\nu_p(q_0)\log p\le T+6R.
```

This is by averaging. Remove them at cost $`o(1)`$, and put

```math
D=\prod_{p<P}p^{\lfloor T/\log p\rfloor},\qquad
\vartheta=D\theta.
```

Thus $`D=Y^{o(1)}`$. For each remaining resonant speed we have

```math
v\vartheta=a_v/q_v+e_v,\quad (a_v,q_v)=1,\quad
q_v=q_0/(D,q_0)\le Y^2,\quad |e_v|\le D/(N H^*Y^2). \tag{3}
```

A denominator $`q_v`$ containing a prime below $`P`$ has a prime power divisor $`p^k>L^6`$ with $`p<P`$. Also

```math
\sup_{b\le Y^2}\sum_{p\mid b,\ p\ge P}1/p=o(1) \tag{4}
```

by the [prime reciprocal estimate](../fixed-height/fibers.md#1-exposing-a-divisor). For each far speed

```math
|v\vartheta-a/q|>Y/(NH^*)\quad(1\le q\le Y),
```

since dividing through by $`D\le Y`$ would otherwise give the wide approximation.

Call the remaining rows with $`q_v=1`$ the core. It contains every speed passing (1)'s tolerance. The total remaining outside mass, at $`2/N`$ per row including all far speeds, is at most $`1-2\epsilon`$.

## 2. Projected centers

Choose $`t`$ uniformly on $`[0,1)`$ and $`m`$ independently uniformly in $`[0,H)\cap\mathbb Z`$. The actual time $`t+m\vartheta`$ is uniform modulo one. On resonant rows replace the phase by $`vt+m a_v/q_v`$. By (3) the union of the comparison errors costs $`O(D/Y^2)=o(1)`$ by translation of the hit intervals. Far rows retain their actual phases.

The core now depends only on $`t`$. For any other resonant row the hit condition is

```math
|t-z|\le 1/(Nv),\quad z=j/(q_v v),\qquad
m a_v\equiv-j\pmod{q_v}. \tag{5}
```

Except on a set of $`t`$ of measure $`o(1)`$, at any one such active center the rational $`a_v/(q_v v)`$ is the same for every active row. Indeed if two rationals differ, their separation is at least $`\gcd(q_v v,q_w w)/(q_v v q_w w)`$. Hence by (3)

```math
\gcd(q_v v,q_w w)\le D q_v q_w(v+w)/(NH^*Y^2).
```

This gcd counts the shared centers, at cost $`2/(N\max(v,w))`$ per center. Sum over all pairs to get $`O(D Y^2/H^*)=o(1)`$.

Write the common rational as $`r_0/s`$ in lowest terms. Then $`s\le Y^2 N^{C_0}`$ and

```math
q_v=s/\gcd(s,v),\qquad m r_0\equiv-zs\bmod q_v. \tag{6}
```

In fact $`v/\gcd(s,v)`$ is a unit modulo $`q_v`$ and multiplying this congruence by that integer gives (5). All active tests at the center specify consistent residues.

Split the resonant outsiders into two groups. The first has $`q_v\le A`$ and all its prime factors at least $`P`$. The second contains everything else. For each group, counting labels with multiplicity, put

```math
c_z(t)=\sum_{v\text{ active at }z}1/q_v,\qquad
\Lambda=\sum_z c_z,\qquad Q_\lambda=\sum_z\min(\lambda,c_z).
```

For a group of mass $`\beta`$, $`\int\Lambda=\beta`$. At a reduced center of denominator $`k`$ availability requires just $`k\mid q_v v`$, and each radius is at most $`1/(2k)`$ since $`q_v\le Y^2\le N/2`$. Thus the nonincreasing clipped profiles are identical across reduced numerators, even before exceptional times are removed. By [the weighted variance bound](../fixed-height/scales.md)

```math
\int Q_\lambda\le\beta,\qquad
\|Q_\lambda-\textstyle\int Q_\lambda\|_2\ll\lambda^{1/4}\qquad(0<\lambda\le1). \tag{7}
```

A center is heavy for that group if $`c_z(t)>\lambda`$. At a single center of the second group, outside the exceptional times, the union of its tests has $`m`$-probability $`o(1)`$ uniformly. Indeed a hit with a prime below $`P`$ forces the prescribed residue in (6) modulo a power above $`L^6`$ of one such prime. Use the least power above this bound at each prime, at total cost $`O(P(L^{-6}+1/H))`$. For a hit with $`q_v>A`$ the sum of $`\log p`$ over matching prime powers $`p^k\mid s`$ in (6) must exceed $`\log A`$. Use only primes occurring in at least one active test, so each residue is well defined. The expected sum is at most

```math
\sum_{p\mid s}\frac{\log p}{p-1}+\frac{\log s}H\ll_{C_0}1+\log\log N.
```

This follows by splitting the primes at $`\log N`$ as in [the frequency estimate](frame.md). Markov's inequality gives $`o(1)`$ since $`\log A/\log\log N\to\infty`$. Thus all heavy hits from the second group together cost $`o(1)`$ for any fixed $`\lambda`$, since the expected number of these centers is at most $`\beta/\lambda`$.

## 3. Conditioning and the far speeds

Suppose the core misses measure at least $`\eta>0`$ on a subsequence. Choose a large fixed $`C`$ and restrict to times missed by the core, outside the exceptional set in §2, with the first group's $`\Lambda\le C`$. Call this set $`F`$ and take $`C`$ large enough for $`|F|\ge\eta/2`$. For fixed $`0<\lambda<1`$ and $`t\in F`$, let $`B(t,m)`$ indicate avoidance of all tests at heavy centers of the first group. Extend it by zero off $`F`$. It has at most $`C/\lambda`$ compatible towers per prime by (6).

Let $`b_*(t)`$ be the ideal probability of this decision with independent uniform prime-power coordinates in $`m`$. For $`t\in F`$,

```math
b_*(t)\ge e^{-4C},\qquad
\Pr_*(B=1,\ m\equiv c\bmod d)\le(1+o(1))b_*(t)/d
  \quad(1\le d\le Y^2). \tag{8}
```

Indeed conditioning on tests with moduli coprime to $`d`$ does not affect $`m\bmod d`$. To block all remaining tests one need avoid at most $`C/\lambda`$ residues at each shared prime, at cost $`o(1)`$ by (4). This gives the upper bound for any subfamily of the avoidances. Apply it successively to bound the conditional cost of each next heavy test by $`2/q_v`$. Since $`q_v\ge P`$ and their reciprocal sum is at most $`C`$, the product of the survival bounds is at least $`e^{-4C}`$ for large $`N`$.

Write $`b_0=\int b_*(t)\,dt\ge(\eta/2)e^{-4C}`$. By [the interval sieve (1) and (4)](sieve.md), the actual probability of $`B=1`$ is $`b_0+o(1)`$, and the second bound of (8) holds for the actual shifts with an additive error $`o(1)/d`$. Here $`Y^2\le H^{1/3}`$. Thus for either group the probability of $`B=1`$ together with a light hit is at most

```math
\int b_*(t)Q_\lambda(t)\,dt+o(1)
  \le\beta b_0+O(\lambda^{1/4})+o(1),
```

by the union bound, (7) and $`\int Q_\lambda\le\beta`$. By [the weighted sieve estimate (5)](sieve.md#2-prescribed-residues-and-far-counts), the probability of $`B=1`$ and a far hit is at most $`\beta_f b_0+o(1)`$, where $`\beta_f`$ is the mass of the far rows. Choose the least speed at each center within the far list. Its retained count detects all far hits and has mean at most $`\beta_f`$.

On $`B=1`$ the core and first-group heavy hits are excluded. The second-group heavy hits have probability $`o(1)`$ by §2. Since the original list almost covers and all deletions and replacements cost $`o(1)`$, we obtain

```math
b_0\le (1-2\epsilon)b_0+O(\lambda^{1/4})+o(1).
```

This is impossible for $`\lambda`$ fixed sufficiently small after $`C`$ and then $`N`$ sufficiently large. The core therefore almost covers.

## 4. The integer lift

On core rows $`a_v`$ is the nearest integer to $`v\vartheta`$ by (3). Take independent uniform $`t,u\in[0,1)`$. Using the integer linear form $`v t+u a_v`$ instead of $`v(t+u\vartheta)`$ changes the union by at most $`2D/(H^*Y^2)=o(1)`$ in measure. Hence the integer forms almost cover the two-torus. By [the theorem for a common start on a torus](../torus-lines/README.md#the-direction-that-almost-covers) one line of rows still almost covers. Let $`W`$ be their speeds and write the common slope as $`D r`$. The sublist $`W`$ itself almost covers on the time circle since either the primitive form on that line or its nonzero first coordinate times uniform time has uniform phase.

For $`v\in W`$ passing the original tolerance, $`a_v=D\,\operatorname{round}(v\theta)`$ since $`D/(NX)<1/2`$. Also $`a_v=v D r`$, which proves (2).
