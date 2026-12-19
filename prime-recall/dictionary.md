# Random prime products

[Main result](README.md) · [Disclosed counts](counts.md)

## 1. A typical point and the prime actions

Use the law of the process rooted on a typical point and translated in real time to put this point at zero. Thus a nonnegative test of the rooted process has integral

```math
\frac1c\mathbb E\sum_{i:\ 0\le s_i<1}
f(X-s_i,i),
```

where the second argument specifies the root. By stationarity the formula over any time interval gives its length times this integral. This is the Palm law. An almost sure statement in this law holds simultaneously at all actual roots, using the countably many integer translates of the unit interval.

Let $`T_d`$ project the rooted configuration to the residue of its root modulo $`d`$, applying the change of coordinates in the [setting](README.md#1-setting). The Palm law is preserved. Indeed summing over the $`d`$ root residues gives $`d`$ copies of the same expected sum over the projected time interval of length $`1/d`$. We take representatives in $`[0,d)`$. Thus $`T_d T_e=T_{de}`$, since the successive representatives combine into the representative modulo the product.

Write $`\mathcal I`$ for events invariant under every $`T_d`$ up to Palm null sets. For $`t\in\mathbb Q`$ let $`f_t`$ indicate that the root covers $`t`$ in the interior of its interval and no other closed interval covers $`t`$. A root is active if some $`f_t(T_d X)`$ is one. At such a root, for almost every sample, some $`t`$ has

```math
\mathbb E[f_t\mid\mathcal I] (X)>0. \tag{1}
```

Indeed the event of a zero conditional expectation is invariant and has zero intersection probability with $`f_t=1`$, hence also with each inverse image of that event of success.

## 2. Averages over subsets of independent draws

Independently of the process take independent identically distributed primes $`P_i`$ with all primes of positive probability. We specify the distribution later. For rational $`0<\alpha<1/4`$ choose $`j`$ uniformly from the integers of $`[\alpha n,2\alpha n]`$ and then a uniform $`j`$-element subset $`S`$ of $`[1,n]`$. Write

```math
d(S)=\prod_{i\in S}P_i,\qquad
\mathbb E_n^\alpha=\text{average over these choices}.
```

For any bounded measurable function $`f`$ of the rooted process, almost surely in the joint experiment,

```math
\mathbb E_n^\alpha f(T_{d(S)}X)
  \longrightarrow\mathbb E[f\mid\mathcal I] (X).
\tag{2}
```

To see this, first use the initial segment of length $`j`$ instead of the random subset. Apply the pointwise ergodic theorem to the measure-preserving transformation

```math
(X,P_1,P_2,\ldots)\mapsto(T_{P_1}X,P_2,P_3,\ldots).
```

Its invariant field is $`\mathcal I`$ on the first coordinate. Indeed for a bounded invariant function let $`g(X)`$ be its expectation over all the primes. Invariance gives $`g=\sum_p\Pr(P_1=p)\,g\circ T_p`$. By equality in Jensen for the squared norm, $`g=g\circ T_p`$ almost surely for each prime. Conditional expectation of the original function given $`X`$ and the first $`k`$ primes therefore equals $`g(X)`$, by applying invariance $`k`$ times. Let $`k\to\infty`$. Thus the ergodic theorem gives the indicated limit for the initial segments, also on averaging over $`j`$ in the stated range by subtracting two initial averages.

Condition this average on $`X`$ and the field of events invariant under permutations of the first $`n`$ draws. By commutativity this gives exactly the subset average in (2). The conditioning fields decrease, and the almost sure limit is unchanged. In detail, the absolute difference is bounded for $`n\ge m`$ by the corresponding conditional expectation of the supremum of the absolute errors of the initial-segment averages from index $`m`$ onward. Use reverse martingale convergence at each fixed $`m`$ and then bounded convergence as $`m`$ increases.

## 3. The dictionary

All logs are natural. In each draw first choose $`J\ge1`$ with

```math
\Pr(J\ge j)=1/j,\qquad j\ge1.
```

Then take a uniform prime by index among indices $`2^{J-1}\le i<2^J`$ with the primes numbered from one. Thus

```math
(J-1)\log2\le\log P\le C_0 J
```

for some absolute $`C_0`$. For the upper bound, the central binomial coefficient $`\binom{2h}h\ge4^h/(2h+1)`$ has valuation at most $`\lfloor\log(2h)/\log p\rfloor`$ at each prime by the factorial formula. Hence $`(2h)^{\pi(2h)}\ge4^h/(2h+1)`$, more than sufficient.

Put $`L_n=n\log n`$. Almost surely the following hold for all sufficiently large dyadic $`n`$.

1. After leaving out an index $`i_n`$ with maximal $`J_i`$ among the first $`n`$, the remaining product has log at most $`C L_n`$, where $`C=3C_0`$. Break ties by index.
2. After leaving out **any** $`O(\log n)`$ draws among the first $`n`$, the remaining distinct primes have log product at least $`L_n/16`$. This holds for every fixed implied constant.

Indeed put $`H=n(\log n)^{2/3}`$. The probability of two draws above $`H`$ in $`J_i`$ is $`O((\log n)^{-4/3})`$. Also

```math
\mathbb E[J\,1_{\{J\le H\}}]=\log H+O(1),\qquad
\mathbb E[J^2\,1_{\{J\le H\}}]\le H.
```

The probability that the truncated sum exceeds $`3L_n`$ is $`O((\log n)^{-4/3})`$ by Chebyshev. These bounds are summable on dyadic indices. For the second assertion take only $`(\log n)^2\le J_i\le\sqrt n`$. Their sum of $`J_i`$ has expectation $`(1/2+o(1))L_n`$ and variance at most $`n^{3/2}`$, so is at least $`L_n/3`$ eventually. Removing $`O(\log n)`$ such terms costs $`o(L_n)`$. Any coincidence among their primes has probability $`O(n^2 2^{-(\log n)^2})`$ by the conditional distribution of the indices. This proves both assertions by Borel–Cantelli.

Fix $`\epsilon=1/1000`$. At dyadic $`n`$ let $`\mu_n^\alpha`$ be the **subprobability** on subsets obtained by setting their weights in $`\mathbb E_n^\alpha`$ to zero if

```math
i_n\in S\quad\text{or}\quad
\log d(S)>\epsilon L_n. \tag{3}
```

The discarded mass is eventually at most

```math
(2+2C/\epsilon)\alpha. \tag{4}
```

Indeed each draw is used with probability at most $`2\alpha`$, so use the first assertion and Markov's inequality for the truncated log sum. We still have $`d(S)\ge2^{\alpha n}`$ on all retained terms.

Consequently for almost every root with (1) we can take a fixed sufficiently small rational $`\alpha>0`$, depending on the root, such that

```math
\liminf_{n}\int f_t(T_{d(S)}X)\,d\mu_n^\alpha(S)>0. \tag{5}
```

All limits with $`\mu_n^\alpha`$ use the dyadic sequence. The statements can be required simultaneously at every actual point, for countably many tests and choices of $`\alpha`$, by the Palm formula.

## 4. Large agreement

Fix $`\alpha`$ as before and a constant $`B>0`$. For any $`\lambda\in K`$ call a point $`y`$ of the process with time $`s_y`$ and label $`\lambda_y`$ exceptional at $`n`$ if

```math
|s_y|\le B e^{\epsilon L_n},\qquad
\int 1_{\{\lambda_y\equiv\lambda\bmod d(S)\}}\,
d\mu_n^\alpha(S)\ \ge n^{-3}. \tag{6}
```

The reference label $`\lambda`$ is implicit. We claim that almost surely for all large dyadic $`n`$, **simultaneously for every reference label**, there is at most one point exceptional at $`n`$ or $`2n`$. Also, if a point is exceptional at infinitely many such scales for a fixed reference label, its label equals the reference label.

For the first assertion, (6) implies agreement with the reference at all but $`(3/\alpha)\log n`$ draws among the first $`n`$, testing just modulo the prime. Indeed, to avoid $`m`$ disagreeing draws in a random subset of size at least $`\alpha n`$ has probability at most $`(1-m/n)^{\alpha n}\le e^{-\alpha m}`$.

Thus any two candidates at those scales agree with each other on all but $`O_\alpha(\log n)`$ of the first $`n`$ draws. Conditional on the dictionary, the expected number of ordered distinct such pairs in $`[-B e^{\epsilon L_{2n}},B e^{\epsilon L_{2n}}]`$ is at most

```math
4B^2 c^2 \exp(2\epsilon L_{2n})\,
\exp(O_\alpha((\log n)^2)-L_n/16)
```

eventually. This follows from the second assertion in §3, the number of possible sets of omissions, and the product intensity on pairs. This bound is summable. The dictionary is always independent of the process in these arguments.

For the last assertion of the claim, almost surely every fixed prime occurs a positive fraction of the time by the strong law. If a positive proportion of the first $`n`$ draws equal $`p`$, a uniform subset of size at least $`\alpha n`$ uses fewer than any given fixed number $`h`$ of them with exponentially small probability. Indeed one may allow any $`h`$ exceptions among the draws at cost at most $`n^h`$ and use the same avoidance bound. Thus (6) at infinitely many scales implies equality modulo $`p^h`$ for all $`p,h`$. These statements use no regularity of the reference label.
