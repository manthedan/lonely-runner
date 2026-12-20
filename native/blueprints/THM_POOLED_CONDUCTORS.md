# THM_POOLED_CONDUCTORS

[THM_POOLED_CONDUCTORS](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_POOLED_CONDUCTORS]. Use $`\lesssim,\gtrsim,\asymp_*`$ for allowed uniform $`N^{o(1)}`$ losses. Take polynomial $`Y,D,X\ge1`$, $`H(t)=\sum_{|m|\le X}h_m e(mt)`$ with $`e(t)=\exp(2\pi i t)`$. Write

```math
S_v(\chi)=\sum_{n\bmod v} H(n/v)\chi(n),\qquad
I_v(\chi)=\sum_{D\le r<2D}\chi(r).
```

Characters vanish on nonunits. Pool the same $`H`$ across all denominators $`v\asymp_*Y`$. For polynomial $`F\ge2`$,

```math
\sum_{v\asymp_*Y}\frac1{\varphi(v)}
\sum_{\substack{\chi\bmod v\\1<\operatorname{cond}\chi\le F}}
|S_v(\chi)I_v(\chi)|^2
  \lesssim (YF+XD)D\sum_{m\ne0}|h_m|^2. \tag{1}
```

In sums with $`\asymp_*`$ fix the subpower envelope in advance. No coprimality is imposed between the conductor and its complementary divisor.

Step 2 [uses Step 1]. Write $`v=fb`$ where $`\chi`$ is induced by primitive $`\chi_0\bmod f`$, $`f>1`$. Then

```math
S_v(\chi)=\tau(\chi_0)\sum_{d\mid b}\mu(d)\chi_0(d)\frac bd
\sum_{m\ne0}h_{mb/d}\overline{\chi_0(m)},\qquad
I_v(\chi)=\sum_{c\mid b}\mu(c)\chi_0(c)\sum_{D/c\le r<2D/c}\chi_0(r).
```

Indeed, after inclusion-exclusion, fold the $`n=d n'`$ sum by $`n'\bmod f`$; only frequencies divisible by $`b/d`$ survive. The finite Fourier transform of $`\chi_0`$ with positive sign at $`m`$ is $`\tau(\chi_0)\overline{\chi_0(m)}`$. This holds by permutation on units, and otherwise the sum vanishes by scaling by a unit trivial modulo $`f/(f,m)`$ on which $`\chi_0`$ is nontrivial, using primitivity and surjectivity of reduction on units. Plancherel gives $`|\tau(\chi_0)|=\sqrt f`$.

Step 3 [uses Step 2]. For coefficients supported on $`|n|\le L`$,

```math
\sum_{f\le R}\sum_{\chi_0\bmod f}^{*}\left|\sum_n a_n\chi_0(n)\right|^2
  \ll (R^2+L)\sum_n|a_n|^2,
```

where the star requires primitive characters. Indeed by Step 2 and orthogonality over all characters at each $`f`$, the left side is at most the sum of $`|\sum_n a_n e(nt)|^2`$ over reduced $`t=j/f`$. They are $`R^{-2}`$ separated. Bound each value by its mean on a disjoint interval of length $`R^{-2}/2`$ plus the integral of the absolute derivative of the squared modulus there. Use Cauchy and Parseval.

Step 4 [uses Steps 2–3]. Restrict to a dyadic band $`f\asymp R\lesssim F`$, so $`b\asymp_*Y/R`$. Apply Cauchy over $`d,c\mid b`$, losing subpowers. Use the conjugated inner interval in the product with the frequency sum. After merging equal nonzero products $`n=mr`$, the coefficients have squared norm
$`\lesssim (D/c)\sum_{m\ne0}|h_{mb/d}|^2`$
by the divisor bound. Empty intervals cost nothing. Step 3 bounds this band by

```math
\lesssim D\sum_{b\asymp_* Y/R}\sum_{c,d\mid b}
  \frac{b}{c d^2}\left(R^2+\frac{XD d}{bc}\right)
\sum_{m\ne0}|h_{mb/d}|^2.
```

For the first term use $`bR^2\lesssim YR`$. Each nonzero frequency allows subpower choices of $`b/d`$, then $`\sum d^{-2}\ll1`$ and $`\sum_{c\mid b}1/c\lesssim1`$. For the second term use $`\sum d^{-1}\lesssim1`$ up to polynomial size. Summing the bands proves (1).

## Application to angular samples

Step 5 [uses THM_CONTACT_ENERGY, THM_AMPLITUDE_DESCENT]. In each character alternative of Contact Energy, Prime Normal Sample, Transverse Sample and Amplitude Descent the following stronger requirements can be imposed, simultaneously with the earlier conclusion. Use the original sample parameters $`T,A,W`$, $`Y`$ the label height **after** the common divisions preceding the return test, and $`D=D_*`$ the common interval length from that test. Thus $`Y=NH`$ in [Contact Energy](THM_CONTACT_ENERGY.md) Step 1, and $`Y=Nh/(gG)`$, $`W=h`$, $`D\asymp_*Q=T/N^\gamma`$ in [Prime Normal Sample](THM_PRIME_NORMAL_SAMPLE.md) Steps 7–10. Set

```math
X=YW,\quad \sigma=1/(TA^2),\quad K=X\sigma,\quad J=KT/N,\qquad T=NA/W.
```

