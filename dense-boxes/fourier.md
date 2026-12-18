# Fourier estimates used in the comparisons

[Main results and proof index](README.md)

Use the [box notation](transverse.md) and $`e(t)=\exp(2\pi\mathrm i t)`$. For any of the tests $`f`$ on label coordinates, with $`|f|\le H^{o(1)}`$, write

```math
G(\omega)=N^{-1}\sum_b f(b)e(b\cdot\omega).
```

Here $`b`$ has one entry per coordinate of the label. In a one-dimensional sum one may first fix the short coordinate and use only the remaining coordinate.

## 1. Sampling and rational boxes

For integral side lengths $`L_j`$ partition the torus into rectangles with these reciprocal sides. Call them frequency rectangles. If $`C^+`$ is any fixed enlargement of $`C`$ about its center, then

```math
\sum_C \sup_{\omega\in C^+}|G(\omega)|^2
  \ll_d \frac{\prod L_j}{N^2}\sum_b |f(b)|^2\le H^{o(1)}. \tag{1}
```

On each rescaled unit interval use $`\sup |g|^2\ll\int(|g|^2+|g'|^2)`$ and iterate over coordinates. Sum over the intervals, allowing bounded overlap, and apply Parseval to all mixed first derivatives. Every rescaled frequency has coordinates bounded by one.

For rational approximation use a nonempty set of coordinates of lengths $`L_j\ge H^{4-o(1)}`$. We call these the long coordinates in this chapter. They can be all coordinates, or the second coordinate alone in dimension two. Suppose $`H^\epsilon\le Y\le H`$ for some fixed $`\epsilon>0`$. Take the boxes in the long coordinates

```math
\omega=\gamma/q+w/(YL),\qquad (\gamma,q)=1,\qquad
1\le q\le C_d H^2,\qquad \|w\|_\infty\le C_d H^2/q. \tag{2}
```

A primitive residue vector, denoted by $`(\gamma,q)=1`$, has gcd one together with its modulus. We can use $`C_d=10^4 d^2`$. Distinct rational centers of denominators $`q,q'`$ differ in at least one coordinate by distance at least $`1/(qq')`$ on the circle. The sum of their two widths in that coordinate, multiplied by $`qq'`$, is $`O_d(H^4/(Y\min_{\mathrm{long}} L_j))=o(1)`$. Thus the boxes are disjoint.

At frequencies $`t\omega`$ with integer $`0<|t|\le3dY`$ and $`(t,q)=d_0`$, the reduced center has denominator $`s=q/d_0`$. The long coordinates lie in

```math
\gamma_0/s+u/L,\qquad (\gamma_0,s)=1,\qquad
\|u\|_\infty\le 3d C_d H^2/s. \tag{3}
```

Let $`A(s)^2`$ sum the squared enlarged suprema in (1) over rectangles meeting any such neighborhood in those coordinates. Use zero above $`C_d H^2`$. Then

```math
\sum_s A(s)^2\le H^{o(1)}. \tag{4}
```

Indeed within a dyadic band $`S\le s<2S`$ centers are separated by at least $`1/(4S^2)`$ in sup distance. A given rectangle meets neighborhoods whose centers are within $`O_d(H^2/(S\min_{\mathrm{long}}L_j))`$ of its long-coordinate projection. Packing bounds their number by $`O_d((1+H^2 S/\min_{\mathrm{long}}L_j)^d)=H^{o(1)}`$. Sum over dyadic bands. At a *fixed* $`s`$ the neighborhoods are disjoint even after bounded enlargement of the rectangles, since the center separation is at least $`1/s`$.

For fixed $`\gamma,w,q,d_0`$, each frequency rectangle occurs for at most

```math
O_d(1+Y/q),\qquad O_d(1+Y/(d_0 U)),
  \qquad U=\max(1,\|w\|_\infty) \tag{5}
```

values of $`t`$. Indeed the rational center determines $`t/d_0`$ modulo $`s`$ by primitivity. The real offset in the coordinate of largest $`|w_j|`$ then gives the second estimate by counting multiples of $`d_0`$ in an interval of length $`O_d(Y/U)`$, using the trivial bound if $`U=1`$.

## 2. Outside the rational boxes

