# Detection and finite observations

[Statement and proof index](README.md)

Keep the notation of [the likelihood proof](likelihood.md).

## 1. Comparison with announcements in the full process

Use a fixed class $`j`$, a ball $`B`$ at the distinguished prime $`p`$, the partition into $`M_0`$ equal children, the finite mark windows $`V`$, and the additional candidate cut $`U_B^0`$ of [the ordinary score argument](../ordinary-erasure/score.md#1-finite-windows). In particular the cut requires an ordinary root in the band $`L`$ and in an additional bounded label window. Include extra priorities in the original labels if needed. All choices in the remainder of the proof are made with this original process.

For each unit time block record $`N`$ and the bits at $`q\in\mathcal Q`$ for its $`N`$ points of the completed Poisson process $`Z`$. Select from these the actual $`P`$ points from original candidates in the cut with $`\lambda`$ in child $`i`$. Let $`W_i`$ be their count $`N_i`$ and their ordered bit strings. For the observation $`O_i`$ on the other children the [conditional relative entropy bound (14)](../ordinary-erasure/bits.md#3-the-reference-law) applies unchanged. Indeed

* the ordered bits on $`W_i`$ can be read from the whole original marks of that child and one selection bit per point, since all simultaneous roots are there and the priority is available,
* the selected list is a subsequence of the block of $`Z`$ identified by one flag per point, and
* the bit law of an individual point of $`Z`$ is dominated by $`\sigma(L)/m`$ times the independent Bernoulli law of probabilities $`1/q`$.

Thus the conditional relative entropy of these strings given $`N_i,O_i`$ relative to the independent bits has bounded expectation, uniformly in $`\mathcal Q`$.

The [divided score identity (16)](../ordinary-erasure/score.md#2-a-divided-observation) holds as well. For completeness use $`q\ne p`$ and omit any fixed finite exceptional primes. For each candidate in the cut compare $`B_q`$ with the bit that at least one witnessing root for the additional cut survives division. Both bits lie below $`A_q`$. For the first the summed expected deficit is $`O(\sqrt T)`$ by (2) of the likelihood proof. For the second, the sum of $`A_q`$ on the cut is its rate times $`T`$ up to $`O(\sqrt T)`$ by the same estimate, and the sum of the bits of any one witnessing root has the same estimate by raw domination. This controls all absolute errors even on the subset selected by $`P`$.

Using the second bit makes passage through the additional cut exact after full division. On survivors replace the original $`P`$ selection by the transformed one with total expected error $`o(T)`$ by [the selection comparison](likelihood.md#4-consequences-for-the-selections). Now the score on the other children uses exactly their divided observations, with the permutation of the children by $`1/q`$. Recentring the score from the unit block origin to the candidate costs $`o(1/q)`$ in expectation at each large $`q`$ by the separated endpoint bound in the score proof. The result is $`1/q`$ times the original recentered expectation by dilation invariance. This proves (16).

The [reference score and refinement](../ordinary-erasure/score.md#3-the-reference-score) now give the same domination (15), namely

```math
\mathbb E\!\sum_{\substack{(s,c)\in P,\ 0\le s<1\\
\text{original class }j}}
g((\theta_s X_j)^-)
  \le \rho_j\,\mathbb E g(X_j^-)
```

for all nonnegative earlier tests $`g`$, where $`\rho_j`$ is the rate of all observed points in that class before the selection. The reference score uses only the unselected original counts and pair law. The entropy bound and score identity just proved supply its two other inputs. In particular no selected point is at an announced time of $`X`$, by [the class comparison](../ordinary-erasure/score.md#5-excluding-announced-times). Conversely no observed point off those announced times lies on the singular carrier $`f=1`$ by [the diffuse compensator bound](../ordinary-erasure/leadtime.md#1-the-two-selections-at-lead-zero). The projection by priority is measurable on the whole current mark and the earlier reduced record is a function of the earlier full record. This proves the selection assertion at lead zero.

## 2. A common record for all candidates

Use $`D,H>0`$ and the earlier record $`O`$ in [the order argument](../ordinary-erasure/order.md#1-a-smaller-record) with these changes. There is just one bit sequence per point. In the group of backwards indices $`k^2\le n<(k+1)^2`$ keep it only when some bit in $`J_k`$ is positive, reading just its bits on $`J_k`$ and at the primes of $`J`$ at most $`k`$. Retain the resulting entries without order within the group, including multiplicities. The expected number kept through index $`n`$ is $`o(n)`$ by [the same count estimate](../ordinary-erasure/order.md#4-how-many-marks-are-retained), since $`B_q\le A_q`$.

Put $`\overline{\widehat M}=ds\,\widehat M/(2D)`$ for $`|s|\le D`$, and on this space construct the record by the fixed absolute cutoff $`-D-H`$, or relative cutoff $`-D-H-s`$. For any test $`h`$ of [the reconstruction argument](likelihood.md#2-reconstruction-on-a-fixed-test), there are functions $`\widetilde h_q`$ of just $`c,O`$ with values in $`[0,1]`$ such that

```math
\sum_{q\in\mathcal Q}\int B_q
|\widetilde h_q-h\circ\Psi_q|^2\,
d\overline{\widehat M}=o(T). \tag{5}
```

To see this, use the earlier entries with bit one at $`q`$ in groups with $`q\in J_k`$ and assign approximate divided times $`-k^2/(mq)`$. Read their fixed low bits and the corresponding candidate bits. The only additional loss compared to [the reconstruction with ranks](../ordinary-erasure/order.md#2-reconstructing-divided-observations) is a needed divisible entry at a point where the priority choice does not survive. The bound of §2 of the likelihood proof on the enlarged earlier range $`[-2bq,0)`$ gives summed error $`O(\sqrt T)`$, where the tested intervals are in $`[-b,-a]`$ with $`0<a<b`$. All other errors are handled by the same rank estimate. Explicitly, points with either true or approximate divided times in the tested range eventually have $`k^2\asymp q`$ and vanishing time discrepancy by the pathwise count law (19). They have $`q\in J_k`$ and the required fixed bits available. The exceptional histories at any fixed accuracy have vanishing normalized weight by (2). Endpoints within that accuracy in the full divided process are controlled by (1) and the pair law. Sending the accuracy to zero proves (5).

Let $`f_*=\mathbb E_{\overline{\widehat M}}[f\mid c,O]`$. Since $`B_q`$ is observable, (4) of the likelihood proof and (5) give

```math
\begin{aligned}
  \int |f-f_*|^2\,d\overline{\widehat M}
  &=\lim_{T\to\infty}\frac1T\sum_{q\in\mathcal Q}
    \int B_q|f-f_*|^2\,d\overline{\widehat M}\\
  &\le\limsup_{T\to\infty}\frac1T\sum_{q\in\mathcal Q}
    \int B_q|f-\widetilde h_q|^2\,d\overline{\widehat M}\\
  &\le \int|f-h|^2\,dM.
\end{aligned}
```

Here use (2) in the first line and (1) after replacing both functions by their divided versions in the last. Approximation gives $`f=f_*`$ almost everywhere. Consequently $`f_*=1`$ detects exactly the observed announced points throughout the target interval and has zero measure under $`\tau\otimes\mathcal L(O)`$. This follows from stationarity for the product and the candidate integral for the actual points as in [the order proof](../ordinary-erasure/order.md#3-equality-of-likelihoods).

The common record can also be formed from the candidate time and a recentered earlier history with lead $`H`$, since $`-D-H-s\le-H`$. The equality $`f=f_*`$ for almost every fixed $`s`$ therefore gives recovery of $`f`$ at lead $`H`$. Taking the limit superior of the tests at integer leads again permits arbitrary changes on bounded earlier strips. This completes [Theorem 2](README.md#2-the-process).

## 3. Finite squarefree moduli

Start with the limit containing an announced ordinary hit from [the ordinary finite experiment](../ordinary-erasure/finite.md#1-a-limit-with-an-announced-hit). Give roots independent colors with positive probabilities $`t_i`$ and a spare color as in [the simultaneous sampling proof](../ordinary-erasure/sampling.md#1-reading-one-root-at-a-time). Also give independent uniform priorities. For observer $`i`$ use the band of the specified speeds of color $`i`$ and apply Theorem 2 on $`J_i`$.

Every original ordinary root in the speed band at an announced time in the target interval passes this test with its own bit vector, almost surely. Indeed, condition on the original process and all colors and priorities outside that time. The particular root has strictly positive probability of being the only root in the band of the given color at the time. In this event it is the priority choice, and the earlier observation is unchanged. Exhaust the countable occurrences. The intensity of selected bit vectors in the observer is equivalent to the intensity $`\xi_i`$ of all the original individual bit vectors in the speed band by the same positive probability. As $`\xi_i`$ is dominated by a constant times the product Bernoulli law $`\mu_i`$, set the test to zero also on $`\{d\xi_i/d\mu_i=0\}`$. Thus the control with independent candidate law $`\mu_i`$ has measure zero and actual success is unchanged.

Apply [the finite approximation](../ordinary-erasure/sampling.md#2-finite-approximations) using just finitely many bits and a finite initial segment of the earlier sequence. Here $`d_i`$ is simply the product of the finitely many primes read on either argument. This gives one divisor of $`d_i`$ for each earlier observed time, and a mask of arbitrarily small volume on every input, with simultaneous success at all required roots except on an event of arbitrarily small probability.

The remaining transfer is that of [the ordinary arithmetic experiment, §§2–4](../ordinary-erasure/finite.md#2-fixed-speed-and-time-windows), choosing both a color and a priority independently at each speed. On the fixed bounded windows a speed in the band has at most one ordinary occurrence for large $`N`$. Hence on these windows the speed colors and priorities have the required independent law on occurrences. Passage through grouped convergence is valid since for every finite count the iid priorities give a uniform random ordering independent of all marks. Averaging fixes deterministic colors and orderings with the required success and size bounds. Only divisibility at each tested prime is used, so the translation to $`\gcd(n,d_i)`$ is exact with squarefree $`d_i`$. Nothing in the preservation of the original winner or the independent control uses the observation beyond the established simultaneous all-root test and volume bound. This proves [Theorem 1](README.md#1-the-experiment).
