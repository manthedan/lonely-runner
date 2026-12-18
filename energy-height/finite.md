# Rational arcs at finite physical resolution

[Main results and proof index](README.md)

We adapt [Rational arcs with a fixed fourth moment](../energy-exponent/rational.md), called *Rational* here. We use an offset-dependent smoothing, an additive large sieve and a character estimate for translations in logarithmic coordinates. In particular we will not need to control fourth moments of periodic tests over the physical interval.

## 1. Parameters

Use the [minor arc chapter](nonrational.md) for $`N,P,\xi,\kappa,\epsilon,H,h,Y,Q,M`$ and the common arcs. Work on a single role with multiplier coefficients $`c_m=\psi(m/M)`$ for a smooth test compactly supported in $`(0,\infty)`$. All estimates allow bounded families with uniform bounds on supports and derivatives of each order, and either sign of the phase. Take

```math
\theta=c/q+u/(NH^2),\qquad q\le H^2\max(1,h)P^\epsilon,\qquad q|u|\le H^3P^\epsilon,
  \qquad (c,q)=1.
```

Separate the labels by $`k=(v,q)`$ and write $`v=kw`$. Decompose in the variable $`c`$ by multiplicative conductor $`r`$, with $`q=kdr`$, exactly as in [Projection, §2](../speed-energy/projection.md). As in Rational, take

```math
u'=hu/(QH),\qquad T=h/k,\qquad Y=Nh.
```

Use dyadic scales $`U\asymp |u'|`$ above one and $`U=1`$ for bounded offsets. Thus

```math
U\ll 1+\frac{H^2 h P^\epsilon}{Qkdr}. \tag{1}
```

The central factor consists of labels divisible by $`q`$ when $`|u'|\le H^\eta`$, with

```math
0<\eta<\min(\kappa/2000,\epsilon/20).
```

The central and noncentral pieces may be treated separately on a band. The estimates use

```math
\frac{kr^2 U}{Y}\ll
  \frac{H^4 \max(1,h)^2 P^{2\epsilon}}{Nh}+\frac{H^5 P^{2\epsilon}}{N}
  \ll P^{2\epsilon-\xi}. \tag{2}
```

Here $`H/P\le h\le H\le P`$, $`N\ge P^{5+\xi}`$, with $`\xi>0`$ and $`0<\epsilon<\min(.01,\xi/20)`$. This calculation allows the full range of common gcds and the different speed scales in a triple.

## 2. Smoothing within the band

Replace the fine mesh of Rational by the following smoothing in $`x=v/Y`$. Fix a real bounded function $`\psi_0`$ supported on $`[-1,1]`$ with integral one and moments of orders $`1`$ through $`J`$ zero. For instance solve for a polynomial there using the invertible Gram matrix of the monomials. Take $`J`$ fixed with $`J\epsilon>10^6`$, and set

```math
\Delta=P^{-\epsilon}/U,\qquad
W=Y\Delta/k,\qquad W\gg P^{\xi-3\epsilon}r^2. \tag{3}
```

At residue $`w\bmod r`$ replace each mass $`f(kw)/N`$ by that mass times the density $`\Delta^{-1}\psi_0((x-kw/Y)/\Delta)`$. This signed smoothing retains support within $`[1/3,2]`$ eventually. Its only use is inside estimates allowing either sign.

For any phase $`e(tx)`$ with $`|t|\ll U`$ the factor added to the Fourier value is $`1+O(P^{-10^6})`$ by Taylor expansion. The phases in the projected operator have this range since the new multiplier divided by its length is bounded. All the projections commute with this smoothing. The replacement is therefore valid for the selected band to more than the precision needed in Rational. The same factor applies when undoing projections on the samples in §3 there. Equivalently one may work with the smoothed input first, then remove the common Fourier factor at each separate real frequency before summing over multipliers. In the short-interval argument on a bounded band one can use the same smoothed density on the whole enlarged bounded interval.

## 3. Projection bounds

