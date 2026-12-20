# A disagreement of splits

[Examples](README.md) · [Construction](maps.md)

## 1. A test at one increment

Fix a nonzero $`b\in\mathbb Q_2`$. In the first construction take $`m=0`$, in the second take any fixed nonnegative integer $`m`$. We prove that almost surely in the construction of $`W`$, simultaneously for all $`2`$-adic homeomorphisms $`\phi`$ of loss at most $`m`$ and all $`e\in\mathbb Q_2`$,

```math
\left|\{x:\phi(W(x+b))-\phi(W(x))=e\}\right|=0, \tag{4}
```

where the bars denote Haar measure on $`\mathbb Q_2`$. In this section $`W`$ denotes its $`2`$-adic coordinate.

In both constructions there are almost surely infinitely many consecutive selected depths $`d,d+L`$ with $`d\to\infty`$ and $`L=2m+2`$. This is immediate with the two-level gaps, and follows also for independent depth choices by using disjoint blocks of $`L+1`$ levels.

Fix $`x\ne0,-b`$. At sufficiently large such depths the ball $`B=x+2^d\mathbb Z_2`$ and $`B+b`$ are disjoint and neither contains zero. Take any two distinct children of $`B`$ at depth $`d+L`$ by a rule determined before the permutations. With probability bounded below in terms of $`L`$ alone, the images of the two children separate at the first binary digit after depth $`d`$, while the images of the corresponding translated children of $`B+b`$ separate at the last digit. Indeed the two permutations of $`2^L`$ children are independently uniform, and the choice of image parent does not affect this test.

These tests are independent across the chosen depths conditionally on the depth set. By Borel–Cantelli and Fubini almost surely the test succeeds infinitely often for Haar almost every $`x`$. On such a sample suppose some set in (4) has positive measure. Choose $`x`$ there satisfying the preceding assertion and a density point along the $`2`$-adic balls, by martingale convergence. At every sufficiently deep success this set meets both chosen children since each occupies a fixed fraction $`2^{-L}`$ of the ball. Take one member in each. Their two image differences under $`W`$, before and after translating the inputs by $`b`$, have valuations $`d`$ and $`d+L-1`$. These cannot become equal after applying $`\phi`$ since $`L-1>2m`$. This contradicts membership of both points in the same level set. The full-probability event was chosen without $`\phi,e`$, proving (4).

We will use (4) for the physical $`2`$-adic entries of all nonzero vectors of $`\Gamma`$ simultaneously. This is legitimate since $`\Gamma`$ is independent of $`W`$ and the list is countable.

## 2. A uniform count at observed points

