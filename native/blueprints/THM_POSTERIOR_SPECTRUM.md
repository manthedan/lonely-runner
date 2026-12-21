# THM_POSTERIOR_SPECTRUM

[THM_POSTERIOR_SPECTRUM](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses LEM_CHART_SPECTRUM, THM_SPARSE_POSTERIOR].** Take the split of an almost cover in [Sparse Posterior](THM_SPARSE_POSTERIOR.md) Step 1 with chart step $`g`$, chart miss $`p>0`$ and complementary miss $`\gamma>0`$. Fix $`d\ge1`$, $`\alpha>0`$, $`H>0`$. On a further extraction there exist $`d`$ mutually disjoint deterministic sublists of the complement of total size $`\le\alpha N`$, and a real score $`T_{i,N}\in[-1,1]`$ for each, using only that sublist. Each score is a fixed function of finitely many binary miss bits on nested parts of its sublist at earlier probes (2) there. All used speeds have $`v/(gN)`$ bounded below away from zero. Take Fourier coefficients at integral frequencies over any common integral period in $`t`$.

   There are positive constants $`c,C`$ depending only on $`p,\gamma`$ and a common set $`\mathcal L_N`$ of positive products $`\ell=u h`$, $`N<u,h<2N`$, with

```math
\sum_{\ell\in\mathcal L_N} c_{\ell,N}^2\ge c,\qquad
|c_{\ell,N}|\ge c/N,\qquad
c\le\Re\frac{\widehat T_{i,N}(g\ell)}{c_{\ell,N}}
  \le \left|\frac{\widehat T_{i,N}(g\ell)}{c_{\ell,N}}\right|\le C \tag{1}
```

for every observer and every $`\ell\in\mathcal L_N`$, using the **same explicit coefficients** of [Chart Spectrum](LEM_CHART_SPECTRUM.md) (3)–(4). For a sufficiently slowly growing $`X_N\to\infty`$ and $`L_N=\sum_{p'\le X_N,\ p'\ {\mathrm{prime}}}1/p'`$ one may require uniformly on this set

```math
\#\{p'\le X_N:p'\ {\mathrm{prime}},\ p'\mid\ell\}
  =(2+o(1))L_N,\qquad
N^{2-o(1)}\le|\mathcal L_N|
  \le 4N^2\exp(-(2\log 2-1-o(1))L_N). \tag{2}
```

The same assertion permits using only the primes from any prescribed set of divergent reciprocal sum, including in the definition of $`L_N`$.

2. **Step 2 [uses THM_SPARSE_POSTERIOR, THM_ADELIC_POSTERIOR].** Use $`M_Y`$, $`S`$, $`Y`$ of Sparse Posterior Steps 2 and 6, and let $`P_Y`$ be the conditional probability of $`\bar A`$ given $`Y`$. Recall $`S`$ denotes a miss of the slow labels, and $`M_Y`$ includes the restriction to $`S=1`$. For every real centered bounded sign-class observable $`f`$ we have

```math
\mathbb E[f(\bar A) M_Y f]
  =\mathbb E[f(\bar A)^2]\ \mathbb E\sum_a P_Y(\{a\}) M_Y(\{a\}). \tag{3}
```

Indeed sample two copies given $`Y`$ as in Sparse Posterior Step 6, requiring $`S=1`$ only in the second copy. On unequal sign classes the reweighted chart law is product. On equal ones the common class has original law by shear ergodicity and absolute continuity. This gives (3).

   Choose $`m`$ so $`(1-p)^{m+1}<\gamma/2`$. On a complement miss the non-slow labels miss, and the slow restriction in the definition of $`M_Y`$ includes the actual frame. By Sparse Posterior Step 7 the expected sum of the top $`m`$ masses of $`M_Y`$ is at least $`\gamma/2`$. Since $`M_Y\le P_Y`$, Cauchy gives a lower bound

```math
\mathbb E\sum_a P_Y(\{a\})M_Y(\{a\})\ge\gamma^2/(4m).
```

Take $`f=F/\max(1,\|F\|_\infty)`$ with $`F`$ from Chart Spectrum. Thus for $`Z=M_Y f`$ we have $`\mathbb E[FZ]\ge a_0>0`$, depending only on the two miss limits and the fixed test, with $`|Z|\le1`$.

