# Concentration across arbitrarily many large primes

[Statement and proof index](README.md)

## 1. The assertion

Keep the model, gate $`V`$, choice $`b(C)`$ of a designated eligible label on $`U`$ and the finite restriction to $`I\times U`$ from [the comparison at one prime](levels.md).

**Proposition.** If the negative part of $`\Delta`$ is nonzero then some finite-measure set $`W`$ of labels with $`\rho(W)>0`$ and some integer levels $`(d_l)_l`$ have the following property. For every sequence of finite prime sets $`T`$,

```math
\sum_{l\in T}\frac1l\to0
  \quad\Longrightarrow\quad
\rho\{b\in W:v_l(b)\ne d_l\text{ for some }l\in T\}\to0. \tag{1}
```

Moreover, for every $`\epsilon>0`$ one can omit at most $`\epsilon`$ measure from $`W`$ to obtain a single $`W'`$ with

```math
\rho\{b\in W':v_l(b)\ne d_l\}
  \le C_\epsilon/l\quad(l\text{ prime}). \tag{2}
```

The constants in (2) may depend on the model and the chosen set.

## 2. A comparison to the matched profile

For the moment allow arbitrary levels $`d_l`$. Write $`E_T`$ for the labels meeting these levels at every $`l\in T`$. We claim

```math
|\Delta|\{(s,C),(t,C')\in I\times U:
b(C)\in E_T,\ b(C')\notin E_T\}\longrightarrow0 \tag{3}
```

whenever $`\delta_T=\sum_{l\in T}1/l\to0`$.

