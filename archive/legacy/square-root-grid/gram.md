# The additive dual of a restricted multiplier

## 1. Estimate

Use the setup of [the restriction theorem](../witness-grids/blocks.md#1-setup), including its real frequency cutoff and optional spectral deletion of measure at most $`Y`$. In particular $`\lesssim`$ denotes a loss $`H^{o(1)}`$ and $`U,L\gtrsim1`$. Write the lift modulus as $`A=C r`$. The input $`F`$ is supported on units modulo $`A`$ whose reductions belong to a set $`E`$ of $`J_0`$ unit residues modulo $`r`$. At each $`a\in E`$ there are at least $`Z`$ witnesses in a family of at most $`D`$ positive integers $`\rho\asymp_*r`$, so

```math
a\rho\equiv h\bmod r,\qquad 0<|h|\le J
```

for each of these witnesses, where $`J/r`$ saves a fixed power. In particular

```math
J_0\lesssim D J/Z. \tag{1}
```

Indeed at fixed $`\rho`$ require $`(r,\rho)\mid h`$, allowing at most $`(r,\rho)`$ residues per such $`h`$.

Take $`\mathcal S`$ covered by at most $`n`$ sets, each specifying one unit residue modulo $`r`$ and an interval of length $`\lesssim1`$ at $`u\asymp_*U`$. We prove

```math
\|1_{\mathcal S}T_0 F\|_2^2
  \lesssim
  \left(\frac{(1+Y^2)L^2 n J_0}{U r^2}
  +\frac{L\sqrt{D J}+U D J}{Z}\right)
\|F\|_2^2. \tag{2}
```

The operator $`T_0`$ is the modified sum of $`c_m F(mw,mu/L)`$ there, with $`(m,A)=1`$, $`m\asymp_*L`$ and $`|c_m|\lesssim1`$. We use counting and Lebesgue measures.

## 2. Positive domination in the logarithmic variable

The deleted spectral part costs at most the term with $`Y^2`$ on the right of (2), by [the removal kernel estimate](../witness-grids/blocks.md#2-restricting-the-output). It suffices to handle the smooth cutoff alone.

Make the isometric change of variables $`x=\log u`$, multiplying the original function by $`e^{x/2}`$. For each unit residue $`a`$ modulo $`r`$ take the Euclidean norm over lifts at each $`x`$, giving the input

```math
f(a,x)=\left(\sum_{\substack{w\in\mathcal U_A\\ w\equiv a\bmod r}}
  e^x |F(w,e^x)|^2\right)^{1/2}.
```

Then $`\|f\|_2=\|F\|_2`$ and its support has measure $`\lesssim J_0`$. Here $`\mathcal U_A`$ denotes the unit group.

The smooth cutoff at frequency scale $`U_1\asymp_* U`$ acts by convolution in $`x`$ with kernel bounded in absolute value by a constant times

```math
U_1 (1+U_1^2 x^2)^{-1}.
```

This is majorized by a nonnegative convolution kernel $`K`$ with $`\|K\|_1\ll1`$ and Fourier support in $`|\tau|\ll U_1`$. Indeed take $`U_1`$ times a suitable multiple of the sum of $`(\sin z/z)^2`$ at $`z=U_1 x`$ and $`z=U_1 x+\pi/2`$. At least one numerator has square at least $`1/2`$, taking removable limits as necessary, and the Fourier support follows by squaring an interval transform.

Choose a smooth nonnegative function $`\psi`$ supported on $`y\asymp_*1`$, at least one at the required arguments $`m/L`$, with $`\|\psi^{(j)}\|_\infty\lesssim_j1`$ for each fixed $`j`$. Scaled smooth cutoffs suffice. Each unit multiplier permutes the lifts from one residue to another. By the triangle inequality, the output norm over lifts at $`c,x`$ is bounded, up to subpowers, by

```math
W f(c,x)=\sum_{\substack{m\ge1\\(m,r)=1}}
\psi(m/L)\,(K*f)(mc,x+\log(m/L)).
```

We have absorbed $`|c_m|(m/L)^{-1/2}\lesssim1`$ and extended the positive sum. It suffices to bound $`Wf`$ restricted to a set of measure $`\lesssim n/U`$ in the new variables, by projecting the covering sets.

## 3. A transpose on all residue classes

At fixed Fourier variable $`\tau`$ on the $`x`$ line, apart from $`\widehat K(\tau)`$ the arithmetic operator is

```math
B_\tau g(c)=\sum_{\substack{m\ge1\\(m,r)=1}} w(m) g(mc),\qquad
w(y)=\psi(y/L)(y/L)^{i\tau},\qquad
b_\tau=\frac1r\int_{0}^\infty w(y)\,dy.
```

Extend $`w`$ by zero on the negative half-line and at zero. Let $`\mathbf J g`$ be the constant function $`\sum_a g(a)`$ on the units. For $`g`$ supported on $`E`$ we claim

```math
\|(B_\tau-b_\tau\mathbf J)g\|_2^2
  \lesssim \frac{L\sqrt{D J}+U D J}{Z}
\|g\|_2^2 \qquad (|\tau|\ll U_1).
\tag{3}
```

The matrix in (3) is normal since it is diagonal on multiplicative characters. Thus the left norm is unchanged on taking the adjoint. Conjugating again, it equals the norm of its transpose applied to $`\overline g`$. We bound this transpose on any input $`h`$ supported on $`E`$. Extend its output to **all** residues $`c`$ by

```math
S_\tau h(c)=\sum_{a\in E} h(a)
  \left(\sum_{ma\equiv c\bmod r} w(m)-b_\tau\right).
```

This agrees on units since a nonunit multiplier cannot contribute there. Restriction back to units only decreases the norm.

Use $`\widehat w(t)=\int_{\mathbb R}w(y)e^{-2\pi i ty}\,dy`$. By additive Fourier expansion in $`c`$ followed by Poisson summation, the full norm squared equals

```math
\frac1r\sum_{k\bmod r}
  \left|
\sum_{a\in E}h(a)
\sum_{\substack{i\equiv k a\bmod r\\i\ne0}}
\widehat w(i/r)
\right|^2.
\tag{4}
```

Indeed with the negative sign in the finite transform the summand before subtracting $`b_\tau`$ uses $`e^{-2\pi i k m a/r}`$. The integral removed occurs precisely at $`i=0`$ in $`k=0`$, since $`a`$ is a unit. This permits any remaining multiples of $`r`$ in that class.

## 4. Counting the dual pairs

Write $`U_\tau=1+|\tau|`$. We have

```math
|\widehat w(t)|\lesssim_j
  \frac{L}{\sqrt{U_\tau}}\left(1+\frac{|t| L}{U_\tau}\right)^{-j}
\tag{5}
```

for every fixed positive integer $`j`$.

For the uniform bound change variables to $`y=L z`$. If $`|\tau|\ge1`$ the phase derivative $`\tau/z-2\pi t L`$ is monotone with derivative of magnitude $`\gtrsim|\tau|`$ on an interval containing the support with $`z\asymp_*1`$. Its part of magnitude at most $`\sqrt{|\tau|}`$ has length $`\lesssim|\tau|^{-1/2}`$. On either remaining interval integrate by parts, using the variation of the reciprocal derivative and $`\|\psi'\|_1\lesssim1`$. For $`|\tau|\le1`$ use the direct bound. When $`|t|L`$ exceeds a sufficiently large subpower times $`U_\tau`$, the phase derivative has magnitude $`\gg |t| L`$ throughout, with all higher derivatives of the phase bounded by subpower multiples of $`U_\tau`$. Integrating by parts $`j+1`$ times now gives (5).

In the Gram kernel of (4), a pair of nonzero integers $`i,i'`$ can contribute at $`a,a'`$ only if

```math
i a'\equiv i'a\bmod r,
```

and determines $`k`$ uniquely. Fix $`a`$. The number of triples $`i,i',a'`$ with $`0<|i|,|i'|\le T`$, $`a'\in E`$ and this relation is

```math
\lesssim\frac{T\sqrt{D J}+T^2 D J/r}{Z}
  \qquad (T\ge1).
```

For $`T<r`$ this is [the joint count (2)](../witness-grids/witness.md#2-joint-counting), which allows nonunits. For $`T\ge r`$ there are $`O(T^2/r)`$ pairs per $`a'`$, so use (1).

Sum over dyadic $`T\ge1`$ for $`T/2<\max(|i|,|i'|)\le T`$. By (5), with $`j=4`$ on the larger index, the absolute row sum in (4) is at most

```math
\lesssim\frac{L^2}{r U_\tau Z}\!
\sum_T\!\left(1+\frac{T L}{rU_\tau}\right)^{-4}
  \left(T\sqrt{D J}+\frac{T^2 D J}r\right)
  \lesssim \frac{L\sqrt{D J}+U_\tau D J}{Z}.
```

The last inequality uses the geometric sums with exponents one and two and also holds when $`rU_\tau/L<1`$. This Hermitian estimate proves (3) since $`U_\tau\lesssim U`$.

## 5. Recovering the real variable

Apply (3) with $`g(a)=\widehat f(a,\tau)`$, multiply by $`\widehat K(\tau)`$ and use Plancherel. This part costs the last term of (2), without an output restriction. For the subtracted term use

```math
|b_\tau|\lesssim (L/r)(1+|\tau|)^{-2}
```

by two integrations by parts in $`\log(y/L)`$. Thus its real convolution kernel, including $`\widehat K(\tau)`$, has supremum $`\lesssim L/r`$. The input has $`L^1`$ norm $`\lesssim\sqrt{J_0}\,\|f\|_2`$, and the needed output measure is $`\lesssim n/U`$. This gives the first term of (2), completing the proof.
