# The new rational assignment estimate

## 1. Statement and scales

Use $`N=H^{\nu+o(1)}`$ with fixed $`\nu>5/2`$, replacing $`\nu>14/5`$ in the arguments cited below. Use the [loss convention](incidences.md#1-a-pair-count). We prove the second estimate of [Rational sampling](../one-grid/rational.md#1-two-estimates) with this change, including the following two variants.

* In [Two translated lists §4](../grid-offsets/translated.md#4-the-rational-estimates-after-pairing) we use the same change in $`\nu`$.
* In [the smaller-speed variant](../grid-offsets/short.md#4-the-band-counts) we also use that change. The first list has scale $`M H`$, with $`M=N/D_0,\ D_0=H^{\omega+o(1)}`$, $`0<\omega\le1`$, while the second list has scale $`N H`$.

Assume to the contrary there is an assignment as in the second estimate. Before the smaller-speed change we take $`D_0=1`$, $`M=N`$ and $`\omega=0`$. Thus we have $`K\lesssim H^2/D_0`$ representative points, of which $`\gtrsim K`$ have been assigned reduced fractions with denominators $`q\asymp Q`$ and real offsets

```math
t=\frac aq+\frac{u}{M H},\qquad
|u|\asymp U,\qquad P=Q U\lesssim H^2,\qquad U\ge1,
```

allowing bounded offsets for $`U=1`$. There are at most $`\lesssim K^2/P^2`$ assigned denominators. Each representative has a retained portion of measure $`\gtrsim1`$ in the $`du`$ normalization and these portions are disjoint, with bounded enlargement of the offsets. We use one assignment per representative.

Use the following exponents in the **fine** normalization, passing to subsequences.

```math
\begin{aligned}
  U_f &= D_0 U,  & P_f&=D_0 P\asymp_* H^p,\qquad
  &K_f&=D_0 K\asymp_*H^k,\\
  P &\asymp_* H^{p-\omega},&& K\asymp_*H^{k-\omega},
  & 0&\le p\le k\le 2.
\end{aligned} \tag{1}
```

In particular $`P\lesssim K`$ because there is at least one denominator. With smaller speeds use the dyadic fine sizes of the offsets as in [the two-scale proof §3](../grid-offsets/short.md#3-character-estimates). One may omit a sufficiently small reciprocal-subpower neighborhood of zero in each bounded coarse-offset band, before selecting scales, leaving fine offsets of size $`\asymp_*U_f`$. Indeed each retained portion has coarse measure $`\gtrsim1`$, and the choice may be made for each assignment. Otherwise use the same offset convention as Rational sampling. The lower bound $`|V|\gtrsim1`$ on the scalar test on the retained portions is available if $`p>1`$, by the hypothesis of the second estimate or by the stronger condition in the smaller-speed case.

## 2. The first reductions

We record explicitly the consequences from the previous proof and the exponent requirements for them. The first position is denoted $`X`$, the second $`Y`$, and the scalar position $`Z`$. In the arithmetic notation of [Blocks §§1–2](../one-grid/blocks.md#1-arithmetic-of-the-lifts) the lifts have class $`B\mid b`$ in $`X,Y`$, and $`B=1`$ in $`Z`$. For multipliers of gcd $`d`$ with $`Bq`$ the reduced modulus is

```math
A=(B/s)r,\qquad r=q/\delta,\qquad
\delta=(q,d),\quad s=d/\delta\lesssim1.
```

As in [Rational sampling §2](../one-grid/rational.md#2-a-principal-obstruction), select one $`B`$ with both original lift norms $`\gtrsim A_0`$ on total coarse measure $`\gtrsim K`$, where

```math
A_0^2\asymp_* H^3/K_f.
```

In the translated case use the deletion of whole multiplier gcd classes of [Two translated lists §4](../grid-offsets/translated.md#4-the-rational-estimates-after-pairing) before the selection of $`B`$. It excludes gcds in $`X`$ of size $`\asymp_*H`$. All these steps use only the given lift norm and pairing conditions.

The principal obstruction in $`X`$ at $`U\lesssim1`$ is impossible. Indeed the proof in Rational sampling §2, or in [the two-scale proof §5](../grid-offsets/short.md#5-principal-terms-in-the-second-estimate), uses the following steps.

1. The matching lower and upper bounds on the principal contribution force $`B\lesssim1`$, selected label divisors $`\ell>(H/D_0)N^{\epsilon/2}`$ and $`D_0 Q\lesssim H^{3/2}`$. There are $`\gtrsim D_0 Q/H`$ denominators each with coarse measure $`\gtrsim Q`$.
2. The second position forces $`D_0 Q\asymp_*H^{3/2}`$. The one-modulus estimate there needs only $`D_0 Q\ll N`$ with a fixed power gap.
3. The scalar lower bound at this size forces a family of reduced denominators $`r_Z`$ with $`R_Z\asymp_*D_0 r_Z`$ satisfying

```math
H\lesssim R_Z\lesssim H^{3/2},\qquad
R_Z/H\lesssim1+R_Z^2/N.
```

Since $`\nu>5/2`$ we still have $`H R_Z/N`$ smaller than one by a fixed power. Thus $`R_Z\asymp_*H`$, and one fixed $`r_Z`$ can be used on a subpower fraction of the denominators.

The final common-divisor argument there gives the forbidden near-linear grid. No other step of that principal estimate uses $`\nu>14/5`$.

We can now use the selection (3) of [Rational sampling §3](../one-grid/rational.md#3-a-reduction-to-smaller-character-multipliers). We have a selected $`X`$ output with lift norm $`\gtrsim A_0`$ on total coarse measure $`\gtrsim K`$, one $`d`$ per point. We fix $`s`$ and the dyadic size

```math
d\asymp_* H^\beta,\quad 0\le\beta<1,\qquad
L=H/d,\quad l=1-\beta.
```

The exclusion of $`\beta=1`$ uses the same residue bound (or the earlier deletion in the translated case). As there we omit the principal contribution at $`U\lesssim1`$ and the negligible low real frequencies of that character otherwise. All output estimates can use the smooth real spectral cutoff of Blocks. We may also select one sign and separated term in any translation of bounded offsets, keeping one common smooth envelope for the input energies as in that proof.

We will delete large $`X`$ multipliers $`\lambda`$ above $`L H^{-\gamma/2}`$, for different fixed positive choices of $`\gamma`$. For sufficiently small $`\gamma`$ this is negligible by (4) of Rational sampling §3. For later use recall the exact cost when the exceptional character-frequency measure is $`\lesssim H^{j\gamma}`$ in total and $`\lesssim H^{j_1\gamma}`$ on each coset of characters lifted from $`A_1=(A,q)`$. It is

```math
\lesssim \sqrt B\,
H^{-l/3+5\gamma/6+(j+j_1)\gamma/2} \tag{2}
```

in the lift norm at each point, by the individual transformed inputs and orthogonality on the fiber. The exponents apply at the coarse scale by [the two-scale proof §6](../grid-offsets/short.md#6-nonprincipal-terms-and-the-denominator-count).

The direct estimate (5) there in Rational sampling, using just the spectral cutoff in its minimum, bounds the summed squared norm by

```math
\lesssim\frac{H^{3-\gamma}}{D_0}
  \left(1+H^{2(p-\beta)-\nu-\omega}\right).
```

Here the overlap term at the coarse scale is bounded by $`(P/H^\beta)^2/M`$ up to subpowers. The lower bound is $`\gtrsim K A_0^2\asymp_* H^3/D_0`$, so $`2(p-\beta)>\nu`$. In particular $`p>1`$.

The dual bound of [Rational sampling §4](../one-grid/rational.md#4-a-bound-using-the-number-of-denominators) with these sizes forces

```math
3k\ge2p+\nu.
```

Indeed its required completed norm squared is $`\gtrsim H^2`$ also for the smaller list, since completing $`x`$ to length $`M b`$ uses Cauchy factor $`b/D_0`$ in the squared bound. Equal fractions cost $`\lesssim H^{2-\gamma}`$. Unequal fractions cost

```math
\lesssim H^{2+2j\gamma}\,
  \frac{P^2}{K M}\left(\frac{K^2}{P^2}\right)^2
\asymp_* H^{2+2j\gamma+3k-2p-\nu}.
```

All real spacing steps apply because $`U/M\lesssim H^2/N`$ saves a fixed power. This uses an arbitrarily small $`\gamma>0`$ in (2) with fixed $`j,j_1`$. We have obtained

```math
5/4<p<7/4,\qquad 0\le\beta<p-\nu/2<1/2. \tag{3}
```

We will keep the same selected portions and $`X`$ data when choosing the later cutoff, returning to the original lower bound before any such deletion.

## 3. Scalar inputs with high overlap

Since $`p>1`$, the scalar sum is $`\gtrsim1`$ in absolute value on the retained portions. Use the exact gcd split of [Blocks](../one-grid/blocks.md) as in [Rational sampling §5](../one-grid/rational.md#5-concentration-of-scalar-energy). At bounded up to subpower fine offsets the principal contribution is negligible by $`H/Q`$ and $`p>1`$. At polynomially growing fine offsets omit its negligible low real frequencies, using the full subpower interval required in [the fourth moment](multipliers.md#1-a-fourth-moment-through-the-dual-length). Select one term with magnitude $`\gtrsim1`$ on fine measure $`\gtrsim K_f`$, using the same sign and separated term and one multiplier divisor per assigned point, with fixed dyadic scale. Denote the parameters by

```math
d_Z\asymp_* H^{\beta_Z},\quad 0\le\beta_Z\le1,\qquad
r_Z=q/d_Z,\quad L_Z=H/d_Z,\qquad
R_Z\asymp_* r_Z U_f\asymp_* H^{p-\beta_Z}.
```

Only the measure and selected scale of $`d_Z`$ are fixed. The actual $`d_Z`$ may depend on the point.

Keep at most one common choice of sign and real envelope for each separated term, large enough for all relevant inputs over these scales. We use the same input for all output operators having the same reduced modulus $`r_Z`$. This is possible by the fixed scalar label weights, the input normalization and the translation of bounded offsets in Blocks §1.

There are at most

```math
D\lesssim H^{2k-2p}
```

distinct $`r_Z`$, by the original denominator count and the divisor bound. Use the reduced fractions of all these denominators with windows of radius $`\lesssim U_f/N`$, containing all the frequencies of the inputs. The window multiplicity at a scalar frequency means the number of windows covering it. There is at most one window per denominator by $`R_Z/N`$ saving a fixed power.

Split each input according to dyadic multiplicity at its frequency, **after** taking the smooth spectral operator with the stated deletions on the original output. This means applying that same linear operator to each piece. No Fourier tail estimate on a piece with a discontinuous cutoff is needed. Select one common dyadic multiplicity

```math
Z_0\asymp_*H^\zeta
```

with output of absolute value $`\gtrsim1`$ on fine measure $`\gtrsim K_f`$. Write $`E_{r_Z}`$ for the squared input norm on this piece. By the same Parseval argument as [Blocks §2](../one-grid/blocks.md#2-additive-sampling),

```math
\sum_{r_Z} E_{r_Z}\lesssim Z_0. \tag{4}
```

In particular this sum is over distinct reduced denominators. The frequencies are $`a/r_Z\pm v/N`$ with $`v\asymp_* U_f`$, giving factor $`N`$ in the change of measure from the circle, and the scalar Fourier profile has squared integral $`\lesssim 1/N`$.

Suppose $`\zeta>0`$. Write $`J`$ for an upper bound on the measure of the input support on this piece at each $`r_Z`$. By (4) of [Multipliers §2](multipliers.md#2-the-effect-of-small-projected-support), the output squared integral at modulus $`r_Z`$ costs $`\lesssim E_{r_Z} L_Z\sqrt J`$. Each lift to modulus $`q`$ costs at most $`d_Z`$ and there are at most $`\lesssim H^{\beta_Z}`$ possible values of $`d_Z`$ at fixed $`r_Z`$. Thus by (4) here,

```math
H^k\lesssim H^{1+\beta_Z} Z_0\sqrt J. \tag{5}
```

Apply [Incidences §3](incidences.md#3-high-multiplicity-on-the-input), using denominator scale $`R_Z/U_f`$ and offset scale $`U_f`$. Its volume bounds apply to the input support because for each numerator the real length is $`\lesssim U_f`$. First by (7) there we can take

```math
J\lesssim D R_Z^2/(N Z_0).
```

In (5) this gives

```math
k\le 1+k-\nu/2+\zeta/2,\qquad
\zeta\ge \nu-2. \tag{6}
```

By spacing we also have $`Z_0\lesssim Z_*=R_Z^2/(N U_f)`$, hence $`p\ge\nu-1+\beta_Z`$. The stronger bound (8) there applies. Indeed $`Z_0^2/D`$ has lower exponent at least

```math
2\nu-4-2k+2p\ge4\nu-10>0.
```

Relative to $`Z_*^2/(R_Z/U_f)`$ the lower exponent is at least

```math
4\nu-8-p+3\beta_Z>0
```

by (3). Thus

```math
J\lesssim U_f(D Z_*/Z_0^2)^2
  \lesssim H^{2(2k-\nu-2\beta_Z-2\zeta)}.
```

Returning to (5) gives $`\zeta\le1+k-\nu-\beta_Z`$. This contradicts (6) because $`\nu>5/2`$. We conclude that $`\zeta=0`$.

## 4. The number of scalar families

On the selected piece of subpower multiplicity, take a common dyadic scale

```math
E_{r_Z}\asymp_* H^{-\sigma}
```

for denominators retaining magnitude $`\gtrsim1`$ on measure $`\gtrsim K_f`$. The squared norms needed are bounded below by a fixed inverse power since the output has this magnitude on the selected measure and all operator and lift bounds are polynomial. Thus this selection over logarithmically many levels is possible, and by (4), $`\sigma\ge0`$.

There are at most $`\lesssim H^\sigma`$ distinct $`r_Z`$. We claim that

```math
\sigma\le\Delta=2-k. \tag{7}
```

This follows exactly as in Rational sampling §5 but using the new fourth moment without a restriction on the relative sizes of $`R_Z`$ and $`L_Z^2`$. In detail, fix $`\eta>0`$. On $`|\lambda|>L_Z H^{-\sigma/2+\eta}`$ the sum and integral of $`|\lambda|^2`$ in spectral measure is at most

```math
\lesssim R_Z H^{\sigma-2\eta}
```

by (1) of Multipliers. Using input norm $`\sqrt{E_{r_Z}}`$ and the inverse transform normalization $`\lesssim R_Z^{-1/2}`$ on the output annulus gives a negligible contribution to the output in sup norm. Below that cutoff the squared integral at each $`q,d_Z`$ after lifting is at most

```math
\lesssim d_Z L_Z^2 H^{-\sigma+2\eta} E_{r_Z}
  \lesssim H^{2-\beta_Z-2\sigma+2\eta}.
```

Summing at most $`\lesssim H^{\beta_Z+\sigma}`$ terms yields $`k\le 2-\sigma+2\eta`$. This proves (7).

Restrict the original assigned denominators to those divisible by at least one of these $`r_Z`$. The retained lower bound on $`X`$ still holds on coarse measure $`\gtrsim K`$, since we have kept fine measure $`\gtrsim K_f`$.

## 5. The first position on sparse families

We use the selected data of §2. For $`X`$ write

```math
A=(B/s)r,\qquad r=q/\delta,\qquad
R\asymp_* r U\asymp_* H^{p-\omega-\beta}.
```

The number of distinct $`r`$ is at most $`\lesssim H^{2k-2p}`$ by the divisor bound. Use a common input at each $`A`$, with common sign and real envelope as before.

In the original $`X`$ input the frequencies of the Fourier profile are

```math
\alpha=\frac wA\pm\frac v{M b},
  \qquad w\in\mathcal U_A,\qquad v\asymp_* U.
```

Project by $`C=B/s`$, so $`C\alpha`$ is within $`\lesssim U/M`$ of the reduced fraction $`w/r`$. Use the windows of this latter radius about all reduced fractions of the distinct denominators $`r`$. Choose the radius uniformly large enough. The windows at each $`r`$ are disjoint by $`r U/M\lesssim H^2/N`$. In particular the input frequency intervals upstairs are disjoint at each $`A`$, since the lift spacing is at least $`1/C`$.

Delete the exceptional large multipliers as in (2), using any fixed $`\gamma>0`$ for which the deletion costs a fixed power saving compared to $`A_0`$. Such a $`\gamma`$ exists by §2. Split the inputs of the resulting spectral operators at dyadic multiplicity of the projected windows, measured at $`C\alpha`$. This split uses whole fibers modulo $`r`$ for each fixed $`v`$. As in §3 it requires no smoothness on the individual pieces. Select one common dyadic multiplicity

```math
Z_1\asymp_* H^\xi
```

retaining the lower bound up to subpowers. In particular the summed squared norm after application of the operators to this piece and lifting is $`\gtrsim H^3/D_0`$.

Let $`E_A`$ denote the squared input norm on the piece. The original frequencies $`\alpha`$ have multiplicity at most $`\lesssim Z_1`$ on it since this holds for their projections and each individual $`A`$ has disjoint intervals. Thus

```math
\sum_A E_A\lesssim (H/D_0) Z_1, \tag{8}
```

by Parseval with measure factor $`M b`$ on a profile of squared integral $`\lesssim 1/N`$. Each $`A`$ corresponds to just one $`r`$ and at most $`\lesssim H^\beta`$ pairs $`q,d`$.

The lift multiplicity on the output costs at most $`d`$. Using the multiplier cutoff in squared norm now gives

```math
H^3/D_0 \lesssim
H^{2\beta+2l-\gamma}(H/D_0) Z_1,\qquad
\xi\ge\gamma>0. \tag{9}
```

By spacing of the projected fractions

```math
Z_1\lesssim R^2/(M U),\qquad
\xi\le2p-2\beta-\nu. \tag{10}
```

There is a second spacing bound. For fixed $`r_Z`$ and the $`q`$ divisible by it, group the $`r`$ by $`h=(r_Z,\delta)`$. There are subpower many choices of $`h`$, and $`r`$ is a multiple of $`r_Z/h`$. As in [Rational sampling §6](../one-grid/rational.md#6-summing-over-the-scalar-denominators) the overlap term in this family by common-factor spacing is at most

```math
\lesssim \frac{(Q/H^\beta)^2 U h}{M r_Z}
  \lesssim H^{p+\beta_Z-\beta-\nu}.
```

Together with (7) and $`\beta_Z\le1`$ this gives

```math
\xi\le\Delta+\max(0,p+1-\beta-\nu). \tag{11}
```

At each $`r`$ the projected support measure $`J`$ of the input piece in the sense of [Multipliers §2](multipliers.md#2-the-effect-of-small-projected-support) satisfies

```math
J\lesssim H^{2k-2p} R^2/(M Z_1).
```

Indeed apply (7) of [Incidences §3](incidences.md#3-high-multiplicity-on-the-input) with $`M`$ in place of $`N`$, counting the possible reduced numerators modulo $`r`$. Each gives real volume at most $`\lesssim U`$.

Set $`j=\lceil(p-\beta)/l\rceil`$. In particular $`L^j\gtrsim r U`$. Apply (5) of Multipliers with the character cosets from modulus $`r`$ and sum with (8) as for (9). This gives

```math
H^3/D_0\lesssim H^{2\beta+2l}(H/D_0) Z_1(J/R)^{1/j}.
```

Since $`J/R\lesssim H^{2k-p-\beta-\nu-\xi}`$, we have proved

```math
2k-p-\beta-\nu+(j-1)\xi\ge0. \tag{12}
```

## 6. Choice of the spectral cutoff

By (3) we have $`2\le j\le3`$, since $`(p-\beta)/l=1+(p-1)/(1-\beta)`$. If $`j=3`$ then $`p+\beta>2`$, so

```math
p-\beta<2p-2<3/2<\nu-1.
```

Thus $`\xi\le\Delta`$ by (11). In (12) the left side is at most $`4-p-\beta-\nu<0`$, impossible. If $`j=2`$ and $`p-\beta\ge\nu-1`$, use (11) in (12) to bound its left side by $`k+3-2\beta-2\nu<0`$, again impossible.

It follows that $`\xi\le\Delta`$, $`j=2`$ and $`\Delta<3/2-p-\beta`$ by (12). Combining this last bound twice with (10) gives

```math
3\xi<1/2-4\beta,\qquad \beta<1/8,\qquad p+\beta<3/2.
```

In particular (9) requires

```math
\gamma\le m:=\min(\Delta,(1/2-4\beta)/3).
\tag{13}
```

So far a sufficiently small fixed positive $`\gamma`$ was enough.

We can now take $`\gamma>m`$ sufficiently close to $`m`$ that

```math
\gamma<l/2-3(p-\beta)/16,\qquad
2\gamma<l-3(l+p)/16,\qquad
14\gamma<2l+3\Delta. \tag{14}
```

Indeed both upper bounds on $`\gamma`$ from the first two inequalities exceed $`1/6`$ for $`\beta<1/8,\ p+\beta<3/2`$. For the third, $`11m<2l`$ by (13) and $`m\le\Delta`$.

Use [Multipliers §3](multipliers.md#3-few-large-multipliers-on-one-coset) with this choice. For the cosets modulo $`A_1=(A,q)`$ in (2), we have $`A_1 U\lesssim H^{p-\beta}`$ by [Blocks §5](../one-grid/blocks.md#5-individual-transformed-inputs). For the whole character group $`A U\lesssim H^{l+p}`$. The first two inequalities of (14) give the exceptional measures with $`j_1=1`$ on each coset and $`j=2`$ overall, respectively. By the last inequality,

```math
-l/3+5\gamma/6+3\gamma/2<\Delta/2.
```

Since $`B\lesssim H`$ and $`A_0\asymp_*H^{1/2+\Delta/2}`$, the deletion cost (2) is negligible for this new cutoff.

Repeat §5 on the same assigned family with this $`\gamma`$. The selected $`\xi`$ may change, but (9)–(12) remain necessary. In particular (13) would still hold with the same $`m`$, contradicting the choice $`\gamma>m`$. This completes the proof of the rational assignment estimate.
