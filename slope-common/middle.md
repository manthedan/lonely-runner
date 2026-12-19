# Middle heights without an ordering of active lengths

[Main results and proof index](README.md)

We use [the setup](setup.md) and write $`\eta=1/(2048d)`$. We claim that the signed contribution with the auxiliary masks tends to zero at fixed $`q,T,P,J`$ in the range

```math
L^\sigma\le H<X^{1/10}.
```

The earlier [large ratio estimate](../slope-radial/high.md) needs a modification since we may have $`L_w\gg L_v`$. A large divisor count at the second label will be treated by inserting divisors into the moment and controlling the possible denominators of the resulting shifts.

## 1. The ordinary fourth moment

Work at a fixed $`v,G,D,H`$ with one set of the prescribed valuation choices and a dyadic frequency range $`Z\ge1`$, $`|\xi|\le X^\rho`$, with $`\rho<1/100`$. Use the [character pieces of the earlier proof](../slope-radial/phases.md#2-character-dependence-on-w), with $`C',\beta'`$ of the setup in place of $`C,\beta`$. We may use this version in place of [the sharper calculation](layers.md) here. Indeed all the choices at primes of $`\beta`$ cost $`L^{o(1)}`$. We may prescribe the additional prime if it was removed from $`\beta'`$ in forming the restricted lattice, using the last paragraph of the sharper calculation. In particular on each piece the characters read

```math
e(\lambda W/R),\qquad
c\lambda\equiv\beta'a_1(\eta_\xi/D)\pmod{R/\beta_*},
  \qquad R=C'/D,\quad
\beta_*=\frac{\beta'(D,A)}D.
```

For primes dividing $`\beta'`$ but not $`A`$, use the earlier prescription of the local lift digits of $`m`$ so the phase there is a scalar. All coefficient bounds below use absolute values. The residue classes at $`W`$ are independent of the character indices, the ratio and the numerator repetition.

Write $`s=c n_1`$, $`u=a_1 n_1`$. For the [second mask](beta-mask.md) write $`l=k t`$, $`k=(l,c)`$ and $`t\mid n_1`$. Include $`l=1`$ for the error weight. Denote the signed sum of these characters at fixed $`k,t`$, including the normalization of the setup and omitting $`b_l^+(w)`$, by $`A_{k,t}(W)`$. We use the letter $`t`$ here for the divisor only. As in [the repetition count](../slope-radial/phases.md#3-a-divisor-of-the-second-label), the total absolute coefficient per ratio and dual vector, including all repetitions, is bounded by

```math
O_j\left(\frac{\beta Z^{-j}}{U\delta Ht}\right)
\tag{1}
```

for each fixed large $`j`$. In fact the repetitions number $`O(U'/(DqHt))`$ and each costs $`O_j(q\beta D Z^{-j}/(U^2\delta))`$.

Extend the sums to all $`W`$ on each piece. When taking the fourth moment for an upper bound on the actual partner list we can thus drop all restrictions except $`W\ll A`$ and $`k\mid W`$. We sum in $`k`$ over indices with a nonempty actual list. For later use, consider the same moment on multiples of an arbitrary positive integer $`m_0`$ in place of $`k`$. The Poisson calculation of [the alias equation](../slope-radial/high.md#1-the-alias-equation) has cost $`O(A/(N m_0))`$, including the normalization by $`N`$, for each integer $`r_0`$ with

```math
m_0\sum_i\pm\lambda_i\equiv r_0\bmod R,\qquad
|r_0|\ll m_0 R/A\le m_0\beta.
```

Absorbing signs in the numerators, write $`\nu=a^\top/v`$. Clearing the four denominators and multiplying by $`\beta_*`$ puts

```math
\beta_*\left(\prod_i c_i\right)
  \left(m_0\beta'\sum_i(a_i/c_i)\xi_i-r_0D\nu\right)
```

in the kernel of the dual index modulo $`C'`$. Indeed the congruence for $`c_i\lambda_i`$ holds modulo $`R/\beta_*`$, so after this multiplication the congruence holds modulo $`R`$, and the factor $`D`$ converts it to one modulo $`C'`$. Whenever $`m_0\le X^{1/4}`$ the vector is zero. Its length is

```math
O\big(X^{1/4+4(1/10+\lambda)+\rho+o(1)}\big)
  =o(X^{2+\epsilon}/J_0),
```

using $`c_i\ll H\delta`$, $`\delta\le X^\lambda`$ with $`\lambda`$ here the small exponent in (1) of the setup, and $`\|\nu\|\ll1`$. Thus

```math
\sum_i (a_i/c_i)\xi_i=
  (r_0/m_0)D\nu/\beta'. \tag{2}
```

The restriction on $`m_0`$ holds for $`m_0=k`$ since $`k\mid c_i`$.

Take first this ordinary case $`m_0=k`$. The [affine fourth moment](../slope-radial/affine.md) applies since the dual frequency box has side product $`O(Z^d U)`$, its first side is $`\gg U^{1/d}\gg H^{1/d}`$, the first axis is absent by the signed test, and $`\delta\ll H^{4/\sigma}`$ by (2) of the setup. With $`B_1\asymp\beta`$ in that estimate, (1) gives

```math
\begin{aligned}
  \frac1N\sum_k\sum_{W\ll A,\ k\mid W}|A_{k,t}(W)|^4
  &\ll_j \left(\frac{\beta Z^{-j}}{U\delta Ht}\right)^4
    \frac A N\,\beta (Z^d U)^3 H^{4-\eta}\delta^2\\
  &\ll_j \beta^4 Z^{3d-4j}t^{-4}H^{-\eta}\delta^{-1}.
\end{aligned} \tag{3}
```

The affine estimate already includes the sum over $`k`$. As usual we sum absolute coefficients using the necessary relation (2), which is independent of the repetitions.

## 2. A large number of divisors at a partner

Group $`t`$ dyadically, $`T_0\le t<2T_0`$, and put

```math
V=HT_0,\qquad b=10+5/\sigma,\qquad \theta=\eta/100.
```

Thus for large $`N`$ all relevant $`l=k t`$ are at most $`V^b`$ by the upper bound on $`c`$. Let

```math
Z_0(W)=\#\{l\mid W:l\le V^b\}.
```

Fix a large integer $`J_1`$ with $`J_1\theta>100 b`$. Then fix $`\kappa>0`$ so small that $`\kappa b(J_1+1)<1/4`$. When $`V\ge X^\kappa`$, the count $`Z_0(W)`$ on actual partners is $`X^{o(1)}`$ by [local (3)](../slope-radial/local.md#2-divisors-near-this-length) at a constant times $`X`$, since $`V\ll X`$ from $`t\ll U'/(D qH)`$ and $`W=\delta' C_w/\beta`$. This is at most $`V^\theta`$. Consequently $`Z_0(W)>V^\theta`$ needs attention only for $`V<X^\kappa`$.

For this last range we prove that (3) still holds with $`H^{-\eta}`$ replaced by $`V^{-10b}`$ when only multiples $`W`$ with $`Z_0(W)>V^\theta`$ are counted. In fact insert

```math
V^{-J_1\theta} Z_0(W)^{J_1}
```

in the nonnegative fourth power on all multiples of $`k`$. Expanding, use

```math
m_0=\operatorname{lcm}(k,l_1,\ldots,l_{J_1}),
  \qquad l_i\le V^b.
```

We have $`m_0<X^{1/4}`$ by our choices.

Crucially the number of possible shifts in (2) has a bound independent of the new lcm. Multiply by $`\beta'\prod_i c_i`$ and use that $`\nu`$ has content $`g_v`$ in the dual lattice. Thus

```math
m_0\mid r_0 D g_v\prod_i c_i.
```

Since $`|r_0|\ll m_0\beta`$, there are at most $`O(\beta D g_v\prod_i c_i)\ll V^{7 b}`$ choices for $`r_0`$ at given fractions, using $`g_v\ll L\le H^{1/\sigma}`$ and $`D,\beta=L^{o(1)}`$. The four fractions have at most $`O(V^{8b})`$ choices, and the first three dual vectors determine the fourth, costing $`O((Z^d U)^3)`$. For each $`k`$ the sum

```math
\sum_{l_1,\ldots,l_{J_1}\le V^b}
  \frac1{\operatorname{lcm}(k,l_1,\ldots,l_{J_1})}
  \le \sum_{m\le V^{bJ_1}}\frac{\tau(m)^{J_1}}m
  =V^{o(1)}
```

uses the lcm of the $`l_i`$ alone on the right. Thus the moment summed over at most $`V^b`$ values of $`k`$ costs at most

```math
\ll_j V^{-J_1\theta+16b+o(1)}
  \left(\frac{\beta Z^{-j}}{U\delta Ht}\right)^4
  \frac A N (Z^d U)^3,
```

which proves the improved estimate. This use of the absolute count for the shifts retains the whole density factor $`1/m_0`$.

## 3. Summation

Put $`x_G=N^{-1}\#\{w:(v,w)=G\}`$ on the actual partner list for this anchor. At any $`W`$ with $`Z_0(W)\le V^\theta`$, there are at most $`V^{\theta+o(1)}`$ relevant pairs $`k,t`$, by grouping by $`l`$ and then factoring $`l`$. The coefficients $`b_l^+(w)`$ are at most $`V^{o(1)}`$ by the mask estimate. Hölder and (3), with $`\sum_{t\asymp T_0}t^{-4}\ll T_0^{-3}`$, therefore give the bound

```math
O_j\left(x_G^{3/4}V^{3\theta/4+o(1)} \beta
Z^{3d/4-j} T_0^{-3/4} H^{-\eta/4}
\delta^{-1/4}\right)
```

for the absolute sum over these partners, $`k,t`$, divided by $`N`$. For the other $`W`$ the same bound follows from §2 using at most $`V^{b+o(1)}`$ pairs $`k,t`$ and the gain $`V^{-10b}`$ in place of $`H^{-\eta}`$ in that moment.

Sum the dyadic $`Z,T_0`$ with $`j>d`$. All character pieces, $`D`$ values and choices of $`\beta`$ cost $`L^{o(1)}`$ at each anchor. At fixed $`\beta`$ there is at most one $`G`$ per $`\delta`$, so that $`\sum_G x_G^{3/4}\delta^{-1/4}\ll(1+\log L)^{1/4}`$. This uses (2) of the setup. The power gain in $`H\ge L^\sigma`$ is summable and gives the required vanishing estimate.
