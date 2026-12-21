# One-sided control of the shell error

[Main results and proof index](README.md)

Use $`k\ge3`$, $`q=k/(k-1)`$, $`d=k-1`$, $`p`$ prime, $`Q=p^d`$ and $`\lambda=p^{-1/k}`$. All constants in this chapter depend only on $`k`$. Take a locally constant compactly supported function $`f`$ on $`\mathbb Q_p^d`$ and use the [self-dual Haar convention](../adelic-triples/shells.md#1-shells-and-measure). On $`0<t<1-Q^{-1}`$ write $`\Phi_p f(j,t)`$ for the decreasing rearrangement of

```math
Q^{-j/k}|\widehat f(p^j u)|
  \quad (u\in\mathbb Z_p^d\setminus p\mathbb Z_p^d)
```

in restricted Haar measure. Put

```math
\mathcal X=L^k_t(\ell^q_j),\qquad
\mathcal Y=L^q_t(\ell^k_j),\qquad
(S\psi)_j=\psi_{j+1}.
```

**Lemma.** There is $`C=C(k)`$ such that for each $`f`$ we can choose $`\psi\ge0`$ satisfying

```math
\Phi_p f\le (I+C\lambda S)\psi,\qquad
\|\psi\|_{\mathcal X}\le (1+C/p)\|f\|_q. \tag{3}
```

We can take $`\psi`$ constant in $`t`$ on a common finite partition for all integer indices. The sign of the shift in (3) will let us use another sum of shifts in the same direction.

## 1. A one-sided overlap

Normalize $`\|f\|_q=1`$. Take nonnegative simple $`g`$ of norm one in $`\mathcal Y`$ with finite index support. Write

```math
g_i(t)=w(t)^{1/q}\beta_i(t)^{1/k},
```

where $`w`$ is a probability density and $`\sum_i\beta_i(t)=1`$ on its support. Put $`c=1-2/k`$.

Use the [Fourier shell summation](../adelic-triples/sharper.md#4-summation) through its penultimate display. As in [the dimension $`k`$ proof](../endpoint-shells/local.md#1-overlap-in-the-dual-functions), choose the maps that give the rearrangements and absorb the transform phase in the dual test. Keeping the present $`Q`$ gives

```math
\begin{aligned}
  \langle\Phi_p f,g\rangle
  &\le1+C_k\sum_{r\ge1}Q^{-r/k}\tau_r^{-(k-2)/2}\\
  &\hspace{16mm}\cdot\left(\int w(t)\sum_i
    \beta_{i+r}^{2/k}(\beta_i+Q^{-r}\beta_{i+r})^c\,dt\right)^{1/2},
\end{aligned} \tag{4}
```

where $`\tau_1=1/4`$ and $`\tau_r=1/(4r(r+1))`$ for $`r\ge2`$. The terms with $`r\ge2`$ cost $`O_k(Q^{-2/k})`$ by Hölder. For $`r=1`$ the part from $`Q^{-1}\beta_{i+1}`$ costs $`O_k(Q^{-1/k-c/2})=O_k(Q^{-1/2})`$ by subadditivity. Both bounds are $`O_k(1/p)`$ since $`d=k-1`$.

Put

```math
D=\int w(t)\sum_i\beta_i^{1/k}\beta_{i+1}^{1-1/k}\,dt.
```

With $`\theta=2/(k-1)\le1`$, the remaining product is

```math
\beta_i^c\beta_{i+1}^{2/k}
  =\big(\beta_i^{1/k}\beta_{i+1}^{1-1/k}\big)^\theta
\beta_i^{1-\theta}.
```

Omit the final factor if $`\theta=1`$. By Hölder in both variables the remaining square root in (4) is at most $`D^{1/(k-1)}`$. Thus

```math
\begin{aligned}
  \langle\Phi_p f,g\rangle
  &\le1+C_k\big(p^{-1}+\lambda^{k-1} D^{1/(k-1)}\big)\\
  &\le1+C_k\big(p^{-1}+\lambda D\big).
\end{aligned} \tag{5}
```

Indeed the middle term $`\lambda^{k-1}D^{1/(k-1)}`$ is the geometric mean of $`\lambda D`$ and $`\lambda^k=p^{-1}`$ with weights $`1/(k-1)`$ and $`(k-2)/(k-1)`$. Here and below $`C_k`$ may increase from line to line.

## 2. Recovering the bound on functions

The function $`b_i=w^{1/k}\beta_i^{1-1/k}`$ has $`\mathcal X`$ norm one and

```math
\langle b,g\rangle=1,\qquad
\langle S b,g\rangle=D.
```

Consequently (5) implies

```math
\langle\Phi_p f,g\rangle
  \le (1+C/p)\|(I+C\lambda S)^*g\|_{\mathcal Y}.
```

This extends to all $`g\ge0`$ in $`\mathcal Y`$ by homogeneity and density, since $`\Phi_p f\in\mathcal X`$ by the same earlier shell bound.

For completeness the real convex set

```math
\{(I+C\lambda S)\psi-u:\ \psi,u\ge0,\quad
\|\psi\|_{\mathcal X}\le1+C/p\}
```

is weakly closed. The positive ball is weakly compact by reflexivity and the negative cone is weakly closed. If $`\Phi_p f`$ were outside, a strictly separating functional would necessarily be given by nonnegative $`g\in\mathcal Y`$ because of the negative cone. The preceding inequality rules this out since its right side is exactly the supremum of that functional over the set.

The transform is locally constant of compact support, so all but finitely many rearranged shells are constant and the others are finite step functions. Average $`\psi`$ over a common refining partition of the $`t`$ interval. The inequalities persist by Jensen and commutation with $`S`$. Rescale to general $`f`$, taking zero at the zero input. This proves (3).
