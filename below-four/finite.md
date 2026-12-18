# Finite estimates with some overlap between rational intervals

[Main results and proof index](README.md)

Use the notation, energy, divisor assumptions and smooth multiplier tests of [Energy height, Finite](../energy-height/finite.md), called *Finite*. We write [Sparse](../sparse-paths/finite.md) for the version on a sparse family, and [Rational](../energy-exponent/rational.md) for the exponent argument used there. In particular $`0<\kappa<1`$, $`P^{\kappa/8}\le H\le P`$, $`H/P\le h\le H`$, $`1\le Q\le H`$, $`Y=Nh`$, $`M=H/Q`$, and $`\lesssim`$ allows losses $`P^{o(1)}=H^{o(1)}`$ for fixed $`\kappa`$. In this chapter

```math
N\ge P^{n},\qquad n=\frac72+\xi,\qquad
0<\epsilon<\min(10^{-4},\xi/100),\quad
0<\eta<\min(\kappa/2000,\epsilon/20)
```

with fixed $`\xi>0`$. At a reduced fraction use

```math
\theta=c/q+u/(NH^2),\qquad u'=hu/(QH),\qquad
U\asymp\max(1,|u'|).
```

Take $`U=1`$ on the bounded band and ordinary dyadic bands with fixed signs elsewhere. We require

```math
q\le H^2\max(1,h)P^\epsilon,\qquad
q |u|\le H^3P^\epsilon. \tag{1}
```

We use the measure $`\sum_{q,c}du`$ over the specified reduced numerators and offsets. We allow repetitions of a circle point on different arcs. The Jacobian for one arc is $`du=NH^2\,d\theta`$.

Write $`B`$ for the complete sum, $`Z`$ for its terms with $`q\mid v`$ on $`|u'|\le H^\eta`$ and zero otherwise, and $`R=B-Z`$. Write $`B_G`$ for the original sum restricted to $`g=(m,q)\asymp G`$ where $`m`$ is the multiplier and $`G\ge1`$. Let $`Z'`$ be a central factor with parameters $`h',Q'`$ as in Finite §6.

**Conclusions.** The bounds have a fixed power saving, with some $`\gamma>0`$.

1. On the bands with $`q^2 U\ll YP^{-4\epsilon}`$ the integral of $`|R|^3`$ is $`\ll\mu H^{-\gamma}`$.
2. On $`q\le P^{2+\epsilon}`$ the integral of $`|Z'||R|^2`$ is $`\ll\mu H^{-\gamma}`$, with no band restriction.
3. On one fixed band, take a family $`\mathcal Q`$ of denominators meeting (1) with

```math
q^2 U\gg YP^{-4\epsilon},\qquad
q U\ll h H^2 P^\epsilon \tag{2}
```

at each member. Assume along a sequence that $`\delta=H^{-p_B+o(1)}`$ with $`0\le p_B\le1`$, and either

```math
\sum_{q\in\mathcal Q}qU \lesssim h H^{1+p_B}/Q
  \quad\text{or}\quad
\sum_{q\in\mathcal Q} qU/G^2 \lesssim h H/Q. \tag{3}
```

Then the measure on which $`|B_G|\gtrsim\delta`$, multiplied by $`\delta^3`$, cannot be $`\gtrsim\mu`$. This applies also with any choice of the permitted divisors $`g\asymp G`$ for each $`q`$. It is important that the level is the one in (3). We do not replace it by a higher level after taking projections.

All implicit constants and powers may depend on the fixed parameters. We assume $`0<\xi<1/2`$ without loss by decreasing $`\xi`$. The integrals may include further restrictions on the angular samples. We prove the three conclusions in turn.

## 1. Low bands

