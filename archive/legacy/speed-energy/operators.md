# A two-sided estimate for a trigonometric sum

[Main results and proof index](README.md)

Use the conventions of [hybrid.md](hybrid.md). The physical space consists of $`(a,x)`$ with $`a`$ a unit mod $`s`$ and $`x`$ in a fixed compact subinterval of $`(0,\infty)`$. Measures and $`L^p`$ norms on this space use ordinary counting and real Lebesgue measure. Take an integrable density $`g`$ of either sign and put

```math
m=\|g\|_1,\qquad P=\frac{s}{T}\|g\|_2^2
```

where $`T>0`$ is a normalization. Use a smooth compactly supported $`\psi`$ on $`(0,\infty)`$, and form

```math
G(c,t)=\sum_a\int g(a,x)\frac1L\sum_{h\ge1}\psi(h/L)
e(h a c/s+h U t x/L)\,dx ,\qquad D=sU. \tag{1}
```

Here $`e(y)=e^{2\pi i y}`$, $`c`$ ranges over units mod $`s`$, $`U\ge1`$, and $`t`$ ranges over another fixed compact subinterval of $`(0,\infty)`$, or its negative. For $`U=1`$, $`t`$ can instead range over a fixed bounded interval including zero. We allow $`s=1`$ only for $`U\ge H^\eta`$ with some fixed $`\eta>0`$. As usual $`L\gg1`$ and all scales are bounded above by fixed powers of $`H`$. In the estimates for $`s=1`$, errors smaller than any fixed negative power may be added whenever the sizes of the inputs are polynomially bounded.

### The estimates

For a set $`\mathcal C`$ of $`S`$ points $`(c,t)`$ with separation $`\gg1/U`$ in $`t`$ within each residue, where $`|G|\ge\delta`$, one has

```math
S\delta^2\lesssim \frac{PT}{L}
  \left(1+\frac{S^{3/4}}{D^{1/4}}\right). \tag{2}
```

There is also the integral estimate

```math
\sum_{c} U\int |G(c,t)|^2\,dt
  \lesssim \frac{T}{L}
  \left[P+m^{3/2}P^{1/4}\frac{\sqrt D}{T^{3/4}}\right]. \tag{3}
```

To prove (2), sum the values over the test set with phases and apply Cauchy in $`(a,x)`$, using a smooth nonnegative majorant of the real interval supported away from zero. Enlarge the sum on $`a`$ to **all nonzero residues**, even nonunits, when $`s>1`$. Expanding the square gives the kernel (3) in [the smooth estimate](hybrid.md) with the stated subtraction, multiplied by $`s/L^2`$. When $`U=1`$ the $`t_i`$ may be zero or negative. In this case use the ordinary congruence lattice without the real coordinate in the norm, since all the real frequencies are bounded. The discrepancy after removing the zero residue follows by the same cell comparison. In the absolute-value bounds using [the smooth estimate](hybrid.md), including those below, one may then replace every angular $`t_i`$ by $`1`$ and drop the real test. There are only $`O(1)`$ points per residue when $`U=1`$, and the relaxed test with $`t_i=1`$ and a sufficiently large fixed tolerance contains every multiplier pair under consideration. For $`s=1`$ take the whole sum. By (4) and (1) there we get (2).

For (3), enlarge $`c`$ to all nonzero residues for $`s>1`$, and use a smooth majorant of the $`t`$-interval. Expand and apply the smooth kernel bound with the roles of the angular and physical spaces reversed. For $`U=1`$ the real majorant need not avoid zero, since only the subtracted estimate is used. The factor is $`sU/L=D/L`$ times the weighted inverse length sum for the measure $`|g(a,x)|\,dx`$. Group into bins of length $`1/U`$. The sum of squared masses of the bins is at most $`PT/D`$ by Cauchy. Thus (2) of [the smooth estimate](hybrid.md) gives (3).

Two more estimates are useful. We have $`\sup |G|\ll m`$, and

```math
\sum_c U\int |G(c,t)|\,dt\lesssim mD/L. \tag{4}
```

For the latter, fix $`(a,x)`$. By Poisson summation the absolute value of the inner average in (1) is at most a constant times

```math
\sum_{j\in\mathbb Z}(1+|L(j+a c/s)+U t x|)^{-3}.
```

Enlarge the $`c`$ sum to all residues after using that $`a`$ is a unit, and bound each integral in $`Ut`$ by a constant. The possible $`j+a c/s`$ form a mesh $`1/s`$. For $`s>1`$ none is zero before enlargement. If $`D/L`$ is small, omit zero and use the decay to get $`O((D/L)^3)`$. For $`s=1`$ and $`D/L`$ small, zero contributes $`O_A(U^{-A})`$ for arbitrary $`A`$ by the decay and the support away from zero. For all other ranges the number of nearby mesh points is $`O(D/L)`$ and the tails are bounded by the same order.