Fix dyadic ranges of $`k,r,U`$, writing $`R`$ for the size of $`r`$. At fixed $`k`$ and $`U`$ the smoothing is the same for all the moduli. Apply the exact conductor-$`r`$ projection on the units to the smoothed density, with the additional condition $`e\mid w`$ if specified. Write $`g_{r,e}`$ for the resulting function. Use the statistics

```math
m_{r,e}=\|g_{r,e}\|_1,\qquad
\mathcal P_{r,e}=(r/T)\|g_{r,e}\|_2^2
```

with counting measure times Lebesgue measure. Use stars and subscript $`r,d`$ when imposing $`(w,d)=1`$ instead of $`e\mid w`$. Let $`\mu_{ke}`$ be the number of labels divisible by $`ke`$, divided by $`N`$.
Within the dyadic ranges we will prove, up to subpower factors,

```math
\begin{aligned}
  m^*_{r,d},\ \mathcal P^*_{r,d}&\lesssim\mu_k,\\
  \sum_{k,r}\sup_d\mathcal P^*_{r,d}&\lesssim\mu.
\end{aligned} \tag{4}
```

The $`d`$ in each supremum must be allowed by the arc, or the supremum is taken as zero. The individual bounds follow as in Rational by (3), since each interval contains $`O(W/r)`$ integers of a given residue and the projection has subpower operator norms on the first and supremum norms.

Here is the sampling estimate we need. For distinct points $`\beta_i`$ on the circle separated by at least $`\rho`$ and consecutive integers in an interval $`I`$ of length $`L\ge1`$,

```math
\sum_i\left|\sum_{n\in I} z_n e(n\beta_i)\right|^2
  \ll (L+\rho^{-1})\sum_{n\in I}|z_n|^2. \tag{5}
```

Translate the integers so the frequencies are $`O(L)`$, then bound the value squared at each point by its mean square on a disjoint interval of length $`\rho/2`$ plus the integral of the absolute derivative of the squared modulus on that interval. Summing and using Cauchy and Parseval gives (5). The transposed estimate follows by duality.

Extend a function of exact conductor $`r`$ by zero on the nonunits. Its additive Fourier expansion uses only reduced frequencies of denominator $`r`$. Indeed for each $`p\mid r`$ the sum on every fiber of reduction modulo $`r/p`$ vanishes, including the case of a first power by zero extension. Thus the projection, including the restriction to units and extension by zero, is an orthogonal projection onto a subspace of that additive space.

For a fixed $`x`$ in the real coordinate, put

```math
z_w=\frac{f(kw)}{N\Delta}\mathbf1_{e\mid w}\psi_0((x-kw/Y)/\Delta).
```

The active integers lie in an interval of length $`2W`$. By the preceding inclusion, Parseval and (5),

```math
\sum_{r\asymp R} r\sum_a |g_{r,e}(a,x)|^2
  \le\sum_{r\asymp R}\sum_{b\in U_r}
  \left|\sum_w z_w e(bw/r)\right|^2
  \ll (W+R^2)\sum_w |z_w|^2.
```

Here $`U_r`$ denotes the unit group. Divide by $`T`$, integrate, and use $`W=NT\Delta`$ and (3). This proves $`\sum_r \mathcal P_{r,e}\lesssim\mu_{ke}`$.

Finally expand $`(w,d)=1`$ by Möbius inversion. Apply Cauchy over divisors of $`d`$ and use $`\sum_{k,e}\mu_{ke}\lesssim\mu`$ over the relevant ranges as in Rational. This proves (4).

## 4. Pure projected cubes

The pure cubic estimate for the noncentral part follows from Rational §§2–4. We specify the use of the parameters and the one change in the separation proof.

Work within the dyadic ranges of §3. In [the conductor formula](../speed-energy/projection.md), each projected term, with its rational lift multiplicity, has exactly the old multiplier scale $`L=H a/(Q d)`$, $`a\mid d`$, and prefactor $`\lesssim 1/(Qd)`$. Keep the conductor-one projection only for $`|u'|>H^\eta`$ at this step. The size and total measure estimates leading to (2) of Rational use only $`\sum_{k,r}\sup_d\mathcal P^*_{r,d}\lesssim\mu`$, the individual bounds and the changes of variables above. In particular these estimates have no fourth-moment loss. All index counts and upper bounds on frequencies and measures are smaller than the polynomial cutoffs there. The truncation of the offset range can only decrease the available measure. The smoothing errors are negligible even on summing all terms to these cutoffs. The case of a small threshold in selecting a physical witness uses only $`H^\eta\to\infty`$ as a fixed power.

