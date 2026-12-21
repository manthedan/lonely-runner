# Using a short displacement

[Results](README.md) · [Local shapes](windows.md)

Fix the marked tuple of $`k`$ cosets with common direction space $`U`$, their speed intensity measures, and $`r`$ as in [the pair law](pairs.md#1-selecting-cosets). Use the covering assumption. Let $`b>0`$ bound all interval lengths from above. Let $`\gamma>0`$ be arbitrary.

## 1. A bounded region carrying almost all locations

With the compact sets from [§1 of the construction](windows.md#1-local-shapes), take

```math
D_n=n K_\infty\times (n!)^{-1}K_f.
```

These compact sets increase to $`H`$. Each probability

```math
a_{j,n}=\iint 1_{y'-y\in D_n}\,\mu_j(dy)\,\mu_j(dy')
```

tends to one. Its value is again measurable in the permitted statistics by taking finite sets of places and then a limit. We use the common bodies of the first coset and the separate translation invariance of differences. By [the recovery of volume](windows.md#3-the-absolute-volume), for some fixed $`n`$ and $`M<\infty`$ the component event

```math
\mathcal E=\{V\le M,\
a_{j,n}>1-\gamma\ (1\le j\le k)\}
```

has positive probability and can enter the pair law. In such a component, for each $`j`$ some translate $`t_j+D_n`$ has $`\mu_j`$-mass greater than $`1-\gamma`$, by averaging over its center. No common choice of translations across components is required.

## 2. Finding a displacement

For an arbitrary integer $`J\ge1`$ use [the pair law (3)](pairs.md#2-finite-sets-of-places) with the tests

```math
0<s_b-s_a<1/J,\qquad
y_b-y_a\in J^{-1}K_\infty\times K_f,\qquad \mathcal E.
```

In this formula $`a,b`$ denote two points. Use increasing finite sets of places for the location condition and pass to the decreasing limit. The finite conditions are clopen in the finite coordinates and the real boundary has zero measure for the independent pair by absolute continuity, so the hypotheses of (3) hold.

In every component, two independent locations of the first coset have positive probability to satisfy the location condition. Indeed the test region contains an open neighborhood of zero, and some open set of positive mass has all its differences in that neighborhood. Thus the expected pair count per unit root time with the three tests is positive. We can choose a component in $`\mathcal E`$ with a nonzero lattice vector arising from such a pair, so

```math
(v,\iota(v))\in\mathcal D,\qquad
0<v<1/J,\quad
\iota(v)\in J^{-1}K_\infty\times K_f. \tag{6}
```

All the fixed intensity, ergodic extension and covering conclusions still hold in the chosen component. The vector need only exist there. It need not occur as a difference at any other coset.

## 3. A probability bound

In the chosen component the expected number of points of coset $`j`$ within time $`b`$ of zero and outside $`t_j+D_n`$ in hidden space is at most $`2bc_j\gamma`$. In particular this bounds their probability of covering zero.

All points of coset $`j`$ belong to one random translate of the full lattice $`\mathcal D`$, whose law is Haar by [the coordinate construction](../prime-hidden/coordinates.md#3-a-bounded-density). Whenever a point of this coset lies in

```math
[-b,b]\times(t_j+D_n),
```

its translates by $`0,\ldots,J-1`$ times (6) are distinct points of that same lattice translate, all lying in

```math
[-b-1,b+1]\times(t_j+D_{n+1}).
```

Indeed use convexity at infinity and invariance of the finite module under addition by any integer multiple of a member of $`K_f`$. By integrating over a fundamental domain, the expected number of points of the lattice translate in the larger region equals its volume, bounded by

```math
C=2(b+1)(n+1)^{r-1}((n+1)!)^r M.
```

The probability that a point of coset $`j`$ lies in the smaller region is thus at most $`C/J`$. Taking a union bound on the selected cosets, their probability of covering zero is at most

```math
2 b\gamma\sum_j c_j+k C/J.
```

Write $`w_j`$ for the fixed weight of each coset. The expected number of intervals from the complement covering zero is $`m-\sum_j w_j`$ by the fixed intensities and stationarity. Since the line is covered, we have

```math
1\le m-\sum_j w_j+2b\gamma\sum_j c_j+k C/J.
```

The component used here may depend on $`J`$. All the quantities in this last inequality except the explicit $`J`$ are fixed as $`J\to\infty`$. Taking that limit and then $`\gamma\downarrow0`$ gives $`\sum_j w_j\le m-1`$.

As the marking sums over all eligible choices, countable exhaustion of thresholds and tuple sizes gives the bound almost surely on every finite collection of cosets in a tight class. All occupied cosets have positive rate. Their weights sum to the class weight by additivity of intensities, or by monotone convergence as the rate threshold tends to zero. This proves Theorem 2.
