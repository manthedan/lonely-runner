# Testing against other points in the original class

[Statement and proof index](README.md)

Fix the class $`j`$. Let $`U_j`$ denote the original marks in that class containing a root with $`\ell\in L`$ and $`a\in\widehat{\mathbb Z}`$. Write $`\rho_j`$ for the rate of such points. For every nonnegative measurable $`g`$ on the strict history of $`X_j`$ we prove

```math
\mathbb E\!\sum_{\substack{(s,c)\in P,\ 0\le s<1\\
\text{original class }j}}
g((\theta_s X_j)^-)
  \le \rho_j \mathbb E g(X_j^-). \tag{15}
```

Here $`P`$ is the selection visible in the reduced ordinary process in [the division proof](division.md). In this chapter symbols with candidate times from $`P`$ can also test their original marks, by taking the marks at the same times in $`X`$. The upper bound is uniform in the number of balls used to approximate the history.

## 1. Finite windows

Use the parent ball and the partition $`B_i`$ of [the block estimate](bits.md). Introduce a candidate cut $`U^0\subseteq U_j`$ requiring a witnessing ordinary root with label in $`L\cap L_a`$ and $`|u|_p\le p^a`$, for a fixed positive integer $`a`$. Refine the cut by requiring $`\lambda\in B`$. In this proof use the selection of §2 of the block estimate with the additional condition that the point passes this cut. In particular take $`V`$ in (9) large enough to contain the cut on original marks. The same one-bit argument gives (14) for this selection. Write $`N_i`$ for the corresponding counts. Denote the additional ordinary cut by $`U^0_B`$ and call its full original-process rate in child $`i`$ $`\rho_i`$, so that $`\sum_i\rho_i\le\rho_j`$.

We use an indicator $`g`$ of a cylinder on the earlier $`X_j`$ with finitely many bounded time intervals strictly below zero and mark tests on finite-intensity windows. Let

```math
K_*=\mathbb E\!\sum_{\substack{(s,c)\in P,\ 0\le s<1\\
\text{original mark in }U^0_B}}
g((\theta_s O_{i(s)})^-),
```

where $`i(s)`$ is the child of the candidate. Choose $`V`$ to contain the tested windows, using first windows of type (9) and bounded $`\lambda`$ and then exhaustion. All deterministic interval endpoints have zero chance of an observation under the ordinary law. The same holds at the relative endpoints strictly before a candidate in the sum by the exact pair law in $`X_j`$.

## 2. A divided observation

For $`q\in J`$, $`q\ne p`$, write $`\pi_q`$ for the permutation of the children by multiplication by $`1/q`$. From $`O_i`$ compute $`g^*_{q,i}`$ by taking the process after $`D_{1/q}`$, retaining the points meeting $`V`$ after division and applying $`g`$ to its earlier history. This is available since the required marks before division lie in $`qV\subseteq V`$. It is precisely the test of the outside observation in the divided process for the child $`\pi_q i`$.

Take finite sets $`\mathcal Q\subset J\setminus\{p\}`$ with $`T=\sum_{q\in\mathcal Q}1/q\to\infty`$. The expected score under the true law is

```math
\mathbb E\sum_{q\in\mathcal Q}
\sum_{\substack{(s,c)\in P,\ 0\le s<1\\
\text{original mark in }U^0_B}}
B_q(c)g^*_{q,i(s)}
  = T K_*+o(T). \tag{16}
```

There is one candidate-cut issue when dividing. The ordinary test on the original marks uses only some of the roots contributing to $`c`$. Here are the details ensuring its validity.

First replace $`B_q(c)`$ by the indicator that **some** eligible root for the cut is divisible at $`q`$, meaning that it remains ordinary after division. The sum of the errors is $`O(\sqrt T)`$. Indeed on $`U^0_B`$ select any witnessing root for the cut. Both the original bit and the new indicator lie below $`A_q(c)`$, and the new one is at least the bit for this witnessing root. The first deficit is bounded by (4). For the other, the sum of the integrals of $`A_q(c)`$ over the cut differs from $`T`$ times its rate by $`O(\sqrt T)`$ by (4), using domination of the cut projection by $`\tau`$. The same estimate for the witnessing bit follows from raw Haar domination. The error estimates for all these points also bound the errors for the subset in $`P`$.

Now the selected points divide into candidates in the transformed cut. Conversely every transformed ordinary candidate in the cut comes from an original candidate in the cut with such a divisible root. This uses $`qB=B`$, invariance of the class and the label, and the fact that a root ordinary after division was ordinary before division. The transformed selection of $`P`$ can be used at total expected cost at most $`\sum_{q\in\mathcal Q}\Delta_q`$ by (7). In fact the transformed ordinary observation is $`\Phi_qY`$, and the old selection after division is contained in its new selection. The count discrepancy bounds the error even when using the transformed original marks.