3. **Step 3 [uses 2, THM_SPARSE_POSTERIOR].** We detail two adjustments to Sparse Posterior Steps 8–11. First, use the real-valued $`Z`$ above, which generates a zero-entropy factor under each of the block shifts there. Given any target error $`\eta>0`$, approximate $`Z`$ in $`L^2`$ by a $`[-1,1]`$-valued function $`Z^0`$ of a finite cylinder $`J`$ of $`Y`$. Make the same approximation with the trimmed labels of Sparse Posterior Step 4 at an additional arbitrarily small error. Use the blocks $`J_j`$ from that step. For each observer, keep labels independently at a small positive rate $`\theta`$ with $`d\theta<\min(\alpha,1)`$, using mutually exclusive allocations across observers. On its own labels also use independent uniform priorities, fixed for that label at all probes.

   Second, on a block disclose only **binary misses** at each probe for the observer's labels of priority $`\le r`$ for all rational $`0<r\le1`$. For fixed $`r`$ the unconditional retention rate for a given observer is $`\theta r`$. Given the unthinned limit the block channels are independent as in Sparse Posterior Step 10. They are well-defined on the vector of counts of distinct labels by incidence pattern. Use only finitely many priority thresholds at first. For one observer let $`B_j`$ be that finite binary record at block $`j`$, so $`B_0`$ is conditionally independent of $`Z`$ given the past $`B_{j<0}`$ by [Posterior](THM_ADELIC_POSTERIOR.md) Step 8. By increasing the finite threshold lists and taking conditional expectation limits, this remains true for the entire countable record.

4. **Step 4 [uses 3].** Fix any subset of the probes in $`J`$. For the unthinned number $`R`$ of distinct labels on the trimmed list hitting at least one of them, the conditional probability of observing only misses there at threshold $`r`$ equals $`(1-\theta r)^R`$ given the underlying data and earlier channel outputs. Conditional independence in Step 3 therefore gives the same conditional generating function of $`R`$ given the noisy past with and without $`Z`$, at all the indicated arguments. Analyticity gives equality at zero. This applies to every subset, hence the whole unthinned gap vector on the trimmed block is conditionally independent of $`Z`$ given the noisy past by inclusion-exclusion.

   As a result the noisy past alone approximates $`Z`$ in $`L^2`$ to any prescribed accuracy by making the Step 3 errors sufficiently small, by conditional expectation contraction. Finite cylinders on the past and a finite number of priorities suffice, and the scores may be clipped to $`[-1,1]`$. All probes there have lead beyond $`H`$.

5. **Step 5 [uses 2–4].** Transfer the $`L^2`$ comparisons to the finite lists using $`Z^0_N`$, the same cylinder function on the untrimmed $`Y`$ data as $`Z^0`$. Take errors small relative to $`\eta`$ and $`d`$. The expected sum over the $`d`$ observers of squared errors against $`Z^0_N`$ can then be made $`<\eta/2`$. Since the total sample cap fails with probability tending to zero, choose a deterministic realization of allocation and priorities at each late index giving

```math
\sum_i\|T_{i,N}-Z_N^0\|_2^2<\eta,\qquad
\langle Z_N^0,F_N\rangle>a_0/2. \tag{4}
```

The second assertion holds independently of the realization by the initial cylinder approximation, ordinary chart convergence and boundedness. The priorities used by each score specify nested deterministic sublists. All norms here are in time, and each function uses a common fixed integral period since the slopes of the clocks are fixed rational numbers.

6. **Step 6 [uses 4,5, LEM_CHART_SPECTRUM].** Work on positive frequencies with $`c_{\ell,N}\ne0`$, using weight $`c_{\ell,N}^2`$, of total $`M_N\to M>0`$. Put $`z_\ell=\widehat Z_N^0(g\ell)/c_{\ell,N}`$. By (4), Parseval and reality,

```math
\sum c_{\ell,N}^2\Re z_\ell>a_0/4,\qquad
\sum c_{\ell,N}^2|z_\ell|^2\le1.
```

Thus the set $`\Re z_\ell\ge 2c_0`$, $`|z_\ell|\le C_0`$ has weight at least $`b_0>0`$ depending only on the two miss limits and the fixed transform. Indeed first discard the low real parts at upper cost $`2c_0 M_N`$ in the first inequality, then the large moduli at cost at most $`1/C_0`$. By (4) the set where any score ratio differs from $`z_\ell`$ by more than $`c_0`$ has weight at most $`\eta/c_0^2`$. Take $`\eta`$ sufficiently small. Deleting $`|c_{\ell,N}|<c_1/N`$ costs at most $`4c_1^2`$. This leaves uniform room in (1).

7. **Step 7 [uses 6].** Choose $`X_N\to\infty`$ sufficiently slowly to transfer Chart Spectrum (2) at the selected prime cutoffs. Delete frequencies with $`|\omega-2L_N|> L_N^{3/4}`$. This costs $`o(1)`$ in the squared weights. The maximum coefficient bound gives the lower cardinality estimate. For the upper one, expansion over squarefree divisors gives

```math
\sum_{\ell\le4N^2} 2^{\omega(\ell)}
  \le 4N^2\prod_{p'\in\mathcal P}(1+1/p')
  \le 4N^2 e^{L_N}.
```

This proves (2) and the result. It gives a common spectral obstruction for the disjoint observers, without ruling out that obstruction or treating an almost cover with no chart of positive mass.
