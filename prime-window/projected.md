# The projected cubic away from the shortest interval

[Main results and proof index](README.md)

Use [Four-thirds, Finite](../four-thirds/finite.md), abbreviated *Finite*, and its [raw quotient](../four-thirds/raw.md), abbreviated *Raw*. We treat the multiplier sum with a prime window in [the graph calculation](prime.md), reserving the case of very short effective intervals for a mixed argument. Here is a precise form of what we need.

## 1. Families and levels

Fix a small constant $`\tau>0`$. For all sufficiently small $`\gamma>0`$, take

```math
\log_H D\to\gamma,\qquad P^{.99}\le H\le P,\qquad
P^{3-\gamma^3}\le N\le P^4,
  \qquad 0<\epsilon<\gamma^3/100,\quad
0<\eta<\min(\epsilon/20,\kappa/2000).
```

The threshold for $`\gamma`$ may depend on $`\tau`$ and is independent of $`0<\kappa<1`$. Keep only the label, energy, divisor and coefficient hypotheses of [the individual estimate](single.md#1-statement), with $`H/P\le h\le H`$ and $`1\le Q\le H`$. For a reduced fraction with denominator $`q`$ use

```math
\theta=c/q+u/(NH^2),\quad
u'=hu/(QH),\quad U\asymp\max(1,|u'|),
  \qquad qU\lesssim hH^{2+4\gamma}/Q.
```

Allow signed dyadic bands as in Finite. Use the weighted multiplier restricted to primes $`\pi\nmid q`$ in the given window $`[D,2D]`$. The choice of the prime subset may depend on $`q`$. We allow restriction to one value of $`(m_{\mathrm{mult}},q)=g`$ for the integer multiplier $`m_{\mathrm{mult}}`$, as well as the full sum. The choice of $`g`$ may depend on $`q`$.

Take the terms after the projection of [Sparse §5](../sparse-paths/finite.md#5-a-multiplier-restriction-on-high-denominators). Thus a possible additional restriction by a divisor of $`q`$ is imposed by inclusion-exclusion. If present it amounts to $`D_0\mid m_{\mathrm{mult}}`$ with $`g\mid D_0\mid q`$, and otherwise $`D_0=1`$. Write

```math
k=(v,q/D_0),\qquad q=kdr,\quad d=D_0 d_0,\qquad
a\mid d_0,\qquad T=h/k,\qquad L=Ha/(Qd).
```

Here $`r`$ is the exact conductor. Keep $`r>1`$ on all bands, and $`r=1`$ only on $`|u'|>H^\eta`$. For each term the new multiplier condition remains $`\pi\mid n`$ in [the operator](operator.md), because every multiplier removed or inserted in the projection is a divisor of a power of $`q`$. In particular no prime in the restricted test divides $`r`$. The coefficient outside the normalized operator has size $`\lesssim1/(Qd)`$ as in Finite. Smoothing the input with width $`P^{-\epsilon}/U`$ is justified by $`rU\lesssim TH^{2+4\gamma}`$, so the individual bounds on the first norm $`m`$ and normalized squared norm $`\mathcal P`$ are

```math
m,\mathcal P\lesssim\mu_k.
```

We retain exactly the smoothing conventions of [Sparse §3](../sparse-paths/finite.md#3-simultaneous-projection-bounds), including its negligible tails.

Consider sets of samples of total measure $`\gtrsim\mu\delta^{-3}`$ in the sum of $`du`$ over reduced numerators and denominators, on which one such term has size $`\gtrsim\delta=H^{-p_B+o(1)}`$, with $`0\le p_B\le1`$. No upper bound on its size is required. Assume any of the following.

1. The low band inequality $`q^2 U\ll NhP^{-4\epsilon}`$ holds.
2. In the restricted problem the **distinct** quotients $`s=q/g`$ satisfy $`\sum_s sU\lesssim h H^{1.1}`$.
3. The distinct denominators satisfy

```math
\sum_q qU\lesssim hH^{1+p_B+4\gamma}/Q. \tag{1}
```

Use $`\lesssim`$ for losses $`H^{o(1)}`$ throughout. The reductions in [Finite §2](../four-thirds/finite.md#2-the-two-denominator-bounds) give $`Z_0`$ distinct triples $`(k,d,r)`$ on comparable scales and a choice of remaining indices for each triple. There are only a subpower number of divisor choices at each $`q`$. Take comparable first norms and comparable reduced angular measures $`S`$, with operator lower level $`\delta_1\gtrsim Qd\,\delta`$. By shrinking the selected sets assume

```math
Z_0(kQdH/h)S=\mu\delta^{-3}H^{o(1)}.
```

We take limiting logarithms in base $`H`$ after subsequences. All relevant quantities are polynomially bounded, and the displayed level and measure bounds permit fixed inverse-power truncations as in [Rational §2](../energy-exponent/rational.md#2-level-selection-for-the-projected-cubic). Define

```math
\begin{gathered}
\log_H(P,N,Z_0,S,T,\mu,m,a,rU,Qd)\to
(\lambda,\nu,z_0,\sigma,t,-y,-y-v,f,C,j),\\
\alpha=1-p_B,\quad w=\min(z_0,j),\quad
\xi_0=z_0-w,\quad e=j-w,\quad
l=1-w,\quad p=l-\alpha,\quad
\ell=l-e+f,\quad u_0=t-\xi_0.
\end{gathered}
```

Here $`u_0`$ is an exponent unrelated to the displacement $`u`$. We have $`p\ge e+y+v`$ by the individual bounds and $`\delta_1\gtrsim H^{-p+e}`$. In particular $`j\le1`$. As in Finite (2),

```math
\sigma=3p+u_0-l-e-y,\qquad
S\delta_1^2\gtrsim (T/L)H^{p+f-\xi_0-y},\qquad
Z_0 S\delta_1\gtrsim T\mu H^{1-2\alpha}. \tag{2}
```

**Claim.** Every such selection satisfies $`l<\tau`$. Thus $`j>1-\tau`$, $`p_B>1-\tau`$, and $`e,y,v<\tau`$. Under the interval hypothesis in §7, $`f,C,|t|,\xi_0`$ are $`O(\tau)`$ with absolute constants, assuming $`\gamma<\tau^2`$. This conclusion includes the case of a family under any one of the three preceding hypotheses.

## 2. Simultaneous norm estimates

In case 1 the simultaneous norm and ordinary Fourier spacing estimates apply directly as in [Below-four §1](../below-four/finite.md#1-low-bands). Case 2 gives

```math
\sum_{r\ \mathrm{distinct}} rU\lesssim TH^{1.1}
```

at fixed $`k`$, since $`kr\mid q/g`$ and each $`s`$ gives at most a subpower number of divisors. Thus the simultaneous norm and ordinary sampling estimates apply by [Sparse §§2–4](../sparse-paths/finite.md#2-few-overlapping-fractions). For the exceptional count in that proof the upper bound on scaled length divided by $`T`$ is $`\lesssim H^{2.2+4\lambda\epsilon-\nu}`$, giving a fixed power saving. Its multiplicity bound at each fixed $`k,r`$ remains $`O(Qd)`$ up to subpowers.

In case 3 the divisor multiplicity per $`q`$ and (1) give

```math
C\le 2l-\alpha+u_0-e+4\gamma,\qquad
\sum_{r\ \mathrm{distinct}} rU\lesssim T H^{2-\alpha-j+4\gamma}
\tag{3}
```

with fixed $`k`$ in the sum. Define

```math
\omega_0=(4-\nu+4\lambda\epsilon)/2+4\gamma-\alpha-j.
```

The same conclusions as cases 1 and 2 hold if $`\omega_0<0`$, since the exceptional scaled length divided by $`T`$ is $`\lesssim H^{2\omega_0}`$. For all these cases we may keep

```math
\mathcal P\lesssim H^{-\xi_0-y} \tag{4}
```

on the chosen indices up to discarding a vanishing fraction. Indeed the multiplicity per $`k,r`$ is $`\lesssim H^j`$, and if $`z_0<j`$ the individual bound suffices. Ordinary Fourier spacing here means the conclusion needed for [Rational §3](../energy-exponent/rational.md#3-when-the-projected-average-is-large), after deleting exceptional samples in aggregate exactly as in Sparse.

If $`\omega_0\ge0`$, then $`j\le.51`$, $`p\ge.49+\omega_0`$ for small $`\gamma`$. The proof of [Finite (4)](../four-thirds/finite.md#2-the-two-denominator-bounds) gives

```math
\mathcal P\lesssim H^{-\xi_0-y+\omega},\qquad
\omega=\max(0,\min(\omega_0,2C-\nu+\lambda\epsilon-t)). \tag{5}
```

The only change to the proof is the exponent of the conductor sum in (3). The individual bound continues to apply to the original projected input.

## 3. Where there is no loss

First suppose (4) holds and $`l\ge\tau`$, taking $`100\gamma<\tau`$. For $`p=0`$ use [Rational §3](../energy-exponent/rational.md#3-when-the-projected-average-is-large) with the sample separation in §2. Indeed $`e=y=v=0`$ and $`\ell=l+f>2\gamma`$, so (3) in [the operator estimate](operator.md#2-pointwise-and-positive-bounds) supplies the same physical witness. There are still $`L H^{o(1)}`$ multipliers supplying large values of the ordinary Fourier integral, by the subpower coefficient bound. The remaining argument uses these values on the common smoothed input and their separation after discarding exceptional intervals. The contradiction to the fourth moment is unchanged. In this application we have the spacing conclusion whenever $`p=0`$, since $`\omega_0\ge0`$ would imply $`p\ge.49`$ in case 3.

Suppose $`p>0`$. The character estimate (5) of [the operator chapter](operator.md#3-a-character-estimate) gives

```math
C\ge3(p+f-\gamma).
```

Also $`C\ge\ell-\gamma`$. Indeed if $`C<\ell-\gamma`$, at each unit pair the nonzero residue in (3) there cannot be compensated by the real shift, since $`D rU\ll L`$ by a power. For $`r=1`$ use $`U\ge H^\eta`$ and the real support away from zero. Thus the kernel is negligible in either case. The two lower bounds and $`\ell\ge l-p`$ imply $`C>2\gamma`$.

Use (1) of [the operator chapter](operator.md) in (2), once on a maximal separated set and once integrated on the physical side. If $`\sigma\le0`$ use one point and the factor $`S`$, getting $`p+f\le\max(0,\gamma-C/2)=0`$. Otherwise we have

```math
\begin{aligned}
  p+f&\le\max((3\sigma-C)/4,\sigma+\gamma-C/2),\\
  p+f&\le\max(C/2-3(u_0+y+2v)/4,C/2-u_0-y-2v+\gamma).
\end{aligned} \tag{6}
```

The diagonal terms are excluded by $`p>0`$.

Both first alternatives must hold. Indeed suppose the first line needs its second alternative. Then $`0\le C-\sigma\le4\gamma`$. Substitution of (2) gives

```math
C\le3p+u_0-l+4\gamma.
```

The second line implies $`C\ge2p+\min(3u_0/2,2u_0-2\gamma)`$. Thus $`u_0\le12\gamma`$ since $`p\le l`$, contradicting $`C\ge3p-3\gamma`$. If instead only the second line needs its second alternative, then $`u_0\le4\gamma`$, and the first line gives

```math
3p-3\gamma\le C\le5p+3u_0-3l\le5p+12\gamma-3l,
```

again impossible since $`l>100\gamma`$.

Consequently the two original inequalities of [Rational §4](../energy-exponent/rational.md#4-two-sided-estimates-with-only-the-individual-bound-on-m) hold. The unsubtracted counts used there apply to arbitrary subpower coefficients. Its deduction through the equality case therefore gives

```math
C=3l-p,\quad \sigma=l+p,\quad
\ell=l,\quad u_0=2(l-p),\quad e=f=y=v=0.
```

The character lower bound forces $`p\le3(l+\gamma)/4`$ so $`l-p>\gamma`$. Choose a fixed positive $`\zeta<\min(p/2,l-p-\gamma)`$ and use the positive majorant (4) in [the operator chapter](operator.md#2-pointwise-and-positive-bounds). Relative to base $`L`$, this gives the short factor of exponent $`\zeta/l`$ and the vanishing constant term required in [the equality exclusion](../speed-energy/operators.md#excluding-saturation-by-a-positive-kernel). That argument applies with $`T_{\mathrm{eff}}=T H^{-\xi_0}`$ and $`\mathcal P_{\mathrm{eff}}=H^{\xi_0}\mathcal P`$ as in Rational, a contradiction.

## 4. A preliminary restriction when the samples overlap

There remains case 3 with $`\omega_0\ge0`$ and $`\omega>0`$. We prove that this case cannot occur for all sufficiently small $`\gamma`$. Suppose otherwise. Take a sequence of limiting exponent configurations with $`\gamma\downarrow0`$, allowing different fixed choices of $`\kappa,\eta,\epsilon`$ in the different configurations. All uses of estimates and of subpower losses take place at a fixed such choice, before taking a limit of the resulting necessary inequalities. All exponents are bounded uniformly by the polynomial ranges in §1. Pass to limiting values and use the same symbols for them. In particular

```math
\omega\le\omega_0\le1/2-\alpha-j,\qquad
p\ge1/2+\omega_0,\quad
\omega\le2C-3-t.
```

The estimates (6) with the coarse factor $`D`$ in the operator bounds and (5) give in this limit

```math
\sigma>0,\qquad
p+f\le(3\sigma-C)/4+\omega,\qquad
p+f\le C/2-3(u_0+y+2v)/4+\omega/4. \tag{7}
```

Indeed the factor $`D`$ costs $`\gamma`$ at every fixed configuration and this tends to zero. For $`\sigma\le0`$ use the single-point bound as before. Eliminating $`u_0`$ with (2) gives

```math
C\ge3l-p+3e+6y+6v+8f-5\omega. \tag{8}
```

We also need

```math
y+v\le\omega. \tag{9}
```

For this use the unsubtracted angular and physical paths of Rational §4, now with (5). The angular point set has exponent $`\sigma`$ and its count has gain at least $`p+f-\omega`$. With $`\beta\ge0`$ measuring the deficiency of the physical squared masses relative to $`(T/(rU))H^{-\xi_0-y+\omega}`$ as there, the physical point exponent $`m'`$ and count gain $`A'`$ satisfy

```math
m'\le C-u_0-y-2v-\omega+\beta,\qquad
A'\ge p+f-\omega+\beta.
```

Both lower gains are positive. Use the two lower bounds on point exponents in Rational §4, with $`p-\omega`$ in place of $`p`$ in the path calculation. Thus

```math
\sigma+m'\ge
\begin{cases}
  2C-4l+4(p-\omega)+2\beta,& C\le3l,\\
  C-l+4(p-\omega)+2\beta,& C\ge3l.
\end{cases}
```

The branches agree at equality, so the passage to limiting exponents is valid. For $`C\ge3l`$ the second bound gives $`p+e+2y+2v+\beta\le3\omega`$, implying (9). Otherwise

```math
C\le3l-p-e-2y-2v+3\omega-\beta
```

and (8) gives (9).

## 5. A first-moment estimate for exceptional fractions

The following estimate is used both at the original modulus and after choosing a quotient as in Raw. Work at each fixed configuration before the outer limit. Take the set of distinct conductors $`r`$ for each fixed $`k`$. For each index we can pass to any $`R=r/g_0`$ for some divisor $`g_0\mid r`$ of common size $`H^{b+o(1)}`$, including $`R=r`$, $`b=0`$. For the kernel and input at this quotient use exactly [Raw §§2–4](../four-thirds/raw.md#2-selecting-a-quotient). Thus $`U'\ll U`$ and the multiplier phases are

```math
n_0 b' c'/R + n_0 u'' x / X',
  \qquad (n_0,R)=1,\quad n_0\asymp X',\quad |u''|\ll U'.
```

The sum of absolute multiplier weights is subpower bounded. At the original conductor use the same notation with $`X'=L`$ and the given input, as nonunit multipliers vanish by exact conductor. We may likewise omit those multipliers in treating the projected marked and unmarked parts.

Mark a reduced fraction of modulus $`R`$ when a distinct one in the same ranges for $`k`$ occurs within $`4V/(NT)`$, where $`V=UP^{2\epsilon}`$. Put $`A`$ equal to the sum of the indicators of radius $`V/(NT)`$ at all marked fractions. The difference count in [Below-four (6)](../below-four/finite.md#3-projection-on-a-sparse-family) gives

```math
NT\int A^2\lesssim T H^{2\omega_0-2b}, \tag{10}
```

since $`\sum_R RU\lesssim TH^{2-\alpha-j+4\gamma-b}`$. Separate marked from unmarked reduced additive frequencies before applying the unit permutations, as in [Finite §3](../four-thirds/finite.md#3-removing-exceptional-frequencies-from-the-character-estimate) and Raw §4. The other frequencies do not contribute. The unmarked normalized squared norm has bound $`\lesssim H^{-\xi_0-y+b}`$ on all but a vanishing fraction of the selected indices as in Raw (6). This uses the multiplicity bound $`H^{j+b+o(1)}`$ at fixed $`k,R`$.

We claim that the sum over all selected indices of the integral of the absolute marked contribution, summed over $`c'\in U_R`$ and integrated in $`du''`$, is

```math
\lesssim T\mu H^{j+\omega_0+(v+y)/2}. \tag{11}
```

Here we use a second moment for the common input. At fixed $`k,R`$ split the list of indices into positions $`1,\ldots,H^{j+b+o(1)}`$ so each position contains at most one index at each $`R`$. At one such index expand the unit permutations and the coprimality conditions by divisors as in Raw. For each multiplier and each permutation the residue of the phase runs through the units once. The real Fourier transform of the smoothed density, with one such divisor restriction $`a'\mid w'`$, has absolute value bounded up to constants by

```math
\left|\Phi_{k,a'}\left(c''/R+s/(NT)\right)\right|,
  \quad \Phi_{k,a'}(\theta)=
  \frac1N\sum_{\substack{kw'\ \text{in the role}\\a'\mid w'}}
f_*(kw')\,\mathrm e(w'\theta),
```

where $`f_*`$ is the original test or its absolute value and $`s=n_0u''/X'`$. This follows by translation in the full real smoothing integral. In particular $`ds/du''\asymp1`$ and $`|s|\le V`$. The bound after summing over units and integrating is independent of the multiplier and permutation, whose absolute coefficients sum to a subpower.

For this fixed position let $`A_{a'}`$ be the sum defining $`A`$ restricted to the $`R`$ for which the chosen index uses the divisor $`a'`$. Each $`R`$ uses at most a subpower number of divisors, so

```math
\sum_{a'} A_{a'}^2\lesssim A^2.
```

This follows by expanding the square for each pair of intervals and counting common divisors on their two lists. Thus the total at fixed $`k`$ and position is bounded by

```math
\begin{aligned}
  NT\sum_{a'}\int A_{a'}|\Phi_{k,a'}|
  &\lesssim (NT\int A^2)^{1/2}
    \left(NT\sum_{a'}\int|\Phi_{k,a'}|^2\right)^{1/2}\\
  &\lesssim T H^{\omega_0-b}\mu_k^{1/2}.
\end{aligned}
```

We used (10), Parseval and the divisor bound $`\sum_{a'}\mu_{ka'}\lesssim\mu_k`$. The number of active $`k`$ is at most $`H^{v+o(1)}`$, since each has $`\mu_k\gtrsim H^{-y-v}`$ and $`\sum_k\mu_k\lesssim\mu`$. Sum by Cauchy over $`k`$ and include all positions, giving (11).

If the limiting $`\omega_0`$ is positive, then (11) is negligible relative to $`Z_0 S\delta_1`$ for all late configurations. Indeed, in the limit, by (9)

```math
1-2\alpha-j-\omega_0-(v+y)/2
  \ge j+\omega_0/2>0.
```

Since $`S'\delta'\gtrsim S\delta_1`$ in Raw (2), we retain an unmarked contribution of the required size on a subfamily of the same exponents. If the limiting $`\omega_0`$ is zero, retain the full contribution instead. In this case the same estimate as in (5) gives an input squared norm $`\lesssim H^{-\xi_0-y+b+\omega_0}`$ using only reduced additive frequencies. Indeed the argument by Plancherel with (10) in place of the original difference estimate costs at most $`H^{\max(0,\omega_0-b)}`$ and the multiplicity bound is unchanged. As in Raw the physical count always uses the entire nonnegative dominating input on the quotient. These arguments incur no loss in the limiting exponents beyond $`b`$.

## 6. Closing the overlap argument

Apply §5 first to the original conductors. We obtain, in the limiting exponents,

```math
3(p+f)\le C,\qquad
p+f\le(3\sigma-C)/4.
```

Indeed apply (5) and the coarse angular estimate of [the operator chapter](operator.md) to the retained part. The cost of $`\gamma`$ tends to zero. This use of the squared norm requires no estimate of the corresponding first norm. The operator still has exact conductor. Together with (3), (5), (7) these give every hypothesis of [the exponent calculation §1](../four-thirds/exponents.md#1-the-available-inequalities) after division by $`l\ge.49`$, with $`u=u_0/l`$. In particular $`p+f>\xi_0`$ and $`\alpha>0`$ at the limit.

Fix any $`0<\zeta<\alpha`$ in the limiting exponents. In every sufficiently late configuration $`\ell-\zeta-\gamma>p-e`$ since $`\ell-p+e=\alpha+f`$. Use the positive majorant of the operator chapter in Raw with this short factor. Its nonconstant multipliers have the required coefficient bound and the entire short factor is coprime to $`r`$. Consequently the quotient construction of Raw §§2–3 applies without change, giving the physical bounds on that quotient. Use §5 here in place of Raw §4. By Raw §5 the angular count has gain at least $`p+f-b`$ in the limit, meaning the inequality there for the sum of the two exponents holds with this right side doubled. In the case of vanishing limiting $`\omega_0`$ we first use the gain $`p+f-b-\omega_0`$ at each configuration, which has the same limit.

More explicitly, the quotient parameters $`(b,h_0,C')`$ satisfy Raw (1), and the physical point exponent is at most $`C'-t-y+\beta`$ with gain at least $`p+f-\xi_0+\beta`$, $`\beta\ge0`$, by Raw (3). These inequalities persist under limits using the path bounds at each fixed length. As in [the exponent calculation §2](../four-thirds/exponents.md#2-the-common-divisor-in-the-factored-test), they imply $`p+f-b>0`$. Similarly $`\sigma>\ell`$ by the start of its §3, so the angular point exponent is $`\sigma-h_0>0`$ at the limit. Thus all strict signs used in the two counts hold in every sufficiently late configuration on a convergent subsequence. The remaining inequalities of Raw (8) apply in the limit by the upper bounds on the path counts, again at fixed lengths. The final short factor choice of [the exponent calculation §3](../four-thirds/exponents.md#3-choosing-the-short-factor) now contradicts these very inequalities, since the choice only uses the limiting original configuration and has strict margins for every admissible quotient.

## 7. Consequences on a short interval

We have proved $`l<\tau`$ with **any** prime subsets. For the remaining size conclusions we assume that at each $`q`$ the prime set is an interval within $`[D,2D]`$, with at most $`O(D H^{-c})`$ primes omitted, for some fixed $`c>0`$. This includes omission of all primes dividing $`q`$. The assumption is used only in the case $`p=0`$.

In all remaining cases (4) and the spacing needed there hold since $`j>1-\tau`$, taking $`\tau<.01`$. Suppose first $`p>0`$. The unsubtracted physical and angular counts in Rational §4 give

```math
C<3l,\qquad C\le3l-p.
```

Indeed the argument in §4 above with $`\omega=0`$ gives $`p+e+2y+2v+\beta\le0`$ in the opposite case. Here we may take $`\max(0,\sigma)`$ angular points in exponent if $`\sigma\le0`$, or simply first note that by (2) and $`\sigma\le0`$ the physical lower gain is unchanged while the angular gain increases by $`-\sigma`$. Thus replacing $`\sigma`$ by zero costs $`-\sigma`$ on the left of the point comparison and gains $`-2\sigma`$ on the right. In applying the path lower bound one still uses the same deduction at the increased angular gain, since the path gain cannot exceed the multiplier length exponent. By the character lower bound $`f\le C/3+\gamma`$. Counting $`k`$ by $`\mu_k\gtrsim H^{-y-v}`$ gives at most $`H^{v+o(1)}`$ choices. There are then at most $`H^{C+o(1)}`$ choices of $`r`$ and $`H^{j+o(1)}`$ of $`d`$ at each $`k`$. Hence $`\xi_0\le C+v+e`$. Since $`\sigma\le C`$, (2) gives $`t=O(\tau)`$ from above, and $`t\ge-y-v`$ by $`\mu_k\lesssim T`$.

If $`p=0`$, we claim $`C=0`$. For if $`C>0`$, use [the prime localization lemma](localization.md). At each point of the original level the inner kernel of size at least subpower forces, for some integer $`b=H^{o(1)}`$,

```math
\left\| b\left(w_* c_i/r + u'_i x_*/L\right)\right\|
  \lesssim 1/L.
```

As in [Rational §3](../energy-exponent/rational.md#3-when-the-projected-average-is-large), first choose a separated angular sample of size $`H^{\max(0,\sigma)+o(1)}`$. Each angular point requires mass at least subpower of such physical pairs $`(w_*,x_*)`$ since the kernel is subpower bounded. Average to choose a common pair and then pigeonhole $`b`$, retaining the same size in exponent. One can use a common subpower bound throughout, by choosing the tolerance to grow sufficiently slowly after fixing the levels. We obtain integers

```math
n_i\equiv b w_* c_i\bmod r,\qquad
|Ln_i+r b u'_i x_*|\le r H^{o(1)}.
```

They are nonzero. Otherwise $`r\mid b`$ and $`|u'_i|\lesssim1`$, contradicting $`C>0`$. Each occurs at most subpower often by real separation and $`(b w_*,r)\le b`$.

The product argument of Rational §3 is unchanged. Indeed a bin at $`(n c_i\bmod r,n u'_i/L)`$ for $`n\asymp L`$ determines $`n n_i\bmod r`$ and places it in an interval of length $`r H^{o(1)}`$ since $`b`$ is subpower. We therefore have subpower multiplicity by divisors. The Fourier values on the resulting samples have exact denominator $`r`$ by the original projection, regardless of $`b`$. Ordinary separation as in §2 and the fourth moment give the same contradiction as in §3 here. Thus $`C=0`$ if $`p=0`$. Now $`f\le\gamma`$ by (5) of the operator chapter if $`f>0`$, and the estimates for $`\xi_0,t`$ follow by the same counting as for $`p>0`$. This proves all the size conclusions.

In particular one may use

```math
C\le3\tau,\quad f\le2\tau,\quad
\xi_0\le5\tau,\quad -\tau\le t\le 11\tau,\quad
v+y+e\le\tau. \tag{12}
```
