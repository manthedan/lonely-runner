# Local mass on the intermediate region

[Main results and proof index](README.md)

Use [the frequency regions](all-boxes.md#3-the-frequency-regions) and [the notation of (9)](sample.md#4-the-square-estimate). We prove that the intermediate region contributes $`O(T^{-1})`$ to (2). We also bound the mass of $`A_G`$ there for the clipping argument.

## 1. Fourier coefficients

For any polynomial $`G`$ of coordinate degrees $`O(L_i)`$ with $`\|G\|_2\lesssim1`$ one has

```math
\int A_G\lesssim1,\qquad
|\widehat{A_G}(s)|\lesssim 1/Y\quad(0\ne s\in\mathbb Z^2).
```

Indeed $`h\mid s`$ leaves only subpower many $`h`$ and every coefficient of $`|G|^2`$ is at most its integral. If $`G`$ has zero constant term, Parseval gives

```math
\int |B_G|^2\lesssim1/Y \tag{10}
```

since each nonzero frequency $`h b`$ has subpower many factorizations.

For the original $`F`$ in (2) we have in addition

```math
\left|\widehat{\,Y|B|^2\,}(s)\right|\lesssim r^{-2}/Y
  \quad(0\ne s\in\mathbb Z^2). \tag{11}
```

Indeed count representations $`h b-h'b'=s`$. For fixed $`b`$ with $`\det(s,b)\ne0`$ the integer $`h'`$ divides this determinant. For each of the subpower many choices the congruence $`h b\equiv s\bmod |h'|`$ places $`h`$ in one class modulo $`|h'|/\gcd(h',b_1,b_2)`$, where $`b_1,b_2`$ denote the scalar coordinates of $`b`$.
The content is subpower and $`|h'|\ge r^2Y/4`$, so there are $`\lesssim r^{-2}`$ choices, each determining $`b'`$. For $`\det(s,b)=0`$, both rows lie on the line of $`s`$, with subpower many choices by the content restriction. Then $`h`$ determines $`h'`$. In total this gives $`\lesssim P r^{-2}+Y`$ representations. The weight of each in (11) is $`\lesssim1/(P Y)`$, as required since $`Y\le P`$.

## 2. The local estimate

Let $`Z`$ be either $`A_G`$ as above or $`Y|B|^2`$ for the original factor. Split the intermediate region into subpower many pieces with $`p,t`$ in dyadic ranges $`p_0/2<p\le p_0`$, $`t_0/2<t\le t_0`$. On each piece $`\mathcal S`$ we prove

```math
(1+p_0+t_0/X)\int_{\mathcal S} Z
  \lesssim T^{-500000}. \tag{12}
```

We subdivide once according to the approximation used below. These sums are finite, since $`p,t`$ and their inverses are polynomially bounded.

Use the elementary fact that for $`0<a\le1/4`$ the test $`\|x\|\le a`$ has a nonnegative trigonometric majorant with constant coefficient $`O(a)`$ and absolute coefficient sum $`O(1)`$. Take a sufficiently large constant times a Fejér kernel of order comparable to $`1/a`$ divided by its order, using a sufficiently small implicit constant in the order so the kernel stays comparable to its maximum on the interval.

First whenever $`t_0\ge X/U^5`$ use the union of tests

```math
\|b\cdot\omega\|\le 2/(Y t_0),
  \qquad 0\ne b\in\mathbb Z^2,\qquad |b/L|\le 2/t_0.
```

Each integral against $`Z`$ costs $`\lesssim r^{-2}/Y`$ by §1 and the majorant, since $`t_0\ge1`$. The number of $`b`$ is $`O(P/t_0^2+J/t_0)`$, including vectors on the axes. Thus

```math
\int_{\mathcal S}Z
  \lesssim r^{-2}\left(X/t_0^2+T/t_0\right). \tag{13}
```

If $`1+p_0+t_0/X\le 100 U^5 t_0/X`$ this gives (12) by (1).

We may therefore assume $`1+p_0+t_0/X>100 U^5 t_0/X`$ or $`t_0<X/U^5`$. In either case $`p_0>T^{-20000}`$ unless (13) already suffices. We have $`1+p_0+t_0/X\ll1+p_0`$. Choose a minimizing $`q`$ for $`p`$ and write $`\omega=\gamma/q+w/(Y L)`$ using nearest integers. Then

```math
p^{-1}=(q/Y)\max(1,|w|_\infty),\qquad
(\gamma_1,\gamma_2,q)=1.
```

Reduction to a smaller denominator would strictly decrease the quantity minimized. In particular $`q\le YU`$.

If $`|w|_\infty\le U`$, regularity must fail. There is $`b\ne0`$ with $`b\cdot\gamma\equiv0\bmod q`$, $`|b/L|< U^3 q/P`$. Therefore $`Y\|b\cdot\omega\|\le 2 U^4 q/P`$ and

```math
t\ge P/(2U^4 q)\ge X p/(2U^4).
```

This implies $`t_0\ge X/U^5`$ and $`1+p_0+t_0/X\le100 U^5 t_0/X`$ since $`p_0>T^{-20000}`$, so (13) applies.

Finally if $`|w|_\infty>U`$, then $`q\le2Y/(p_0 U)`$. Use the union over these denominators of

```math
\|q\omega_i\|\le 2/(p_0 L_i)\quad(i=1,2).
```

The product majorant has constant coefficient $`O(1/(p_0^2 P))=O(1/Y)`$ by (1). Its other terms cost $`\lesssim r^{-2}/Y`$ in total by §1. Thus the integral of $`Z`$ is $`\lesssim r^{-2}/(p_0 U)`$. Multiplying by $`O(1+p_0)`$ proves (12).

## 3. Cubic estimate

For the original $`F`$ one has $`A_F\lesssim X W`$ pointwise. Indeed at most $`O(W)`$ arguments visit a given frequency rectangle of sides $`1/I,1/J`$ by [lattice counting](sample.md#1-lattice-counts), and the sum of squared suprema over the rectangles is $`\lesssim P`$ by [rectangular sampling](../dense-boxes/fourier.md#1-sampling-and-rational-boxes).

Take $`D=T^4`$ in [the square estimate (9)](sample.md#4-the-square-estimate). Put $`W_0=1+p_0+t_0/X`$. By that estimate, (12), and the pointwise bound just proved,

```math
\begin{aligned}
  \int_{\mathcal S}|B|^4
  &\lesssim r^{-4}D^2 Y^{-2} X W_0
    \int_{\mathcal S} A_F
    +r^{-8} X Y^{-2} D W_0\\
  &\lesssim r^{-8}D^2 X Y^{-2} W_0.
\end{aligned}
```

Cauchy–Schwarz with (12) for $`Y|B|^2`$ gives

```math
\frac{Y^2}{\sqrt P}\int_{\mathcal S}|B|^3
  \lesssim r^{-4}D T^{-250000}.
```

Hölder on the three factors and summation over the pieces prove the intermediate-region bound.
