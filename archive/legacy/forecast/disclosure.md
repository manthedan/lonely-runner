# Independence after partial disclosure of the roots

[Main results and proof index](README.md)

We use the process assumptions of [Predictable](predictable.md) §1. In particular the factorial moment measure of the cluster process at different times is exactly the product of its intensity with itself. The martingales here run in an independent disclosure order. Real time is a spatial coordinate of these martingales.

## 1. Statement

Write $`X`$ for the cluster process, $`\eta=ds\,\tau(dC)`$ for its intensity and $`Y_0`$ for its raw process of roots, with intensity $`\mu=ds\,\sigma_0(dz)`$. Here $`z=(x,a)`$ is one root, and $`\sigma_0`$ is dominated by $`\sigma(dx)\,da`$ as in [Splitting](splitting.md). A compact window below means a bounded interval of real times and one of the finite root windows

```math
V=L_n\times d^{-1}\widehat{\mathbb Z}
```

or the corresponding finite mark window $`U=\{C:C(V)>0\}`$, as appropriate. This terminology only requires the measurable exhaustion in [Splitting](splitting.md).

Give each individual root occurrence an independent uniform disclosure time in $`(0,1)`$, conditionally on $`X`$. Repeated roots get independent times. For $`0<\alpha<1`$ let $`W_\alpha`$ be the raw process of roots disclosed before $`\alpha`$, with the disclosure times forgotten. Let $`\mathcal T`$ denote the completed tail of the cluster process outside compact windows. Precisely, use decreasing sigma fields of the restrictions of $`X`$ to the complements of increasing compact windows exhausting the space, completing before intersecting.

**Theorem.**

1. For almost every $`0<\alpha<1`$, conditional on $`W_\alpha`$, the cluster process $`X`$ has independent restrictions to disjoint Borel sets of real times.
2. The same independence holds conditional on $`\mathcal T`$. At a fixed value of the tail the conditional law consists of a Poisson process on the part of the intensity diffuse in time and independent marked Bernoulli choices at its countably many time atoms. Its conditional intensity determines its law.
3. For every $`\alpha>0`$ the entire tail $`\mathcal T`$ is measurable modulo null sets in $`W_\alpha`$. One may ignore all observations on any prescribed compact root window. Independent disclosure of whole clusters also suffices.

The independence assertions are in the real time coordinate. Different roots at one time are part of a single mark and can have arbitrary mutual dependence there. The tail in this theorem is a spatial tail. In particular a bounded real time interval together with all adelic coordinates need not be a compact window.

## 2. The compensator in disclosure time

Let $`Y(d\beta,ds,dz)`$ record the disclosure time, real time and mark of each root occurrence. Distinct occurrences have distinct disclosure times almost surely, by countability. Retain the past of this marked process in disclosure time, so that immediately before $`\alpha`$ we know the occurrences with $`\beta<\alpha`$ including their disclosure times.

Let

```math
R_\alpha=Y_0-W_\alpha,\qquad
\Lambda_\alpha=\mathbb E[R_\alpha\mid W_\alpha].
```

Conditional random measures can be defined by integrating the actual measures under regular conditional distributions. The spaces are standard Borel. Use a jointly measurable version in $`(\alpha,W_\alpha)`$ by disintegrating with Lebesgue measure on $`(0,1)`$ as well. At a fixed $`\alpha`$, observing the actual disclosure times below $`\alpha`$ adds no information on $`(X,R_\alpha)`$ once $`W_\alpha`$ is given. To see this, first select the retained roots by independent Bernoulli variables and then give the retained occurrences independent uniform times in $`(0,\alpha)`$, the others independent uniform times in $`(\alpha,1)`$. This yields the same experiment.

The predictable compensator in this order is

```math
A(d\alpha,ds,dz)=\frac{d\alpha}{1-\alpha}\,\Lambda_\alpha(ds,dz). \tag{1}
```

In detail, for any nonnegative measurable test $`h(\alpha,s,z,Y^{<\alpha})`$ of the strict disclosure history,

```math
\mathbb E Y(h)
  =\int_0^1\frac{d\alpha}{1-\alpha}
\mathbb E\int h(\alpha,s,z,Y^{<\alpha})\,dR_\alpha(s,z)
  =\mathbb E A(h). \tag{2}
```

