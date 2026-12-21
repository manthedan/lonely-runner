# Planar Fourier estimate with a short side

[Main results and proof index](README.md)

We prove [the planar comparison (1)](plane.md#1-comparison) for $`I=H^{o(1)}`$, $`J\ge H^{4-o(1)}`$. Write $`b_\ell=(i_\ell,j_\ell)`$ and fix the three short coordinates $`z=(i_1,i_2,i_3)`$, all nonzero, at a cost of $`H^{o(1)}`$ choices. Use

```math
\rho=10^{-12},\qquad r=H^{-\rho},\qquad
\zeta=10^{-3},\qquad\eta=10^{-5},\qquad c=10^{-9}.
```

## 1. The short equation

For $`j=(j_1,j_2,j_3)`$ the multiplier equations are

```math
z\cdot h=kB,\qquad j\cdot h=-kA. \tag{1}
```

If $`M=\gcd(z)`$ does not divide $`kB`$, both sides are zero. Otherwise put

```math
z'=z/M,\qquad C'=kB/M,\qquad y=j/J.
```

The $`E_i`$ of the comparison avoid $`(-r^2/2,r^2/2)`$ by definition. Put $`G_i(t)=N^{-1}\sum_j f_i(z_i,j)e(jt)`$, with the first coordinate in each summand fixed by $`z`$. The Fourier expression for the left side of that comparison is

```math
\frac NR\int_{\mathbb T} e(kA\omega)
\sum_{\substack{h_i/R\in E_i,\ \gcd(h_i,h_j)\le H^\zeta\\
z'\cdot h=C'}}\prod_i G_i(h_i\omega)\,d\omega. \tag{2}
```

The $`1/J`$ interval sampling sum of squared enlarged suprema is $`H^{o(1)}`$ by [the sampling bound](fourier.md#1-sampling-and-rational-boxes). Use the rational arcs

```math
\omega=\gamma/q+w/(RJ),\qquad (\gamma,q)=1,\quad
q\le C_2H^2,\quad |w|\le C_2H^2/q.
```

In this section we use no separation of the gcd restrictions into independent factors.

## 2. Off the arcs

Off these arcs first bound the terms having any $`|G_i(h_i\omega)|\le H^{-1.1}`$. There are $`O(R^2)`$ admissible $`h`$ since $`z'\ne0`$. For each fixed $`h`$ the other two factors have product with integral at most $`H^{o(1)}/N`$ by Cauchy–Schwarz and Parseval, since all multipliers are nonzero. Thus this part costs $`H^{-.1+o(1)}`$.

For the rest take dyadic ranges of the three values $`|G_i(h_i\omega)|`$, with upper bounds $`U_i`$ and lower bounds $`U_i/2`$. Choose two positions including a largest $`U_i`$. Their multipliers determine the third via the short equation since every short coordinate is nonzero. Name these two positions $`a,b`$ with $`U_a`$ largest, leaving position $`c`$. Use [the angular estimates](fourier.md#2-outside-the-rational-boxes) in the long coordinate. For fixed frequency intervals at the two positions there are $`O(H^\zeta)`$ multiplier pairs by the unique-ratio argument and $`O(H^{\zeta+2\rho})`$ possible angular intervals of length $`1/\lceil RJ\rceil`$ per pair. The numbers of frequency intervals are at most $`H^{o(1)}U_i^{-2}`$ by sampling. Thus the cost of a dyadic choice is at most

```math
H^{-2+2\zeta+2\rho+o(1)}\frac{U_c}{U_a U_b}
  \le H^{-2+2\zeta+2\rho+1.1+o(1)}.
```

Here $`N/(R^2 J)=H^{-2+o(1)}`$ includes the angular interval length, and the unrestricted multiplier is uniquely determined. These bounds suffice on the complement.

## 3. The intermediate arcs

On the arcs write $`d_i=\gcd(h_i,q)`$, $`s_i=q/d_i`$ and $`U=\max(1,|w|)`$. As in [the sampling bound](fourier.md#1-sampling-and-rational-boxes) let $`A_i(s)^2`$ be the sum of squared enlarged suprema of $`G_i`$ over $`1/J`$ intervals meeting primitive centers of denominator $`s`$ within $`6 C_2 H^2/(sJ)`$. Then $`\sum_{s\le C_2 H^2} A_i(s)^2\le H^{o(1)}`$. The normalization in (2) after the change of variables is $`N/(R^2J)`$, so we may estimate with an average $`R^{-2}`$ over the constrained triples of multipliers, up to subpower factors.

Suppose first that some $`d_i>H^{\theta}`$, where $`\theta=\eta/100`$. Choose a pair including that largest divisor such that its multipliers determine the third, and denote these positions by $`a,b`$. There are $`O(R^2/(d_a d_b))`$ possibilities. For each fixed $`h`$, apply Cauchy–Schwarz in $`\gamma,w`$ to that pair, bounding the last factor pointwise. The norm for position $`i`$ is $`O(H^\rho d_i^{1/2}A_i(s_i))`$ by multiplicity of lifts and the real scaling $`|h_i|/R\ge r^2/2`$. Thus the cost at fixed $`q,d_i`$ is at most

```math
H^{2\rho+o(1)}(d_a d_b)^{-1/2}\prod_i A_i(s_i). \tag{3}
```

The saving survives summation even if two of the multipliers have a large common factor.

Write as in [Fourier estimates (7)](fourier.md#3-product-weights-and-sums-over-divisors)

```math
s_i=M_0P_{ij}P_{ik}U_i,\qquad
d_i=e_0P_{jk}U_j U_k,\qquad e_0=\gcd(d_1,d_2,d_3).
```

Here the $`U_i`$ are arithmetic factors, unrelated to the earlier dyadic amplitude bounds. Put $`P_*=P_{12}P_{13}P_{23}`$ and $`U_*=U_1U_2U_3`$. For fixed $`e_0`$ and dyadic bands for $`U_i`$, summation of $`\prod A_i(s_i)`$ over these bands and all $`M_0,P_{ij}`$ costs at most $`U_*^{1/2}H^{o(1)}`$ by (8) there, taking upper endpoints on the right. Here $`e_0\mid C'`$ so the number of possible $`e_0`$ is $`H^{o(1)}`$, since $`0<|C'|\le12KB\le12HI=H^{1+o(1)}`$.

Take the two largest $`d_i`$. Then

```math
(d_a d_b)^{-1/2}\le (d_1d_2d_3)^{-1/3}
  =e_0^{-1}P_*^{-1/3}U_*^{-2/3}.
```

Group the displayed factors dyadically. The summed weight saves at least $`(\max d_i)^{-1/6}`$ up to subpower factors since $`e_0 P_* U_*\ge\max d_i`$. This gives a total of $`O(H^{2\rho-\theta/6+o(1)})`$ in (3).

For all $`d_i\le H^\theta`$ and $`\max(q,U)>H^\eta`$, define for each position

```math
D_i(\gamma,w)=\left(\frac1R
  \sum_{\substack{h/R\in E_i\\(h,q)=d_i}}
|G_i(h\gamma/q+(h/R)w/J)|^2\right)^{1/2}.
```

The product $`\prod D_i`$ bounds the constrained average up to an absolute constant. In fact take a pair of determining multipliers and use Cauchy–Schwarz on the product of their two factors against the third. Each third multiplier occurs for $`O(R)`$ choices of the first two because at least one of their short coordinates is nonzero. The norm $`\|D_i\|_{L^2(\gamma,w)}`$ is $`O(H^\rho A_i(s_i))`$ since there are $`O(R/d_i)`$ summands and lift multiplicity at most $`d_i`$. The pointwise bound

```math
D_i(\gamma,w)\ll A_i(s_i)
\min\{1,(R^{-1}+q^{-1})^{1/2},
(R^{-1}+(d_i U)^{-1})^{1/2}\}
```

follows from the two repeated-interval counts of [Fourier estimates (5)](fourier.md#1-sampling-and-rational-boxes). Apply this at one position and the integral norm at the others. For fixed $`d_i`$ the sum over $`q`$ of $`\prod A_i(q/d_i)`$ is bounded by $`H^{o(1)}`$. Thus this part costs $`O(H^{3\theta+2\rho-\eta/2+o(1)})`$.

## 4. Main term on small arcs

Take $`q,U\le H^\eta`$. Removing the pair gcd conditions costs $`H^{3\eta-\zeta+o(1)}`$. For a chosen pair with remaining short coordinate nonzero, count multiples at the pair with the last multiplier determined. This costs $`O(R^2\sum_{d>H^\zeta}d^{-2})`$ choices for the excluded triples, and the normalized volume contributes $`H^{3\eta+o(1)}`$.

For fixed labels, the unconstrained plane sum, normalized by $`R^2`$, with phase $`e(\gamma j\cdot h/q+w y\cdot h/R)`$ has main term

```math
\left(\frac1{q^2}\sum_{\substack{t\bmod q\\ z'\cdot t=C'\bmod q}}
  e(\gamma j\cdot t/q)\right)
  \frac1{|z'|}\int_{z'\cdot a=C'/R}e(w y\cdot a)
\prod \mathbf1_{E_i}(a_i)\,d\mathcal H^2(a).
\tag{4}
```

The error is $`O(H^{o(1)} q(1+U)/R)`$. Indeed the primitive linear form $`z'`$ gives $`q^2`$ residue solutions, each lifting to one translate of the scaled lattice $`(q/R)(\mathbb Z^3\cap z'^\perp)`$. The unscaled covolume is $`|z'|=H^{o(1)}`$ and its covering radius is $`H^{o(1)}`$ by its integral minimum and Minkowski's second theorem. The polygon has uniformly bounded perimeter in its plane and a strip of width $`s`$ about the boundary has area $`O(s+s^2)`$. Apply area quadrature in each class. This also bounds the error on degenerate sections.

The finite average in (4) vanishes unless $`j\equiv b z'\pmod q`$ for a unique $`b\bmod q`$. When nonzero it equals $`e(\gamma b C'/q)`$. Combine with the phase $`e(kA\gamma/q)`$ from (2) and sum over $`\gamma`$, obtaining

```math
\mathbf1_{j\equiv b z'\bmod q\text{ for some }b}\,
c_q(kA+b C'), \tag{5}
```

with $`c_q`$ the Ramanujan sum. The arithmetic factor is summable over $`q`$ in normalized absolute value. More precisely, after absolute values the sum over all $`j`$ of (5) with bounded label weights $`H^{o(1)}`$, divided by $`N^3`$, is $`O(H^{o(1)}q^{-2+1/10})`$ for fixed $`q`$. To verify this, $`q\mid D'=\gcd(z'\times j)`$ whenever the condition holds, and $`0<D'\le2 I J`$ by the determinant restriction. For each residue $`b`$ the three label coordinates have $`O((1+J/q)^3)=O(H^{o(1)}(J/q)^3)`$ choices. By the usual divisor bound for Ramanujan sums,

```math
\sum_{b\bmod q}|c_q(kA+b C')|\le q\tau(q)\gcd(kA,C')
  \ll q^{1+1/10} H^{o(1)}
```

since $`C'\mid kB`$, $`(A,B)=1`$ and $`0<|k|\le12K`$. This proves the estimate.

The real integral factor of (4) is $`O(H^{o(1)}\min(1,r^{-2}|w|^{-2}))`$. To see this, solve for $`a_3`$ using a nonzero short coordinate there, permuting positions. On the resulting polygon the phase gradient has entries $`y_i-z'_i y_3/z'_3`$ for $`i=1,2`$, both of size at least $`r/2`$ in absolute value by the normalized determinant condition. At each fixed $`a_2`$, the interval of $`a_1`$ has endpoints piecewise affine in $`a_2`$, with a bounded number of pieces. Their slopes are zero or, if $`z'_1\ne0`$, $`-z'_2/z'_1`$. Along the corresponding edges the phase derivative in $`a_2`$ is $`y_2-z'_2 y_3/z'_3`$ or $`y_2-z'_2 y_1/z'_1`$, again bounded below in absolute value by $`r/2`$. Integrate successively in the two variables to obtain the stated decay.

Consequently we may extend both $`q`$ and $`w`$ to their full ranges at total cost $`O(H^{-9\eta/10+2\rho+o(1)})`$ in the normalized expression. Fourier inversion in $`w`$, including $`e(kA w/(RJ))`$, gives

```math
\frac1{|z'\times y|}\int_{\substack{z'\cdot a=C'/R\\
y\cdot a=-kA/(RJ)}}
\prod_i\mathbf1_{E_i}(a_i)\,d\mathcal H^1(a).
\tag{6}
```

All three normalized pair determinants are nonzero in the present case, so this fiber density is continuous by dominated convergence.

## 5. Arithmetic normalization

Since $`z'`$ is primitive there is a unique residue $`b_0\bmod D'`$ with $`j\equiv b_0 z'\bmod D'`$. To see this take a vector $`t`$ with $`z'\cdot t=1`$ and put $`b_0=j\cdot t`$. The identities defining $`D'`$ show $`j-b_0 z'`$ is divisible by $`D'`$. Thus the sum of (5) over all $`q`$ is

```math
\sum_{q\mid D'}c_q(kA+b_0 C')
  =D'\mathbf1_{D'\mid kA+b_0C'}.
```

This divisibility is exactly feasibility of (1) without interval restrictions. The image of $`\mathbb Z^3`$ under $`(z',j)`$ has index $`D'`$ by the gcd of the full minors, and is contained in the lattice of pairs $`(x,y)`$ with $`y\equiv b_0 x\bmod D'`$, also of index $`D'`$. Restoring $`M`$ gives the original lattice index $`D=M D'`$ and the same feasibility condition because $`M\mid kB`$ has already been required.

Finally the prefactor for (4) in (2), after changing variables and using the $`R^2`$ count, is $`N/J=I/K`$ before the three $`N^{-1}`$ label normalizations. We have $`|z'\times y|=(I/M)|X\times Y|`$, where $`X=z/I`$, $`Y=j/J`$. Thus the product of (6) and the arithmetic sum has exactly the coefficient $`D/K`$ and the density of [the comparison](plane.md#1-comparison), evaluated at $`(kB/(RI),-kA/(RJ))=(kg/K)(\alpha_2,-\alpha_1)`$. All the error bounds above suffice for $`c=10^{-9}`$ even after summing over $`z`$.
