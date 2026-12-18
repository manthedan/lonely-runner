# Sparse denominator families at finite resolution

[Main results and proof index](README.md)

This chapter adapts [the rational estimates](../energy-height/finite.md), called *Finite*, to a weaker lower bound on $`N`$. We retain the notation, smooth multiplier tests, divisor and energy hypotheses of that chapter. Fix

```math
N\ge P^{4+\xi},\qquad \xi>0,\qquad
0<\epsilon<\min(.01,\xi/20),\qquad
0<\eta<\min(\kappa/2000,\epsilon/20).
```

We use $`P^{\kappa/8}\le H\le P`$, $`H/P\le h\le H`$, $`Y=Nh`$, $`1\le Q\le H`$ and arcs

```math
\theta=c/q+u/(NH^2),\qquad (c,q)=1,\qquad
q\le H^2\max(1,h)P^\epsilon,\quad q|u|\le H^3P^\epsilon.
```

The major arcs here are disjoint since $`2H^4P^{2\epsilon}<N`$ eventually. Write $`B`$ for the multiplier sum, $`Z`$ for its central part and $`R=B-Z`$. Thus $`Z`$ keeps only labels divisible by $`q`$ on $`|u'|\le H^\eta`$ with $`u'=hu/(QH)`$. Use the measure $`NH^2\,d\theta`$, equal on these arcs to $`du`$ summed over reduced numerators. As in Finite, $`\lesssim`$ allows $`P^{o(1)}`$ losses.

**Claim.** The cubic integral of $`|R|`$ is $`\ll\mu H^{-\gamma}`$ for some fixed $`\gamma>0`$ on each of the following regions.

1. All the above arcs with $`q\le P^{2+\epsilon}`$.
2. Any single dyadic band $`|u'|\asymp U`$, or the bounded band $`U=1`$, on the arcs with $`q`$ in any set $`\mathcal Q`$ satisfying

```math
\sum_{q\in\mathcal Q} q U
  \le h P^{2+\epsilon}. \tag{1}
```

The mixed square integral of $`|Z'||R|^2`$, for a central factor as in Finite §6, has the same bound on the full major set. The constants and power savings are uniform over choices of the sets in (1). All conclusions hold on further restrictions because the integrands are nonnegative.

## 1. The low denominators and the mixed square

For each fixed dyadic band $`U`$ met by a denominator, take $`q=kdr`$ as in Finite. Then

```math
q U\ll q+H^2hP^\epsilon/Q. \tag{2}
```

When $`q\le P^{2+\epsilon}`$ this gives

```math
\frac{kr^2 U}{Y}\le\frac{q^2U}{Nh}
  \ll \frac{P^{4+2\epsilon}}N
  \le P^{2\epsilon-\xi}.
```

Indeed $`q^2/h\le P^{4+2\epsilon}`$ is immediate when $`h\ge1`$, and when $`h<1`$ we use $`q\le H^2P^\epsilon`$, $`1/h\le P/H`$. Thus (2) of Finite holds with the same power. Its smoothing, projection bounds, cubic argument and mixed square argument apply in full. The lower bound for $`N`$ in Finite was used only to ensure this separation and the resulting smoothing length bound.

For larger denominators we have $`|Z'|\lesssim P/q\le P^{-1-\epsilon}`$. Parseval and the product divisor bound give

```math
NH^2\int |B|^2\,d\theta\lesssim\mu H.
```

Indeed each represented product of a label and a multiplier has subpower multiplicity by factoring its possible multiplier divisors between those of one fixed label and one fixed multiplier. Also $`|Z|\lesssim\mu_q/Q`$ with $`\mu_q\le h/q`$ and $`\sum_{q\le P^{100}}\mu_q\lesssim\mu`$. Consequently

```math
NH^2\int |Z|^2\,d\theta
  \lesssim \frac{H^{1+\eta}}{hQ}\sum_{q\le P^{100}}q\mu_q^2
  \lesssim H^{1+\eta}\mu.
```

Multiplying these two square bounds by the high-denominator supremum of $`|Z'|`$ saves a fixed power. The mixed argument on high denominators would also allow $`Z=0`$ on any further subset.

## 2. Few overlapping fractions

Suppose (1) holds. Fix $`k`$ and write $`T=h/k`$. Let $`\mathcal R`$ contain all moduli $`r`$ with $`kdr\in\mathcal Q`$ for some $`d`$, without repetition. By divisor counting,

```math
\sum_{r\in\mathcal R}r U
  \lesssim T P^{2+\epsilon}. \tag{3}
```

For each $`r\in\mathcal R`$ consider all reduced fractions $`b/r`$ on the circle, tagged by $`r`$. Take

```math
V=UP^{2\epsilon},\qquad \delta=\frac{V}{NT}.
```

By (3) we have $`r\delta\lesssim P^{2+3\epsilon}/N=o(1)`$, even for a single modulus.

