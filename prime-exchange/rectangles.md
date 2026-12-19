# Uniform averages over parts of each prime block

[Main results and proof index](README.md)

## 1. Statement

Here the slow labels satisfy (1) of [the main theorem](README.md#1-two-lists) and all $`h/B`$ lie in a fixed compact interval in $`(0,\infty)`$. Use the full bands and retained blocks of [Influence](influence.md#2-choices-from-separated-bands), with parameter $`k`$. Consider schedules with at least $`c k`$ selected blocks for a fixed $`c>0`$. Within each selected block $`B_i`$ allow a subblock $`B'_i\subseteq B_i`$ of size at least $`|B_i|/8`$. Use a uniform independent choice in each subblock, giving a product $`Q`$. Use $`\mathcal Q'`$ for this product set, $`\mathcal Q`$ for all the choices from the whole blocks. Index the selected blocks in order.

For arbitrary nonnegative integers $`a_p`$ at primes of the blocks, put

```math
H_Q=\{h\in H:\nu_p(h)\ge a_p\ (p\mid Q)\}.
```

Fix $`\epsilon>0`$. For a deterministic array $`0\le w_Q\le1`$ indexed by all of $`\mathcal Q`$, we want an upper bound

```math
\mathbb E_{Q\in\mathcal Q'} w_Q
\big(e^{m(H_Q)}F_{H_Q}(Qt)-1\big)\le\epsilon. \tag{1}
```

Here and below we may decrease the target tolerance in the argument.

**Proposition.** For each schedule and subblocks there is a nonnegative number $`b_*`$ depending only on these choices and the limiting unlabelled slow process. The following assertions hold after taking subsequences with this limit. Limits in $`N`$ precede limits in $`k`$.

* For any possibly random choice of at most one block per band with probability of choosing a specific block $`B_i`$ at most $`C_1 H_{B_i}`$, and any indicated subblocks, the average of $`b_*`$ over schedules with at least $`ck`$ blocks, counted with their original probabilities, is $`o(1)`$.
* For each full schedule and each $`w`$, a function $`0\le J_w(t)\le1`$ gives the following bound simultaneously for all subblocks and thresholds:

```math
\mathbb E_{Q\in\mathcal Q'}w_Q\big(e^{m(H_Q)}F_{H_Q}(Qt)-1\big)
  \le\epsilon+C_2 b_*+C_2 (\mathbb E_{Q\in\mathcal Q'}w_Q) J_w(t). \tag{2}
```

Here $`C_2`$ depends only on the size bound for $`H`$. The function $`J_w`$ is an average of indicators with $`O_{k,\epsilon}(NB)`$ boundary points. Uniformly over arrays and schedules,

```math
\limsup_{N\to\infty}\int J_w(t)\,dt
  \le \exp(-e^{15k}) \tag{3}
```

for all sufficiently large $`k`$.

Uniformity in (3) allows any sequences of deterministic arrays, including a finite collection with size depending only on $`k,\epsilon`$. It does not assert small measure for the union over all arrays.

## 2. The slow process and deleting influential points

Use the [Poisson limit of the marked slow process](../poisson-separation/arithmetic.md#1-joint-limits), which applies by (1) of the main theorem. Pass first to a limit of the original process without any extra label colors. For fixed $`k,\epsilon`$ we may further record any fixed finite collection of colors depending on the labels and on $`N`$. These are allowed in the finite observation proof there. The projected process forgetting the colors has the original limit. For any of these sublists $`T`$, the hit at $`Qt`$ is read from $`D_Q Z`$ by the window $`a\in\widehat{\mathbb Z}, |sx|\le1`$ at speed coordinate $`x=h/B`$, with the specified color condition. Expectations and joint laws of the indicators pass to the limit. The limiting void probability is the limit of $`\exp(-m(T))`$.

Use the mark set $`U`$ of [Influence §1](influence.md#1-a-mark-and-an-integral-window) with all labels and integral finite coordinate. Choose $`R`$ with $`1/x\le R`$. If $`u=\tau(U)=0`$ the limiting tests are constant and no deletion is necessary. Split the slots of a schedule at the midpoint into parts 1 and 2. Write $`Q=Q_1 Q_2`$. For $`I=1,2,12`$ use the corresponding full-block functions $`g_I`$ of [Influence §2](influence.md#2-choices-from-separated-bands) for the indicated slots. Write $`g'_I`$ for the subblock functions. Set $`\theta=e^{-Ak}`$, with $`A`$ a sufficiently large constant depending on $`\epsilon,C`$. In the limiting process keep a point $`(s,D)`$ for the observation indexed by $`Q`$ only if

```math
g_{12}(D)\le\theta,\qquad
g_1(Q_2 D)\le\theta,\qquad g_2(Q_1 D)\le\theta. \tag{4}
```

A mark multiplied by a scalar uses multiplication of all its finite coordinates. This deletion may vary with $`Q`$ and does not use the colors.

Let $`b_*`$ be the subblock average of the intensity lost inside the full windows $`|Qs|\le R,\ QD\in U`$. It is bounded by a constant times

```math
\sum_{I=1,2,12}
  \frac{\int g'_I\,1_{\{g_I>\theta\}}\,d\tau}{\int g'_I\,d\tau}.
```

Indeed, for the term with index 1 first apply $`D_{Q_2}`$, preserving the intensity, then integrate over $`s`$ and use the factor-of-two bound on the ratio of possible products. The other terms follow the same way.

Each ratio is at most

```math
O(e^{-k})+
  \frac{\int g'_I\,1_{\{g'_I> e^{-(A+1)k}\}}\,d\tau}{\int g'_I\,d\tau},
```

by comparing $`\int g_I`$ and $`\int g'_I`$. The latter expression tends to zero on average by [the influence lemma](influence.md#2-choices-from-separated-bands), also for random subblocks. To see the uniformity directly, in (5) of that proof the subblock size is at least $`P^{3/4}/8`$ and its reciprocal weight at least $`H_{B_i}/16`$. Bound its $`K`$ by the full $`K_{B_i}`$. The argument uses the probabilities of the full blocks and sums (1) there only over full blocks. It applies also on an event of schedules of smaller total probability, by summing the expected ratios in (4) there with the original weights. Each half of each schedule used has at least $`ck/3`$ slots for large $`k`$. This proves the first assertion about $`b_*`$.

## 3. A rectangle estimate in the Poisson law

Fix arbitrary deterministic sublists $`T_Q\subseteq H`$, one for every full product, and their limiting colors and masses. Write $`F_Q^-`$ for the limiting miss indicator for $`T_Q`$ at $`Qt`$ after (4). This indicator is at least the original limiting miss indicator. Use the centered variables

```math
X_{ab}= w_Q e^{m(T_Q)}
(F_Q^- -\mathbb E F_Q^-),
  \qquad a=Q_1,\quad b=Q_2,
```

where $`m`$ denotes its limiting value in the formula. All variables are bounded by a constant $`K`$ depending only on $`C`$. All averages over $`a,b`$ in this section use the full blocks independently.

For any functions $`|u_a|,|v_b|\le1`$, twice applying Cauchy–Schwarz gives

```math
\left|\mathbb E_{a,b} u_a v_b X_{ab}\right|^4
  \le W=\mathbb E_{a,a',b,b'} X_{ab}X_{a'b}X_{ab'}X_{a'b'}.
```

We claim

```math
0\le\mathbb E W\ll_K\theta,\qquad
\Pr(W>e^{-4L k})\le\exp(-e^{17k}) \tag{5}
```

for any required fixed $`L`$ if $`A`$ is sufficiently large, for large $`k`$.

To prove the mean bound compare the four restrictions of the Poisson process with four independent copies on their respective reading windows. They agree under a coupling except with probability at most a constant times the sum of the six intensity overlaps. Indeed the disjoint regions use independent points and on regions read at least twice one can replace the points by independent copies, paying the probability of any points there. Each averaged intersection intensity is $`O(\theta)`$. For example after fixing $`a,b`$ the probability over $`a'`$ that a point in its retained window is read at $`(a',b)`$ is at most $`g_1(bD)\le\theta`$. Use the other two bounds in (4) for the other possible types of intersection. The mean of the product of centered independent copies is zero. This argument includes repeated choices of indices.

For concentration, a point can change $`W`$ by at most a constant depending on $`K`$ times the proportion of full products reading that point after deletion. This proportion is at most $`\theta`$, and its integral against the intensity is bounded by $`2Ru`$ by invariance. The union of all reading windows has finite intensity. Apply [the concentration estimate](concentration.md#2-poisson-concentration) to prove (5), choosing for instance $`A=8L+25`$.

## 4. Sampling the threshold tests

Use a sample of $`n=\lceil D k/\epsilon\rceil`$ independent uniform labels from $`H`$, allowing repetitions. The constant $`D`$ will be sufficiently large in terms of $`C`$. Empty $`H`$ needs no argument. For each $`Q`$ let $`S_Q\subseteq[1,n]`$ record the sampled labels surviving all thresholds. Replace $`H_Q`$ by the subset $`T_{Q,S_Q}`$ obtained by testing at each $`p\mid Q`$ the minimum valuation among the survivors in the sample. If $`S_Q`$ is empty use the empty list. This smaller set depends on the thresholds only through $`S_Q`$. For fixed $`Q`$ and thresholds,

```math
\mathbb E_{\mathrm{sample}}\frac{|H_Q\setminus T_{Q,S_Q}|}{|H|}
  \le \frac{k}{n+1}.
```

Indeed an extra independent sampled label in the difference must be the unique strict minimum among the enlarged surviving sample in at least one coordinate. This holds also if it is the only survivor. Apply exchangeability and the union bound.

Shrinking a list enlarges its miss indicator. Its mass $`m`$ decreases by at most $`2/N`$ per omitted label, since the elected length at each center is the maximum of the individual lengths. Thus the left side of (2) is at most its sample average with these replacements plus $`\epsilon/2`$ by the mean value theorem for the exponential and the choice of $`D`$. This bound holds pointwise at every $`t`$.

For a fixed sample, apply (5) to each of the $`2^n`$ choices of the deterministic family $`T_{Q,S}`$ with a **fixed** $`S\subseteq[1,n]`$. For every set $`S`$, the indicator $`1_{\{S_Q=S\}}`$ is a signed sum of at most $`2^{n-|S|}`$ products of coordinate tests, by inclusion-exclusion over the other sampled labels. Indeed requiring all the labels in a given subset to survive is a product of conditions, one per slot. Restricting to subblocks is another product of the same kind.

Outside the union of the exceptions in (5), the contribution of all the centered terms is at most $`8^k3^n e^{-Lk}`$ in absolute value, including conversion to the subblock average. Choose $`L`$ to make this at most $`\epsilon/4`$ for large $`k`$. For the expectation terms use **the actual chosen sublists**, without expansion. Before deletion each has normalized mean one. The increase on deletion is at most $`K`$ times the intensity removed from its full window. Thus the left side with the sample replacements, in the ordinary limiting law, is at most $`\epsilon/4+K b_*`$ simultaneously for all threshold and subblock choices.

For each fixed sample take as a bad event the existence of threshold and subblock choices for which the sample version of the left side exceeds $`\epsilon/2+K b_*`$. At finite $`N`$ this is read from a bounded number in terms of $`k,\epsilon`$ of ordinary miss bits at the various $`Qt`$. Even all possible patterns $`S_Q`$ form a finite set of possibilities independent of $`N`$. The bits have $`O_{k,\epsilon}(NB)`$ boundary points in total, by counting intervals. The probability of this event has upper limit at most $`2^n\exp(-e^{17k})`$ uniformly in sequences of samples and arrays. Otherwise take a further subsequence on which all the required colors have a joint limit, the finite array entries and masses converge, and the possible patterns are fixed. The estimates just proved, and the slack $`\epsilon/4`$, give the contradiction by convergence of the finite vector of bits. Only this vector passes from the original lists to the limit. The deletions in (4) are made in the limiting law.

Take $`J_w`$ to be the sample average of these bad event indicators. On a bad event the sample version of the left side is bounded above by $`K\mathbb E_{Q\in\mathcal Q'}w_Q`$, retaining the mean of the weights. The pointwise bound from sampling therefore yields (2) and the exceptional probability estimate gives (3).
