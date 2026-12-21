# Orthogonality of future counts to compensated past counts

[Main results and proof index](README.md)

This argument uses prime switching as in [the cluster argument](../return-history/clusters.md). It replaces the conditional Poisson concentration there by a one-sided exponential bound for an arbitrary simple counting process with its actual compensator. The sign of the resulting covariance and an integrated bound then force equality.

## 1. Statement

Take the process $`X`$ of §1 of [Splitting](splitting.md) with the same windows $`U=U_{n,d}`$ and all its hypotheses. In particular it is simple in real time with mark intensity $`\tau`$, time-mark intensity $`\eta=ds\,\tau(dC)`$, and invariant in law under all real shifts and positive rational dilations. Its raw root intensity is bounded by $`ds\,\sigma(dx)\,da`$. Assume in addition the exact factorial moment measure

```math
\rho_{2,X}=\eta^{\otimes2}
```

on pairs of distinct points. In the arithmetic model this is Theorem 2 of [Cluster pairs](../cluster-pairs/README.md).

Let $`\mathcal F_t`$ be the usual augmentation of the natural filtration up to and including time $`t`$. Write $`A`$ for the predictable compensator of the marked random measure $`X`$ in this filtration and $`M=X-A`$. Measures on the time axis are considered initially on bounded intervals and increasing finite mark windows. We use $`Z(f)`$ for the integral of $`f`$ against a measure $`Z`$.

**Theorem.** For every deterministic Borel window $`B`$ with $`\eta(B)<\infty`$ and every square integrable predictable integrand $`h`$, meaning $`\mathbb E A(h^2)<\infty`$, one has

```math
\mathbb E[A(B)M(h)]=0. \tag{1}
```

More precisely the expected signed measure

```math
\mathbb E\big[X(ds,dC) M(dt,dD)
\delta_{(\theta_t X)^-}(d\zeta)\big] \tag{2}
```

vanishes on $`t<s`$. Here the minus superscript means restriction to times strictly less than zero. Formula (2) allows bounded predictable weights at the earlier time, with deterministic support of finite intensity. It is asserted locally on finite windows, then by exhaustion.

The statement is orthogonality to the indicated integrals. It does not assume that every martingale in the filtration admits a representation by them.

## 2. Compensator facts and a one-sided bound

