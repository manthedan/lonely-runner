# Prime averaging for the two hits

[Main results and proof index](README.md)

Use the [setup and pruned list](setup.md). Take $`F\ge0`$ bounded by one. Use primes $`p\equiv1\bmod m`$ in the centered case, and $`p\equiv1\bmod m|k|`$ when the observed layer is nonzero. All these primes are coprime to $`m`$ and a nonzero $`k`$. Write

```math
H_P=\sum_{p\le P}1/p
```

on this progression. We use $`H_P\to\infty`$ as in [the one-point averaging argument](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence).

At a source point $`q=(j,n,k)`$ use the transformed test

```math
F_p(t,q)=F(M_N(pt),M_N(pt)(j,pn,k)),
```

assigning value zero when the transformed point is no longer primitive. The transformed position is $`(Bj,pz,k)`$, and the original residue at the old level is unchanged. Put

```math
J_{p,N}=\mathbb E_t\sum_{q\ {\mathrm{primitive}}}
f_N(j)\, A_p^{\ne}(t,q)\, F_p(t,q).
```

**Two-hit inequality.** We have

```math
\mathbb E[A X_N(f,F)]
  \le \frac1{H_P}\sum_{p\le P} p\,J_{p,N}
  +O_K(H_P^{-1/2})+o_{N\to\infty;P}(1) \tag{1}
```

for $`H_P\ge1`$. In particular the average on the right uses the weight $`p`$.

## 1. A lift with a common prime divisor

Let $`g`$ be the positive gcd of the coefficients of $`aB`$, including also $`h`$ when the offset is present. For this prime restrict $`J_{p,N}`$ to $`p\nmid v_j/g`$, decreasing it. This implies that the original horizontal and layer coordinates cannot all be divisible by $`p`$, so primitiveness at $`p`$ holds before and after the transformation. At any other prime, primitiveness is equivalent at the source and target. A shift of time by a multiple of $`m`$ changes the vertical numerator by a multiple of $`v_j`$, which preserves this condition.

For each $`w`$ replace $`r_w(\ell)`$ temporarily by $`r_{w,p}^*(\ell)`$ obtained by ignoring the $`p`$-part of the gcd. Equivalently, evaluate the same acceptance rule at the largest divisor of $`\gcd(\ell,w)`$ coprime to $`p`$. Then

```math
r_w(\ell)\le r_{w,p}^*(\ell)\le
  r_w(\ell)+\mathbf1_{\{p\mid w,\ p\mid\ell\}}.
```