Finally recenter before dividing by $`q`$, with a shift at most $`1/q`$ in the transformed observation. For the transformed selection the expected cost at $`q`$ is $`o(1/q)`$. Indeed its candidate interval has length $`1/q`$, and after recentering a discrepancy requires an observation within $`1/q`$ of one of the finitely many endpoints in the fixed test windows. Use stationarity, the endpoint property and local finiteness, or the pair bound on these separated intervals. By invariance of the whole original process under $`D_{1/q}`$ the recentered expectation is $`K_*/q`$. This proves (16).

## 3. The reference score

The score for the independent reference bits satisfies

```math
\limsup_{T\to\infty}
  \frac1T\sum_{q\in\mathcal Q}\frac1q
\sum_i\mathbb E[N_i g^*_{q,i}]
  \le \rho_j\max_i \mathbb E g(O_i^-). \tag{17}
```

To see this, bound $`N_i`$ by the count in the same cut in $`X_j`$ without any selection of $`P`$. Its mean is $`\rho_i`$ and its variance equals its mean by exact pairs. By stationarity shift both factors in each expectation by the integers from $`0`$ to $`\lfloor\sqrt q\rfloor`$. In the divided observation the shift is at most $`1/\sqrt q`$. Removing this shift from the test costs $`o(1)`$ uniformly over these translates by Cauchy–Schwarz, the endpoint property and the law of the divided observations. The average of the unselected counts tends to $`\rho_i`$ in mean square by the pair law on their union interval. The remaining test has expectation $`\mathbb E g(O_{\pi_q i}^-)`$. Sum over the fixed finite number of children and use $`\sum_i\rho_i\le\rho_j`$, proving (17).

## 4. Information and refinement

In (14) apply the variational inequality for relative entropy to $`b>0`$ times the score of child $`i`$ in (16). Its observation factors are given by $`O_i`$. Under the reference product the logarithm of its exponential moment is at most

```math
(e^b-1)\sum_{q\in\mathcal Q}q^{-1}N_i g^*_{q,i}
```

by independence and $`\log(1+x)\le x`$. Take expectations and sum over the children. The upper bound for the total conditional relative entropy is independent of $`\mathcal Q`$. Dividing by $`T`$ and using (16) and (17) gives

```math
b K_*\le (e^b-1)\rho_j\max_i\mathbb E g(O_i^-).
```

Let $`b`$ decrease to zero.

Increase the parent ball to exhaust $`\mathbb Q_p`$ and the windows $`V`$ to exhaust the marks, while the child radius tends to zero. The right side after division by $`b`$ and passage to the limit in $`b`$ tends to $`\rho_j\mathbb E g(X_j^-)`$. Indeed, on each fixed finite-intensity test window the projected $`\lambda`$ measure is atomless by the raw bound and $`u\ne0`$. Its mass on any one shrinking ball tends uniformly to zero, by restricting to a compact set and using nested finite partitions there. Omitting that ball therefore changes the test with probability tending to zero uniformly. The other omitted observations disappear by exhaustion.

On the candidate side distinct times of $`X_j`$ almost surely have different $`\lambda`$ by the same atomlessness and exact pairs. Thus for a fixed candidate in the sum all other observations in the finitely many tested windows are eventually recovered. The candidate time itself is outside the strict history, including any simultaneous roots. Use dominated convergence with the integrable candidate count. Exhaust also the candidate cuts by $`a\to\infty`$. This proves (15) on the cylinder algebra, and then for all nonnegative measurable tests by measure domination.

## 5. Excluding announced times

In (15) the candidate interval can be replaced by any bounded deterministic interval, multiplying the right side by its length by stationarity. Thus the same domination holds on absolute time and recentered strict history. In the filtration of $`X_j`$ the time atoms of its predictable compensator form a predictable set with countable sections, by exhaustion on finite windows. The [predictable representation by strict histories](../forecast/predictable.md#6-predictable-weights) permits testing this set in the domination. Its measure on the right is zero by Lebesgue time. Therefore no point of $`P`$ in this class is at a time atom of the compensator of $`X_j`$, almost surely.

By [restriction to a class](../timing-rate/restriction.md#3-classification-and-coverage), this means no point of $`P`$ in the class is announced in $`X`$. The hypotheses for that comparison are exactly the joint shears on one class and all higher classes, common class and coordinate at a time, real stationarity, dilation invariance, the raw bound and exact pairs. To recall the argument, the diffuse points detected by the class alone can be completed to a marginal Poisson process by a conditionally independent addition. The [common shear](../shared-shear/README.md#1-independence-from-a-common-shear) makes this completion independent of the other points of the class and all higher classes since distinct times in the class have distinct $`\lambda`$. The [ordered ranges theorem](../poisson-separation/layers.md#1-the-process-statement) adds finitely many lower classes, then exhausts them. Nonintegral tags are treated by the cuts $`|u|_p\le p^n`$ with rescaled integral tag $`p^n u`$ there as in [the class induction](../profile-clocks/independence.md#2-combining-the-classes). Independence extends to the invariant field by averaging in time. Removing the independent addition by conditional Laplace functionals leaves the original diffuse compensator valid in the whole filtration. The points at the announced times of the class are still on a predictable countable set there. Exhaust the countable family to conclude.