Call a fraction exceptional if some other one is within $`4\delta`$ on the circle. Given $`r,r'`$, the number of ordered pairs of distinct reduced fractions within this distance is $`O(\delta rr')`$. In fact the difference is a nonzero multiple of $`1/\operatorname{lcm}(r,r')`$ modulo one. Each such difference occurs at most $`(r,r')`$ times, by counting all pairs of residues. Equality of fractions from different moduli is excluded by reduction. Thus the number $`E`$ of exceptional fractions satisfies

```math
E V\ll\frac{V^2}{NT}
  \left(\sum_{r\in\mathcal R}r\right)^2
  \lesssim T P^{6\epsilon-\xi}. \tag{4}
```

This estimates the full real length in the offset coordinate above exceptional fractions, including room for smoothing tails.

## 3. Simultaneous projection bounds

Use the smoothing in Finite §2 with $`\Delta=P^{-\epsilon}/U`$, making its kernel $`\psi_0`$ smooth. For example choose a smooth bump positive on $`(-1,1)`$ and zero outside $`[-1,1]`$, then multiply by a polynomial of degree at most $`J`$ to make the prescribed moments. The Gram matrix with bump weight is positive definite. Use $`J\epsilon>10^6`$ as there. At real frequencies $`|t|\ll U`$ the same Taylor bound applies. Also $`W=NT\Delta\gg r`$ by (3), enough for the individual density and projection bounds by counting the integers in one residue class.

For fixed $`k,e`$ and labels $`kw`$ in the current role, put

```math
\Phi_{k,e}(\theta)=
  \frac1N\sum_{w:\ e\mid w} f(kw)e(w\theta)
```

with $`e(x)=\exp(2\pi i x)`$ in the summand. Recall $`\mu_{ke}`$ is the mass of labels divisible by $`ke`$, normalized by $`N`$. Thus

```math
\|\Phi_{k,e}\|_\infty\lesssim\mu_{ke},\qquad
\int |\Phi_{k,e}|^2\lesssim \mu_{ke}/N.
```

Write $`g_{r,e}`$ for the exact conductor projection of the density as in Finite §3. Its range after zero extension is contained in the additive exact-denominator space. Use this inclusion at each $`x`$, followed by Plancherel in the real coordinate. With $`\widehat\psi_0(t)=\int\psi_0(x)e(tx)\,dx`$ we obtain

```math
\sum_{r\in\mathcal R} r\|g_{r,e}\|_2^2
  \le\sum_{r\in\mathcal R}\sum_{b\in U_r}
\int_{\mathbb R}|\widehat\psi_0(\Delta t)|^2
  \left|\Phi_{k,e}\left(\frac br+\frac{t}{NT}\right)\right|^2\,dt.
\tag{5}
```

In this step the full density may be used before the projection, including nonunits. Its discrete additive Fourier coefficients are precisely the sums over all $`w`$ with $`e\mid w`$. The conductor projection includes restriction to units and extension by zero.

Outside $`|t|\le V`$ the right side is $`\lesssim \mu_{ke}^2 P^{-1000}`$ after summing, by rapid decay from $`\Delta V=P^\epsilon`$. All the moduli, their number, $`V`$ and $`\Delta^{-1}`$ are bounded powers of $`P`$. This bound does not depend on an upper bound on $`N`$. Inside $`|t|\le V`$, the nonexceptional fractions give disjoint intervals, so their cost is $`\lesssim NT\|\Phi_{k,e}\|_2^2\lesssim T\mu_{ke}`$. The exceptional fractions cost $`\lesssim EV\mu_{ke}^2\lesssim T\mu_{ke}`$ by (4). Since $`T=h/k\ge P^{-10}`$ for the relevant $`k`$, this proves

```math
\sum_{r\in\mathcal R}\mathcal P_{r,e}
  =\frac{1}{T}\sum_{r\in\mathcal R}r\|g_{r,e}\|_2^2
  \lesssim\mu_{ke}.
```

Möbius expansion, Cauchy over divisors and $`\sum_{k,e}\mu_{ke}\lesssim\mu`$ now give exactly (4) of Finite on these families.

## 4. Cubic estimate on a sparse family

