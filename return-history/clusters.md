# Conditional first moments in the presence of simultaneous points

This chapter proves [Theorem 2](README.md#2-two-inputs). The proof uses many real time scales. It applies to clusters with infinitely many roots. It does not require a choice of one representative root compatible with rational dilations.

## Model and claim

Let $`X`$ be a stationary random counting measure of clusters $`(s,C)`$, where $`s\in\mathbb R`$ is the time, and $`C`$ is a nonzero locally finite counting measure of roots $`(\ell,a)`$ in $`L\times\mathbb A_f`$. Repetitions are allowed within a cluster. Assume standard Borel spaces with a countable measurable exhaustion of the label space $`L`$ by sets $`L_n`$ of finite reference mass. In [the application](README.md#3-a-limit-with-all-the-simultaneous-returns) the label $`\ell`$ is the normalized speed $`x`$. We only need clusters to have finite counts on $`L_n\times d^{-1}\widehat{\mathbb Z}`$ for all $`n,d`$. Write $`Y`$ for the counting measure of all individual roots with their times. Assume the following.

1. The law is invariant under $`\theta_h`$, shifting times $`s\mapsto s-h`$, and under $`D_q`$, where $`s\mapsto qs`$ and $`a\mapsto qa`$ simultaneously for each $`q\in\mathbb Q_{>0}`$. Write $`qC`$ for the transformed mark.
2. The root intensity is bounded by $`\mu_0=ds\,\sigma(d\ell)\,da`$. The expected measure of ordered pairs of roots at **different times** is bounded by $`\mu_0^{\otimes2}`$. There is no bound on same-time pairs.
3. There is at most one cluster at a given time. Write $`X=P+S`$ for two disjoint equivariant subprocesses. Conditionally on the real-shift invariant field $`\mathcal I`$, $`P`$ is a Poisson process of clusters, with intensity $`ds\,\nu_{\mathcal I}(dC)`$.

One can work on the canonical system of the marked processes. In particular, the conditional intensity inherits the equivariance under dilations, since dilations preserve the field $`\mathcal I`$. Compensated observables of $`P`$ can be centered using a version of $`\nu_{\mathcal I}`$ that is constant along real shifts, including at random times. For instance, for a countable family of bounded windows generating the mark space, define the conditional intensities by limits of empirical counts in $`[-T,T]`$ divided by $`2T`$. Under the conditional Poisson law, these limits hold almost surely simultaneously for the family by the strong law, and shifting each interval by any fixed finite amount preserves the limit by sandwiching. One may also impose all countably many rational dilations simultaneously.

**Claim.** For each measurable nonnegative cluster statistic $`f(s,C)`$,

```math
\mathbb E[S(f)\mid P,\mathcal I]=\mathbb E[S(f)\mid\mathcal I].
\tag{1}
```

The conclusion is equality of conditional first moments. It does not assert independence.

## Preliminary bounds

For a time interval times a mark set $`B`$ of finite reference measure,

```math
\|\mathbb E[Y(B)\mid\mathcal I]\|_2\le\mu_0(B).
\tag{2}
```

Indeed average $`Y(B)`$ over $`n`$ disjoint translates, truncating each count at a fixed $`M`$. The second moment of the average is at most $`M^2/n+\mu_0(B)^2`$ by the bound for different times. The conditional expectation of the average is independent of $`n`$ by invariance. Let $`n`$ tend to infinity and then $`M`$ tend to infinity using monotone convergence. No equality of first moments is required.

For fixed $`n,d`$, put $`U=\{C:C(L_n\times d^{-1}\widehat{\mathbb Z})\ge1\}`$. The unconditional cluster intensity has the form $`ds\,\tau(dC)`$, where $`\tau(qA)=q^{-1}\tau(A)`$. In particular $`\tau(U)<\infty`$ and $`pU\subset U`$ for integer $`p`$. The number of $`X`$ points with marks in $`U`$ in any fixed bounded interval has finite second moment by the distinct-time bound. The intensity of $`P`$ averaged over $`\mathcal I`$ is dominated by $`ds\,\tau`$.

## Prime overlap bound

Let $`K_r`$ be the primes in $`[2^r,2^{r+1})`$, $`r\ge1`$, and $`H_r=\sum_{k\in K_r}1/k`$. We use $`H_r\ll1/r`$ and $`\sum_{r\le J} H_r=\log J+O(1)`$. The first estimate follows by bounding the product of primes in a dyadic interval by the corresponding middle binomial coefficient, with a harmless endpoint adjustment. For the second use the elementary Mertens estimate. Indeed

```math
\sum_{p\le X}\frac{\log p}{p}\ll\log X
```

by summing the first estimate over dyadic blocks. The finite Euler product at exponent one dominates the harmonic sum to $`X`$, giving the lower bound after taking logarithms. For the upper bound replace $`1/p`$ by $`1/p^{1+1/\log X}`$ at total cost $`O(1)`$ by the display. The new sum is at most $`\log\zeta(1+1/\log X)\le\log(1+\log X)`$.

Select any measurable root of each $`C\in U`$ in the defining root window, with finite coordinate $`a(C)`$. Under $`\tau|_U`$ the law of $`d a(C)`$ is dominated by $`d\sigma(L_n)`$ times Haar probability on $`\widehat{\mathbb Z}`$, since a selected root counts at most all roots. Put

```math
A_r(C)=\sum_{k\in K_r}\mathbf1_{kU}(C),\qquad
B_r(C)=\sum_{k\in K_r}\mathbf1_{k\mid d a(C)}
  \quad(C\in U).
```

Then $`A_r\ge B_r`$ and $`\int_U A_r\,d\tau=H_r\tau(U)`$. By independent divisibility of Haar integers,
$`\sum_{r\le J}B_r/\sum_{r\le J}H_r\to1`$ in $`L^2(\tau|_U)`$. Also $`\int B_r(B_r-1)\,d\tau\ll H_r^2`$. These facts imply

```math
\sum_{r\le J} E_r=o(\log J),\qquad
E_r=\int_U A_r\mathbf1_{\{A_r\ge2\}}\,d\tau,
\tag{3}
```

using $`A\mathbf1_{\{A\ge2\}}\le2(A-B)+B(B-1)`$ for integers $`0\le B\le A`$.

For $`k,l\in K_r`$,

```math
\tau(U\cap(k/l)U)=l\,\tau(lU\cap kU).
```

Thus for $`m_r=|K_r|\ll2^r/r`$,

```math
\sum_{\substack{k,l\in K_r\\k\ne l}}
  \frac{\tau(U\cap(k/l)U)}{kl}
  \le 2^{-r}\int_U A_r(A_r-1)\,d\tau
  \ll E_r/r.
\tag{4}
```

## Concentration using disjoint real annuli

Let $`g(P)`$ be bounded by one and depend on finitely many counts with mark windows in $`U`$, and time intervals contained in $`a\le |s|\le b`$ for fixed $`0<a<b<\infty`$. Set $`G=g(P)-\mathbb E[g(P)\mid\mathcal I]`$. For a denominator prime $`p\in K_j`$, use numerator blocks
$`\mathcal R_j=\{\lceil j/2\rceil,\ldots,j-1\}`$.
For each fixed deterministic mask $`0\le w_k\le1`$ define

```math
Z_{p,r,h}=r\sum_{k\in K_r}\frac{w_k}{k}G(D_{k/p}\theta_h\omega),
  \qquad
V_p(h)=\frac1j\sum_{r\in\mathcal R_j}
\mathbb E[|Z_{p,r,h}|^2\mid\mathcal I].
```

The $`Z`$'s are uniformly bounded and conditionally centered. At a fixed $`h`$, each uses only points with times in

```math
a p/2^{r+1}\le|s-h|\le b p/2^r.
```

Consequently, for $`r`$ in any one residue class modulo a fixed sufficiently large integer $`D`$, they are conditionally independent given $`\mathcal I`$.

For two numerator primes $`k,l`$ in a block the overlap of the underlying Poisson supports has **unconditional** mean at most $`2b\,\tau(U\cap(k/l)U)`$, by applying $`D_{k/p}\theta_h`$ and using the intensity domination. For bounded functions of Poisson restrictions, the absolute conditional covariance is bounded by a constant times the conditional mean number of shared points. Indeed one can replace the restriction to the intersection for the second function by an independent copy, with probability of change at most twice that mean. Applying (4) and bounding diagonal terms directly gives

```math
\mathbb E|Z_{p,r,h}|^2\ll r 2^{-r}+rE_r,\qquad
\sum_{j\le J}\sum_{p\in K_j}p^{-1}\mathbb E V_p(h)=o(\log J).
\tag{5}
```

For the second bound use $`H_j\ll1/j`$, sum first over $`r<j\le2r`$, and apply (3).

Fix $`\delta>0`$ and any $`A>0`$. There exists $`\eta>0`$ such that on $`\{V_p(h)\le\eta\}`$,

```math
\mathbb P\left(\left|\sum_{r\in\mathcal R_j}
  Z_{p,r,h}/r\right|>\delta\ \middle|\ \mathcal I\right)
  \le p^{-A}
\tag{6}
```

for all sufficiently large $`j`$. Indeed a deviation requires at least $`c_\delta j`$ blocks with $`|Z|>c_\delta`$ by boundedness and $`r\ge j/2`$. At most $`\sqrt\eta j`$ blocks have conditional second moment above $`\sqrt\eta`$. In one residue class modulo $`D`$ there must remain at least $`c_\delta j/(2D)`$ deviating blocks. Conditional independence, Chebyshev and a union bound over subsets give $`D2^j(\sqrt\eta/c_\delta^2)^{c_\delta j/(2D)}`$. This suffices by taking $`\eta`$ small.

We need (6) simultaneously for $`0\le h\le1`$, outside exceptional invariant events $`F_{p,J}`$ satisfying

```math
\sum_{j\le J}\sum_{p\in K_j}\frac{\mathbb P(F_{p,J})}{p}=o(\log J).
\tag{7}
```

Here is the precise limiting convention and proof. At a fixed finite grid, exclude the invariant events where any tested $`V_p`$ exceeds $`\eta`$. Their weighted sum is $`o(\log J)`$ by (5). To pass from a grid point $`h_0`$ to $`|h-h_0|\le u`$, the endpoint motion in the transformed process is at most $`u`$ because $`k/p\le1`$. The difference of the two $`g`$'s is at most twice the indicator that there is a point within $`u`$ of an endpoint in the corresponding mark window at $`h_0`$. Apply (5) and (6) also to this centered indicator, with $`u<a/2`$. Its conditional mean in the transformed process is independent of the grid point since $`\nu_{\mathcal I}`$ is time stationary. The unconditional expectation of the sum of these means with weights $`w_k/k`$ over all tested blocks is $`O(u)`$, uniformly in $`p`$. Excluding invariant events where the sum exceeds a small fixed multiple of $`\delta`$ therefore costs $`O_\delta(u)`$ in the normalized left side of (7), with no grid-size factor. This proves the uniform estimate with arbitrarily small limsup in (7) by first fixing the grid and then taking $`u\downarrow0`$. Equivalently one may pick the grid tending to zero sufficiently slowly by a diagonal argument. Use (6) with a larger initial $`A`$ to absorb any fixed grid size. The same estimate holds for any fixed finite list of masks by taking their union.

## Changing the prime on a marked root

We use the preceding estimates to show that for every nonnegative bounded mark function $`f(C)`$ supported on a root window $`U'`$ of the same type as $`U`$,

```math
\mathbb E\sum_{\substack{(s,C)\in S\\0\le s\le1}}
f(C)G(\theta_s\omega)=0.
\tag{8}
```

The two windows $`U,U'`$ may differ. Define $`U'`$ by roots in $`L_{n'}\times d'^{-1}\widehat{\mathbb Z}`$. Call these roots eligible and write $`M(C)`$ for their number, $`b_i=d'a_i`$ for their rescaled finite coordinates. For a prime $`p`$, $`M(C/p)`$ is exactly the number of eligible roots whose $`b_i`$ is divisible by $`p`$. Put $`T_J=\sum_{r\le J}H_r`$, and in the next two displays sum over primes in blocks $`r\le J`$. We have

```math
T_J^{-1}\sum_p\mathbf1_{pU'}\longrightarrow\mathbf1_{U'}
  \quad\text{in }L^1(\tau),
  \qquad
\sum_p\tau\{C\in pU': M(C/p)<M(C)\}=o(T_J).
\tag{9}
```

For the first convergence use (3) and the selected-root normal order argument with $`U'`$. For the second, select the first $`n`$ eligible roots measurably on $`M(C)\le n`$. For each of these roots on the subset where it exists, the normalized count of its prime divisors converges in $`L^1`$ to one, by the same domination by Haar measure. Each such divisor forces $`C\in pU'`$. Subtracting these counts from the first expression and taking a union bound proves the second assertion on $`M\le n`$. On $`M>n`$ use the first convergence and then $`n\to\infty`$. By changing variables $`C=pC_0`$, (9) also gives

```math
\sum_p p^{-1}\tau\{C_0\in U':M(pC_0)>M(C_0)\}=o(T_J).
\tag{10}
```

More generally the first convergence in (9) holds with any bounded nonnegative deterministic weights $`c_{p,J}`$ on the summands and normalization $`\sum_p c_{p,J}/p\asymp T_J`$. Indeed the total discrepancy between cluster and selected-root divisibility is nonnegative and has integral $`o(T_J)`$. Weighted divisor counts of the selected root converge by independence under the dominating Haar law.

First test (8) with $`0\le f\le1`$ supported on $`U'`$ and depending only on the eligible root labels and the residues of their $`b_i`$ modulo a fixed integer $`m`$. Form

```math
Q_J=\sum_{j\le J}\sum_{p\in K_j}
\mathbb E\!\sum_{\substack{(s,C)\in S\\0\le s\le1,\ C\in pU'}}
\sum_{r\in\mathcal R_j}\sum_{k\in K_r}
  \frac{1}{k}\,f((k/p)C)\,G(D_{k/p}\theta_s\omega).
\tag{11}
```

We will evaluate the same expression in two ways.

First, outside an error $`o(T_J)`$ in (11), one may assume the eligible roots of $`C,C/p,(k/p)C`$ are precisely the same roots under the respective dilations. For the step $`C\to C/p`$ use (9) and $`\sum_{r\in\mathcal R_j}H_r=O(1)`$. For the step $`C/p\to(k/p)C`$ use the substitution $`C=pC_0`$ in the upper bound by $`\tau`$, then (10) and $`\sum_{r<j\le2r}H_j=O(1)`$. In both steps the sets of eligible roots are nested, so equality of counts suffices. The finitely many initial blocks with $`p\mid m`$ cost $`O_m(1)`$. On the remaining terms, $`f((k/p)C)`$ is recovered from $`C`$ simply by multiplying the residues by $`kp^{-1}\bmod m`$. In particular, for fixed $`p,C`$, this expression is a bounded function of $`k\bmod m`$ only. Define this proxy also on the exceptional terms, using the original eligible roots, so the total error remains $`o(T_J)`$.

Apply (6)–(7) uniformly in $`s\in[0,1]`$ for the $`m`$ masks $`w_k=\mathbf1_{k\equiv u\bmod m}`$. On the good event, the proxy-weighted inner sum in (11) has absolute value at most $`m\delta`$, even though the coefficients of those masks can depend on the cluster. Its trivial bound is $`O(1)`$. The count $`N_p=X([0,1]\times pU')`$ has expectation $`O(1/p)`$ and

```math
\|\mathbb E[N_p\mid\mathcal I]\|_2\ll1/p,\qquad \|N_p\|_2=O(1),
```

by (2) for roots in $`L_{n'}\times p(d')^{-1}\widehat{\mathbb Z}`$ and by the bound for $`U'`$. The exceptional invariant events in (7) therefore cost at most a constant times
$`\sum_{j\le J}\sum_{p\in K_j}p^{-1}\sqrt{\mathbb P(F_{p,J})}=o(T_J)`$
by Cauchy–Schwarz. The remaining exceptional probability $`p^{-A}`$ costs $`O(\sum_p p^{-A/2})=O(1)`$ for $`A>2`$. This proves

```math
Q_J=o(T_J)
```

by first fixing $`\delta`$ and then sending it to zero.

For the second evaluation, use the exact expression (11). The transformation $`D_{k/p}`$ sends $`s`$ to $`s'=ks/p`$, and $`C\in pU'`$ to $`C'\in kU'`$. It conjugates $`\theta_s`$ to $`\theta_{s'}`$. The joint law is invariant and the expected sum with $`G`$ recentered at a point is stationary in time. Thus changing the time interval back to $`[0,1]`$ gives the factor $`k/p`$. Consequently

```math
Q_J=\mathbb E\!\sum_{\substack{(s,C)\in S\\0\le s\le1}}
f(C)G(\theta_s\omega)
\sum_{r\le J}\sum_{k\in K_r}c_{r,J}\mathbf1_{kU'}(C),
  \qquad
c_{r,J}=\sum_{r<j\le\min(2r,J)}H_j.
```

These weights are bounded and $`L_J=\sum_{r\le J}H_r c_{r,J}\asymp T_J`$. For the lower bound, group the indices $`r\le J`$ by $`2^i\le r<2^{i+1}`$. Each ordered pair $`r<j`$ in a group is admissible, so $`2L_J`$ is at least the sum of the squares of the group masses minus $`\sum_r H_r^2=O(1)`$. Cauchy–Schwarz gives the desired bound because there are $`O(\log J)`$ groups and $`T_J\asymp\log J`$. The weighted version of (9) shows that the last sum in the display, divided by $`L_J`$, converges to $`\mathbf1_{U'}`$ in $`L^1(\tau)`$. This proves (8).

## Removing restrictions on the tests

Formula (8) remains valid with an additional bounded multiplier $`Z`$ measurable on $`\mathcal I`$ in the integrand. Indeed replace $`G`$ throughout by $`ZG`$. In each transformed term this only inserts a bounded $`\mathcal I`$-measurable coefficient, constant in the recentering parameter $`s`$. Conditional independence and the variance and endpoint estimates remain valid. For completeness one can use a simultaneous invariant version of $`Z`$. Approximate it in $`L^2`$ by uniformly bounded functions $`Z_n`$ of a bounded time window. Average $`Z_n(\theta_u\omega)`$ over $`[-T_n,T_n]`$ choosing $`T_n\to\infty`$ so the averages converge almost surely to $`Z`$, using the mean ergodic theorem and a diagonal subsequence. Any shift by $`s`$ changes such an average by at most $`O(|s|/T_n)`$. Its limit therefore agrees simultaneously at all finite shifts and one can use these versions also after all countably many rational dilations.

By enlarging the root window $`U'`$ and increasing the modulus $`m`$ by divisibility, the eligible label and residue tests generate the entire cluster mark sigma field. To see the extension for functions supported in a fixed $`U'_0`$, take the larger windows along a nested exhaustion containing the initial window. Membership in $`U'_0`$ is determined by its label condition and a finite congruence on the larger window. Approximation on this finite $`\tau`$-measure set or the monotone class theorem extends (8) to all bounded functions supported there.

For $`g(P)`$ we can drop the restriction that its time intervals avoid zero. Delete the interval $`[-\epsilon,\epsilon]`$ from the tested intervals and let $`\epsilon\downarrow0`$. At any $`S`$ point, the recentered $`P`$ has no point at zero by disjointness and time simplicity. The number of points in any bounded time interval with the tested marks is locally finite. The conditional expectations converge as well, by the conditional Poisson law with time intensity $`ds`$. Dominated convergence in (8) is justified by the integrable number of tested $`S`$ points. In particular (8) now applies to every fixed real translate of $`g`$.

Finally the measure of pairs consisting of an $`S`$ time and the system recentered there, restricted to the tested mark set, is Lebesgue measure in time times the recentered measure from the unit interval in (8). This is simply translation invariance of the expected sum, checked first on rectangles. To undo recentering over an interval $`I`$, integrate (8) with $`g`$ replaced by $`g\circ\theta_{-u}`$ over $`u\in I`$. Its conditional mean is unchanged by real stationarity of the conditional Poisson law. We obtain

```math
\mathbb E\!\left[ Z \sum_{(s,C)\in S,\ s\in I} f(C)
  \big(g(P)-\mathbb E[g(P)\mid\mathcal I]\big)\right]=0.
```

Monotone class and exhaustion in both variables give (1).

## Constructing the conditional Poisson component on cluster space

Here we assume only hypotheses 1 and 2 and time simplicity from hypothesis 3 for the uncolored process $`X`$. We work on its canonical space and construct the split in hypothesis 3.

Consider the Campbell measure of the cluster mark and its strict past. The measure

```math
K(H)=\mathbb E\sum_{\substack{(s,C)\in X\\s\in[0,1)}}
H(C,(\theta_s X)^-)
```

has mark marginal $`\tau`$, with $`X^-`$ the strict past. Decompose it into $`F R+K_{\mathrm{sing}}`$ relative to $`R=\tau\otimes{\mathrm{Law}}(X^-)`$. Under the maps $`(C,\omega^-)\mapsto(qC,D_q\omega^-)`$, both $`K`$ and $`R`$ scale on images by $`1/q`$. Make a null support $`N`$ of the singular part invariant by taking its countable union of dilates, and assign to $`S`$ precisely the points whose marks and recentered past lie in $`N`$. The remaining points define $`P`$. The construction commutes with shifts and rational dilations. The resulting set of candidate $`S`$ points given the strict past has $`ds\,d\tau`$-measure zero almost surely, by Fubini. We have

```math
F(qC,(D_q X)^-)=F(C,X^-)
```

almost everywhere and the predictable integration identity

```math
\mathbb E\sum_{(s,C)\in P} H(s,C,(\theta_s X)^-)
  =
  \int\mathbb E[H(s,C,(\theta_s X)^-)F(C,(\theta_s X)^-)]\,ds\,d\tau(C)
\tag{12}
```

for nonnegative measurable tests.

For each bounded truncation $`G_C(X)=\min(F(C,X^-),M)`$ let
$`J(C,h)=\|G_C-G_C\circ\theta_h\|_2`$.
Dilation equivariance gives $`J(pC,h)=J(C,h/p)`$. For every root window $`U`$,

```math
\int_{pU} J(C,h)\,d\tau(C)=p^{-1}\int_U J(C,h/p)\,d\tau(C).
```

Sum over primes up to the end of block $`J_0`$ and divide by $`T_{J_0}`$. By (9) the left side tends to $`\int_U J(C,h)\,d\tau(C)`$. The right side tends to zero by strong continuity of real shifts and bounded convergence. Strong continuity follows by approximation with bounded functions of counts on finite measure time rectangles. For each such rectangle the expected count in its symmetric difference with a small translate tends to zero. Use a countable exhaustion of $`U`$, integral truncation levels and rational shifts, then continuity, to obtain $`F(C,X^-)=F_{\mathcal I}(C)`$ almost everywhere, measurable relative to $`\mathcal I`$ in the sample coordinate.

One can condition (12) on $`\mathcal I`$ by the simultaneous invariant version argument above, taking the time averages instead over $`[-T_n,0]`$ and omitting the rightmost length equal to the width of the approximant's window, of size $`o(T_n)`$. The resulting version uses only the strict past. Consequently the conditional expected intensity of $`P`$ equals $`ds\,\nu_{\mathcal I}(dC)`$ with $`\nu_{\mathcal I}=F_{\mathcal I}\tau`$, finite almost surely on the exhausting mark sets. For $`0\le g\le1`$ equal to one off bounded times and a finite $`\tau`$-measure mark set, the product of $`g`$ over $`P`$ points up to time $`t`$ changes at each point by its strict-past value times $`g-1`$. It is legitimate to use the strict-past value in (12) since all earlier $`P`$ points are determined from earlier $`X`$ points. Applying (12) conditionally gives for its conditional expectation $`u`$

```math
u(t)=1+\int_{t_0}^t u(v)\int(g(v,C)-1)\,\nu_{\mathcal I}(dC)\,dv
```

on any time interval starting before the support of $`g-1`$. Solving this scalar equation gives the conditional Poisson generating functional. This proves hypothesis 3 and hence (1) for this decomposition. Its singular set is the set called $`\mathcal N`$ in Theorem 2. No finite-cluster assumption was made.

## Lower bounds for the singular component

For this subsection assume in addition that the cluster process has factorial measure
$`\rho_{2,X}\le\eta^{\otimes2}`$ where $`\eta=ds\,\tau`$ is its actual first moment measure. Consider a window

```math
B=\{(s,C): |s|\le R(C)\},\qquad
B_h=\{(s,C): |s-h|\le R(C)\},\qquad \eta(B)\le2.
```

Here $`R`$ is nonnegative measurable, and marks with $`R=0`$ can be omitted. Only finite positive values contribute up to a null set. This includes the union of all intervals centered at each cluster time, using the largest radius or the supremum. Boundaries have mean zero. An interval fiber translated by a mark-dependent fixed offset gives the same result.

The variance bound $`{\mathrm{Var}}(X(A))\le\eta(A)`$ shows that $`\mathbb E[X(A)\mid\mathcal I]=\eta(A)`$ by averaging disjoint translates of finite measure rectangles. Therefore, writing $`\lambda_{\mathcal I}=\eta-ds\,\nu_{\mathcal I}`$, the conditional intensity of $`S`$ given $`P,\mathcal I`$ is $`\lambda_{\mathcal I}`$ by (1). Subtracting the two cross terms and the conditional Poisson factorial term gives

```math
\rho_{2,S}\le\mathbb E[\lambda_{\mathcal I}^{\otimes2}].
\tag{13}
```

This is an unconditional bound.

Let $`E_0\in\mathcal I`$ have probability $`b_0>0`$ and suppose $`X(B)\ge1`$ almost surely on $`E_0`$. For each fixed $`h`$, the same holds for $`B_h`$. On $`E_0`$ we have $`\lambda_{\mathcal I}(B)\ge1`$ by conditioning on $`P(B)=0`$, whence $`(ds\,\nu_{\mathcal I})(B)\le1`$ in the notation for the product intensity. Thus the conditional probability of $`P(B\cup B_h)=0`$ is at least $`e^{-2}`$ there. Put
$`\delta=\mathbb E[\lambda_{\mathcal I}(B)\mid E_0]-1`$.
For $`A\subseteq B\setminus B_h`$, $`D=B_h\setminus B`$, we get

```math
\mathbb E[\lambda_{\mathcal I}(A)\mid E_0]
  \le\delta+\frac{e^2}{b_0}\mathbb E[\lambda_{\mathcal I}(A)\lambda_{\mathcal I}(D)].
\tag{14}
```

Indeed on the event that $`P`$ avoids both windows and $`E_0`$ holds, we have
$`S(A)\le S(B)-1+S(A)S(D)`$.
If $`S(D)=0`$, a common point must cover $`B_h`$, proving the inequality. Otherwise the product suffices. Condition on $`\mathcal I`$ and avoidance, use (1), then use the uniform probability lower bound before averaging and applying (13).

For any fixed profile there is a strict gap $`\delta>0`$. Choose $`0<u<v<\infty`$ so the part of $`B`$ with $`u\le R\le v`$ carries conditional $`S`$ mean given $`E_0`$ at least $`1/2`$. This is possible by exhaustion, as that mean is at least one. For $`0<h<2u`$ choose $`A`$ restricted to these marks in the left difference. Then

```math
\mathbb E[\lambda_{\mathcal I}(A)\mid E_0]\ge h/(4v),\quad
\eta(A)\le h/u,\quad
\eta(D)=\int\min(h,2R)\,d\tau\longrightarrow0.
```

These inequalities follow from the interval fibers and $`\eta(B)\le2`$. Equation (14) implies $`\delta\ge h/(8v)`$ whenever $`h`$ is small enough that $`\eta(D)\le b_0u/(8ve^2)`$. This bound is profile dependent.

For $`b_0=1`$ the gap is absolute. Put $`d_h=\lambda_{\mathcal I}(B\setminus B_h)`$, $`M_h=\eta(B\setminus B_h)`$. In this case (14) gives

```math
\mathbb E d_h\le\delta+e^2\mathbb E d_h^2.
```

Since $`0\le d_{h'}-d_h\le M_{h'}-M_h`$ for $`h'\ge h`$, subdivide $`h`$ from zero to infinity into $`J=\lceil4e^2\rceil`$ steps with increments of $`M_h`$ at most $`1/(2e^2)`$, using continuity and limits. At consecutive steps $`d_j^2\le d_j/(2e^2)+2d_{j-1}`$, so $`\mathbb E d_j\le2\delta+4e^2\mathbb E d_{j-1}`$. The final expectation is at least one, proving

```math
\delta\ge\left(2\sum_{j=0}^{J-1}(4e^2)^j\right)^{-1}.
```

## Uniform gap on invariant events of probability bounded below

The profile dependence in the direct estimate above can be removed. For every $`b_*>0`$ there exists $`c(b_*)>0`$ such that

```math
\mathbb E[\lambda_{\mathcal I}(B)\mid E_0]\ge1+c(b_*)
  \qquad\text{whenever}\qquad \mathbb P(E_0)\ge b_*.
\tag{15}
```

Only the hypotheses of the preceding subsection are needed. In particular we do not assume a conditional version of (13).

**Two useful estimates.** Write $`\mathbb E_0`$ for expectation conditional on $`E_0`$. For any $`A\subseteq B\setminus B_h`$ and any partition $`B_h\setminus B=D_1\cup D_2`$, we have

```math
\mathbb E_0\lambda_{\mathcal I}(A)
  \le \delta+\mathbb E_0\lambda_{\mathcal I}(D_2)
  + e^2\mathbb E_0[S(A)S(D_1)].
\tag{16}
```

Indeed in the two-window argument use
$`S(A)\le S(B)-1+S(A)S(D_1)+S(D_2)`$.
If there is no common point, either $`D_1`$ or $`D_2`$ must contain a point. This proves the pointwise inequality under avoidance. For the last term in (16) we keep the event $`E_0`$ and bound only the avoidance denominator by $`e^2`$. For the second term, (1) removes the avoidance condition exactly.

Secondly, for any nonnegative bounded measurable $`w`$ with $`\eta`$-integrable support,

```math
\mathbb E\big(S(w)-\lambda_{\mathcal I}(w)\big)^2
  \le \eta(w^2).
\tag{17}
```

Expand using (13), the conditional mean on $`\mathcal I`$ and the diagonal contribution to the second moment. The estimate extends to integrable square integrable $`w`$ by truncation.

**Proof of (15).** Suppose there were a sequence of such models with $`\mathbb P(E_0)\ge b_*`$ and $`\delta\to0`$. All objects may vary along the sequence. Put

```math
M(h)=\eta(B\setminus B_h),\qquad
D(h)=\mathbb E_0\lambda_{\mathcal I}(B\setminus B_h).
```

If $`m(dC)=2R(C)\tau(dC)`$, then $`M(h)`$ is the integral of $`\min(1,h/(2R))`$ against $`m`$. The same holds for $`D(h)`$ with $`m`$ replaced by the conditional mean $`S`$ mark mass in $`B`$, which is dominated by $`m`$.

Fix $`\epsilon>0`$ with $`2e^2\epsilon<1`$. Choose a fixed integer $`J`$ so large that $`2/J\le\epsilon`$. In each model choose finite $`h_0=0<h_1<\cdots<h_{J-1}`$ satisfying $`M(h_j)=j\eta(B)/J`$, using continuity. We claim $`D(h_j)\to0`$ for every $`j`$. This is impossible for $`j=J-1`$, since
$`D(h_{J-1})\ge1+\delta-\epsilon`$.

For the induction step write $`t=h_{j-1}`$, $`H=h_j`$, so $`D(t)\to0`$ and $`M(H)-M(t)\le\epsilon`$. It suffices to show that every subsequence has a further subsequence with $`D(H)\to0`$. If $`H/t`$ is bounded along a further subsequence, use $`D(H)\le(H/t)D(t)`$. Otherwise we may take $`t/H\to0`$, including $`t=0`$.

Pass to a weak limit $`\gamma`$ of the measures $`m`$ on the compactified variable $`r=R/H\in[0,\infty]`$. Write $`n`$ for the sequence index. Choose $`a_n\downarrow0`$ slowly enough that $`a_n H\ge t`$ and

```math
m\{r\le a_n\}\longrightarrow\gamma(\{0\}).
```

Indeed choose continuity points of $`\gamma`$ decreasing to zero and use a diagonal sequence. The restriction of the scaled measures to $`r>a_n`$ therefore converges weakly to $`\gamma-\gamma(\{0\})\delta_0`$, which has no atom at zero.

Split the marks into $`O=\{R\le t\}`$, $`F=\{t<R\le a_n H\}`$, $`L=\{R>a_nH\}`$. Subscripts on windows will indicate restriction to marks. We have

```math
\mathbb E_0\lambda_{\mathcal I}(B_O)\le2D(t)=o(1),\qquad
\eta(B_F)\le2\epsilon
\tag{18}
```

for large $`n`$. The first bound holds since the normalized difference at $`t`$ is at least $`1/2`$ on $`O`$. On $`F`$ the normalized difference increases by at least $`1/2`$ between $`t`$ and $`H`$.

Put $`g=\sqrt{a_n}\,H`$. Uniformly for $`g\le h\le2g`$, the conditional mean of the right difference on $`O\cup L`$ is $`o(1)`$. On $`O`$ use (18). On $`L`$ use domination by $`m`$ and integrate $`\min(1,\sqrt{a_n}/r)`$. This integral tends to zero by weak convergence on $`L`$ to a measure without mass at zero, splitting at a fixed small continuity point and sending that point to zero. Meanwhile the two $`F`$ windows are disjoint since $`g>2a_nH`$ for large $`n`$. Use (16) with $`A=B_F`$ and $`D_1=(B_h)_F`$, then average $`h`$ over $`[g,2g]`$. Writing $`u=\lambda_{\mathcal I}(B_F)`$ and

```math
w(s,C)=g^{-1}\int_g^{2g}\mathbf1_{(B_h)_F}(s,C)\,dh,
```

gives

```math
\mathbb E_0 u\le\delta+o(1)+e^2\mathbb E_0[S(B_F)S(w)].
```

By interval geometry $`0\le w\le2a_nH/g`$, $`\eta(w)=\eta(B_F)`$, and $`\lambda_{\mathcal I}(w)=u`$. Thus $`S(w)-u\to0`$ in $`L^2`$ by (17). The second moments of $`S(B_F)`$ are bounded by (13). Since $`\mathbb P(E_0)\ge b_*`$, Cauchy–Schwarz and conditional expectation give

```math
\mathbb E_0[S(B_F)S(w)]=\mathbb E_0 u^2+o(1)
  \le 2\epsilon\mathbb E_0 u+o(1).
```

This forces $`\mathbb E_0 u\to0`$ by the choice of $`\epsilon`$. In particular the whole part $`O\cup F`$ now has negligible conditional $`S`$ mass.

Fix any $`0<u_0<v_0<\infty`$ and let $`K=\{u_0\le R/H\le v_0\}`$, contained in $`L`$ for large $`n`$. Set $`h=zH`$ for fixed $`0<z<2u_0`$. Apply (16) with $`A=(B\setminus B_h)_K`$, $`D_1=(B_h\setminus B)_L`$. The $`D_2`$ term is $`o(1)`$ by the preceding argument. We have $`\eta(A)\le z/u_0`$ and
$`\mathbb E_0\lambda_{\mathcal I}(A)\ge(z/(2v_0))\mathbb E_0\lambda_{\mathcal I}(B_K)`$.
By (13) the last expectation of a product in (16) is at most $`b_*^{-1}\eta(A)\eta(D_1)`$. Taking limits gives

```math
\frac{1}{2v_0}\limsup_n\mathbb E_0\lambda_{\mathcal I}(B_K)
  \le \frac{e^2}{b_*u_0}
\int_{(0,\infty]}\min(1,z/(2r))\,d\gamma(r).
```

The right side tends to zero as $`z\downarrow0`$. Thus every compact positive range of $`R/H`$ has negligible conditional $`S`$ mass. This proves $`D(H)\to0`$. Indeed $`O\cup F`$ has already been handled, the small positive tail in $`L`$ is uniformly negligible in the iterated limit by the absence of a limiting atom at zero, and the tail $`R/H>v_0`$ contributes at most $`1/v_0`$ to $`D(H)`$ by interval geometry. The induction and the contradiction are complete.
