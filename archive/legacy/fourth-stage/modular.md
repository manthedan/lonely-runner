# Modular lifts and additive orders

[Main results and proof index](README.md)

## 1. The new modulus exponent

All three theorems of [Lifting short modular ratios](../modular-lifts/README.md) hold on replacing $`\beta`$ by the [new exponent $`b`$](README.md#1-weighted-triples), including the effective-size version for arbitrary multiplicities and the comparison of arbitrary additive orders. In particular $`M\ge N^{2.71}`$ suffices for its Theorem 1, since $`b<2.71`$. We keep a fixed positive margin above $`b`$ in the modular results.

Use the notation of [the general lifting theorem](../modular-lifts/descent.md#1-statement-and-strategy). For side-size exponents $`u,v`$ and numerator and denominator exponents bounded by $`p_0,q_0`$ let

```math
B=p_0+q_0,\qquad r=\tfrac12\min(B,u+v),\qquad \mu=[M].
```

We prove that its conclusion holds for

```math
\mu>2B-(4-b)r.
```

Order the sides so $`u\ge v`$. Keep $`r,u,B`$ fixed during the descent of that proof. The cases $`r=0`$ and $`\mu=+\infty`$ are already covered by its direct comparison. Put $`e_0=B-2r`$ and $`\nu=\mu-2e_0>br`$.

## 2. Local equations

In [the modular determinant](../modular-lifts/determinant.md#1-setting-and-local-conclusion), with $`x=\mu+[P]`$ for the combined modulus exponent, use this new table for the support bound $`d`$ on a sufficiently long fixed block.

| Range of $`(x-2e_0)/r`$ | $`d`$ |
| --- | --- |
| $`(b,c_8]`$ | 7 |
| $`(c_8,c_7]`$ | 6 |
| $`(c_7,c_6]`$ | 5 |
| $`(c_6,\infty)`$ | 4 |

The first row in the [threshold calculation](../modular-lifts/determinant.md#3-the-thresholds) still works. For $`e_0\ge r/4`$ use $`b+1/2>(9/8)\rho_7`$ and $`2>\rho_7/2`$. For $`e_0<r/4`$ use $`b>\rho_8`$ and $`c_8<11/4`$.

For the other rows take $`k=8,7,6`$ respectively. The only new case is the last. With the [new clipping count](recovery.md#1-two-omitted-positions-on-six-rows) at $`D=160`$,

```math
w>M_6,\qquad 2w>6Dn/2+M_6,\qquad
c_6=\frac{6Dn-(5/2)M_6}{w-M_6}.
```

Thus the same comparison of coefficients of $`e_0`$ gives $`J>M_6`$ on the good columns by taking $`\delta<r/2`$ close enough to $`r/2`$. Sections 4 and 5 of that proof work with $`d=k-2`$ for $`k=6`$ as well. The simultaneous system now takes four free positions with three extra positions in each gap, yielding $`J\le M_6`$. The removed-column counting argument uses $`(s-r')\delta\le 2\delta<r\le u`$ as before.

## 3. Descent

Write $`E`$ for the sum of the current numerator and denominator exponents and $`L=2E-u-\mu`$. For nonnegative $`L`$ use the new storage function

```math
S_0(t)=2t+\sum_{k=6}^8\min(t,(c_k r-\nu)_+),\qquad t\ge0.
```

Take the stages of [the projective records](../modular-lifts/descent.md#2-projective-records), inserting the stage with three residues up to $`\min(L,c_6r-\nu)`$ when $`\nu\le c_6r`$ and using two residues for the final stage up to $`L`$. The first two cutoffs are unchanged. Stop at the first nominal $`L`$ as there. The new table in §2 therefore gives the required active equations at each stage, including when the previous adjusted exponent has passed an additional threshold. Arbitrarily large fixed blocks are allowed in that proof, so its sliding argument requires no other change.

The invariant $`v-S_0(L)\ge\eta`$ for some fixed $`\eta>0`$ holds initially. Indeed $`L\le3r-\nu-(u-r)`$, so

```math
S_0(L)\le S_0(3r-\nu)-2(u-r),\qquad S_0(3r-\nu)<r.
```

At $`\nu=br`$ the last expression $`S_0(3r-\nu)`$ equals $`r`$ by $`5b=5+c_6+c_7+c_8`$, and it decreases strictly as $`\nu`$ increases. Use $`u\ge r`$ and $`u+v\ge2r`$ for the claimed margin. In the [descent step](../modular-lifts/descent.md) one has $`L'=L-2\tau`$ and $`v'\ge v-\tau`$, hence for $`L'\ge0`$,

```math
S_0(L')\le S_0(L)-4\tau,\qquad
v'-S_0(L')\ge v-S_0(L)+3\tau.
```

This preserves the invariant. The comparison at $`L<0`$ and the bounded number of steps are unchanged.

## 4. Consequences

In the [box and order applications](../modular-lifts/boxes.md) put $`\lambda=4-b`$. For height exponent $`\theta`$ and multiplicity exponent $`\rho`$ the modulus test becomes

```math
M\ge N^{b\theta+(4-b)(\theta+\rho-1)_++\xi}.
```

The enlargement bound needs $`b>2`$ and the order comparison needs $`2-\lambda/2>1/2`$. Both hold. The effective-size version therefore uses $`M\ge R^{b+\xi}`$ and the label-specific threshold becomes $`N^{b+\xi}r_v^{4-b}`$.

The following additive-order theorems have the same conclusions with the indicated tests on the order $`d_v`$ at a residue of multiplicity $`r_v`$. All their other hypotheses, including the distinct multiplicity requirements of each theorem, remain in force.

| Paper | Order test |
| --- | --- |
| [Large additive orders](../high-order/README.md#1-the-result) | $`d_v>N^\xi\max\{N^2,(N/r_v)^b\}`$ |
| [Larger residue classes](../grid-orders/README.md#1-statement) | $`d_v>N^\xi\max\{N^2/r_v,(N/r_v)^b\}`$ |
| [Few occupied classes](../few-orders/README.md#1-statement) | $`d_v>N^\xi\max\{N^2/r_v,(N/r_v)^b\}`$ |

Indeed in [the harmonic argument](../high-order/harmonics.md) the two comparisons with $`\beta(p+q)/2`$ use the lifting theorem with $`r=(p+q)/2`$. They follow in the same way by averaging the new order bounds and using $`b>1`$. The [transfer](../high-order/high-transfer.md) can discard classes shrunk by more than $`N^{\xi/(2b)}`$, retaining the $`\xi/2`$ margin. In the [refinement for larger classes](../grid-orders/upgrade.md) and the [few-class transfer](../few-orders/transfer.md) the collinearity condition still uses $`N^2/r_v`$ and this same class discard suffices since $`b>1`$. In particular for primes above $`N^{2.71}`$ the new high-order test allows $`\xi=.00001`$.