Let $`H,D`$ be positive integers. On the output (3) of [the construction](maps.md#2-the-point-process) with any chart from (1), use only pairs with both times in $`[-H,H]`$ and difference of the **changed** finite positions in $`D^{-1}K`$. We allow arbitrary dependence on the sample and can join the chart to all the variables used in the construction by disintegration over $`X`$.

Also require that the two finite positions of $`X`$ **before** applying $`\Phi`$ differ by an element of $`D^{-1}K`$. This is a second translation-invariant restriction in (1), and taking $`D`$ through factorials eventually admits any given pair in both tests. This restriction avoids needing uniform control of changes at odd primes.

Use the increasing cells

```math
B_n=3^{-n}K
```

for the first finite position of $`X`$ before applying $`\Phi`$. Its $`2`$-adic coordinate stays integral. For all $`n`$ together, there are only finitely many possible raw lattice increments of the pairs being counted on each realization. Indeed $`J^{-1}([-H,H])`$ is bounded up to the endpoint exceptions. At $`2`$ the two raw coordinates belong to the compact set $`W_2^{-1}(D^{-1}\mathbb Z_2)`$. At odd primes the raw differences are simply the original differences in $`D^{-1}K`$. The hidden differences are bounded in $`[-c,c]\times K`$, so we have a compact bound on lattice increments.

For any integer $`M\ge1`$ form a finite measure on $`2^{-M}\mathbb Z_2`$, using raw points $`(s,z)\in X_0`$,

```math
\omega_{n,M}=3^{-n}
\sum_{\substack{|s|\le M,\ z_2\in2^{-M}\mathbb Z_2\\
z_p\in 3^{-n}\mathbb Z_p\ (p\ne 2)}}
\delta_{z_2}.
```

Almost surely, simultaneously for all $`M`$, these measures converge weakly to $`2Mc`$ times the restricted Haar measure. On each fixed subball the mean has this value and the variance is $`O_M(3^{-n})`$ by the first and factorial pair measures of $`X_0`$. Use summability and the countable family of subballs, which determines weak convergence on this compact set.

Fix the realization and a chart with the required loss. Choose $`M`$ large enough to include the preimages above in real time and at $`2`$. For a fixed changed displacement $`a\in D^{-1}K`$ and each of our finitely many possible increments with physical $`2`$-adic coordinate $`b`$, all raw first positions have $`z_2`$ in

```math
\{x\in2^{-M}\mathbb Z_2:
\Phi_2(W_2(x+b))-\Phi_2(W_2(x))=a_2\}.
```

This is closed by continuity and null by (4). Its upper limiting mass under $`\omega_{n,M}`$ is therefore zero. Weak convergence gives this bound on every such closed set on the same realization.

We conclude that for **any finite list of changed displacements**, possibly chosen from the whole sample and chart but fixed as $`n`$ varies, the number of first points of such pairs with original finite position in $`B_n`$ is $`o(3^n)`$. We count each first point only once.

## 3. A stationary finite list

Use the finite translation action on the changed process $`X^\Phi`$. We explain why one can choose finite lists of its displacement atoms unchanged even under translations depending on the sample.

For each pair with both times in $`[-H,H]`$ and changed displacement in $`D^{-1}K`$, give it weight $`(1+N)^{-2}`$ where $`N`$ is the number of changed points in the same coset of $`D^{-1}K`$ with this time restriction. This is finite by local finiteness and the homeomorphism hypothesis. Sum the weighted point masses at the displacements, restricting to first changed positions in $`K`$ in the finite coordinate. The resulting measure has total mass at most one. In each finite translation component its conditional mean has the same atoms as the ordinary displacement measure on the specified window, since all weights are positive. This also detects positive rates without a second moment hypothesis on the changed process.

A version of this conditional mean invariant under every translation at once is obtained by averaging over $`(j!)^{-1}K`$ and taking the weak limit as $`j\to\infty`$, with zero assigned on failure. Indeed the averaging operators are conditional expectation on the decreasing sequence of invariant fields of the compact groups. Reverse martingale convergence on continuous determining tests gives the asserted limit almost surely. Their intersection is the full finite translation invariant field, since the groups exhaust $`F`$. The sequence of averages is eventually identical after any translation on each configuration, including a translation chosen from that configuration.

For each $`r\ge1`$ use the atoms of this measure of mass at least $`1/r`$. This is a measurable list of at most $`r`$ points, for instance by successive refinement on the finite quotient partitions of $`D^{-1}K`$. Mark all first points of $`X`$ in pairs from §2 whose changed displacements belong to this list. Under (1) their original finite positions translate by $`-a`$ and their changed positions translate by $`-\Phi(a)`$. The list is unchanged, so this marked selection is stationary for translations of the original finite positions.

The expected number of selected points in $`B_n`$ divided by $`3^n`$ therefore equals the expected number in $`K`$. By §2 the normalized count tends to zero almost surely. It is uniformly integrable by the second moment bound on all points of $`X`$ in $`[-H,H]\times B_n`$ after the same normalization. Thus the expected number in $`K`$ is zero. Countably many translates cover $`F`$, so there are almost surely no such points anywhere. Exhaust $`H,D,r`$ to exclude every changed finite recurrence, as claimed in Theorem 1.
