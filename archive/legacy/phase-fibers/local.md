# Local laws of the hidden positions

[Results](README.md) · [Exchange](exchange.md) · [Phase differences](lifts.md)

## 1. Uniformity and actual marks

In each component fix hidden origins for $`C`$ as in the [lattice construction](../prime-layers/short.md#1-phase-and-lattice). Use the [typical point law](../prime-layers/choices.md#1-lists-fixed-throughout-the-process) $`(Y,\lambda)`$ of its hidden position and its finite label. At place $`\ell`$ and for $`n\ge1`$ write

```math
\mu_\ell^n=\mathcal L_\omega(Y_\ell\mid\lambda\equiv j\bmod n),
  \qquad K_\ell^n=nK_\ell(X_n).
```

This local law has intrinsic module $`K_\ell^n`$ by projection, since taking the conditional law corresponds to scaling back from $`X_n`$ and translating. It depends only on the part of $`n`$ supported on the list $`J_\ell`$. Indeed after imposing that part, impose any remaining prime factors one at a time. The lists are invariant, and each such label residue is independent of the local position in the current component. This applies also to repeated prime factors.
**Lemma.** For almost all $`(\omega,j)`$ in ordinary component law times Haar probability, for every fixed $`m\ge1`$,

```math
\inf_B\|\mu_\ell^{md}-m_B\|_{\mathrm{TV}}\longrightarrow0 \tag{7}
```

as $`\ell\to\infty`$ and the least prime factor of the squarefree integer $`d`$ tends to infinity, allowing $`d=1`$. The infimum is over cosets $`B`$ of $`K_\ell^{md}`$, with uniform probability $`m_B`$. In this range a unique coset eventually has mass greater than $`1/2`$.

Moreover at almost every actual point of $`C`$, take its label for $`j`$. Eventually in this same range $`Y_\ell`$ belongs to that coset.

**Proof.** First take $`m=1`$. Sample the component and then a typical marked point with $`j=\lambda`$, which is Haar conditional on the component. For any finite list of primes all above a cutoff $`A`$ choose an independent random subset by fair coins and take its product $`d`$. At this fixed subset the component after projection at $`j\bmod d`$ has ordinary law and the selected point has its usual typical hidden law there, up to the stated coordinate changes. Indeed each residue is uniform within every component and the projected rate of $`C`$ is unchanged.
In this projected component [tail approximation](../prime-layers/choices.md#2-large-primes-appearing-together) gives a law on the places $`\ell>A`$ close in total variation to uniform on a single coset of the product of its modules, with error tending to zero in probability as $`A\to\infty`$. The point is therefore inside that coset with probability tending to one. After scaling back and translating, this gives both claims simultaneously at every $`\ell>A`$ for the sampled subset.

For any fixed error tolerance less than $`1/2`$, if any subset and place fail either test, select a witness before drawing the coins. Matching the restriction on the at most $`r`$ primes of the list in $`J_\ell`$ costs probability at worst $`2^{-r}`$. The failure then persists for the sampled subset by the exact marginal dependence just proved. Thus the probability of any failure tends to zero, uniformly in the finite list. Exhaust the primes above $`A`$ by finite lists, then send $`A`$ to infinity and use a countable sequence of tolerances. This proves the almost sure claims. For fixed $`m`$ first project to the chosen residue modulo $`m`$ and apply this argument in that component. Pulling back gives (7) and the point statement.

The first assertion transfers to the pair law by [absolute continuity](exchange.md#1-the-array-and-the-full-product). The assertion about actual points holds simultaneously for all ordinary points of $`C`$ almost surely, by integration against their intensity.
## 2. A compact module

Use (3) of [Theorem 2](README.md#2-lattices-of-agreements). We have

```math
M_\ell(z)=K_\ell^n
  \quad\text{whenever }d_\ell\mid n\text{ and }n\mid a, \tag{8}
```

by the exact dependence above. Under (4) write $`a_0=a/d`$, so $`a'=q a_0`$. Choose $`v`$ the part of $`a_0`$ supported on $`J_\ell`$, meaning the integer with all its valuations at those primes and none elsewhere. In (8) take $`n=dv`$ in the source and $`n'=qv`$ in the target. The two resulting projections agree up to an integral translation of the finite label, since both remove the same residue modulo $`v`$ after arriving at $`X_d`$. This proves

```math
M_\ell(z')=(q/d) M_\ell(z)
```

at each place, without any large-prime condition.

We show that at every sufficiently large $`\ell`$,

```math
M_\ell(z)=
\begin{cases}
  K_\ell^\ell &\ell\mid a,\\
  K_\ell(X) &\ell\nmid a.
\end{cases} \tag{9}
```

If there are infinitely many failures, pass to a subsequence $`\ell\to\infty`$ on which either all or none are agreement primes. On a further subsequence write $`d_\ell=m d`$ with $`m`$ fixed and the least prime of $`d`$ tending to infinity. This is possible because the lists have bounded size and each valuation of $`a`$ is fixed and finite. Also $`d`$ is eventually squarefree since prime squares divide $`a`$ only finitely often. If $`\ell\mid a`$ we can include $`\ell`$ in $`d`$, adjoining this factor if necessary by (8).

At $`X_m`$ the primes of $`d`$ are agreements, so (2) there computes $`M_\ell=K_\ell^{md}`$. The module before those agreements in source coordinates is $`K_\ell^m=K_\ell(X)`$ for all large $`\ell`$, since both are integral modules in the same fixed rational basis outside finitely many places. If $`\ell\nmid a`$ the module is unchanged, as required. If $`\ell\mid a`$, then $`K_\ell^{md}`$ and $`K_\ell^d=K_\ell^\ell`$ both have index $`\ell`$ in $`K_\ell(X)`$ by (1)–(2) at $`X_m`$ and $`X`$ respectively.
In this last case $`\mu_\ell^{md}\le m\mu_\ell^d`$ because the label is Haar. By (7) the first measure concentrates on a coset of $`K_\ell^{md}`$. Therefore the second gives this same coset mass at least $`(1-o(1))/m`$, while it is within $`o(1)`$ of uniform on a coset of $`K_\ell^d`$. Distinct index $`\ell`$ submodules have intersection of relative measure $`1/\ell`$ in each. Thus the modules agree for large $`\ell`$ on the subsequence, proving (9).

In any rational basis $`M_\ell`$ now lies in the integral module for all large $`\ell`$. Further, at infinitely many places it has index $`\ell`$ there since there are infinitely many agreements by Haar domination. This proves compactness and zero Haar measure and completes Theorem 2.
