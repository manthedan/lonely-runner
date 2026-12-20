# Preparing a band of common displacements

[Main results and proof index](README.md)

Use [the notation of Theorem 1](README.md#1-two-divisors). Suppose the probability in question stays bounded below along a subsequence. Write

```math
\ell=\log\log N,\qquad
A_*=\exp(\ell^{10^7}),\qquad Y=R^{1/\ell^2}
```

and use $`[n]`$ for the part of a nonzero integer $`|n|`$ supported on primes at most $`Y`$. Integers coprime to every prime at most $`Y`$ will be called rough. The number of relevant bands is $`O_C(\ell)`$ by (1) and the polynomial height bound.

## 1. Small factors

Use $`J=D_{xy}`$. We may suppose throughout that for a small fixed $`\lambda>0`$ and large fixed $`K`$,

```math
|J|\ge\lambda W,\qquad
|D_{xz}|\ge\lambda x/(N(x,z)),
```

and at most $`K`$ labels hit at the input time. The cost is $`O_{C,T}(\lambda+1/K)`$ by [the displacement count](../gcd-primes/narrow.md#1-probabilities-at-one-pair) and the first moment. In particular

```math
|b|\asymp c
```

by the corresponding upper bounds and the two displacement identities.

The following further restrictions cost $`o(1)`$ over all bands:

```math
\begin{gathered}
u_b,u_c,[b_*],[c_*]\le\exp(L^{\eta\kappa/10}),\qquad
\tau([c_*])\le L^\kappa,\\
S=[J]\le R^{\delta/10},\\
p>Y,\ p\mid D_{vw}\ne0\quad\Longrightarrow\quad p\nmid v w
  \quad\text{at each pair of hits}.
\end{gathered} \tag{3}
```

Here $`\tau`$ counts divisors. For $`u_b,u_c`$ use [Gcd digits, Corollary 2](../gcd-digits/README.md#2-a-consequence-at-polynomial-height) with sufficiently small fixed exponent, since $`L\ge(\log N)^\eta/2`$. By [Prime gap, Theorem 1](../prime-gap/README.md#1-statement), every prime divisor of $`[b_*]`$ or $`[c_*]`$ is at most $`A_*`$, since $`Y\le d^{1/2}`$. At individual hit pairs let $`Z`$ be the part of the nonzero displacement on primes at most $`A_*`$. Summed over the pairs, the expectations of $`\log Z`$ and $`\tau(Z)`$ are each $`O(\log A_*)`$. Indeed any prescribed positive divisor $`m`$ costs $`O(1/m)`$ by the pair count. For $`\log Z`$ sum over prime powers with weights $`\log p`$. For $`\tau(Z)`$ sum over all integers on these primes by the Euler product. Both estimates use Mertens' bounds. Apply Markov using the minimum $`L`$.

At each fixed band the corresponding logarithmic estimate for $`Y`$ gives cost $`O_\delta(1/\ell^2)`$ for the second line of (3), sufficient for summation. For the last line, a pair of labels has $`O_C(\log N)`$ possible prime divisors of its product, and the cost is $`O_C(\log N/Y)`$ per band.

These restrictions also prove [Corollary 2](README.md#2-full-coefficients) given Theorem 1. Under the assumed lower bound on $`c`$, both $`b_*,c_*`$ exceed $`\exp(L^{\eta\kappa/10})`$ by (3) and comparability, since $`L=O_C(\log N)`$. Each has a prime factor above $`A_*`$, necessarily greater than $`d^{1/2}`$ by the same prime gap. Use Theorem 1 in setting 2 with $`\delta=1/2`$, $`C_0=D_0=1`$, $`B_0=b_*`$, $`U=u_b`$. Then send the preliminary probability loss to zero.

## 2. A common block of earlier primes

Take a finite collection of fixed $`\rho>0`$ covering the possible scales by

```math
\rho\ell\le\log L\le2\rho\ell.
```

Some one such range has probability bounded below on a subsequence. Put

```math
H=\rho\ell/30,\qquad
\mathcal Q=\{q\text{ prime}:H\le\log\log q<2H\},\qquad
h=\sum_{q\in\mathcal Q}1/q=H+o(1).
```

Write $`\omega(a)`$ for the number of primes in $`\mathcal Q`$ dividing $`|a|\ne0`$. We have $`\min\mathcal Q>(\log N)^B`$ for every fixed $`B`$ eventually, and $`\max\mathcal Q=R^{o(1)}<Y`$. In fact $`\log\max\mathcal Q=o(\log Y)`$.

There is a prime above $`Y`$ in $`d`$, since $`[d]\le S`$ and $`d\ge R`$. Hence by [Common prime factors, Theorem 1](../common-factors/README.md#1-the-estimates) we may require

```math
\omega(d)\ge h-H^{9/10},\qquad
\omega(J)\le h+H^{9/10}. \tag{4}
```

Indeed $`\log\log Y=\log L-2\log\ell\ge16H`$ eventually. Also discard any time at which a prime of $`\mathcal Q`$ divides a nonzero displacement and either label, or divides that displacement twice. The total cost is $`o(1)`$ by the pair count. Thus every prime in $`\mathcal Q`$ dividing $`d`$ divides $`S`$ and is coprime to $`x y z c`$, since $`J=c_*d`$ and $`u_c\mid x`$.

Choose one remaining band $`R`$ of probability $`\gg1/\ell`$ and use it throughout. Fix one witness at each retained time by a measurable rule.

## 3. The rough version

Write

```math
\begin{gathered}
B=B_0/[B_0],\quad D=D_0/[D_0],\quad E=C_0/[C_0],\\
b_*=[b_*] B E,\qquad c_*=[c_*]D M,\qquad
J=S D M V.
\end{gathered}
```

Here $`V`$ is signed with $`|V|=d/[d]`$, and $`B,D,E,M,V`$ are rough. By (2) and (3),

```math
\begin{gathered}
D,E\le R^{2A},\qquad B,M\ge R^{\delta/2},\\
R^{1-\delta/10}\le |V|\le R^2,\qquad
R^{\delta/2}\le \frac{W B}{S D M^2}
  \le R^{2A+3},\\
(DMV,xy)=1,\qquad (BEV,xz)=1.
\end{gathered} \tag{5}
```

For the central comparison, $`W/(SDM)\asymp |V|`$, and $`B/M`$ is $`D_0/C_0`$ times a factor between $`\exp(-L^{\kappa/2})`$ and $`\exp(L^{\kappa/2})`$ by comparability and (3). Thus the lower bound uses $`dD_0/C_0\ge d^\delta`$ and $`[d]\le S`$. The gcd statements follow from the last line of (3).

Let $`j=0,1`$ in settings 1,2 respectively. At fixed $`x,y,S,D`$ there are at most

```math
L^{j+3\kappa} \tag{6}
```

possible $`B`$ among selected records. Indeed $`D_0`$ is obtained by adjoining a divisor of the part of $`S`$ on primes through $`A_*`$. In §1 retain the bound $`\tau(Z)\le L^\kappa`$ on that full part of $`J`$, as allowed there. The rough part of each predicted integer is $`B`$ because $`U<Y`$. In setting 2 the integer lies between $`W R^{-2A-4}`$ and $`W R`$, by $`c_*\asymp W/d`$, (3), comparability and the bounds on $`U,C_0`$. Thus at most $`O_A(L)`$ dyadic intervals are needed. In this setting we also have at fixed $`x,R`$ the restriction

```math
B/M\text{ belongs to at most }L^{2\kappa}
\text{ prescribed dyadic intervals}, \tag{7}
```

by the same comparison with $`D_0/C_0`$.