In this case $`kr^2 U/Y\le q^2 U/Y\ll P^{-4\epsilon}`$ for every decomposition $`q=kdr`$. Thus $`W=YP^{-\epsilon}/(kU)\gg P^{3\epsilon}r^2`$ in Finite §2. Its argument applies in full, including the norm estimates, ordinary Fourier separation and character bound. The only purpose of the larger lower bound on $`N`$ there was to ensure these separation and smoothing inequalities. This proves the first conclusion.

## 2. The mixed square

Here $`q\le P^{2+\epsilon}`$ and (1) imply

```math
qU\ll q+H^2 hP^\epsilon/Q,\qquad
q^2 U\ll P^{4+2\epsilon} h. \tag{4}
```

Use $`q^2/h\le H^4 P^{2\epsilon+1}/H`$ when $`h<1`$. Keep the smoothing from Finite §2 with $`\Delta=P^{-\epsilon}/U`$. Since $`qU/(Nh)\ll P^{3+\epsilon}/N`$, the interval of length $`W=NT\Delta`$ with $`T=h/k`$ still satisfies $`W\gg r`$. The individual estimates on the first norm $`m`$ and normalized squared norm $`\mathcal P`$ therefore hold. In this paragraph $`m`$ denotes a norm as in Finite. However, for dyadic ranges of $`k,r,U`$ with $`r\asymp r_*`$, the simultaneous estimate now gives

```math
\sum_{k,r}\sup_d\mathcal P_{r,d}^*\lesssim\mu(1+X),
  \qquad X=\frac{k r_*^2 U P^\epsilon}{Nh},
```

using representative dyadic values on the right. This follows from the factor $`W+r_*^2`$ in Finite §3.

For $`X\le1`$ the mixed argument in Finite §6 applies directly. The small-offset constant projection is covered independently of $`X`$ as there. For $`X>1`$ suppose first $`U>1`$. For $`Z'`$ to be nonzero we require $`U\ll H^\eta Q'h/(Qh')`$. From $`q^2 U\gg Nh P^{-\epsilon}`$ we have

```math
|Z'|\lesssim \frac{h'}{Q' q}
  \lesssim \sqrt{\frac{P^\epsilon H^\eta h'}{N Q Q'}}
  \ll P^{-1.2}.
```

