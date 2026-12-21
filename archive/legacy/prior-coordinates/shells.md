# Two prime coordinates and a positive measure

[Statement and proof index](README.md)

## 1. The support lemma

Use a cluster space as in [the model](README.md#1-the-process) or its projection to any label set. Let $`M`$ be a **nonnegative measure** on pairs of positive times and cluster marks. Assume each marginal gives zero mass to $`\eta`$-null sets. We assume $`M`$ is invariant under both simultaneous shears and simultaneous dilations by two distinct primes $`p,r`$. Assume also that

```math
M(E\times E)\le\eta(E) \tag{1}
```

for every finite-intensity window $`E`$. We claim that $`M`$ is supported on $`\lambda_p=\lambda_p'`$.

Restrict both marks to a gate $`G`$ requiring some root with $`b`$ in a finite-measure set on which $`|u_p|_p,|u_r|_r`$ are bounded, and with

```math
a_l\in d^{-1}\mathbb Z_l\qquad(l\ne p,r).
```

There is no cut on $`a_p,a_r`$. This gate is preserved by both shears and both dilations, and such gates exhaust the cluster space. Put

```math
z=(\lambda_p,\lambda_r)\in L=\mathbb Q_p\times\mathbb Q_r.
```

Use Haar measure $`dz`$ normalized on the product of integral balls. For compact open subgroups $`H\subset L`$, the intensity of marks in $`G`$ with $`z\in H`$ is $`O_G(|H|)`$. This follows by integrating the raw bound after changing $`a_p,a_r`$ to the common coordinates at the tested label. Write $`w=z'-z`$ for the two-coordinate difference.

Project the restricted $`M`$ to $`(s,t,z,w)`$. By simultaneous shear invariance its image has the form

```math
dz\,\Gamma(ds,dt,dw). \tag{2}
```

For instance on bounded time intervals and compact open $`w`$ windows the marginal on $`z`$ is translation invariant and finite on compact sets by (1) and the gate bound. Haar uniqueness followed by exhaustion gives (2).

For each bounded future interval $`I`$ and compact open subgroup $`H`$, positivity and (1) show

```math
|H|\,\Gamma(I\times I\times H)
  =M\{s,t\in I,\ C,C'\in G,\ z,z'\in H\}
  \le O_G(|I|\,|H|).
```

The equality uses $`z,z'\in H`$ if and only if $`z,w\in H`$. Increasing $`H`$ to all of $`L`$ gives

```math
\Gamma(I\times I\times L)<\infty. \tag{3}
```

This is where positivity of the measure matters.

For $`q=p`$ or $`q=r`$, multiplication on $`L`$ scales Haar measure by $`1/q`$. Since $`M`$ is invariant, (2) gives $`\Gamma(qA)=q\,\Gamma(A)`$ when $`s,t,w`$ are scaled simultaneously. Fix $`R>1`$, and on the positive $`s`$ axis put

```math
\gamma_k(J)=\int\mathbf1_{\{s\in J,\ R^{-1}\le t/s\le R,\
\nu_p(w_p)=k\}}\frac{d\Gamma(s,t,w)}s,
  \qquad k\in\mathbb Z.
```

The sum of these measures is finite on every compact subinterval by (3). The scaling rules are

```math
\gamma_k(rJ)=\gamma_k(J),\qquad
\gamma_{k+1}(pJ)=\gamma_k(J).
```

In logarithmic coordinates the first means periodicity with period $`\log r`$. The mass on every half-open interval of one period is therefore the same. This holds also for atoms since the intervals are half-open. By the second rule the period masses agree for all $`k`$. Their sum is finite by (3), so each is zero. Exhaust the ratio range and the gates. Thus $`M`$ gives no mass to $`\lambda_p\ne\lambda_p'`$.

## 2. Two uses

On the complement in [the label partition](blocks.md#5-partition-of-the-labels) apply this lemma to $`\Delta`$ with $`p=2`$ and $`r=3`$. It is nonnegative there. Bound (1) follows from $`\Delta(\mathbf1_E,\mathbf1_E)=\langle K\mathbf1_E,\mathbf1_E\rangle`$ and the contraction bound in [the covariance construction](covariance.md). But $`\Delta`$ has zero total variation on equal $`\lambda_2`$ there, so $`\Delta=0`$. The operator $`K`$ vanishes as well.

Later [the conclusion](conclusion.md) will use the same lemma on the conditional mean restricted to pairs having equal $`\lambda_2`$, with $`p`$ any other prime.
