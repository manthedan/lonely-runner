# A first moment for lists of integral vectors

[Main results and proof index](README.md)

## 1. Statement

Take $`G=\mathbb T_m^d`$ as in [the block formula](blocks.md#1-phases-and-proportional-rows). Let $`W`$ consist of at most $`N`$ distinct nonzero integral rows. Orient rows so that the last nonzero entry is positive. We exclude simultaneous use of $`v`$ and $`-v`$ in the list. Reversing a row just requires reflecting the corresponding interval in the definition below.

On each rational line write the rows as $`v=b w`$, with $`w`$ the primitive integral row of this orientation and $`b`$ a positive integer. At rational centers $`n/b`$ of the scalar variable $`w x`$ retain the smallest $`b`$ giving that center. The election is within $`W`$ or within a prescribed finite containing list with the same convention. Write $`\omega_v`$ for the fraction of its centers retained at $`v`$. Use the resulting masks also after interval restrictions. Let $`X`$ count retained hits from $`W`$ with

```math
N(v x-n)\in I_v\subseteq[-L,L]
```

for arbitrary deterministic intervals and fixed $`L`$, allowing empty intervals. We use real lifts and uniform $`x\in G`$, so

```math
\mu=\mathbb E X=\frac1N\sum_{v\in W}\omega_v |I_v|.
```

Distinct directions give independent pairs of scalar variables, and the [distinct-center bound](../progressions/external.md#1-reducing-to-a-conditional-prime-step) on each line controls the remaining pairs upon enlarging to the full symmetric window. Thus $`\mathbb E X^2=O_L(1)`$.

For a row $`u`$ and fixed $`C\ge1`$ put

```math
D_u(C)=\{v\in W:v=a u,\ a\in\mathbb Q,\
|a|\le CN,\ \operatorname{den}(a)\le C\}.
```

Let $`B_N`$ be a product of finitely many marked grid tests at rows $`u_i`$ and phases $`\alpha_i`$. We impose only the following condition for each $`i`$, every fixed $`C`$ and every fixed positive integer $`\ell`$:

```math
\mathbf1_{\{N^2\|\ell\alpha_i\|\le C\}}\,
  \frac1N\sum_{v\in D_{u_i}(C)}\omega_v |I_v|
  \longrightarrow0. \tag{11}
```

**Theorem.** Under (11) we have

```math
\mathbb E(X-\mu)B_N=o(1). \tag{12}
```

For instance this holds without any restriction on $`W`$ if each observed phase escapes every fixed rational at scale $`N^{-2}`$. At zero phases the restriction concerns only the retained mass on bounded rational multiples of the individual rows through linear size. The dimension, the rows and the containing list have no size bounds.

## 2. Removing small costs and specializing

Work by extraction. As in [the grouping argument](blocks.md#3-combining-comparable-steps-on-the-circle), taking phase representatives in $`[0,m)`$, for each $`i`$ we may arrange either $`N^2\|\ell\alpha_i\|\to\infty`$ for every fixed positive integer $`\ell`$, or

```math
\alpha_i=\gamma_i+e_{i,N}/N^2,\qquad
\gamma_i\in\mathbb Q,\quad e_{i,N}\text{ convergent}.
```

Call the latter phases aligned. For them (11) implies that the total expected count from $`D_{u_i}(C)`$ is $`o(1)`$ for each fixed $`C`$ by increasing $`C`$ in that hypothesis. Remove the union of these sets from $`W`$ with $`C`$ growing sufficiently slowly, preserving the original election using the containing list. This changes each side of the first moment comparison by $`o(1)`$.

By [restriction to one circle](blocks.md#2-restriction-to-one-circle) specialize at each $`N`$ to approximate the product means, the count mean and the weighted mean to within $`1/N`$. This is possible since each count summand is a bounded scalar test of $`w x`$ on its line. Choose $`A`$ there large enough that all oriented rows become positive speeds, including the containing list. For every two formerly nonproportional rows among all rows in use require their new reduced ratio to have height greater than

```math
H=(N+1+|\widetilde W|)^4,
```

where $`\widetilde W`$ is the containing list. This ensures distinctness of the new speeds. Orient the observed grids by reflection if needed. The condition of having no remaining labels in any fixed $`D_{u_i}(C)`$ eventually for aligned phases is preserved, since any new eligible ratio would have height at most $`CN+C`$.

On each former rational line the specialization multiplies all the integers $`b`$ by the same positive integer $`w c`$ in the notation of that restriction. Thus election within the former line has exactly its old mask on $`n`$. Indeed a label $`b'`$ from the same line has this center precisely if $`b\mid b'n`$. The full scalar election can only delete more intervals. At a pair of new speeds $`v',v''`$ from different former lines, the interval removed at a shared center comes from the larger speed. Their total possible removed length per period is bounded by

```math
\frac{2L}{N}\frac{\gcd(v',v'')}{\max(v',v'')}
  \le\frac{2L}{NH}.
```

Summing over the containing list gives $`o(1)`$. These changes are negligible against bounded tests, so it suffices to prove (12) on the circle with the scalar election.

## 3. The two types of phase

We use the [external first moment](../grid-remainder/moment.md#1-setup) and the argument of [Keeping the grid tests at several times](../grid-remainder/shifts.md). We detail the extension from the shifted hit events there to general chart observations.

On the circle write $`B_N=D_N H_N`$, using the aligned phases for $`D_N`$ and the other phases for $`H_N`$. Pass to fixed or escaping step ratios as in [the grouping argument](blocks.md#3-combining-comparable-steps-on-the-circle). Within each fixed ratio class among the aligned terms, merge them on the common step $`h`$ with phase zero using that argument. For each fixed $`C`$, any remaining hit label in $`D_h(C)`$ would belong to $`D_{u_i}(C')`$ for an aligned member of that class and some fixed $`C'`$, since $`u_i`$ is a fixed multiple of $`h`$. Therefore none remains eventually. The external first moment applies to the merged grids and gives

```math
\mathbb E(X-\mu)D_N=o(1).
```

Errors from bounded chart approximation in mean square are admissible by the second moment of $`X`$. Also $`D_N,H_N`$ satisfy block independence, since nonalignment persists on multiplication by any fixed nonzero integer and addition of an aligned phase. Thus it remains to show

```math
\mathbb E X(t)D_N(t)(H_N(t)-\mathbb E H_N)=o(1). \tag{13}
```

Write $`g_i`$ for the positive scalar steps. At prime $`p`$ the tests at $`pt`$ simply have steps $`p g_i`$ and the same phases. Extract further so that every fixed integral combination of the phases is aligned or escapes, using a diagonal subsequence. Except for finitely many primes, the blocks $`H_N(pt)`$ at different primes are asymptotically independent of one another and jointly of all the $`D_N(pt)`$ at those primes, in every fixed finite family. Indeed in [block independence](blocks.md#1-phases-and-proportional-rows), a cross-comparison for two nonaligned indices of fixed ratio $`g_i/g_j=a/b`$ could fail only if

```math
b q\alpha_i-a p\alpha_j
```

is aligned for two different primes $`p,q`$. Dividing the step coefficients by their gcd is immaterial. Two such ordered pairs with distinct ratios would force $`\alpha_i,\alpha_j`$ both aligned, by solving the two linear equations. Thus we need omit at most one ordered pair per index pair. The comparison against any aligned test is automatic. Escaping step ratios still escape after scaling by fixed primes. Applying the block formula to products and their powers with conjugates proves the claimed joint independence in the limit.

For completeness apply the [prime identity](../progressions/external.md#1-reducing-to-a-conditional-prime-step) to (13), omitting the indicated finite set. Work at time modulo $`N!`$ with the same means as on $`\mathbb T_m`$. Write $`X_p`$ for the retained count with intervals $`I_v/p`$ and let $`H(P)`$ be the sum of $`1/p`$ over the remaining primes through $`P`$. Then the left side of (13) equals

```math
\frac{1}{H(P)}
\sum_{p\le P}\mathbb E X_p(t)D_N(pt)(H_N(pt)-\mathbb E H_N)
  +O_L(H(P)^{-1/2}),
```

with fixed test bounds implicit. The extension to the intervals $`I_v`$ is the same [indexed form of the identity](../ray-colors/primes.md#3-applying-the-bound-at-one-hit).

On a fixed dyadic block $`[Q,2Q)`$ the maximum of absolute partial sums of

```math
D_N(pt)(H_N(pt)-\mathbb E H_N)
```

has fourth norm $`O(\sqrt Q)`$ in upper limit. Indeed these are bounded independent centered summands in any joint limit conditional on all $`D`$ terms. The mean at $`pt`$ is unchanged since the tests have common period $`m`$. Use the fourth moment expansion and the martingale maximal inequality. The enclosing count with symmetric scaled radius $`L/Q`$ has $`4/3`$ norm $`O_L(Q^{-3/4})`$ by integrality and its second moment bound $`O_L(1/Q)`$. Each enclosing hit contributes for an interval of primes in the block. Thus the upper limit of the absolute block contribution before dividing by $`H(P)`$ is $`O_L(Q^{-1/4})`$ by Hölder. This sums over dyadic blocks. First send $`N\to\infty`$ at each fixed $`P`$, then $`P\to\infty`$. This proves (13), and hence (12).
