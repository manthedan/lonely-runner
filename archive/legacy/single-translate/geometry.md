# A vertical mesh at a fixed determinant

[Theorems](README.md) · [High speeds](high.md) · [Intermediate speeds](intermediate.md)

## 1. Parameters and reduction

Suppose the estimate (5) in [Theorem 3](README.md#2-a-comparison-on-three-lists) fails for every fixed positive exponent. Use a sequence of counterexamples with exponents $`\xi_N\downarrow0`$ and $`N\to\infty`$, and write

```math
L=\lfloor N^{1+\xi_N}\rfloor,\quad
v_x=A+gx,\quad 1\le x\le L,\qquad
\mathbb E S_{\mathrm{off}}-\Pi>N^{-\xi_N}. \tag{7}
```

All estimates below refer to this sequence. A subpower bound is $`N^{o(1)}`$ in absolute value. Use a fixed finite hierarchy of parameters

```math
R_0\prec R_1\prec R_2\prec R_3
```

each tending to infinity and subpower, where $`R_i^C=o(R_{i+1})`$ for every fixed $`C`$. Take $`R_0`$ at least $`N^{\xi_N}`$, $`\log N`$ and the largest divisor count of an integer in $`[N^{100}]`$, possible by the divisor bound. Such a hierarchy exists, for instance by replacing $`\log R_i`$ by its geometric mean with $`\log N`$ at each step. A bound $`R_i^{O(1)}`$ allows any fixed exponent. We will obtain total error $`o(1/R_0)`$, contradicting (7).

For any two labels at different centers the probability of their simultaneous hits is at most $`4K^2/N^2`$ by [the displacement calculation](../narrow-spread/geometry.md#1-a-pair-at-different-centers). Hence a deleted family of pairs costs at most $`4K_1K^2/N^2`$ per pair in expected score. We use this before any relaxation of the scores.

Omit labels below $`M/R_1`$. If any exist, $`M(1-1/R_1)\le gL`$, so there are at most $`1+2L/R_1`$ in each list. The deletion costs $`o(1/R_0)`$ by the pair bound. Split the remaining triples by ordering their indices, renaming the positions so

```math
x<z<y,\qquad q=y-x,\quad h=z-x.
```

Ties cannot contribute, since at the same speed a hit has only one numerator for large $`N`$. Let $`n_x,n_y,n_z`$ be the three hit numerators. Write

```math
c=\gcd(q,h),\qquad Q=q/c,\quad H=h/c,\qquad
\ell=Q(n_z-n_x)-H(n_y-n_x).
```

Noncollinearity is exactly $`\ell\ne0`$.

Round each scaled radius up to a multiple of $`1/R_1`$. At the rounded radius add another $`1/R_1`$ and convolve the interval indicator with a smooth even probability bump of radius $`1/R_1`$ nonincreasing on the positive axis. This gives majorants $`\psi_x,\psi_y,\psi_z`$ of the hit tests, fixed on the corresponding sublists of rounded radii. They are even, nonnegative, at most one, and nonincreasing on the positive axis. Each integral is at most twice the original radius plus $`4/R_1`$. Use a rescaled fixed bump, so all derivatives of fixed order have bounds $`R_1^{O(1)}`$. There are $`R_1^{O(1)}`$ products of sublists, with the labels separated by position in each product. We may continue deleting pairs at the original cap cost. For the remaining triples use the full smoothed product as an upper bound at every $`\ell\ne0`$.

## 2. Exact count

Fix one ordered product and put

```math
\Psi(s,e,f)=\psi_x(s)\psi_y(s+e)\psi_z(s+f).
```

Here and below these functions are fixed by the rounded radii. Write the errors as

```math
\begin{aligned}
  s&=N(v_x t-n_x), & e&=N(gqt-(n_y-n_x)),\\
  f&=N(ght-(n_z-n_x))=(H/Q)e-N\ell/Q.
\end{aligned}
```

On the support, $`|s|,|e|,|f|\ll 1+K`$. In particular we can use

```math
1\le|\ell|\le C(1+K)Q/N,\qquad
Q\ge N/(C(1+K)),\qquad c,|\ell|\le R_0^{O(1)} \tag{8}
```

with one absolute $`C`$, since $`0<h<q`$. For each such $`\ell`$ write

```math
d=\gcd(v_x,gc)=\gcd(v_x,c),\quad B=gc/d,\quad
X=v_x/d,\qquad Z=v_z/d=X+BH.
```

The equality for $`d`$ uses $`\gcd(A,g)=1`$. With $`\bar H`$ an inverse modulo $`Q`$ define

```math
\theta\equiv-\ell X\bar H/Q\pmod1,\qquad
P(u)=\frac NB\sum_{i\in\mathbb Z}\int_{\mathbb R}
\Psi\left(\frac NB\left(i+u+\frac{Xe}{NQ}\right),
e,\frac HQe-\frac{N\ell}Q\right)\,de.
```

The contribution of this $`\ell`$ to the integrated product is exactly

```math
\frac{1}{N^2Q}P(\theta). \tag{9}
```

Indeed $`m=n_y-n_x=m_0+jQ`$ where $`m_0\equiv-\ell\bar H\bmod Q`$, and then $`n_z-n_x`$ is determined. Substitute $`t=(m+e/N)/(gq)`$, with Jacobian $`1/(NgcQ)`$. At each $`e`$ the condition $`0\le t<1`$ lets $`j`$ run over a complete residue system modulo $`gc`$. As $`j,n_x`$ vary, $`Xj-B n_x`$ runs over the integers with multiplicity $`d`$ since $`\gcd(X,B)=1`$. This gives (9), with the integer part of $`X m_0/Q`$ absorbed in $`i`$.

## 3. Uniform mean

We have

```math
\overline P=\int_0^1 P(u)\,du=
  \int_{\mathbb R^2}\Psi\left(s,e,\tfrac HQe-\tfrac{N\ell}Q\right)\,ds\,de.
```

As a function of $`N\ell/Q`$ this is the density of $`(H/Q)e-f`$ under the measure $`\Psi(s,e,f)\,ds\,de\,df`$. In the three original error coordinates the transformation has absolute determinant one and the linear form is nonzero. Its density is even and nonincreasing on the positive axis, by convolution of centered unimodal densities. This also follows by writing each as a mixture of centered interval indicators. Integrate from each nonzero mesh point one mesh step toward zero to obtain

```math
\sum_{\ell\ne0}\frac{\overline P}{N^2 Q}
  \le\frac{1}{N^3}\int_{\mathbb R^3}\Psi. \tag{10}
```

Thus the means for all retained triples cost at most $`\Pi+o(1/R_0)`$. The enlargement errors sum to $`O(R_0^{O(1)}/R_1)`$, and each ordered triple occurs only once. The rest of the proof bounds the sum of (9) with $`P(\theta)`$ replaced by $`P(\theta)-\overline P`$.