For the first identity integrate each designated disclosure time at $`\alpha`$, with all other times drawn independently. The designated root is absent from that history. This is exactly the same experiment as imposing on that root the condition that it is undisclosed at $`\alpha`$, which has probability $`1-\alpha`$. The second equality is the preceding conditional expectation statement. This argument also holds with an extra factor depending on $`X`$ in the **first** identity. It does not presume such a factor in the second.

All strict disclosure-history tests here are predictable, as seen first on counts before the current disclosure time and then by monotone classes. Formula (2) also covers predictable weights obtained from past integrals of $`A`$, since those are functions of that history. The expected mass of $`Y`$ or $`A`$ on all disclosure times over a compact root window is finite, equal to the corresponding $`\mu`$-mass. Both $`(X,Y,A)`$ jointly and the filtration are equivariant in law under real shifts and rational dilations on the spatial coordinates. For $`A`$ this follows by uniqueness of conditional expectations under each fixed map and integration over $`\alpha`$.

Put $`M=Y-A`$. The arguments of [Predictable](predictable.md) §2 with disclosure time in place of real time give

```math
\mathbb E M(z_1)^2\le\mathbb E A(z_1^2),
  \qquad
\mathbb E\exp\big(\lambda M(z_1)-\tfrac12\lambda^2Y(z_1^2)\big)\le1
  \quad(\lambda>0) \tag{3}
```

for bounded predictable tests of compact spatial support, nonnegative in the second assertion. Indeed $`Y`$ has unit jumps in this order and $`A`$ has no time atoms in this order. The stopped product proof and the stopped square identity use exactly (2). The $`L^2`$ assertion here concerns a compensated integral, and does not require a second moment for the number of raw roots at one real time.

The expected mixed measure of $`X`$ and $`Y_0`$ off equal real times is $`\eta\otimes\mu`$, by summing the cluster factorial moment identity over root multiplicities at the second point. On equal real times the expectation of a cluster count times a root count on compact windows is bounded by the corresponding expected raw count, since the cluster is unique at that time. In particular for compact windows $`B`$ of clusters and $`D`$ of roots,

```math
\mathbb E[X(B)(Y_0(D)+A((0,1)\times D))]<\infty. \tag{4}
```

For the $`A`$ term write it as the difference of the $`Y_0`$ term and a compensated integral, and use Cauchy–Schwarz, (3), and the cluster pair assumption.

## 3. A spatial covariance identity for the disclosure martingale

We claim

```math
\mathbb E\big[X(ds,dC)\,
M(d\alpha,dt,dz)\,
\delta_{Y^{<\alpha}}(d\xi)\big]=0
  \quad\text{on }s\ne t. \tag{5}
```

As in [Predictable](predictable.md) this is equality of measures on bounded windows, then by exhaustion. The first coordinate uses a whole cluster. The second uses a single root. We specify the changes in the prime argument carefully because the order of the martingale and the coordinate on which primes act are now different.

### One-sided estimate on either spatial annulus

Take bounded measurable $`0\le f\le1`$ on a cluster window $`U'`$, and $`0\le g(\alpha,z,\xi)\le1`$ vanishing outside a root window $`V`$. Take $`\psi`$ continuous between zero and one, supported in $`a\le|y|\le b`$ with $`0<a<b<\infty`$. We have

```math
\mathbb E\!\sum_{\substack{(s,C)\in X\\0\le s<1}} f(C)
\int\psi(t-s)g(\alpha,z,\theta_tY^{<\alpha})\,dM(\alpha,t,z)\le0. \tag{6}
```

Here and below $`\theta_t`$ acts only on the real spatial coordinates, leaving the disclosure times unchanged.

Use the proof of [Predictable](predictable.md) §4, with the following bounded integral in place of $`G`$. Choose a continuous compactly supported $`0\le\varphi\le1`$ equal to one on the support of $`\psi`$, and use the same cutoff $`\chi_L`$ as there. Put

```math
G=\int \psi(t)g(\alpha,z,\theta_tY^{<\alpha})
\chi_L\left(\int_{\beta<\alpha}\varphi(v)(Y+A)(d\beta,dv,V)\right)
\,dM(\alpha,t,z).
```

The cutoff is predictable in disclosure time. Since $`Y+A`$ has jumps of size at most one in this order, $`|G|\le L+2`$. Shifting the spatial origin by $`h`$ replaces only $`\psi(t),\varphi(v)`$ by $`\psi(t-h),\varphi(v-h)`$. Thus $`G`$ is continuous under shifts on locally finite configurations by dominated convergence.

