# An estimate for small real pairings

[Result](README.md) · [Changes of prime](change.md)

## 1. Phase and lattice

Use a [positive-rate coset](../tight-erosion/pairs.md#1-selecting-cosets) of a recurring real class, marked above fixed positive rate thresholds for both the class and the coset. Use summation over eligible choices in the marking, followed by normalization, with fixed positive total. Fix its dimension $`r`$. Write $`U\subset\mathbb R`$ for its rational direction space, $`L`$ for physical evaluation on $`U_\mathbb R`$ and $`u`$ for the drift, with $`Lu=1`$ and rationally independent coordinates in a rational basis. Use the hidden space

```math
H=(U_\mathbb R/\mathbb R u)\times (U\otimes\mathbb A_f),
  \qquad \bar v=v+\mathbb R u.
```

In an ergodic extension over a real ergodic component the coset has positions $`(s_i,y_i)`$ on a translate of

```math
\{(Lv,\bar v,v_f):v\in U\}\subset\mathbb R\times H.
```

Here $`v_f`$ is the diagonal finite vector. Write $`\Phi`$ for this [lattice phase](../prime-decoding/setting.md#2-lattice-phases). The distribution of $`y_i`$ at a typical point in the component is an absolutely continuous probability measure $`\mu`$, specified up to translation. Write $`c`$ for the rate of this coset.

Take the [local bodies](../tight-erosion/windows.md#1-local-shapes) $`K_\infty,K_\ell`$ from the marginals of $`\mu`$. At infinity this is a symmetric convex body with interior in the real quotient, and at each finite prime $`\ell`$ a compact open lattice. At all sufficiently large primes in each component $`K_\ell=\mathbb Z_\ell^r`$ in the given rational basis. In particular

```math
K_f=\prod_\ell K_\ell,\qquad
\Gamma=\{v\in U:v_f\in K_f\}
```

give a compact open module and a rank-$`r`$ integer lattice. The dual lattice $`\Gamma^*`$ consists of rational rows integral on $`\Gamma`$ or equivalently integral at every $`K_\ell`$. Use the norm

```math
\|b\|_* = |bu|+\sup_{\bar v\in K_\infty}|(b-(bu)L)v|.
```

For $`B\ge1`$ put $`\rho=1/(100B)`$, $`A=\rho K_\infty\times K_f`$ and use

```math
w(y,z)=\frac{|(y+A)\cap(z+A)|}{|A|},\qquad
a_B=\iint w(y,z)\,d\mu(y)\,d\mu(z).
```

Both use Haar measure on $`H`$. We have $`a_B>0`$ since the support of $`\mu`$ is nonempty and the autocorrelation is continuous and positive at zero.

## 2. A count in a time interval

**Lemma 1.** For each $`B`$ as above, $`a>0`$ and $`T\ge1`$,

```math
\Pr\big(a_B\ge a,\
\exists b\in\Gamma^*\setminus\{0\}:
\|b\|_*\le B,\ |bu|\le 1/T\big)
  \ll 1/(aT). \tag{1}
```

The constant can depend on the fixed rate thresholds. This also holds with a coset selected by any fixed [index in decreasing order of rates](../prime-weyl/phases.md#2-ordering-on-the-full-extension), imposing the same thresholds in the event.

To prove it, use vectors $`F_y=1_{y+A}/\sqrt{|A|}`$ in $`L^2(H)`$. Their inner products are $`w(y,z)`$. Set $`t=T/10`$ and

```math
W=\sum_{s_i\in [0,t]} F_{y_i},
```

summing in this coset. In its real component $`\mathbb E_\omega W=ct\int F_y\,d\mu(y)`$ by definition of $`\mu`$. We have

```math
\mathbb E\|W-\mathbb E_\omega W\|^2
  =t\mathbb E c. \tag{2}
```

Indeed the diagonal contributes $`t\mathbb E c`$. The off-diagonal expectation is $`t^2\mathbb E(c^2 a_B)`$ by the [hidden pair formula](../tight-erosion/pairs.md#2-finite-sets-of-places), conditioning first on the speed intensity as there. The weight $`w`$ is allowed since its real factor is continuous and each finite coordinate requires membership of the difference in the local lattice. Use finitely many such conditions and then the decreasing limit. The real factor is invariant under linear changes on the quotient since the normalizing volume transforms by the same determinant as the numerator. The off-diagonal expectation thus cancels the squared conditional mean in (2). One can take all scalar norms and inner products in the indicated component spaces separately, using the chosen rational coordinates for measurability.

When a row $`b`$ in (1) exists, choose any one in this component. Write $`e(x)=\exp(2\pi i x)`$ and $`\chi_b`$ for the corresponding character of the phase. At every point

```math
\chi_b(\Phi)=e((bu)s_i)\theta_b(y_i).
```

The character $`\theta_b`$ on $`H`$ has real row $`b-(bu)L`$ on the quotient and finite rows $`-b`$ with the [finite character convention](../prime-decoding/setting.md#2-lattice-phases). Thus it is constant on $`K_f`$. The character of the phase has mean zero and modulus one since $`bu\ne0`$. Within the component its correlation with $`W`$ has squared norm

```math
\|\mathbb E_\omega(\overline{\chi_b(\Phi)}W)\|^2
  = c^2\left|\int_0^t e(-(bu)s)\,ds\right|^2
\iint w(y,z)\overline{\theta_b(y)}\theta_b(z)\,d\mu(y)d\mu(z).
```

For this equality use the intensity $`c\,ds\,d\mu(y)`$ in the extension. The time factor squared is $`\gg t^2`$. Wherever $`w>0`$ the real coordinate difference belongs to $`2\rho K_\infty`$, so the real part of the character product is at least $`1/2`$ and the double integral is at least $`a_B/2`$. The component variance in (2) dominates this correlation squared by Cauchy–Schwarz. This proves (1) using the lower rate threshold.

An indexed selection on the full process with the given thresholds, projected to the ordinary cell, has law dominated by a fixed multiple of the sum over eligible choices. The marked component projects to a real ergodic component there. The hidden data are intrinsic up to translations as above. This gives the last assertion.
