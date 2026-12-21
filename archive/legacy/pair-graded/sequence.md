# From the divisor estimates to infinite sequences

[Main results and proof index](README.md)

Use the parameters in [the theorem](README.md#1-results) and [the step estimates](steps.md). We apply the progression and recurrence arguments of [the equal-energy construction](../pair-counterexample/README.md).

## 1. The number of steps

For $`\nu=1`$ set $`\epsilon=1`$. Take $`0<\eta<\min(1/100,\epsilon/2)`$ sufficiently small. Put $`b_0=\sqrt{(1-2\eta)\nu/2}`$ and choose positive $`\gamma,\alpha`$ with

```math
\gamma b_0>\sigma,\qquad
2+8\eta+c/b_0 <\alpha<4-3\eta-3\gamma. \tag{6}
```

This is possible by $`c+3\sigma<\sqrt{2\nu}`$, on taking $`\eta`$ small enough. For each large integer $`m`$ let $`k`$ be the least integer in the interval of [§1 of the step estimates](steps.md#1-a-family-of-divisors) satisfying

```math
2\log M-\alpha\nu h\ge K=\log m.
```

By (2) the choice is possible and is above the first integer in that interval. We have

```math
\begin{aligned}
  2\log M &= K+\alpha\nu h+o(h),\\
  k &\sim K/(2\nu),\qquad
    \nu h \sim b_0 L(2^m).
\end{aligned} \tag{7}
```

To check the first line, keep $`m`$ fixed so $`J,j_0,S`$ do not change when $`k`$ increases by one. In each range $`n_j`$ increases by $`O_\eta(e^{\eta j})`$ and $`l_j`$ by $`O_\eta(1)`$. At fixed $`l_j`$ each increment of $`n_j`$ changes a log binomial by $`O(l_j/n_j)`$ by the adjacent ratio. At fixed $`n_j`$ a unit change of $`l_j`$ costs $`O(\log n_j)=O(\log k)`$ including the shift in $`n_j-a l_j`$.
Since $`e^{\eta j}l_j/n_j\ll_\eta1`$, the total possible change in $`\log M`$ is $`O_\eta(J\log k)=o(h)`$. By the uniform equivalent (2), the change in $`h`$ is also $`o(h)`$. This proves the first line. The second now follows from (2) and $`S\sim G_m`$.

Choose the steps in (5). Then $`r=m^{1/2+o(1)}`$. Define the progression length $`\ell`$, the block size $`n`$, and the desired excess factor $`H`$ by

```math
\ell=\lfloor 2^m/r\rfloor,\qquad n=r\ell\sim 2^m,
  \qquad H=e^{\gamma\nu h}.
```

By (1) we have $`\ell\ge P^3`$ and $`\ell/(100H)\ge P^2`$ for large $`m`$.

## 2. Energy and lengths of neighborhoods

For each step take one arithmetic progression of length $`\ell`$ with this step multiplied by a common integer $`d_m>0`$. Call the union $`B_m`$, with the translations chosen below to enforce the [sum condition](../pair-counterexample/blocks.md#2-additive-energy-of-a-block). The equal-difference count in that argument and (5) give

```math
\frac{E(B_m)}{n^3}\ll r^{-2} e^{2\nu h}
  \le \frac1m\exp\big(-(\alpha-2-8\eta)\nu h\big)
  =o(\psi(2^m)). \tag{8}
```

Indeed the middle inequality uses the defining inequality for $`k`$. The last estimate follows from (6) and (7) for the exponential profile, and also holds for the logarithmic profile.

Write $`S_*(q)=\sum_i\gcd(s_i,q)`$. Take all centers $`a/(d_m q)`$ modulo one with

```math
1\le q\le \frac{\ell S_*(q)}{100Hr}
```

and radius $`\Delta_m=1/(100 H n\ell D d_m)`$.
The [rational neighborhood argument](../pair-counterexample/blocks.md#3-a-family-of-rational-neighborhoods) applies with $`\ell`$ as the progression length. For a prefix of size $`N\le4n`$ containing this block the arcs give $`F_{W_N}(t,1/H)>10 H`$. Write $`A_m`$ for the sum of their lengths with multiplicity and $`A'_m`$ for the same sum over $`\gcd(a,q)=1`$. The proof gives

```math
A'_m\gg A_m\asymp
  \frac{\mathbb E S_*(Q)^2}{D H^3 r^3}
  \ge r^{-2} e^{(4-3\eta-3\gamma)\nu h}
  \ge \frac{1}{m} \tag{9}
```

for large $`m`$, by (5)–(7) and $`r\le M`$. To check applicability, $`S_*`$ is periodic modulo $`P`$ even when $`\nu=2`$. On each residue class the upper cutoff $`X`$ for $`q`$ lies above $`P^2`$, so the number of denominators in $`(X/2,X]`$ is $`\asymp X/P`$. In the average estimate for $`\varphi(q)/q`$, the primes of $`P`$ cost at most $`2\eta`$ by (1). For the other primes the sum of reciprocal contributions on this class has mean at most $`\sum_{u\ge2}u^{-2}+O(P\log X/X)<0.8`$ as in that argument. Thus the primitive restriction preserves a fixed fraction of the length, independently of $`m`$ and $`d_m`$.

## 3. Controlling the size of the terms

Take an eventually increasing function of the stage, given for large $`m`$ by

```math
Z_m=
\begin{cases}
  C_* K e^{G_m}/G_m &\text{if }\nu=1,\\
  K^{1+\epsilon} &\text{if }\nu=2,
\end{cases}
```

where the positive constant $`C_*`$ is sufficiently large.
By (3) in the first case, and (1) and $`\eta<\epsilon/2`$ in the second, $`\log D\le Z_m/2`$ eventually. Since $`\log H=o(K)`$, the choice

```math
d_m=\left\lceil\frac{r e^{Z_m}}{H D}\right\rceil
```

has negligible relative rounding error. In particular

```math
\Delta_m\sim\frac1{100\cdot4^m e^{Z_m}},\qquad
2\ell D d_m\ll 2^m e^{Z_m}.
```

The radii decrease at least geometrically for large $`m`$, even when $`k`$ or the chosen step intervals change between stages.

Apply [the recurrence proof](../pair-counterexample/sequence.md#2-excess-pairs-infinitely-often) using (9) and the geometric decrease. In particular the primitive centers are distinct within each stage, and the equal-center contributions over subsequent stages are bounded by a constant times the earlier length whether or not $`P`$ has prime squares. Thus almost every $`t`$ lies on the indicated arcs infinitely often. For the prefixes of length $`N\asymp 2^m`$ through the corresponding stage we have $`H> e^{\sigma L(N)}`$ by (6) and (7). This proves the required pair count once the placement and prefix sizes are checked.

Use [the energy adjustment and placement](../pair-counterexample/sequence.md#3-setting-the-exact-energy) unchanged, partitioning the $`r`$ progressions into $`\lfloor m^{1/4}\rfloor`$ groups and inserting the auxiliary progressions at group ends. In detail, with $`x_j`$ the cumulative number of main entries at the $`j`$th group end and $`F(x)=x^3\psi(x)`$, the extra length is the integer part of $`(3(F(x_j)-F(x_{j-1}))/2)^{1/3}`$ for large $`j`$. Both profiles have $`x\psi'(x)=o(\psi(x))`$ and $`\psi(2^m)=m^{-1+o(1)}`$.
Consequently the auxiliary lengths within the stage are comparable to $`2^m(m^{-1/4}\psi(2^m))^{1/3}=2^m m^{-5/12+o(1)}`$, a scale whose successive ratio tends to two. They add $`o(2^m)`$ terms cumulatively through stage $`m`$, so the prefix size is asymptotic to $`2^{m+1}`$ and is at most $`4n`$. These estimates and (8) give exactly the energy comparison of that proof, using distinct successive prime steps for the auxiliary progressions. The individual auxiliary energies sum to the target asymptotic, the mixed auxiliary sums are negligible by the prime residue bound, and the main entries contribute negligibly in fourth root norm by (8). Group ends interpolate to every prefix.

All diameters through stage $`m`$ are $`O(2^m e^{Z_m})`$, since the auxiliary prime steps are polynomially bounded in $`m`$ and $`Z_m\ge K`$ eventually. The number of progressions through the stage is polynomial in $`m`$. Thus [the placement proof](../pair-counterexample/sequence.md#4-placement-in-nearly-linear-height) gives positive increasing terms with $`a_N\le 2^m e^{O(Z_m)}`$ there. As $`N\asymp 2^m`$, this is the required growth bound.

## 4. The positive example

Apply [the random sequence proof](../pair-counterexample/random.md) with $`\delta(x)=3\psi(x)/2`$ as retention probability for large $`x`$. For the exponential profile, $`\delta`$ is eventually decreasing. Its series $`\sum_{n}\delta(n)/n`$ converges by comparison after $`u=\log_2 x`$ with the integral of $`e^{-u^{1/3}}`$. Also $`\delta(X)=(\log X)^{-1+o(1)}`$, and $`\delta(y)\sim\delta(X)`$ uniformly for $`X/(\log X)^4\le y\le X`$. Indeed $`\log_2 y-\log_2 X=O(\log_2 X/\log X)`$ there and the derivative of $`L`$ as a function of $`\log_2 x`$ is bounded for large $`x`$.
These are the needed hypotheses for the uniform difference estimate and the rotation count. For the logarithmic profile they hold by the same calculation with the integrable function $`u^{-b}`$. Almost surely the resulting sequence has the required equivalent for the energy and Poissonian pair correlation almost everywhere. Its term count through $`X`$ is asymptotic to $`X\delta(X)`$, so $`a_N\le N(\log N)^{1+o(1)}`$ and the asserted height bounds follow. The independent selection probabilities are eventually decreasing, and the finitely many initial ones can be set equal to one. Since $`\sum_n \delta(n)=\infty`$ and $`\sum_n\delta(n)/n<\infty`$, the stronger conclusion for all orders and consecutive gaps follows from [the independent thinning theorem](../random-pairs/README.md#1-results) on a simultaneous event of full probability.
