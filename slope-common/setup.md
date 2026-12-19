# Restricting the witness lattice

[Main results and proof index](README.md)

## 1. Orienting the pairs

Use the [local cuts and notation](../slope-radial/local.md) with $`X=M/N`$, $`0<\epsilon<1/10`$, and $`\|B\|\ll X^{-2-\epsilon}`$. As in [the relaxed shape estimate](../slope-alias/shape.md), in local (2) use $`r\le X^2`$ and make this replacement in the moment argument and the large-prime tail. All the local conclusions of §§1–2 and §4 hold. The orientation and the upper bound for $`\beta`$ in local §3 will be replaced.

Thus the original data at the first label $`v`$ are

```math
\gamma=(v,b_0),\quad g_v=b_0/\gamma,\quad
C=v/\gamma,\quad U=C/N,\quad L=L_v.
```

At the second label use $`\gamma_w,g_w,C_w,U_w,L_w`$. In either orientation write

```math
\begin{aligned}
  G&=(v,w),& \quad A&=v/G,&\quad W&=w/G,\\
  \beta&=(C,C_w),& \delta&=g_w/(g_v,g_w),&\delta'&=g_v/(g_v,g_w).
\end{aligned}
```

In particular $`A=C\delta/\beta,\ W=C_w\delta'/\beta,\ G=\gamma\beta/\delta`$. Fix a small $`\lambda>0`$ as in [the final height range](beta-high.md), also requiring $`\lambda<1/(1000d)`$. By [the two projections](orbits.md) and [the cofactor bound §6](cofactors.md#6-localizing-before-orienting-the-pair) we may restrict the ordered label pairs to

```math
\max(\delta,\delta')\le X^\lambda,\qquad
\beta\le \min(L_v,L_w)^{o(1)}. \tag{1}
```

All such restrictions concern upper bounds for the original witness event. We need no conclusion about the pair mass without a witness.

For the list after local cuts put $`p_d=N^{-1}\#\{v:g_v=d\}`$, here using $`d`$ as a divisor index, and $`r_d=p_d/\varphi(d)`$. Except for $`o(N)`$ labels,

```math
r_{g_v}\ge L_v^{-3}.
```

Indeed among $`Y\le L_v<2Y`$ one has $`g_v\ll Y`$, and the offending indices contribute at most
$`NY^{-3}\sum_{d\ll Y}\varphi(d)\ll N/Y`$. Sum over dyadic $`Y`$, using $`L_v\to\infty`$ uniformly, then remove the exceptional labels by the elementary pair bound. Keep the weights as defined before this last removal.

* If $`\min(U_v,U_w)<X^{1/50}`$, choose $`L_v\ge L_w`$. We then have $`\delta\ll L`$ and $`U_v,U_w\ll X^{1/50+\lambda}`$ since $`U_w/U_v\asymp\delta/\delta'`$.
* Otherwise choose $`r_{g_v}\le r_{g_w}`$. This is the orientation of [the weighted least-common-multiple estimate](gamma-lcm.md#4-application-to-divisor-classes). Thus $`\varphi(g_w)\le L_v^3`$ and $`\delta\le g_w\le L_v^4`$ eventually. We have $`T_1\gg U^{1/d}\ge X^{1/(50d)}`$ in [dual coordinates](../slope-radial/local.md#4-dual-coordinates), so $`T_1\gg\delta`$ by (1).

In either case, breaking ties arbitrarily, we have

```math
\delta\ll L^4,\qquad \delta\ll T_1. \tag{2}
```

Using this chosen orientation costs a factor at most two in the original upper bound.

## 2. One sublattice and a signed test

Fix a large cutoff $`Y`$ as in [the cofactor bound §5](cofactors.md#5-one-divisor-per-pair), write $`J_0=1`$ if $`\beta\le Y`$ and $`J_0=D_\beta`$ otherwise. We have

```math
J_0\mid\beta,\qquad
\sum_{\beta\ge1}\frac{\tau(\beta)^A}{\beta J_0}<\infty
  \quad\text{for each fixed }A.
```

It suffices, with an arbitrarily small omitted cost fixed before the arithmetic estimates, to consider the witness in the sublattice

```math
B\{j\in\mathbb Z^d:J_0\mid b'j\},\qquad b'=b/b_0.
```

Use this restriction with the original compact window at time $`t`$, then enlarge to [the anchor region](../slope-palm/anchor.md#1-the-centered-lattice)

```math
|qN(vt-m)|\le1,\qquad
1\le |m w-v n|=G|i|\le C_1 X/q,\qquad i=mW-nA.
```

Thus at both labels the errors are bounded by a fixed constant in the scaled convention, and the passage to the first center $`m/v`$ is a bounded shear. We use at this center the [signed count](../slope-radial/lifts.md#1-the-signed-count) with the additional restriction $`J_0\mid b'j`$. Its horizontal test is

```math
F(x)=\phi(x)-\tfrac12(\phi(x+Te)+\phi(x-Te)),
```

with $`e`$ perpendicular to the first $`d-1`$ dual vectors at $`v`$ and $`T`$ fixed and large. We use the same nonnegative central bumps $`\phi,\psi`$ and the same direction at all partners of this anchor.

Poisson summation on each restricted lattice still gives the lower bound $`-\phi(0)\psi(0)`$ on the signed count, since the Fourier transform of the test is nonnegative. The negative translates are contained in precisely the same annuli as for the original lattice, so the [single-line translation bound](../slope-palm/anchor.md#3-concentration-on-a-single-line) applies without any extra factor for the number of possible sublattices. This is where having just one $`J_0`$ for each label pair is useful.

On this horizontal lattice the gcd of the speed row is $`J_0 b_0`$ by primitivity of $`b'`$. The common parts of the two speeds with this row gcd are $`J_0\gamma,J_0\gamma_w`$. Thus the new quantities, indicated by primes, are

```math
C'=C/J_0,\qquad U'=U/J_0,\qquad
C'_w=C_w/J_0,\qquad \beta'=\beta/J_0.
```

The values $`g_v,g_w,G,A,W,\delta,\delta'`$ have not changed. Nor does the horizontal kernel lattice $`\Lambda_v`$ change, since it already required $`C\mid b'j`$. The index of a dual vector is now $`\eta_\xi\bmod C'`$, by restriction of the old character to multiples of $`J_0`$. The index map is onto and the kernel is dual to the restricted horizontal lattice. In particular every nonzero member of this kernel has length $`\gg X^{2+\epsilon}/J_0`$, since its $`J_0`$ multiple is in $`B^{-\top}\mathbb Z^d`$. The vector $`\nu=a^\top/v`$ has index one as before. Its content in $`\Lambda_v^*`$ is exactly $`g_v`$, since $`b'j`$ takes precisely the values in $`C\mathbb Z`$ on $`\Lambda_v`$.

## 3. Numerator and ratio parameters

Write $`D=(m,C')`$, $`D_{\mathrm{old}}=(m,C)`$, $`R=C'/D`$ and $`r=(m/D)^{-1}\bmod R`$. Prescribe $`D_{\mathrm{old}}\le L^{o(1)}`$ as in [the local cuts](../slope-radial/local.md#2-divisors-near-this-length), with vanishing omitted mass. This implies $`D\le L^{o(1)}`$. The signed count at the center has expansion

```math
\frac{D}{U}\sum_{1\le |u|\le A_0 U'/(D q)} \psi(qD u/U')
\sum_{\substack{\xi\in\Lambda_v^*\\D\mid\eta_\xi}}
\widehat F(\xi)\ e\!\left(u r\,(\eta_\xi/D)/R\right),
  \qquad e(\theta)=\exp(2\pi i\theta), \tag{3}
```

where $`A_0`$ bounds the support radius of $`\psi`$. In fact each $`u`$ requires

```math
(b/\gamma)j\,/J_0\equiv u r\bmod R.
```

Its coset lattice has covolume $`U/D`$ as an index $`D`$ enlargement of $`\Lambda_v`$. The $`u=0`$ part has only the origin in the fixed supports, and this point is omitted. Indeed a horizontal vector in that coset lies in the original congruence kernel with modulus $`C/D`$, of growing shortest length by the local argument. Formula (3) follows by Poisson summation and can be truncated at $`|\xi|\le X^\rho`$ for any fixed $`\rho>0`$ at a cost $`O(X^{-A})`$ for any fixed $`A`$, by smoothness and the original basis bounds.

Use the dyadic parameter $`H`$ with

```math
s=\beta'i/D,\quad \frac{u}{s}=\frac{a_1}{c},\quad
(a_1,c)=1,\quad c>0,\quad
H\le\max(|a_1|,c/\delta)<2H.
```

Here $`s`$ is an integer by the lift parametrization and $`H\ll U'/(Dq)`$. At an actual lattice point this ratio is unchanged from the original horizontal lattice, since

```math
u_{\mathrm{old}}=\frac{J_0 D}{D_{\mathrm{old}}}u,\qquad
s_{\mathrm{old}}=\frac{J_0 D}{D_{\mathrm{old}}}s. \tag{4}
```

For $`u_{\mathrm{old}}`$ this follows by comparing the vertical coordinates in (3). The factor is integral since $`D_{\mathrm{old}}/D`$ divides $`J_0`$.

## 4. Masks

At the two labels use [the prescribed valuations](layers.md) for all primes up to $`P`$ and all primes of the original $`\beta`$, with the indicated caps. These are imposed by deletion **before** using the signed test. The $`D_{\mathrm{old}}`$ bound is known from $`D`$ and the prescribed valuations, since the only difference can occur at a prime dividing $`J_0`$. The remaining conditions defining $`D`$ are fixed over the lift digits at the other primes. Apply [the auxiliary mask comparison](../slope-radial/phases.md#1-auxiliary-mask) and [the truncated second mask](beta-mask.md) at the original label parameters. The new structural count depends on no additional digits, so the domination after averaging is valid. The lower bound on the full signed count controls the total excess before any splitting by $`H`$.

At each anchor the normalization, apart from a factor two, is $`N^{-1}`$ times the sum over partners of the signed expression (3) weighted by the auxiliary mask, summed over the allowed nonzero $`i`$, averaged over the $`G`$ lifts, and multiplied by $`q\beta/(U\delta)`$. We then sum over the anchors and divide by $`N`$. In fact the time interval has length $`2/(qNv)`$ per pair of numerators, so the normalized factor before the sum over lifts is $`qN/v`$. After multiplying by $`G`$ this is $`q\beta/(U\delta)`$.

We will use the resulting upper comparison with $`\lambda`$ fixed in (1), a fixed Fourier cutoff exponent $`0<\rho`$ sufficiently small in terms of $`d,\epsilon`$, and

```math
0<\mu<\lambda/20,\qquad \sigma=\mu/100.
```

At bounded heights work in physical space on each full $`u`$ slice, with the mask comparison made before taking Fourier expansions. At larger heights (3) permits the coefficient estimates of [the common part calculation](layers.md) with $`C',\beta'`$ there in place of $`C,\beta`$. The distinction between $`U`$ in the prefactor and $`U'`$ in the height is retained throughout.
