# The measure of a structural witness

[Main results and proof index](README.md)

We work first on **one factor at level one**. It is linear or has a single offset column. Write $`D=d+1\ge3`$. In the linear case we test centered functions of the linear lattice. In the affine case we test functions with zero mean over the offset at each linear lattice. The latter include all nonconstant offset Fourier modes with continuous compact coefficients in charts. Thus [the lifting argument](lift.md#3-a-common-restriction-for-one-product-of-tests) uses one threshold $`e(p)`$ in either case. The choice does not vary with the test. A nonzero one-column frequency remains nonzero modulo all sufficiently large primes.

## 1. Choice of blocks

Take $`\delta\downarrow0`$ in [the lift](lift.md) and at each stage use a large enough fixed cutoff and a restriction $`\mathcal R`$ for a growing finite list from a countable determining set of centered tests and pairs of error intervals. Use blocks of primes in the class $`1\bmod m'`$, where $`m'`$ is a multiple of any required fixed modulus and eventually of every fixed integer. This ensures the congruences for incidence mixing at any fixed layer. Always take the modulus fixed first, then the lower prime endpoint large and reciprocal sum large, then $`N`$ sufficiently large. Equivalently work in successive limits throughout and extract a diagonal sequence for the countable tests. The bounds for tails and (4) in [the lift](lift.md#4-the-prime-means) are used after taking the $`N`$ limit at each fixed block. Take subsequences for the limiting ordinary counts and observations before making these choices.

We will translate the bracket averages by a fixed distance on the logarithmic scale. Here this is used on functions of a positive real variable $`q`$ defined by the same statistics at every real $`q`$, with no explicit dependence on prime digits. Partition $`[\log P,\log Q]`$ into intervals of a small fixed length $`\eta`$. By the prime number theorem in arithmetic progressions, for fixed $`m',\eta`$ and any sufficiently large left endpoint $`s`$, the reciprocal sum on $`[e^s,e^{s+\eta})`$ is

```math
(1+o(1))\,\eta/(\varphi(m')s)
```

uniformly beyond that endpoint, by partial summation. Use also the intervals with endpoints shifted by the prescribed distance. Their masses have ratio tending to one, and bounded end pieces have negligible normalized mass. Thus for bounded uniformly equicontinuous functions on the logarithmic scale the stated translations are harmless. Approximate by constants on the cells and decrease $`\eta`$ along the diagonal.

## 2. Construction and absolute continuity

At time $`t`$ in the finite problem write $`(x,z,k)`$ for the extended points of the observation, with $`k=0`$ in the linear case. Read only primitive columns, identifying opposite signs. For $`k=0`$ count each sign with weight $`1/2`$. Otherwise take the sign with $`k>0`$. A nonzero point in the sense of (5) always produces such a point by dividing by its content. Set

```math
y=(x,pz)\in\mathbb R^D,\qquad
H_p(y,k)=\max(|y|,|k|).
```

Use a primitive point with least $`H_p`$ as the designated witness. It exists by discreteness. Ties can be settled measurably, preserving the sign convention. We will work on bounded windows only, where the choice among different primitive lines is immaterial in the limit.

Given the restriction $`\mathcal R`$ of §1, put a measure of weight $`p^2`$ on each of its ordered winning pairs at different centers with scaled errors

```math
s=pN(vt-n_v),\qquad s'=pN(wt-n_w).
```

Attach the witness $`(y,k)`$ and for its layer attach the compact mark

```math
\xi=(\xi_1,\xi_2,b,c)=M^{-1}(v,w,a,hk),
  \qquad M=\max(v,w,\|a\|,|hk|), \tag{1}
```

where the speed of this column at horizontal $`x`$ is $`a x+hk`$. Omit the offset in the linear case. In all cases the maximum of the four indicated norms for $`\xi`$ is one. Sum over all integer numerators at the two sparse labels, with the usual masks. Take expectation in $`t`$ and the bracket average. On compact error ranges the total measure is bounded by the pair estimate for $`\mathcal R`$ in [the lift](lift.md#1-setting), or by dropping the restriction. Pass to a vague limit $`K`$ on errors, witness and marks. The projection to $`(s,s')`$ is bounded above by $`ds\,ds'`$ since this holds after dropping the witness and pair restriction in the limit. We use $`W`$ of size at most $`N`$.

Here are the facts ensuring absolute continuity in $`y`$. Under Haar probability the mean number of primitive witnesses in a bounded real set $`U`$ in position $`y`$ and at a fixed layer $`k`$ is $`c_k|U|/p`$, where

```math
c_0=\frac1{2\zeta(D)},\qquad
c_k=\prod_{l\mid k,\ l\ {\mathrm{prime}}}(1-l^{-D})\quad(k>0).
```

Use Siegel for $`k=0`$. For $`k>0`$ integrate the offset, using inclusion-exclusion on divisibility of the linear coordinates by the primes of $`k`$. These are the [ordinary incidence laws](../progressions/incidence.md). The constants have a uniform positive lower bound. In a fixed bounded window in $`(y,k)`$, the probability of two distinct primitive lines is $`O(1/p^2)`$. For two linear columns use the independent second intensity, obtained by [integrating the extra column](../pair-incidence/plane.md) as $`D\ge3`$. For one linear and one affine column, integrate the offset first and then use Siegel. For two affine columns of layers $`k,k'>0`$, their linear combination with coefficients $`k'/g,-k/g`$, $`g=\gcd(k,k')`$, is a nonzero linear point in a fixed enlarged window. Zero would make the original extended columns proportional, hence equal by primitivity. Thus the preceding linear and affine bound applies.

With the centered source count capped by $`B`$, [the first bound of (4)](lift.md#4-the-prime-means) gives an upper bound $`O_B(|U|)`$ on the weighted pair mass in $`U`$ and $`O_{B,R}(1/p)`$ on that with two different primitive lines in a window of size $`R`$. These apply to open boxes with null boundary, and after the $`N`$ limit on every real parameter $`q`$ on using $`q`$ in place of $`p`$ throughout. The cap can be removed in the prime average by (2) of the same chapter. Thus the projection of $`K`$ on the real witness coordinates at each layer, for bounded errors, is absolutely continuous. Indeed the limits with caps have bounded densities, and the total discarded masses tend to zero. Also replacing the witness by any other rule choosing a line whenever one occurs in a prescribed bounded window makes no difference on that window, provided every other contender is in some fixed enlarged window. In particular one may read occurrence in the window directly.

## 3. Two symmetries

The measure $`K`$ is homogeneous of degree two under

```math
(s,s',x,z,k,\xi)\mapsto
(r s,r s',x,r z,k,\xi),
  \qquad r>0, \tag{2}
```

now denoting the vertical coordinate in $`y`$ by $`z`$. This means the image of a Borel set of finite measure has $`r^2`$ times its measure.

To verify this for compact tests, replace $`p`$ by any real $`q`$ in the construction. For nearby positive parameters $`q,q'`$ the errors and witness positions before designation differ by the displayed scaling. If the test is nonzero for at least one choice, all possible competing witnesses are in a common enlarged window. For each fixed parameter the pair mass with two competing lines in this window is bounded, with cap $`B`$, by $`O_B(1/q)`$ in upper limit. For omission of the cap at a real parameter $`q`$ within a fixed ratio of a prime $`p`$ use the price at $`p`$ with the containing radius increased by that ratio. Thus with an arbitrarily small average error in the prescribed limit order, one may compare the statistics at nearby parameters by uniform continuity, including the factor $`q^2`$. More explicitly compare a statistic at each prime in a logarithmic cell with that at the left endpoint. Both use the same masks and $`\mathcal R`$, and the error from the cap and competing witnesses is bounded using just that prime. The same comparison applies with both parameters multiplied by a fixed $`r`$, using an enlarged radius at the original prime. Use the cell argument of §1 on the resulting endpoint sums. This proves translation invariance of the logarithmic average of these statistics. Comparing the definitions at $`p`$ and $`rp`$ now gives (2), again neglecting competition in the enlarged window. This argument needs no continuity of raw witness selection.

The second symmetry is invariance under

```math
(s,s',x,z)\mapsto
(s+\xi_1 u,\ s'+\xi_2 u,\ x,\ z+(bx+c)u)
  \qquad (u\in\mathbb R), \tag{3}
```

at fixed $`k,\xi`$. Indeed for a fixed pair and a fixed layer one can change time by $`u/(NpM)`$ with $`M`$ as in (1), preserving masks, primitivity and all three positions by the asserted formula for their changes. There is a point about other layers when the offset is very large. For $`k>0`$ all fixed bounded layers move boundedly under this change on bounded windows since $`|h|/M\le1`$. For $`k=0`$ read a linear witness using linear columns alone, which is legitimate by §2 before and after the change. Thus in all cases the effect of competing witnesses is negligible. To make the last comparison without summing unbounded multiplicities, first keep only configurations with a unique line in a fixed large window. Each transformed contribution from these configurations occurs at the new time with the same pair and one line in the transformed test window. Failure of uniqueness there requires two lines in a still larger window at the old time, using the inverse change on bounded coordinates. Increase the initial uniqueness window accordingly. This gives one inequality for nonnegative tests, and reversing $`u`$ gives the other. The changes of time are made separately in the integral for each label pair, so there is no Jacobian loss from varying $`M`$.

## 4. Integrated weights

Disintegrate over $`(k,x,\xi)`$, using a positive integrable weight in the errors to make the disintegrating measure finite and removing it in the fibers. The resulting measures on $`(s,s',z)`$ have finite masses in bounded error ranges even when $`z`$ is unrestricted. Identities (2) and (3) pass to the fibers for a countable dense group and then to all parameters by continuity.

On the set $`\xi_1=\xi_2=0`$, invariance (3) forces $`bx+c=0`$ by finiteness in $`z`$. For each fixed layer $`k`$, write $`H_N=\max(\|a\|,|hk|)`$. If $`H_N=0`$ there is no fiber with both sparse directions zero. Otherwise pass to a subsequence on which $`(a,hk)/H_N`$ has a limit. For marks with $`\xi_1=\xi_2=0`$ we necessarily have $`(b,c)`$ equal to this single limiting pair of norm one. Its affine zero set in $`x`$ is Lebesgue null. The absolute continuity of the witness marginal in §2 therefore excludes these fibers.

On all other fibers the projected measure of $`(s,s')`$ is invariant along a nonzero line and homogeneous of degree two. It is therefore constant times Lebesgue measure on each of the two open half-planes bounded by that line. Indeed the transverse measure is homogeneous of degree one on $`\mathbb R`$ and so has no atom at zero and constant density on each side. Consequently, for any even $`f`$ of compact support in $`(-1,1)`$ with integral zero,

```math
\int f(s)f(s')\,dK=0 \tag{4}
```

separately on each layer. The product is unchanged by joint negation, and its full plane integral is zero.
