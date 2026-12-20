# Expanding the cutoff and identifying the main term

[Main theorem](README.md#1-the-result) · [Remaining terms](residual.md)

## 1. The scales

We use the expansion in [Box Outside §4](../box-outside/transfer.md#4-two-forms-of-the-sum). Define

```math
\alpha_\ell=\sum_{j\mid\ell,\ j\le T}\mu(\ell/j).
```

Then $`\sum_{\ell\mid n}\alpha_\ell=1_{n\le T}`$ for positive integers $`n`$. We have $`\alpha_1=1`$, $`\alpha_\ell=0`$ for $`1<\ell\le T`$, and $`|\alpha_\ell|\lesssim1`$ in the polynomial range in use. Write

```math
\begin{aligned}
  a&=(\ell,\operatorname{lcm}_i B_i),& d&=\ell/a,&
  e_i&=a/(a,B_i),\\
  w_i&= e_i v_i,&
  M_i&= U_i/(d e_i),& D&=H/d.
\end{aligned}
```

Thus $`\ell\mid B_i m_i`$ requires exactly $`m_i=d e_i k_i`$ with $`k_i`$ integral, by prime exponents. The $`a,e_i`$ are subpower and depend on $`\ell`$ only through $`a`$. We keep only terms with nonempty multiplier ranges and nonzero $`\alpha_\ell`$, so $`1\lesssim D\le H`$ and $`M_i\asymp_* D`$. Also $`d\gtrsim H^{1/10}`$ unless $`\ell=1`$. In particular

```math
\sum_{\ell}\frac{|\alpha_\ell|}d\lesssim1. \tag{3}
```

Fix the separate weights for now, suppressing $`\omega`$. Orthogonality gives

```math
\begin{aligned}
  G_i(u)&=\frac1N\sum_{v_i\in V_i} c_i(v_i)
    \sum_{k}\psi_i(k/M_i)e(k w_i u),\\
  \mathcal I
  &=\mathbb E_\omega\sum_\ell\frac{\alpha_\ell}d\,
    \frac N D\int_{\mathbb T} G_1 G_2 G_3\,du.
\end{aligned} \tag{4}
```

Before changing the variable from $`t`$ to $`u=d t`$, each frequency is $`k w_i d=v_i m_i`$.

The lists of $`w_i`$ retain the geometric exclusions, with $`\kappa`$ replaced by $`\kappa/2`$ if necessary for large $`N`$. Indeed the inverse image of a grid of step $`s`$ under multiplication by $`e_i`$ lies in a grid of step $`s/(s,e_i)`$ of no greater length. If a common progression (1) holds for the scaled labels with $`\kappa/2`$, write $`B=\prod e_i`$. The original labels of all three roles in question are of the form

```math
(a_* x+b_* y)/B,\quad |x|\le B I,\quad |y|\le B J
```

where $`a_*,b_*`$ are the progression steps. Assume $`I\ge J`$ by exchange. The pairs satisfying $`B\mid a_* x+b_* y`$ have an integer basis $`(c,0),(f,d_0)`$ with $`1\le c,d_0\le B`$ and $`0\le f<c`$, by taking the least positive first-axis and second coordinates in turn. Their coefficients are bounded by $`2B^2 I,B J`$ respectively. Taking the two integer images of this basis gives the forbidden common progression on the original lists. All exclusions pass to sublists.

Fix for now $`0<\gamma<\min(1/500,\kappa/100)`$, to be made sufficiently small, and $`0<\eta<\gamma/20`$. For $`D\ge H^\gamma`$ let $`Z_i`$ be the part of $`G_i`$ on labels with $`q\mid w_i`$ on each arc

```math
u=z/q+s/(Y_i M_i)\bmod1,\quad
(z,q)=1,\qquad q\le (Y_i/N)M_i H^\eta,\qquad |s|\le H^\eta,
  \quad Y_i=e_i N h_i. \tag{5}
```

Off the arcs set $`Z_i=0`$. Put $`Z_i=0`$ everywhere for $`D<H^\gamma`$. Write $`R_i=G_i-Z_i`$. Arcs in any roles are disjoint unless they have the same reduced center. Indeed the sum of the radii times the product of the denominators is $`\lesssim H^{2+3\eta}/N=o(1)`$.

Write $`\nu_{i,q}=N^{-1}\#\{v_i:q\mid w_i\}`$. By divisors $`\sum_q\nu_{i,q}\lesssim1`$, and by size $`q\nu_{i,q}\lesssim H`$. On (5), Poisson summation on the multiplier for each label gives, for any fixed $`J>0`$,

```math
|Z_i|\lesssim D\nu_{i,q}(1+|s|)^{-J}. \tag{6}
```

Indeed the phase at the center is integral and $`w_i s/(Y_i M_i)`$ has magnitude $`o(1)`$. All terms other than the Fourier transform at $`-s w_i/Y_i`$ multiplied by $`M_i`$ are negligible to arbitrary power at each label. Throughout, a fixed large power in such a bound requires only finitely many derivative estimates.

## 2. Three central factors

Use the exact average over weights in (4) here and in §3. On its support, $`(w_1,w_2)\lesssim1`$. Thus in the product of three central terms $`q\mid(w_1,w_2,w_3)`$ and so $`q\lesssim1`$. For fixed labels and numerator $`z`$, (6) before averaging labels gives a bound $`\lesssim D^3/(N H D)`$ for the integral. After multiplication by $`N/D`$ this costs $`\lesssim D/H=1/d`$. The terms with $`\ell>1`$ therefore save a power even after (3).

For $`\ell=1`$ we have $`w_i=v_i`$ and $`M_i=U_i`$. Write the real offset as $`s/(NH^2)`$ simultaneously for all roles. The intersection of the three windows contains $`|s|\le H^{\eta/2}`$ eventually. In (6) we can use the leading terms of Poisson summation and extend the $`s`$ integral to the real line, with an error smaller than any fixed negative power of $`H`$. This follows from $`v_i U_i/(N H^2)\asymp_*1`$. The resulting integral per label triple and reduced center, including $`N/H`$, is

```math
\frac{U_1 U_2 U_3}{H^3}
\int_{\mathbb R}
\prod_i\widehat\psi_i\left(-\frac{v_i U_i}{N H^2}s\right)ds.
```

Summing the numerators over all denominators dividing $`(v_1,v_2,v_3)`$ multiplies this by the gcd. This gives exactly the main term of (2).

## 3. Two central factors

Consider $`Z_j Z_k R_i`$ with distinct indices. There is a common reduced denominator $`q`$ dividing $`w_j,w_k`$, and $`(q,w_i)\lesssim1`$ on the support of the weights. Name the central roles so that $`j=1`$ or $`2`$. Fix $`0<\lambda<\min(1/100,\kappa/10)`$.

For $`q\ge H^{1-\lambda}`$ we have $`\nu_{j,q}\le H^{-\kappa/2}`$ eventually since all these labels are in the grid of step $`q`$ and length $`\lesssim N H^\lambda`$. At fixed real offset sum over reduced numerators before taking absolute values. The central terms are independent of the numerator. At this denominator a label in the remaining role cannot be divisible by $`q`$, and no arc with a different center intersects the central windows. Thus it contributes its full sum. The Ramanujan bound gives

```math
\left|\sum_{z\bmod q,\ (z,q)=1}\sum_m
\psi_i(m/M_i)e\left(m w_i(z/q+\theta)\right)\right|
  \lesssim \sum_{|m|\asymp_* D}(m,q)\lesssim D
```

uniformly in the common offset $`\theta`$, by $`(q,w_i)\lesssim1`$ and divisors. Using the real integral from (6) as in §2, the bound including $`N/D`$ is

```math
\lesssim (D/H)\sum_{q\ge H^{1-\lambda}}
\nu_{j,q}\nu_{k,q}\lesssim H^{-\kappa/2}.
```

For $`q<H^{1-\lambda}`$ the remaining label's contribution at offsets in the two central windows can instead be summed in absolute value over the reduced numerators and integrated in $`s=Y_j M_j\theta`$ with weight $`(1+|s|)^{-4}`$ at cost $`\lesssim q`$. This is [Wiener Cubics (3)](../wiener-cubics/mixed.md#2-a-residue-sum-with-the-origin-removed) at a single label. Indeed the nonzero differences $`w_i z/q-n`$ are summed there at cost $`\lesssim q`$, and the zero difference can occur only for $`q\mid w_i`$. In this case $`q\lesssim1`$ by the pair restriction, and the label is subtracted throughout its own window, with only negligible Poisson tails outside. This gives the bound including $`N/D`$

```math
\lesssim\sum_{q<H^{1-\lambda}}
(q/H)\nu_{j,q}\nu_{k,q}\lesssim H^{-\lambda}.
```

This finishes the terms with two or three central factors, including the sum (3). It remains to estimate

```math
R_1R_2R_3+Z_1 R_2R_3+R_1 Z_2R_3+R_1R_2 Z_3. \tag{7}
```

For these terms we can and do fix the separate weights, without any gcd restriction on the labels.
