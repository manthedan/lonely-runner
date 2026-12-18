# A local estimate with random vertical spacing

[Main results and proof index](README.md)

Work in one class of [the setup](README.md#1-setup-and-the-small-speeds), of horizontal dimension $`d\ge2`$. Use $`f,\alpha,u,Q`$ from [the slab theorem](README.md#2-a-stronger-bound-in-every-direction). Fix $`R\ge1`$ and use the times

```math
\theta+s/(NB),\qquad |s|\le R.
```

Write $`\mathbb E_s`$ for uniform averaging in this segment. The time $`\theta`$ is initially uniform modulo $`N!`$ to retain all fixed congruence levels.

Choose a finite merged prefix with integral indices. Suppose the limiting positions of its labels satisfy $`|y|,v/B\le K`$ for some fixed $`K\ge1`$. Use a larger $`K`$ if needed for the bounds on the full fixed index windows. Write $`\tau`$ for the limiting density of centered labels outside the prefix in this class.

## 1. Test and estimate

Choose $`C\ge8K`$, $`A\ge R`$ and a unit vector $`e`$. Write $`H=C A`$. Use the [absolutely continuous horizontal law](../progressions/horizontal.md#3-an-absolutely-continuous-horizontal-test-in-dimension-dge2) on the linear lattice, with the following parameters.

* Take $`h`$ uniform in $`[H,2H]`$ and use the horizontal lattice of covolume $`1/h`$ and the shift of the vertical basis column as there.
* Take the shear vector $`\beta=A e+\eta`$, where $`\eta`$ is independent uniform in a cube about zero of side $`2\kappa/\sqrt d`$ with $`0<\kappa\le1`$.
* Require the last diagonal entry of the inverse finite linear orientation to be a unit at primes through $`P_0`$, as in (8) there. Integrate all offsets in their original conditional Haar law.

The density of the new law depends only on the unmarked linear observation at the indicated finite level. For a centered column with local vertical index $`n`$ the scaled error at time $`\theta`$ is

```math
z=\beta\cdot y+h n.
```

At the shifted time the limiting error is $`z+s\alpha y`$. The letter $`h`$ denotes the vertical spacing throughout this calculation.

With $`A,C,e`$ fixed, the upper limit of the expected centered count, averaged over $`s`$, is at most

```math
8\tau+4H\int_{|e\cdot y|\le (R/A)(1+u)}
  \frac{f(y,w)}{Q(w)(1+u)}\,dy\,dw \tag{1}
```

as $`P_0\to\infty`$ first and then $`\kappa\downarrow0`$. The estimate concerns the joint limiting law after $`N\to\infty`$. It applies uniformly to every finite sum of the centered parts, always using the whole $`f`$ and $`\tau`$ on the right.

## 2. Unfolding and the nonzero modes

Use [conditional counts](../progressions/incidence.md#1-conditional-counts) and [horizontal unfolding](../progressions/horizontal.md#4-the-finite-prime-calculation) with the shifted height window $`|z+s\alpha y|\le1`$. On every fixed part this substitution is valid. The velocity coefficient converges uniformly on its bounded horizontal window, the boundary has zero intensity by the real vertical Lebesgue factor, and the full lattice counts in a fixed enlargement are uniformly integrable. Equivalently one may sandwich by fixed height intervals on a partition of the horizontal window and refine the partition. The same formula holds after including other noncomparable observations by the joint version of conditional counts.

For clarity we give the resulting bound. In (11) of the horizontal calculation let $`Q=Q(w)`$, take its auxiliary positive integer $`D'`$ and put $`c=D'/Q`$. Apart from the factor $`C_{P_0}\to1`$, the integrand against $`f(y,w)\,dy\,dw`$ is bounded by

```math
\mathbb E_{D',h,\eta}
  \left[
  h c\sum_{b\in\mathbb Z}
\mathbf1_{\{|A e\cdot y+\eta\cdot y+s\alpha y+h c b|\le1\}}
\right]. \tag{2}
```

Indeed this is (13) there times the unfolding factor $`h`$. The real variables are independent of $`D'`$. The sum indexes the possible local vertical coordinates $`n=c b`$. Formula (2) also applies to separate prefix and remaining densities.

For the centered prefix $`Q=1`$, and the terms $`b\ne0`$ vanish. Indeed the magnitude of the part of the error before adding $`h c b`$ is at most

```math
(A+1)K+RK\le3AK,
```

while $`h c\ge H`$. For the remaining parts the following bound holds for every real $`T`$ and $`c>0`$,

```math
\frac1H\int_H^{2H} h c\sum_{b\ne0}
\mathbf1_{\{|T+h c b|\le1\}}\,dh\le8. \tag{3}
```

Use $`h/H\le2`$ and change variables $`z=h c|b|`$. At each $`z>0`$ the sum of $`1/j`$ over positive integers $`j`$ in $`[z/(2Hc),z/(Hc)]`$ is at most two. Indeed if the least such integer is $`l`$, the others are at most $`2l`$. The two signs give the indicators $`|T+z|\le1`$ and $`|T-z|\le1`$, of combined integral two on the positive half-line. This proves (3), hence the term $`8\tau`$ in (1).

## 3. The zero mode

For $`b=0`$ bound $`h`$ by $`2H`$. In the notation of [the finite-prime estimate](../progressions/horizontal.md#4-the-finite-prime-calculation),

```math
\mathbb E D'\le1+b_{P_0}(Qw).
```

The error from $`b_{P_0}`$ tends to zero for fixed $`\kappa>0`$. Indeed averaging the height indicator over $`\eta`$ gives an upper bound $`O_d((1+\kappa|y|)^{-1})`$, by integrating first in a coordinate of largest magnitude. For $`p>d+1`$ the $`p`$th power integral of

```math
\frac{b_{P_0}(Qw)}{Q(1+\kappa|y|)}
```

over $`y,w`$ is bounded by a constant depending on $`p,d,\kappa`$ times

```math
\mathbb E b_{P_0}(U)^p\sum_{q\ge1}q^{d-p},
```

where $`U`$ is uniform on $`\widehat{\mathbb Z}^d`$. Split by $`Q=q`$ and enlarge each finite-variable integral to $`q^{-1}\widehat{\mathbb Z}^d`$. This bound tends to zero by (12) of the cited calculation. Apply Hölder using $`0\le f\le1`$ and $`\int f\le1`$.

The remaining term is dominated by $`2H f/Q`$. As $`\kappa\downarrow0`$ the upper limit of the height indicator is at most $`\mathbf1_{\{|A e\cdot y+s\alpha y|\le1\}}`$. This can contribute only if $`|e\cdot y|\le(1+Ru)/A\le (R/A)(1+u)`$. The proportion of permitted $`s`$ is at most $`\min(1,1/(Ru))\le2/(1+u)`$, with value one allowed at $`u=0`$. Reverse Fatou with the integrable majorant proves (1).

## 4. Offset layers

On the same test, the probability of any hit from one fixed nonzero integral layer $`k`$ of the prefix, even at any time of the segment, is at most $`8K/C`$. Given the linear basis, choose each offset column uniformly in its fundamental parallelepiped in real coordinates, with the independent finite data. Then its vertical coordinate minus the shear applied to its horizontal coordinate is uniform modulo $`h`$. The combination with integral coefficients $`k\ne0`$ is also uniform modulo $`h`$. For a hit, this combined phase must have distance at most

```math
1+(A+1)K+RK\le4AK
```

from $`h\mathbb Z`$, proving the bound. This argument uses only the full prefix windows. It passes to the joint limit on compact frame charts, since the candidate columns are finitely many on each such chart and the limiting phase condition is closed. The test leaves the offset distribution unchanged.

For every remaining part with nonzero layer, possibly rational, the expected count at any one fixed $`s`$ equals twice its density. Indeed integrate out the offsets by [uniform translation](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one). The shifted vertical window has length two for each horizontal coordinate, so the same calculation applies. This statement holds jointly with all the linear tests, since they leave the offsets in their original conditional law.
