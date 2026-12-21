# A weighted count of common denominators

## 1. Statement and reduction

Write $`\lesssim`$ for loss $`H^{o(1)}`$, with all scales bounded between fixed powers of $`H`$ unless specified. Put

```math
X=NH/D_0,\qquad N=H^{\nu+o(1)},\quad
\nu>2,\quad 1\lesssim D_0\lesssim H.
```

Take $`K\lesssim H^2/D_0`$ points on the circle at mutual distances $`\gtrsim 1/X`$. Consider reduced approximations $`a/q`$ in a band

```math
q\asymp Q,\qquad \|t-a/q\|\lesssim U/X,
  \qquad P=Q U\lesssim K,\qquad U\ge1,
```

with $`Q,U`$ dyadic. Use actual offset bands as in [the assignment estimate](assignment.md), combining bounded offsets in one band, or sum over them at the end. Write $`n_q(U)`$ for the number of points having such an approximation at denominator $`q`$.

Suppose that for no such band can $`\gtrsim K`$ points be assigned approximations using $`\lesssim K^2/P^2`$ denominators, including on further subsequences. Then after deleting $`o(K)`$ points we have

```math
\sum_{q\asymp Q} n_q(U)^2
  \ll K P H^{-c} \tag{1}
```

for some fixed $`c>0`$ on every such band. As in [the earlier occupancy argument](../width-source/incidences.md#2-assignments-using-few-denominators), subpower enlargements of the ranges can be prescribed in advance. We only need (1) up to scale $`K`$.

For clarity one can make (1) simultaneous for $`P\le K H^{c_0}`$ with $`c_0>0`$ sufficiently small. We detail this choice to avoid dependence on late selections. First for some fixed $`\gamma>0`$, every choice of at most $`\lfloor H^\gamma K^2/P^2\rfloor`$ denominators in a band with $`P\le K H^\gamma`$ covers at most $`K H^{-\gamma}`$ points. Otherwise use a diagonal subsequence with $`\gamma\downarrow0`$ and assign one approximation to each covered point. The hypothesis rules this out. In each actual band remove points covered by a most occupied remaining denominator successively up to that many steps, stopping if no points are covered. Across the logarithmically many dyadic choices this costs $`o(K)`$ points. The counts removed at successive steps of one band are nonincreasing. Hence on the remaining points

```math
n_q(U)\le P^2/(K H^\gamma)
```

for that actual band, also when the floor is zero.

If (1) now fails for all positive $`c,c_0`$, take both tending to zero along a subsequence with $`P\lesssim K`$. By dyadic selection there is a family $`\mathcal D`$ of $`D`$ denominators each used at $`\asymp n`$ points, with $`D n^2\gtrsim K P`$. Thus $`D n\gtrsim K H^\gamma`$, since $`P\lesssim K`$. Keep $`K'`$ points of comparable degree $`z`$ within this family, with

```math
K'z\asymp_*D n,\qquad z\gtrsim H^\gamma,\qquad
D\lesssim\frac{K'^2 z^2}{K P}. \tag{2}
```

Here and below $`\asymp_*`$ denotes $`\lesssim`$ in both directions. The numerator modulo $`q`$ is unique since $`P/X`$ saves a fixed power.

## 2. Counting witnesses

Write $`w_q(a)`$ for the number of retained incidences at a unit numerator class $`a`$ for $`q\in\mathcal D`$. Then

```math
\sum_a w_q(a)\lesssim n,\qquad w_q(a)\lesssim U.
```

The second bound follows by spacing. At any such incidence, for each of the $`\asymp z`$ other denominators $`\rho`$ at that point, we have

```math
a\rho\equiv h\bmod q,\qquad
0<|h|\le J,\qquad J\asymp_* QP/X.
```

Indeed subtract the two approximations on real lifts near the point. Their difference is nonzero by reduction. Take a sufficiently large common subpower slack in $`J`$. Distinct reduced fractions are separated by $`\gg1/Q^2`$ modulo one, so $`z\lesssim J`$ since $`z`$ grows as a power.

Thus the following quantity satisfies

```math
I=\sum_{q,\rho\in\mathcal D}\sum_{a\in\mathcal U_q}
w_q(a)\sum_{\substack{0<|h|\le J\\
h\equiv a\rho\bmod q}}1
\gtrsim D n z. \tag{3}
```

We show this is impossible. Here $`\mathcal U_q`$ is the unit group modulo $`q`$.

For any positive integer $`g`$ set $`\mathcal D_g=\{\rho\in\mathcal D:g\mid\rho\}`$ with size $`D_g`$. In (3) fix $`g=(q,\rho)`$. Set $`q'=q/g,\ Q'=Q/g`$, and analogously $`\rho'=\rho/g,\ J'=J/g`$. Then $`h=g h'`$ and

```math
h'\equiv a\rho'\bmod q',\quad
(\rho',q')=1.
```

We can restrict to $`J'\ge1`$. Then $`Q'`$ grows as a power.

Cover $`h'`$ by signed dyadic ranges with smooth nonnegative majorants $`\psi(h'/Y)`$ supported on $`|h'|\asymp Y`$, $`1\lesssim Y\lesssim J'`$, using fixed smooth functions vanishing near zero. Expand the congruence by the characters of $`\mathcal U_{q'}`$, extended by zero on nonunits. At fixed $`g,Y`$ we must bound

```math
\sum_{q\in\mathcal D_g}\frac1{\varphi(q')}
\sum_{\chi\bmod q'}
|W_q(\chi) A(\chi) B(\chi)|, \tag{4}
```

where

```math
W_q(\chi)=\sum_{a\in\mathcal U_q} w_q(a)\chi(a),\quad
A(\chi)=\sum_{\rho\in\mathcal D_g}\chi(\rho/g),\quad
B(\chi)=\sum_{h'\in\mathbb Z}\psi(h'/Y)\chi(h').
```

Taking absolute values after expansion permits us to omit the conjugates. The principal characters contribute $`\lesssim D_g^2 n J/Q`$ by direct counting. We use $`\varphi(q')\gtrsim Q'`$ by the divisor bound.

## 3. Character moments

Restrict the other characters in (4) to conductors $`f\asymp F`$ in a dyadic range, and denote the sum with these weights by $`\mathcal E`$. We claim

```math
\mathcal E|W_q|^2\lesssim D_g n g U,\qquad
\mathcal E|A|^4\lesssim Q'^2 D_g^2/F,\qquad
\mathcal E|B|^4\lesssim D_g(F/Q') J'^2. \tag{5}
```

The first follows by orthogonality on all characters, since at most $`g`$ classes of $`a`$ reduce to a given residue modulo $`q'`$.

We recall two elementary estimates. For primitive characters $`\chi_0\bmod f`$, $`f>1`$, additive Fourier inversion of $`\chi_0`$ on residues modulo $`f`$ has coefficients on the units of modulus $`1/\sqrt f`$, proportional to $`\overline{\chi_0}`$ there and zero elsewhere. Indeed at a nonunit frequency multiplication by a unit trivial after reduction to its smaller denominator preserves the additive phase and can change the primitive character, so the coefficient vanishes. Unit frequencies are related by permutation, and Parseval gives the modulus.

First, for coefficients $`b_m`$ supported on $`1\le m\le L`$,

```math
\sum_{f\asymp F}\sum_{\chi_0\bmod f}^{*}
  \left|\sum_m b_m\chi_0(m)\right|^2
  \ll(F^2+L)\sum_m|b_m|^2, \tag{6}
```

where the star restricts to primitive nonprincipal characters. By the preceding formula and orthogonality, each inner sum is at most the sum of squared values of $`\sum_m b_m e^{2\pi i m t}`$ at reduced fractions of denominator $`f`$. These fractions have spacing $`\gg F^{-2}`$ across the range. Use disjoint intervals of length a sufficiently small constant times $`(F^2+L)^{-1}`$ about the sample points. Each value squared is bounded by a constant times the average square on the interval plus the squared length times the average square of the derivative, by integrating differences and Cauchy. Summing and using Parseval gives (6).

Second, at fixed $`f`$ the smooth short sum has

```math
\sum_{\chi_0\bmod f}^{*}\left|\sum_h
\psi(h/L)\chi_0(h)\right|^4
  \lesssim f L^2. \tag{7}
```

For $`L\le\sqrt f`$ square inside and use orthogonality, with products of indices nonzero of magnitude $`O(L^2)`$ and of subpower multiplicity by the divisor bound. This applies to signed indices as well and gives the bound since only $`O(1)`$ such products are in any one residue class. More generally for weights of size $`O(1)`$ on $`0<|h|\lesssim T`$ this gives $`\lesssim f T^2(1+T^2/f)`$ on the right, by Cauchy within residue classes.

For $`L>\sqrt f`$ use the primitive additive formula and Poisson summation, giving up to a constant phase

```math
\frac{L}{\sqrt f}\sum_{h\ne0}
\overline{\chi_0}(h)\widehat\psi(h L/f)
```

after possibly changing sign in the transform. The convention is the transform with additive phase $`e^{-2\pi i t x}`$. Dyadically split $`|h|\asymp T`$, $`T\ge1`$. Use the preceding fourth moment for these indices with the rapid decay factor $`(1+T L/f)^{-4}`$ in fourth root. Since $`f/L<\sqrt f`$, the geometric sums give a bound $`\lesssim (f(f/L)^2)^{1/4}`$ before the prefactor $`L/\sqrt f`$, proving (7). In these dyadic estimates one may truncate at $`T`$ a sufficiently large fixed power of $`H`$ with arbitrarily small power error by decay, so all divisor losses are subpower.

For $`\chi`$ induced by $`\chi_0`$, expand the further coprimality test modulo $`q'`$ by Möbius inversion over $`e\mid q'`$. These expansions in $`A`$ and $`B`$ cost subpowers in fourth powers by Hölder. For $`B`$, each $`e`$ gives (7) at length $`Y/e`$, up to a factor of modulus at most one. At fixed $`q'`$ there are subpower many choices of $`f\mid q'`$ and $`e\mid q'`$. Summing with the weights of (4) proves the last bound of (5).

For $`A`$, multiples of $`e`$ in the expanded sum give

```math
\chi_0(e)\sum_{\rho\in\mathcal D_{ge}}
\chi_0(\rho/(ge)).
```

Require $`(e,f)=1`$ since otherwise this vanishes. At fixed $`e,f`$ the number of $`q'`$ with both divisibilities is $`\ll Q'/(e f)`$. Use this multiplicity and drop all further restrictions on $`q'`$. Then square the preceding character sum inside the absolute fourth power. Its coefficients are supported on products of size $`\ll(Q'/e)^2`$, with sum of squares $`\lesssim D_{ge}^2`$ by the divisor bound. Thus (6) gives

```math
\mathcal E|A|^4
  \lesssim\sum_{e\ll Q'}\frac{1}{e F}
  \left(F^2+(Q'/e)^2\right)D_{ge}^2
  \lesssim Q'^2 D_g^2/F,
```

using $`F\lesssim Q'`$. This proves (5).

## 4. The two contributions

Using Hölder with exponents $`2,4,4`$ in (5), we obtain

```math
\mathcal E|W_q A B|\lesssim
D_g^{5/4} Q^{1/4}\sqrt{n U J}.
```

Here the factor $`\sqrt g`$ is cancelled by the square root of $`J'=J/g`$. Also $`\sum_g D_g\lesssim D`$ by the divisor bound. Thus (3) and (4) imply

```math
D n z\lesssim D^2 n J/Q+D^{5/4} Q^{1/4}\sqrt{n U J}.
```

The first term divided by the left side is, using (2) and $`z\lesssim J`$,

```math
\frac{D J}{Q z}\lesssim\frac{K z}{X}
  \lesssim \frac{K^3}{X^2}.
```

The second ratio satisfies

```math
\frac{D^{1/4}Q^{1/4}\sqrt{U J}}{z\sqrt n}
  \lesssim\frac{D^{3/4}Q^{1/4} P}{\sqrt{X K'} z^{3/2}}
  \lesssim\frac{K^{1/4}Q^{1/4} P^{1/4}}{\sqrt X}
  \lesssim (K^3/X^2)^{1/4}.
```

Both bounds save fixed powers because $`K^3/X^2\lesssim H^4/N^2`$. This contradiction proves (1) on every actual dyadic band with some fixed $`c,c_0>0`$. Summing over smaller offsets by Cauchy gives (1) also with all $`|t-a/q|\le U/X`$, decreasing $`c`$ if needed. The deletion still costs only $`o(K)`$ points.
