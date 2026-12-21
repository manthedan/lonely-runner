# Resampling the common factor

[Main results and proof index](README.md)

Use (1), (2), the pair atom bound and the conclusions of [Divisor tests](tests.md). In this chapter $`F=\gcd(X_1,X_2,X_3)`$. For any positive integers $`u,v`$ put

```math
D(u,v)=\log_N\frac{u}{\gcd(u,v)},\qquad
d_*(u,v)=D(u,v)+D(v,u).
```

Thus $`D`$ counts the weighted prime powers of the first missing from the second, and $`d_*`$ is a metric. In particular $`d_*`$ controls the absolute difference of logarithms.

## 1. Size and approximation

Write $`\mathcal P_\kappa`$ for the powers dividing at least $`\kappa N`$ labels across the three lists, counting a shared label in each list in which it occurs. For each fixed $`\kappa>0`$ we have

```math
\sum_{q\in\mathcal P_\kappa} w_q\le 3KC/\kappa,\qquad
\mathbb E\sum_{\substack{q\mid X_i,\ q\mid X_j\\q\notin\mathcal P_\kappa}}w_q
  \le K^2 C\kappa\quad(i\ne j). \tag{7}
```

For the first estimate sum weights over the lists. For the second, for each fixed first label and power in the sum there are fewer than $`\kappa N`$ options for the other label. Apply the pair bound and sum the weights for the first label.

By (7), the negligible total weight of dropped powers and the uniform bound on exactly two successes for the good powers, we obtain

```math
\mathbb E\,D(\gcd(X_i,X_j),F)=o(1).
```

Indeed fix $`\kappa`$, sum the $`o(1)`$ probabilities with bounded total weight and then let $`\kappa`$ tend to zero.

Consequently (1) gives $`X_1,X_2\le F N^{b+o(1)}`$ with probability tending to one. The second test of (2) gives the same for the last position. For fixed $`\delta>0`$ partition the range of $`\max(X_1,X_2)`$ by the thresholds $`N^{j\delta}`$, $`0\le j\le\lceil C/\delta\rceil`$. If $`X_3>N^{2\delta}\max(X_1,X_2)`$ then a test at one of these thresholds fails except for a total probability $`o_\delta(1)`$. Taking $`\delta`$ to zero sufficiently slowly proves

```math
\max_i X_i\le F N^{b+o(1)}
  \quad\text{with probability tending to one}. \tag{8}
```

For each fixed $`\eta>0`$ all but probability $`\eta`$ of $`F`$ can be covered by a bounded number of $`d_*`$-balls of radius $`\eta`$, for all sufficiently large $`N`$. Indeed partition the triple law by a finite $`\epsilon`$-net of $`T_q`$ on good powers in $`\mathcal P_\kappa`$. Draw independent copies conditional on the same partition cell, using the original cell probabilities. The mean distance of their factors is at most

```math
2K^2 C\kappa+o(1)+ 2\epsilon\cdot 3KC/\kappa.
```

This uses (7) and the fact that each net representative agrees between copies. Choose $`\kappa`$ and then $`\epsilon`$ so the sum is below $`\eta^2`$. Taking in each cell a deterministic center with no larger mean distance and using Markov's inequality proves the assertion. The centers can be chosen among possible values of $`F`$.

## 2. A fact about binary sequences

Suppose $`(T,Y,Z)`$ are random elements of $`\{0,1\}^{\mathbb N}`$ with $`T=Y\cap Z`$ coordinatewise almost surely. Assume each of $`(T,Y)`$ and $`(T,Z)`$ has law absolutely continuous with respect to a product of two finite measures. Then **the law of $`T`$ is supported on countably many points**.

To see this, condition on $`T=t`$. Off a single null set the two conditional marginals have densities $`f_t,g_t`$ with respect to the two fixed second-factor measures, say $`\nu,\omega`$. This follows by normalizing the joint densities on the sections of positive finite mass. Also $`Y\cap Z=t`$ almost surely in this conditional law.

For distinct such values $`t,t'`$ choose a coordinate where they differ. Under the conditioning with bit one, both $`Y,Z`$ have that bit one. Under the conditioning with bit zero, at most one of them does. Testing the two densities on their respective events of having bit one therefore gives

```math
\|f_t-f_{t'}\|_{L^1(\nu)}+\|g_t-g_{t'}\|_{L^1(\omega)}\ge1.
```

These $`L^1`$ spaces are separable by approximation by cylinder functions, so only countably many different values of $`t`$ can occur off the null set. The proof uses no conditional independence of $`Y,Z`$.

## 3. Conditional resampling

Fix a position $`i`$ and draw a second copy of the triple independently conditional on $`X_i`$, retaining that label. Write $`F'`$ for its factor. We prove that if

```math
\mathbb E\,d_*(F,F')=o(1), \tag{9}
```

then on a subsequence there are deterministic $`b_N\le N^C`$ and events $`E_N`$ of probability bounded below such that

```math
\mathbb E[d_*(F,b_N)\mid E_N]=o(1). \tag{10}
```

In the box case (9) holds given a position other than the box. Indeed the conditional disagreement conclusion of [Divisor tests §3](tests.md#3-the-box), summed on $`\mathcal P_\kappa`$ and combined with (7), proves (9) on letting $`\kappa`$ decrease.

Under (9), the sum over all powers of $`w_q`$ times the disagreement probability of $`T_q`$ and its copy tends to zero. Drop further powers of total weight $`o(1)`$ so these disagreements are uniformly $`o(1)`$ on the remaining good powers. For them put

```math
t_q(X_i)=1_{\{\Pr(T_q=1\mid X_i)>1/2\}}.
```

The probability $`t_q(X_i)\ne T_q`$ is uniformly $`o(1)`$ since $`\min(u,1-u)\le2u(1-u)`$.

Choose, for each integer $`s\ge1`$, a $`1/s`$-net among the remaining good powers. Their sizes are bounded in terms of $`s`$, and we can fill unused slots with tests identically zero. Record countable binary vectors using all these slots, one vector $`T`$ of $`t_q(X_i)`$, and vectors $`Y,Z`$ of the corresponding indicators of divisibility on the other two labels. Use zero in all three vectors at unused slots.

Pass to joint weak limits, also taking limits of the separate images of counting measure divided by $`N`$ under the three maps. The pair bounds give domination by $`K`$ times the products of these finite measures, by testing continuous functions. In the limit $`T=Y\cap Z`$ almost surely, by goodness and the approximation by $`t_q`$. By §2 there is an atom $`t`$ of the limiting $`T`$, of probability $`a>0`$.

Take $`E_N`$ to be agreement of $`T`$ with $`t`$ through $`s_N`$ nets, with $`s_N\to\infty`$ sufficiently slowly that $`\Pr(E_N)\to a`$. This is possible by convergence on every fixed cylinder. Draw two independent triples given $`E_N`$. For a good retained power $`q`$ and any fixed $`s\le s_N`$, the $`T_q`$ of the two triples disagree with conditional probability at most

```math
2(1/s+o(1))/\Pr(E_N)
```

by comparison to the same net representative and its recorded $`t_q`$ function in that slot. Use (7) at cost $`2K^2 C\kappa/\Pr(E_N)`$ for the tail. Summing the disagreement bound on $`\mathcal P_\kappa`$ and accounting for dropped powers gives conditional expected distance tending to zero, by letting $`s`$ grow at fixed $`\kappa`$ and then letting $`\kappa`$ tend to zero. Choose $`b_N`$ from one copy to obtain (10).
