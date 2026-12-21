# The remaining planar range

[Main results and proof index](README.md)

We prove the transverse estimate for all planar boxes with

```math
H\le N^{.9999},\qquad J\le H^{1+\sigma/2},
  \qquad \sigma=10^{-14}.
```

The second inequality selects the part left after [the narrower-box theorem](../narrow-boxes/README.md#1-theorem) with exponent $`\sigma/2`$. The [comparison at quadratic height](critical.md) takes over above the first cutoff until the kernel condition applies.

## 1. Setup

Use [the planar determinant notation](../dense-boxes/transverse.md#1-setup-and-estimate). Take $`n=(A,B)`$ primitive, $`A,B>0`$, $`L=(I,J)`$ with $`1\le I\le J`$, $`P=IJ=NK`$, $`\max(AI,BJ)=NH`$, $`K=H^{o(1)}`$, $`H\to\infty`$, and speeds with nonzero first coordinate. Take

```math
T=N^\sigma,\qquad U=T^{10^6},\qquad \rho=10^{-10}\sigma,\qquad r=H^{-\rho}.
```

Write $`\lesssim`$ to allow factors $`N^{o(1)}`$ in bounds. Fixed powers of $`T`$ are always displayed or accounted for by exponent slack. We have $`H\ge N^{.49}`$ eventually from $`J\ge\sqrt{P}`$, so the divisor bounds are subpower in $`H`$ too.

Apply the [preliminary deletions and pair cuts at quadratic height](critical.md#1-setup). That paragraph uses only polynomial heights and $`J\ge\sqrt P`$. In particular every row has two nonzero coordinates and content $`N^{o(1)}`$. The speed and short-coordinate divisor estimates apply, and the two-coordinate primitive minor bound is available from [pair geometry](../no-kernel/geometry.md#3-two-coordinate-minors).

We establish [the comparison (1)](critical.md#1-setup) with error $`O(T^{-1/10})`$, using $`Y=R=H/g`$. In particular $`g,|k|`$ are positive integers at most $`12K`$, $`v_*=k(B,-A)`$ is the nonzero target, and the separated weights satisfy $`|f_i(b)|\lesssim1`$. Each normalized pair determinant on the product of the supports has magnitude $`\ge r/2`$. The multiplier intervals $`E_i\subset[-5,5]`$ now avoid $`(-r^2/2,r^2/2)`$. Put

```math
X=P/Y.
```

The following size margins hold eventually.

```math
X\ge T^{10^9},\quad Y\ge T^{10^9},\quad
J\le Y T,\quad I\ge X/T,\quad r^{-1}\le T^{10^{-10}}. \tag{1}
```

The comparison again implies the transverse estimate since $`T^{-1/10}\le H^{-2000\rho}`$, and $`H^4>2NH`$ eventually.

## 2. Smooth factors

For a multiplier interval choose a smooth cutoff $`\psi`$ on the real line with $`0\le\psi\le1`$, supported on the interval enlarged by $`2/T`$, equal to the indicator outside endpoint neighborhoods of size $`2/T`$. Use an upper or lower approximation, obtained by enlarging or shrinking by $`1/T`$ and convolving with a smooth nonnegative probability density supported on $`[-1/T,1/T]`$. A shrunken empty interval gives zero. These functions have bounded variation uniformly, and the derivative of order $`j`$ is $`O_j(T^j)`$. In particular all contributing integer multipliers have

```math
r^2Y/4\le|h|\le6Y.
```

The smooth comparison suffices by bracketing for nonnegative weights, then splitting the weights into nonnegative parts with fixed phases. In the main term the density changes by $`O(1/(r T))`$. Indeed at each endpoint use that multiplier as the free variable and the other two positions give a Jacobian of magnitude at least $`r/2`$. Whenever the main term is nonzero, the index $`D_*`$ in that comparison satisfies $`D_*\le |k| G`$, where $`G`$ is the true speed gcd, as in the [parallel-section argument](../dense-boxes/plane.md#2-a-sum-of-parallel-sections). We have

```math
\sum G\lesssim N^3
```

over these triples. In fact $`G`$ divides the first pair gcd and the independent-pair tail above $`s`$ costs $`O(P^2/s)`$ by [the plane gcd estimate](../no-kernel/geometry.md#2-common-factors-after-restriction-to-a-plane). Sum dyadically up to the polynomial speed bound. Thus the main-term change is $`O(T^{-1/2})`$.

Use $`e(x)=\exp(2\pi\mathrm i x)`$ and at each position take

```math
F(\omega)=P^{-1/2}\sum_b f(b)e(b\cdot\omega),\qquad
B(\omega)=Y^{-1}\sum_h\psi(h/Y) F(h\omega),\qquad
\omega\in\mathbb T^2.
```

A subscript on $`F,B`$ indicates a position. The letter $`B`$ for this function is distinguished from the second generator by its argument or subscript. By orthogonality the discrete side is

```math
\frac{K^2Y^2}{\sqrt P}\int_{\mathbb T^2} e(-v_*\cdot\omega)
\prod_i B_i(\omega)\,d\omega. \tag{2}
```

## 3. The frequency regions

For $`b`$ integral write $`|b/L|`$ for the maximum of the two absolute scaled coordinates. Write $`\|\cdot\|`$ for distance to the nearest integer. Use the two quantities

```math
\begin{aligned}
  p&=\left(\min_{q\ge1}\max(q/Y,I\|q\omega_1\|,J\|q\omega_2\|)\right)^{-1},\\
  t&=\left(\min_{b\in\mathbb Z^2\setminus\{0\}}
    \max(|b/L|,Y\|b\cdot\omega\|)\right)^{-1},
    \qquad W=1+p+t/X.
\end{aligned}
```

The second quantity records short vectors in the dual lattice used below. Split the torus into the following three regions in order.

1. The **regular arcs** consist of

```math
\omega=\gamma/q+w/(YL),\qquad
(\gamma_1,\gamma_2,q)=1,\quad q\le Y U,\quad |w|_\infty\le U,
```

using both coordinates of $`L`$ in the denominator. Keep such a center only when

```math
\min_{0\ne b\in\mathbb Z^2,\ b\cdot\gamma\equiv0\bmod q}|b/L|
  \ge U^3 q/P. \tag{3}
```

The arcs are disjoint. For any two overlapping centers lift the fractions near the same frequency. The integral vector $`a=q'\gamma-q\gamma'`$ would have $`|a_i|\le2q q' U/(Y L_i)`$. Its quarter-turn is in the kernel in (3), with scaled maximum $`\le2q U^2/P`$. Thus $`a=0`$ and the primitive centers agree. Condition (3) holds automatically through $`q\le U^{10}`$ by (1).

2. In the complement take as **intermediate region** the points where
$`\max(p,t/X)>T^{-20000}`$.
3. The **remaining region** therefore satisfies $`p,t/X\le T^{-20000}`$. In particular $`W=O(1)`$.

On the regular arcs [unit orbits](unit.md) give the expected main term. On the other regions we use [progression sampling](sample.md), a bound for the square of a dilation average. The [local mass calculation](local.md) deals with the intermediate region. On the [remaining region](clip.md) the same sampling bound applies to polynomials with their large values removed, and we estimate those large values separately. The last calculation uses $`v_*\ne0`$ when all three multipliers have a large common divisor.
