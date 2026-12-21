# Coincidences among subset logarithms

[Main results and proof index](README.md)

## 1. Two estimates for primes

For the blocks of [Projections §1](projections.md#1-a-block-of-primes) we use

```math
\sup_{\sigma\in I}\left|\sum_{p\in\mathcal B} p^{-1+i\sigma}\right|
  =o(H) \tag{9}
```

on any fixed compact real interval $`I`$ avoiding zero. Also

```math
\int_{-1}^1
\prod_{p\in\mathcal B}(1+\cos(\sigma\log p)/p)\,d\sigma
  \le\exp(o(H)). \tag{10}
```

Here and below a bound by $`\exp(o(H))`$ means the logarithm of the positive part, with values below one increased to one, is $`o(H)`$.

We include details. The elementary Chebyshev bound $`\#\{p\le t\}\ll t/\log t`$ follows by bounding the product of primes in $`(m,2m]`$ by $`\binom{2m}{m}`$ and summing over dyadic ranges. Thus in the full prime sum up to $`x_0`$, changing the real exponent to $`-1-1/\log x_0`$ and extending to all primes costs $`O(1)`$, by partial summation. The resulting complex sum differs by $`O(1)`$ from $`\log\zeta(1+1/\log x_0-i\sigma)`$ on the Euler product branch, by summing the higher powers. In particular at $`\sigma=0`$ the full harmonic sum is $`\log\log x_0+O(1)`$.

The zeta function extends regularly to the line $`\operatorname{Re}s=1`$ off its simple pole at one, by integrating the bounded error of $`\lfloor t\rfloor-t`$ against $`s t^{-1-s}`$. It is nonzero there. Indeed for $`a>1`$ the identity $`3+4\cos t+\cos(2t)=2(1+\cos t)^2`$ gives

```math
|\zeta(a)|^3|\zeta(a+i\sigma)|^4|\zeta(a+2i\sigma)|\ge1
```

by the Euler product. A zero at $`1+i\sigma`$ with $`\sigma\ne0`$ contradicts this on letting $`a`$ decrease to one. Thus the Euler logarithm stays bounded on the indicated compact intervals off zero, by continuation near the interval, proving (9) after omitting primes of harmonic weight $`o(H)`$. For (10), the integrand is bounded by

```math
\exp(o(H))\min(\log x_0,1/|\sigma|)
```

by using the real part of the logarithm and the same omission. Integration costs $`O(1+\log\log x_0)`$, as needed.

## 2. A weighted coincidence count

For each $`S\subseteq\mathcal B`$ put

```math
a_S=2^{-|S|}\#\{(\epsilon_p)_{p\in S}\in\{-1,1\}^S:
|\textstyle\sum_{p\in S}\epsilon_p\log p|\le1\}.
```

Then

```math
\sum_S a_S/P(S)\le\exp(o(H)). \tag{11}
```

Indeed the Fourier transform of the triangle $`(1-|\sigma|)_+`$ is nonnegative everywhere and bounded below by a positive constant on $`[-1,1]`$, with the convention $`e^{i\sigma t}`$. Majorizing the interval test by this transform, then summing over signs and subsets, gives (11) by (10).

Let $`A(B)=\sum_{S\subset B}a_S`$, including $`S=B`$. If $`b=|B|`$, then for each $`j\le b`$,

```math
\#\{J,J'\subseteq B:\ |J|=|J'|=j,\
|\log(P(J)/P(J'))|\le1\}
  \le (b+1)\binom b j A(B). \tag{12}
```

Indeed $`S=J\triangle J'`$ has even size $`d`$, and there are at most $`2^d a_S`$ possible signed differences. The common part has $`\binom{b-d}{j-d/2}`$ choices. The ratio of this binomial to $`\binom b j`$ is at most $`1/\binom d{d/2}\le(d+1)2^{-d}`$ by counting $`j`$-sets. The bound (12) holds up to an absolute factor in any translated unit interval on the logarithm. Bin the $`j`$-sets by the integer parts of their log products. If the bin counts are $`n_k`$, each translated window costs a bounded number of shifted sums $`\sum n_k n_{k+a}\le\sum n_k^2`$, and the latter is bounded by (12).

## 3. Discarding parameters with many coincidences

Fix any $`\eta>0`$. In the initial pairing we may discard the parts with $`A(B)\ge\exp(\eta H)`$ on either side at cost $`o(1)`$ in the pairing. We do not claim they have small $`\mu`$ mass.

For the proof, first truncate the log tests of [Profiles §4](profiles.md#4-the-remaining-operator-assertion) at $`|\log|z||\le H_0^5`$, at cost $`o(1)`$ by the contraction bound. The physical bound (4) is now at most

```math
\exp(O(H_0^5))\,\mu_B\mu'_{B'}
```

on any pair of pieces. Use these truncated tests below. Fix a dyadic range $`M\le A(B)<2M`$ on the first side and write $`g`$ for the second vector, possibly after its own group restrictions. For each $`B`$ in the range let $`d_B=|\langle C f_B,g\rangle|`$. For any $`S`$ let $`\mu(S)`$ be the total mass in this range with $`S\subseteq B`$. We have

```math
\sum_{B\supseteq S} d_B
  \ll \sqrt{\mu(S)/P(S)}
  +\exp(O(H_0^5))\,\mu(S)\,|S|/R. \tag{13}
```

To see this, choose signs or phases of the first pieces to realize the sum of absolute values. The second pieces with $`B'`$ meeting $`S`$ have mass $`O(|S|/R)`$ by (6), giving the second term by the physical estimate. On the rest use the projection $`\prod_{p\in S} A_p`$. It fixes every indicated first piece and commutes with $`C`$. Applied to the remaining second vector it costs $`1/\sqrt{P(S)}`$ in norm by the shift averages at the unforced primes and orthogonality of group parameters. This proves (13).

Multiply by $`a_S`$ and sum over $`S`$. The left hand side is at least $`M\sum d_B`$. On the right $`\sum_S a_S\mu(S)\ll M`$, so Cauchy–Schwarz and (11) bound the first part by $`O(\sqrt M)\exp(o(H))`$. The second is $`o(M)`$ with a saving faster than any inverse power of $`H`$, since $`|S|\le C_0 H`$ on nonempty pieces. There are $`O_{C_0}(H)`$ dyadic ranges since $`A(B)\le2^{|B|}`$. This proves the required discard on the first side, and then on the second by the same argument. We may restore the original real tests on the retained parts.

We now use only the bounds $`A(B),A(B')\le e^{\eta H}`$, without any other regularity of the distribution of the sets $`B,B'`$.
