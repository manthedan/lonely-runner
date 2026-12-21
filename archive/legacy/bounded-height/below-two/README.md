# Speed counts forced by gaps below twice the runner count

**AI-assisted computational preprint for independent review, 17 December 2026.** [Bounded-height index](../README.md)

## 1. Result for Lonely Runner

Let $`N`$ include the stationary observer, put $`c=1/3`$ and $`C=2+c=7/3`$, and take sets $`V_N`$ of at most $`N`$ distinct positive integer speeds. Assume that at most $`o(N)`$ speeds exceed $`CN`$. Call this an almost cover if the normalized length of the times of strict clearance tends to zero,

```math
D_N(V_N)=\big|\{t\in\mathbb R/\mathbb Z:
\|tv\|>1/N\ \text{for all }v\in V_N\}\big|
  \longrightarrow 0.
```

Here $`\|x\|`$ is the distance to the nearest integer. Count

```math
\begin{aligned}
  G_N&=N-|V_N|+\#\{v\in V_N:v>2N,\ \gcd(v,6)=1\},\\
  L_N&=\#\{v\in V_N:5N/3<v<2N,\ \gcd(v,210)=1\}.
\end{aligned}
```

**Theorem.** Every such almost cover satisfies

```math
\boxed{\qquad
  L_N\ge\frac{40736}{70343}\,G_N-o(N),\qquad
  \limsup_{N\to\infty}\frac{G_N}{N}<\frac1{15}.
  \qquad} \tag{1}
```

There is no restriction on the dependence of the speed density on residue digits. In particular an almost cover has more than $`14N/15`$ members for all sufficiently large $`N`$, even after deleting the speeds above $`2N`$ that are prime to six.

**Clearance consequences.** If $`G_N\ge N/15`$ or $`L_N\le(40736/70343)G_N-\delta N`$ for fixed $`\delta>0`$, the times of strict clearance have positive lower limiting measure along the indices satisfying either condition. Otherwise we could take an almost-cover subsequence violating (1).

For exactly $`N-1`$ speeds and any fixed $`\theta<40736/70343`$, we also get clearance **at least** $`1/N`$ for all sufficiently large $`N`$ with

```math
L_N\le\theta G_N. \tag{2}
```

For example, $`L_N=0`$ suffices. Indeed a subsequence failing the target is an almost cover. By (1) and (2) we then have $`G_N=o(N)`$. The argument in §2 below gives stability. This leaves open the full $`7N/3`$ problem for unrestricted densities.

The proof uses the [conditional mark method](../rows.md), [the upper row count](../application.md) and the [allocation of upper rates](../reflection/tail.md). We give a lower count with changes to the speeds charged on each row, a separate verification of the rates needed below two and a transfer to the two counts above. Section 5 gives additional versions of the local tests.

## 2. Why small upper mass gives stability

For an almost cover with $`|V_N|=N-1`$ and $`G_N=o(N)`$ we have

```math
\min_{g=1,2}
|V_N\mathbin{\triangle} g\{1,\ldots,N-1\}|=o(N).
```

First replace the $`o(N)`$ outliers by unused speeds within height. This preserves almost coverage since each speed can change $`D_N`$ by at most $`2/N`$. The number of speeds above $`2N`$ prime to six is still $`o(N)`$.

If stability fails, [Theorem 2 of the branching argument](../branching.md) gives a further subsequence and $`0<\xi<c`$ for which all but $`o(N)`$ of the denominators $`2N<q<(2+\xi)N`$ with $`1-\varphi(q)/q<\xi`$ divide a speed. Each such denominator must itself be a speed since $`2q>CN`$.

There are $`\gg_\xi N`$ of these denominators prime to six. To see this, take $`B\ge3`$ fixed and large enough that $`\sum_{p>B}1/p^2<\xi/4`$, with the sum over primes. Restrict to integers in this interval avoiding all primes up to $`B`$, a fixed positive proportion. On this set the mean of $`\sum_{p\mid q,\ p>B}1/p`$ tends to $`\sum_{p>B}1/p^2`$. For a finite sum this follows by periodicity. For the tail above $`R>B`$ the sum over the full interval is at most $`\xi N\sum_{p>R}1/p^2+O(\log N)`$ by counting multiples. Markov's inequality and $`1-\varphi(q)/q\le\sum_{p\mid q}1/p`$ now give the assertion. This contradicts the upper count $`o(N)`$.