The same argument applies to the whole band where $`q^2 U\gg NhP^{-\epsilon}`$. We can use the global square bound on $`R`$ there, before projecting. Indeed the arcs in (1) with $`q\le P^{2+\epsilon}`$ are disjoint by rational spacing and $`2P^{3+2\epsilon}<N`$. The normalized square integral is $`\lesssim\mu H^{1+\eta}`$ by [Sparse §1](../sparse-paths/finite.md#1-the-low-denominators-and-the-mixed-square). Thus it suffices to discard these $`U>1`$ bands in advance.

For $`X>1`$ and $`U=1`$ we necessarily have $`r>1`$. Use the character estimate (6) of Finite. We may multiply that square bound by

```math
O\big(\min(1,H^\eta Q'h/(Qh'))\big).
```

Indeed the integration interval in $`u'`$ has at most this length up to a fixed constant. By one-dimensional Sobolev on a slightly enlarged bounded interval, the square at any one offset is bounded by a constant times the integral of the squares of the operator and its first derivative. The derivative inserts a factor $`x`$ in the smoothed input and $`2\pi i n/L`$ in the multiplier test. These preserve exact conductor and bounded support, with the normalized input norm bounded by a constant times the original one. Thus both integrals obey the same character bound, proving the short-interval gain.

The central weight is $`\lesssim\mu'_{kdr}/Q'`$ and $`\sum_d\mu'_{kdr}\lesssim h'/(k r_*)`$. As in Finite §6, the lifting and measure factor times $`T/L`$ is at most one up to subpowers. The cost including the simultaneous loss $`1+X\ll X`$ is therefore

```math
\lesssim \mu\frac{H^\eta Q'h}{Qh'}\,
  \frac{h'}{Q' k r_*} r_*^{3/8} X
  \ll\mu\frac{H^\eta P^\epsilon r_*^{11/8}}{N}
  \ll\mu P^{11/4+(19/8)\epsilon+\eta-n}.
```

This uses $`r_*\ll P^{2+\epsilon}`$ and saves a fixed power. This proves the second conclusion.

## 3. Projection on a sparse family

Assume failure of the third conclusion. Use [Sparse §5](../sparse-paths/finite.md#5-a-multiplier-restriction-on-high-denominators), expanding $`g=(m,q)`$ by inclusion-exclusion. Its terms have $`D\mid m`$, $`D=g e_0\mid q`$, $`QD\ll H`$. Take $`k=(v,q/D)`$ and $`q/D=kd_0 r`$ for multiplicative conductor $`r`$. Set $`d=Dd_0`$, so $`q=kdr`$.

On $`|u'|\le H^\eta`$ the central terms divisible by $`q/D`$ have total absolute contribution $`\lesssim h/(Qq)\lesssim P^{-1.2}`$ by (2). Indeed $`h/q\ll\sqrt{h U P^{4\epsilon}/N}`$ and $`U\ll H^\eta`$ here. The square integral of this total costs $`\lesssim H^{1+\eta}\mu`$ by Sparse §5, which sums the integrals per denominator whether or not they overlap. The remaining constant projection on the same offsets has the cubic bound $`\lesssim\mu H^{3\eta-\kappa/3}`$ by the calculation there. Thus the combined cubic cost of all terms just treated saves a fixed power. Removing the part where one of these terms accounts for a substantial fraction of the selected level still leaves a measure $`\gtrsim\mu \delta^{-3}`$ where one remaining projected term has absolute value $`\gtrsim\delta`$, by the subpower number of terms at each point.

Fix dyadic ranges of $`k,d,r`$ and write

```math
\lambda=\lim\log_H P,\qquad
j=\lim\log_H(Qd),\qquad T=h/k,\qquad
\alpha=1-p_B,\qquad
c_*=\frac{4-\lambda n+4\lambda\epsilon}{2}<\frac14
```

after passage to subsequences. We have $`1\le\lambda\le8/\kappa`$ and $`\alpha\ge0`$. At each $`k`$ take the distinct conductors $`\mathcal R`$ occurring in the ranges. We will have one of these alternatives.

* The original norm and separation bounds apply with no loss.
* The first inequality of (3) holds and the simultaneous projection bound may cost a factor $`H^{\omega+o(1)}`$, where

```math
\omega=c_*-\alpha-j\ge0. \tag{5}
```

In that case we will not assume any separation across conductors.

To see this, first suppose the second inequality of (3) holds and $`G\ge H^{3/4}`$. Then

```math
\frac{kr^2U}{Y}\ll\frac{(qU)^2}{G^2Y}
  \ll\frac{H^{7/2}P^{2\epsilon}}N
```

by (2), so Finite applies without loss. If instead $`G\le H^{3/4}`$, now use $`d\gg G`$ and the same inequality of (3) to obtain

```math
\sum_{r\in\mathcal R} r U
  \lesssim \frac{h H G}{kQ}\le T H^{7/4}.
```

Each conductor arises from at least one denominator with $`r=q/(kd)`$, and each such denominator gives at most a subpower number of conductors. The same calculation under the first inequality of (3) gives

```math
\sum_{r\in\mathcal R} rU
  \lesssim T H^{2-\alpha-j}.
```

Use the smooth kernel in [Sparse §3](../sparse-paths/finite.md#3-simultaneous-projection-bounds). With $`V=U P^{2\epsilon}`$ the smoothing length is still $`W=NT/(UP^\epsilon)\gg r`$, since $`r U\lesssim TH^2`$. The individual bounds in (4) of Finite remain valid in all cases. As in Sparse, call a reduced fraction $`b/r`$ exceptional if another one among the given moduli lies within $`4V/(NT)`$. Let $`A`$ be the sum of the indicators of the intervals of radius $`V/(NT)`$ at exceptional fractions. Then

```math
NT\int A(\theta)^2\,d\theta
  \ll \frac{V^2}{NT}\left(\sum_{r\in\mathcal R}r\right)^2
  \lesssim T H^{2(c_*-\beta_*)} \tag{6}
```

with $`\beta_*=1/4`$ or $`\alpha+j`$ respectively. Indeed the number of ordered close pairs for given $`r,r'`$ is $`O(rr' V/(NT))`$ by [the difference count](../sparse-paths/finite.md#2-few-overlapping-fractions). Each exceptional fraction belongs to a close pair, and each interval and every pairwise intersection have length at most $`2V/(NT)`$. This controls both diagonal and off-diagonal contributions.

If $`c_*<\beta_*`$, the first alternative follows. In fact the exceptional intervals have total scaled length bounded by (6), so both the norm argument and the removal of the exceptional samples in Sparse §§3–4 go through. Otherwise we are necessarily in (5). Use the Plancherel formula (5) in Sparse for a fixed additional restriction $`e'\mid w`$. The rapidly decaying tails and the nonexceptional fractions still cost $`\lesssim T\mu_{ke'}`$. For the exceptional intervals, the Fourier input $`\Phi_{k,e'}`$ there satisfies

```math
NT\int|\Phi_{k,e'}|^4\lesssim T\mu_{ke'}^3
```

by Parseval and its supremum bound.
Consequently the cost on those intervals is bounded by

```math
\ll NT\int A|\Phi_{k,e'}|^2
  \lesssim T H^\omega \mu_{ke'}^{3/2}
```

by Cauchy. As $`T\ge P^{-10}`$, the rapid tail bounds in Sparse are still sufficient. Divide by $`T`$ and use Möbius inversion for $`(w,d_0)=1`$, Cauchy and divisor counting as before. We have proved

```math
\sum_{k,r}\sup_{d,D} \mathcal P_{r,d_0}^*
  \lesssim H^\omega\mu \tag{7}
```

for the permitted choices. This is the second alternative.

## 4. The projected level

Use the level selection of [Rational §2](../energy-exponent/rational.md#2-level-selection-for-the-projected-cubic) on the remaining projected terms. For clarity, in this step its level $`1/F`$ is the original lower bound $`\delta`$ up to subpowers. Indeed for each angular sample the number of arithmetic choices is subpower, and the sum of the measures supplied by the selected components is at least $`\mu\delta^{-3}`$ up to subpowers. The lift and real conversion cost at most $`kd_*H/h`$ for any component, where $`d_*=Qd`$. Pigeonhole the dyadic parameters as there, including the physical statistics and reduced angular measures. All measures used are polynomially bounded, and the lower threshold $`\delta\gtrsim H^{-1}`$ allows the same fixed negative-power truncations. Additional choices such as $`D`$ have subpower multiplicity for each $`k,d,r`$ by divisibility, as in Sparse §5.

If the first alternative in §3 holds, the contradiction follows from the projected cubic estimate of Finite §4, with the sample removal just verified when needed. Indeed the lower threshold alone forces an unsaved cubic there. This covers the zero-exponent case of Rational as well. We now assume (5). Use the following exponents to base $`H`$, writing $`Z_0`$ for the selected number of triples, $`S`$ for the reduced angular measure of each, $`m`$ for the first norm, and $`a\mid d_0`$ for the chosen multiplier divisor:

```math
\log_H(Z_0,S,T,\mu,m,a,rU)\ \longrightarrow\
(z_0,\sigma,t,-y,-y-v,f,C).
```

As usual shrink the chosen measures to have equality in the first exponent relation. Set

```math
\begin{gathered}
w=\min(z_0,j),\qquad \xi_0=z_0-w,\qquad e=j-w,\qquad
l=1-w,\qquad p=p_B-w=l-\alpha,\\
\ell=l-e+f,\qquad u_0=\xi_0+e+y,\qquad
\Delta_0=\xi_0-y-2v.
\end{gathered}
```

Here $`y,v,e,f\ge0`$ since $`m\lesssim\mu_k\le\mu`$. Let $`\delta_1`$ be a common lower threshold for the corresponding operator, so $`\delta_1\gtrsim d_*\delta`$ and $`L=Ha/d_*=H^{\ell+o(1)}`$. Then

```math
\sigma=3p+t-l-u_0,\qquad \mathcal P\lesssim H^{-\xi_0-y+\omega},
  \qquad S\delta_1^2\gtrsim (T/L)H^{p+f-\xi_0-y}. \tag{8}
```

In (8) the first and third estimates are unchanged from (3) of Rational. For the middle one use (7) here and the $`O(d_*)`$ bound on the number of $`d`$ per $`k,r`$, or the individual bound when $`z_0\le j`$.

By (5),

```math
p=1-\alpha-w\ge1-c_*+\omega>3/4+\omega.
```

In particular $`p>3\omega`$. Also we may take $`r>1`$. For $`r=1`$ alone the simultaneous projection estimate holds with no loss by the individual bound and $`\sum_k\mu_k\lesssim\mu`$. The sample separation at fixed $`k`$ is immediate since the only fraction is zero and $`U/(NT)=o(1)`$ by (2). Thus the first alternative of §3 applies directly in that case. For $`r>1`$ strengthen (6) of Finite by replacing $`3/8`$ there by $`1/3`$. In the smooth Mellin argument of Finite §5 use [Petrow and Young, Theorem 1.1](https://arxiv.org/pdf/1908.10346#page=1),

```math
L(1/2+i\tau,\chi)\ll_\varepsilon
(r(1+|\tau|))^{1/6+\varepsilon},
```

for every primitive character modulo $`r`$ and every real $`\tau`$. The conductor projector leaves exactly such characters. For any small $`\varepsilon>0`$, the squared multiplier $`|M(v)|^2`$ in that proof is then at most a constant times $`L(rU)^{1/3+2\varepsilon}(1+v^2/U^2)`$. The same Plancherel bound using $`h_0,h'_0`$ applies, and $`\varepsilon`$ can be arbitrarily small. Squaring on the full reduced angular level gives

```math
p+f\le C/3+\omega. \tag{9}
```

The measure here is counting measure times Lebesgue measure in $`u'`$, as required for the character estimate.

## 5. Closing the loss with the number of denominators

In this case the **first** bound of (3) is available. Each denominator supplies only subpower many arithmetic indices by the divisor bound on $`q`$. Since $`q=kdr`$ and $`Z_0=H^{\xi_0+w+o(1)}`$, we have

```math
Z_0 k (Qd)r U\lesssim h H^{1+p_B}.
```

Passing to exponents and using $`p_B=1-\alpha`$ gives

```math
t-\xi_0\ge C-2+\alpha+j+w. \tag{10}
```

The measure $`S`$ need not be large for this argument. Use the full integral estimate (3) of [the two-sided estimates](../speed-energy/operators.md) on the projected operator. In the angular measure of (8) it gives

```math
S\delta_1^2\lesssim
  \frac{T}{L}\left(\mathcal P+
  m^{3/2}\mathcal P^{1/4}\sqrt{rU}\,T^{-3/4}\right).
```

The first term is insufficient by $`p+f>\omega`$. Substituting (8) in the second term yields

```math
p+f\le C/2-3t/4+3\Delta_0/4+\omega/4
  \le C/2-3(t-\xi_0)/4+\omega/4.
```

Comparing with (10) and using $`p=1-w-\alpha`$ gives

```math
C\le 2+\alpha+w-3j+\omega.
```

Together with (9) this requires

```math
1\le 4(\alpha+w+\omega)-3j
  =4c_*+4w-7j\le 4c_*<1,
```

because $`w\le j`$. This contradiction proves the last conclusion.