Partition the angular variable $`\omega`$ into rectangles with sides $`1/\lceil YL_j\rceil`$. In every such rectangle meeting the complement of (2) take one representative in the complement. Associate to each $`t`$ as above the frequency rectangle containing $`t`$ times the representative. A fixed enlargement covers $`t`$ times the entire angular rectangle. When two multipliers are considered assume their magnitudes are at least $`r^2Y/2`$, $`r=H^{-\rho}`$ as in the [determinant cuts](transverse.md#3-the-multiplier-cuts).

* Distinct $`t`$ give distinct frequency rectangles already in the long coordinates. A collision puts a nonzero multiple of the representative, of order at most $`6dY`$, within $`1/L`$ of an integer vector in these coordinates, putting it in (2) after reduction.
* Two fixed frequency rectangles determine at most one ratio $`t_1/t_2`$ away from (2). For two realizations at representatives $`\omega,\omega'`$, the differences $`t_i\omega-t'_i\omega'`$ are $`O(1/L)`$ modulo integers. Elimination puts $`(t_1t'_2-t_2t'_1)\omega`$ within $`6dY/L`$ of an integer vector. If the multiplier were nonzero it would have magnitude at most $`18d^2Y^2`$, again putting $`\omega`$ in (2) since the real bound before reducing the denominator is $`6dY^2/|t_1t'_2-t_2t'_1|`$. Thus if $`\gcd(t_1,t_2)\le D`$ the number of multiplier pairs is $`O(D)`$ including signs.
* For two fixed such multipliers with $`b=\gcd(t_1,t_2)`$, the number of possible angular intervals in coordinate $`j`$ is

```math
O_d\big(r^{-2}(b+Y/L_j)\big). \tag{6}
```

For the difference $`\Delta`$ from a fixed representative in that coordinate we have $`t_i\Delta=n_i+O(1/L_j)`$, with $`n_i`$ integral. Then $`t_1 n_2-t_2 n_1`$ is $`O_d(Y/L_j)`$ and a multiple of $`b`$. For each value the integer pair varies by multiples of $`(t_1/b,t_2/b)`$. Thus $`\Delta`$ is fixed modulo $`1/b`$ to within $`O(1/(r^2Y L_j))`$. This proves (6), including on a shorter coordinate.

## 3. Product weights and sums over divisors

To impose $`\gcd(t_i,t_j)\le D`$ for all three pairs, sum over the at most $`D^3`$ possible exact gcds. For a proposed gcd $`a`$ at $`i,j`$, require $`a\mid t_i,t_j`$ and color each prime through $`3dH`$ independently by $`i`$ or $`j`$ with probability $`1/2`$. At position $`i`$ multiply by two for each prime dividing $`t_i/a`$ if colored $`i`$ and by zero otherwise, with the analogous rule at $`j`$. Average over colors chosen independently for each pair. Each pair from fixed supports already has the prescribed gcd, and averaging the weights enforces the indicator exactly. One may additionally impose $`\gcd(t_1,t_2,t_3)=1`$ by independent [three-bit weights](transverse.md#4-determinant-formula-and-support-weights) at every prime through $`3dH`$. The individual weights are $`H^{o(1)}`$ by the divisor bound.

At modulus $`q`$ write $`d_i=\gcd(t_i,q)`$ and $`s_i=q/d_i`$. Factor

```math
\begin{gathered}
e_0=\gcd(d_1,d_2,d_3),\qquad
s_i=M P_{ij}P_{ik}U_i,\qquad
q=e_0 M P_{12}P_{13}P_{23}U_1U_2U_3,\\
d_i=e_0 P_{jk} U_jU_k,\qquad \{i,j,k\}=\{1,2,3\}.
\end{gathered} \tag{7}
```

Here $`P_{ij}=P_{ji}`$. At each prime put the common minimum of the three valuations of the $`s_i`$ into $`M`$, the next common part into the corresponding pair factor and the rest into the single factor. In particular $`e_0 U_i\mid\gcd(d_j,d_k)`$.

Let each $`U_i`$ range over a set of at most $`V_i`$ choices. For the three energy sequences in (4), uniformly at fixed $`e_0`$,

```math
\sum_{M,P_{12},P_{13},P_{23},U_1,U_2,U_3}\prod_i A_i(M P_{ij}P_{ik}U_i)
  \le (V_1V_2V_3)^{1/2} H^{o(1)}. \tag{8}
```

For each $`i`$ sum its factor over $`U_i`$ first, giving a function $`F_i(M,P_{ij},P_{ik})`$. Its squared $`\ell^2`$ norm over these three arguments is at most $`V_i H^{o(1)}`$ by Cauchy–Schwarz and the divisor bound for factorizations through $`C_dH^2`$. At each $`M`$ sum the product over the pair factors by Cauchy–Schwarz first in one pair variable and then in the other two. This bounds the sum by the product of the three $`\ell^2`$ norms at this $`M`$. Sum the latter product over $`M`$ by the same norm bound. This yields (8).
