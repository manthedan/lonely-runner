# Moving the local error into two shifts

[Main results and proof index](README.md)

Fix an integer $`k\ge3`$, put $`q=k/(k-1)`$ and take dimension $`d=k`$. Use a prime $`p`$ with $`Q=p^k`$ and shell measure $`L=1-Q^{-1}`$. For a locally constant compactly supported function $`f`$ on $`\mathbb Q_p^k`$, let $`\Phi_p f(j,t)`$ be the decreasing rearrangement on $`0<t<L`$ of

```math
Q^{-j/k}|\widehat f(p^j u)|
```

over the unit shell in [the Fourier convention](../adelic-triples/shells.md#1-shells-and-measure). Write

```math
\mathcal X=L^k_t(\ell^q_j),\qquad
\mathcal Y=L^q_t(\ell^k_j),\qquad
(B\psi)_j=\psi_{j-1}+\psi_{j+1}.
```

The two spaces are dual, and $`B`$ has transpose the same two shifts in the dual space.

**Lemma.** For $`0<\delta\le1/4`$ there is $`C=C(k)`$ such that for each such $`f`$ one can choose $`\psi\ge0`$ with

```math
\Phi_p f\le (I+C p^{-1+\delta}B)\psi,\qquad
\|\psi\|_{\mathcal X}\le(1+C p^{-1-\delta})\|f\|_q. \tag{3}
```

The function $`\psi`$ may be taken constant in $`t`$ on a common finite partition for all $`j\in\mathbb Z`$.

## 1. Overlap in the dual functions

Normalize $`\|f\|_q=1`$. Take a nonnegative simple $`g\in\mathcal Y`$ of norm one, supported on finitely many $`j`$. Write

```math
g_i(t)=w(t)^{1/q}\beta_i(t)^{1/k}
```

where $`w`$ is a probability density and $`\sum_i\beta_i(t)=1`$ on its support. Set $`c=1-2/k`$.

Use the [sharper shell argument](../adelic-triples/sharper.md#4-summation) through its penultimate display, taking the measure-preserving maps that give the rearrangements. In the duality pairing absorb the conjugate phase of the transform in $`g`$, leaving $`w,\beta_i`$ unchanged. For clarity the bound there, before Hölder on the last sum, is

```math
\begin{aligned}
  \langle\Phi_p f,g\rangle
  &\le 1+C_k\sum_{r\ge1}p^{-r}\tau_r^{-(k-2)/2}\\
  &\hspace{16mm}\cdot\left(\int w(t)\sum_i
    \beta_{i+r}^{2/k}(\beta_i+Q^{-r}\beta_{i+r})^{c}\,dt\right)^{1/2},
\end{aligned} \tag{4}
```

where $`\tau_1=1/4`$ and $`\tau_r=1/(4r(r+1))`$ for $`r\ge2`$. Indeed in the geometric sum there the cutoff for $`u_{a,i}`$ is $`(c\tau_r)^{-k}(\beta_i+Q^{-r}\beta_{i+r})`$. Here and below $`C_k`$ can increase at each occurrence.

The terms with $`r\ge2`$ contribute at most $`C_k p^{-2}`$ by Hölder. For $`r=1`$, subadditivity of the power $`c`$ bounds the part from $`Q^{-1}\beta_{i+1}`$ by $`C_k p^{-1}Q^{-c/2}=C_k p^{-k/2}`$. For the rest put

```math
D=\int w(t)\sum_i
\big(\beta_i^{1-1/k}\beta_{i+1}^{1/k}
  +\beta_i^{1/k}\beta_{i+1}^{1-1/k}\big)\,dt.
```

Since $`1/k\le 2/k\le1-1/k`$, each $`\beta_i^c\beta_{i+1}^{2/k}`$ is bounded by the sum of the two corresponding summands. Thus

```math
\langle\Phi_p f,g\rangle
  \le 1+C_k(p^{-3/2}+p^{-1}\sqrt D)
  \le 1+C_k p^{-1-\delta}+C_k p^{-1+\delta}D. \tag{5}
```

The final inequality uses $`2\sqrt D\le p^{-\delta}+p^\delta D`$.

## 2. Recovering a pointwise majorant

The function $`b_i(t)=w(t)^{1/k}\beta_i(t)^{1-1/k}`$ has norm one in $`\mathcal X`$ and satisfies

```math
\langle b,g\rangle=1,\qquad
\langle b,Bg\rangle=D.
```

Taking $`\lambda=C_k p^{-1+\delta}`$, $`\varepsilon=C_k p^{-1-\delta}`$ with a sufficiently large common constant now gives

```math
\langle\Phi_p f,g\rangle
  \le (1+\varepsilon)\|(I+\lambda B)g\|_{\mathcal Y}.
```

This holds for every nonnegative $`g\in\mathcal Y`$ by homogeneity and density, using $`\Phi_p f\in\mathcal X`$ by the earlier shell estimate.

In the real space $`\mathcal X`$ the convex set

```math
\{(I+\lambda B)\psi-u:\ \psi,u\ge0,\quad
\|\psi\|_{\mathcal X}\le1+\varepsilon\}
```

is weakly closed. Indeed the bounded positive ball is weakly compact by reflexivity, its linear image is weakly compact and the negative cone is weakly closed. If $`\Phi_p f`$ were outside this set a strictly separating linear functional would be given by a $`g\in\mathcal Y`$, necessarily nonnegative because of the negative cone. But the supremum of this functional on the set is exactly $`(1+\varepsilon)\|(I+\lambda B)g\|_{\mathcal Y}`$, a contradiction.

Finally all but finitely many shells of the transform are constant on the shell, since the transform is locally constant of compact support. On each remaining shell the rearranged function is a finite step function. Average $`\psi`$ in $`t`$ on a common refining finite partition. This preserves the pointwise bound almost everywhere, since the shifts commute with averaging, and the mixed norm cannot increase. Rescale to general $`f`$, using zero for zero input. This proves (3).
