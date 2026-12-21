# Agreements belonging to a rational line

[Results](README.md) · [Fresh choices](fresh.md) · [Comparison](comparison.md)

## 1. Pair measures and transport

On one positive piece take the measure $`\nu`$ counting ordered pairs of distinct points in $`Z`$ in the ordinary cell, together with the ordered sample and width, in $`\langle\cdot\rangle`$. Keep the data on the original ordered extension in [Mixed Neighbors](../mixed-neighbors/measure.md#1-a-restricted-measure), including charts, after forgetting the extra bases and frames. The projected restriction has a bounded density $`e`$ with the invariances there. Exhaust this measure space by bounds on both times and on $`|\log h|`$. The pair measure on each such box is finite. We will also work on the extension with frames when using the law of directions. Weak limits against bounded tests for functions of the projected variables alone also hold against bounded tests on the extension, by conditional expectation.

Write $`a=z_y-z_x`$ for the finite displacement of the pair. Write $`p\mid a`$ when $`a\in pK`$. Use the exchange at $`p\mid a`$ with $`q`$ a different prime, both outside the fixed exceptional list $`S`$ of [the joint measure](../mixed-neighbors/measure.md#1-a-restricted-measure). First subtract the root's residue $`j`$ supported at $`p`$ alone, multiply positions and width by $`t=q/p`$, and add a new residue $`j'`$ supported at $`q`$ alone. Thus $`a'=t a`$. With the two residues fixed, this is a measure-preserving bijection of the pair measures restricted to the respective common residues. Indeed on the sample and width it preserves the projected measure. Both endpoints correspond exactly on these restrictions.

A line index $`u`$ consists of a retained index $`i`$ and a rational line through the origin in its lattice. Use a measurable enumeration and identify the two signs of the primitive generator $`v_u`$. These lines are intrinsic in the retained rational spaces, using physical coordinates, which are injective there. Write

```math
H_l(u)=1_{\{v_u\bmod l\ \text{belongs to the hyperplane at }l\}},
```

with value zero if the direction is undefined. The rational lines transport bijectively under every exchange. Use the common rational identifications in [Real Flags](../real-flags/local.md#1-definitions-in-one-coset) and [Finite Neighbors](../finite-neighbors/frames.md#1-the-frame-data), including the chart convention of [Mixed Neighbors §4](../mixed-neighbors/measure.md#4-several-changes-of-coordinates).

For each $`l`$ take the invariant user list $`J_l`$ for the real factors, with $`l`$ itself adjoined. Its size is bounded by a constant $`C`$ for this piece. For a fixed exchange and transported line $`u'`$,

```math
H'_l(u')=H_l(u)\qquad(p,q\notin J_l). \tag{4}
```

Indeed at such places the lattice modules and hyperplanes are transported by the common scaling in rational coordinates. The primitive generators span the corresponding local lines and can differ in these coordinates only by a local unit. Here the translations at the exchange are in $`K`$. This proof uses no estimate on the change of basis at the other places.

## 2. A weak limit

For any sequence $`N\to\infty`$ take a further subsequence on which the functions

```math
D_N(u)=\frac1{A_N}\sum_{\substack{l\in\mathcal P_N\\l\mid a}} H_l(u),
  \qquad
F_N(p)=\frac1{A_N}\sum_{\substack{l\in\mathcal P_N\\l\mid a}}
1_{\{p\in J_l\}}
```

have simultaneous weak limits $`\rho_u,\eta_p`$ in $`L^2`$ on each box of $`\nu`$. This follows by countability and the strong $`L^2`$ convergence to one of $`A_N^{-1}\sum_{l\in\mathcal P_N,l\mid a}1`$ there. Indeed the displacement has bounded density against Haar on $`K`$ on each box by pair domination, and the variance under Haar is $`O(1/A_N)`$ by independent residues.

These limits satisfy almost everywhere

```math
\rho_u,\eta_p\ge0,\qquad \sum_u\rho_u\le1,\qquad
\sum_p\eta_p\le C. \tag{5}
```

For the line sum, any fixed finite initial segment of the enumeration has at most one positive $`H_l`$ for all sufficiently large $`l`$, almost surely. This is [Sharp Lines, Fractions §1](../sharp-lines/fractions.md#1-the-possible-exception) applied to the vectors on those lines with defaults allowed. It holds also for $`\nu`$ since the pair count is finite in each box. Thus the positive excess over the same sum without the line tests disappears in $`L^1`$ by uniform integrability. Take the weak limits on each finite segment. The second sum follows directly from the bound on the list sizes.

For every exchange on its common-residue domain, (4) implies

```math
|\rho'_{u'}-\rho_u|\le \eta_p+\eta_q. \tag{6}
```

Indeed $`l\mid a`$ is unchanged off $`p,q`$. On each fixed branch split into measurable pieces fixing the source and target enumeration indices. The bijection of §1 sends each bounded box inside another, so taking weak limits on any such piece is valid. Countability permits all these assertions simultaneously.

We also use

```math
G_N(u)=\frac1{A_N}\sum_{l\in\mathcal P_N}H_l(u).
```

For every index $`u`$ this tends to one in measure on each box. To see this first work on samples and widths alone. With defaults this is the independent hyperplane calculation in [Sharp Lines, Fractions §3](../sharp-lines/fractions.md#3-the-reverse-test), for lines enumerated from the ordinary lattices. One can use any other enumeration by truncation. For the lower bound, omissions at undefined directions have mean $`o(1)`$ for a fixed such indexed line. Indeed given the base and ordinary lattices the mean inclusion probability at each prime before omission is at most $`1/l`$, the domains are observed in the base, and [Real Flags, Theorem 1](../real-flags/README.md#1-real-frames) gives vanishing harmonic probability of omission, also on the restricted width ranges by domination. Convergence in measure passes to each box of $`\nu`$ by absolute continuity.

## 3. Positive agreement forces full agreement

We claim

```math
\rho_u\in\{0,1\}. \tag{7}
```

Fix one enumeration index and a box. On the event $`\rho_u\ge c>0`$ count exchanges with weights

```math
\frac{1}{A_N} 1_{\{p\mid a\}} a_{pq},
  \qquad p\in\mathcal P_N,\qquad p<q\le 2p, \tag{8}
```

where $`a_{pq}`$ gives the uniform law of these primes $`q`$. Average also over uniform $`j'`$. The total cost of the condition $`H_p(u)=0`$ in this measure tends on the chosen subsequence to

```math
\int_{\rho_u\ge c}(1-\rho_u)\,d\nu
```

on the box. We show that this cost tends to zero.

Both source and target marginals in (8) are bounded for this calculation by constant multiples of $`\nu`$ on fixed boxes up to total mass $`o(1)`$. For the source use the strong convergence of the agreement count. In the target the weights sum to at most

```math
\sum_{q\mid a'}\beta_q,\qquad
\beta_q=\frac1{A_N}\sum_p a_{pq}\frac pq.
```

Indeed sum over the $`p`$ possible $`j`$ and average over the $`q`$ possible $`j'`$. The multiplier differs by $`o(1)`$ in $`L^1`$ from $`\sum_q\beta_q/q\le1`$ by [the prime-weight estimate (12)](../finite-neighbors/transfer.md#2-restricting-the-tests). Thus by (5)–(6) we can require $`\rho'_{u'}\ge c/2`$ with vanishing loss since $`\sum_{p\ge N}\eta_p\to0`$.

By [Real Flags, Theorem 2](../real-flags/README.md#2-replacing-one-prime) and the exact finite rule we may assume the source hyperplane and fresh line are defined and we have

```math
\Lambda'_i=t^{1/r_i}
\{w/q:w\in L_{i,p},\quad w\bmod q\in\mathcal L_{i,q}\}, \tag{9}
```

where $`L_{i,p}`$ is the preimage of the hyperplane and $`\mathcal L_{i,q}`$ the fresh line. The real-factor errors are $`o(1)`$ by domination using $`e`$.

The fraction of $`q`$ for which $`\mathcal L_{i,q}`$ contains the reduction of $`v_u`$ tends to zero almost surely. With defaults, conditional on the base and ordinary lattices this holds for every primitive vector, by independent trials with probabilities $`O(1/q)`$. For example the expected number of successes in $`[2^j,2^{j+2}]`$ is bounded, so outside a summable series of probabilities there are at most $`j^2`$, and the prime number theorem suffices. Use countably many vectors and then the source marginal estimate. On all remaining choices with $`H_p(u)=0`$, (9) shows that

```math
|v'_{u'}|=t^{1/r_i} p |v_u|.
```

Indeed a multiple in $`L_{i,p}`$ must use a factor $`p`$ and the reduction condition additionally requires $`q`$.

The source length is bounded away from zero in probability by the source marginal bound. But the maximum length at the target over lines with $`\rho'_{u'}\ge c/2`$ is tight by the target marginal bound and (5), taking the empty maximum to be zero. Thus the displayed equality is impossible except for vanishing mass. This proves (7), by taking rational $`c>0`$. In particular, on the chosen subsequence,

```math
\rho_u\big(G_N(u)-D_N(u)\big)\longrightarrow0 \tag{10}
```

in measure on each box. Indeed $`G_N(u)\to1`$ in measure, and on $`\{\rho_u=1\}`$ the nonnegative difference between the normalized agreement count and $`D_N(u)`$ has integral tending to zero by the weak limit. We use (10) with a truncation in [the comparison](comparison.md), since convergence against the full pair count in mean is a separate matter.