Restore the outliers. Stability still holds, so the [replacement theorem](../replacement.md) gives the target for the original lists.

## 3. Limiting quantities

For the proof of (1) discard the outliers. Each count changes by $`o(N)`$ and $`D_N`$ by $`o(1)`$. Work on an arbitrary subsequence with a further positive-list compactification as in [the limiting row tests](../rows.md#4-the-limiting-tests-with-fractional-densities). The profile $`F`$ is a measurable function on

```math
\mathbb R\times\prod_p\mathbb Z_p\times K,
```

with $`K`$ the auxiliary compact group of [the Fourier construction](../branching.md). Use Lebesgue measure on the real coordinate and normalized Haar measure on compact coordinates. We have $`0\le F\le1`$, real support in $`[0,C]`$, and $`\int F\le1`$. Multiplication by any positive integer is an automorphism on $`K`$.

A speed or denominator label includes its real position. Write $`U_m`$ for the labels prime to $`m`$, $`U=U_{210}`$ and $`W=24/35`$. At a denominator $`q`$ with real position $`Q`$ a **gap** means $`F(q)<1`$. All gap tests hold almost everywhere. The ordinary speed law $`\eta`$ for $`q\in U_6`$ uses Haar labels conditioned to avoid every prime divisor of $`q`$ from five up. This is well defined for almost every denominator, since the sum of the reciprocals of its prime divisors is finite almost surely. A prime **mask** is the set of primes dividing the label among a specified family. The [weighted tests](weights.md) also allow a tilt at one active prime at which $`q`$ is a unit. These speed laws leave the two- and three-adic coordinates uniform. The original unconditioned law is denoted by an overbar on the resulting quantities.

Write $`M_\eta(A)`$ for the integral of $`F`$ over the set $`A`$, with speed law $`\eta`$ on compact labels. Use $`M_\eta(a,b;\mathcal P)`$ for the interval $`(a,b)`$ restricted to property $`\mathcal P`$ and $`M_\eta`$ alone for total mass. Suppressing $`\eta`$ where clear, put

```math
\begin{aligned}
  H(x)&=3M(2,2+x;\ U_6),& D&=3(1-M)+H(c),\\
  B(x)&=3M(2-x,2;\ U_6),& E(x)&=3M(2-x,2;\ \text{even}),\\
  B_U(x)&=3M(2-x,2;\ U),& O(x)&=3M(0,x;\ \text{odd}).
\end{aligned}
```

Here $`0\le x\le c`$. The price $`D`$ of a speed law is a linear expectation, retaining the constant three even under conditioning. Only the original price is assumed nonnegative. The functions $`B,H`$ have Lipschitz constants at most one, and $`E,O`$ at most $`3/2`$.

When $`q\in U`$ and any active prime and tagging prime are at least eleven, the speed coordinates at five and seven are uniform and independent of the rest. Write $`B_0(x)`$ for the integral of $`F`$ over $`(2-x,2)`$ conditional on $`U`$, without the factor three. Then

```math
B_U(x)=W B_0(x),\qquad 0\le B_0'(x)\le1
```

almost everywhere. In the original law the quantities $`\bar D`$ and $`W\bar B_0(c)`$ are the limits of $`3G_N/N`$ and $`3L_N/N`$, respectively.

## 4. Proof map

At $`Q=2-s`$, $`0<s<c`$, the main lower estimate at a gap in $`U`$ is

```math
\boxed{\qquad
  \tfrac32s\ge D+\tfrac12 B_0(s)+E(s).
  \qquad} \tag{3}
```

It holds in the ordinary law and at every allowed ordinary and tagged level of the [reflection calculation](../reflection/tail.md). In particular no hypothesis on the five-adic digits is used.

1. [Lower rows](rows.md) counts the positions $`h,q-h`$ in the ordinary pairs below $`Q`$. The usual extra $`q+h`$ can use expensive speeds above two. We replace some extras by doubles of the opposite position and use a direct successor at $`2h,q-2h`$ on the remaining troublesome rows, paying for a possible increase of the occupancy at $`h`$.
2. [Primitive partners](partners.md) bounds this increase. If $`h`$ and $`2h`$ can both be absent, a second test forces most eligible partner speeds to be present. Matching prime divisors at five and seven separately gives (3). The support bound in the same chapter limits how often both multiples can be absent.
3. [Ordered weights](weights.md) proves the lower count for every active-prime rate used here. The table follows the order of the doubled pair and allows either terminal extra. The [integer checker](check_tables.cpp) verifies the required inequalities.
4. [Averaging over masks](averaging.md) turns (3) into the lower bound for $`L_N`$. The transfer uses the rates at primes at least eleven and a shift $`420\bar D/773`$. The endpoint comes from missing denominators above the height cap.
5. [Using the upper endpoint](cap.md) bounds $`G_N`$. Clip the initial full intervals below two at $`\bar D`$ and reflect their occupancy back into three classes of upper denominators. Two small [endpoint tables](check_endpoint.py) give an additional comparison at five and seven. The resulting comparison excludes $`\bar D\ge5/24`$.
6. [Reflecting a second lower interval](widths.md) excludes $`\bar D\ge1/5`$ on every limiting profile. The first comparison makes it possible to use the support bound at depth $`s/6`$ in the partner argument. In addition to the initial interval prime to $`210`$ we then reflect an interval for speeds divisible by seven and prime to $`30`$. A subsequence realizing the limsup in (1) has a further subsequence with such a profile, giving the stated strict bound.

## 5. Additional local estimates

The following refinements retain other parts of the speed distribution and use the same active weights where specified. Only part of the partner estimates is needed above.

* At gaps in $`U_6`$ the [first partner estimate](partners.md#1-two-basic-tests) gives $`\tfrac32s\ge D+E(s)+B(s)-B(t)/2`$ with $`t=\min(s,2/3-2s)`$. At gaps in $`U`$ the [upper comparison](partners.md#3-comparing-an-upper-gap-at-the-same-mask) can improve the coefficient of $`B_0`$ in (3) to $`23/34`$ when an upper gap occurs sufficiently early at the same mask.
* [Splitting the successors](split.md) uses a choice between doubling and tripling to keep the whole $`B(s)`$ and, in one version, the whole $`E(s)`$, with a loss only on specified short ranges above two. [The weighted proof](split-weights.md) uses a [bound for two projections](polynomial.md) on the $`p`$-adic integers.
* [Residual costs](residual.md) combines the split with a further partner count. [Odd substitution](odd.md) lets a low odd interval replace all or part of the even strip in the partner estimates and the first split estimate.

## 6. Finite replay

With Python 3.10 or newer, a C++17 compiler available as `c++` and the sibling [reflection directory](../reflection/), run from this directory

```sh
python3 -IB check.py
```

[The driver](check.py) compiles in a temporary directory. The [sample output](replay.txt) includes the checks below.

| Check | Scope |
|---|---|
| [Ordered potentials](check_tables.cpp) | Six additional rates at seven, 434 ordinary and 586 tagged rates from eleven up, 336,244,642 states in total |
| [Upper endpoint](check_endpoint.py) | 10,240 states at five and 163,840 at seven, two infinite product bounds and the final rational comparison |
| [Second endpoint check](check_reverse.cpp) | Independent potential construction and all 93,220,760 allowed transitions |
| [Upper rates and allocation](../reflection/check.py) | Replay of the upper tables and the allocation of 106 nodes in 18 groups |
| [Rational constants](check_constants.py) | Partner assignments, product bound, shift, lower coefficients and the two-interval comparison |
| [Affine geometry](check_affine.py) | 143 strict affine inequalities and the interval subdivision at 13 breakpoints |
| [Integer geometry](check_geometry.py) | Sample at $`N=3000`$ checking successor positions, congruences and collisions |
| [Polynomial gaps](check_gap.cpp) | 36,137,279 choices of slopes and exponents on the indicated small prime powers |

The ordered tables and the upper calculations use [ordinary.txt](../reflection/ordinary.txt), [tag-rates.txt](../reflection/tag-rates.txt) and the [allocation](../reflection/tree-allocation.txt). Their proof obligations are the finite inequalities stated in the corresponding chapters. The geometry samples and polynomial gap enumerations are additional tests. The proofs of the geometric, polynomial and limiting assertions are written arguments.
