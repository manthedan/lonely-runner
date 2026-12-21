# Three functions on the line

[Main results and proof index](README.md)

Fix $`k=3`$, $`q=3/2`$ and $`d=1`$. We prove a local estimate to be used in [the proof for smaller dimensions](smaller.md). Write $`\phi_f=\Phi_p f`$ for the same rearranged transform as in [the local estimate](local.md), now with $`Q=p`$. The extra variable $`x\in X`$ in the argument below holds other physical coordinates, to be integrated with the $`q`$ norm before taking sums of translates.

For $`\lambda=p^{-2/3}`$ put

```math
(K_p v)(j,t)=\sum_{m\ge0}\lambda^m v(j+m,t).
```

Take a simple input $`F`$ on $`\mathbb Q_p\times X`$ with finitely many compactly supported locally constant sections $`f_x=F(\cdot,x)`$, on a measure space $`X`$. Put

```math
v(j,t)=\|\phi_{f_x}(j,t)\|_{L^q_x}.
```

**Lemma.** With counting measure in $`j`$ and Lebesgue measure in $`t`$,

```math
\|K_p v\|_{L^3_{j,t}}
  \le (1+C/p)\|F\|_{L^q(\mathbb Q_p\times X)}. \tag{12}
```

The constant is absolute. Below $`L^3`$ norms of arrays use the same $`(j,t)`$ measure. We give all estimates for finite nonzero norm, the other cases being immediate.

## 1. Amplitudes near equality in Hausdorff–Young

Normalize $`\|f\|_{L^q(\mathbb Q_p)}=1`$ and set

```math
B=\|\widehat f\|_3,\qquad
h(y)=|f(y)|^q,\qquad w(\xi)=|\widehat f(\xi)|^3/B^3.
```

Then $`0<B\le1`$, and $`h,w`$ are probability densities. We claim that for some $`a>0`$ and an absolute $`C_0>1`$,

```math
\int_{\{|\widehat f|\notin[a,C_0a]\}}|\widehat f|^3
  \ll 1-B^3. \tag{13}
```

To see this, write $`A`$ for the phase of $`f`$ and $`D`$ for the conjugate phase of $`\widehat f`$. Consider on the strip $`0\le\Re z\le1`$

```math
P(z)=\iint\chi(y\xi) A(y)D(\xi)
(h(y)w(\xi))^{1-z/2}\,dy\,d\xi,
```

with zero integrand where $`h w=0`$. It is bounded and analytic since the positive values of $`h,w`$ are finite in number. At $`\theta=2/3`$ it equals $`B`$. On the right boundary it is bounded by one by Plancherel and Cauchy–Schwarz.

Apply [the strip Poisson formula](../adelic-triples/shells.md#3-the-other-boundary), integrating on the left boundary before taking absolute values. With $`K(s)=\sinh(s/3)/\sinh s`$ and $`K(0)=1/3`$ we get

```math
B\le\frac23+\iint h(y)w(\xi)
K\left(\tfrac12\log(h(y)w(\xi))\right)
\,dy\,d\xi.
```

Since $`K\le1/3`$ everywhere and $`K\le1/6`$ outside some fixed interval $`[-L,L]`$, the product probability of $`h(y)w(\xi)\notin[e^{-2L},e^{2L}]`$ is at most $`6(1-B)`$. Fix $`y`$ with $`h(y)>0`$ at which the same bound holds in the $`w`$ probability. This gives (13) with $`C_0=e^{4L/3}`$.

## 2. Adjacent shells

Write $`(S v)_j=v_{j+1}`$ and

```math
J(v)=\int\sum_j v_j(t)^2 v_{j+1}(t)\,dt.
```

By the normalization of the shells, $`\|\phi_f\|_3=B`$. Keep only values for which $`p^{j/3}\phi_f(j,t)`$ lies in the interval of (13), replacing all others by zero. Call the resulting array $`u`$. Then

```math
\|\phi_f-u\|_3^3\ll1-B^3,\qquad
J(u)\le C_0 p^{-1/3}\|u\|_3^3.
```

The first bound follows from preservation of the amplitude distribution on each shell. The second uses $`u_{j+1}\le C_0 p^{-1/3}u_j`$ whenever both entries are nonzero.

On the unit ball of $`L^3`$, $`|J(v)-J(u)|\le3\|v-u\|_3`$ by telescoping and Hölder. Thus

```math
J(\phi_f)\ll p^{-1/3}+(1-B^3)^{1/3}. \tag{14}
```

## 3. Passing to section norms

Normalize $`\|F\|_q=1`$. Give $`X`$ the probability $`d\mu(x)=\|f_x\|_q^q\,dx`$ and put $`u_x=\phi_{f_x}/\|f_x\|_q`$ on its support. Thus $`v^q=\int u_x^q\,d\mu(x)`$ pointwise. We have $`\|u_x\|_3\le1`$ by Hausdorff–Young and $`\|v\|_3\le1`$ by Jensen. Put $`\Delta=1-\|v\|_3^3`$. Since $`|s-t|^3\le|s^q-t^q|^2`$ for $`s,t\ge0`$, the variance identity gives

```math
\begin{aligned}
  \int\|u_x-v\|_3^3\,d\mu(x)
  &\le \int\|u_x^q-v^q\|_2^2\,d\mu(x)\\
  &=\int\|u_x\|_3^3\,d\mu(x)-\|v\|_3^3.
\end{aligned}
```

Consequently some $`x`$ satisfies $`\|u_x-v\|_3^3+1-\|u_x\|_3^3\le\Delta`$. Apply (14) for the normalized section at this $`x`$ and use the Lipschitz bound to obtain

```math
J(v)\ll p^{-1/3}+\Delta^{1/3}.
```

The part of $`K_p v`$ with $`m\ge2`$ has norm $`O(\lambda^2)`$ by the triangle inequality. Expanding the cube through the linear term and using Hölder on the remaining terms gives

```math
\begin{aligned}
  \|K_p v\|_3^3
  &\le1-\Delta+3\lambda J(v)+O(\lambda^2)\\
  &\le1-\Delta+C\left(\lambda p^{-1/3}
    +\lambda\Delta^{1/3}+\lambda^2\right)
    \le1+C'/p.
\end{aligned}
```

Here $`C\lambda\Delta^{1/3}\le\Delta+C''\lambda^{3/2}`$ by Young's inequality, and $`\lambda^{3/2}=p^{-1}`$. This proves (12).
