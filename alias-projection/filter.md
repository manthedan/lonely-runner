# The prime multiplier and the real widths

[Overview](README.md) · [The incidence](incidence.md)

## 1. The symbol

Use the notation of [the estimate](README.md#1-the-estimate). Regard $`A=A(u)`$ as a vector with values in the coefficient space and with the additional $`L^2`$ coordinate

```math
d\nu(u)=\frac{du}{\pi(1+u^2)}.
```

At each spectral point write $`A_t(u)=A(u+t)`$, $`E_t=\|A_t\|_{L^2(\nu)}`$ and

```math
H_t=A_t^{\otimes M}(E_t^2+L^2)^{-M/2}.
```

Thus $`H_0=H`$ and $`\|H_t\|\le1`$. We have uniform estimates

```math
\|A_t(0)\|\ll E_t,\qquad
\|\partial_t^j A_t\|_{L^2(\nu)}\ll_j E_t,\qquad
\|\partial_t^j H_t\|\ll_{j,M}1 \tag{6}
```

for each fixed integer $`j\ge1`$. To see the first two use a Schwartz kernel with Fourier transform one on $`[0,1]`$, since all frequencies $`t_p`$ are in this interval with the convention $`e^{iut_p}`$. The convolution reproduces $`A_t`$. Apply Cauchy–Schwarz at zero with the reciprocal of the density of $`\nu`$. For the derivative use the differentiated kernel, observing that translation by $`s`$ has norm $`O(1+|s|)`$ on $`L^2(\nu)`$ by comparing the two densities.
Thus every fixed derivative of $`E_t^2`$ is bounded by a constant times $`E_t^2`$. Differentiating $`H_t`$ proves the last estimate, including at zeros because $`L\ge1`$.

## 2. Commuting with the projection

Put $`B=A(E^2+L^2)^{-1/2}`$, an operator from the original Hilbert space to one with an extra vector coordinate. We claim

```math
\|\Pi B-B\Pi\|\le1/L. \tag{7}
```

Use the bounded self-adjoint operator and projection on the direct sum

```math
X=\begin{pmatrix}0&A^*\\ A&0\end{pmatrix},
  \qquad P_0=\begin{pmatrix}\Pi&0\\0&\Pi\end{pmatrix}.
```

By (4) of [the incidence calculation](incidence.md#3-integral-translations) their commutator has norm at most one. The lower left block of $`X(X^2+L^2)^{-1/2}`$ is $`B`$. Use the scalar integral identity

```math
\frac{x}{\sqrt{x^2+L^2}}
  =\frac2\pi\int_0^\infty \frac{x}{x^2+L^2+s^2}\,ds.
```

For each $`s`$ the integrand is the average of the two resolvents with imaginary parts $`\pm\sqrt{L^2+s^2}`$. Their commutators with $`P_0`$ have norm at most $`1/(L^2+s^2)`$ by putting the commutator of $`X,P_0`$ between two resolvents. Integrating yields (7). All operators are bounded at each finite prime set and the integral converges in norm.

The column operator $`H`$ is obtained by applying $`B`$ successively $`M`$ times with the necessary identity factors. The multipliers commute componentwise. Its commutator with $`\Pi`$ therefore has norm at most $`M/L`$. As $`f,g`$ are fixed by $`\Pi`$, we may replace $`Hf,Hg`$ in the pairing of the theorem by $`\Pi Hf,\Pi Hg`$ at cost $`O_M(1/L)`$.

## 3. Truncating real scales

There is a vector-valued finite combination $`H'=\sum_q b_q U_q`$ satisfying

```math
\begin{aligned}
  &P^{-3M/2}\le q\le P^{-M/2},
    \qquad \sum_q\|b_q\|\le\exp(O_M(P^3)),\\
  &\|H'\|\ll_M1,\qquad
    \|H'-H\|\ll_{j,M}\delta^j+P^{-1}
    \quad\text{for every fixed }j\ge1.
\end{aligned} \tag{8}
```

Here only rationals supported on $`S`$ are used.

First smooth $`H_t`$ at $`t=0`$. Choose a real Schwartz function $`\phi`$ whose Fourier transform is one near zero and vanishes outside $`[-1,1]`$. Use the kernel $`\phi_\delta(t)=\delta^{-1}\phi(t/\delta)`$. By (6), Taylor's theorem and vanishing moments of positive order,

```math
\left\|H-\int\phi_\delta(t) H_t\,dt\right\|
  \ll_{j,M}\delta^j.
```

All these estimates are pointwise in the prime spectrum, hence in operator norm.

Inside the integral replace $`(L^2+E_t^2)^{-M/2}`$ by its binomial series through degree $`J=\lceil P^3\rceil`$ in

```math
x=\frac{P^2-E_t^2}{P^2+L^2},
```

using the outside factor $`(P^2+L^2)^{-M/2}`$. Indeed $`\sum_p\|a_p\|\le\sqrt{|S|}\le P`$, so $`0\le x\le1-1/(P^2+1)`$. The coefficients of $`(1-x)^{-M/2}`$ are $`O_M((1+j)^M)`$ at order $`j`$, so the tail costs $`O_M(P^{-1})`$ uniformly after the vector numerator is included. The sum of coefficient norms for the expansion of $`A_t`$ in prime monomials is at most $`P`$. That for $`E_t^2`$ is at most $`P^2`$, by taking inner products, and that for $`x`$ is at most two. Thus the resulting polynomial has coefficient sum at most $`\exp(O_M(P^3))`$, allowing the bounded integral norm of the smoothing kernel.

Each resulting monomial uses $`M`$ more factors $`U_{1/p}`$ than $`U_p`$, counting repetitions. If it gives $`U_q`$ then its modulation factor is exactly

```math
\exp\!\left(it\frac{-\log q-M\log P}{\delta\log P}\right).
```

Integration against $`\phi_\delta`$ kills it unless $`|\log q+M\log P|\le\log P`$. This gives (8). The bounded norm follows also by the uniform polynomial approximation and the integral norm of the kernel. Hence one may use $`\Pi H'f,\Pi H'g`$ at the stated additional cost.