Retain the prime blocks $`K_j`$, inner blocks $`\mathcal R_j`$, and weights of (7) of [Predictable](predictable.md). Its estimates (8)–(11) apply unchanged at $`U'`$ for the candidate. They also apply at $`V`$ with $`\sigma_0`$ instead of $`\tau`$ and the single root in place of the cluster. Indeed $`\sigma_0(qV)=\sigma_0(V)/q`$ by dilation invariance and the same Haar domination holds for the finite coordinate. With the joint recentered law of $`(X,Y,A)`$ in place of $`\mathcal K`$ there, form the same $`Q_J`$ using $`G`$. The change of variables giving (14) uses only joint stationarity, joint dilation invariance and the candidate marginal $`\tau`$. The shift error still tends to zero after normalization by (13) there, by the just verified continuity. The replacement of a binned mark test by the finitely many masks uses only candidate (11) there. Thus the remaining sums are expectations $`\mathbb E[W Z]`$ with $`W`$ a nonnegative weight bounded by $`X([0,1]\times pU')`$, and

```math
Z=\sum_{r\in\mathcal R_j}\sum_{\substack{k\in K_r\\k\equiv u\bmod m}}
k^{-1}G(D_{k/p}(X,Y,A))=M(z_1)
```

for one of the fixed residue masks. Each pullback is predictable in the common disclosure filtration, and $`0\le z_1\le z_0`$ where

```math
z_0(t,z)=\sum_{r\in\mathcal R_j}\sum_{k\in K_r}
k^{-1}\mathbf1_{\{ap/k\le |t|\le bp/k,\ z\in(p/k)V\}}.
```

For all sufficiently large $`j`$, $`ap/k>1`$ throughout. Thus the support in real time is disjoint from $`[0,1]`$ even on the positive side. Finitely many initial blocks have bounded cost at fixed cutoff. By the mixed pair identity,

```math
\mathbb E[W Y(z_1^2)]\le \frac{\tau(U')}{p} I_p,\qquad
I_p=\int z_0^2\,d\mu.
```

Estimate (15) of [Predictable](predictable.md) still gives $`\sum_{j\le J}\sum_{p\in K_j}(j/p)I_p=o(T_J)`$. The only change in the annular intersection estimate is a factor of at most two for the two signs of time.

The second moment of $`W`$ is $`O_{U'}(1/p)`$. Apply the entropy inequality (6) of [Predictable](predictable.md) to (3) here with $`\lambda=cj`$, where $`c>0`$ is fixed. It gives the same upper bound $`O_{U'}(1/(cp)+cj I_p/p)`$. Summing, dividing by $`L_J`$ there, and sending $`J\to\infty`$ then $`c\to\infty`$ proves (6) here with the cutoff. As in that proof finite mark tests extend to all marks by approximation. Remove the cutoff by (4). This proves (6).

### Eliminating the defect

By (6) for $`g(\alpha,z,\xi)=g_0(z)`$, the measure

```math
\mathbb E[X(ds,dC)(A-Y)((0,1),dt,dz)]
  = ds\,\Delta(dy,dC,dz),\qquad y=t-s\ne0,
```

has nonnegative $`\Delta`$ on both sides. Translation invariance and rectangle tests justify the measure statement as in [Predictable](predictable.md) §5. Dilation by $`q`$ on $`y,C,z`$ scales $`\Delta`$ on images by $`1/q`$.

For a fixed root window $`V`$, a finite candidate window $`U'`$, and bounded $`f\ge0`$ supported on $`U'`$, there is the integrated bound

```math
\int f(C)\mathbf1_V(z)\,d\Delta(y,C,z)
  \le \|f\|_{L^2(\tau)}\sqrt{\sigma_0(V)}
  +\int f(C)\,C(V)\,d\tau(C). \tag{7}
```

In fact on $`[0,T]`$ in both real coordinates, the covariance of the $`f`$-weighted $`X`$ count with minus the compensated $`V`$ count is at most $`T\|f\|_2\sqrt{\sigma_0(V)}`$, by (3) and exact cluster pair intensity. This covariance is the uncentered mixed expectation since the compensated integral has mean zero. The possibly negative equal-real-time term costs at most $`T\int f(C)C(V)\,d\tau(C)`$ by dropping $`A`$ on the diagonal. Off that diagonal the integral is against $`(T-|y|)_+\Delta`$. Divide by $`T`$ and pass to the limit by monotone convergence.

