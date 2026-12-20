# Using a large squarefree divisor of each harmonic

[Theorems](README.md) · [Full-conductor estimate](lifts.md) · [Transfer](transfer.md)

## 1. Discarded harmonics

We prove (4) when $`u`$ is uniform on the torus and $`b`$ is supported on primitive pairs. Decrease $`\xi`$ if necessary to have $`0<\xi<1/10`$. Write $`\mu=M/N`$. It suffices to take $`M\ge H^{\xi/2}`$, since otherwise (1) gives the result pointwise.

Take $`Y=(\log(10H))^{C_1}`$, with $`C_1>2 C+2`$ for the constant in [the full-conductor argument](lifts.md). For each $`m`$ define

```math
d_*(m)=\prod_{p\mid m,\ p>Y}p.
```

Except for a proportion saving a power in $`H`$, the integers in $`[M,2M]`$ satisfy $`m/d_*(m)\le H^{\xi/8}`$. To see this let $`s=1/(3C_1)`$ and put $`B(m)=(m/d_*(m))^s`$. This is a multiplicative function which is nondecreasing on powers of each prime. Write $`B(m)=\sum_{l\mid m} b_0(l)`$, so $`b_0`$ is multiplicative and nonnegative. Thus

```math
\frac1{2M}\sum_{m\le 2M}B(m)
  \le\sum_{l\ge1}\frac{b_0(l)}l
  \le\prod_{p\le Y}(1+O_s(p^{-1+s}))
\prod_{p>Y}(1+O_s(p^{-2+s}))\lesssim1.
```

The second product uses $`b_0(p)=0`$ there. The logarithm of the first is $`O_s(Y^s)=o(\log H)`$, even by summation over all integers.

Keep the full dyadic bands $`D\le d_*(m)<2D`$ with $`2D\ge M H^{-\xi/8}`$. Write $`S_M=S_{\mathrm{err}}+\sum_D T_D`$ accordingly. Orthogonality of $`mj`$ for distinct pairs $`(m,j)`$ gives

```math
\int |S_{\mathrm{err}}|^2\lesssim \mu H^{-s\xi/8}. \tag{8}
```

No upper cutoff on $`m/d_*(m)`$ is imposed inside the retained bands.

## 2. The parent sums

For each squarefree $`d\in[D,2D)`$ supported on primes above $`Y`$, put

```math
T_d^*(u)=\sum_{\substack{l\ge1\\d_*(l)\mid d}}\psi(dl/M) F(lu).
```

Then $`T_D(v)=\sum_d T_d^*(d v)`$, since $`d_*(d l)=d`$ exactly when $`d_*(l)\mid d`$. We have

```math
\int\sup_d |T_d^*(u)|^2\lesssim \mu/D. \tag{9}
```

Indeed split the sum in $`l`$ by the exact value $`a=d_*(l)`$ and replace $`d/D`$ in the smooth factor by a parameter $`w\in[1,2]`$. For fixed $`d`$, Cauchy over $`a\mid d`$ costs a subpower by the divisor bound. Enlarge the resulting sum of squares to all $`a`$, taking for each the supremum over $`w`$. The fundamental theorem of calculus and Cauchy bound each supremum of a square by a constant times the integral of the squares of the sum and its first derivative. For both terms, Parseval and summation over $`a`$ count each $`l\le2M/D`$ only once, with squared norm $`\lesssim 1/N`$. This proves (9).

## 3. The large conductors

Take $`\lambda=H^{-\tau}`$, with a sufficiently small fixed $`\tau>0`$, and let $`\mathcal E=\{v:|S_M(v)|>\lambda\}`$. For the same $`d`$ put

```math
P_d(u)=\Pr_{w\bmod d}((u+w)/d\in\mathcal E)
```

with a uniform residue pair $`w`$. On a lift $`(u+w)/d`$ split **all** the harmonics in $`S_M`$ by $`g=(m,d)`$, $`r=d/g`$. The summand for this divisor is

```math
\sum_{(l,r)=1}\psi(l/(M/g)) F(l(u+w)/r).
```

If $`r\le H^{\xi/8}`$, then $`M/g=Mr/d\le 2H^{\xi/4}`$. By (1) all such summands together have modulus $`\lesssim H^{-3\xi/4}`$. Require $`\tau<\xi/4`$, so their contribution is below $`\lambda/2`$.

On each remaining dyadic band $`R\le r<2R`$ we have $`R\ge H^{\xi/9}`$ for large $`H`$. Apply [the lift estimate](lifts.md#1-the-estimate) with $`M_0=M/g`$, $`\delta=\xi/9`$, writing $`E_{r,g}`$ for its capped square average. All moduli here are in the allowed family by the choice of $`C_1`$. If $`r>2M/g`$ the summand need not vanish, so we specify the range carefully. The parent band has $`D\le 2M`$. When $`d>2M`$ the sum $`T_d^*`$ vanishes and we omit that parent everywhere. For every other parent $`r\le2M/g`$ as required.

If the lift is in $`\mathcal E`$, some large-conductor component has modulus at least $`\lambda`$ divided by twice the divisor count of $`d`$. Reducing $`w`$ modulo $`r`$ preserves uniformity. Thus

```math
P_d(u)\lesssim \lambda^{-2}
\sum_{\substack{g r=d\\r> H^{\xi/8}}} E_{r,g}(u).
```

At fixed $`R`$ use (5) for each $`g\asymp D/R`$, enlarging the nonnegative sum in $`r`$ as needed. The triangle inequality in $`g`$ bounds the contribution to $`\|\sum_d P_d\|_2`$ by

```math
\lesssim \lambda^{-2}\sum_{g\asymp D/R}
\sqrt{\frac\mu g R^{1-\kappa/4}}
  \ll \lambda^{-2}\sqrt{\mu D}\,R^{-\kappa/8}. \tag{10}
```

The factor $`1/g`$ under the square root comes from the reduced harmonic scale. Summing in $`R`$ gives

```math
\left\|\sum_d P_d\right\|_2
  \lesssim \lambda^{-2}\sqrt{\mu D}\,H^{-\xi\kappa/72}.
```

## 4. The level set

Condition on $`u=dv`$ in each parent term, with $`v`$ uniform. By (9) and (10),

```math
\int_{\mathcal E}|T_D|
  \le\int\sup_d |T_d^*(u)| \sum_d P_d(u)\,du
  \lesssim \mu\lambda^{-2} H^{-\xi\kappa/72}.
```

Put $`X=\Pr(\mathcal E)`$. After summing the bands and using (8) by Cauchy,

```math
\lambda X\lesssim
\mu\lambda^{-2} H^{-\xi\kappa/72}
  +\sqrt{\mu X}\,H^{-s\xi/16}.
```

Choose $`\tau<\min(\xi\kappa/500,s\xi/50)`$. Either term on the right, even with subpower losses, gives $`X\le\mu H^{-\tau}`$ for large $`H`$ if it dominates the other one. This proves (4) in the primitive case.