For the zero exponent case in Rational §3 one reaches many samples of an ordinary exponential sum at frequencies

```math
b/r+t/(Y/k),\qquad (b,r)=1,\quad |t|\ll U.
```

The same within-residue separation and divisor count apply, since the band has a common smoothing and its extra Fourier factor is uniformly $`1+O(P^{-10^6})`$. Distinct reduced fractions, with denominators in the same dyadic range, are separated by $`\gg R^{-2}`$. By (2), $`kU/Y=o(R^{-2})`$. Thus all the samples have separation $`\gg 1/(Y/k)`$ after the stated thinning, exactly what is required to apply the sampled fourth moment of the original input and the energy saving.

The positive exponent case uses the operator estimates and the two path counts in Rational §4, valid for the present densities, bounded ranges of powers of $`H`$ and fixed smooth multiplier tests. The two lines of (4) suffice up to the final case split of that section. For $`0<p<l`$ its positive-kernel argument applies unchanged. The remaining case $`p=l`$ is precisely where the previous proof used the simultaneous bound for the squared first norms. Here we replace that step.

For this paragraph use the exponents in Rational, with $`\xi_0`$ denoting **its** exponent $`\xi`$ (the excess in the number of index triples). In the equality case $`p=l>0`$, its conclusions give $`t=\xi_0`$, $`f=y=0`$, $`C=2l`$, $`m=H^{o(1)}`$, $`D=rU=H^{C+o(1)}`$. There are at least $`H^{\xi_0-o(1)}`$ distinct pairs $`(k,r)`$. If $`r=1`$ throughout, $`m\lesssim\mu_k`$ and divisor counting imply $`\xi_0=0`$, which is impossible by $`m\lesssim (T H^{-\kappa})^{1/4}`$ and $`T=H^{t+o(1)}`$. Otherwise use an index with $`r>1`$ for the following estimate. By (3) in Rational the selected angular mass satisfies

```math
S\delta^2\gtrsim (T/L)H^{l-\xi_0}.
```

On the other hand (6) below and $`\mathcal P\lesssim H^{-\xi_0}`$ give

```math
S\delta^2\lesssim (T/L) H^{3l/4-\xi_0},
```

a contradiction. Here $`S`$ uses counting measure times Lebesgue measure in $`u'`$, so (6) applies directly to the original selected sets.

The conductor-one projection at small offsets, with the central term removed, uses the separate [constant projection bound](../speed-energy/range.md), including the saving from $`\sup_k k\mu_k^2\ll h H^{-\kappa/3}`$. This proves the projected cubic estimate, with a power saving relative to $`\mu`$.

## 5. An estimate from characters

We give an additional bound for the operator used in the mixed square. For $`r>1`$, let $`g`$ have exact conductor $`r`$ at each $`x`$ and support in $`1/3\le x\le2`$. For a fixed smooth test $`\psi`$ compactly supported in $`(0,\infty)`$ put

```math
G(c,t)=\sum_{a\in U_r}\int g(a,x)
  \frac1L\sum_{n\ge1}\psi(n/L)e(nac/r+ntx/L)\,dx,
  \qquad c\in U_r,\qquad L\gg1.
```

Thus $`t`$ here is the actual real offset $`u'`$, before dividing by $`U`$. In the notation $`\mathcal P=(r/T)\|g\|_2^2`$ we claim

```math
\sum_{c\in U_r}\int_{|t|\le U}|G(c,t)|^2\,dt
  \lesssim \frac{T\mathcal P}{L}\ (rU)^{3/8}. \tag{6}
```

All lengths and moduli are within fixed powers of $`P`$.

