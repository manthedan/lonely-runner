# Strict lonely runner bounds with a missing speed

Let $`N`$ be a nonnegative integer and $`V`$ a finite set of positive integers.
Write $`n=N+1`$, $`R=\{r\in V:r>N\}`$, $`m=|R|`$ and $`S=\sum_{r\in R}r`$.
Write $`\|y\|=\min_{z\in\mathbb Z}|y-z|`$.

**Missing 1.** If $`1\notin V`$ and $`4m\le N`$, there is a rational time
$`0<t<1`$ such that

```math
\|vt\|>\frac1{N+1}\qquad(v\in V).
```

**Missing $`d`$.** The same conclusion holds if a positive integer
$`d\notin V`$ satisfies $`5d\le 2N`$ and $`20dm\le N\varphi(d)`$, where
$`\varphi`$ is Euler's totient function.

Both results give positive Lebesgue measure of successful times. The
exceptional speeds can be arbitrarily large. There is no additional lower
bound on $`N`$. One may delete any subset of the other speeds in
$`\{1,\ldots,N\}`$. When $`|V|=N`$ the conclusions strictly exceed the usual
lonely runner threshold. For smaller sets the displayed bound keeps the
original scale $`N`$. The proofs do not need a cardinality hypothesis.

For example, take $`N=4`$ and $`V=\{2,3,4,101\}`$. This uses the entire first
budget. At $`t=109/1070`$ the four distances have numerators
$`218,327,436,309`$ over $`1070`$, all larger than $`214/1070=1/5`$.

## Rational samples

Use $`d=1`$ in the first case. Let $`p`$ run over $`0\le p<d`$ with
$`\gcd(d,p)=1`$. For $`d=1`$ this means $`p=0`$ and $`\varphi(1)=1`$.
Choose any integer $`k>S+n\varphi(d)`$ and use the following open ranges.

| Case | Mesh size $`D`$ | Integer offsets $`i`$ |
| --- | --- | --- |
| Missing 1 | $`2k`$ | $`k<i<2k`$ |
| Missing $`d`$ | $`10k`$ | $`5k<i<6k`$ |

There are $`\varphi(d)(k-1)`$ candidate pairs $`(p,i)`$. Each gives a time

```math
t=\frac{p+i/(Dn)}{d}=\frac{pDn+i}{dDn}\in(0,1).
```

We count pairs, so distinctness of times is unnecessary.

## Which speeds can spoil a sample?

Suppose $`r\in V`$ has $`\|rt\|\le 1/n`$. Choose an integer $`z`$ within
$`1/n`$ of $`rt`$, including the endpoints. Put $`e=dz-rp`$. Then

```math
d\mid rp+e,\qquad |ri-Dne|\le Dd. \tag{1}
```

First, $`e>0`$. Indeed $`e\le-1`$ gives $`ri\le D(d-n)\le0`$.
If $`e=0`$, coprimality forces $`d\mid r`$. As $`r`$ is positive and $`d`$ is
missing, $`r\ge2d`$. This gives $`ri>Dd`$ since $`i>D/2`$.

Next, set $`M=\max(r,N)`$. For missing 1 we have $`ri+D<D(r+1)`$.
For the second mesh,

```math
ri+Dd < D(3r/5+2N/5)\le DM.
```

In either case $`Dne\le ri+Dd<D(M+1)`$, hence $`ne\le M`$ by integrality.
Since $`ne\ge N+1`$, necessarily $`r>N`$ and $`ne\le r`$. This proves that
every retained speed is strictly safe.

## Counting the loss from one exception

Fix $`r\in R`$ and put $`h=\gcd(d,r)`$. By (1), $`h\mid e`$. There are at
most $`\lfloor r/(nh)\rfloor`$ choices of $`e`$. For fixed $`e`$, any two
possible residues $`p,q`$ satisfy $`d\mid r(p-q)`$, hence
$`d/h\mid p-q`$. Each of the $`h`$ consecutive blocks of length $`d/h`$ in
$`[0,d)`$ supplies at most one such residue.

For given $`e,p`$, condition (1) puts $`i`$ in a closed interval of length
$`2Dd/r`$, with at most $`B=\lfloor 2Dd/r\rfloor+1`$ integers. More explicitly,
choose one witnessing $`e`$ for each spoiled pair and record

```math
\left(e/h,\ \left\lfloor p/(d/h)\right\rfloor,\ i\bmod B\right).
```

The record determines $`e`$, then $`p`$ by the block argument, then $`i`$ since
two allowed offsets differ by less than $`B`$. This is the injection used
in [Counting.lean](lean/MissingReplacements/Counting.lean). The number
$`L_r`$ of lost pairs therefore satisfies

```math
nL_r\le n\left\lfloor\frac{r}{nh}\right\rfloor h
  \left(\left\lfloor\frac{2Dd}{r}\right\rfloor+1\right)
  \le 2Dd+r.
```

The factor $`h`$ cancels for each speed individually. No sum over divisors
of $`d`$ occurs.

## A surviving pair

In the first case $`2Ddm=4km\le Nk`$. In the second case
$`2Ddm=20kdm\le Nk\varphi(d)`$. A union bound shows that the number $`L`$
of pairs lost to any speed satisfies

```math
nL\le 2Ddm+S\le Nk\varphi(d)+S
  < n\varphi(d)(k-1).
```

For the last inequality the difference is
$`k\varphi(d)-n\varphi(d)-S>0`$ by the choice of $`k`$ and $`\varphi(d)\ge1`$.
At least one pair survives. All equalities at the forbidden distance were
counted as losses, so the surviving time gives strict clearance.

## Measure and common dilation

Distance to the integers is continuous, so the successful times form a
nonempty open subset of $`(0,1)`$. There is also a quantitative bound.
Write $`Q=dDn`$ for the displayed denominator of a surviving sample, without
reducing the fraction. Both $`Q\|vt\|`$ and $`Q/n`$ are integers. Thus the
margin is at least $`1/Q`$. For any positive integer $`H`$ bounding every
speed, changing time by less than $`1/(QH)`$ changes each phase by less
than $`1/Q`$. The whole open interval of radius $`1/(QH)`$ about $`t`$ remains
clear and inside $`(0,1)`$, since $`t`$ is at least $`1/Q`$ from either endpoint.
Its length is $`2/(QH)`$. Here $`H`$ only quantifies the conclusion.

For every positive integer $`g`$, replacing $`V`$ by $`gV`$ and $`t`$ by $`t/g`$
preserves all phases exactly. Thus the results transfer to common
dilations of the templates and their replacements. The missing speed
becomes $`gd`$ and the exceptions are the scaled members of $`R`$.

The [Lean package](lean/README.md) formalizes both finite arguments from
the Wave 4D audit, the distance identities and the measure estimates.
The [MIT license](lean/LICENSE) covers this writeup and the package.
