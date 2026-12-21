# Preparing the narrow inputs

[Main results and proof index](README.md)

## 1. Ordinary time

Suppose along a subsequence that (1) occurs with probability bounded away from zero. We may order $`x\ge y`$, switching the prescription accordingly. Write

```math
L=\log N,\qquad \ell=\log L,\qquad
\gamma=(x,y),\quad X=x/\gamma,\quad Y_0=y/\gamma,\quad W=X/N.
```

For this proof $`p`$ always denotes the largest prime divisor of $`f`$ at most $`L^2`$, with default one. This agrees with (1) outside negligible probability by [Late primes, Corollary 2](../late-primes/README.md#1-statement) since $`L^2<d^{1-\delta}`$. The remaining factors of $`f`$ above $`L^2`$ exceed $`N^{\kappa(1-\delta)}`$. By [Split anchors](../split-anchors/README.md#1-result) we may impose

```math
p\nmid XY_0,\qquad (a,b)\le K_0,
```

where $`(a,b,c)`$ is the primitive integral relation on both labels and numerators with $`c>0`$ and $`K_0`$ is a sufficiently large fixed constant. By [the content identity](../common-factors/README.md#1-the-estimates),

```math
c=u f.
```

We have $`u\le\exp(L^{1/1000})`$ outside negligible probability by [Relative digits, Theorem 1](../relative-digits/README.md#1-the-relative-gcd). Taking a sufficiently small fixed $`\lambda\in(0,1/2)`$, impose

```math
|D_{xy}|\ge\lambda T W,\qquad
|zt-n_z|\ge\lambda T/N. \tag{2}
```

These cost $`O(\lambda)`$ in probability by the individual-pair estimate and the union bound on single hits. Keep positive probability after all the fixed cutoffs.

Let $`\mathcal P_b`$ be the block of primes $`l`$ with $`b\le\log\log l<2b`$. Let $`B`$ be the largest power of two at most $`\ell/128`$ and use

```math
\mathcal Q=\mathcal P_B,\qquad
\mathcal R=\mathcal P_{4B}.
```

Every prime of these blocks exceeds $`L^2`$ and $`\exp(L^{1/1000})`$ eventually. The probability of any triple as here with no prime factor of $`d`$ exceeding $`\exp(L^{3/4})`$ tends to zero. Indeed the expected sum over ordered hit pairs at distinct centers of $`\log [D_{xy}]_{\le\exp(L^{3/4})}`$ is $`O(L^{3/4})`$ by the individual-pair bound on every prime power and Mertens' estimate. Brackets here denote the positive divisor containing the full prime powers on the indicated primes.

Fix a sufficiently slowly growing lower cutoff $`h_0\to\infty`$, with a choice specified below. Thus [Common factors, Theorem 1](../common-factors/README.md#1-the-estimates) gives simultaneously, outside negligible probability, for every dyadic $`h`$ with $`h_0\le h\le4B`$,

```math
\omega_{\mathcal P_h}(d)\ge h-2h^{9/10},\qquad
\omega_{\mathcal P_h}(D_{xy})\le h+2h^{9/10}. \tag{3}
```

Here $`\omega_{\mathcal P_h}`$ counts distinct prime divisors in the block. The large factor has log-log at least $`16\cdot4B`$. We may exclude all squares $`l^2\mid D_{xy}`$ for $`\log\log l\ge h_0`$ and pairs having both hits divisible at such a prime, meaning both labels and both numerators divisible. This costs $`o(1)`$ by the pair and [divided pair](../common-factors/projection.md#1-windows-and-pair-integrals) bounds.

For a uniform small-prime estimate set $`H_*=\log\log P_N`$ and take $`h_0`$ dyadic tending to infinity with $`h_0=o(\log H_*)`$. We may assume $`P_N\le L^2`$. At total cost $`o(1)`$ impose also

```math
\log\tau([D_{xy}]_{<\exp(\exp h_0)})\le H_*^{1/2}, \tag{4}
```

where $`\tau`$ is the positive divisor count. Indeed its left side summed over the pairs has expectation $`O(1+h_0)`$ by $`\log(e+1)\le e`$, the individual-pair estimate and the sum of prime reciprocals. These simultaneous tests will make the number of possible divisors of the remaining displacement small enough.

## 2. Two window averages

For width $`s/N`$ put $`R_s`$ equal to the number of hits, $`X_s`$ the number of their centers, and use

```math
\mathcal E_s F=s^{-2}\int_0^1\sum_{\xi\ne\zeta}F(t,\xi,\zeta)\,dt
```

summed over ordered pairs of hit centers. Let $`\nu_s`$ use the same measure summed over ordered individual hits at distinct centers, so $`\nu_s(1)\ll1`$. Use the input average

```math
\mathcal L_1=\frac1B\sum_{Q\in\mathcal Q}\frac1Q\mathcal E_{T/Q}.
```

For a fixed choice $`Q\in\mathcal Q`$ below, put $`s=T/Q`$ and use the output average

```math
\mathcal L_2=\frac1B\sum_{\exp(4B)/4\le m\le 4\exp(8B)}
  \frac1m\mathcal E_{s 2^{-m}} \tag{5}
```

over integers $`m`$. We use the estimates in [Window estimates](average.md) for both averages. In particular both have bounded mass and bounded moment of order $`1/10`$ of their hit counts.

## 3. Keeping a narrow input

For each $`Q\in\mathcal Q`$ use the radius $`s/N`$ and ask that the distinguished centers admit representatives $`x,y`$ with a third hit $`z`$ satisfying the following tests at this width.

* Keep the normal, $`p`$ and interval tests above, including the bounds on $`u,(a,b)`$ and the lower bound on the prime factors of $`f`$ above $`L^2`$.
* With $`J=D_{xy}`$ in the narrow window and $`W_s=sX/N`$ require $`\lambda W_s\le |J|\le 2W_s`$, $`|J|\le 2T N^A`$, and $`|zt-n_z|\ge\lambda s/N`$.
* Require (3) for $`h_0\le h<B`$ and (4) with the narrow displacements. Require at least $`B`$ primes of $`\mathcal R`$ dividing the new common displacement.

The $`\mathcal L_1`$-mass of these successes is bounded below by a positive constant. Indeed at ordinary time each successful triple has at least $`B/2`$ primes $`Q\in\mathcal Q`$ dividing its common displacement by (3). For each of these it survives selection from the two distinguished centers by the exclusion of two divisible hits. Use the [exact projection (5)](../common-factors/projection.md#3-exact-change-of-variables) as in [Late primes, Scales §2](../late-primes/scales.md#2-projection-to-a-narrower-window). Normalized errors stay the same, all three displacements divide by $`Q`$, and the normal and $`f`$ are unchanged. The tests are invariant under translations in that identity. Success persists on passing from the restriction at the level cut to the whole list. Summing the projected inequalities proves the assertion.

Take a fixed $`C_1>10/\lambda`$. Impose

```math
R_{C_1 s}\le K \tag{6}
```

with $`K`$ sufficiently large and fixed. This retains positive mass. Indeed the cost is at most $`C_1^2`$ times the corresponding averaged tail in the windows $`C_1s`$ and the same moment estimate applies there.

We may further keep just inputs satisfying

```math
\sum_{l\ge P_N,\ l\mid u,\ l\ \mathrm{prime}}1/l=o(1) \tag{7}
```

with a uniform rate on the retained inputs. In fact if such an $`l`$ divides $`u`$, the hit at $`z`$ lies below both anchors at that prime. Unless there are different levels at a center, the narrow configuration has a unique minimum among some three maximal levels. For primes $`P_N\le l\le \exp(L^{1/1000})`$ the averaged [irregularity estimate](average.md#2-irregularity) gives a summable bound $`O(l^{-1-c})`$ after the weight $`1/l`$, with an absolute $`c>0`$. There are no larger prime factors of $`u`$. We take the threshold in (7) to be the square root of $`\sum_{l\ge P_N}l^{-1-c}`$, where $`c`$ is from (9), using Markov's inequality.

Finally choose one $`Q`$ keeping a positive $`\mathcal E_s`$-mass, using $`\sum_{Q\in\mathcal Q}1/Q=B+o(1)`$. Passing to individual pairs at the two centers gives positive $`\nu_s`$-mass. Impose the first two [Late primes pair deletions](../late-primes/state.md#1-pair-deletions) for all primes $`l`$ with $`\log\log l\ge h_0`$, at cost $`o(1)`$ under $`\nu_s`$. Thus they divide $`J`$ at most once, never divide both hits, and the tests on removal of a prime in that paragraph hold. At each retained pair and time choose one witnessing extension by a measurable rule.