For each $`n`$ the $`C`$ marginal of $`\Delta`$ on $`C\in U'`$, $`C(V)\le n`$, $`z\in V`$, all nonzero delays, thus has an $`L^2(\tau|_{U'})`$ density, by (7). The unrestricted marginal has finite mass and is absolutely continuous by exhaustion. For the rest of this step take $`U'=\{C:C(V)>0\}`$, since simultaneous exhaustion by these two corresponding windows suffices. Suppose some

```math
a\le |y|\le b,\qquad C\in U',\quad C(V)\le n,\quad z\in V
```

has positive $`\Delta`$ mass. Dilate this box by primes $`p`$. The new root still belongs to $`V`$. Omit candidates for which $`(pC)(V)>C(V)`$. Their total original mass weighted by $`1/p`$ through block $`J`$ is $`o(T_J)`$ by (11) of [Predictable](predictable.md) applied to $`U'`$ and absolute continuity of the restricted marginal.

All remaining dilated candidates satisfy $`(pC)(V)\le n`$ and have the selected root for $`U'`$ divisible by $`p`$ in its rescaled finite coordinate. As in [Predictable](predictable.md) §5, the total mass contributed by these dilations would diverge. Their multiplicity on each output triple is bounded by a constant depending on $`b/a`$ times the supremum over dyadic blocks of the selected root divisor count. This supremum is square integrable under $`\tau|_{U'}`$, and the output marginal restricted by $`C(V)\le n`$ has the $`L^2`$ density just proved. This contradiction shows $`\Delta=0`$.

Finally (6) and its application to $`\mathbf1_V-g`$ imply equality for all the tests there. Include the absolute real times by stationarity and use the monotone class theorem on the recovered history, disclosure time and marks. This proves (5). There is no need for a second moment of a full raw count in this argument.

## 4. Posterior means and deletion of one disclosure

By (5), for almost every $`\alpha`$,

```math
\mathbb E[X(dx)R_\alpha(dy)\mid W_\alpha]
  = L_\alpha(dx)\Lambda_\alpha(dy)
  \quad\text{when }\operatorname{time}(x)\ne \operatorname{time}(y),
  \qquad L_\alpha=\mathbb E[X\mid W_\alpha]. \tag{8}
```

Here $`x`$ denotes a whole time-cluster point and $`y`$ denotes a time-root occurrence. To see the identity, test (5) using only the disclosure history without its disclosure times, including arbitrary tests of $`\alpha`$. The $`Y`$ term uses the first identity of (2) with the extra factor $`X(dx)`$. The $`A`$ term uses (1) and ordinary conditioning on $`W_\alpha`$. Both have the same factor $`d\alpha/(1-\alpha)`$. Equation (4) gives local integrability, and countable determining classes in all spatial and configuration variables give a common full-measure set of $`\alpha`$.

Fix such an $`\alpha`$. Write $`W,R`$ for $`W_\alpha,R_\alpha`$ and $`L_W,\Lambda_W`$ for the conditional means, with the subscript now indicating the observed configuration. For every nonnegative measurable test $`\Phi`$ the independent selection of roots gives

```math
\mathbb E\sum_{y\in W}\Phi(W-\delta_y,X,y)
  =\rho\,\mathbb E\sum_{y\in R}\Phi(W,X,y),
  \qquad \rho=\frac\alpha{1-\alpha}. \tag{9}
```

This follows by changing the selection coin of one designated occurrence, conditionally on $`X`$ and all its other coins. It also holds for an ordered tuple of $`m`$ distinct occurrences, deleting them all on the left, and replacing $`\rho`$ by $`\rho^m`$.

Almost surely for every $`y\in W`$ we have

```math
L_W(dx)=L_{W-\delta_y}(dx)
  \quad\text{off the real time of }y. \tag{10}
```

In fact take a nonnegative function $`H(W,x,y)`$ vanishing at equal real times. Condition first on $`W`$, use (9), then (8), to obtain

```math
\begin{aligned}
  \mathbb E\sum_{y\in W}\int H(W-\delta_y,x,y)\,L_W(dx)
  &=\rho\,\mathbb E\iint H(W,x,y)\,X(dx)R(dy)\\
  &=\rho\,\mathbb E\iint H(W,x,y)\,L_W(dx)\Lambda_W(dy)\\
  &=\mathbb E\sum_{y\in W}\int H(W-\delta_y,x,y)\,L_{W-\delta_y}(dx).
\end{aligned}
```

