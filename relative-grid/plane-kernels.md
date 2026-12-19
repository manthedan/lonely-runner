# Congruence comparison at a relative height

[Main results and proof index](README.md)

Here is the analytic input for [Planes](planes.md). In [the multiplier comparison](../planar-moments/residues.md#1-claim-and-notation) and [the torus comparison](../planar-moments/torus.md#2-admissible-tests-and-cuts) write

```math
IJ=NK,\qquad H=\max(AI,BJ)/N,\qquad
H\to\infty,\qquad H\le N^{O(1)},\qquad K=H^{o(1)}.
```

Use the original integral rows $`b_i=(x_i,y_i)`$, $`I\le J`$, coprime positive A and B, labels $`v_i=A x_i+B y_i`$, and the requirements on the shifted and optional long-axis rows in those comparisons. Here subpower bounds, including inverse bounds, mean $`H^{o(1)}`$. The multipliers in this chapter are not the outer parameter of [Growing](growing.md).

The **multiplier comparison** (1) of the first citation holds with error $`O(H^{-c})`$ after further subsequences, for some fixed $`c>0`$. In the case $`\log H=o(\log N)`$ we require on shifted rows that $`|x_i|`$ have subpower many divisors up to $`H^4`$.

The **torus comparison** holds as an upper bound on nonnegative tests with the same cut conditions, a mesh $`H^{-\eta}`$ in place of $`N^{-\eta}`$, and error $`O(H^{-c'})`$ for some fixed $`c'>0`$. The moduli must be subpower, and as there a small fixed power of H in the other costs is allowed. We may also take the square of a real admissible test, or the squared absolute value of a complex one, times nonnegative admissible factors, with the same assertions under those total cost restrictions. In the case $`\log H=o(\log N)`$ require on each v subpower many divisors supported on primes through $`H^{20}`$. In applying the comparisons it suffices to have H in any fixed positive power range of the outer parameter, and the latter two divisor restrictions can be imposed at the outset at a power saving by (1)–(2) of [Regularity](regular.md#1-typical-labels-and-pairs), changing the fixed power 20 there if needed.

If H is at least a fixed positive power of N, both statements are the cited results. We now consider $`\log H=o(\log N)`$. Thus $`J/H^C\to\infty`$ for every fixed C.

## 1. The multiplier comparison

For three shifted rows apply [the long-side proof](../planar-moments/residues.md#5-three-shifted-rows-in-the-long-side-range) in its first range, for example with $`\Delta=1/10`$ there. The estimate it uses from [Narrow boxes §4](../narrow-boxes/pairs.md#4-the-plane) is already at the H scale. In its Parseval bound the multiplicity of $`hx\ne0`$ with $`|h|\le5H`$ is bounded by $`2\tau(|h|)\tau_{\le H^4}(|x|)`$ using any one representation. Our short-coordinate hypothesis gives the required bound. All multiplier weights, modulus splittings and intermediate-arc factors are subpower in H. Adding the specified multiplier residues leaves the sampling and Parseval estimates unchanged. The quadrature on the small arcs and the removal of the multiplier gcd cuts are as in [the comparison §3](../planar-moments/residues.md#3-arithmetic-on-small-arcs), with $`H^{o(1)}`$ costs. The arithmetic extension to all denominators is detailed below.

For the long-axis case $`x_3=0`$ we have $`I=H^{o(1)}`$. Apply [the comparison §4](../planar-moments/residues.md#4-the-long-axis-case), using any fixed $`\Delta\in(0,1)`$ there. Then $`B\le NH/J=H^{1+o(1)}`$, so the divisor split at $`d\mid kB`$ costs $`H^{o(1)}`$. The only multiplicity involving the long coordinates is for $`h y`$ in the third position. This is bounded by $`2\tau(|h|)\tau_{\le H^4}(|y|)`$. In the multiplier comparison sum this bound in y using $`\sum_{1\le y\le J}\tau_{\le H^4}(y)\le J(1+4\log H)`$. In the torus comparison the bound is also subpower pointwise since $`v=B y`$ there and the additional divisor hypothesis is imposed. Thus the complementary-arc cost is

```math
H^{o(1)}(Y/J+1/Q+1/Y)^{1/2}
```

as there, for $`Y=H/g=H^{1-o(1)}`$ and $`Q=H^{\Delta/100}`$. This saves a fixed power.

In both calculations on small arcs the rational factors at $`h_i\equiv t_i\bmod M`$ and the real integrals are unchanged from the comparison. For the absolute sums over unit orbits at denominator q retain the bound

```math
H^{o(1)}q^{-2+1/10} \tag{1}
```

in the normalized expression. At $`q\le H^C`$ for any fixed C one can still use $`H^{o(1)}q^{-2}`$ as in that argument. To check (1) when both sides grow, put $`q'=q/(q,M)`$. The count per row in an annihilator supporting an independent pair is $`O(IJ/q')`$. The phase sum over orbits of the units congruent to one modulo $`l=(q,M)`$ is bounded in total absolute value by

```math
\frac{\varphi(l)}{\varphi(q)}q^2\sum_{d\mid q/l}(d,k)
  \ll H^{o(1)}q^{1+1/10}
```

by [the phase calculation](../planar-boxes/unit.md#1-a-phase-bound), since $`l,|k|`$ are subpower and $`\tau(q)q/\varphi(q)\ll q^{1/10}`$. With the three row counts this gives (1). For a short side $`I=H^{o(1)}`$ including the axis case, use the formula in [the comparison §3](../planar-moments/residues.md#3-arithmetic-on-small-arcs) with $`z'`$ primitive, $`C'=kB/\gcd(x_1,x_2,x_3)`$ integral and the long coordinate vector j satisfying $`j\equiv b z'\bmod q'`$. The contributing $`q'`$ divide a nonzero minor gcd $`\le 2IJ`$, so the count at each b is at most $`O((1+J/q')^3)=H^{o(1)}O((J/q)^3)`$. Summing absolute Ramanujan bounds over b costs at most

```math
(q,M)\tau(q)\sum_{d\mid q'}
d\ \#\{b\bmod q':d\mid kA+b C'\}
  \le q\,\tau(q)^2 |k|.
```

Indeed $`(kA,C')\mid k`$. This again gives (1). The estimates agree with the tail exponents in [Two growing sides §5](../dense-boxes/intermediate.md#5-the-unrestricted-main-term) and [Short side §4](../dense-boxes/short.md#4-main-term-on-small-arcs). Character orthogonality and the normalizations in the comparison therefore prove the claimed formula, also for congruences at these sizes.

## 2. The speed gcd

Use the proof of [the torus comparison §3](../planar-moments/torus.md#3-integer-and-real-fibers) with the following change. Write $`G'=(v_1,v_2,v_3)`$, $`D`$ for the gcd of row minors and $`g,k`$ for the candidate gcd and target multiplier, so $`g|k|\le12K`$ in product notation after the usual fixed scaling of the error window. Detect g by independent bits only through $`H^{20}`$ as in [Transverse §4](../dense-boxes/transverse.md#4-determinant-formula-and-support-weights). Each bit weight is subpower by the divisor restriction. Their expected product is the indicator of $`g\mid G'`$ with no prime $`\le H^{20}`$ dividing $`G'/g`$. On the genuine triples on nonzero levels we have $`G'\mid D\le 12K`$, so the only assignment is $`g=G'`$.

To justify an upper bound, include the extra triples $`G'>H^{20}`$ detected by the bits. On the discrete side of the multiplier formula extend the nonnegative test as follows. At $`h`$ with $`\sum b_i h_i=k(B,-A)`$ use uniform numerator residues satisfying

```math
(v/g)\times m=h\pmod M,
```

where v is the vector of the three labels. Use the lcm of all moduli for joint evaluation. Although this lcm may be large, every one of its prime factors is $`\le H^{20}`$. The vector $`v/g`$ is primitive modulo the lcm, and $`v\cdot h=0`$, so the congruence is soluble with exactly a line of solutions, uniform also on reduction to each smaller modulus. This follows by the Bézout vector identity in the cited argument. In particular per separated term the same multiplier residue and factor $`1/M`$ apply. The real error vector on the line in (3) of that argument is defined whether or not the numerator vector has compatible integer lifts. The resulting extension of a nonnegative test, evaluated on the full residue system and that line, is nonnegative. For a test built from an approximation one can square the approximating value before expansion, so the extension is nonnegative even at the extra triples. In this case take a nonnegative cutoff of the error window as well.

After termwise comparison the real main terms for the extra triples have negligible absolute mass. The image lattice of the rows contains $`k(B,-A)`$ when the feasibility condition is met. Hence $`D/G'\mid k`$ by the lattice kernel identity and $`D\le12K G'`$. As in [the planar comparison §2](../dense-boxes/plane.md#2-a-sum-of-parallel-sections),

```math
\frac1{N^3}\sum_{G'>H^{20}} G'
  \ll \frac1{N^3}\sum_{d>H^{20}}d(2NH/d)^3
  \ll H^{-17}.
```

Use here distinct labels in each role, automatic for the assigned rows by the normalized kernel length. The density bound, number of $`g,k`$ and residue costs are subpower. This estimate absorbs the fixed small power costs of the cells and tests.

On the genuine triples the fiber formula, exact arithmetic factor and area Jacobian in [the torus comparison §3](../planar-moments/torus.md#3-integer-and-real-fibers) apply unchanged. In particular the total raw discrete mass before the real line kernels, in units $`1/(N^2(H/g))`$ per multiplier, is $`H^{o(1)}`$. Apply the same argument with constant positive weights on the cells and use the preceding bound on the extra terms. This controls the error from replacing the line kernels by cell constants also on the extended side. One may freeze the entire extended test on a cell at fixed residues before expanding, with the same cell representatives for all terms. Taking $`\eta<c/20`$ and then the fixed test exponent smaller than $`\eta/20`$ gives the power errors from that proof. Thus the upper bound holds with the genuine torus measure on the right.

## 3. The compact cutoff

For a raw observed affine box we also need the approximation of the central basis weight in [Compact §2](../planar-moments/compact.md#2-a-weight-on-bases). Its hypotheses use a horizontal lattice basis $`B_0`$ of covolume $`1/N`$, with lengths comparable to $`1/L_i`$ and $`\prod L_i\asymp N`$. The structural linear matrix C sends each fixed bounded horizontal ball into a fixed multiple of the row box and has no nonzero integral kernel vector in any fixed bounded horizontal ball eventually. In the notation there the bounds become

```math
|\ker\chi|\le H^{o(1)},\qquad q=NH^{o(1)},\qquad
d_0\le H^{o(1)}.
```

Indeed the order of the character at the third row gives the first, and the $`\gg N`$ distinct rows in one fixed ball give the other two by counting each coset of the two sparse rows using their determinant lower bound. The covolume and basis estimates, rational enumeration, divisibility tests and determinant ratio test in [Compact §§2–3](../planar-moments/compact.md#3-testing-a-basis) now use subpower bounds relative to H.

One modification in the last Fourier inversion avoids a factor $`(\log N)^d`$ when the horizontal dimension is d. At mesh width $`H^{-\gamma}`$ in $`j_i/L_i`$ take a spacing $`S_i=\max(1,\lfloor H^{-\gamma}L_i\rfloor)`$ in integer indices. Interpolate with the weights

```math
\left(1-\frac{|j_i-S_i n|}{S_i}\right)_+,
  \qquad n\in\mathbb Z.
```

They sum to one, and when $`S_i=1`$ only the exact index is used. Otherwise the error in the normalized coordinate is at most $`H^{-\gamma}`$. Use all mesh centers intersecting the bounding box of potential bases. The number is still $`H^{\gamma+o(1)}`$ per coordinate, and the corresponding one-variable kernel is a modulation of the Fejér kernel of order $`S_i`$. For a test $`m_0 Cj=a b_1+b b_2`$ the integral of the product of the absolute kernels is exactly one. Expanding the unmodulated Fejér kernels would require $`m_0 Cj=0`$ with $`|j_i|<S_i\le L_i`$, hence only the zero vector contributes. The basis approximation now costs at most $`H^{(4+d^2)\gamma+o(1)}`$ for mesh choices, with the same uniform pointwise error $`H^{-\gamma+o(1)}`$ as in that proof. The membership tests in the central lattice remain exact and the determinant ratio test is unchanged at every mesh center with positive interpolation weight, by the integer multiple gap. Use a consistent interpolation at each value of $`d_0`$ for the Möbius test there. A squared approximant to $`V_\delta`$ therefore works in §2, with a smaller fixed $`\gamma`$ if necessary. In particular the exact weight $`V_\delta^2`$ still majorizes $`\mathbf1_{\lambda_C\ge\delta}`$ and vanishes on $`\lambda_C\le\delta/2`$.