Run Finite §4 with these projection bounds. Its only remaining use of the separation parameter (2) there was in [the zero exponent case](../energy-exponent/rational.md#3-when-the-projected-average-is-large). There, at one fixed $`k,e`$, the selected ordinary Fourier frequencies have the form

```math
b/r+t/(NT),\qquad
b\in U_r,\quad r\in\mathcal R,\quad |t|\ll U.
```

After unit translations the reduced denominators remain unchanged. For any one reduced fraction the retained $`t`$ have spacing at least one. There are $`\gtrsim T`$ samples in total, since the count there is $`\gtrsim T H^{f+o(1)}`$ with $`f\ge0`$. Dropping all exceptional fractions costs $`O(E U)=o(T H^{-o(1)})`$ by the fixed power saving in (4). On every other fraction the real perturbation has size at most $`\delta`$, so the remaining ordinary samples have spacing $`\gg1/(NT)`$ across the whole set. The fourth moment contradiction of that section follows with the stated energy bound. For positive exponents only the norm estimates and the compact physical support enter, so the rest of Finite §4 applies unchanged. This proves the claim.

## 5. A multiplier restriction on high denominators

The following version will also be useful. Let $`G\ge1`$ and

```math
\mathcal Q\subset\{q:q>P^{2+\epsilon}\},\qquad
\sum_{q\in\mathcal Q}q U/G\le h P^{2+\epsilon}.
\tag{6}
```

Use one dyadic band as before, and at denominator $`q`$ let $`B_G`$ be the original sum restricted to $`g=(m,q)\asymp G`$, with $`m`$ the multiplier. Then

```math
NH^2\int_{\mathcal Q,\ U}|B_G|^3\,d\theta
  \ll\mu H^{-\gamma}. \tag{7}
```

There is no central subtraction in (7). By the same argument this is true with any choice of the allowed divisors $`g\asymp G`$ at each $`q`$.

For each $`g`$ expand $`(m/g,q/g)=1`$ by Möbius inversion. The resulting terms have $`D\mid m`$ with $`D=g e_0`$, $`e_0\mid q/g`$. There are subpower many choices on a given arc. Ignore empty terms, so $`Q D\ll H`$. In the phase write

```math
D\theta=\frac{c}{q/D}+\frac{D u}{NH^2}.
```

The multiplier parameter becomes $`QD`$ and the real offset becomes $`Du`$, preserving $`u'`$. The counting lift on the reduced numerators is at most $`D`$ and the measure conversion is $`1/D`$. Throughout, a parameter $`QD`$ exceeding $`H`$ by a bounded factor can be used directly, since the only lower bound required on a nonempty multiplier scale is a positive constant depending on the fixed support.

First handle the central labels divisible by $`q/D`$ on $`|u'|\le H^\eta`$. Their total absolute contribution from all the divisor terms is pointwise

```math
\lesssim\sum_{D\mid q}\frac{\mu_{q/D}}{QD}
  \lesssim\frac{h}{Qq}\lesssim P^{-1-\epsilon}.
```

The square integral of the sum of their absolute values costs at most

```math
\lesssim \frac{H^{1+\eta}}{hQ}
\sum_{D\ll H/Q} \sum_{s\le P^{100}}
  \frac{s}{D}\mu_s^2
  \lesssim H^{1+\eta}\mu
```

by taking $`q=Ds`$, using $`\mu_s\le h/s`$ and summing the divisor bounds. Thus their cubic integral saves a power.

The remaining constant projection on this small offset interval obeys [the constant projection estimate](../speed-energy/range.md#3-cubic-bound-with-a-shorter-physical-interval) with multiplier parameter $`QD`$. For fixed $`D`$, using the lift and real conversions just given, the cubic bound in that proof is

```math
\lesssim \frac{H^{3\eta}}{h QD}\sum_k k\mu_k^3
  \lesssim \frac{\mu H^{3\eta-\kappa/3}}{QD}.
```

Thus one may sum over $`D`$ directly. The second inequality uses $`\sup_k k\mu_k^2\ll hH^{-\kappa/3}`$, and the possible $`g`$ for each $`D`$ cost only divisor losses.

Finally group the labels using $`k=(v,q/D)`$ and write $`q/D=kd_0 r`$ for multiplicative conductor $`r`$. Put $`d=Dd_0`$. By [the conductor formula](../speed-energy/projection.md#2-a-projected-kernel) the projected terms corresponding to $`a\mid d_0`$ have

```math
q=kdr,\qquad L=\frac{Ha}{Qd},\qquad
\text{coefficient}\ \lesssim\frac{1}{Qd},\qquad
\text{angular lift multiplicity}\ \le kd.
```

The projection uses the condition $`(w,d_0)=1`$, where $`v=kw`$. Thus all hypotheses on the operator and all arithmetic multiplicities used in Finite §4 remain the same. In particular for prescribed $`k,d,r`$ the new choices of $`D,g`$ have subpower multiplicity, and every auxiliary divisor in the input condition still divides $`d`$.

For fixed $`k`$ now take only the distinct $`r`$ arising in this last decomposition. As $`D\ge g\gg G`$, we have

```math
\sum_{r\in\mathcal R}rU
  \lesssim \sum_{q\in\mathcal Q}
  \frac{qU}{kG}
  \le T P^{2+\epsilon}.
```

This is exactly (3). Hence §§2–4 give the necessary norm estimates, sample separation after dropping exceptional fractions, and projected cubic bound. This proves (7).
