# Innovations from one list and counts from another

[Main results and proof index](README.md)

We give a two-process form of [predictable orthogonality](../forecast/predictable.md). The observer sees one process. The point against which its innovations are tested can belong to a different process, invisible to that observer even after the point has occurred. This requires the estimate for **both** time orders.

## 1. Assumptions and result

Use the cluster model of [the forecast theorem](../forecast/splitting.md#1-the-process-and-the-result). For each of two processes $`R,S`$ a mark $`C`$ is a nonempty multiset of roots $`(x,a)`$, with label $`x`$ and finite coordinate $`a\in\mathbb A_f`$. Multiplication by a positive rational $`q`$ acts on the finite coordinate alone within a mark. Each process has at most one point per real time, though that point may have many roots. The label spaces and locally finite label measures may differ. We assume the raw root intensities are dominated by $`ds\,\sigma(dx)\,da`$ for the corresponding label measures $`\sigma`$, with finite measure on increasing label windows $`L_n`$ exhausting the spaces. Use the cluster windows

```math
U=U_{n,d}=\{C:C(L_n\times d^{-1}\widehat{\mathbb Z})>0\},\qquad d\in\mathbb N.
```

Let $`Z`$ be an optional initial observation. Suppose $`(R,S,Z)`$ has a joint law invariant under real shifts $`\theta_h`$ subtracting $`h`$ from the times, and positive rational dilations $`D_q`$ multiplying the times and finite coordinates by $`q`$. These actions on $`Z`$ must be measurable and invertible, with $`D_q\theta_h=\theta_{qh}D_q`$ and the usual group laws. We work with standard Borel observations. Write $`\eta_R=dt\,\tau_R(dD)`$ and $`\eta_S=ds\,\tau_S(dC)`$ for the intensities. We assume exact product second moments at different times, in each process and across the processes. For example,

```math
\mathbb E[S(ds,dC)R(dt,dD)]
  =\eta_S(ds,dC)\,\eta_R(dt,dD)\qquad(s\ne t).
```

Let $`A`$ be the predictable compensator of $`R`$ in the usual augmentation of its own filtration enlarged from the start by $`Z`$. Set $`M=R-A`$. Suppose there is a measurable set of times $`G(Z)`$ determined by the initial observation such that $`S`$ is carried by $`G(Z)`$ and $`R`$ gives it no mass, almost surely.

**Lemma 2.** For any deterministic Borel window $`B`$ with $`\eta_S(B)<\infty`$ and predictable $`h`$ in this enlarged filtration with $`\mathbb E A(h^2)<\infty`$,

```math
\boxed{\qquad \mathbb E[S(B)M(h)\mid Z]=0 .\qquad} \tag{1}
```

The conclusion holds without an entropy assumption on $`Z`$. We apply it with zero entropy so that $`A`$ is the natural compensator by [Lemma 1](history.md#1-no-new-information-about-the-future).

## 2. The sign at nonzero delays

The compensator facts in [Predictable §2](../forecast/predictable.md#2-compensator-facts-and-a-one-sided-bound) hold in this filtration. Both actions transport the filtration to itself with the corresponding time change. By uniqueness of compensators the joint law including $`A`$ retains the two invariances. In particular, for deterministic $`f`$ on finite windows,

```math
\|A(f)-\eta_R(f)\|_2\le2\|f\|_{L^2(\eta_R)},\qquad
\|S(f)-\eta_S(f)\|_2=\|f\|_{L^2(\eta_S)}
```

using the respective mark spaces. Also $`\mathbb E M(h)^2\le\mathbb E A(h^2)`$. These inequalities follow from the martingale jump-square estimate and the assumed second moments.

Write $`H_t=((\theta_t R)^-,\theta_t Z)`$, with strict past denoted by a superscript minus. The key inequality is

```math
\mathbb E\sum_{(s,C)\in S,\ 0\le s<1}
f(C)\int\psi(t-s)g(H_t,D)\,dM(t,D)\ \le 0 \tag{2}
```

for $`0\le f,g\le1`$ supported respectively on windows $`U'`$ of $`S`$ and $`U`$ of $`R`$, and continuous $`0\le\psi\le1`$ supported on $`a\le|t-s|\le b`$ in the delay variable, $`0<a<b<\infty`$. The point in $`S`$ is allowed on either side. The [prime calculation](switch.md) proves (2) and checks the enlargement by $`Z`$.

## 3. Vanishing of the signed measure

By stationarity write on $`t\ne s`$

```math
\mathbb E[S(ds,dC)(A-R)(dt,dD)]
  =ds\,\Delta(dy,dC,dD),\qquad y=t-s.
```

This is locally finite on bounded windows by the second moment estimates. Taking $`g`$ independent of $`H_t`$ in (2) shows that $`\Delta`$ is nonnegative on the whole domain. Indeed we can test rectangles of the marks and nonnegative continuous functions supported on either side of zero. The diagonal of $`S\otimes A`$ has zero mass, since $`A`$ gives $`G(Z)`$ no mass by compensation on that predictable set. The diagonal of $`S\otimes R`$ is zero as well.

For bounded nonnegative functions $`u,v`$ on finite mark windows, take the covariance of $`S`$ weighted by $`u`$ and $`A`$ weighted by $`v`$, both restricted to $`[0,T]`$. The exact mixed pair law off the diagonal gives

```math
\int (T-|y|)_+ u(C)v(D)\,d\Delta
  \le2T\|u\|_{L^2(\tau_S)}\|v\|_{L^2(\tau_R)}.
```

Divide by $`T`$ and send $`T`$ to infinity. We have a bounded bilinear form on the entire nonzero delay range.

We recall why dilation now forces $`\Delta=0`$, following [Predictable §5](../forecast/predictable.md#5-the-covariance-has-no-positive-delay-mass). Otherwise for some $`0<a<b`$ and windows $`U',U`$,

```math
\Delta\{a\le|y|\le b,\ C\in U',\ D\in U\}=\delta>0.
```

The marginal $`\gamma`$ on $`C`$ of $`\Delta`$ restricted to these two mark windows, over all nonzero delays, has a density in $`L^2(\tau_S|_{U'})`$ by the bilinear bound. Select measurably one eligible root on $`U'`$ and let $`B_p(C)`$ indicate divisibility by the prime $`p`$ of $`d'`$ times its finite coordinate, where $`d'`$ is the defining denominator of $`U'`$. Let $`E_p`$ be the set of marks in $`U'`$ that gain eligible roots on multiplication by $`p`$. The [prime estimates](switch.md#1-prime-blocks) give

```math
\sum_{p<2^{J+1}} p^{-1}\gamma(E_p)=o(\log J),\qquad
  \sup_j\sum_{2^j\le p<2^{j+1}}B_p(C)\in L^2(\tau_S|_{U'}).
```

For the first assertion truncate the density at a fixed level, then bound the remainder by its $`L^1`$ norm times the prime harmonic sum. For the second use that the square of the supremum is bounded by one plus twice the sum of the block second factorial counts, of finite integral by domination of the selected root by Haar measure.

The simultaneous dilation $`(y,C,D)\mapsto(py,pC,pD)`$ scales the mass of images under $`\Delta`$ by $`1/p`$, due to the real factor $`ds`$ already removed. The windows are preserved under integer multiplication in the sense $`pU'\subset U'`$ and $`pU\subset U`$. For $`C\in U'\setminus E_p`$ one has $`B_p(pC)=1`$. Thus

```math
\Delta\{pa\le|y|\le pb,\ C\in U',\ D\in U,\ B_p(C)=1\}
\ \ge\ (\delta-\gamma(E_p))/p.
```

The sum of these lower bounds diverges. At fixed $`y\ne0`$ only a bounded number of dyadic blocks occur. Hence the sum of the left sides is bounded by a constant times the integral of the displayed supremum against $`\gamma`$, finite by Cauchy–Schwarz. This contradiction proves the vanishing.

## 4. All predictable tests

In (2) use $`g`$ and $`\mathbf1_U-g`$. Their sum gives zero by the vanishing just proved, so both integrals vanish. Stationarity in $`s`$ and monotone classes give the signed measure identity with the full coordinate $`H_t`$ retained, off the diagonal. This coordinate together with $`t`$ suffices for predictable weights at $`t`$, up to evanescent sets. For example a test in the augmented history at $`c`$ on $`(c,e]`$ can be read there using versions in the original enlarged history through $`c+1/n`$ with $`c+1/n<t`$. These versions agree outside one null set. The initial observation is recoverable from $`t,\theta_t Z`$ by inversion.

The diagonal is already zero. Thus $`\mathbb E[S(B)M(h)]=0`$ first for bounded tests on bounded windows. Approximation using the second moment bounds of §2 extends the identity to the asserted class. Multiplying $`h`$ by an arbitrary bounded function of $`Z`$ proves (1).
