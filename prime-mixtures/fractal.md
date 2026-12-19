# A measure on real Cantor sets at all scales

[Results](README.md) · [Projection-invariant processes](examples.md)

We give the real part of a construction producing a prescribed exponent $`1/2<\beta<1`$ in the [pair law](measures.md#2-the-distribution-at-fixed-exponent). This chapter works for all $`0<\beta<1`$. For a measure $`\zeta`$ on the line let $`\theta_x\zeta`$ be its translate by $`x`$, and $`D_t\zeta`$ its image under multiplication by $`t>0`$.

## 1. A typical location

Put $`b=2^{1/\beta}>2`$ and choose independent uniform bits $`(\epsilon_j)_{j\in\mathbb Z}`$. For each integer $`n`$, let $`\zeta_{0,n}`$ be $`2^n`$ times the conditional probability law, given $`\epsilon`$, of

```math
\sum_{j<n}(\delta_j-\epsilon_j)b^j,
```

using fresh independent uniform bits $`\delta_j`$. These measures increase in $`n`$, since in the next law the choice $`\delta_n=\epsilon_n`$ recovers the old measure with exactly its original weight. Define $`\zeta_0`$ by their increasing limit as $`n\to\infty`$.

If the highest differing index is $`k`$, the absolute value of the sum lies between

```math
c b^k\quad\text{and}\quad \frac{b}{b-1}b^k,
  \qquad c=\frac{b-2}{b-1}>0.
```

Consequently $`\zeta_0`$ agrees with $`\zeta_{0,n}`$ on $`(-c b^n,c b^n)`$, so is locally finite and nonatomic by the uniqueness of the expansions. It gives positive mass to every neighborhood of zero, and

```math
\zeta_0([-R,R])\le C_\beta R^\beta
  \quad(R>0).
```

The law of $`b^\beta D_b\zeta_0`$ equals the law of $`\zeta_0`$ by shifting indices. To make this true at every real scale, choose $`u`$ uniform on $`[0,\log b)`$ independently and put $`\zeta=e^{\beta u}D_{e^u}\zeta_0`$. Then

```math
t^\beta D_t\zeta\ \stackrel{\mathrm{law}}=\ \zeta
  \qquad(t>0). \tag{13}
```

The same growth and support bounds hold.

We have the identity

```math
\mathbb E\int G(z,\zeta)\,\zeta(dz)
  =\mathbb E\int G(-z,\theta_{-z}\zeta)\,\zeta(dz) \tag{14}
```

for every nonnegative measurable test. First use $`\zeta_0`$ and integrate only against $`\zeta_{0,n}`$, retaining the **full** $`\zeta_0`$ in the integrand. Swap $`\epsilon_j,\delta_j`$ at every $`j<n`$. This preserves the joint law, negates the sum $`z`$ and sends $`\zeta_0`$ to $`\theta_{-z}\zeta_0`$ since each truncation at index at least $`n`$ is translated by $`-z`$. Pass to the increasing limit of the integrating measures. The identity is preserved by each deterministic change of scale and mass, hence by the mixture defining $`\zeta`$.

## 2. Removing the choice of location

Use the positive function $`w(x)=e^{-|x|}`$. For every $`x`$, $`0<(\theta_x\zeta)(w)<\infty`$ by §1. Define a measure $`\mathcal L`$ on nonzero locally finite measures on the real line by

```math
\int F(\xi)\,\mathcal L(d\xi)
  =\int_{\mathbb R}w(x)
\mathbb E\frac{F(\theta_x\zeta)}
{(\theta_x\zeta)(w)}\,dx.
```

Then

```math
\int\!\!\int G(s,\xi)\,\xi(ds)\,\mathcal L(d\xi)
  =\int_{\mathbb R}\mathbb E G(s,\theta_s\zeta)\,ds.
\tag{15}
```

Indeed substitute the definition and integrate against $`\zeta(dz)`$ with $`s=x+z`$. Use (14) so the arguments become $`x-z,\theta_{x-z}\zeta`$ and the denominator becomes $`(\theta_{x-z}\zeta)(w)`$. Change variables to $`s=x-z`$. The integral of $`w(s+z)`$ against $`\zeta(dz)`$ cancels this denominator. All tests here may be nonnegative measurable.

In particular $`\int\xi(ds)\,\mathcal L(d\xi)=ds`$, and the measure is sigma-finite since the integral of $`\xi(w)`$ is finite. Identity (15) determines it uniquely on $`0<\xi(w)<\infty`$ by taking $`G(s,\xi)=w(s)F(\xi)/\xi(w)`$. It follows by translation in (15) that $`\mathcal L`$ is translation invariant. Also for $`p>0`$,

```math
(\xi\mapsto p^{-\beta}D_{1/p}\xi)_*\mathcal L
  =p^{1-\beta}\mathcal L. \tag{16}
```

Indeed, testing the left side with the extra integration against its image measure as in (15) gives

```math
p^{-\beta}\int_{\mathbb R}
\mathbb E\,G\big(s/p,\theta_{s/p}(p^{-\beta}D_{1/p}\zeta)\big)\,ds.
```

Use (13) and change variables. All translated and rescaled measures still have positive finite integral against $`w`$.

Finally

```math
\int\xi(ds)\xi(ds')\,\mathcal L(d\xi)
  =ds\, C\,\beta |s'-s|^{\beta-1}ds' \tag{17}
```

for some $`0<C<\infty`$. By (15) the gap measure is $`\mathbb E\zeta`$. It is symmetric by (14) and homogeneous by (13), with positive and finite mass $`C`$ on $`(0,1]`$ by §1. There is no atom at zero.
