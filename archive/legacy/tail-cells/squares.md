# Comparing squared time atoms

[Main results and proof index](README.md)

We prove [the theorem](README.md#2-result). We first work on a bounded $`p`$-adic ball. Unlike a projection retaining only a finite set of marks, this restriction leaves all the other prime coordinates available.

## 1. The conditional law on a ball

Each $`X_B`$ has the conditional law of [Disclosure §6](../forecast/disclosure.md#6-the-spatial-tail) given $`\mathcal T_B`$. Thus at time atoms of $`\Theta_B`$ it has independent marked Bernoulli choices, and on the rest an independent Poisson process with intensity the remaining part of $`\Theta_B`$. In particular it has independent increments over disjoint real time intervals.

Here is why the cited proof applies despite the ball restriction. For a centered ball, positive rational dilations $`q`$ with $`v_p(q)=0`$ preserve the ball and act invertibly on its full marks. The [disclosure proof](../forecast/disclosure.md#3-a-spatial-covariance-identity-for-the-disclosure-martingale) needs only dilations by individual primes, their inverses and their pairwise ratios from the switching blocks. Omit the single prime $`p`$ throughout those blocks. The reciprocal sums have the same divergence and block estimates, and selected-root domination, the change of variables for divisibility, and the overlap estimates still hold for every prime used. All other steps, including the conditional deletion and tail calculations, are unchanged. The cluster pair identity restricts directly since membership in the ball is a cluster mark test. The raw intensity domination is inherited. For a translated ball first apply a finite shear. This is invertible on marks and takes each finite window into some finite window both ways, as $`u`$ is integral at $`p`$. It therefore carries the spatial tails to one another. This proves the assertion for all balls.

For $`C\subseteq B`$ two balls there is an inclusion $`\mathcal T_C\subseteq\mathcal T_B`$, since restriction to $`C`$ is pointwise on the marks. In particular

```math
\mathbb E[\Theta_B|_C\mid\mathcal T_C]=\Theta_C, \tag{1}
```

where the vertical bar with a subscript denotes restriction in $`\lambda`$. Real shifts, finite shears and positive rational dilations transport the respective tails and conditional intensities. For dilations this assertion compares different balls, since $`D_q`$ multiplies $`\lambda`$ by $`q`$. The maps and their inverses again take bounded time and finite mark windows into such windows.

## 2. The square identity

For a finite-intensity mark test $`U`$ in $`B`$ put

```math
d_B(U)=\mathbb E\sum_{0<s\le1}\Theta_B(\{s\}\times U)^2.
```

For any bounded time interval $`I`$ we have

```math
\operatorname{Var}\big(\Theta_B(I\times U)\big)=|I|\,d_B(U). \tag{2}
```

Indeed the unconditional variance of the count equals its mean by the exact factorial pair measure. The conditional variance equals the conditional mean minus the sum of the indicated squared masses on $`I`$, by the conditional law of §1. Use the law of total variance and stationarity of the expected square sum. All these quantities are finite by the bounded-window second moment.

Fix an integer $`k\ge1`$ and partition $`B`$ into its $`p^k`$ subballs $`C`$ of radius $`p^{-k}`$ times its own. Let $`\mathcal U`$ be a finite partition of a finite-intensity region of marks relative to $`B`$ with the following properties.

* Its tests ignore the value of $`\lambda`$ within the ball. They use only labels and the finite coordinates outside $`p`$.
* For each subball $`C`$, the map from $`B`$ onto $`C`$ obtained by $`D_{p^k}`$ and a finite shear transports the tests to the same tests relative to $`C`$, up to permutation.

Write $`U_C`$ for the restriction of such a test to $`C`$. By the scaling of time and the transformations in §1,

```math
\sum_{U\in\mathcal U} d_C(U_C)
  =p^{-k}\sum_{U\in\mathcal U}d_B(U).
```

For each $`U`$ the square of the sum of nonnegative time masses is at least the sum of the squares. Also (1), (2) and conditional Jensen imply for each $`C`$

```math
d_B(U_C)\ge d_C(U_C).
```

Combining gives

```math
\sum_U d_B(U)
\ \ge\ \sum_{U,C} d_B(U_C)
\ \ge\ \sum_{U,C}d_C(U_C)
\ =\ \sum_U d_B(U). \tag{3}
```

Equality in the first step says that almost surely no time atom of $`\Theta_B`$ in $`U`$ places positive mass on two different subballs. Equality in the second step gives for every bounded rational interval $`I`$

```math
\Theta_B(I\times U_C)=\Theta_C(I\times U_C)\quad\text{almost surely}.
\tag{4}
```

Indeed (1) projects the first variable onto the second, and their variances agree by (2) and (3). The comparison uses **conditional means**, without a second moment bound for raw root multiplicities.

## 3. Recovering all marks

The partitions in §2 can exhaust the tests on labels and coordinates outside $`p`$. Take the roots with labels in $`L_n`$ and outside-$`p`$ coordinates in $`d^{-1}\prod_{r\ne p}\mathbb Z_r`$, where $`(d,p)=1`$. The region of clusters with at least one such root is of finite intensity on $`B`$, since there $`a_p=\lambda u`$ is in a fixed bounded ball. Partition the labels by a finite measurable partition, including any desired digits of $`u`$. Read the other coordinates in finitely many residue classes modulo a fixed outside-$`p`$ level and cap the multiplicities of the resulting types. These tests are permuted under multiplication by $`p^k`$ on the outside coordinates, so the required property holds. Use increasing label windows, residue refinements by divisibility, counts with increasing caps and a countable generating algebra of label tests.

Taking the whole occupied region as a single cell, then exhausting these regions and refining the $`\lambda`$-balls, the first equality case of (3) proves that the conditional mark measure at each time atom is concentrated on one $`\lambda`$. Indeed all its mass lies in a single subball at every finite refinement. The nested subballs specify one point since $`B`$ is a closed bounded $`p`$-adic ball.

To include arbitrary tests of $`\lambda`$ in (4), apply (4) first from $`B`$ to a descendant $`C'`$ of $`C`$, then from $`C`$ to that same descendant. This shows equality of $`\Theta_B`$ and $`\Theta_C`$ on $`I\times U_{C'}`$. Such descendants generate the Borel sets of $`C`$. Together with the previous tests they determine the whole mark, since the $`p`$-coordinate of every root is determined by $`u`$ and the common $`\lambda`$. We may use countably many tests on a finite-window exhaustion. We conclude simultaneously for all bounded nested balls that

```math
\Theta_B|_C=\Theta_C\quad\text{almost surely}. \tag{5}
```

## 4. Passing to the whole process

Let $`B_n=p^{-n}\mathbb Z_p`$ increase to $`\mathbb Q_p`$ and let $`\mathcal H=\bigvee_n\mathcal T_{B_n}`$. This is contained in the full spatial tail. In fact it equals that tail.

For finitely many disjoint bounded rational time intervals take bounded functions of their respective restrictions of $`X_{B_m}`$, with $`m`$ fixed. The conditional expectation of their product given $`\mathcal T_{B_n}`$ is the product of their conditional expectations for $`n\ge m`$, by §1. Passing to $`\mathcal H`$ by increasing conditional expectations and then exhausting $`m`$, we have conditional independence of the full real time restrictions given $`\mathcal H`$.

This implies the same conditional marked Bernoulli and Poisson description as in §1, now for $`X`$ given $`\mathcal H`$. Indeed by conditional independence the ordered factorial measures on distinct times are the products of the conditional intensity, restricted to distinct times. Use first disjoint rational intervals and nonnegative truncation, then exhaust the region of distinct times by separating intervals. Simplicity excludes the remaining diagonal. On any finite window the conditional factorial moments are bounded by powers of the conditional mean, so these measures determine the law as in [Disclosure §5](../forecast/disclosure.md#5-from-first-moments-to-the-entire-conditional-law).

Under each such law the spatial tail is trivial. One may resample finitely many independent time-atom variables or Poisson restrictions on successive differences of the exhausting windows. This changes only finitely many points almost surely and hence preserves each given tail event, using its countable exterior versions. Thus its conditional probability is zero or one, as in [the tail argument](../entropy/tail.md#1-the-two-tails). This proves $`\mathcal H=\mathcal T_{\mathbb Q_p}`$ modulo null sets.

For a fixed bounded ball $`C`$, project $`X_C`$ first onto $`\mathcal T_{B_n}`$ for $`B_n\supseteq C`$, then pass to the increasing limit. Equation (5) gives the same $`\Theta_C`$ throughout, so

```math
\Theta_{\mathbb Q_p}|_C=\Theta_C.
```

There are only countably many balls. The single-value assertion at time atoms passes by exhaustion, since splitting the conditional mass between different $`\lambda`$ would already do so in some $`B_n`$.

## 5. Independence of the restrictions

Under the law given the full spatial tail, each time-atom choice is confined to one $`\lambda`$ value by §4. The Poisson part also splits independently over disjoint mark sets. Therefore the restrictions to disjoint balls are conditionally independent. Their conditional laws use only the respective intensity restrictions, which by the theorem are those given their own tails.

For any countable partition into balls, the law conditional on the full spatial tail is now determined by the collection of their separate conditional intensities. It follows that conditioning on the join of the separate tails gives the same law. In particular the indicator of every full tail event, being a function of $`X`$, is measurable in this join modulo null sets. The opposite inclusion is immediate. This concludes the proof.
