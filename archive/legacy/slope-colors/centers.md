# Products at the same center

[Main results and proof index](README.md)

Use the notation of [Theorem 1](README.md#1-statement). Write $`L_s`$ for $`L`$ with every interval divided by $`s>0`$, so $`L_1=L`$. With fixed $`s`$ and $`N`$ large, each contributing pair at a given center is unique, and its interval about the center scales by $`1/s`$. Hence

```math
\mathbb E L_s=s^{-1}\mathbb E L.
```

The same argument includes a single count by taking the identical count at both positions.

## 1. Prime averaging

We give the [shared tuple argument](../affine-gram/README.md#3-shared-centers) for two lists, using the period divisible by the comparison primes and the retention loss estimate directly.

Let $`\mathcal P`$ be a finite set of primes and $`H=\sum_{p\in\mathcal P}1/p`$. For any test $`b`$ of time modulo $`T=N!`$ bounded by one, and $`N`$ larger than the primes and $`2K`$, we claim

```math
\left|\frac1H\sum_{p\in\mathcal P}\mathbb E[L_p(t)b(pt)]
  -\mathbb E[L(t)b(t)]\right|
  \ll_K H^{-1/2}. \tag{1}
```

Here and throughout we use nonempty prime sets.

At a source pair of labels $`v,w`$ with common center $`n/v=l/w`$, call the pair surviving if $`r_{1,v}(pn)=r_{2,w}(pl)=1`$. The contribution from the other pairs in $`\mathbb E L_p`$ is at most

```math
\frac{2K}{pN}\sum_{i,v}\Delta_{i,v,p},\qquad
\Delta_{i,v,p}=\mathbb E_{n\bmod Tv}
(r_{i,v}(n)-r_{i,v}(pn))\ge0.
```

Indeed charge each failure to a lost label in one of the two lists, using uniqueness of its partner. For each $`i,v`$ the sum of $`\Delta_{i,v,p}/p`$ over $`\mathcal P`$ is at most $`\sqrt H`$. To see this, rewrite it as

```math
\mathbb E_{n\bmod Tv} r_{i,v}(n)
\sum_{p\in\mathcal P}(1/p-1_{p\mid n})
```

and apply Cauchy–Schwarz and the Chinese remainder theorem, as in [the estimate for retention changes](../dilation-events/record.md#2-changes-of-retention). Hence the nonsurviving terms in the normalized average have total mass $`O_K(H^{-1/2})`$.

Push the surviving terms forward by $`t\mapsto pt`$ modulo $`T`$. Each maps to a target pair in $`L`$ with the same two labels. For a target pair with first numerator $`j\bmod Tv`$ there are at most $`p1_{p\mid j}`$ preimages with those labels. Indeed solve $`pn\equiv j\bmod Tv`$ for the first label. Each preimage of its center admits at most one partner there. The pushforward has density at most $`1_{p\mid j}`$ on this target interval, counting just these terms with Jacobian $`1/p`$. Write $`B`$ for the sum of the target pair interval indicators weighted by $`H^{-1}\sum_{p\in\mathcal P}1_{p\mid j}`$ at each pair. This bounds the normalized pushforward of the surviving terms from above, and

```math
\begin{aligned}
  \|B-L\|_1
  &\le \frac{2K}{NH}\sum_{v\in W_1}
    \mathbb E_{j\bmod Tv}\left|
    \sum_{p\in\mathcal P}(1_{p\mid j}-1/p)\right|\\
  &\le 2K/\sqrt H.
\end{aligned}
```

The normalized full pushforward has mass $`\mathbb E L`$. Its positive excess over $`L`$ costs $`O_K(H^{-1/2})`$ by the bounds just proved. The negative part has equal integral. This gives (1).

## 2. Observation tests

Use any finite system of coefficient and ordinary observations, with a fixed principal level $`m`$, and primes $`p\equiv1\bmod m`$. By [reduction to independent coefficients](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series) and the [joint coefficient law](../nil-marks/coefficients.md#3-the-limiting-measure), one may work on these augmented observations after further extraction. All the requested structured marks are recovered on the resulting chart systems by increasing the finite tests. Finite augmented systems can be enlarged to include all the prescribed marks and their horizontal evaluations at fixed rational columns as in [reading coefficient tests](../ray-colors/colors.md#4-reading-coefficient-tests-as-column-colors).

It suffices to prove a zero limiting integral against each centered continuous bounded test $`F`$. On compact ordinary charts use Fourier approximation in the last nontrivial lower central torus, then repeat for its zero mode on the quotient. As in [the first moment with coefficients](../nil-marks/prime.md#4-completing-the-first-moment-argument) we obtain a dense span of ordinary centered tests and single nonzero central modes over compact ordinary charts, with index fixed in the chart. Tests can be approximated in limiting $`L^1`$ with uniformly bounded approximants, by compact localization and Fejér kernels on the central tori. The mixed integrals converge under this approximation by [uniform integrability](../cluster-pairs/README.md#1-the-theorems), since $`L`$ is dominated by the number of distinct centers in the first list with enclosing interval $`[-K,K]`$.

Write $`F(t)`$ for evaluation on the actual observations. For each prime, let $`T_pF`$ be the Haar average over the [additional orientations and coefficient lifts](../nil-marks/prime.md#2-changing-time-by-a-prime) in the transformation to time $`pt`$, given the old observations. For each of the above tests there are bounded continuous nonnegative functions $`G_p`$ on the **ordinary** observation with

```math
|T_p F|\le G_p,\qquad \|G_p\|_1=o_{p\to\infty}(1) \tag{2}
```

in Haar norms, the domination valid also on actual observations. For centered ordinary tests take $`|T_pF|`$ itself, using [prime mixing](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). For a nonzero central mode, the [central period calculation](../nil-marks/prime.md#3-a-central-fourier-mode) gives zero unless there is a nonzero extended lattice point in one of the factors with horizontal and layer coordinates bounded by a constant and vertical coordinate bounded by that constant divided by $`p`$. This event has Haar probability $`O_F(1/p)`$ by Siegel on the linear layer and uniform translation on each fixed nonzero layer. Majorize using a continuous cutoff in the shortest length after multiplying the vertical coordinate by $`p`$, with double the fixed bound and amplitude $`\|F\|_\infty`$. This proves (2).

For each fixed collection of primes the remainders $`Z_p=F(pt)-(T_pF)(t)`$ converge jointly in law to bounded variables centered and independent given the old observations, by the cited lift law. On any dyadic block $`Q\le p<2Q`$ the maximum absolute partial sum of the remainders has fourth norm $`O_F(\sqrt Q)`$ in upper limit by conditional independence and the martingale maximal inequality. For each fixed pair at $`t`$ the admissible primes lie in an interval. The number of possible pairs is bounded by $`A_Q`$, the number of distinct centers for the first list with enclosing interval $`[-K/Q,K/Q]`$. By the [distinct-center bound](../short-relations/moments.md#1-two-nearby-times),

```math
\mathbb E A_Q^2\ll_K1/Q,\qquad \|A_Q\|_{4/3}\ll_K Q^{-3/4}.
```

The second estimate uses integrality. Thus the expected absolute value of $`\sum_p L_p Z_p`$ on a block is $`O_{F,K}(Q^{-1/4})`$ in upper limit, by bounding each interval sum by twice the maximum and applying Hölder.

For the prime means use $`L_p\le A_p`$. The [ordinary first moment](../slope-local/README.md#1-statement) for the enclosing count gives

```math
\limsup_N|\mathbb E L_p(T_pF)(t)|
  \le (2K/p)\|G_p\|_1=o_{p\to\infty}(1/p).
```

Take the primes through a cutoff in (1). First let $`N`$ tend to infinity for fixed cutoff. Then increase the cutoff, so $`H\to\infty`$ by [divergence for the indicated primes](../sparse-pairs/mixed.md#4-a-determinant-condition-on-the-other-pairs). The dyadic errors are summable and the prime means vanish in the normalized average. This proves the formula for $`L`$. Increasing finite observations proves the stated conditional identity and taking identical copies proves it for $`X_i`$.

## 3. The radial form of the covariance

Use additive Haar measure on the finite adeles $`\mathbb A_f`$ with integral part of volume one. Each retention function on $`\mathbb Z/v\mathbb Z`$ acts on $`\widehat{\mathbb Z}`$ by reduction. It depends only on the gcd with $`v`$. Indeed unit multiplication is invertible, so monotonicity in both directions gives invariance. Compare the [bounded-group model](../dilation-groups/groups.md#3-realizing-the-covariance-by-radial-functions). At finite $`N`$ define radial vectors on $`\mathbb R\times\mathbb A_f`$ by

```math
f_{i,N}(z,a)=N^{-1/2}\sum_{v\in W_i}
1_{\{vz\in I_{i,v}\}} 1_{\{va\in\widehat{\mathbb Z}\}}
r_{i,v}(va).
```

Use the convention that the summand vanishes off the indicated integral locus. Write $`U_q f(z,a)=f(qz,qa)`$ for $`q\in\mathbb Q_{>0}`$, a unitary by the product formula. For fixed $`j,k\in\mathbb N`$ positive, the expected common-center term of $`X_1(jt)X_2(kt)`$ equals

```math
\langle U_j f_{1,N},U_k f_{2,N}\rangle. \tag{3}
```

Indeed for speeds $`jv,kw`$ let $`g=\gcd(jv,kw)`$. The common centers are $`c/g`$ modulo one. In the integral both integrality conditions are equivalent to $`ga\in\widehat{\mathbb Z}`$, a set of measure $`g`$. Both retention tests depend only on $`ga`$ modulo $`g`$, uniformly distributed there, since $`r_{1,v},r_{2,w}`$ have periods $`v,w`$. These are exactly the tests at the center indexed by $`c=ga\bmod g`$. Its interval length is the real integral of the product of the two error indicators divided by $`N`$. Summing proves (3), including $`\|f_{i,N}\|_2^2=\mathbb E X_i`$.

Thus for any finite system of interval families and dilations, the conditional Gram matrix of centered counts is the limit of these radial Gram matrices, after extraction. The same is true of rational dilations by clearing denominators as in [the incidence Gram calculation](../marked-fiber/proof.md#1-the-conditional-gram-matrix). The time change taking a common-denominator source to the original time is an integer dilation, readable on finer levels for both ordinary and coefficient observations. One can put all such fixed denominator changes in a common subsequence. Formula (3) by itself need not identify a fixed ambient radial representation realizing the limit.
