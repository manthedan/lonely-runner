# From the multiplier estimate to hits

[Main theorem](README.md#1-theorem)

## 1. The speed scales and the gcd

Assume the hypotheses of Theorem 1. Use $`\lesssim`$ as in [the cubic estimate](residual.md#1-hypotheses) for subpower losses in $`H`$. Partition the original speeds into dyadic intervals $`(N B/2,N B]`$ descending from $`B=H`$. For each triple of intervals relabel the roles so that $`B_1\ge B_2\ge B_3`$ and write

```math
v_i=g w_i,\qquad g=(v_1,v_2,v_3),\qquad
h_i=B_i/g,\quad h=h_1,\quad
x_i=\frac{w_i}{Nh}\in(h_i/(2h),h_i/h].
```

For a bounded nonnegative compactly supported function $`\Phi`$ on $`\mathbb R^3`$ put

```math
K_{\mathbf x}(\mathbf a)=
  \int_{\mathbb R}\Phi\left(\frac{\mathbf x\times\mathbf a}{|\mathbf x|^2}
  +s\mathbf x\right)\,ds.
```

With $`\Phi`$ the indicator of $`[-1,1]^3`$, the hit probability at distinct centers for this ordered speed triple equals

```math
\frac1{N^2 h}
\sum_{\substack{\mathbf A\in\mathbb Z^3,\quad
\mathbf A\cdot\mathbf w=0\\ A_1 A_2 A_3\ne0}}
K_{\mathbf x}(\mathbf A/h). \tag{3}
```

This is the [integer determinant identity](../speed-energy/README.md#2-an-exact-triple-identity). Briefly $`\mathbf A=\mathbf w\times\mathbf n`$ runs through the integral orthogonal lattice as $`\mathbf n`$ runs over numerator vectors modulo $`\mathbb Z\mathbf w`$, since $`\mathbf w`$ is primitive. Each class has $`g`$ lifts modulo $`\mathbb Z\mathbf v`$. The error vector $`N(t\mathbf v-\mathbf n)`$ traces the indicated line at parameter rate $`N^2 g h`$. Distinctness of centers requires exactly the three nonzero coordinates. The identity also works for repeated speeds. For the same kernel with general $`\Phi`$, the plane-to-space change of variables gives

```math
\frac1{|\mathbf x|}\int_{\mathbf x^\perp}
K_{\mathbf x}(\mathbf a)\,d\mathcal H^2(\mathbf a)
  =\int_{\mathbb R^3}\Phi. \tag{4}
```

For integers $`n\ge1`$ write $`\rho_n=N^{-1}\#\{v\in V:n\mid v\}`$. We have

```math
\sum_{g,d}\rho_{gd}\lesssim1 \tag{5}
```

by the divisor bound. In particular all estimates with a power saving times $`\rho_{gd}`$ can be summed over both $`g`$ and $`d`$ and the logarithmically many dyadic scales. If some position $`i`$ is restricted to a multiple of $`q`$ after division by $`g`$, write

```math
\mu_{i,q}=N^{-1}
\#\{v\in V\cap(NB_i/2,NB_i]:g q\mid v\}.
```

Uniformly

```math
\mu_{i,q}\le\min(\rho_g,h_i/q),\qquad
\mu_{i,q}^4\le 2 H^{-\kappa}h_i/q,\qquad
\sum_q\mu_{i,q}\lesssim \rho_g. \tag{6}
```

The second bound uses Cauchy–Schwarz on the sumset after division by $`g q`$.

Discard the cases $`h<H^{\kappa/8}`$. Their expected triple count is negligible. Indeed (3) has kernel bounded by a constant using $`x_1\ge1/2`$, and on the plane its support requires $`|\mathbf A|\ll h`$. Put $`n_g=\rho_g N`$ and let $`E_g`$ be the energy of the $`n_g`$ multiples of $`g`$ in $`V`$. For each fixed $`\mathbf A`$ with nonzero entries the number of solutions is at most $`\sqrt{n_g E_g}`$. Apply Cauchy–Schwarz to the counts of the possible sums of the first two terms at each third label, then to the difference counts on the first two terms. Both dilated sets have energy at most $`E_g`$. Consequently the cost at these scales, summed over $`g`$, is

```math
\ll H^{\kappa/4}N^{-2}\sum_g\sqrt{n_g E_g}
  \lesssim H^{-\kappa/4}
```

by divisors and Cauchy–Schwarz. Also the number of ordered triples of speeds in this range is $`o(N^3)`$, since $`\mu_{1,1}\ll H^{-7\kappa/32}`$ there and we can sum $`\rho_g`$ on the second role.

## 2. Smooth tensors

For the rest take $`h\ge H^{\kappa/8}`$. Fix any small $`\lambda>0`$ and sandwich the cube indicator by smooth compactly supported functions $`\Phi^\pm`$ with integrals $`8+O(\lambda)`$ and supports in a fixed cube. Use the corresponding kernels in (3). We may multiply each by a fixed smooth compact cutoff in $`\mathbf a`$ equal to one for all relevant $`\mathbf a`$ on the plane. These kernels are continuous on the resulting compact product, including $`x_2=0`$ or $`x_3=0`$, since $`x_1\ge1/2`$ bounds the integration interval uniformly.

Approximate from above and below by finite sums of tensors

```math
\prod_i f_i(x_i)\psi_i(A_i/h)
```

with $`f_i`$ polynomials and $`\psi_i`$ smooth of fixed compact support. Polynomial approximation on a slightly enlarged compact set, adding or subtracting a uniform error at most $`\lambda`$ before multiplying by a smooth product cutoff, suffices. Choose the upper test for $`\Phi^+`$ and the lower test for $`\Phi^-`$. Both plane integrals in (4) after these tensor replacements still give $`8+O(\lambda)`$, uniformly in $`\mathbf x`$.

For each tensor take a smooth dyadic partition on each sign of the nonzero coefficient $`A_i`$. Use scales $`1\le M_i\le h`$ down to the unit scale, with fixed endpoint constants absorbed in the supports. Each test now has the form $`\psi_{i,*}(A_i/M_i)`$ with uniform support away from zero and fixed derivative bounds. Such a finite partition on the real line may omit a portion bounded in magnitude, supported on $`|A_i|<1`$. The partition can use a smooth mask equal to one on $`|A_i|\ge1`$ and zero near zero. We retain only terms satisfying

```math
M_1\ll h_2. \tag{7}
```

Indeed on the relation

```math
|A_1|\le(|A_2|w_2+|A_3|w_3)/w_1\ll h_2,
```

and this is also true on the corresponding continuous plane.

Put $`\gamma=\kappa/100`$ and $`\eta=\min(\epsilon,\gamma)/10`$. For each role $`i`$ use $`G_i`$ from [Residual §1](residual.md#1-hypotheses) at scale $`M_i`$, on the labels $`w_i`$ in its range with coefficients $`f_i(x_i)`$ and test $`\psi_{i,*}`$. Use $`G_i=R_i+Z_i`$ as there with $`Y_i=N h_i`$ when $`M_i\ge H^\gamma`$, and $`R_i=G_i`$, $`Z_i=0`$ otherwise.

By Fourier orthogonality, the contribution of this tensor piece in (3), summed over speed triples in the fixed bands and at the fixed gcd, is

```math
\frac N h\int G_1(t)G_2(t)G_3(t)\,dt \tag{8}
```

with the summands restricted to $`\gcd(w_1,w_2,w_3)=1`$. We use this restriction inside all expanded products in (8).

When needed, enforce it by summing over common divisors $`d`$ of all three $`w_i`$ with Möbius coefficients. Each resulting factor is the analogous sum on the corresponding restricted list. The residual estimate applies there for $`M_i\ge H^\gamma`$, with $`\sigma/2`$ in place of $`\sigma`$, allowing division of the fixed weights by a fixed constant. In fact the divided labels inherit the energy bound. Also restricting the original Fourier sum to multiples of $`g d`$ costs nothing in $`\mathcal W`$ by averaging translates, and dividing the label index by $`g`$ preserves the norm exactly. Restriction to an interval and weighting by a fixed polynomial in $`x_i`$ cost at most $`O(\log H)`$ by convolution with an interval sum and partial summation. Thus (1) of the [main theorem](README.md#1-theorem) implies (1) of [Residual](residual.md#1-hypotheses) for all large $`H`$, since $`M_i,h_i\le H`$. When $`h_i<1`$ use [Residual §5](residual.md#5-shorter-physical-scales) directly.

## 3. The principal integral

By [the mixed estimates](mixed.md#1-reduction) only $`Z_1 Z_2 Z_3`$ remains in (8) up to an error bounded by $`H^{-\delta}\sum_d\rho_{gd}`$ times a fixed constant for some fixed $`\delta>0`$. These terms can coincide only at the same reduced fraction. The gcd condition thus leaves just $`q=1`$.

Write $`D=\max_i h_i M_i`$. If all three central intervals are present, their intersection is $`|t|\le H^\eta/(ND)`$ about zero. For each ordered speed triple the integral at this interval gives

```math
\frac{\prod_i f_i(x_i)}{N^3|\mathbf x|}
\int_{\mathbf x^\perp}
\prod_i\psi_{i,*}(h a_i/M_i)\,d\mathcal H^2(\mathbf a)
  +O_j(N^{-3}H^{-j}) \tag{9}
```

for every fixed $`j`$. Indeed replace each multiplier sum by the corresponding integral in the real multiplier at mesh one. On the interval all frequencies satisfy $`|M_i w_i t|\le H^\eta`$, and $`M_i\ge H^\gamma`$, so Poisson summation gives arbitrary power decay in the error. Extend the real integral to all $`t`$ using rapid decay from the role attaining $`D`$, with $`M_i w_i\ge ND/2`$. Changing real multipliers to $`h a_i`$ and the time variable to $`N h^2 t`$ gives (9) by Fourier inversion. All scales here are polynomially bounded above and below.

The expression (9) without its error always costs at most a constant times $`N^{-3}`$ times

```math
\Theta=\frac{M_1 M_2 M_3}{h D}
  \le \min\left(\frac{M_2 M_3}{h^2},
  \frac{M_1}{h_2}\right)
  \le 1,
```

using the real integral representation and the decay just noted. If a central interval is absent we may therefore insert the same continuous answer with an error saving a fixed power after summing. Indeed if $`M_i\ge H^\gamma`$ but $`h_i M_i H^\eta<1`$, use $`\mu_{i,1}\ll H^{-\gamma}`$ by (6).
If $`M_2`$ or $`M_3`$ is below $`H^\gamma`$ use $`\Theta\le H^\gamma/h`$. If $`M_1<H^\gamma`$ use $`\Theta\le H^{-\gamma}`$ for $`h_2\ge H^{2\gamma}`$, and otherwise use $`\mu_{2,1}\le (2H^{2\gamma-\kappa})^{1/4}`$. Each error includes $`\rho_g`$ from another role.

Sum over the dyadic pieces. The omitted continuous portion with $`|a_i|<1/h`$ in (9) for any $`i`$ can be restored with the same type of error. For $`i=2,3`$ the plane area in fixed support is $`O(1/h)`$ by solving for $`a_1`$. For $`i=1`$ it is $`O(\min(1,1/h_2))`$ by solving for $`a_2`$ or $`a_1`$ as appropriate. Use the preceding bound on $`\mu_{2,1}`$ for $`h_2<H^{2\gamma}`$.

## 4. Conclusion

All the estimates with power savings are summable by (5) and the logarithmic number of choices of scales. Thus the approximations in §2 and (4) yield $`(8+O(\lambda))/N^3`$ per speed triple, up to aggregate error $`o(1)`$ and the negligible exclusions in §1. Letting $`\lambda`$ tend to zero proves (2) of [Theorem 1](README.md#1-theorem).

For every fixed $`C_1>0`$ there are $`o(N^2)`$ ordered pairs of labels with $`\max(v,w)/(v,w)\le C_1 N`$. Indeed for each $`v`$ there are at most subpower many choices of $`r=(v,w)`$. For fixed $`r`$ the labels $`w`$ with $`r\mid w`$ and $`w/r\le C_1N`$ number $`O_{C_1}(N H^{-\kappa/4})`$ by Cauchy–Schwarz on their divided sumset.
If no fixed lower bound for $`p_N(V)`$ held we could take a sequence with $`p_N(V)\to0`$. The pair property just proved allows the [two-displacement lower bound (5)](../short-relations/moments.md#4-two-displacements) for the same raw triple count, giving $`(2|V|/N)^3+1/80-o(1)`$ as a lower bound. This contradicts (2) and proves the claim.