For some fixed $`\xi>0`$, on $`\gtrsim N`$ distinct label moduli $`v\asymp_*Y`$ (after a further common subpower division), each has at least

```math
N^\xi\,Y/(JD)=N^\xi A T/D
```

characters of conductor at least $`N^{1+\xi}A`$ with

```math
|I_v(\chi)|\ge N^\xi\sqrt D,\qquad |S_v(\chi)|\ge N^\xi\sqrt J.
```

Here one common nonnegative $`H`$ has degree $`\lesssim X`$, supremum $`\lesssim1`$ and $`\int H^2\lesssim\sigma`$. In particular $`\gtrsim N^{2+\xi}A/Y`$ **distinct primitive conductors** are required, hence in Amplitude Descent at least $`\gtrsim N^{1+\xi}/P`$ with $`P=h/(A g)`$. One may decrease the exponent in the earlier conductor count if needed.

Step 6 [uses THM_CONTACT_ENERGY Steps 3–9, THM_LIFT_TAIL]. Fix the sample and the returned system of those steps as used to derive (3) there. This includes the direct use in Prime Normal Sample Step 10 with the indicated scales. The returned system provides an energy gain by a fixed power for the residue sets of chosen hits. We specify how to retain this gain after pooling the test. Let $`\mathcal B`$ be the $`\lesssim K`$ cells of mesh $`\asymp1/X`$ meeting the original good-time set at these scales, using the raw tail as in Contact Energy Step 3. Every participating fraction $`n/v`$ before the final subpower division is within $`U/X`$ of one of their representatives for some common $`1\le U\lesssim1`$.

Step 7 [uses Step 6]. Take as $`H`$ the sum over representatives $`t`$ of

```math
4 s^{-2}\left|\sum_{j=1}^s e(j(\,\cdot-t))\right|^2,\qquad
s=\lfloor X/(8U)\rfloor.
```

This is at least one on those fractions. Spacing and quadratic decay give $`\sup H\lesssim1`$, and integration gives $`\int H\lesssim\sigma`$. For each fixed integer subpower $`l`$ consider the distinct labels divided by $`l`$ when integral, denoted by $`v`$. Then

```math
\sum_v\ \sum_{(n,v)=1,\ n\bmod v} H(n/v)\lesssim KT. \tag{2}
```

Indeed for $`u\ge1`$ polynomial count reduced fractions within $`uU/X`$ of representatives, with repetitions over the representatives. For each such incidence the entire representative cell has a hit of that reduced label at width $`\lesssim u/W`$ with distinct center among the reduced fractions there. Union cells have measure $`\lesssim\sigma`$. The integral of the number of these hits over the cells is $`\lesssim\sigma Tu`$: levels above $`Tu`$ times any fixed small power are bounded by the raw tail $`\lesssim (Nu/W)^2/L^3`$ at level $`L`$ by distinctness, and $`\sigma T^3=(N/W)^2`$. This gives count $`\lesssim KTu`$. Sum with weights $`u^{-2}`$ over dyadic $`u`$.

Step 8 [uses Steps 6–7]. Exclude from the original labels all those where the inner sum of (2) exceeds $`J`$ by a fixed power for any allowed final division. By (2) these are a power-small sublist even summed over the subpower possibilities. This deletion is permitted by Contact Energy Step 8; apply its arbitrary-sublist conclusion with this fixed threshold and then let it decrease slowly. Thus the retained inner sums are $`\lesssim J`$. Each fraction used in Contact Energy Step 9 after division by the numerator gcd is unchanged as a real fraction. By nonnegativity, $`H`$ therefore majorizes all its corresponding residue indicators.

Step 9 [uses Steps 5–8]. Consequently for some $`\rho>0`$ and $`\gtrsim N`$ moduli $`v`$ individually, by character orthogonality and Contact Energy (3),

```math
\frac1{\varphi(v)}\sum_\chi |I_v(\chi)S_v(\chi)|^2\ge JD N^\rho.
```

The principal term costs $`\lesssim J^2D^2/Y=o(JD)`$ since $`JD/Y=D/(TA)`$ saves a power. Also the individual averages of the two squares are $`\lesssim D`$ and $`\lesssim J`$ by orthogonality, $`D\lesssim T\le N\lesssim Y`$ and the retained bound in (2). Thus either small-correlation test $`|I_v|\le \sqrt D N^\xi`$ or $`|S_v|\le\sqrt J N^\xi`$ costs at most $`\lesssim JD N^{2\xi}`$.

Step 10 [uses Steps 1–5,9]. Choose $`0<\xi<\rho/5`$. By (1) the total cost of nonprincipal conductors below $`N^{1+\xi}A`$ is

```math
\lesssim D\sigma(YN^{1+\xi}A+XD)\lesssim NJD N^\xi
```

since $`NJ=X\sigma T`$ and $`WT=NA`$. Hence on all but a power-small fraction of the indicated moduli these conductors cost at most $`JD N^{3\xi}`$. Each remaining character contributes $`\lesssim J^2D^2/Y`$ by (2). This proves both the count and correlations in Step 5. Each such conductor divides $`\lesssim Y/(N^{1+\xi}A)`$ possible moduli. The two remaining alternative statements follow because Transverse Sample Step 5 and Amplitude Descent Step 15 use this same Prime Normal Sample test with the same $`Q`$.