### Bounds using all residues

There are two other useful inequalities. Let $`J_{\mathrm{ang}}`$ be the count in [Paths](paths.md) for the $`S`$ angular samples with multipliers comparable to $`L`$, taking the same sign of $`t`$ in a band away from zero. For $`U=1`$ replace the bounded real coordinates by one, enlarging the implied constant in the tolerance. For the physical sample use the bins above, with masses $`\lambda_i`$ of $`|g|`$. Define $`J_{\mathrm{phys}}^{\lambda}`$ using their centers as points, with weight $`\lambda_i\lambda_j`$ on each match. We can start the bins at the positive lower endpoint of the support and extend the density by zero. Then

```math
S^2\delta^2\lesssim PT J_{\mathrm{ang}}/L^2,\qquad
\sum_c U\int |G(c,t)|^2\,dt \lesssim D J_{\mathrm{phys}}^\lambda/L^2 \tag{5}
```

up to errors smaller than any required fixed negative power for inputs of polynomial size. In both squares enlarge to **all** residues including zero. Expanding and taking absolute values leaves congruences by orthogonality, and a rapidly decreasing real Fourier weight evaluated at the scaled difference of the products. For (2) the factor is $`s\|g\|_2^2/L^2=PT/L^2`$ after Cauchy, and the integral uses the factor $`sU/L^2`$. Replacing physical coordinates by bin centers costs a bounded enlargement of tolerance. For any fixed $`\epsilon>0`$, terms with $`U`$ times the real difference larger than $`LH^\epsilon`$ contribute less than any prescribed negative power by taking enough derivatives. We can let $`\epsilon`$ tend to zero sufficiently slowly in the sequence. These bounds permit arbitrary weights of size $`H^{o(1)}`$ on the multipliers.

## Excluding saturation by a positive kernel

Suppose $`L\to\infty`$ is a positive power of $`H`$ up to subpower factors. Fix $`0<\rho<1`$ and assume

```math
S=L^{1+\rho+o(1)},\quad D=L^{3-\rho+o(1)},\quad
T=L^{2-2\rho+o(1)},\qquad m,P\lesssim1.
```

Then it is impossible that $`|G|\ge L^{-\rho-o(1)}`$ on a separated set of $`S`$ points as above.

To prove this take $`0<a<\min(\rho/2,1-\rho)`$ and an integer $`W\asymp L^a`$. The inner kernel in (1), written at phase $`y`$, is bounded by

```math
C_B(1+L\|y\|)^{-B}.
```

For any sufficiently small fixed $`\epsilon>0`$ its part with $`\|y\|>L^{-1+\epsilon}`$ is negligible by choosing $`B`$ large. On the remaining set, **every** integer $`n\in[W,2W]`$ satisfies

```math
\left|\frac1J\sum_{l=1}^{J} e(ln y)\right|^2\gg1,\qquad
J=\lfloor L^{1-\epsilon}/(100W)\rfloor.
```

Indeed $`J\|ny\|\le1/50`$. Thus, replacing the density by $`|g|`$, we can majorize the absolute inner kernel by a constant times the average over these $`n`$ of the displayed **nonnegative** trigonometric polynomials, with negligible error. The constant Fourier term $`1/J`$ is negligible for the assumed lower bound since $`\rho+a<1`$. Every other multiplier has size at most $`L`$ and is a product of $`n`$ and a nonzero integer of absolute value $`<J`$. Its coefficient is at most $`L^{-1+\epsilon+o(1)}`$ by divisor counting.

Let $`\epsilon`$ tend to zero sufficiently slowly. Split nonconstant multipliers by sign and dyadic scales $`X\ll L`$. One piece, summed over all the samples with the density $`|g|`$, has absolute value at least $`S L^{-\rho-o(1)}`$. In the angular Cauchy expansion (5), the coefficients are at most $`L^{-1+o(1)}`$ and the real tolerance numerator is still $`L^{1+o(1)}`$. Thus

```math
S^2 L^{-2\rho-o(1)}
  \le PT L^{-2+o(1)} J_X^{\mathrm{factored,relaxed}}.
```

Count only multipliers with the above factorizations in $`J_X^{\mathrm{factored,relaxed}}`$, taking absolute values on a fixed sign piece. For the rest of this proof use $`M=S`$, $`\alpha=a`$, $`X=L^{x+o(1)}`$ on a subsequence and take logarithms to base $`L`$. The preceding display yields

