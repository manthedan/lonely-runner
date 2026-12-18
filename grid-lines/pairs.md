# The law on one or two lines

[Main results and proof index](README.md)

## 1. Horizontal profiles

Use [the grid observations](jitter.md#1-grid-observations) at all fixed principal levels. Write $`Z`$ for the limiting system of ordinary lattices with all original congruences. In each bounded real window, any marks $`f_N:\mathbb Z\to[0,1]`$ admit subsequential horizontal profiles $`f`$ given by

```math
\frac1N\sum_j f_N(j)\delta_{(j/N,j)}
\ \longrightarrow\  f(x,u)\,dx\,du. \tag{1}
```

The second coordinate records the original horizontal index in $`\widehat{\mathbb Z}`$, with uniform probability $`du`$. Convergence is against continuous compactly supported tests. The unmarked convergence follows by Riemann sums in each residue class. Thus $`0\le f\le1`$ and a diagonal choice suffices for countably many marks and windows. We use the same notation for bounded signed marks. One mark may stand for an arbitrary pattern of choices on integer or fixed rational multiples, setting a convention when the index is nonintegral.

Choose a nonzero integral local column $`c`$ in one grid. Write $`x_c`$ for its real horizontal position in the limiting lattice and $`u_c`$ for its original horizontal index at all finite levels, known from $`Z`$. In any joint limit with the mark at this column,

```math
\mathbb E[f_N(j_c)_{\mathrm{lim}}\mid Z]=f(x_c,u_c), \tag{2}
```

where the subscript denotes the limiting marked variable. At two independent local columns in one grid the conditional mean of a product of separate marks equals the product of the two expressions in (2). This also holds for two columns in different grids by [pair incidence](../pair-incidence/README.md#2-conditional-independence), which allows dimension one with the two positions in separate factors. We give the argument in a single grid below. It uses the ordinary observations only.

## 2. A frame calculation

Fix one grid and first observe it alone. Denote its phase by $`\theta=g_i t`$, uniform modulo any fixed level $`m`$ for large $`N`$. On a compact local chart use a determinant-one frame with columns $`(x,z),(y,w)`$ and $`x`$ bounded away from zero. Then $`w=(1+yz)/x`$. Such charts suffice by interchanging and signing the columns. The frame in original grid coordinates has the form

```math
\begin{pmatrix}j&k\\ n&r\end{pmatrix},\qquad
jr-kn=1.
```

In particular $`x=j/N`$, $`y=k/N`$. Fix a compatible frame residue modulo $`m`$. At given $`j,k`$ with the prescribed top row, this is possible exactly when $`\gcd(j,k)=1`$. The completions differ by adding integral multiples of $`(j,k)`$ to the bottom row. Exactly one class of these multiples modulo $`m`$ realizes the prescribed bottom row, by unimodularity modulo $`m`$.

For given $`j,k`$ sum over those completions and integrate in $`z=N(j\theta+n)`$. The resulting weight is

```math
\frac{dz}{m N |j|}. \tag{3}
```

Indeed $`n`$ ranges over a single progression of step $`mj`$ up to sign and $`\theta`$ runs over a period of length $`m`$. The other vertical entry is then determined by the determinant. Use a test supported inside a frame chart, so the frame is uniquely specified. Equivalently use local sections of the projection to ordinary lattices and the finitely many possible original residues. No choice of signs of $`j,k`$ is needed.

On such charts a column with coefficients $`c=(c_1,c_2)`$ has original horizontal index $`L_1(j,k)=c_1j+c_2k`$. For a second independent column write $`L_2(j,k)`$ likewise. For the single mark choose any independent second column and take its mark identically one. We need the marked limit of (3), with the required congruence on $`j,k`$ and the coprimality condition.

Before imposing coprimality let $`A`$ be the integral matrix with rows $`L_1,L_2`$, of nonzero determinant. The map $`(j,k)\mapsto (L_1,L_2)`$ is injective onto a finite-index lattice. The product of the two empirical measures (1) gives the complete limiting formula. On the real and finite coordinates of the original pair insert the weight

```math
f(L_1(x,y),L_1(u,v))\,h(L_2(x,y),L_2(u,v)), \tag{4}
```

where $`u,v`$ are the two profinite coordinates and $`h`$ is the second profile. To verify this, in the product of the two measures on the image coordinates restrict the finite coordinates to $`A\widehat{\mathbb Z}^2`$ and use $`A^{-1}`$ on this image and on real coordinates. The image condition is a finite congruence condition and equivalent for integral inputs to membership in $`A\mathbb Z^2`$, by the adjugate formula. The finite factor $`1/|\det A|`$ cancels the real Jacobian $`|\det A|`$. Any additional fixed residues are read continuously on this set. The weight $`1/|x|`$ in (3) is bounded on the chart. This proves (4) there before the coprimality test.

Now require $`\gcd(j,k)=1`$ first at primes up to $`P`$. These conditions are fixed residues. The omitted tail costs $`O(\sum_{p>P}p^{-2})`$ in the upper limit on each chart. Indeed $`j\ne0`$, and $`k=0`$ alone contributes $`O(1/N)`$ before the restriction. For $`0<|j|,|k|\le CN`$ the count of pairs divisible in both coordinates by $`p`$ is $`O_C(N^2/p^2)`$. The same tail estimate holds in the product measure on finite coordinates. Thus (4) is still the density relative to the unmarked law with all tests imposed. The corresponding distributions of the linear-form coordinates are absolutely continuous with respect to the measures used for the profiles, by the same linear change of variables. This justifies using the profiles up to null sets.

The unmarked law is the ordinary Haar law with principal levels. Testing all chart functions and all finite congruences proves (2) and the product assertion on the single grid, since bounded tests of all levels are determined by the finite cylinders. In particular it is important here to keep the horizontal residues of the frame and to allow the original vertical residues in the testing argument.

## 3. Other grids and scaled residuals

A test on the first grid consisting of a compactly supported chart function, finite congruences and the two arbitrary horizontal marks satisfies [the translation condition](jitter.md#1-grid-observations) in its own phase. By [the small-shift argument](jitter.md) we can multiply the test by functions of all other ordinary observations at fixed levels without changing the one-grid limiting density. Products of such tests suffice by approximation. This proves the same conditional formulas given all of $`Z`$. They hold at every fixed choice of local columns, so by countable partitions also at measurable choices determined by $`Z`$.

For use in [the three-line calculation](independence.md), if a sequence $`r_N`$ of bounded signed marks has zero horizontal limit in (1), then so does

```math
r_N^{[p]}(j)=1_{\{p\mid j\}}r_N(j/p)
```

for every fixed positive integer $`p`$. This is the pushforward by simultaneous multiplication by $`p`$ on both coordinates. In particular products of such residuals at any two independent columns have limiting conditional mean zero. To subtract a profile one may use continuous approximations depending on finitely many levels taken increasingly slowly, as in [centering](../three-marks/centering.md#1-the-residual-on-the-third-line). Their convergence at any fixed column follows by (2), or directly by using the absolute continuity from the frame calculation and a diagonal choice for the squared approximation errors. This also permits the finitely many rescalings needed for each prime cutoff.
