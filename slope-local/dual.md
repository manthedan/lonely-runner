# Completing the sieve when the excess scale has exponent zero

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-the-remaining-scale). Use the [dual sieve](../slope-dual/README.md#3-proof-of-theorem-2) with its [extension to all dimensions](../slope-flags/finish.md). We detail the changes to these arguments. All discards are in the mass with factor $`q^2`$ and cap $`K`$ at the stated narrow radius. Take $`N\to\infty`$ first at each fixed $`q`$, then $`q\to\infty`$.

## 1. Geometry

Use the [setup of the long-coefficient estimate](support.md#1-setup-and-assertion), including

```math
s=d+1,\quad 0<\alpha<\kappa/(20s),\quad
\delta=q^{-1/(2d)},\quad H=a/(qN)=X^{1+o(1)},\quad
J=U/N=qH/P.
```

On the witness event the [many small dual vectors argument](../slope-dual/geometry.md#2-many-small-dual-points) gives a primitive shortest point $`h`$ with $`\varepsilon\le\|h\|\le R`$ and at least a fixed multiple of $`q\delta^d`$ nonzero vectors of $`\mathcal L(t)^*`$ of norm at most $`c_0\delta`$ in $`h^\perp`$. Here $`c_0`$ can be taken sufficiently small, depending on the fixed cuts, and the lower bound persists outside any fixed bounded number of proper subspaces as detailed in [the subspace selection](../slope-flags/projection.md#2-a-fixed-subspace-for-each-tail). The loss can be made arbitrarily small. This uses the first moment only. The retained vectors span $`h^\perp`$.

The [displacement and common lifts](../slope-dual/geometry.md#3-displacements-and-common-lifts) use $`r=(v,w)\le X^{o(1)}`$, $`D=P E\asymp H`$ and $`P\le X^{o(1)}`$. Each lift costs at most $`2/(N^2 rH)`$, with $`r`$ choices of $`\theta`$ at fixed $`P`$, independent of $`E`$. Use all $`\Gamma_e`$ for $`e\mid E`$, $`e\le X^{2s\alpha}`$, obtained from $`\Gamma`$ by replacing $`\theta,U`$ by $`e\theta,U/e`$. As in [the multiplier map](../slope-dual/geometry.md#4-a-lattice-for-all-the-multipliers), $`D_t`$ sends $`\Gamma_e`$ into $`\mathcal L(t)`$ with numerator multiplied by $`E/e`$. Its transpose sends actual small dual vectors to vectors in $`\Gamma_e^*`$ of norm at most $`\delta`$, with vertical integer

```math
y'=y/e=(E/e)\ell \tag{1}
```

for the actual vertical integer $`\ell`$. Here $`y`$ is the integer for the original $`\Gamma^*`$.

The [new central cut](central.md#1-the-cut) gives both geometric consequences of the multiplier map. A point of $`\Gamma_e`$ of norm $`T`$ with structural speed $`z`$ gives

```math
rP e z=A v+B'w,\qquad |A|+|B'|\ll_C rPe T.
```

Thus the minimum lengths in $`\Gamma_e`$ can all be required to exceed any fixed threshold at the given $`q`$, by the cut on the images in the corresponding bounded window. Also no vector of length at most $`X^{2s\alpha}`$ in $`\Gamma_e`$ other than zero can map to the line of $`h`$. Its image would be an integer multiple of that primitive point with multiplier $`O_{C,\varepsilon}(X^{2s\alpha})`$. Substitution in this relation gives one for $`h`$ of height at most $`O_{C,\varepsilon}(rP X^{6s\alpha})<X^\kappa`$ eventually. Both exclusions hold simultaneously without counting the divisors $`e`$.

## 2. Common factors

Use the [common-factor bounds](../slope-flags/cofactors.md). They involve first the reduced horizontal lattice $`B\mathbb Z^d`$ with basis lengths $`1/L_i`$. Its longest arithmetic side exceeds $`(\log X)^4`$ since $`\prod L_i\asymp N`$. Put $`b_*=\gcd\{|b_i|:L_i>(\log X)^4\}`$ in this basis. We can require for some sufficiently large fixed $`A`$ depending on the allowed errors that

```math
r/(r,b_*)\le(\log X)^A. \tag{2}
```

Here are the changes. In [the valuation tests](../slope-flags/cofactors.md#1-what-a-witness-can-satisfy) test only $`p\mid v`$ with $`p\le X`$, sufficient since $`r\le X^{o(1)}`$. Require at most $`(\log X)^2`$ such primes per $`v`$. The exception count is $`o(N)`$ since $`v\le C N X`$ and the uniform initial-interval expectation of $`2^{\omega_X(v)}`$ is $`O(1+\log X)`$ as in [the projection argument](projection.md#2-a-divisibility-test). These exceptions cost $`o(1)`$ by the pair bound. For primes above $`\log X`$ the inverse-side error per prime in (3) of the valuation tests is at most $`(\log X)^{-4}`$. Thus even weighted by $`\log p`$ their sum tends to zero. Also

```math
\sum_{\substack{p\mid v\\p\le X}}\frac{\log p}{p-1}
  \ll\log\log X
```

by the count bound, summing first through $`(\log X)^4`$. These are the required changes to obtain (4) of the valuation tests. The [single-power orbit](../slope-flags/cofactors.md#2-a-single-prime-power-on-an-orbit) and the subsequent weighted selection of a power of $`r`$ are unchanged. They prove (2).

Return to the long split of the dual basis at $`X^\alpha`$. Use [the bound proved before extraction](support.md#1-setup-and-assertion),

```math
\omega_X(C_*)\le(\log X)^2.
```

Use only pairs and choices $`P,\theta`$ admitting a retained occurrence. The basis and $`C_*`$ depend on $`P,\theta`$ and the pair, independently of the remaining multiplier $`E`$. With $`P_0`$ the large fixed prime cutoff and $`Z=X^{\eta_0/(1+\log q)}`$ from [the factor profiles](../slope-dual/profiles.md#1-parameters-and-profile), put

```math
e=\prod_{\substack{p\mid C_*,\ p\mid E\\P_0<p\le Z}}p.
```

This is the extraction used in the dual sieve. The prime power restrictions on $`D`$ make $`E/e`$ coprime to all the indicated primes. We can require

```math
P,e\le(\log X)^A \tag{3}
```

after increasing $`A`$. Indeed [the proof for these divisors](../slope-flags/cofactors.md#4-two-other-divisors) needs only

```math
\sum_{\substack{p\mid C_*\\p\le Z}}\frac{\log p}{p-1}\ll\log\log X,
  \qquad
\sum_{\substack{p\mid C_*\\p\le Z}}\log p\ll(\log X)^3.
```

These follow from the count just proved. More explicitly the average logarithm of $`P`$ on $`D\le2H`$ is at most $`\sum_{p\mid r}\log p/(p-1)\ll\log\log X`$. After restricting $`P`$, count $`E\le2H/P`$ prime to $`r`$ and divisible by each test prime prime to $`r`$. Its count is at most $`(2H/Pp)\varphi(r)/r+\tau(r)`$ by inclusion-exclusion, where $`\tau`$ counts divisors. Sum with weight $`\log p`$, average over the $`r`$ choices of $`\theta`$, sum over the polylogarithmically many $`P`$ and divide by $`H`$. The main term costs $`O(\log\log X)`$ using $`\sum_P1/P\le r/\varphi(r)`$. The error is negligible by $`\tau(r)\le X^{o(1)}`$. Markov gives (3). This reasoning uses the definition of $`e`$ directly, before using $`\Gamma_e`$ on any retained occurrence.

## 3. Extraction and missing primes

Apply [the full-rank argument and basis replacement](../slope-dual/long.md#2-bounding-the-extra-divisor) with [the all-dimension thresholds](../slope-flags/finish.md#1-the-long-and-short-axes). There are $`k\le s-1`$ short axes. A deficient projection of the actual small dual vectors to these $`k`$ coordinates, before or after extraction, would give an integral normal and hence a nonzero primal point of length $`O(X^{k\alpha})`$ mapping to the line of $`h`$. This was excluded in §1. As there, $`e\mid C_*`$ allows keeping the long axes, replacing the short part by a reduced basis for its index-$`e`$ sublattice. In the resulting basis of $`\Gamma_e^*`$ with lengths $`1/T'_i`$ the rows supplied by §1 lie in

```math
|n_i|\le M_i=C_3\delta T'_i,\qquad
V_*=\prod_i M_i\asymp\delta^s J/e,\qquad
y'=\sum_i c'_i n_i=(E/e)\ell,\quad\ell\ne0. \tag{4}
```

The form $`c'`$ is primitive, the long $`T'_i=T_i\ge X^\alpha`$ and the short $`T'_i\ll X^\alpha`$. All $`T'_i`$ can be required to be arbitrarily large at each fixed $`q`$ by §1.

Use the [prime profiles for $`D`$ and $`\ell`$](../slope-dual/profiles.md) with the changes in [the all-dimension argument](../slope-flags/finish.md#3-completing-the-proof). In particular those profiles use initial intervals of length at least $`X^{.8}`$, which holds here both for $`\lfloor2H\rfloor`$ and for $`\lceil c_0 qN\rceil`$. Only the $`D`$ interval needs the upper bound $`O(X)`$. The following integer records the unavailable primes.

```math
W=r\prod_{\substack{p\mid C_*\\p\le X}}p.
```

Indeed every bin prime is at most $`Z<X`$, and the harmonic costs of $`e,P`$ use only the displayed factors. In particular for $`Y_0=(\log X)^{B_0'+12}`$ with $`B_0'`$ any sufficiently large fixed exponent,

```math
\sum_{\substack{p\mid W\\p>Y_0}}1/p\ll(\log X)^{-10},\qquad
\sum_{\substack{p\mid W\\p>Z}}1/p=o(1),\qquad
\prod_{p\mid W}(1-1/p)\gg1/\log X. \tag{5}
```

Use $`\omega_X(C_*)\le(\log X)^2`$, $`r\le X^{o(1)}`$ and the elementary prime estimates. Take $`Y_0`$ for the lower cutoff of the first $`m_0`$ bins, so $`m_0/m\to1`$ at each fixed $`q`$.

For a prime $`p\mid W`$ in these first bins dividing $`\ell`$, let $`i`$ be the first unit coefficient in (4) modulo $`p`$. If on a short axis, the [subspace selection](../slope-flags/projection.md), [quotient by zero speeds](../slope-flags/quotient.md) and [rank loss estimate](../slope-flags/count.md) exclude

```math
p>\max((T'_i)^{B_0'},(\log X)^{B_0'})
```

at vanishing cost, choosing the fixed exponent sufficiently large in terms of $`s,A`$. All their input bounds have been verified. In particular $`p\nmid E/e`$, and the powers of $`T'_i\log X`$ bounding coefficients and errors are automatically $`o(N)`$ since $`X=N^{o(1)}`$. The dual exclusions used there cost only a fixed factor by §1 and full rank. The intermediate range $`(T'_i)^{1/2}<p\le(T'_i)^{B_0'}`$ fits in a bounded number of bins, and the remaining short-axis primes have $`p\le M_i`$.

Consequently the [exceptional row estimate and lower profiles](../slope-dual/short.md#3-what-is-left-to-count) apply with up to $`s`$ intermediate blocks, using $`.03t/s+B_q`$ for the block count through bin $`t`$ as in the all-dimension proof, with $`B_q=O_s(1+\log q)`$ at fixed parameters. The sum in (5) beyond $`Y_0`$ pays both the extra prime cost of an exceptional row in the box sieve and the loss for omitting unavailable prime factors of $`D`$ in these first bins. In that last loss one sums only over primes through $`Z`$, so the truncation of $`W`$ is harmless.

## 4. Factors above the bins

There is one more use of the size of the speeds in [the divisor count](../slope-dual/finish.md#2-dividing-a-given-value). We replace it by an added restriction on the original dual integer. Fix $`C_4>2C+1`$, so $`E/e\le2H\le C_4 X`$. For **all** small nonzero actual dual vectors as in §1 require

```math
\#\{p\mid\ell: Z<p\le C_4 X\}\le C_5(1+\log q). \tag{6}
```

This costs vanishing mass in the two limits for large fixed $`C_5`$. Indeed for a uniform positive integer in an initial interval the expectation of two to this prime count is bounded by

```math
\prod_{Z<p\le C_4 X}(1+1/p)\ll_{\eta_0}1+\log q.
```

Thus the exceptional fraction is $`O(q^{-10})`$. By [the unconditional dual marginal](../slope-dual/profiles.md#3-using-the-two-marginals), the probability of a vector at any specified nonzero $`\ell`$ is $`O(1/N)`$, with $`|\ell|\le c_0 qN`$. Summation and multiplication by the cap factor $`K^2 q^2`$ suffice.

In counting at a row (4), insist on at least one eligible divisor $`E/e`$ and its corresponding $`\ell`$. The count of distinct prime factors of $`D`$ above $`Z`$ is $`O(1+\log(1+\log q))`$ and their exponents are bounded by the original $`D`$ profile. From this one eligible choice and (6) it follows that **the value $`y'`$** has $`O(1+\log q)`$ distinct prime factors in $`(Z,C_4 X]`$. This bounds the supply for every divisor at the row because no larger prime can divide $`E/e`$. Thus the cost of listing its factors above $`Z`$ is at most

```math
\exp(O((1+\log(1+\log q))^2))=q^{o(1)}
```

as in that divisor count. No bound on the total number of larger prime factors of $`y'`$ is used.

## 5. Summation

The [divisor concentration lemma](../slope-dual/entropy.md#1-statement) only uses the polynomial bound on its omitted integer $`W`$ for the omitted prime weights above $`Z`$ and through bin $`m_0`$. These are exactly covered by (5). In particular the change in each single-draw Fourier transform through bin $`m_0`$ is $`o(1)`$ uniformly, and the product comparison at the end of §1 of that lemma holds. Thus the same arbitrarily small exponential dependence on the profile slack is available.

Apply the [box sieve and row count](../slope-dual/finish.md) to (4) with (5) and §4. The sieve uses long sides $`\gg\delta X^\alpha`$, the two marginal product restrictions through $`Z`$, and the first unit coefficient in the short range only for the extra exceptional prime with $`p\le M_i`$. Its proof uses no size bound on the coefficients. Take $`\eta_0`$ sufficiently small in terms of $`\alpha`$ as there. With the upper profile adjustments of §3, the combined lower profile through bin $`t\le m_0`$ on nonexceptional rows is still $`1.85t-O_s(B_q)`$ before the loss of repeated primes. The cited concentration bound with slack $`O_s(B_q)`$ plus twice the repeated-prime count therefore gives

```math
\ll q^{o(1)} V_* \prod_{p\mid W}(1-1/p)
```

for the number of eligible row-divisor pairs at fixed $`P,\theta,e`$. Here $`q^{o(1)}`$ allows a factor $`C_\sigma q^\sigma`$ for any fixed $`\sigma>0`$, valid for sufficiently large $`N`$ depending on $`q`$.

The squarefree $`e`$ are supported on primes of $`W`$ outside $`r`$. Consequently

```math
\prod_{p\mid W}(1-1/p)\sum_e\frac1e
  \le\prod_{p\mid r}(1-1/p).
```

At fixed $`P,\theta`$ each retained $`E`$ yields at least a constant times $`q\delta^d`$ different rows for its $`e`$, by the injective transpose map in §1. Summing and dividing by this number bounds the count of such $`E`$ by

```math
\ll q^{o(1)}\delta\frac{H}{P}
\prod_{p\mid r}(1-1/p)
```

since $`V_*\asymp\delta^s qH/(eP)`$. Average over the $`r`$ choices of $`\theta`$ and sum over $`P`$ with $`\sum_P1/P\le r/\varphi(r)`$. Division by $`H`$ leaves $`O(q^{o(1)}\delta)=o(1)`$ uniformly over the sparse pair, as required by the lift cost in §1.

The fixed geometric and displacement errors, common-factor errors and prime-power errors for $`D`$ can all be made arbitrarily small before taking the limits. Choose $`A`$ for (2)–(3), then $`B_0'`$ and the block lengths, and the profile constants with $`q`$ sufficiently large as in [the order of choices](../slope-flags/finish.md#2-order-of-the-constants). All lower bounds on basis lengths required at a given $`q`$ are imposed before the $`N`$ limit. The remaining errors vanish in the stated order. This proves Theorem 2.
