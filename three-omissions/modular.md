# Lifting modular ratios

[Main results and proof index](README.md)

The [rational lifting theorem](../modular-lifts/descent.md#1-statement-and-strategy) holds for arbitrary composite or prime modulus $`M`$ with $`\beta=\widehat b`$ from [the five-prime proof](recovery.md). We retain its strict inequality

```math
\mu>2B-(4-\widehat b)r,\qquad \mu=[M],
```

where $`B`$ is the sum of the two initial height bounds in exponents and $`2r=\min(B,u+v)`$ for the initial size exponents $`u\ge v`$. Keep the notation and all hypotheses of that theorem. For $`r=0`$ or $`\mu=+\infty`$ its direct argument applies. Otherwise put $`e_0=B-2r`$, $`\nu=\mu-2e_0>\widehat b r`$. During the descent keep $`r,u,B,\mu`$ fixed.

## 1. The local equations

Use [the modular determinant](../modular-lifts/determinant.md#1-setting-and-local-conclusion) at $`x=\mu+[P]`$ for the earlier modulus $`P`$, with its notation $`E`$ for the sum of the current height exponents. Its local conclusion holds with this table.

| Range of $`(x-2e_0)/r`$ | Support bound $`d`$ | Positions $`k`$ | Omissions $`\ell=k-d`$ |
| --- | ---: | ---: | ---: |
| $`(\widehat b,\rho_8]`$ | 8 | 9 | 1 |
| $`(\rho_8,f_8]`$ | 7 | 8 | 1 |
| $`(f_8,f_7]`$ | 6 | 9 | 3 |
| $`(f_7,c_6]`$ | 5 | 8 | 3 |
| $`(c_6,\infty)`$ | 4 | 6 | 2 |

We may use arbitrarily long fixed blocks here. The [removed-column proof](../modular-lifts/determinant.md#5-removed-columns-on-a-long-block) works whenever the cutoff satisfies $`0<\ell\delta<r`$, since its final packing check reads $`(s-r')\delta\le\ell\delta<r\le u`$. All exclusions are made before choosing the primes, just as there.

The [modular good-column bound](../modular-lifts/determinant.md#2-perturbing-the-fractions) using $`E\le 2r+e_0`$ and $`J\le kDn/2`$ is

```math
x w\le kDn(r+e_0/2)+(x-2r-e_0-\delta)J. \tag{1}
```

For the first two rows, if $`e_0\ge r/4`$ then $`x>\rho_d(r+e_0/2)`$ since $`\widehat b+1/2>(9/8)\rho_7`$ and $`\rho_8<\rho_7<4`$. Use the order-zero comparison on $`d`$ positions and active reduction. If $`e_0<r/4`$ take $`x-2r-e_0<\delta<r`$, possible since $`f_8<11/4`$. Now $`x>\rho_k(r+e_0/2)`$, using $`\widehat b>\rho_9`$ for the first row. Hence (1) is impossible for large enough even $`D`$.

In the last three rows let $`A`$ be $`M_9,M_8,U_6`$ respectively from [the clipping estimates](clipping.md#1-clipping-and-the-constants), and $`c`$ the lower endpoint of the indicated range. We have

```math
c=\frac{k-(2+1/\ell)A}{W_k-A},\qquad
W_k>A,\qquad 2W_k>k/2+A.
```

Thus taking $`\delta<r/\ell`$ sufficiently close to $`r/\ell`$ gives $`J/(Dn)>A+\eta`$ for some $`\eta>0`$ and $`D`$ sufficiently large. Indeed at $`\delta=r/\ell`$ and $`w/(Dn)=W_k`$ the strict inequality

```math
x W_k> k(r+e_0/2)+(x-2r-e_0-r/\ell)A
```

follows by substituting $`x>cr+2e_0`$ and comparing the coefficients of $`r`$ and $`e_0`$. Also $`x-2r-e_0-r/\ell>0`$.

On a long homogeneous good block use the [simultaneous system](../modular-lifts/determinant.md#4-good-columns-on-a-long-block) with $`d`$ free positions and $`2\ell-1`$ extra positions in each gap. Impose every good system on these free positions together with any $`\ell`$ extras. Unless there is a success on the free positions, the system extends any algebraically independent complex values there. Use the rescaling in that proof. After choosing a subsequence each gap has $`\ell`$ positions of one sign. Inserting extras of those signs in every possible placement gives the [one-word clipping bound](branches.md#3-two-estimates-for-the-good-column-bound) by taking the order of the limiting monomial, for $`\ell=2`$ or $`3`$ as appropriate. Hence $`J/(Dn)\le A+o_{D\to\infty}(1)`$ by Riemann summation, a contradiction. This proves the table.

## 2. The record and descent

Put $`L=2E-u-\mu`$. At $`L<0`$ use the direct comparison. Otherwise use [the projective records](../modular-lifts/descent.md#2-projective-records) with new cost

```math
S_0(t)=2t+\sum_{c\in\{\rho_8,f_8,f_7,c_6\}}\min(t,(cr-\nu)_+)
  \qquad(t\ge0).
```

In the order of the four increasing thresholds $`c`$, use a stage of nominal cumulative exponent $`\min(L,cr-\nu)`$ when $`\nu\le cr`$, with budgets $`6,5,4,3`$ respectively. Use budget two up to nominal $`L`$ at the end, stopping at the first stage to reach nominal $`L`$. Add the same small increasing margins as in that proof. This gives the stated cost before margins. At each stage use the local table with the appropriate support bound, or the stronger one if an upper endpoint has been passed. The sliding and nesting proof allows any fixed local block lengths.

The required invariant $`v-S_0(L)\ge\eta`$ holds initially for some $`\eta>0`$. Indeed $`L\le3r-\nu-(u-r)`$ and

```math
S_0(L)\le S_0(3r-\nu)-2(u-r),\qquad S_0(3r-\nu)<r.
```

At $`\nu=\widehat b r`$ the latter expression equals $`r`$ by $`6\widehat b=5+\rho_8+f_8+f_7+c_6`$ and $`\widehat b<\rho_8<f_8<f_7<c_6<3`$. It decreases strictly as $`\nu`$ increases. Use $`u\ge r`$ and $`u+v\ge2r`$ for the initial margin. Each [descent step](../modular-lifts/descent.md#5-factoring-out-part-of-each-column) has $`L'=L-2\tau`$ and $`v'\ge v-\tau`$. Hence if $`L'\ge0`$ we have $`v'-S_0(L')\ge v-S_0(L)+3\tau`$. This preserves the invariant and completes the proof by the same bounded descent.

## 3. Applications

All three [modular box and order results](../modular-lifts/README.md) and the [applications to large additive orders](../fourth-stage/modular.md#4-consequences) now hold with $`\widehat b`$ in place of their respective exponents $`\beta,b`$. In particular the effective-size condition becomes $`M\ge R^{\widehat b+\xi}`$ and the label-specific threshold is $`N^{\widehat b+\xi}r_v^{4-\widehat b}`$ at multiplicity $`r_v`$. This follows from the lifting theorem just proved by the same substitutions there, which only require $`\widehat b>2`$ and $`2-(4-\widehat b)/2>1/2`$. All other hypotheses and the fixed margin $`\xi>0`$ are retained.
