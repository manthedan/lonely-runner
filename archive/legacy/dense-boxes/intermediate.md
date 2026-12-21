# Planar Fourier estimate with two growing sides

[Main results and proof index](README.md)

We prove [the planar comparison (1)](plane.md#1-comparison) when $`I\ge H^\epsilon`$ for fixed $`0<\epsilon\le1`$ and $`J\ge H^{4-o(1)}`$. Keep the restriction that every short coordinate is nonzero. Take

```math
\eta=\epsilon/10^4,\qquad \zeta=\eta/10^4,\qquad
\rho=\zeta/10^5,\qquad r=H^{-\rho},\qquad c=\zeta/2.
```

## 1. Fourier sum

Set $`L=(I,J)`$ and $`G_i(\omega)=N^{-1}\sum_b f_i(b)e(b\cdot\omega)`$. By orthogonality the left side of the comparison is

```math
NR^2\int_{\mathbb T^2}e(-k(B,-A)\cdot\omega)
  \frac1{R^3}\sum_h \prod_i G_i(h_i\omega)\,d\omega. \tag{1}
```

The $`h`$ sum has just the interval and pair gcd restrictions. We use the [sampling and divisor estimates](fourier.md) throughout.

## 2. Off the long-coordinate rational arcs

Consider the complement, in the second coordinate alone, of

```math
\omega_2=\gamma/q+w/(RJ),\qquad (\gamma,q)=1,\qquad
q\le C_2 H^2,\qquad |w|\le C_2 H^2/q. \tag{2}
```

By [the product weights](fourier.md#3-product-weights-and-sums-over-divisors) separate the pair gcd restrictions using at most $`H^{3\zeta}`$ choices of divisors. For each fixed choice all subsequent pairs from the three supports have gcd at most $`H^\zeta`$. Put $`\xi=\epsilon/100`$. Each factor is

```math
B_i(\omega)=R^{-1}\sum_{h/R\in E_i} w_i(h)G_i(h\omega),\qquad
|w_i(h)|\le H^{o(1)}.
```

We have $`NR^2\int |B_i|^2\le H^{1+o(1)}`$. Indeed a frequency $`hb`$ determines the nonzero integer $`h(n\cdot b)`$, whose divisors through $`5H`$ number at most $`\tau(|h|)\tau_{\le H^4}(n\cdot b)=H^{o(1)}`$ by [the preliminary deletion](transverse.md#2-divisors-and-exceptional-pairs). Each possible signed $`h`$ determines $`b`$. Apply Parseval and Cauchy–Schwarz. Thus the region where any $`|B_i|\le H^{-1-\xi}`$ costs $`H^{-\xi+o(1)}`$ per choice by Cauchy–Schwarz for the other two factors.

On the remaining region take the absolute sums in **all three positions** restricted to $`|G_i(h\omega)|\ge H^{-1-2\xi}`$, increasing each by a factor two to cover the omitted terms. Use dyadic levels $`U_i/2<|G_i|\le U_i`$, and permute so $`U_1\ge U_2\ge U_3`$. Use the $`1/(R(I,J))`$-scale angular rectangles and $`1/(I,J)`$ frequency rectangles of [the sampling argument](fourier.md#2-outside-the-rational-boxes). Enlargements by a fixed factor suffice to sample frequency suprema at one representative in each relevant angular rectangle. The total squared frequency suprema in each family are $`H^{o(1)}`$.

For two chosen frequency rectangles at positions one and two, their **second coordinates** determine $`h_1/h_2`$ by the same elimination using (2). Thus there are $`O(H^\zeta)`$ pairs of multipliers and for a fixed pair there are $`O(H^{\zeta+2\rho})`$ possible second angular intervals. In the first coordinate the count becomes

```math
O\big(H^{2\rho}(H^\zeta+H/I)\big). \tag{3}
```

These counts are [the angular estimates](fourier.md#2-outside-the-rational-boxes) with $`Y=R`$.

In each angular rectangle at most $`O(\min(H,H^{o(1)}U_3^{-2}))`$ choices of the third multiplier occur. Indeed distinct multipliers occupy distinct frequency intervals already in their second coordinate. The two selected frequency families have size $`O(H^{o(1)}U_i^{-2})`$ by squared sampling. Their combined weighted count excluding the multiplier and angular multiplicities in (3) and the preceding paragraph is at most

```math
H^{o(1)}\frac{\min(HU_3,1/U_3)}{U_1 U_2}
  \le H^{2+2\xi+o(1)},
```

using $`U_1 U_2\ge U_3^2`$. The three averages supply $`R^{-3}`$, while each angular rectangle after normalization costs at most $`1/K`$. Thus (3), the second-coordinate counts and the choices of divisors give at most

```math
H^{3\zeta-\xi+o(1)}
  +H^{-1+2\xi+6\zeta+4\rho+o(1)}(1+H/I).
```

This is sufficient since $`I\ge H^\epsilon`$.

## 3. The long-coordinate arcs outside the small simultaneous arcs

In (2) exclude for now all simultaneous arcs

```math
\omega=\gamma'/q'+w'/(R(I,J)),\qquad
(\gamma'_1,\gamma'_2,q')=1,\quad q'\le H^\eta,\quad |w'|_\infty\le H^\eta.
\tag{4}
```

They are disjoint by $`I\ge H^\epsilon`$ and lie in (2) after reducing the second coordinate fraction. Keep the independent weights obtained by the coloring argument of §2. For each $`q`$ split the three sums by $`d_i=\gcd(h_i,q)`$, $`s_i=q/d_i`$. We may restrict to $`\gcd(d_i,d_j)\le H^\zeta`$.

We define a sampled energy $`A_i(s)^2`$ near primitive second-coordinate frequencies of denominator $`s`$. Take all $`1/J`$ intervals meeting

```math
\gamma_0/s+u/J,\qquad(\gamma_0,s)=1,\qquad |u|\le6 C_2 H^2/s.
```

Include in $`A_i(s)^2`$ the sum of squared enlarged suprema of the full $`G_i`$ over frequency rectangles with second coordinate in these intervals. Also include $`I`$ times the sum over $`x`$ of the squared enlarged suprema, in these second intervals, of

```math
F_{i,x}(t)=N^{-1}\sum_y f_i(x,y)e(yt).
```

By the two- and one-dimensional sampling estimates and [bounded overlap up to a subpower](fourier.md#1-sampling-and-rational-boxes), $`\sum_{s\le C_2H^2} A_i(s)^2\le H^{o(1)}`$. Here the second part costs at most $`H^{o(1)}`$ times $`I J N^{-2}\sum_{x,y}|f_i(x,y)|^2`$. The functions have no terms at $`x=0`$.

For $`B_{i,d_i}`$ the corresponding part of $`B_i`$, we claim

```math
\|B_{i,d_i}\|_{L^2(\omega_1,\gamma,w)}
  \le (IR)^{-1/2} H^{\rho+o(1)} A_i(s_i),\qquad
|B_{i,d_i}|\le H^{-\eta/20+o(1)} A_i(s_i). \tag{5}
```

The first norm is with counting measure over primitive residues and Lebesgue measure over $`\omega_1,w`$. It can use the full range in (2). For that estimate expand

```math
B_{i,d_i}=\frac1R\sum_{h,x} w_i(h)e(h x\omega_1)
F_{i,x}\left((h/d_i)\gamma/s_i+(h/R)w/J\right).
```

By Parseval in $`\omega_1`$ the squared norm costs the sum of squares of these terms up to $`H^{o(1)}`$, since $`hx\ne0`$ and the multiplicity is at most $`2\tau(|h|)\tau_{\le H^4}(|x|)=H^{o(1)}`$ by the same preliminary deletion. For each $`h`$ the norm squared in $`\gamma,w`$ and sum in $`x`$ cost $`O(d_i H^{2\rho} A_i(s_i)^2/I)`$ using the lift multiplicity and $`|h|/R\ge r^2/2`$. Sum over $`O(R/d_i)`$ choices of $`h`$ and divide by $`R^2`$.

For the second estimate of (5) any given frequency rectangle has multiplicity at most $`H^{1-\eta/10}`$ under the map $`h\mapsto h\omega`$ for $`|h|\le5R`$. Indeed if $`S>H^{1-\eta/10}`$ values occur in one such rectangle, two differ by a positive integer $`b\ll H/S`$ and $`b\omega_j`$ has distance $`\Delta_j\le 1/L_j`$ to an integer in coordinate $`j`$, with $`L_1=I,L_2=J`$. Count along residue classes of $`h`$ modulo $`b`$. In each class points advance by the same signed increment of size $`\Delta_j`$ modulo one. For $`\Delta_j>0`$,

```math
S\ll b(1+H\Delta_j/b)(1+1/(L_j\Delta_j))
  \ll b+H/L_j+b/(L_j\Delta_j).
```

Since $`L_j\ge H^\epsilon`$, this forces $`\Delta_j\ll b/(S L_j)`$ for each coordinate, including the zero-distance case. Thus $`\omega`$ lies in (4) after reducing the common denominator $`b`$, which is impossible here. Cauchy–Schwarz in $`h`$, using the first part of the sampled energy, proves the pointwise estimate.

The factor after changing variables in (1) is $`NR/J=IR/K`$. Apply the pointwise estimate at one position and the two norm estimates at the others. For fixed $`q,d_i`$ and coloring data the cost is at most

```math
H^{2\rho-\eta/20+o(1)}\prod_i A_i(s_i).
```

To sum, factor $`s_i=M P_{ij}P_{ik}U_i`$ as in [Fourier estimates (7)](fourier.md#3-product-weights-and-sums-over-divisors). The factors $`U_i`$ and $`e_0=\gcd(d_1,d_2,d_3)`$ are at most $`H^\zeta`$, since $`e_0 U_i\mid\gcd(d_j,d_k)`$. For fixed $`e_0,U_1,U_2,U_3`$ sum the product over $`M,P_{ij}`$ by (8) there, at cost $`H^{o(1)}`$. Including the choices of the four small numbers and of the three coloring divisors gives $`O(H^{2\rho+7\zeta-\eta/20+o(1)})`$. This suffices in the intermediate region.

## 4. Removing pair gcd restrictions on the small arcs

Return to the original multiplier sum on (4), where the pair threshold $`H^\zeta`$ is smaller than the arc cutoff. Use Möbius inversion with $`T=H^\zeta`$. Since $`\mathbf1_{\gcd(h_i,h_j)\le T}=\sum_{k\mid h_i,h_j} c(k)`$, the multiplier in position $`i`$ is required to be divisible by $`D_i=\operatorname{lcm}(k_{ij},k_{ik})`$ with weights $`c(k_{ij})=\sum_{a\mid k_{ij},\,a\le T}\mu(k_{ij}/a)`$ at the three pairs. Here $`c(1)=1`$, $`c(k)=0`$ for $`1<k\le T`$ and $`|c(k)|\le\tau(k)`$. Terms with any $`k_{ij}>H^{10\eta}`$ cost $`H^{-10\eta+o(1)}`$ in the normalized sum by the nonzero multiple count and divisor bound. The normalized volume of (4) is at most $`H^{5\eta+o(1)}`$. For the rest, summing each residue class modulo $`q`$ of $`h_i/D_i`$ by a Riemann approximation gives, writing $`q,\gamma,w`$ now for the two-dimensional parameters in (4),

```math
\frac{\mathbf1_{q\mid D_i b_i\cdot\gamma}}{D_i}
\int_{E_i}e(t x_i\cdot w)\,dt
  +O_d(q(1+|w|)/R)
```

in each position after dividing by $`R`$. Indeed the summand without the rational phase has variation $`O(1+|w|)`$ on the interval. Here $`b_i`$ is the unscaled coefficient vector and $`x_i`$ its normalized version. The combined error is $`O(H^{37\eta-1+o(1)})`$ even after summing all possible indices and integrating on (4).

For indices all one, §5 below gives the main term. For the other indices it suffices to estimate the absolute contribution after summing the primitive residues in unit orbits. The sum over orbits of absolute phase sums is at most $`q H^{o(1)}`$ by §5. At a fixed orbit and position, the annihilation condition has modulus $`q/\gcd(q,D_i)`$ and a primitive residue there. Since $`\eta<\epsilon`$, both side lengths are at least $`q`$. Thus the count in that box after dividing by $`D_i`$ is at most a constant times

```math
\frac{IJ}q\,\frac{\gcd(q,D_i)}{D_i}.
```

The real integral costs at most $`H^{3\rho+o(1)}`$ uniformly by §5. Write $`M=\operatorname{lcm}(k_{12},k_{13},k_{23})`$. Since the maximal exponent occurs in at least two of the $`D_i`$ at each prime,

```math
\prod_i\frac{\gcd(q,D_i)}{D_i}
  \le \frac{\gcd(q,M)^2}{M^2}.
```

The nontrivial terms have $`M>T`$ and $`M\le H^{30\eta}`$. The weighted factorizations are subpower in number. Apart from the real and subpower factors, the total error is therefore at most

```math
\sum_{T<M\le H^{30\eta}}\frac1{M^2}
\sum_{q\ge1}\frac{\gcd(q,M)^2}{q^2}
  \ll \sum_{M>T}\frac{\tau_{\mathrm{div}}(M)}{M^2}\ll H^{-\zeta+o(1)}.
```

This proves the required comparison and hence the assertion of §1.

## 5. The unrestricted main term

The change of variables $`w=RL(\omega-\gamma/q)`$ contributes $`1/K`$ in (1), and the three Fourier normalizations contribute $`N^{-3}`$. In addition to the integral factors just obtained, the real phase is

```math
e\left(-(kg/K)(\alpha_2,-\alpha_1)\cdot w\right).
```

We will extend both the real integral and the arithmetic sum. Write

```math
S_q(b_1,b_2,b_3)=
  \sum_{\substack{\gamma\bmod q\\(\gamma_1,\gamma_2,q)=1\\
q\mid b_i\cdot\gamma\ (1\le i\le3)}}
e\left(-k(B,-A)\cdot\gamma/q\right).
```

We will show

```math
\frac1{N^3}\sum_{b_1,b_2,b_3}
|f_1(b_1)f_2(b_2)f_3(b_3)|\, |S_q(b_1,b_2,b_3)|
  \ll H^{o(1)} q^{-2+1/10}. \tag{6}
```

To bound the real integral uniformly, each factor is $`O(\min(1,|x_i\cdot w|^{-1}))`$. Since all pair determinants have absolute value at least $`r/2`$, at least two of the three projections have size $`\gg r|w|`$. Also each vector has length $`\gg r`$. For $`|w|\ge r^{-1}`$ integrate the third bound around the unit circle at radius $`|w|`$, allowing each of the three choices. It costs $`O((r|w|)^{-1}\log(2+|w|))`$ by splitting at the zeros of a cosine. Thus the tail beyond $`|w|>H^\eta`$ has absolute integral $`O(r^{-3}H^{-\eta+o(1)})`$ and the full integral is $`O(r^{-3}H^{o(1)})`$. With (6) these errors suffice. By Fourier inversion the real integral with its phase is precisely

```math
F_{\mathbf x}((kg/K)(\alpha_2,-\alpha_1)).
```

Indeed the pushforward density is continuous because the kernel direction $`X\times Y`$ has no zero coordinate. Equivalently one can integrate over a third interval the translated parallelogram density arising from the other two independent vectors.

### The arithmetic factor

Group primitive $`\gamma`$ modulo $`q`$ by unit multiplication. Each orbit has size $`\varphi(q)`$ and the three annihilation conditions are constant on it. The sum of the phases over an orbit is the Ramanujan sum $`c_q(k(B,-A)\cdot\gamma)`$, with immaterial sign. Its absolute value is bounded by $`\sum_{d\mid q,\, d\mid k(B,-A)\cdot\gamma}d`$ by Möbius inversion. The number of residue vectors modulo $`q`$ satisfying any given such divisibility with $`d\mid q`$ is $`q^2(d,k)/d`$, because $`(A,B)=1`$. Thus over all orbits the absolute phase sums total at most

```math
\frac{q^2}{\varphi(q)}\sum_{d\mid q}(d,k)
  \ll q^{1+1/10} H^{o(1)}
```

since $`0<|k|\le12K`$ and $`\tau(q)q/\varphi(q)\ll q^{1/10}`$. For $`q\le H^\eta`$ the same divisor bound gives $`q H^{o(1)}`$, as used in §4.

For a fixed primitive residue the annihilator lattice in $`\mathbb Z^2`$ has index $`q`$. If its intersection with the coefficient box supports a triple, it contains two independent vectors. Then $`q\le2 IJ`$ by their determinant and the intersection has $`O(IJ/q)`$ points. Indeed triangulate the convex hull using every point in the intersection, subdividing at boundary points as well. Each nondegenerate triangle has area at least $`q/2`$, and with $`m`$ points there are at least $`m-2`$ such triangles in area at most $`4IJ`$. Bounding each weight by $`H^{o(1)}`$ gives (6) because $`IJ/N=K`$.

By (6) and the real integral bound, extending the $`q`$ sum past $`H^\eta`$ costs at most $`O(r^{-3}H^{-9\eta/10+o(1)})`$. For fixed $`b_1,b_2,b_3`$ the full sum ranges exactly once over the characters of $`\mathbb Z^2/\mathcal G`$, expressed at their least denominators. Consequently

```math
\sum_q S_q=D\,\mathbf1_{\{k(B,-A)\in\mathcal G\}}.
```

Together with the normalization at the start of this section this gives [the claimed comparison](plane.md#1-comparison).
