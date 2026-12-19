# Paying for removed labels in the common-interval estimate

[Statement and proof index](README.md)

Use the notation of [Lemma 1](pressure.md). Suppose $`e,X,Y`$ arise as joint limits from the [arithmetic setup](inputs.md). In particular $`X`$ counts winners from $`A`$ and $`Y`$ winners from $`B`$ in the same election, with $`w=\lim 2|A|/N`$, $`R=\lim 2|B|/N`$. Write $`e`$ for the remaining hit indicator. All claims of almost sure coverage refer to $`e+X+Y\ge1`$ in the limit.

Suppose there is no sole $`Y`$ on $`e=0`$. Then $`g<1/2`$, $`b=3/8-g/2`$, $`R<b`$. Put

```math
s=w-(2-g-b)>0,\qquad
F_A(u)=\sum_{v\in A}\min(vu,2/N).
```

Since $`s+R\le b`$ and $`w>s`$, for large $`N`$ we may take $`0<\tau\le2/N`$ with $`F_A(\tau)=s`$. Count by $`x`$ the winning intervals in $`A`$ covering **both** times $`\theta,\theta+\tau`$ for uniform initial time $`\theta`$. These intervals are read at the midpoint, using the same election and widths $`(1-N\tau v/2)_+`$ in the scaled error $`N(vt-n)`$. Use the same $`x`$ in the limiting law, and keep $`e`$ at the initial time.

## 1. The lower bound

The [inputs](inputs.md) give, with $`h=\mathbb E x`$,

```math
\mathbb E[x,(x)_2\mid e]=(h,h^2),\qquad
\mathbb E(x)_3\le(w-s)^3\le(2-g-b)^3.
```

