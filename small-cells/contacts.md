# A lifted argument in a translated cell

[Theorem](README.md) · [Ratios](ratios.md) · [Harmonic estimate](estimate.md)

Keep $`a`$ from [the ratio estimate](ratios.md#1-incidences-between-cells). Let $`u`$ be uniform on $`\mathbb T^2`$, let $`z`$ be any fixed torus point and suppose

```math
H^{2a}/2\le R,\qquad R/2\le M\le H^{1+o(1)},\qquad M\ll R H^a.
```

For $`R\le r<2R`$, positive integers $`l\asymp M`$ with $`(l,r)=1`$ and a fixed constant $`C_0`$, consider the probability for a uniform residue pair $`w\bmod r`$ of

```math
\|L(l(u+w)/r-z)\|\le C_0.
```

The probability that any such $`l`$ works at this $`r`$ is at most

```math
C_r(u)=\frac1{r^2}\#\{l\asymp M:(l,r)=1,\
\|L(lu-rz)\|\le C_0 r\}.
```

Indeed $`r=o(L_{\min})`$ and the residue pair is unique at fixed $`l`$ when the contact is possible. We claim for some $`c_*>0`$ depending only on $`a,\epsilon`$,

```math
\int_{\mathbb T^2}\left(\sum_r C_r(u)\right)^2du
  \ll\frac{MR}N H^{-c_*}. \tag{6}
```

## 1. The high values

Write $`S=\sum_r C_r`$. Its integral is $`O(MR/N)`$ by uniformity of $`lu`$. It suffices to estimate the part where $`S>H^{-b}`$ for $`b=a/10`$. For fixed unit lifts this requires $`\gg R^2 H^{-b}`$ vectors

```math
(l,r,k_1,k_2),\qquad k\in\mathbb Z^2,\qquad
\|L(lu-rz-k)\|\ll R
```

with $`l,r`$ as above. By uniqueness the number of these vectors counts the contacts in the definition of $`S`$ up to the weights $`r^{-2}`$. At rank four the volume bound is $`O(MR^3/N)`$. At rank three project to $`l,r,k_i`$ of rank three, giving $`O(MR^2/L_{\min})`$. As in [the ratio argument](ratios.md#1-incidences-between-cells), the other coordinate lifts uniquely, and the coprime pairs $`l,r`$ span since there are many. Both upper bounds are too small.

Thus at rank two $`k=l u_0-r z_0`$ with rational vectors $`u_0,z_0`$ independent of the contact for this fixed $`u`$. Let $`q`$ be the order of the group they generate modulo one. Put

```math
V=1+(M/R)\|L(u-u_0)\|+\|L(z-z_0)\|
```

using real lifts. In the index $`q`$ lattice of admissible pairs, the count is $`O(MR/(qV))`$. Indeed after scaling by $`M,R`$ it is a unit box cut by a strip of width $`O(1/V)`$ when $`V`$ is large, using the coordinate attaining the largest scaled error. Apply the planar area bound since the pairs span.

## 2. Summing the squares

We have $`S\ll M/(R q V)`$ on this part, so

```math
qV\ll H^b M/R,\qquad \|L(u-u_0)\|\ll H^b/q.
```

For each $`q`$ there are at most $`q^2`$ possible $`u_0`$ modulo one. We need no multiplicity factor for $`z_0`$, since at any high value all contact vectors lie on the same graph. Bound the integral of $`S^2`$ on this part by

```math
\ll\sum_{q\ge1} q^2 \frac{H^{2b}}{q^2 N}
  \left(\frac M{Rq}\right)^2
  \ll \frac{H^{2b}}N\left(\frac MR\right)^2.
```

Relative to $`MR/N`$ this is $`O(H^{2b+a}/R^2)`$, proving (6) together with the low values.
