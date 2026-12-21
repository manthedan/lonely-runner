# Removing and restoring the large individual terms

[Main results](README.md) · [Count in an interval](sieve.md)

Use the notation of the main results. The ratio height of two nonzero signed multipliers is

```math
R(m,n)=\frac{\max(|m|,|n|)}{(|m|,|n|)}.
```

## 1. Two power savings

First, for every sufficiently small fixed $`\tau>0`$ there is a fixed $`b>0`$ such that for all $`i,j`$, including $`i=j`$,

```math
\sum_{\substack{0<|m|,|n|\le W\\R(m,n)\ge N^\tau}}
\int |F_i(mt) F_j(nt)|^2\,dt
  \le (M/N)N^{-b}, \tag{8}
```

where $`W`$ is a positive integer $`\asymp_* M`$ containing all the multiplier supports in $`[-W,W]`$. Indeed choose $`\tau`$ so $`N^\tau\le W\le N^{1-\tau}`$ with power slack and $`\tau/10^4<\kappa`$. Conjugating the coefficients allows either sign when bounding magnitudes. Normalize by a common subpower bound on coefficients. Failure of any power saving would give, along a subsequence, one choice of signs and a dyadic range of heights with left side $`\gtrsim M/N`$. The [summed squares inverse](../paired-peaks/README.md#2-a-quantitative-inverse-for-the-summed-squares), with its multiplier upper bound $`W`$ and its loss exponent zero, gives a translated progression excluded by (1).

Second, for every sufficiently small fixed $`\xi>0`$ there is a fixed $`b'>0`$ such that outside a set of measure $`\le(M/N)N^{-b'}`$ we have simultaneously

```math
R_i(t)=
  \sum_{m:\ |F_i(mt)|>H^{-\xi}}
\psi_i(m/M_i)F_i(mt)+O(N^{-b'}). \tag{9}
```

This follows from [Assigned Peaks Corollary 4](../assigned-peaks/deletion.md#1-statement), decreasing $`b'`$ to absorb subpower factors and using $`N\le H^C`$.

## 2. Necessary joint condition

Assume (2) for $`r\ge2`$. We may decrease the set $`S`$ to at least half its measure with

```math
\sum_{i,\,0<|m|\le W}|F_i(mt)|^2\lesssim1
```

throughout, by Parseval and averaging.

Fix sufficiently small $`\tau>0`$ and then take $`\xi>0`$ in (9) with $`4\xi<b/2`$. Outside another exceptional set of measure at most $`O((M/N)N^{-b/2})`$, all multipliers occurring on the right sides of (9) with nonzero test have pairwise heights below $`N^\tau`$, by (8). Let $`\tau,\xi`$ tend to zero sufficiently slowly. Precisely, choose fixed pairs tending to zero and pass from one to the next only when both exceptional sets are negligible against $`|S|`$ and the error in (9) is less than half the common lower bound on $`|R_i|`$ in (2), for all subsequent instances.

At each remaining $`t\in S`$ there are subpower many multipliers in (9) with nonzero test by the sum of squares bound. Thus for each $`i`$ one of them, say $`m_i`$, satisfies

```math
|\psi_i(m_i/M_i)|\gtrsim1,\qquad |F_i(m_i t)|\gtrsim1.
```

Put $`d=\gcd(|m_1|,\ldots,|m_r|)`$ and $`a_i=m_i/d`$. Then $`|a_i|\lesssim1`$, since it is the least common multiple of the $`r`$ numbers $`|m_i|/\gcd(|m_i|,|m_j|)`$, each at most $`N^\tau`$. Thus $`d\asymp_*M`$.

Fix one tuple $`(a_i)`$ carrying $`\gtrsim M/N`$ measure. It is compatible by taking any one of the corresponding $`d`$ as $`D`$. Since there are $`\lesssim M`$ possible $`d`$, one value gives $`\gtrsim1/N`$ measure. The variable $`s=dt\bmod1`$ is uniform for uniform $`t`$, so (5) follows.

This also proves necessity in Theorem 1. Apply the result with two identical copies of the sum, and apply Cauchy–Schwarz to (5), using invariance of Haar probability under each nonzero integer multiplication.

## 3. A sufficient test at one shorter scale

Fix $`\theta=\gamma/C`$ and $`\tau>0`$ as in §1 with $`\tau<\theta/200`$. Suppose $`\mathcal D`$ consists of $`\gtrsim M`$ integers $`d\asymp_*M`$ with no prime factor at most $`N^\tau`$. Set

```math
J_{i,d}(s)=\sum_{j\ne0}
\psi_i(jd/M_i)F_i(js).
```

There are only subpower many $`j`$ in this sum, all $`|j|\lesssim1`$. We claim that (2) follows if uniformly in $`d\in\mathcal D`$,

```math
N\int_{\mathbb T}\prod_{i=1}^r|J_{i,d}(s)|^2\,ds
\gtrsim1,\qquad r\ge2. \tag{10}
```

One sum can again be tested by taking two identical copies.

Indeed $`\|J_{i,d}\|_\infty\lesssim1`$ and $`\int|J_{i,d}|^2\lesssim1/N`$ by Parseval for the individual terms and the triangle inequality. For each $`i`$, the integral on the left without the $`i`$th factor, still multiplied by $`N`$, is $`\lesssim1`$ since at least one factor remains. Thus we can retain at least half the integral where each $`|J_{i,d}|`$ is above a suitable common subpower lower bound. By the supremum bounds this has measure $`\gtrsim1/N`$.

Consequently the incidences $`(t,d)`$ with $`|J_{i,d}(dt)|\gtrsim1`$ for all $`i`$ have total measure $`\gtrsim M/N`$, counting $`d`$ with multiplicity. For each $`i`$ there is a supporting $`m=jd`$ with $`|F_i(mt)|\gtrsim1`$ and $`0<|m|\le W`$.

Fix $`\xi>0`$ in (9) with $`4\xi<b/2`$. Except for a negligible part of this incidence measure, for every $`i`$ all $`0<|n|\le W`$ with $`|F_i(nt)|>H^{-\xi}`$ are divisible by $`d`$. In fact if $`d\nmid n`$, pairing with the supporting $`m`$ for that $`i`$ gives

```math
R(m,n)\ge d/(d,n)>N^\tau
```

by the prime factor condition. For any fixed $`m`$, at most subpower many $`d`$ divide it, so (8) charges all exceptions by at most $`(M/N)N^{-b+2\xi+o(1)}`$.

After this pruning there is at most one $`d`$ per $`t`$. Otherwise the supporting $`m=jd`$ in the first role would be divisible by a second $`d'`$. This implies $`d'/(d,d')\mid j`$, forcing $`d'\mid d`$ by the same prime factor condition and $`|j|\lesssim1`$. As $`d/d'\lesssim1`$ we get equality.

We now have $`\gtrsim M/N`$ measure in $`t`$, and can discard the exceptional set of (9). For the retained incidences that formula gives

```math
R_i(t)=J_{i,d}(dt)+O(N^{-b'}+H^{-\xi+o(1)})
```

since only subpower many multiples of $`d`$ occur in the support. This proves (2) from (10).

## 4. Sufficiency under positivity

Assume (5) with compatible $`a_i`$, and take all coefficients and tests real and nonnegative. For $`D`$ as in (4), there is an interval of length $`\gtrsim M`$ about $`D`$ in $`[D/2,2D]`$ on which $`|\psi_i(a_i d/M_i)|\gtrsim1`$ for all $`i`$. This follows from bounded derivatives and $`|a_i|\lesssim1`$. Since $`M\ge N^\theta`$, [Lemma 3](sieve.md) supplies $`\mathcal D`$ as in §3 in this interval.

All Fourier coefficients of $`J_{i,d}`$ are nonnegative. In expanding the integral in (10) therefore retain just $`j=a_i`$ for the two corresponding factors in each role. This gives (10) by (5). Thus the first implication of Theorem 2 is reversible under the stated hypotheses.

## 5. Sufficiency for one sum with complex coefficients

Suppose (3) holds. Write $`\psi=\psi_1`$, $`F=F_1`$ and let $`B=\max\{|x|:x\in\operatorname{supp}\psi\}>0`$. Choose a closed interval of positive length in $`(B/2,B)`$ on which either $`|\psi(x)|`$ or $`|\psi(-x)|`$ is bounded below by a positive constant. Take the integers $`d`$ with $`d/M`$ in this interval supplied by [Lemma 3](sieve.md), so $`|\mathcal D|\gtrsim M`$ as in §3. Only $`j=1,-1`$ can occur, giving

```math
J_{1,d}(s)=\psi(d/M)F(s)+\psi(-d/M)F(-s).
```

Since all labels are positive, projection onto either the positive or the negative frequencies separates the two terms. Each projection on this frequency range has $`L^4`$ operator norm $`O(\log(2Y_1))`$. Indeed convolve with the sum of $`e(\pm n s)`$ for $`1\le n\le Y_1`$, whose absolute value is $`O(\min(Y_1,1/\|s\|))`$, where $`\|s\|`$ denotes distance to the nearest integer. Integrating the bound gives the claimed norm by the triangle inequality.

Project onto the term with coefficient bounded below. We obtain $`N\int|J_{1,d}|^4\gtrsim1`$ from (3). Using two identical copies in (10) now proves Theorem 1.
