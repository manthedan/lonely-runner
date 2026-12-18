# Outside counts with no local rational overlap

[Main results and proof index](README.md)

## 1. A relative sparsity condition

Consider the [outside count](README.md#2-first-moments) with responsible list $`W`$ and prescribed elections. For each presentation $`B,a,h`$ and each fixed integer $`C\ge1`$ put

```math
\mathcal R(C)=
  \left\{a(b)+h k\in\mathbb N:\
|b|+|k|\le C,\quad b\in s^{-1}B,\quad
k\in s^{-1}\mathbb Z^r,\quad 1\le s\le C,\ s\in\mathbb Z\right\}.
```

Suppose that for every presentation and fixed $`C`$,

```math
|W\cap\mathcal R(C)|=o_C(N). \tag{1}
```

For $`d=1`$ this includes the [grid condition](../grid-companions/external.md#1-conditional-first-moment). This is a restriction only on the rational extensions of the observed families, placing no direct condition on other progressions.

**Corollary.** In every joint limit,

```math
\mathbb E[X\mid\mathcal T,\Omega]
  =\mathbb E[X\mid\Omega]. \tag{2}
```

Thus the conditional mean is the ordinary limiting mean if the weight is omitted. It is also the ordinary mean in the presence of a weight if the projected center bound $`w=o(1)`$ of [Projection cuts](../projection-cuts/README.md#1-the-projection-theorem) holds for this list, its weights and $`G`$.

**Proof.** By [the shifted theorem](README.md#2-first-moments) it suffices to remove the original ordinary observations in the first moment with the optional weight. The only input from [the external first moment](../progressions/external.md) requiring progression sparsity is the estimate for shared centers of the counted labels with rows in linear and affine windows of one observed presentation. This includes the [dimension-one extension](../polynomial-marks/plane.md#3-one-direction-of-target-frequencies). We first verify that the [coincidence estimate](../progressions/coincidence.md) applies here.

Use the covering by boxes in [the scaled lattice window argument](../progressions/coincidence.md#4-the-two-possibilities-on-later-ranges). With the radius of the window fixed, every resulting box lies in a fixed enlargement of the same window. Indeed choose the coset representatives inside the original ball, omitting empty cosets. The coordinate lengths are $`O_d(R/\lambda_i)`$ on vectors of norm $`\lambda_i`$, so enlargement to the full coordinate ranges still stays in a ball of radius $`O_d(R)`$. The layer in each box is fixed. A finite collection of fixed rational dilates of such rows, retaining their positive integral values and allowing either sign, is contained in some $`\mathcal R(C)`$.

The only use of sparsity in the coincidence proof is [at the end of §3](../progressions/coincidence.md#3-splitting-by-denominator-size). The remaining comparable numerator and denominator ratios on that first range are bounded, so the relevant labels of $`W`$ must lie among just such rational dilates. Hypothesis (1) makes their contribution negligible. The earlier divisor-window and tightness estimates and the two later-range estimates do not use sparsity. Hence the full coincidence estimate holds on all the required windows, including the auxiliary ones from Poisson summation. Their radii and layer coordinates may depend on the prime and approximation parameters since each is fixed through the limit in $`N`$.

Use a product of bounded ordinary tests at a common level $`m`$ with one centered factor $`F`$. The [conditional prime estimate](../progressions/external.md#1-reducing-to-a-conditional-prime-step) on this factor and its [affine extension in dimension one](../polynomial-marks/plane.md) therefore give

```math
\limsup_N \mathbb E A_{p/K}|T_p F|
  =o_{p\to\infty}(1/p)
```

for the dense test classes there, with $`A_{p/K}`$ the enclosing centered-window winner count of radius $`K/(pN)`$. This estimate is in absolute value, so arbitrary bounded weights at $`pGt`$ do not affect it. For the remainders use [the argument with the entire weight vector](../grid-companions/external.md#2-structured-observations), taking trivial coefficient groups. It uses the relative Haar law for just the old systems at finer levels. Its maximal fourth norm estimate handles all the stated intervals. Thus every product with a centered ordinary factor has vanishing correlation with the count times the weight. Density and the uniform second moment prove (2). The last assertion follows by testing the projected count against the weight, by Cauchy–Schwarz.

## 2. A general reduction without (1)

For an arbitrary $`W`$, even without sparsity at any grid, retain the original ordinary observations $`Z`$ and the actual one-dimensional observations in the classes of zero from [the extraction](laws.md#2-forming-the-classes), with their observed marks. Call this smaller system $`\mathcal T_0`$. The extraction for deciding membership in the class of zero is part of the statement. Then

```math
\mathbb E[X\mid\mathcal T,\Omega]
  =\mathbb E[X\mid\mathcal T_0,\Omega]. \tag{3}
```

Indeed no sparsity was used in [the removal of nonzero classes](classes.md#2-removing-the-nonzero-classes) or [the frequency argument for constant columns](vertical.md#2-outside-counts). It entered only when removing the original marked linear data at the end.

Thus the conditional mean given the entire representative system including its extra marks and the optional weight is already a function of $`Z,\mathcal B',\Omega`$ in [the notation of the frequency argument](vertical.md#1-the-exceptional-set). The extra observations beyond $`\mathcal T_0`$ read only the nonzero representatives and the higher-dimensional constant columns in addition to $`Z`$. Given $`Z,\Omega`$ those representatives and columns are jointly independent of the entire family $`\mathcal B'`$ of original linear marks, including the ones reading the actual one-dimensional zero classes. This follows from [the separated law](laws.md#1-separated-copies) and the torus descriptions. Therefore averaging this function back down to $`\mathcal T,\Omega`$ is the same as averaging down to $`\mathcal T_0,\Omega`$, which proves (3).

In particular when every one-dimensional factor has no offsets and we observe no horizontal marks, $`\mathcal T_0`$ adds nothing to $`Z`$. The linear frames of shifts in the zero class are already read at the original fixed levels with bounded shear. Consequently every ordinary translate may be included for an arbitrary list in this case.

## 3. An obstruction with an offset

Even for ordinary observations alone, keeping some of the one-dimensional observations in (3) can be necessary. Let the grid step be one and the single offset speed be $`h=N^3`$. Choose an irrational $`\theta\in(0,1)`$ and take the shift $`\tau=\theta/h`$. It belongs to the class of zero with physical shear $`N^2\tau\to0`$. Work without $`\Omega`$. Besides $`Z`$ the shifted observation recovers

```math
w=(0,N\theta)\pmod{L}
```

in the limit, with $`L`$ the linear lattice. Indeed undo the vanishing shear and subtract the original offset. Given $`Z`$ alone, $`w`$ limits to a uniform point modulo $`L`$. Apply the ordinary part of [the separated law](laws.md#1-separated-copies) to the extra constant column with phase $`\theta`$. Its ordinary proof works also in dimension one when no horizontal marks are requested, since (2) there holds by irrationality. Equivalently the missing-translation contradiction applies directly to this enlarged affine orbit.

Take

```math
W=\{1\le j\le 3N/10:\ \{j\theta\}<1/2\},
```

with internal election and radius $`1/N`$. On an open set of linear frames close to the basis $`(1/5,0),(0,5)`$, the only point in $`(0,3/10]\times[-1,1]`$ is the first primitive column $`v`$. This set has positive Haar probability and may be chosen with null boundary. The primitive column always wins its center when its label is selected, since its two original coordinates are coprime. The count there is exactly

```math
\mathbf1_{\{\{\det(v,w)\}<1/2\}},
```

by the determinant reading. Its conditional mean given $`Z`$ is $`1/2`$ because the determinant against a primitive column gives a uniform circle coordinate of a Haar torus point. Given the shifted observations it is the actual bit. Thus this translate can change the conditional mean even when it moves the linear lattice by a shear tending to zero.
