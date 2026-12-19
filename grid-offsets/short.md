# A smaller speed in one position

## 1. Two angular scales

Use the [one-grid tensor proposition](../one-grid/tensor.md#1-statement) including [its variants](../one-grid/tensor.md#5-stable-changes-in-the-gcd-cutoffs), with the following sizes.

```math
D_0=H^{\omega+o(1)},\quad 0<\omega\le1,\qquad
M=N/D_0,\quad x\asymp_* M H,\qquad y\asymp_* N H.
```

Take $`M`$ integral by rounding and adjust $`D_0`$ accordingly. As there $`N=H^{\nu+o(1)}`$ with $`\nu>14/5`$. We keep the second condition of (1) of that statement. Its first condition, on residues, holds automatically with a sufficiently small fixed exponent, since each residue contains at most $`\lesssim M`$ labels of the first list. The conclusion of that proposition still holds.

The only proof requiring a change is [the projected estimate](../one-grid/projected.md#1-proposition) used in the residual contribution. Indeed the scalar argument uses the grid position only, the nonconstant estimate at the scalar arcs allows all the smaller sizes, and the continuum tail uses the full size of the grid position. For the projected estimate we require the same change of sizes as in this section. We use the stronger hypothesis that the rational alternative of (4) there has $`q\lesssim H`$ and $`|u|\lesssim1`$ separately in the fine variable. This suffices because the central scalar cutoff in §2 of the tensor proof has $`|u|\le W=H^{o(1)}`$ and a contribution of magnitude $`\gtrsim1`$ requires $`q\lesssim H`$ by (4) there. It will be useful to call a cell of length comparable to $`1/(M H)`$ a coarse cell and the old scale $`1/(N H)`$ the fine scale.

Suppose the conclusion (5) of that projected estimate fails, so

```math
N H\int_T A^2\gtrsim H^3.
```

Here $`T`$ is the test set of that estimate and $`A(t)^2`$ is the sum over selected lifts on which the first output is at most a subpower times the second. Retain the original normalizations by $`N`$ in the exponential sums, including that on the smaller list. Throughout this chapter $`\lesssim`$ absorbs factors $`H^{o(1)}`$.

## 2. Sampling and multiples

Use [Projected sampling §2](../one-grid/projected.md#2-sampling) with coarse cells, since the first list now has frequencies in $`t`$ bounded by $`\lesssim M H`$. Its integral bounds by Parseval are unchanged. Hence (6) there becomes

```math
\sum_{\mathrm{cells}}\sup A^2\lesssim H^3/D_0.
```

The normalized integral lower bound with $`M H`$ in place of $`N H`$ is of the same order. The same selection gives separated coarse cells with retained relative measures $`\gtrsim1`$, one representative in each and

```math
K\lesssim H^2/D_0,\qquad A\asymp_* A_0,\qquad
K A_0^2\asymp_* H^3/D_0. \tag{1}
```

Indeed $`M H|T|\lesssim H^2/D_0`$. We may assume the scalar test $`|V(t)|\gtrsim1`$ throughout the retained portions. The other alternative of (4) there uses fine arcs of length $`\lesssim1/(NH)`$ at reduced denominators $`\lesssim H`$. Each coarse cell meets at most one such fraction's arc by spacing since $`H^2/(M H)`$ vanishes by a fixed power. Thus that alternative uses only a negligible fraction of each cell.

For $`B(s)`$ of that proof take bins of length $`1/M`$. Sobolev sampling and direct residue counting give

```math
\sum_{\mathrm{bins}}\sup B^2\lesssim H/D_0,\qquad
  \sup B^2\lesssim H/D_0.
```

In the notation of (9) there, the selection of $`L`$ active multipliers and $`J`$ bins now gives

```math
L\gtrsim\sqrt{D_0},\qquad J\lesssim K L^2/H^2.
```

The first follows from $`A_0\gtrsim\sqrt H`$, and in the second the two factors $`1/D_0`$ cancel. Thus $`L`$ grows at least as a fixed positive power.

Take the rational counts $`n_q(U)`$ at the coarse scale, with

```math
t=a/q+u/(M H),\qquad |u|\le U,\qquad q\asymp Q,\qquad
P=Q U\lesssim H^2,\quad U\ge1.
```

As in [Rows §§2–3](../one-grid/rows.md#2-counting-alternatives), a bound of the form

```math
\sum_{q\asymp Q} n_q(U)^2\ll P^2 H^{-c} \tag{2}
```

for some $`c>0`$ and throughout these ranges is impossible, allowing deletion of $`o(K)`$ points. We check this step since $`M`$ can be smaller than $`H^2`$.

In the lattice of triples $`(m,m',a)`$ there, using thickness $`1/M`$, rank three may now occur. At such a pair of points the count $`g`$ of lattice points satisfies $`g\lesssim H^2/M`$. Indeed under the linear map of that proof the lattice has covolume $`M/H^2`$ and the three independent points have subpower length. Use translates of their parallelepiped in each coset of the generated lattice to count the points in the subpower ball. Thus

```math
\sum_{\mathrm{rank}\ 3}g^2\lesssim K^2 H^4/M^2
  \lesssim H^8/N^2,
```

saving a fixed power on $`H^4`$. In rank two the projection and minor argument there applies unchanged, since $`H/M`$ saves a fixed power. By (2) it bounds the rank-two contribution by $`\lesssim H^{4-c}`$. The proportional cases in §3 there only require $`H/M=o(1)`$ with a power gap. Its Cauchy argument now gives $`K\asymp_*H^2`$, contradicting (1) without needing the further direction argument.

## 3. Character estimates

Use [Blocks](../one-grid/blocks.md) with the coarse scale $`M`$ for $`X`$, leaving the $`1/N`$ normalization of its label weights. The following changes result.

* In (2) there the input bound for $`X`$ is

```math
\lesssim (H/D_0)\left(1+\frac{R^2 U}{h_0 M}\right).
```

Indeed $`M b\int|F_X|^2\lesssim H/D_0`$ and the real windows have length $`\lesssim U/(M b)`$. At one denominator the bound is $`\lesssim (H/D_0)(1+rU/M)`$ when the reduced modulus is $`(B/s)r`$. Here $`r U`$ can exceed $`M`$, so we use the displayed bound for a family whenever needed.
* The input estimates of §5 there use $`x/(M b)\asymp_*1`$ and have the same bounds with this normalization. In §6 there $`\mu_\ell=N^{-1}\#\{x:\ell\mid x\}`$ satisfies $`\sum\mu_\ell\lesssim1`$ and $`\ell\mu_\ell\lesssim H/D_0`$. The multiplier bounds are unchanged.

For $`Y`$ and $`V`$ use the original fine scale. On any assigned band of coarse offsets $`U`$ the fine offsets have size up to subpower factors

```math
U_*=D_0 U.
```

For detail, on actual dyadic bands with $`U`$ large the offset is comparable throughout each portion, enlarging the band by a bounded amount. At bounded $`U`$ omit $`|u|`$ less than a sufficiently small reciprocal subpower so that each assigned cell retains most of its measure. Use the logarithmically many actual offset bands remaining there. This is valid for each assignment, even when the same representatives are counted separately at different denominators. Thus the fine offset can always be taken to grow at least as a fixed positive power. Write $`P_*=D_0 P`$.

In the fine estimates $`P_*`$ may reach $`H^{3+o(1)}`$. The input formulas and character estimates there work at these polynomial sizes. For the additive estimates keep the full spacing term in (2) there, and at any one modulus $`A`$ use $`\lesssim b_0(1+A U_* /(b_0 N))`$, by the same overlap argument. In the fine multiplier estimates we will need the additional bound

```math
|\lambda|^2\lesssim f U_* \tag{3}
```

for a character of conductor $`f`$, apart from the negligible low real frequencies of the principal character.

Here is a proof in the notation of [Blocks §3](../one-grid/blocks.md#3-characters-and-the-real-frequency). Make the same gcd and divisor reductions, obtaining the primitive character at a shortened length $`L'`$. Put $`T_*=1+|\tau|`$ for its Mellin frequency and complete the sum modulo $`f`$ as in (5) there. The Fourier transform of the smooth test times $`t^{-1/2+i\tau}`$ is $`\lesssim T_*^{-1/2}`$ uniformly, and negligible to any fixed power outside $`|s|\lesssim T_*`$. For the first bound with $`|\tau|\ge1`$ the phase $`\tau\log t-2\pi s t`$ has second derivative of constant sign and magnitude $`\gtrsim T_*`$. Split at absolute first derivative $`\sqrt{T_*}`$ as in Blocks §5. For the second bound integrate by parts using dominance of the linear term and diagonal choice of the subpower cutoff. The tails are also negligible in the summed estimate by retaining two extra powers of decay. The nonzero dual frequencies thus cost at most

```math
\lesssim \frac{L'}{\sqrt f}
  \frac{f T_*}{L'} T_*^{-1/2}
  =\sqrt{f T_*}.
```

The zero dual frequency vanishes for $`f>1`$ and is negligible beyond the excluded principal range at $`f=1`$. This proves (3) through the fine cutoff.

## 4. The band counts

The first estimate of [Rational sampling §1](../one-grid/rational.md#1-two-estimates) now gives at each $`q`$

```math
n_q(U)\lesssim
  \frac H{D_0}P_*^{3/8}(1+P_*/N). \tag{4}
```

Use actual dyadic offset bands first. Indeed on the scalar list at the fine scale the hybrid multiplier bound and the one-modulus estimate of §3 cost $`\lesssim H P_*^{3/8}(1+P_*/N)`$ per $`q`$, after summing over the multiplier divisors of $`q`$. Each retained portion has fine measure $`\gtrsim D_0`$ and the scalar value is $`\gtrsim1`$ throughout. Summing the smaller bands gives (4).

We next prove that $`\lesssim K^2/P^2`$ denominators on a band cannot account for $`\gtrsim K`$ representatives. This is the second estimate in that chapter. We give the proof in §§5–7 below. With it the deletion argument of [Projected sampling §3](../one-grid/projected.md#3-the-two-inputs) gives (2) for $`P^2<M H`$, after removing $`o(K)`$ representatives. Indeed the total occupancy is then $`O(K)`$ by separation, and the same choice of the largest occupancies as there applies.

When $`P^2\ge M H`$, the total occupancy is $`\lesssim K P^2/(M H)`$. By (4) the squared occupancy sum divided by $`P^2`$ is therefore

```math
\lesssim K P_*^{3/8}(1+P_*/N)/N.
```

Its upper exponent in $`H`$ is at most

```math
2-\omega+\tfrac38(2+\omega)-\nu+
  \max(0,2+\omega-\nu)<0
```

since $`0<\omega\le1,\ \nu>14/5`$. This proves (2) also there. Thus the second estimate suffices.

## 5. Principal terms in the second estimate

Suppose an assignment in violation of the second estimate is given. Use one denominator per assigned cell, and the notation of [Rational sampling §2](../one-grid/rational.md#2-a-principal-obstruction). In particular $`B`$ is one fixed lift class on which both original $`X`$ and $`Y`$ norms are $`\gtrsim A_0`$ on a set of total coarse measure $`\gtrsim K`$. This follows by disjointness of the classes and the restriction on the lifts in Projected sampling. That argument only needs the lower bounds on this retained set, after selecting one common class.

Consider the case in which the $`X`$ principal contribution at $`U\lesssim1`$ also has norm $`\gtrsim A_0`$ on such a portion, for some selected multiplier divisor $`d`$ per point. As there each $`q`$ admits at most $`\lesssim Q`$ coarse measure. Selecting the largest divisor term $`\ell\mu_\ell`$ in the principal bound and counting $`q`$ with $`\ell\mid Bq`$ gives

```math
H^3/D_0\lesssim H^2\sum_\ell\ell\mu_\ell^2\,\frac{(\ell,B)}B
  \lesssim H^3/D_0.
```

Hence $`B\lesssim1`$ by $`(x,b)\lesssim1`$, and we may restrict to $`\ell\mu_\ell\asymp_*H/D_0`$. The absence of a near-linear grid as in §1 forces $`\ell>(H/D_0)N^{\epsilon/2}`$, using the same argument as for (2) of Rational sampling with $`x\lesssim NH/D_0`$.

There are at most $`\lesssim D_0 Q/H`$ denominators so selected and the principal norm at each point is $`\lesssim H^2/(D_0 Q)`$. Thus

```math
K\asymp_* D_0 Q^2/H,\qquad D_0 Q\lesssim H^{3/2}.
```

In particular there are $`\gtrsim D_0 Q/H`$ denominators each with $`\gtrsim Q`$ coarse measure.

For $`Y`$ at one of these denominators, apply (3) at the fine scale $`U_*\asymp_*D_0`$. The squared norm in fine measure summed over all reduced numerators and the given class of lifts is at most

```math
\lesssim d_Y A_Y U_* E_{A_Y}
  \lesssim Q D_0 H,
  \qquad A_Y=Bq/d_Y,
```

where $`d_Y`$ is a multiplier divisor. The energy bound uses $`Q D_0\lesssim H^{3/2}`$, and there are subpower many divisors and actual offset bands. This costs $`\lesssim Q H`$ in coarse measure. Since the $`Y`$ norm is $`\gtrsim A_0`$ on the retained lift class,

```math
H^3/D_0\lesssim (D_0 Q/H)Q H.
```

Consequently $`D_0 Q\asymp_* H^{3/2}`$.

The scalar sum on this same family is large, so as in the final part of Rational sampling §2, for each denominator we can choose a multiplier divisor $`d_Z`$ with $`r_Z=q/d_Z`$ satisfying

```math
D_0 Q\lesssim d_Z\min(r_Z D_0,(H/d_Z)^2) E_{r_Z}.
```

Indeed the available fine measure is $`\gtrsim D_0 Q`$. Thus $`E_{r_Z}\gtrsim1`$ and $`D_0 r_Z\gtrsim(D_0 Q/H)^2\asymp_*H`$, using also $`E_{r_Z}\lesssim1`$. Take a common dyadic size $`R`$ for $`D_0 r_Z`$ retaining $`\gtrsim D_0 Q/H`$ denominators. At most $`\lesssim1+R^2/N`$ distinct $`r_Z`$ occur by additive sampling. Each accounts for at most $`\lesssim D_0 Q/R`$ denominators. Hence $`R/H\lesssim1+R^2/N`$, which forces $`R\asymp_*H`$ and subpower many such $`r_Z`$.

Here and in §7 one may use a common smooth envelope for the input energies over the dyadic ranges comparable up to subpowers, and select the sign of the real offset. The number of ranges is logarithmic. No translation of the fine offset is needed.

Fix $`r_Z`$ on a subpower fraction of these denominators. Counting the multiples of both $`\ell`$ and $`r_Z`$ in $`Bq`$ gives

```math
\frac{D_0Q}{H}
  \lesssim\sum_\ell\frac Q\ell\,\frac{(\ell,r_Z)}{r_Z}
  \lesssim\frac{D_0 Q}H\sum_\ell\mu_\ell
  \frac{(\ell,r_Z)}{r_Z}.
```

Thus $`\gtrsim N`$ labels are divisible by a common divisor of size $`\asymp_*H/D_0`$ by the divisor bound, exactly as there. Their quotients are $`\lesssim N`$, a contradiction. This excludes the principal obstruction.

## 6. Nonprincipal terms and the denominator count

Write

```math
K\asymp_*H^k,\qquad P\asymp_*H^p,\qquad
k_*=k+\omega,\quad p_*=p+\omega.
```

In [Rational sampling §3](../one-grid/rational.md#3-a-reduction-to-smaller-character-multipliers) take the same multiplier divisor exponent $`\beta`$, $`l=1-\beta`$. The case $`\beta=1`$ is excluded by the residue bound of §2 here. The exceptional character-frequency norm (4) there applies unchanged with $`p`$, since the character input coefficient bound is unchanged and $`x/(M b)\asymp_*1`$. This permits initially discarding the same exceptional set for a sufficiently small fixed $`\gamma>0`$. The norm to contradict is $`A_0\asymp_*H^{1/2+(2-k_*)/2}`$.

The direct bound (5) there becomes

```math
\lesssim H^{2\beta}\frac{H}{D_0}
\min\big(H^{2l-\gamma},H^{l+3(l+p)/8}\big)
\big(1+H^{2(p-\beta)-\nu+\omega}\big)
```

by additive sampling in §3 here. Comparing with $`H^3/D_0`$ gives

```math
2(p-\beta)>\nu-\omega,\qquad
19p-11\beta\ge5+8\nu-8\omega.
```

Use now [the dual calculation in Rational sampling §4](../one-grid/rational.md#4-a-bound-using-the-number-of-denominators) at scale $`M`$. The test functions have squared norm $`\lesssim1`$ and bound $`\lesssim1/\sqrt K`$ in the fiber norm. Their pairing is $`\gtrsim H^{3/2}/\sqrt{D_0}`$. On completion of $`x`$ to a smooth interval of size $`M b`$, the Cauchy factor in the squared bound is $`M b/N=b/D_0`$ because the normalization of the label sum is still $`1/N`$. Thus the required lower bound on the completed squared norm is still $`\gtrsim H^2`$. Its equal-fraction contribution stays $`\lesssim H^{2-\gamma}`$. Its other contribution is

```math
\lesssim
H^{2+2j\gamma+3k-2p-\nu+\omega}
```

using the assigned denominator count. The calculation of distinct lifted fractions still has $`U\ll M`$ with a fixed power saving. Indeed the assignment to $`\lesssim K^2/P^2`$ denominators requires $`P\lesssim K`$, hence

```math
U/M\lesssim K D_0/N\lesssim H^2/N.
```

Thus every use of the shifted real norm and scalar spacing is valid here. Letting $`\gamma`$ be arbitrarily small gives $`3k\ge2p+\nu-\omega`$.

In terms of the fine exponents this implies

```math
19p_*-11\beta\ge5+8\nu+11\omega,\qquad
3k_*\ge2p_*+\nu,\qquad k_*\le2. \tag{5}
```

These include all the inequalities of (6), (7) there needed for the exponent calculation at $`p_*,k_*`$.

## 7. Final comparison

Use [Rational sampling §§5–6](../one-grid/rational.md#5-concentration-of-scalar-energy) with the scalar list at the fine scale. The fine measure of the samples is now $`\gtrsim H^{k_*}`$ and the denominator times offset product is $`\asymp_*H^{p_*}`$. Thus the scalar hybrid bound gives

```math
k_*\le 1+\beta_Z+\tfrac38(p_*-\beta_Z)
  +\max(0,2(p_*-\beta_Z)-\nu)
```

with $`\beta_Z`$ the scalar multiplier divisor exponent. By (5) the same argument gives $`2(p_*-\beta_Z)<\nu`$ and $`p_*+\beta_Z\ge2`$. Hence the fourth moment and energy calculation of §5 there applies without change. It supplies scalar denominator families with $`r_Z=q/d_Z`$, $`d_Z\asymp_* H^{\beta_Z}`$, and number at most $`\lesssim H^\sigma`$ for some

```math
0\le\sigma\le 2-k_*.
```

The retained fine measure is $`\gtrsim H^{k_*}`$, hence the retained coarse measure is $`\gtrsim K`$.

Back on $`X`$, take $`j=\lceil1+p_*/l\rceil`$, $`j_1=2`$ in the exceptional estimate. The moment hypotheses are implied by the corresponding ones at $`p_*`$ since $`p\le p_*`$. By the strict inequalities (13) in §6 there, valid by (5), we may increase $`\gamma`$ to a fixed number strictly above $`\sigma`$ with the exceptional norm still negligible compared with $`A_0`$. At each fixed $`r_Z`$ the additive spacing factor in §3 on the restricted family has overlap term at most

```math
\lesssim H^{p+\beta_Z-\beta-\nu+\omega}
  =H^{p_*+\beta_Z-\beta-\nu}
```

by the same common-factor argument as in §6 there. This saves a fixed power. The resulting squared norm is therefore $`\lesssim H^{3-\gamma}/D_0`$ per scalar family. Summing gives a contradiction since $`\gamma>\sigma`$. This completes the second estimate and the proof of §1.
