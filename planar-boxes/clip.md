# Clipping on the remaining region

[Main results and proof index](README.md)

Here $`\mathfrak m`$ is [the remaining region](all-boxes.md#3-the-frequency-regions), where $`p,t/X\le T^{-20000}`$. We bound the contribution to (2) by $`O(T^{-1/10})`$.

## 1. Pair estimates

Call a nonnegative function $`Z`$ admissible if on a mesh of rectangles of sides $`1/I,1/J`$ the sum of its suprema after a fixed enlargement is $`\lesssim P`$. Thus $`\int Z\lesssim1`$. For

```math
\mathcal H=\{h\in\mathbb Z:r^2Y/8\le|h|\le8Y\},\qquad
\mathcal A(Z)(\omega)=Y^{-1}\sum_{h\in\mathcal H} Z(h\omega)
```

we have $`\mathcal A(Z)\lesssim X`$ on $`\mathfrak m`$ by [the repetition count](sample.md#1-lattice-counts).

For two admissible functions and any integer $`a\ge1`$,

```math
\frac1{Y^2}\sum_{\substack{h,h'\in\mathcal H\\(h,h')=a}}
\int_{\mathbb T^2} Z_1(h\omega) Z_2(h'\omega)\,d\omega
  \lesssim r^{-4}\left(\frac1{a^2}
  +\frac J{Y a}+\frac P{Y^2}\right). \tag{14}
```

Indeed change $`\omega`$ to $`a\omega`$ by Haar invariance. For fixed $`h,h'`$ use the two coprime multipliers $`h/a,h'/a`$. For a pair of specified frequency intervals in coordinate $`i`$ the set of angles has length
$`O(r^{-2}(a+Y/L_i)/(Y L_i))`$.
To see this, the first condition gives $`|h/a|`$ intervals of length $`O(1/(|h/a|L_i))`$. At their centers the second multiplier takes equally spaced values with spacing $`1/|h/a|`$, and on each its variation is $`O(|h'/h|/L_i)`$. Thus $`O(1+Y/(a L_i))`$ of the intervals suffice. Multiply the two coordinate bounds, sum the suprema and use $`O((Y/a)^2)`$ multiplier pairs. This gives (14).

If $`Z_1\lesssim M`$ for some $`1\le M\le P`$, an alternative bound on the left of (14) is $`\lesssim M/a^2`$ by integrating the second test. Summing over $`a`$, with the minimum of $`P/Y^2`$ and $`M/a^2`$ split at $`Y\sqrt{M/P}`$, gives

```math
\int \mathcal A(Z_1) \mathcal A(Z_2)
  \lesssim r^{-4}(1+J/Y+\sqrt{PM}/Y). \tag{15}
```

## 2. Separated sizes

At each position start with the original $`F`$ of (2). Use the five cutoffs $`\sqrt P/T^j`$ for $`j=10000,1000,100,10,1`$. Split $`F`$ into six parts according to which successive range contains $`|F|`$, assigning shared endpoints consistently. Smooth each part by convolution with

```math
V=(2\Phi_{2I}-\Phi_I)\otimes (2\Phi_{2J}-\Phi_J),\qquad
\widehat\Phi_L(n)=(1-|n|/L)_+.
```

These are the usual nonnegative Fejér kernels $`\Phi_L`$ of integral one in each coordinate. After smoothing project away both axes, subtracting the mean in each coordinate successively. The smoothed, projected parts still sum to $`F`$ since $`V`$ reproduces its frequencies and the original coefficients vanish on both axes.

Every resulting part $`G`$ satisfies the polynomial hypotheses of [sampling §3](sample.md#3-the-independent-off-diagonal-polynomial). The degree and $`L^2`$ assertions follow from the bounded convolution mass and orthogonal projection. For the Fourier coefficient bound, the portion above the smallest cutoff has original $`L^1`$ mass at most $`T^{10000}\|F\|_2^2/\sqrt P`$. Use this also for the smallest part by subtraction from $`F`$. The convolution and projection preserve the coefficient bound. In particular (10) applies. All parts have $`\|G\|_\infty\lesssim\sqrt P`$, and each $`|G|^2`$ is admissible by [rectangular sampling](../dense-boxes/fourier.md#1-sampling-and-rational-boxes).

Expand the product of the three factors in (2). For a fixed term at least one of the four internal size ranges was unused. Write its endpoints as $`\sqrt P/T^\alpha,\sqrt P/T^\beta`$ with $`\alpha=10\beta`$, $`\beta\in\{1,10,100,1000\}`$. Each part in the term is small or large in the following sense.

* A small part $`G`$ came from values below the unused range. Then $`|G|\lesssim\sqrt P/T^\alpha`$ by the bounded operator norms in the supremum norm.
* A large part $`R`$ came from above the unused range. There is an admissible $`Z`$ with

```math
|R|\lesssim T^\beta Z/\sqrt P.
```

Indeed before smoothing the selected function is bounded by $`T^\beta |F|^2/\sqrt P`$. Use $`|V|`$ in the convolution and insert the sum of the identity and the averaging operator in each coordinate. These positive convolution operators have bounded mass and preserve admissibility since it holds uniformly under translations.

We use the notation $`B_G,A_G`$ of [sampling §4](sample.md#4-the-square-estimate), so $`A_G=\mathcal A(|G|^2)`$, and likewise for large parts.

## 3. At least one small part

Take $`D=T^{4\beta}`$ in (9). For a small part $`G`$ this gives on $`\mathfrak m`$

```math
|B_G|^2\lesssim r^{-2}(D/Y) A_G+\mathcal E_G,\qquad
\int_{\mathfrak m}\mathcal E_G^2\lesssim r^{-8}X/(Y^2 D).
```

By (15), $`\int A_G^2\lesssim r^{-4} X/T^\alpha`$, and the same estimate holds with one copy replaced by $`\mathcal A(Z)`$ for any admissible $`Z`$. We used (1) here to absorb the $`1+J/Y`$ term. Thus

```math
\int_{\mathfrak m}|B_G|^4\lesssim
r^{-8}\frac X{Y^2}\left(D^2 T^{-\alpha}+D^{-1}\right).
```

If two or more parts are small, use this estimate on two positions and (10) at the third. Hölder gives a total cost after the normalization of (2) at most

```math
\lesssim r^{-4}(D^2 T^{-\alpha}+D^{-1})^{1/2}.
```

For exactly one small part it suffices to estimate the product $`|B_G| |B_R|^2`$ for either large part by the arithmetic-geometric mean inequality. The large-part bound and $`\mathcal A(Z)\lesssim X`$ on $`\mathfrak m`$ give

```math
|B_R|^2\lesssim \frac{T^{2\beta}}P \mathcal A(Z)^2
  \lesssim \frac{T^{2\beta}}Y \mathcal A(Z),\qquad
  \sup_{\mathfrak m}|B_R|\lesssim T^\beta\sqrt P/Y.
```

Bound $`|B_G|`$ by the two square roots from (9). After normalization the first costs at most

```math
\begin{aligned}
  &\lesssim \frac{Y^2}{\sqrt P} r^{-1}\sqrt{\frac DY}
    \left(\int |B_R|^2\right)^{1/2}
    \left(\frac{T^{2\beta}}Y\int A_G \mathcal A(Z)\right)^{1/2}\\
  &\lesssim r^{-3}(D T^{2\beta-\alpha})^{1/2}.
\end{aligned}
```

By Hölder the second costs

```math
\begin{aligned}
  &\lesssim \frac{Y^2}{\sqrt P}
    \left(\int_{\mathfrak m}\mathcal E_G^2\right)^{1/4}
    \left(\sup_{\mathfrak m}|B_R|\right)^{1/2}
    \left(\int |B_R|^2\right)^{3/4}\\
  &\lesssim r^{-2}(T^{2\beta}/D)^{1/4}.
\end{aligned}
```

All these bounds are $`O(T^{-1/4})`$.

## 4. Three large parts

Expand the three multiplier averages. First keep triples of multipliers having some pair gcd at most $`Y/T^{10000}`$, taking absolute values of the summands. For the first two positions of such a pair the integral of their normalized absolute product sum is at most

```math
\lesssim \frac{T^{2\beta}}P r^{-4}
  \left(1+\frac JY+\frac X{T^{10000}}\right)
  \lesssim \frac{r^{-4}T^{2\beta}}{Y T^{10000}}
```

by summing (14) for the two admissible large-part majorants over the indicated gcds. The third absolute average is at most $`T^\beta\sqrt P/Y`$ up to subpower factors on $`\mathfrak m`$ as in §3.
The normalized cost is therefore $`\lesssim r^{-4}T^{3\beta-10000}`$.

The remaining triples have common gcd $`m\ge Y/T^{21000}`$, by taking the lcm of two pair gcds at a shared position. There are $`O(Y T^{63000})`$ such triples since each multiplier divided by $`m`$ has magnitude at most $`6 T^{21000}`$. At each fixed triple, before multiplier normalization the integral

```math
\int e(-v_*\cdot\omega)\prod_i R_i(h_i\omega)\,d\omega
```

over the full torus vanishes. The three factors have frequencies divisible by $`m`$ in both coordinates, while $`m>|k|`$ and $`(A,B)=1`$. Therefore we can subtract the regular and intermediate pieces.

At a fixed triple the regular arcs cost $`\lesssim\sqrt P\,U^{-2}`$ by [the large gcd estimate (6)](unit.md#4-a-large-common-divisor-on-the-regular-arcs). This gives total normalized cost $`\lesssim T^{63000} U^{-2}`$ since the multiplier averages and (2) give a factor $`K^2/(Y\sqrt P)`$.

For the intermediate integral use the supremum $`O(\sqrt P N^{o(1)})`$ on the third part and bound the product of the first two by the sum of their squares. For each fixed $`h_1`$ there are $`\lesssim T^{42000}`$ relevant pairs $`h_2,h_3`$ by counting the divisors $`m\mid h_1`$ and then the reduced multipliers. The same applies with $`h_2`$ fixed. Thus the total normalized cost is

```math
\lesssim T^{42000}\int_{\mathrm{intermediate}}(A_{R_1}+A_{R_2})
  \lesssim T^{-458000}
```

by [the local bound (12)](local.md#2-the-local-estimate). This finishes the three-large-part case and proves the required estimate.
