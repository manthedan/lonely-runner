# The planar comparison

[Main results and proof index](README.md)

## 1. Claim

We work in dimension two with $`I=L_1\le L_2=J`$ and $`J\ge H^{1+\Delta}`$. We use [the determinant setup](../dense-boxes/transverse.md#1-setup-and-estimate) with $`I`$ permitted to be one. In the range below our claim is [the comparison of the planar Fourier sum to the real main term](../dense-boxes/plane.md#1-comparison) with the pair gcd conditions on the multipliers omitted on the left. This suffices for the same transverse bound since its use there is as an upper bound with nonnegative weights.

## 2. Parameters and Fourier formula

Take $`0<\Delta\le 1/8`$, decreasing it if necessary, and put $`\xi=\Delta/100`$, $`\beta=\xi/100`$. At $`J\ge H^{2+\xi}`$ apply [the previous theorem](pairs.md#4-the-plane) with parameter $`\xi`$. We now treat

```math
H^{1+\Delta}\le J\le H^{2+\xi}.
```

Here $`K=H^{o(1)}`$ and $`H\to\infty`$. In particular $`I\le J`$ and $`N=IJ/K`$ are polynomial in $`H`$. The speed and nonzero short-coordinate divisor counts are therefore $`H^{o(1)}`$ directly.

Use [the determinant setup](../dense-boxes/transverse.md). Take $`n=(A,B)`$, $`A,B>0`$ coprime. For the preliminary pair cuts one may impose the determinant bound first, so the pairs are independent. The number of independent ordered pairs with speed gcd exceeding $`D`$ is $`O((IJ)^2/D)`$ by [plane normalization](../no-kernel/geometry.md#2-common-factors-after-restriction-to-a-plane), since $`g_W=1`$. This replaces the squared multiple bound both there and in [the primitive coefficient argument](../dense-boxes/argument.md#3-bounding-the-primitive-relation). The short-coordinate condition and $`J\gg H`$ still allow complete counts in the long coordinate for the remaining minor test through $`4H`$. Use the original prime weights through $`H^4`$.

Pass to a subsequence with $`I\ge H^\varepsilon`$ for fixed $`0<\varepsilon\le\xi`$, or with $`I=H^{o(1)}`$, in which case set $`\varepsilon=\xi`$. Put

```math
\eta=\varepsilon/10^4,\qquad c=\eta/10^5,\qquad
\rho=\eta/10^9,\qquad r=H^{-\rho}.
```

In the [planar comparison](../dense-boxes/plane.md#1-comparison) write $`Y=R=H/g=H^{1-o(1)}`$, $`0<|k|\le12K/g`$ and omit the pair gcd conditions from its left side. The remaining cuts and the right side stay unchanged. We prove this modified equality with error $`O(H^{-c})`$. Write the two scalar coordinates as $`x,y`$ and the frequencies as $`\theta,u`$. The label weights are $`|f_i(x,y)|\le H^{o(1)}`$ supported in $`0<|x|\le I`$, $`|y|\le J`$, with the original determinant cut on their product support.

With $`e(v)=\exp(2\pi\mathrm i v)`$ put

```math
\begin{aligned}
  F_{i,x}(u)&=J^{-1/2}\sum_{|y|\le J} f_i(x,y)e(yu),\\
  P_i(\theta,u)&=I^{-1}\sum_{0<|x|\le I}e(x\theta)F_{i,x}(u),\\
  B_i(\theta,u)&=Y^{-1}\sum_{h\in\mathcal I_i}P_i(h\theta,h u),
    \qquad \mathcal I_i=\{h\in\mathbb Z:h/Y\in E_i\}.
\end{aligned}
```

Each $`\mathcal I_i`$ is an interval in $`r^2Y/2\le |h|\le5Y`$. The left side of the comparison is

```math
\frac{I K^2Y^2}{\sqrt J}
\int_{\mathbb T^2} e(-k(B\theta-Au))\prod_i B_i(\theta,u)
\,d\theta\,du. \tag{1}
```

Indeed the factors before averaging in [the usual normalization](../dense-boxes/intermediate.md#1-fourier-sum) are $`(K/\sqrt J)P_i`$.

Use long-coordinate rational arcs

```math
u=\gamma/q+w/(YJ),\qquad (\gamma,q)=1,\quad
q\le Q,\quad |w|\le Q/q,\qquad Q=H^{1+\xi}. \tag{2}
```

They are disjoint since $`Q^2/(YJ)\to0`$. Denote their complement by $`\mathfrak m`$. Set

```math
L=\lfloor\sqrt{Y^3/J}\rfloor,\qquad
D=\lfloor Y/L\rfloor,\qquad R_0=YD\asymp\sqrt{YJ}.
```

Here $`L\asymp\sqrt{Y^3/J}`$, $`D\asymp\sqrt{J/Y}`$, $`D\gg H^{\Delta/2}`$ eventually, $`L\le Y`$ and $`D^2Y\asymp J`$.

Put also

```math
Q_0=\sqrt J/H^{1/8},\qquad
\ell(u)=\min_{q\ge1}\max(q,YJ\|q u\|).
```

Here $`H^{3/8}\le Q_0\le H^{9/10}`$ and $`\mathfrak m=\{u:\ell(u)>Q\}`$. In fact if $`\ell(u)\le Q`$ there is exactly one representation (2), and $`\ell(u)=q\max(1,|w|)`$ there. A minimizing denominator can be reduced without increasing either term of the maximum.

## 3. Proof index

* On $`\ell(u)\le Q_0`$, [the central arcs](center.md) give the main term and an error $`O(H^{-c})`$.
* On the rest of the circle, write $`F_{i,x}=G_{i,x}+R_{i,x}`$, the sum of a clipped trigonometric polynomial and a remainder, using [the construction](tail.md#2-clipping-and-smoothing). For $`W_i^2=I^{-1}\sum_x|G_{i,x}|^2`$, the clipped factors satisfy

```math
\begin{gathered}
\deg G_{i,x}\le2J,\quad
\sum_x\|G_{i,x}\|_2^2\le I H^{o(1)},\quad
\sum_x\|\widehat G_{i,x}\|_\infty^2\le(I/L)H^{o(1)},\quad
W_i^2\le L H^{o(1)}.
\end{gathered}
```

The [progression argument](offdiagonal.md) uses these bounds to estimate the cubic integral of each clipped factor. Hölder then makes the term with all three clipped factors $`O(H^{-c})`$.
* For all terms with a remainder we use separate arguments on [the intermediate rational arcs](rational.md), $`Q_0<\ell(u)\le Q`$, and [the minor arcs](tail.md), $`\ell(u)>Q`$. Both give $`O(H^{-c})`$.

Thus the modified planar comparison holds. The [parallel-section bound](../dense-boxes/plane.md#2-a-sum-of-parallel-sections) uses exactly this main term and $`c>200\rho`$ as required. All scored hits remaining after the pair cuts are included, so this proves the transverse estimate. The [uniform conclusion](../dense-boxes/argument.md#5-uniformity) applies with $`\Delta`$ fixed during the diagonal argument. The pair-height, discarded-gcd and path estimates are unchanged. Indeed in this new range $`N\le H^{4+2\xi+o(1)}`$, and $`H\le N`$ eventually since $`NK\ge J\ge H^{1+\Delta}`$ and $`K=H^{o(1)}`$. In dimension two no projection is needed. This completes the proof given the Fourier estimates.
