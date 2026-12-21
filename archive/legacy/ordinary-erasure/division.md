# Division of an ordinary observation

[Statement and proof index](README.md)

Use $`K=K_0`$, $`R=R_0`$, and $`Y^-=Y^{<0}`$ in (2) of [the statement](README.md#2-reduced-observations-and-singularity). We may suppose $`m=\tau(\text{all marks})>0`$. This rate is at most $`\sigma(L)`$. This chapter uses no prime shear assumption.

## 1. The division map

For a prime $`q\in J`$ let $`U_q`$ consist of the multisets with some entry positive in coordinate $`q`$. On $`U_q`$ let $`T_q c`$ keep only such entries and subtract one from their $`q`$-coordinate. Write $`\Phi_qY`$ for the process that keeps these times, divides them by $`q`$ and uses $`T_q`$ on the marks. It is exactly the reduced observation of $`D_{1/q}X`$: division at $`q`$ cannot introduce an ordinary root from outside the original ordinary window. Thus $`\Phi_qY`$ has the same law as $`Y`$.

For a candidate and history together use the map

```math
\Psi_q(c,y)=(T_qc,\Phi_qy)\qquad(c\in U_q).
```

We have

```math
(T_q)_*(\tau|_{U_q})=q^{-1}\tau,\qquad
(\Psi_q)_*(M|_{U_q})=q^{-1}M\qquad(M=K,R). \tag{3}
```

In fact the transformed candidate interval has length $`1/q`$ and $`\Phi_q\theta_s=\theta_{s/q}\Phi_q`$. Stationarity gives (3) on the candidate integral, and the product case follows as well.

Select measurably one entry of each nonempty multiset $`c`$. Write $`B_q(c)`$ for the bit that the chosen entry is positive at $`q`$, and $`A_q=\mathbf1_{U_q}`$. Under $`\tau`$ the joint law of the bits is dominated by $`\sigma(L)`$ times the product Bernoulli law of means $`1/q`$, by counting all eligible roots and the raw Haar bound. In particular for finite sets $`\mathcal Q\subset J`$ with $`T=\sum_{q\in\mathcal Q}1/q\to\infty`$,

```math
\sum_{q\in\mathcal Q}\int(A_q-B_q)\,d\tau=O(\sqrt T),\qquad
\int\left|\sum_{q\in\mathcal Q} A_q-T\right|\,d\tau=O(\sqrt T). \tag{4}
```

Indeed the centered sum of $`B_q`$ has squared integral at most $`\sigma(L) T`$ by independence under the dominating probability. Use $`B_q\le A_q`$ and $`\int A_q\,d\tau=m/q`$ from (3).

## 2. An absolutely continuous part

Write the Lebesgue decomposition

```math
K=hR+K^\perp,
```

choosing a measurable carrier $`F`$ of $`K^\perp`$ with $`R(F)=0`$. Select the actual points in $`Y`$ outside this exceptional set, calling them $`P`$. More precisely, retain $`(s,c)`$ when $`(c,(\theta_sY)^-)\notin F`$. This rule uses a predictable test on time and candidate mark. Counts on moving intervals $`[s-v,s-u)`$ for rational $`v>u>0`$ and Borel mark tests are left continuous and adapted and generate the strict history. By stationarity and the decomposition, the compensator of $`P`$ in the filtration of $`Y`$ is

```math
h(c,(\theta_sY)^-)\,ds\,\tau(dc). \tag{5}
```

Indeed inserting a deterministic candidate interval in (2) scales the integral by its length, giving the equality also with absolute time in the tests. These tests include the full predictable sigma field up to evanescent sets by the [strict-past representation](../forecast/predictable.md#6-predictable-weights). The same argument applies on the full time axis. The two mark marginals in (2) agree, so $`\mathbb E h(c,Y^-)\le1`$ for $`\tau`$-almost every $`c`$.

Under $`\Psi_q`$, the part $`hR`$ on $`U_q`$ pushes to a measure absolutely continuous with respect to $`R`$ and bounded above by $`K/q`$. It is therefore bounded by $`hR/q`$. Equivalently on the restricted measure $`R|_{U_q}`$,

```math
\mathbb E_R[h\mid\Psi_q]\le h\circ\Psi_q. \tag{6}
```

It follows also that the points of $`\Phi_qP`$ belong to the process selected by the same rule in $`\Phi_qY`$, almost surely. Indeed the expected count of the former on $`F`$ after the transformation is zero, by absolute continuity and (3). Exhaust the time axis.

The rate of the difference in these two selections, measured per unit of **original** time, is

```math
\Delta_q=q^{-1}\int h\,dR-\int_{U_q}h\,dR\ge0.
```

The selected process on $`\Phi_qY`$ has rate $`\int h\,dR`$ per unit of transformed time. By (4) and $`\mathbb E h(c,Y^-)\le1`$,

```math
\sum_{q\in\mathcal Q}\Delta_q=O(\sqrt T). \tag{7}
```

## 3. Invariance of the density

For every fixed $`M>0`$, write $`g=h\wedge M`$. Then

```math
\sum_{q\in\mathcal Q}\int_{U_q}|g-g\circ\Psi_q|^2\,dR
  =O_M(\sqrt T). \tag{8}
```

Use $`\phi(x)=e^{-x}`$ for $`x\ge0`$ and the elementary inequality

```math
\phi(x)-\phi(y)-\phi'(y)(x-y)
  \ge\tfrac12 e^{-M}|(x\wedge M)-(y\wedge M)|^2.
```

For $`x=h`$ and $`y=h\circ\Psi_q`$, the integral of $`\phi'(y)(x-y)`$ on $`U_q`$ is nonnegative by (6). The sum of the integrals of $`\phi(x)-\phi(y)`$ is $`O(\sqrt T)`$ by (3), (4), since $`\phi`$ is bounded. This proves (8).

As a function on the whole process set $`G(c,Y)=g(c,Y^-)`$ and fix a real $`t`$. We claim $`G(c,\theta_tY)=G(c,Y)`$ almost everywhere for $`\tau\otimes\mathcal L(Y)`$. Integrate their squared difference over $`U_q`$, summing over $`\mathcal Q`$. Insert between them

```math
G(T_qc,\theta_{t/q}\Phi_qY),\qquad G(T_qc,\Phi_qY).
```

The outer differences have summed squared integrals $`O_M(\sqrt T)`$ by (8) and stationarity. The middle difference at $`q`$ has squared integral

```math
\frac1q\int\mathbb E
|G(c,\theta_{t/q}Y)-G(c,Y)|^2\,d\tau(c)=o(1/q)
```

by (3) for the product law and strong continuity of time shifts. The latter follows first on bounded cylinder tests with deterministic interval endpoints, using stationarity and finite rate, then by approximation. Divide by $`T`$ and use (4) to get the claim.

Let $`M`$ increase through the integers. By shift invariance the dependence of $`h(c,Y^-)`$ on the sample is through the completed real-shift invariant field $`\mathcal I`$ of $`Y`$. For example integrate the truncated function over each set in a countable generating algebra of marks, then use the resulting invariant variables to recover the function almost everywhere. By Fubini the measure (5) has the form

```math
\nu(ds,dc)=ds\,f(c,\mathcal I)\tau(dc).
```

## 4. Poisson completion

The field $`\mathcal I`$ is known before every fixed cutoff by translating bounded-window approximations into the past. Consequently $`\nu=\mathbb E[P\mid\mathcal I]`$ by (5). Also

```math
\nu\le ds\,\tau(dc)=:\eta.
```

Indeed $`P\le Y`$ and $`\mathbb E[Y\mid\mathcal I]=\eta`$ by long-time count averages. The variance of each such count equals its mean by the pair assumption, which survives the restriction and projection of cluster marks.

Conditional on $`\mathcal I`$, $`P`$ is Poisson of intensity $`\nu`$. This follows from (5) and the [exponential martingale argument](../profile-clocks/diffuse.md#3-adding-independent-points), using that the compensator is known at the initial time, diffuse in time and bounded on every bounded time interval. Given the entire original observation, add an independent Poisson process $`P'`$ with conditional intensity $`\eta-\nu`$. Then

```math
Z=P+P'
```

is marginally Poisson of intensity $`\eta`$. The coupling is stationary in real time. No invariance of this addition under division by a prime will be needed.