By item 1 of [the pair estimates](setup.md#3-pair-estimates-used-in-the-proof), this replacement increases $`pJ_{p,N}`$ by at most $`O_K(1/p^2)`$, including all $`O_K(N^2)`$ label pairs. The new rule is unchanged under $`\ell\mapsto p\ell+s m w`$ for any integer $`s`$.

Now push the restricted and enlarged count from time $`t`$ to $`pt`$ modulo $`m`$. At a target time with numerators $`n,\ell`$ the number of simultaneous preimages is

```math
c_p(n,\ell)=
  \#\{s\bmod p:\ n\equiv s m v_j,\ \ell\equiv s m w\bmod p\}.
```

Indeed if the source time is $`(t'+s m)/p`$ for a lift of target time $`t'`$, the target numerators are obtained by multiplying the source numerators by $`p`$ and adding $`s m v_j,s m w`$. The phase errors at the source are divided by $`p`$. The distinct-center condition passes in both directions. The weight $`p`$ cancels the factor $`1/p`$ in the pushforward. Apart from the preceding error, this gives a lower bound for $`p J_{p,N}`$ by the target integral with multiplier $`c_p(n,\ell)`$, the restriction $`p\nmid v_j/g`$ and the relaxed rule.

Set

```math
d=\frac{v_j\ell-w n}{\gcd(v_j,w)}\ne0.
```

We claim that in this integral the multiplier can be replaced exactly by $`\mathbf1_{\{p\mid d\}}`$. If $`p`$ does not divide both speeds, the claim follows directly from the two congruences. Otherwise put

```math
u=p^{\min(\nu_p(g),\nu_p(w))}.
```

Since $`p\nmid v_j/g`$, this is the full common $`p`$-power of $`v_j`$ and $`w`$. Translate target time by $`s m/u`$ with $`s`$ uniform modulo $`u`$, translating $`n,\ell`$ by $`-s m v_j/u,-s m w/u`$ to preserve the errors. This translation is used separately for each pair of labels. The level-$`m`$ observation does not change, since $`u`$ divides **all** the presentation coefficients. The point and its residue are unchanged. Its primitiveness persists because away from $`p`$ the gcd of the horizontal and layer coordinates divides the numerator shift in those prime components, and at $`p`$ there is no restriction. The relaxed rule is unchanged since the part of $`w`$ coprime to $`p`$ divides the shift of $`\ell`$.

Both speeds are divisible by $`p`$, so $`c_p`$ is $`p`$ when both shifted numerators vanish modulo $`p`$, and zero otherwise. At least one of $`v_j/u,w/u`$ is a unit modulo $`p`$. A fraction $`1/p`$ of the shifts gives simultaneous vanishing if $`p\mid d`$, and none do otherwise. This proves the claim. We may now decrease the target integral by reverting to $`r_w`$. The same conclusion is thus valid whether or not the two speeds share a factor $`p`$.

## 2. Averaging the displacement condition

At fixed $`j,w`$ write

```math
R=H(v_j,w)/N,\qquad
\mathcal P_j=\{p\le P:p\nmid v_j/g\}
```

with the same progression condition on $`p`$. On the target support $`1\le|d|\le (K+1)R`$. For each nonzero signed $`d`$, the simultaneous-hit measure at this displacement is at most

```math
O_K\!\left(\frac1{N^2 R}\right).
```

There are $`\gcd(v_j,w)`$ pairs of centers per period of length one, each of overlap at most $`2K/(N\max(|v_j|,w))`$. We can discard all restrictions in bounding the absolute error of replacing

```math
\sum_{p\in\mathcal P_j}\mathbf1_{\{p\mid d\}}
  \quad\text{by}\quad
\sum_{p\in\mathcal P_j}1/p.
```

For each fixed $`P`$, the average absolute difference over $`1\le|d|\le(K+1)R`$ as $`R\to\infty`$ is at most $`\sqrt{H_P}+o_{R\to\infty;P}(1)`$ by CRT and the second moment on a full period. This is uniform over all its sublists of primes. Pairs with bounded $`R`$ are negligible by (3) of [the setup](setup.md#3-pair-estimates-used-in-the-proof) for each fixed cutoff. It follows that the total replacement costs $`O_K(\sqrt{H_P})+o_{N\to\infty;P}(1)`$ before division by $`H_P`$.

Lastly the cost of restoring the summands $`1/p`$ with $`p\mid v_j/g`$ is $`O_K(1)+o_{N\to\infty;P}(1)`$. For each fixed $`p`$ at most $`O_K(N/p)+o_{N\to\infty;p}(N)`$ of the horizontal indices satisfy this congruence. Indeed if some coefficient of $`aB/g`$ is nonzero modulo $`p`$, the proportion on the residue grid is $`1/p`$, with the Riemann approximation valid for each fixed prime by the shrinking mesh. Otherwise the offset is present and $`hk/g`$ is nonzero modulo $`p`$. The estimate now follows from the $`O_K(1/N^2)`$ bound at each label pair and summability of $`1/p^2`$.

After these replacements the target integral is $`H_P`$ times the distinct-center part of $`\mathbb E[A X_N(f,F)]`$. Coincidences are negligible by the setup. The errors of the relaxed rules also sum to $`O_K(1)`$, proving (1).