For the last equality use (9) again. The test can recover $`W`$ from $`W-\delta_y`$ and $`y`$. The two kernels therefore agree as claimed, by a countable determining family of bounded-window tests in $`x`$. Integrals on compact windows are finite by the mixed pair bound or by (8).

Moreover (10) holds simultaneously at every configuration obtained by finitely many deletions from $`W`$. Indeed a null set for $`W`$ remains null under the expected sum over one deletion by (9), first restricting the deleted root to a compact window. Iterate and exhaust. Thus deleting any finite tuple leaves $`L_W`$ unchanged off the union of its real times.

## 5. From first moments to the entire conditional law

Let $`D`$ be a compact root window or any measurable subset thereof. Write $`R^{[j]}`$ for the ordered factorial measure counting $`j`$ distinct occurrences, allowing equal real times when the occurrences are distinct. If $`B`$ is a bounded cluster test set whose real times are disjoint from those of $`D`$, then for every nonnegative test $`h`$ on $`D^j`$,

```math
\mathbb E[X(B)R^{[j]}(h)\mid W]
  = L_W(B)\mathbb E[R^{[j]}(h)\mid W]. \tag{11}
```

To prove this multiply by any nonnegative function of $`W`$ and use (9) for $`j`$ occurrences, replacing the hidden tuple by a revealed tuple with all these occurrences deleted in the test. Condition on $`W`$ in that expression to replace $`X(B)`$ by $`L_W(B)`$. By (10) this is the same as $`L`$ evaluated on $`B`$ after the tuple is deleted. Undo (9). This proves (11) with no unconditioned moment assumption on higher multiplicities.

These conditional factorial moments determine the needed distributions. For $`c>0`$ small enough that $`(1-\alpha)e^c<1`$ and any finite $`K`$,

```math
\mathbb E[(1+X(B))e^{cR(D)}\mathbf1_{\{W(D)\le K\}}]<\infty. \tag{12}
```

Indeed given $`X`$ the expectation of the last two factors is uniformly bounded as a function of $`n=Y_0(D)`$, by the binomial formula with at most $`K`$ retained roots. It is bounded by a constant times $`(1+n)^K((1-\alpha)e^c)^n`$. Since $`W(D)`$ is finite almost surely, (12) gives conditional exponential integrability, also with the weight $`X(B)`$. For any finite disjoint subdivision of $`D`$, (11) gives all mixed factorial moments of the count vector. The conditional generating functions weighted by $`X(B)`$ and by $`L_W(B)`$ are analytic in a polydisk of radius larger than one. Their Taylor coefficients at the all-ones vector agree. Thus the functions and their probability coefficients agree.

Exhaustion and the monotone class theorem now give, whenever $`B`$ lies over a real interval $`I`$ and $`F`$ is a bounded test of the restriction of $`X`$ to times outside $`I`$,

```math
\mathbb E[X(B)F\mid W]=L_W(B)\mathbb E[F\mid W]. \tag{13}
```

Indeed outside $`I`$ the observed and hidden roots together determine the full cluster process by measurable grouping of equal times, and $`W`$ is already given. It suffices to use countably many rational intervals and countably generated test families so the identities hold at almost every value of $`W`$ simultaneously.

For every $`j`$, (13) gives the conditional ordered factorial measure of $`X`$ as

```math
L_W^{\otimes j}\mathbf1_{\{\text{all real times distinct}\}}. \tag{14}
```

First take rectangles with the $`j`$ time intervals pairwise disjoint. Apply (13) repeatedly to the product of counts, by monotone approximation for unbounded nonnegative products. Rectangles of this kind generate the distinct-time region, for example by partition into dyadic intervals at the first resolution separating all the times. Simplicity in time excludes the remaining diagonal. This proves (14).

Here is the law specified by (14). For each time $`s`$ of positive mass $`b_s=L_W(\{s\}\times\mathcal C)`$, independently take a point with probability $`b_s`$, with mark distribution $`L_W(\{s\},dC)/b_s`$. There are at most countably many such times by compact exhaustion and each mass is at most one by simplicity under the conditional law. Off these times take an independent Poisson process of intensity given by the remaining part of $`L_W`$. That measure is sigma finite and gives zero to every single-time fiber. The resulting process is simple in time and has exactly (14), by independence and the Poisson factorial measures. These measures determine the law, since on any bounded window $`B`$ the conditional $`j`$-th factorial moment is at most $`L_W(B)^j`$. The generating function of the count and those of finite subdivisions therefore converge absolutely in their factorial expansions at any bounded argument. This proves assertion 1 and the claimed form of the conditional law for almost every disclosure fraction.