Expand the input in the orthonormal multiplicative character basis for counting measure on $`U_r`$. Only primitive characters occur, since the conductor is exact. On a character $`\chi`$ the matrix with entries $`e(nac/r)`$ acts by taking the conjugate character times $`\overline{\chi(n)}\tau(\chi)`$, with $`\chi(n)=0`$ on nonunits and $`|\tau(\chi)|=\sqrt r`$. For completeness, the vanishing follows by averaging on a proper reduction when $`n`$ is a nonunit. On units change variables in the character sum, and summing its squared magnitude over all residues by Parseval gives $`|\tau(\chi)|^2=r`$.

For one primitive character let $`f(x)`$ be its coefficient in the expansion of $`g`$ and write $`\widehat f(v)=\int f(x)e(vx)\,dx`$. Treat $`t>0`$, with the opposite sign handled by conjugation. Choose a fixed smooth cutoff $`\Psi`$ on $`[0,\infty)`$ which equals one on the support of $`\psi`$ and below, vanishing above a larger constant. Set

```math
h_0(y)=e^{y/2}\Psi(e^y/U)\widehat f(e^y).
```

The change $`t=e^y`$ with the factor $`e^{y/2}`$ is an isometry of the respective $`L^2`$ spaces. By Plancherel and bounded support of $`f`$ we have $`\|h_0\|_2\ll\|f\|_2`$, and $`\|h_0^{(j)}\|_2\ll_j U^j\|f\|_2`$ for every fixed nonnegative integer $`j`$. Indeed each derivative falling on $`\widehat f`$ introduces a factor $`e^y\ll U`$ and differentiating that transform inserts a bounded factor $`2\pi i x`$ in the integral.

For $`0<t\le U`$ the transformed output, apart from the factor $`\tau(\chi)/L`$, is a sum of translates $`h_0(y+\log(n/L))`$ with weights $`\overline{\chi(n)}(n/L)^{-1/2}\psi(n/L)`$. Bound its norm by that on the full line. The resulting Fourier multiplier, up to choice of sign, is

```math
M(v)=\sum_{n\ge1}\overline{\chi(n)}\psi(n/L)(n/L)^{-1/2+iv}.
```

For every fixed $`\epsilon_1>0`$ it satisfies

```math
|M(v)|\ll_{\epsilon_1,\psi}
\sqrt L\,(r(1+|v|))^{3/16+\epsilon_1}.
```

