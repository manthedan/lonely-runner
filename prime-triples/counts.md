# Scaled differences between distinct classes

[Statement and proof index](README.md)

Use the [ergodic setting and notation](overlap.md#1-rates) of the overlap lemma. For $`q\in\mathbb Q\setminus\{0\}`$ set

```math
A_{R,q}(w)=\#\{(i,j):0\le s_i,s_j<R,\
z_i,z_j\text{ in distinct classes},\
z_j-qz_i=w\}.
```

Here and below all sums over values of displacement tests are over their countable supports in $`\mathbb A`$.

**Counting theorem.** Almost surely

```math
\sum_w A_{R,q}(w)^2=o(R^3). \tag{1}
```

In particular, for **any** sets $`F_R\subseteq\mathbb A`$ of size $`O(R)`$, even chosen from the observed points,

```math
\sum_{w\in F_R} A_{R,q}(w)=o(R^2). \tag{2}
```

This follows from (1) by Cauchy–Schwarz. The assertions hold simultaneously for all such $`q`$.

## 1. Matching short displacements

Write $`U_{R,M}`$ for the number of paired representations $`(i,j),(i',j')`$ of any common $`w`$ counted in (1) with $`|s_{i'}-s_i|\le M`$. They have

```math
u=z_{i'}-z_i,\qquad z_{j'}-z_j=q u. \tag{3}
```

We prove almost surely

```math
\lim_{M\to\infty}\limsup_{R\to\infty}
  \frac{U_{R,M}}{M R^2}=0, \tag{4}
```

using positive integers $`M`$.

For fixed $`M`$ the terms with $`u\notin\Gamma`$ are $`o(R^2)`$. To see this, consider the measure

```math
\frac1R\sum_{0\le s_i<R}\sum_{i':\,|s_{i'}-s_i|\le M}
1_{\{z_{i'}-z_i\notin\Gamma\}}\delta_{z_{i'}-z_i}.
```

It is on the compact set $`[-M,M]\times K`$. It converges weakly to a nonatomic measure, the corresponding restriction of the component's displacement measure. Use the pointwise ergodic theorem on a countable dense set of continuous tests, since the count in the displacement window per unit root interval is integrable by the second moment. Passing from sliding averages to actual counts costs vanishing boundary errors almost surely, by integrability and Borel–Cantelli at integer times. Thus the largest single mass tends to zero, by compactness and weak convergence. The total number of pairs for $`j,j'`$ with gap at most $`|q|M`$ is $`O_M(R)`$ by the same argument without deleting atoms. Each such pair specifies $`u`$ uniquely in (3), proving the bound.

On $`\Gamma`$ the analogous empirical measures without the deletion and **restricted** to $`\Gamma`$ converge in total variation to the masses $`g(u)`$ on the indicated gap window. Use pointwise convergence on the countable set and convergence of the total mass by the ergodic theorem. Similarly for any fixed finite collection of classes of positive rate and their own masses $`g_C(u)`$, using [the marked flow](overlap.md#1-rates). We apply these statements to root windows for $`i,j`$ and allow the partners outside $`[0,R)`$.

## 2. The distinct-class condition

Choose any finite set $`\mathcal F`$ of positive-rate classes and write

```math
g_*(u)=g(u)-\sum_{C\in\mathcal F}g_C(u)\ge0.
```

Use the empirical limits in §1. Terms in (3) with $`i,j`$ in two selected distinct classes $`C,D`$ contribute at most

```math
\sum_{\substack{u\in\Gamma\\|s(u)|\le M}}
g_C(u)g_D(q u)
```

to the limsup of $`U_{R,M}/R^2`$. This is $`o(M)`$ by [the overlap lemma](overlap.md#2-the-overlap-lemma). For the remaining terms at least one initial point is outside the selected classes. The upper bound on their contribution to the same limsup is

```math
c\sum_{\substack{u\in\Gamma\\ |s(u)|\le M}}g_*(u)
  + c\sum_{\substack{v\in\Gamma\\ |s(v)|\le |q|M}}g_*(v).
```

Here we used $`g\le c`$ and injectivity of $`u\mapsto q u`$. If $`u\in\Gamma`$ but $`q u\notin\Gamma`$, the latter displacement is absent almost surely by countability of the rational span of $`\Gamma`$. By (1) of [the rates calculation](overlap.md#1-rates), the last bound divided by $`M`$ tends to

```math
2c(1+|q|)\sum_{C\notin\mathcal F} W_C^2.
```

Exhaust the positive-rate classes by finite cutoffs to prove (4).

Finally split the representations for each $`w`$ by the interval of length $`M`$ containing $`s_i`$, starting from zero. Each pair in one bin contributes to $`U_{R,M}`$. Hence

```math
\sum_w A_{R,q}(w)^2
  \le \lceil R/M\rceil U_{R,M}
```

by Cauchy–Schwarz. Apply (4) to conclude (1).