```math
\frac{J_X^{\mathrm{factored,relaxed}}}{LM}\ge L^{\rho-o(1)}.
\tag{D}
```

Here $`M`$ is the angular sample size and the real tolerance is $`L^{1+o(1)}/U`$. One can take absolute values of the multipliers on a single sign piece. For $`U=1`$ use the same bounded-multiplicity replacement as in the discussion following (3).

First drop factorization. Apply (C) of [Paths](paths.md) with $`Y=L`$ and $`d=1-x`$. The exponent permitted by (A) on a contributing class is at most

```math
\max(0,\ \rho-(1-x)/2,\ x-2+2\rho).
```

For $`x<1`$ this is strictly below $`\rho`$. Hence $`X=L^{1+o(1)}`$, and both factors have sizes $`L^{\alpha+o(1)}`$, $`L^{1-\alpha+o(1)}`$.

Next choose a contributing $`g=(x_1,s)=(x_2,s)`$ for the two actual multipliers $`x_1,x_2`$. There are only subpower many possibilities. One may forget their factorizations for this part since multiplicities cost only divisor losses. In the proof of [Paths](paths.md) (1), $`h=(\gcd(x_1,x_2),s)=g`$. Applying that proof just to this subfamily leaves $`Q\ll X/g`$, hence $`r\le1-\lim\log_L g`$. In fact $`r=1`$ is necessary. If $`r\le C/3`$, then $`m_*\ge2\rho+C/3>1+\rho`$. Otherwise $`n=2`$ gives $`1+\rho\ge2\rho+C-2r`$, or $`r\ge1`$. Thus $`g=L^{o(1)}`$.

Divide by $`g`$ and pass to units modulo $`s/g`$. For a factorization $`x_1=uv`$ distribute $`g=g_1 g_2`$ with $`g_1\mid u`$, $`g_2\mid v`$. The quotients are both units modulo $`s/g`$. There are subpower many splits. After the division the real tolerance and the point multiplicity within a residue have changed by at most subpower factors. Such multiplicity can be handled by coloring the lifts and using Cauchy as in (C). The class sizes can only decrease, which preserves both upper bounds below. Equivalently we may thin by coloring the subpower multiplicities in each real bin, using the triangle inequality for the convolution norm below.

For a dyadic product $`x_1\in[X,2X]`$, the two factor intervals after division can be enlarged to all units with

```math
W/g_1\le u/g_1\le 2W/g_1,\qquad
X/(2Wg_2)\le v/g_2\le 2X/(Wg_2).
```

Thus each squared interval will have a fixed bound on its endpoint ratio.

Take the following smoothing on $`(\mathbb Z/(s/g))^\times\times\mathbb R`$. Let $`F`$ be the sum of point masses at the reduced residues and $`\log|t_i|`$ (using the replacement by one at $`U=1`$) convolved in the real direction with an $`L^2`$-normalized interval of sufficiently large width $`C_0(L/X)L^{o(1)}/U`$, taking the subpower enlargement from the match condition and $`C_0`$ large enough that the log distance of matching products is at most half this width. Let $`P_1,P_2`$ be counting measures at the two positive factor intervals of units with their logarithmic coordinates. The integral of the product of two translated interval functions is bounded below by a positive constant for matching products. The square norm of the sum of the convolutions over the possible splits therefore majorizes the required count up to constants. Cauchy over splits reduces to one split with subpower loss. For that split,

```math
\|F*P_1*P_2\|_2^2
\ \le\ \|F*P_1*P_1\|_2\,\|F*P_2*P_2\|_2.
```

This is Cauchy on the Fourier side against $`|\widehat F|^2`$. On the right the squared norms are bounded by the ordinary counts at sizes $`L^{2\alpha+o(1)}`$ and $`L^{2-2\alpha+o(1)}`$ with subpower losses, by the divisor bound for products. Overlapping logarithmic intervals imply the corresponding real distance tests by the mean value theorem.

After division by the respective interval sizes and $`M`$, the first squared norm has upper limiting exponent **strictly below** $`2\alpha`$ by (B), since $`1+\rho<3-\rho`$. If a limsup attained $`2\alpha`$, the path lemma on that subsequence would give the forbidden equality. The second has exponent at most

```math
\max(0,\rho,2\rho-2\alpha)=2\rho-2\alpha
```

by (A). The geometric mean of the two normalizing lengths is $`L^{1+o(1)}`$. Thus the exponent in (D) is strictly below $`\rho`$, a contradiction. This proves the required factored gain using just the two squared factor intervals.