To see this, Mellin invert the fixed test $`x^{-1/2}\psi(x)`$ to the right of one. The Dirichlet series is $`L(s-iv,\overline\chi)`$, times the separate scale factor $`L^{s-iv}`$ with $`L`$ the multiplier length. Shift the integral to real part $`1/2`$. There is no pole since $`\chi`$ is nonprincipal, and the rapidly decreasing Mellin transform absorbs polynomial growth. For this contour shift even the bound from partial summation and periodicity suffices. On the new line use [Heath-Brown's hybrid bound, as given in Kerr, Theorem 2](https://arxiv.org/pdf/1309.6389#page=3), which gives exponent $`3/16+\epsilon_1`$ in conductor times $`1+|\operatorname{Im}(s-iv)|`$ for absolute imaginary part at least one. The result for negative heights follows by conjugation. For heights of absolute value at most one the same estimate follows by partial summation on dyadic intervals up to $`r^2`$ using the [ordinary Burgess bound, equation (1), parameter two](https://arxiv.org/pdf/2010.09530#page=1), and by the period bound on the remaining tail. The logarithm is absorbed by first using a smaller $`\epsilon_1`$. Both results allow arbitrary composite conductors.

For $`\epsilon_1<1/4`$ we can bound the square of this multiplier by a constant times $`L(rU)^{3/8+2\epsilon_1}(1+v^2/U^2)`$. Plancherel and the bounds on $`h_0,h_0'`$ apply. Restore the square of the Gauss factor divided by $`L^2`$ and sum over the orthogonal characters. As $`r,U`$ have polynomial size and $`\epsilon_1`$ can be arbitrarily small, this proves (6).

## 6. The mixed square

As in Rational §5, the central factor has parameters $`h',Q'`$ and mass $`\mu'_q`$ on labels divisible by $`q`$, divided by $`N`$. Take

```math
y_*=kr/h',\qquad \lambda=Q'h/(Qh').
```

The real offset of the other factor is confined to $`|u'|\le H^\eta\lambda`$. Thus a contributing band has $`U\ll\max(1,H^\eta\lambda)`$. For its projected square we use $`m,\mathcal P`$ with the star condition of §3. The near-zero conductor-one remainder has already been treated by the [mixed estimate for the constant projection](../speed-energy/range.md). The other terms use the following estimates.

In each range sum over $`d`$ using $`\sum_d\mu'_{kdr}\lesssim b_{kr}=\mu'_{kr}`$, taking suprema in the two projected norms. Write $`B=\max b_{kr}`$ in that range. In particular

```math
\sum b_{kr}\lesssim\mu,\qquad B\ll \min(1,1/y_*).
```

Use the two bounds in Rational §5 prior to (10). Put

```math
s=\min\{\sqrt{U/\lambda},\sqrt{\lambda/U}\}.
```

Before the central mass and a factor $`H^\eta`$, the cost is at most a subpower multiple of either of

```math
y_*m^2,\qquad \mathcal P+
  s\sqrt{\frac{y_*}{QQ'}}T^{-1/4}m^{3/2}\mathcal P^{1/4}. \tag{7}
```

Indeed $`\min(1,\lambda/U)\sqrt U=s\sqrt\lambda`$, so this retains the factors discarded in that estimate. For $`U=1`$ the short-interval estimate there applies to our smoothed density and its bounded support.

When $`y_*\le H^{-\kappa/8}`$ sum the first option against $`b_{kr}`$ using $`m\lesssim1`$. Otherwise the term in $`\mathcal P`$ costs $`\lesssim B\mu`$, with $`B\ll H^{-7\kappa/32}`$ by [the energy bound for multiples](../speed-energy/range.md).

In this latter range first take $`r=1`$. Then $`\sum_k m^2\lesssim \mu\min(1,T)`$ by $`m\lesssim \mu_k\ll\min(1,T)`$ and divisor counting. Hölder and (4) give

```math
\sum_k b_{k1} m^{3/2}\mathcal P^{1/4}
  \lesssim B\mu\min(1,T)^{3/4}.
```

Thus the second option in (7) costs $`\lesssim \mu B(1+\sqrt{y_*})`$, which saves a power since $`B y_*\ll1`$.

For $`r>1`$ use the weights inside Hölder, obtaining

```math
\sum_{k,r} b_{kr}m^{3/2}\mathcal P^{1/4}
  \le \left(\sum_{k,r} b_{kr} m^2\right)^{3/4}
  \left(\sum_{k,r} b_{kr}\mathcal P\right)^{1/4}
  \lesssim \mu B^{1/4}.
```

Since $`s^4\le\lambda/U`$ and $`\lambda/T=y_*Q'/(rQ)`$, the square-root term of (7) after summation costs $`\lesssim\mu A`$ with

```math
A=B^{1/4}y_*^{3/4}(RU)^{-1/4}.
```

Throughout a dyadic range take representative values of $`y_*,T`$ up to bounded factors.

Alternatively apply (6), enlarging to the full band if necessary. The lifting and measure factor for each square in [the mixed calculation](../speed-energy/range.md#4-a-mixed-square-estimate) is $`kH/(Qdh)`$ up to subpowers. Since $`T=h/k`$ and $`L\ge H/(Qd)`$, after including the central weight $`\lesssim\mu'_q/Q'`$ and summing using (4), the whole square costs $`\lesssim\mu C`$ with $`C=B(RU)^{3/8}`$. Now

```math
\min(A,C)\le A^{3/5} C^{2/5}
  = B^{11/20} y_*^{9/20}\ll B^{1/10}.
```

Even allowing the extra term in (7), the resulting bound saves a fixed power. The savings absorb $`H^\eta`$ and the dyadic summations. This proves the mixed square estimate.