As in [the end of Lemma 1](pressure.md#5-the-raw-mass), on $`e=0`$ use $`1_{\{x=0\}}\ge P(x)`$, and charge the third moment unconditionally. Thus

```math
\Pr(e=x=0)\ge\frac27(1-g)-\frac{(2-g-b)^3}{20}
  >\frac{1+g}{2}b^2. \tag{9}
```

We prove the reverse upper bound by the mesh argument below.

## 2. With the indicator

Here use the [displacement hypotheses](inputs.md#3-displacements-with-the-indicator). For an integer $`J\ge1`$ take times $`\theta+j\tau/J`$, with joint limiting laws at all fixed integer $`j`$. Write $`e_j`$ for the indicators and $`Y_j`$ for the $`B`$ counts. In particular $`e=e_0`$, $`Y=Y_0`$. The indicator sequence is stationary. For $`j\ge0`$ let $`L_j`$ denote the number of winning intervals in $`A`$ containing step zero and lost by step $`j`$, and $`C_j`$ those containing step $`j`$ and absent at zero. On each fixed finite range one real lift of time suffices, and an interval once lost stays lost. The common mean $`r_j`$ of $`L_j,C_j`$ is nondecreasing and concave by the interval lengths. Write $`\rho=r_J\le s`$ and $`\delta=r_1`$, so $`\delta\to0`$ as $`J\to\infty`$ by tightness.

Given the entire indicator sequence, the two product means we use are

```math
\mathbb E[(L_j-L_i)C_v\mid(e_k)]=(r_j-r_i)r_v,\qquad
\mathbb E[(L_j-L_i)Y_v\mid(e_k)]=(r_j-r_i)r
```

for $`0\le i\le j`$, $`v\ge0`$. The first uses disjoint tests on each winning interval. The second uses disjoint label lists.

On $`e_0=0`$ and $`x=0`$, there may be **no** initial $`A`$ winner. Its cost in unconditional probability is at most $`\ell r^2/2`$ by (3), since then $`Y_0\ge2`$. Otherwise there is a last departure of an initial $`A`$ winner by step $`J`$.

Use the [one-direction mesh bound](../raw-common/laws.md#2-starting-outside-the-one-dimensional-union). In full, let $`i_*`$ be the last zero of $`e_j`$ through step $`J`$ starting from zero. For each consecutive pair of zero indices $`i,j`$ through $`i_*`$, if the last departure is in $`(i,j]`$, then $`L_j-L_i\ge1`$ and $`C_j+Y_j\ge1`$. When $`i_*<J`$, use the first zero $`v`$ after $`J`$ to charge the final group $`(i_*,J]`$ by $`(L_J-L_{i_*})(C_v+Y_v)`$. This $`v`$ exists almost surely since a one-sided infinite run beginning at a finite index has probability zero by stationarity. All the fixed-time assertions hold simultaneously on a countable intersection. In particular every step with zero indicator is covered by $`A`$ or $`B`$.

The conditional cost from $`Y`$ over all groups is at most $`\rho r`$ by telescoping. For $`C`$ the groups through $`i_*`$ cost at most

```math
\sum_{(i,j]}(r_j-r_i)r_j
  =\tfrac12 r_{i_*}^2+\tfrac12\sum_{(i,j]}(r_j-r_i)^2.
```

With the sum of squares taken as zero off $`e_0=0`$, its expectation is at most $`\rho(\delta+g\rho)`$. Indeed in one factor of each square bound the final increment by $`\delta`$, and all preceding increments have indices with $`e_k=1`$. For these use $`r_j-r_i\le\rho`$ in the other factor and stationarity.

For the final group if present the cost from $`C`$ is at most $`(\rho-r_{i_*})r_v`$. When replacing the preceding $`\tfrac12 r_{i_*}^2`$ by $`\tfrac12\rho^2`$, the excess to charge is at most

```math
(\rho-r_{i_*})\left(r_v-\rho+\frac{\rho-r_{i_*}}2\right)
  \le \rho^2\frac{a(l+1)}{J^2},
```

where $`a=J-i_*`$ and $`l`$ is the length of this run of ones. Use concavity with $`v=J+l-a+1`$. The probability of any particular age $`a`$ in a run of length $`l`$ at step $`J`$ is the probability $`\pi_l`$ of such a run beginning at a specified index. Summing through $`a\le\min(l,J)`$ gives an expectation at most $`\rho^2(1+1/J)^2g/2`$ since $`\sum_l l\pi_l\le g`$ and $`(l+1)n(n+1)\le l(J+1)^2`$ for $`n=\min(l,J)`$.

Combining and taking $`J\to\infty`$ yields

```math
\Pr(e=x=0)
  \le \ell\frac{r^2}2+\ell sr+\frac{1+g}{2}s^2
  \le \frac{1+g}{2}(R+s)^2. \tag{10}
```

This contradicts (9).

## 3. A direct mesh when $`e=0`$ identically

With no indicator we give the upper bound without tightness or any prefix minimality. Use the same displacement $`\tau`$, now with $`b=3/8`$. As in [the averaged mesh](../positive-grid/basic.md#2-a-bound-on-the-probability-of-no-common-interval) take $`x_j`$ with $`F_A(x_j)=js/J`$ for $`1\le j\le J`$ and $`x_J=\tau`$. Use $`u_0=0`$ and independent uniform $`u_j\in[x_j,(1+\varepsilon)x_j]`$, where $`0<\varepsilon<1/J`$. They are ordered by concavity. Define $`L_j,C_j,Y_j`$ using these times at finite size.

An initial absence in $`A`$ has upper limiting probability $`r^2/2`$ by (3). Otherwise if $`x=0`$ there is a last departure before or at $`u_J`$ because $`u_J\ge\tau`$. Except for $`o(1)`$ probability of a failure of coverage at a tested time, this costs at most the expectation of

```math
\sum_{j=1}^J (L_j-L_{j-1})(C_j+Y_j).
```

All pairs charged are at distinct centers by election. Drop the election but keep the requirement of distinct centers. The raw sum of the first interval means is at most $`s/J+\varepsilon s`$, and that of the arrival means is at most $`(1+\varepsilon)js/J`$. The raw $`B`$ mean tends to $`R`$.

For the products with $`C_j`$ use the calculation in the cited averaged mesh. For completeness it also applies to $`Y_j`$. At fixed displacements the two tests on each pair of speeds are subintervals of translated original intervals, on a real lift of the possible centers. The convolution overlap has variation at most twice the shorter original length. The mesh $`1/\operatorname{lcm}(v,w)`$ of the differences has multiplicity $`\gcd(v,w)`$ over unit time. Thus allowing all centers the discrepancy from the product is $`O(1/(NH(v,w)))`$ by the mesh integral comparison. This costs $`O(1/D)`$ in total for heights above $`DN`$.

For the other pairs let $`L\ge l`$ be the two original lengths. Nonzero differences that contribute lie within $`O(L+x_j)`$ of zero, giving at most $`O((L+x_j)vw)`$ ordered center pairs per unit time by the mesh, with zero removed. If $`x_j\le L`$ use the bound $`l`$ per pair. Otherwise drop everything except an initial hit of the first interval and a hit of the second at $`u_j`$. Averaging over $`u_j`$ gives at most $`Ll/(\varepsilon x_j)`$ per pair. Both bounds give $`O(1/(\varepsilon N^2))`$ per speed pair. This includes the diagonal. The linear pair cutoff in [the inputs](inputs.md) makes this negligible for fixed $`D,\varepsilon`$.

Let $`N\to\infty`$, $`D\to\infty`$, $`\varepsilon\downarrow0`$, then $`J\to\infty`$. The last-departure charge is at most $`s^2/2+sR`$. Adding the initial absence gives the rightmost bound in (10) for $`g=0`$, again contradicting (9).