## 6. The spatial tail

An independently scattered law of the form in §5 has trivial spatial tail. To verify this, represent it by its independent marked Bernoulli variables, one for each time atom, and independent Poisson restrictions to the successive differences of a compact exhaustion. Each one of these countably many variables contributes finitely many points almost surely. For a tail event choose versions depending only on the exterior of each of the exhausting windows. These versions agree outside one null set. Resampling any finite number of the independent variables changes only finitely many points, hence leaves that event unchanged almost surely, using the exterior version beyond every changed point. It follows that the event is independent of every finite collection of variables, so has probability zero or one.

Apply this argument conditionally for almost every fixed $`W_\alpha`$ of §5. The exterior versions of a given tail event agree almost surely for almost every such conditional law. Therefore every $`\mathcal T`$ event belongs modulo null sets to $`\sigma(W_\alpha)`$ for almost every $`\alpha`$ in the full-measure set already obtained. The assertion for every positive $`\alpha`$ follows by choosing a good smaller rate $`\beta<\alpha`$ and simulating $`W_\beta`$ by independent further thinning of $`W_\alpha`$ at fraction $`\beta/\alpha`$. The additional coins can be averaged out conditional on $`(X,W_\alpha)`$, leaving a function of $`W_\alpha`$ alone. Moreover one may ignore any prescribed compact root window $`D`$. In this simulation the chance that $`W_\beta(D)>0`$ is at most $`\beta\mu(D)`$, so dropping that window before applying the recognizing function costs at most this probability. Let $`\beta`$ tend to zero through good rates and average out the additional coins. This proves measurability in the observations outside $`D`$.

For the remaining assertion we also use disclosure of whole clusters. This follows from the same proof in §§2–5, with $`Y_0=X`$, the second mark equal to a whole cluster, $`\mu=\eta`$ and the second windows equal to cluster windows. The prime overlap estimate for this choice is exactly (10) of [Predictable](predictable.md). The diagonal bound in (7) improves by replacing $`C(V)`$ by $`\mathbf1_V(C)`$. All other arguments, including (9) for individual disclosed points, are unchanged. In particular conditional independence holds at almost every whole-cluster disclosure fraction, and the preceding tail argument proves readability at every positive fraction.

Take decreasing good fractions $`\alpha_j\downarrow0`$ for whole-cluster disclosure with one common set of independent uniforms, one per cluster. Write $`\mathcal H_j`$ for the completed sigma field of the revealed clusters **including** their disclosure times. As in §2, including those times adds no information on $`X`$ once the revealed clusters are known. The intersection $`\mathcal H_\infty`$ equals $`\mathcal T`$ modulo null sets. One inclusion follows from readability. For the other fix a compact cluster window $`B`$. Any event in $`\mathcal H_\infty`$ is given at each $`j`$ by a test of the observations at that stage. Dropping disclosed points in $`B`$ changes it with probability at most $`\alpha_j\eta(B)`$. Thus the event is measurable up to completion in the marked configuration of all clusters outside $`B`$ with their uniforms. Also, for almost every fixed $`X`$ its conditional law is a zero-one event in the independent uniforms. Indeed changing finitely many uniforms changes none of the observations for all sufficiently large $`j`$, almost surely, and the countably many stage versions agree almost surely. Apply the same resampling argument as above. Hence the event is measurable in $`X`$ alone. Taking conditional expectation given $`X`$ of its exterior description, integrating out the independent uniforms, now shows it is measurable in $`X`$ outside $`B`$. Exhaust $`B`$ to get the assertion. We used whole clusters in this step to avoid a finiteness assumption on the total number of roots within one cluster.

For disjoint bounded rational intervals and bounded functions of the respective cluster restrictions, conditional expectation of their product given $`\mathcal H_j`$ is the product of the conditional expectations. Apply reverse martingale convergence to these equalities as $`j\to\infty`$ and use $`\mathcal H_\infty=\mathcal T`$. The argument of (13)–(14) now gives the independent marked Bernoulli and Poisson law conditional on $`\mathcal T`$, proving assertion 2 and finishing the theorem.
