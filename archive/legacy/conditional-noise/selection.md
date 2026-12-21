# Deterministic units and additional slow observations

[Main results and proof index](README.md)

## 1. Selecting one conditional law

Take the joint limit (5). By [the removed-label independence](removed.md#3-combining-the-observations), almost every value $`(\kappa,\mu)`$ of $`\Xi`$ gives a law $`\mu`$ in which $`Z_D`$ has its original Poisson law and is independent of the entire $`W`$ tuple. All values outside a null set also give the same original law of $`X`$. Consequently the definitions of $`S,P,\nu`$ from its natural filtration are the same up to null sets, and [Proposition 2](physical.md) gives under $`\mu`$

```math
\mathcal L(P\mid S,\nu,(A^\gamma)_\gamma)
  =\operatorname{Pois}(\nu). \tag{11}
```

Indeed one can disintegrate on $`\Xi`$ by using countable determining families on standard Borel spaces. The marked processes in this identity are measurable functions of the corresponding observations, using completed versions under the fixed marginal law of $`X`$.

Fix one such value in the support of $`\mathcal L(\Xi)`$ and take deterministic unit choices with

```math
(\kappa_N,\mu_N(\kappa_N))\longrightarrow
(\kappa,\mu).
```

For every open neighborhood of the selected point the finite law of $`\Xi_N`$ assigns positive mass there eventually by weak convergence. Use decreasing metric balls and a slow diagonal choice. We work on this sequence for the rest of the proof.

The tuple of the $`W`$ observations with law $`\mu`$ has the ordinary real translations and [clock actions](../profile-clocks/clocks.md#2-actions-on-the-observations) for all positive rational dilations and all clock changes. These follow from the fixed-unit transformations of [the finite sample](coupling.md#3-dilations-that-keep-a-finite-set-of-clock-names). For the triangular shears, a clock change with a single entry $`c`$ at $`(p,j)`$ adds $`c\kappa_p u_p`$ to $`a_p`$ on class $`j`$ and fixes higher classes, by the compact tag calculation of (6). Hence [profile detection](../profile-clocks/profiles.md#1-a-statement-for-the-limiting-observations) applies with tags $`\kappa_p u_p`$. This deterministic relabeling does not change the history fields, and knowing $`a_p/(\kappa_p u_p)`$ is equivalent to knowing $`a_p/u_p`$. It yields lists for the latter, unrotated coordinates and the classes, for every actual $`S`$ point in the open future of any deterministic cutoff. In fact the time atoms of the original compensator form a predictable time set for the full tuple filtration by inclusion of filtrations. No earlier observation of the removed process is used.

## 2. A slow variable

Take any slow observation $`B_N`$ of [Theorem 1](README.md#1-earlier-observations-and-residual-counts), and any measurable function $`\zeta_N`$ of it with values in a compact metric space. Take any further joint limit of these variables with the processes, writing $`\zeta`$ for the limiting variable. The joint law is invariant under simultaneous real translations with $`\zeta`$ fixed, by the slow condition. Then

```math
\begin{aligned}
  &Z_D\ \text{is independent of }((X^\gamma)_\gamma,\zeta),\\
  &\mathcal L(P\mid S,\nu,(A^\gamma)_\gamma,\zeta)
    =\operatorname{Pois}(\nu).
\end{aligned} \tag{12}
```

Here is the argument for the second statement. Set $`U_0=(S,\nu,(A^\gamma)_\gamma)`$, so (11) applies. For a bounded test $`f`$ of $`P`$ on a bounded time interval, put

```math
f_0=f(P)-\int f\,d\operatorname{Pois}(\nu).
```

Take bounded tests $`b`$ of $`U_0`$ and $`g`$ of $`\zeta`$. In the expectation of $`g f_0 b`$ replace $`f_0 b`$ by its average over the first $`n`$ integer time translates, by the joint invariance. The average tends to zero in mean square. Indeed condition on $`U_0`$. Each translated $`b`$ is known and the translated tests $`f_0`$ are centered and independent for disjoint supporting intervals, since (11) holds and $`\nu`$ is fixed under real translations as a measure. Thus the second moment is $`O_f(1/n)`$ for $`|b|\le1`$. This proves the conditional law by exhaustion and countable generation. The first assertion follows by the very same averaging with $`Z_D`$ in place of $`P`$, a deterministic Poisson intensity and the full $`W`$ tuple in place of $`U_0`$.

Only invariance of the limiting joint law under real translations was needed for the extra variable here. In particular the slow observations need have no shear or dilation symmetries.
