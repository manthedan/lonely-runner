# From point intensities to independence

[Main results and proof index](README.md)

Use [the absolute continuity theorem](absolute.md) and its notation. Write $`f=dK/dR`$. We show first that this density equals one. The argument uses prime contraction, in the form also useful for comparing a process to a single part of itself.

## 1. Shift invariance

Write $`T_q(C,\xi)=(C/q,\Psi_q\xi)`$ on $`qU`$ times the observation space. By (10) for $`K,R`$,

```math
\int_{qU}(f-f\circ T_q)\,b\circ T_q\,dR=0
```

for every bounded measurable $`b`$. Fix $`M>0`$ and put $`g=f\wedge M`$. For all $`x,y\ge0`$,

```math
e^{-x}-e^{-y}+e^{-y}(x-y)
\ \ge\ \tfrac12e^{-M}|(x\wedge M)-(y\wedge M)|^2.
```

This follows by integrating the second derivative between the two arguments and keeping the portion below $`M`$. Apply the inequality to $`f,f\circ T_q`$ on $`qU`$. The linear term integrates to zero. Sum over the primes of [the mark argument](marks.md). By (6) there for the bounded function $`e^{-f}`$ after averaging over $`\xi`$, and by (10) for its composition,

```math
\sum_q\int_{qU}|g-g\circ T_q|^2\,dR=o(T). \tag{15}
```

Fix $`t\in\mathbb R`$ and abbreviate $`g_t(C,\xi)=g(C,\theta_t\xi)`$. By the shift relation for $`\Psi_q`$ and (10),

```math
\int_{qU}|g\circ T_q-(g\circ T_q)_t|^2\,dR
  =q^{-1}\int|g-g_{t/q}|^2\,dR=o(1/q).
```

Shift continuity in mean square follows by approximation by bounded cylinder functions, since a point of the observation lies at a specified time with probability zero under $`P`$. Apply the triangle inequality, (15) and its translate, using shift invariance of $`R`$. We obtain

```math
\sum_q\int_{qU}|g-g_t|^2\,dR=o(T).
```

A second application of (6) to the bounded integrand gives $`g=g_t`$ almost surely. Letting $`M`$ increase to infinity gives $`f=f_t`$ almost surely for each fixed $`t`$.

## 2. The red first moment

The definition of $`K`$ and stationarity give the conditional first moment of the red points on the mark window $`U`$,

```math
\mathbb E[Z_r(ds,dC)\mid\xi]
  =ds\,\tau_r(dC)\,f(C,\theta_s\xi)
  =ds\,\tau_r(dC)\,f(C,\xi).
```

Indeed the expectation of $`\sum_{(s,C)}\delta_{(s,C,\theta_s\xi)}`$ there is $`ds\,K(dC,d\xi)`$ by translation invariance in the first coordinate, and the final equality uses Fubini and shift invariance of $`f`$.

For any mark set $`E\subseteq U`$ the red count with marks in $`E`$ in $`[0,n)`$ divided by $`n`$ tends in mean square to $`\tau_r(E)`$ by the marginal Poisson law. Its conditional expectation given $`\xi`$ is the same random variable $`\int_E f(C,\xi)\,d\tau_r(C)`$ for every $`n`$. Thus this variable equals $`\tau_r(E)`$ almost surely. Use a countable generating algebra in $`U`$ to infer $`f=1`$ almost surely.

Exhaust the green and $`Y`$ processes by increasing windows, and then exhaust the red marks. The resulting identity is

```math
\mathbb E[Z_r(ds,dC)\mid Y,Z_g]=ds\,\alpha\tau(dC).
\tag{16}
```

## 3. Removing the colors

Let $`\eta(ds,dC)=ds\,\tau(dC)`$. Test (16) by a bounded measurable function $`H(z,Z_g,Y)`$, with $`z`$ in a fixed set of finite $`\eta`$-measure and with dependence on $`Z_g`$ restricted to a set of finite $`\eta`$-measure. Average over the colors on both sides and divide by $`\alpha`$. On the point sum at $`z`$, conditioning that point to be red leaves an independent green thinning of $`Z-\delta_z`$ on the other points. On the integral side one has a green thinning of all of $`Z`$. Send $`\alpha`$ down to zero. There are almost surely finitely many points in the tested sets, and the point sum is bounded by a constant times an integrable count. This proves

```math
\mathbb E\sum_{z\in Z} H(z,Z-\delta_z,Y)
  =\int \mathbb E H(z,Z,Y)\,d\eta(z). \tag{17}
```

For disjoint finite-measure sets $`E_1,\ldots,E_n`$ apply (17) at $`z\in E_i`$ using a count-vector event on the other points and a bounded test of $`Y`$. The probabilities $`P_{\mathbf{k}}`$ of the count vectors conditional on $`Y`$ therefore satisfy

```math
(k_i+1)P_{{\mathbf{k}}+{\mathbf{e}}_i}=\eta(E_i)P_{\mathbf{k}}.
```

Normalization gives the independent Poisson laws with their original means. The count events generate the process, proving [Theorem 2](README.md#2-the-process-theorem).