Take fixed bounded cylinder tests $`f,g`$ on $`I\times U`$. As in [the one-prime proof](levels.md#2-mismatch-at-one-prime) one may work on a larger fixed root window if needed. In this case the designation still uses $`V`$, whereas the estimates for mixed roots and the auxiliary tests use the larger window. For large enough indices all primes in $`T`$ avoid the fixed window denominators and all observed residue moduli. The mass of clusters with some mixed level in $`T`$ is $`O(\delta_T)`$ by the first moment argument of [the one-prime proof](levels.md#2-mismatch-at-one-prime). All such exceptional marks cost $`O(\sqrt{\delta_T})`$ against $`|\Delta|`$ in either coordinate on the finite window.

For the first variable replace $`f\mathbf1_{\{b(C)\in E_T\}}`$ by $`F`$, the same test read only on eligible roots with labels in $`E_T`$. Except at a mixed cluster there is no error. For every $`l\in T`$, $`F`$ is invariant under the shears for

```math
H_l=l^{-d_l}\mathbb Z_l,
```

and supported on $`\lambda_l\in H_l`$. Invariance uses the fact that all the roots being read have that level, whether or not originally eligible.

For the second variable split the complement of $`E_T`$ into two kinds.

### 2.1. A common coordinate outside the expected ball

Order $`T`$ arbitrarily. On clusters with $`\lambda_l\notin H_l`$ for some $`l`$, every eligible root has level above $`d_l`$ at that prime. Such a cluster therefore has $`b(C')\notin E_T`$. Split the corresponding part of $`g`$ into disjoint tests $`g_l`$ by the first such $`l`$. Let $`G_l`$ impose the earlier conditions $`\lambda_q\in H_q`$, $`q`$ before $`l`$, and read $`g`$ using only eligible roots of level **above** $`d_l`$ at $`l`$, with no condition at $`\lambda_l`$ itself. Thus

```math
g_l=G_l\mathbf1_{\{\lambda_l\notin H_l\}}.
```

All tests vanish on an empty eligible mark. The enlarged observation in $`G_l`$ is invariant under shears by $`H_l^+=l^{-1}H_l`$, since every read tag has valuation at least $`d_l+1`$.

By Haar averaging on the $`l`$ cosets of $`H_l`$ in $`H_l^+`$,

```math
\|G_l\mathbf1_{\{\lambda_l\in H_l\}}\|_2^2\le l^{-1}\|G_l\|_2^2,\qquad
\|G_l\|_2^2\le (1-1/l)^{-1}\|g_l\|_2^2.
```

The projection onto this same shear invariance has norm $`l^{-1/2}\|F\|_2`$ on $`F`$, by disjoint supports of its translates. Hence

```math
|\Delta(F,g_l)|\le 2l^{-1/2}\|F\|_2\|G_l\|_2.
```

This uses the projected test for $`G_l`$ and the ordinary operator bound for the omitted inner ball. Summing by Cauchy–Schwarz and disjointness of the $`g_l`$ gives $`O(\sqrt{\delta_T})`$.

### 2.2. All common coordinates in the expected balls

If the designated label has a level above $`d_l`$ for some $`l`$ in this case, the designated root has $`a_l\in l\mathbb Z_l`$. By the raw intensity bound the union over $`l\in T`$ costs $`O(\delta_T)`$ in intensity and $`O(\sqrt{\delta_T})`$ in total variation.

Otherwise, a mismatching designation has level below $`d_l`$ for some $`l`$. Split these remaining tests disjointly by a first such $`l`$, calling the parts $`h_l`$. Each is supported on $`\lambda_l\in lH_l`$, by integrality of the designated finite coordinate and the lower tag valuation. Averaging $`h_l`$ over $`H_l`$ has norm at most $`l^{-1/2}\|h_l\|_2`$. Indeed one may first average over $`lH_l`$ and then average the $`l`$ disjoint translates. Since $`F`$ is already invariant under $`H_l`$, shear commutation gives

```math
|\Delta(F,h_l)|\le l^{-1/2}\|F\|_2\|h_l\|_2.
```

Again the total is $`O(\sqrt{\delta_T})`$. The sets defining $`h_l`$ need no additional invariances.

This proves convergence against every fixed cylinder product. As in [the one-prime proof](levels.md#2-mismatch-at-one-prime) take fixed finite sums approximating the sign of $`\Delta`$ in $`L^1(|\Delta|)`$ on the compact observation. This proves (3), with no dependence on a bound for the cardinalities of $`T`$.

## 3. Getting a common set of labels

Use the positive density $`h`$ and row set $`W`$ of [the row comparison](levels.md#3-consequence-of-a-negative-part) from the nonzero negative part. By the single-prime proof, for every sufficiently large $`l`$ there is a unique level $`d_l`$ taken on more than half of $`W`$ and

```math
\rho\{b\in W:v_l(b)\ne d_l\}\to0.
```

Use arbitrary levels at the remaining primes. Applying (3) in both orders gives

```math
\int h(b,b')\,|\mathbf1_{E_T}(b)-\mathbf1_{E_T}(b')|
\,d\rho(b)d\rho(b')\longrightarrow0.
```

By the same overlapping-row inequality as in that chapter, this implies

```math
\rho(W\cap E_T)\rho(W\setminus E_T)\to0.
```

If the conclusion (1) failed on a sequence of sets $`T`$, take a sufficiently small fixed $`\alpha>0`$ and shorten each set to a first prefix on which $`\rho(W\setminus E_T)\ge\alpha`$. Along a violating subsequence these prefixes exist. The overshoot tends to zero by the single-prime result since the smallest prime tends to infinity. Their reciprocal sums still tend to zero, a contradiction for $`\alpha<\rho(W)`$. This proves (1).

## 4. One set for all the bounds

For nonnegative finite arrays $`(a_l)`$ with $`\sum_l a_l/l\to0`$, (1) implies

```math
\sum_l a_l\mathbf1_{\{v_l(b)\ne d_l\}}\to0
  \qquad\text{in measure on } W. \tag{4}
```

Indeed sample primes independently with probabilities $`1-e^{-a_l}`$. The expected reciprocal sum tends to zero, so by (1) the expected measure hit by the mismatches tends to zero as well. This follows directly by first bounding the reciprocal sum by a fixed small threshold and applying Markov on its complement. The hit probability at $`b`$ is one minus the exponential of the negative sum in (4).

For a fixed $`\epsilon>0`$, there is a finite $`M`$ such that for every finitely supported probability vector $`(z_l)`$,

```math
\sum_l z_l l\mathbf1_{\{v_l(b)\ne d_l\}}\le M
  \quad\text{outside }\epsilon/2\text{ measure in }W.
```

Otherwise divide a violating sequence of such tests by increasing thresholds and use (4). For a finite set of columns $`l`$, this statement gives one integrable function $`0\le w\le1`$ on $`W`$ with

```math
\int_W (1-w)\,d\rho\le\epsilon/2,\quad
\int_W w(b) l\mathbf1_{\{v_l(b)\ne d_l\}}\,d\rho
  \le M\rho(W)\quad\text{for every column}.
```

In fact average $`w`$ on the finite partition by the mismatch bits. On this finite cube the allowed weights form a compact convex set. If the resulting vectors of column integrals missed the box of upper bounds, separation would give a nonnegative normal vector, which after normalization is one of the tested probability vectors. But for this vector the indicator of the set where the display with $`M`$ holds is feasible. This is a contradiction. See also [the weighting argument for retained bands](../retained-bands/weights.md).

Take limits over an increasing exhaustion of the columns. For instance bounded functions $`0\le w\le1`$ have a weakly convergent subsequence in $`L^2(W,\rho)`$, and the inequalities and pointwise bounds pass to the weak limit. The set $`W'=\{w\ge1/2\}`$ now gives (2), including the measure bound by integration.

One consequence is that on the roots of $`W'`$ in any fixed compact window, almost surely only finitely many primes have **both** a mismatching tag and a divisible finite coordinate. This follows by the raw intensity bound and $`\sum_l C_\epsilon/l^2<\infty`$. This does not assert that a label has only finitely many mismatching tags.

## 5. Partition of the labels

Call a finite positive label-measure set controlled if there are levels $`d_l`$ and a finite constant $`C`$ for which (2) holds on that set. These sets are hereditary under restriction to positive measure. A countable disjoint union of controlled sets can be chosen such that its complement contains no positive controlled set. For example use a probability equivalent to the sigma-finite measure, take unions approaching the supremum over countable such unions, then make the resulting countable union disjoint. Any null leftover can be placed in the complement. On projection to this complement the signed measure $`\Delta`$ from [the covariance construction](covariance.md) must be nonnegative, since otherwise the proposition with $`\epsilon<\rho(W)`$ would supply a further positive controlled set. We will use [two prime coordinates](shells.md) there. On each controlled set the proof continues with [shear projections](projections.md).