For existence and uniqueness of the predictable random measure we use the standard compensator theorem, for example [Cohen, Theorem 1](https://people.maths.ox.ac.uk/cohens/papers/jumpMRT.pdf#page=3). Apply it from each preceding integer time in the same filtration, using the countable exhaustion by finite-mean rectangles. Uniqueness gives consistency and also joint invariance of $`(X,A)`$ under shifts and dilations, since those maps transport the filtration. In particular for nonnegative predictable $`h`$,

```math
\mathbb E X(h)=\mathbb E A(h).
```

The integrals against $`M`$ of bounded predictable integrands on finite windows have mean zero, also after multiplication by a bounded variable known before the window. The measure $`A`$ has at most unit total mass at each time. To see this, restrict first to a finite rectangle and write $`a_t`$ for its time atom at $`t`$. These atoms are predictable as the jumps of the cumulative predictable process. Integrate $`\mathbf1_{\{a_t>1\}}`$ against $`A`$ and against $`X`$. The latter counts at most once at each such time, so equality of expectations proves the bound. Exhaust the whole space. We write $`A_t(g)=\int g(t,C)A(\{t\},dC)`$, and likewise for $`X_t`$.

For a bounded predictable integrand on a finite rectangle,

```math
\mathbb E M(h)^2\le \mathbb E A(h^2).
\tag{3}
```

In fact, square the cumulative integral by the finite variation product rule. The integral against $`M`$ using twice its previous value as multiplier has zero expectation after stopping the cumulative variation at a fixed level. The jump-square sum has expectation $`\mathbb E X(h^2)-\mathbb E\sum_t A_t(h)^2`$ for the stopped integrand, by simplicity and predictability. Remove the stop by Fatou. Approximation gives (3) on the stated square integrable class. For deterministic bounded $`f`$ of finite support in intensity, the pair assumption gives

```math
\|X(f)-\eta(f)\|_2=\|f\|_{L^2(\eta)},\qquad
\|A(f)-\eta(f)\|_2\le 2\|f\|_{L^2(\eta)}. \tag{4}
```

Let $`z`$ be bounded, predictable, nonnegative and supported on a finite rectangle. For $`\lambda>0`$,

```math
\mathbb E\exp\left(\lambda M(z)-\tfrac12\lambda^2 X(z^2)\right)\le1. \tag{5}
```

Here the last integral is against the observed points. To prove it take $`g=\lambda z`$ and the process starting at one given by

```math
L_v=
  \exp\left(-\int_{t\le v}g(t,C)\,dA^c(t,C)\right)
\prod_{t\le v}\frac{1+X_t(g)}{1+A_t(g)}.
```

The superscript $`c`$ omits the time atoms. The factors with a nonzero contribution are countable and the sums of their numerator and denominator increments are finite. Directly by the product rule,

```math
L_v=1+\int_{t\le v}
  \frac{L_{t-}g(t,C)}{1+A_t(g)}\,dM(t,C).
```

Stop when $`L`$ first exceeds a fixed level and use the compensator identity. Nonnegativity and Fatou give expectation at most one. The inequalities $`u-u^2/2\le\log(1+u)\le u`$ for $`u\ge0`$ give (5).

We will use (5) under a nonnegative weighting variable $`W`$, with $`m=\mathbb EW`$. For the bounded or integrable products below,

```math
\mathbb E[W M(z)]
  \le \frac{\mathbb E[W\log(W/m)]}{\lambda}
  +\frac{\lambda}2\mathbb E[W X(z^2)]. \tag{6}
```

If $`m=0`$ both sides are read as zero. Otherwise apply Jensen to the exponential in (5) multiplied by $`m/W`$ under the probability with density $`W/m`$, ignoring $`W=0`$. In particular if $`\mathbb E W^2\le c/p`$ and $`m\le c/p`$, the numerator in (6) is $`O_c(\log(2p)/p)`$ by $`W\log W\le W^2`$.

## 3. Divisors and prime blocks

Use $`K_j=\{p\text{ prime}:2^j\le p<2^{j+1}\}`$, $`H_j=\sum_{p\in K_j}1/p`$, and $`T_J=\sum_{1\le j\le J}H_j`$. We have $`H_j\ll1/j`$ and $`T_J=\log J+O(1)`$, as recalled in the prime overlap bound of [the cluster argument](../return-history/clusters.md). Fix an integer $`D_0>2`$ sufficiently large that for

```math
\mathcal R_j=\{\lceil j/D_0\rceil,\ldots,\lfloor j/2\rfloor\},
  \qquad
\sum_{r\in\mathcal R_j}H_r\asymp1
```

the estimate holds for all sufficiently large $`j`$. This follows by taking $`\log(D_0/2)`$ larger than twice the absolute error in the estimate for $`T_J`$, with a fixed margin. We also have

```math
c_{r,J}:=\sum_{\substack{1\le j\le J\\r\in\mathcal R_j}}H_j=O(1),
  \qquad L_J:=\sum_r c_{r,J}H_r\asymp T_J. \tag{7}
```

For each window $`U`$ let $`n(C)`$ count its eligible roots. In this section all eligibility refers to the defining root window of $`U`$. Select one eligible root on $`U`$, write $`a_0`$ for $`d`$ times its finite coordinate, and put $`B_p(C)=\mathbf1_{\{p\mid a_0\}}`$, zero off $`U`$. Let

```math
a_r(C)=\sum_{k\in K_r}\mathbf1_{kU}(C),\qquad
b_r(C)=\sum_{k\in K_r} B_k(C).
```

The selected root's law under $`\tau|_U`$ is bounded by $`d\sigma(L_n)`$ times Haar probability on $`\widehat{\mathbb Z}`$. In particular $`B_p\le\mathbf1_{pU}`$, and primes divide independently with probability $`1/p`$ under the dominating Haar probability. The argument of §3 of [Splitting](splitting.md) gives for uniformly bounded nonnegative deterministic weights $`w_{k,J}`$,

```math
\left\|\sum_{r\le J}\sum_{k\in K_r} w_{k,J}
  \left(\mathbf1_{kU}-k^{-1}\mathbf1_U\right)\right\|_{L^1(\tau)}
  =o(T_J). \tag{8}
```

Indeed replace the divisibility by that of the selected root at total cost $`o(T_J)`$ in $`L^1`$ by (2) there, and the remaining square integral is $`O_U(T_J)`$. Also

```math
\int b_r(b_r-1)\,d\tau\ll_U H_r^2,\qquad
E_r:=\int a_r\mathbf1_{\{a_r\ge2\}}\,d\tau,\qquad
\sum_{r\le J}E_r=o(T_J). \tag{9}
```

The last assertion follows from $`a_r\mathbf1_{\{a_r\ge2\}}\le2(a_r-b_r)+b_r(b_r-1)`$.

We need two further consequences. First,

```math
\sum_{\substack{k,l\in K_r\\ k\ne l}}
  \frac{\tau(U\cap(k/l)U)}{kl}\ll E_r/r. \tag{10}
```

In fact $`\tau(U\cap(k/l)U)=l\tau(lU\cap kU)`$. Hence the sum is at most $`2^{-r}\int a_r(a_r-1)\,d\tau`$, and $`a_r\le |K_r|\ll 2^r/r`$.

Second, the following exceptional masses are small in aggregate, with primes summed through block $`J`$.

```math
\begin{aligned}
  &\sum_p \tau\{C\in pU:n(C/p)<n(C)\}=o(T_J),\\
  &\sum_p p^{-1}\tau\{C\in U:n(pC)>n(C)\}=o(T_J).
\end{aligned} \tag{11}
```

On $`n(C)\le m`$ select the first $`m`$ eligible roots where they exist. For each such choice the normal order argument applies on its domain, by restriction of (8) and Haar domination of the chosen root. The number of primes with $`C\in pU`$ but with that root failing to remain eligible after division by $`p`$ has integral $`o(T_J)`$. Sum over these finitely many choices. On $`n(C)>m`$ use (8) then let $`m`$ grow. The second estimate follows by the substitution $`C=pC_0`$. This does not require uniformly bounded cluster sizes.

## 4. The one-sided estimate

Fix two windows $`U,U'`$. Let $`0<a<b<\infty`$, let $`0\le\psi\le1`$ be continuous supported in $`[-b,-a]`$, and take a measurable $`0\le g(\zeta,C)\le1`$ on strict histories and marks, vanishing for $`C\notin U`$. We prove

```math
\mathbb E\sum_{\substack{(s,C)\in X\\0\le s<1}}
f(C)\int \psi(t-s)g((\theta_t X)^-,D)\,dM(t,D)\le0 \tag{12}
```

for every measurable $`0\le f\le1`$ supported on $`U'`$. A function of the strict past in this form is predictable. Indeed counts in moving windows $`[t-v,t-u)`$ with rational $`v>u>0`$ and finite mark sets are left continuous and adapted, and these counts generate the strict history.

### A bounded integral

Work first with a cutoff. Let $`0\le\varphi\le1`$ be continuous with compact support inside $`(-\infty,0)`$, equal to one throughout $`[-b,-a]`$. Let $`\chi_L`$ be a continuous function in $`[0,1]`$ equal to one up to $`L`$ and zero after $`L+1`$. Define

```math
G(X,A)=\int\psi(t)g((\theta_t X)^-,D)
\chi_L\left(\int_{u<t}\varphi(u)(X+A)(du,U)\right)\,dM(t,D).
```

The integrand is predictable and nonnegative. The absolute value of the integral is bounded by $`L+3`$ since $`X+A`$ has time atoms of mass at most two. For $`G(\theta_h(X,A))`$ the effect of the shift is exactly to replace $`\psi(t),\varphi(u)`$ by $`\psi(t-h),\varphi(u-h)`$. Both the strict history and the ordering of times are unchanged after reindexing. Thus $`G`$ is continuous in the shift on every configuration locally finite on the windows, by dominated convergence. In particular

```math
d_j(X,A)=\sup_{|h|\le 2^{1-j/2}}|G(\theta_h(X,A))-G(X,A)|
\ \longrightarrow\ 0,\qquad d_j\le 2(L+3). \tag{13}
```

We write $`\mathcal K`$ for integration of a candidate mark and the jointly recentered $`(X,A)`$, summed over $`s\in[0,1)`$ as in (1) of [Splitting](splitting.md), here keeping the candidate in $`X`$. Its mark marginal is $`\tau`$. Joint stationarity gives the same recentering identity with any time interval. Write $`\omega=(X,A)`$ for short.

### Switching primes

Consider

```math
Q_J=\sum_{j\le J}\sum_{p\in K_j}
\mathbb E\!\sum_{\substack{(s,C)\in X,\ 0\le s<1\\C\in pU'}}
\sum_{r\in\mathcal R_j}\sum_{k\in K_r}
  \frac1k f((k/p)C)\,G(D_{k/p}\theta_s\omega).
```

By joint dilation invariance and stationarity the summand for $`p,k`$ is

```math
\frac1p\int \mathbf1_{kU'}(C) f(C)G(\omega)\,d\mathcal K(C,\omega).
```

Indeed the transformed center interval has length $`k/p`$. Therefore by (7) and (8),

```math
Q_J=L_J \int f(C)G(\omega)\,d\mathcal K(C,\omega)+o(T_J). \tag{14}
```

We may replace $`G(D_{k/p}\theta_s\omega)`$ by $`G(D_{k/p}\omega)`$ at cost $`o(T_J)`$. For the absolute error, change variables as above, now bounding the integrand by $`d_j`$ since the new shift is at most $`2^{1-j/2}`$. For fixed $`j_0`$, the terms with $`j<j_0`$ contribute $`O_{j_0,L,U'}(1)`$. For the rest use $`d_j\le d_{j_0}`$ and (8) with weights $`c_{r,J}`$. The upper limit of the error divided by $`L_J`$ is at most the integral of $`d_{j_0}`$ against $`\mathcal K`$ restricted to $`U'`$, tending to zero by (13).

Take first $`f`$ depending only on the eligible root labels for $`U'`$ and their rescaled finite coordinates modulo a fixed integer $`m`$. By (11) for $`U'`$ we may suppose the eligible roots of $`C,C/p,(k/p)C`$ correspond exactly under dilation, at cost $`o(T_J)`$. Indeed the first change costs at most a constant times the first sum in (11) because the sum of $`1/k`$ at each $`j`$ is bounded. For the second change make the substitution $`C=pC_0`$ and use the second sum in (11) with the bounded weights $`c_{r,J}`$. These comparisons apply because eligible root sets are nested under multiplication by an integer. Finitely many $`p`$ dividing $`m`$ cost $`O(1)`$. The value $`f((k/p)C)`$ can now be replaced by $`f_{p,u}(C)\in[0,1]`$, computed using the eligible roots of $`C`$ and multiplying their residues by $`up^{-1}\bmod m`$, with $`u=k\bmod m`$.

### One-sided exponential estimate

For each residue $`u`$ and denominator prime $`p\in K_j`$, write

```math
W=\sum_{\substack{(s,C)\in X,\ 0\le s<1\\C\in pU'}} f_{p,u}(C),
  \qquad
Z=\sum_{r\in\mathcal R_j}
\sum_{\substack{k\in K_r\\ k\equiv u\bmod m}}
k^{-1}G(D_{k/p}\omega).
```

After the replacements, $`Q_J`$ is the sum of $`\mathbb E[W Z]`$ over $`p,u`$, up to $`o(T_J)`$. The first and second moments of $`W`$ are $`O_{U'}(1/p)`$ by the pair assumption.

The variable $`Z`$ equals $`M(z)`$ for a nonnegative predictable $`z`$ bounded by the deterministic function

```math
z_0(t,C)=\sum_{r\in\mathcal R_j}\sum_{k\in K_r}
k^{-1}\mathbf1_{\{-bp/k\le t\le-ap/k,\ C\in(p/k)U\}}.
```

This follows by pulling back each integral along the dilation. The transformed history remains in the past and the transformed cutoff remains predictable. At fixed $`p`$ the sum has finite support in intensity contained in a finite rectangle. In particular by disjoint time supports of $`W`$ and $`z_0`$ and exact pair intensity,

```math
\mathbb E[W X(z^2)]\le \frac{\tau(U')}{p}\, I_p,\qquad
I_p=\int z_0^2\,d\eta.
```

The time annuli from different blocks overlap only a bounded number at a time. Squaring within each block and applying $`D_{k/p}`$ to the intersection of the supports for $`k,l`$ yields the bound $`(b-a)\tau(U\cap(k/l)U)`$ for its measure. The diagonal terms have sum at most $`(b-a)\tau(U)2^{-r}H_r`$. Hence by (9) and (10),

```math
I_p\ll_{a,b,U}\sum_{r\in\mathcal R_j}(2^{-r}H_r+ E_r/r),\qquad
\sum_{j\le J}\sum_{p\in K_j}(j/p) I_p=o(T_J). \tag{15}
```

For the last assertion use $`jH_j=O(1)`$ and count at most $`D_0r`$ possible $`j`$ for each $`r`$.

Apply (6) with $`\lambda=c j`$ for a fixed $`c>0`$. This gives

```math
\mathbb E[W Z]\ll_{U'} \frac1{cp}+\frac{cj}{p} I_p
```

as an upper bound on the signed expectation. Sum over the fixed number of residues and the primes, divide by $`L_J`$, use (15) and let $`J`$ tend to infinity followed by $`c`$ tending to infinity. By (14) the integral of $`fG`$ against $`\mathcal K`$ is nonpositive.

For a general $`f`$ on $`U'`$ enlarge the eligible root window by taking an increasing exhaustion, and refine the finite residue observations by divisibility. Include the original membership test by using a modulus that recovers it in the enlarged window. These tests on the enlarged window generate the mark sigma field. The preceding argument works with each such window in place of $`U'`$, and bounded approximation under $`\tau|_{U'}`$ proves the assertion for general $`f`$ there.

Finally let $`L\to\infty`$. The cutoff drops out by dominated convergence. Indeed after summing over candidates, an integrable upper bound is

```math
X([0,1]\times U')\,(X+A)([-b,1]\times U),
```

by (4). This proves (12).

## 5. The covariance has no positive-delay mass

Integrate the expected signed measure

```math
\mathbb E[X(ds,dC)(A-X)(dt,dD)]
```

on $`t<s`$ over $`0\le s<1`$, with coordinates $`y=s-t>0,C,D`$. Denote the result by $`\Delta`$. The original measure has the form $`ds\,\Delta(dy,dC,dD)`$ by stationarity. It is locally finite on bounded windows by (4). Taking $`g`$ independent of the history in (12) shows that $`\Delta`$ is nonnegative. Indeed its integral against products of nonnegative functions of $`C,D`$ and nonnegative continuous compactly supported functions of $`y`$ is nonnegative. Approximation on bounded windows and the rectangle algebra give the measure assertion.

For bounded nonnegative $`f,g`$ on finite mark windows we have

```math
\int f(C)g(D)\,d\Delta(y,C,D)\le
  2\|f\|_{L^2(\tau)}\|g\|_{L^2(\tau)}. \tag{16}
```

To prove this, consider the covariance of $`X`$ weighted by $`f`$ and $`A`$ weighted by $`g`$, both on the time interval $`[0,T]`$. The part with the $`A`$ time later than the $`X`$ time contributes zero to the covariance. The earlier $`X`$ count is usable as a predictable weight, so $`A`$ can be replaced by $`X`$ in this part and the pair assumption applies. Equal times give a nonnegative term since the product of the mean measures gives that diagonal mass zero. On the remaining part use the pair assumption to subtract the mean product, leaving precisely the contribution from $`\Delta`$. Thus (4) gives

```math
\int (T-y)_+ f(C)g(D)\,d\Delta(y,C,D)
  \le 2T\|f\|_{L^2(\tau)}\|g\|_{L^2(\tau)}.
```

Divide by $`T`$ and apply monotone convergence.

Under $`(y,C,D)\mapsto(qy,qC,qD)`$ the measure $`\Delta`$ scales on images by $`1/q`$. This follows from joint invariance and the factor $`ds`$ already extracted. Suppose

```math
\Delta([a,b]\times U\times U)=\delta>0
```

for some $`0<a<b<\infty`$. The marginal measure $`\gamma`$ on the first mark $`C`$ for $`\Delta`$ restricted to $`U\times U`$ in the two marks, with all delays included, has an $`L^2(\tau|_U)`$ density by (16). For each prime $`p`$ put

```math
D_p=\{C\in U:n(pC)>n(C)\}.
```

The second estimate in (11) and absolute continuity imply

```math
\sum_{j\le J}\sum_{p\in K_j}p^{-1}\gamma(D_p)=o(T_J).
```

For example, truncate the density at a fixed level and bound the remainder by $`T_J`$ times its $`L^1`$ tail.

If $`C\in U\setminus D_p`$, every eligible root of $`pC`$ is obtained from an eligible root of $`C`$. Consequently $`B_p(pC)=1`$ for the selected root of $`pC`$. Dilation gives

```math
\Delta\{pa\le y\le pb,\ C,D\in U,\ B_p(C)=1\}
  \ge \frac{\delta-\gamma(D_p)}p.
```

The sum of these lower bounds diverges. Yet the number of summands counting a fixed triple is at most a constant depending on $`b/a`$ times $`\sup_r b_r(C)`$, since the possible primes lie in $`[y/b,y/a]`$. This supremum belongs to $`L^2(\tau|_U)`$ by (9) and

```math
\big(\sup_r b_r(C)\big)^2\le 1+2\sum_r b_r(C)(b_r(C)-1).
```

It is integrable for $`\gamma`$ by Cauchy–Schwarz, a contradiction. Exhausting the windows shows $`\Delta=0`$.

## 6. Predictable weights

Return to (12). Apply it also to $`\mathbf1_U-g`$. Their sum is zero by §5, so both inequalities are equalities. By stationarity in the later time and a monotone class argument on the two marks, the delay and the recentered earlier history, this proves (2).

For precision, predictable integrands at $`t`$ can be tested using the absolute time $`t`$, the mark $`D`$ and $`(\theta_t X)^-`$, up to evanescent sets. It suffices to check elementary predictable sets $`(a,b]\times F`$, $`F\in\mathcal F_a`$, as well as mark restrictions. By right continuity and completion, for each $`n`$ choose a version of $`F`$ measurable in the original process through time $`a+1/n`$. For $`t>a`$ use the first such $`n`$ with $`a+1/n<t`$. These versions agree outside one null set and can be read using $`t`$ and the recentered strict past. Monotone classes give the assertion. Thus (2) holds against all bounded predictable weights at the earlier point and deterministic weights on the pair of times and marks, initially with bounded support on finite windows.

To obtain (1), expand $`A(B)M(h)`$ over pairs of times. If the $`A`$ time is later, we can replace $`A`$ by $`X`$ by predictability of the earlier cumulative $`M(h)`$, then use (2). If the $`M`$ time is later, compensation gives zero directly. At the same time $`t`$ the additional weight $`A_t(\mathbf1_B)`$ is predictable, so compensation again gives zero. These identities are integrable on the bounded windows by (4) for bounded integrands, with positive and negative terms separated. Finally approximate general $`B,h`$ using (3) and (4). This proves the theorem.
