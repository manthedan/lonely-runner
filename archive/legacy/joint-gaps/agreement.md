# Common primes for repeated gaps

[Results](README.md) · [Local predictions](rules.md) · [Rectangles](rectangles.md)

Continue with $`R,U`$ in the ordinary cell, the notation of [Local predictions](rules.md), and a rational basis of $`U`$. In the real component let $`B_h`$ mean that the typical member of $`R`$ has a partner in $`R`$ at time gap $`h>0`$. Write

```math
\begin{aligned}
  a(h)&=\Pr^*(B_h),\\
  b_p(h,j)&=\Pr^*(B_h,\ z_{\mathrm{other}}=z_{\mathrm{root}}\bmod p
    \mid z_{\mathrm{root}}=j\bmod p).
\end{aligned}
```

All the partners here are in the ordinary cell. Every observed gap within $`R`$ is an atom in this test almost surely. Indeed in each real component the space $`U`$ is fixed and countable, so all values with zero probability are avoided simultaneously. The same applies on any further equivariant sublist when testing its own gaps.

## 1. A sequence of cutoffs

There is a deterministic sequence $`P_n\to\infty`$ such that, with $`H_n=H(P_n)`$, almost surely for **every** pair in $`R`$ with positive gap $`h`$, among the primes $`p\le P_n`$ the number of agreements is $`(1+o(1))H_n`$. For each fixed $`\epsilon=2^{-k}`$, $`k\ge1`$, all but $`o(H_n)`$ of these agreements satisfy

```math
m_p\ge1-\epsilon,\qquad
b_p(h,z_{\mathrm{root}}\bmod p)>a(h)/2. \tag{6}
```

For a fixed unit root interval and a compact positive gap interval take the expectation of the sum over the indicated pairs. The mean absolute error of the agreement count divided by $`H(P)`$ tends to zero by the product pair formula for $`R`$ conditional on its rate. The analogous normalized error for the first inequality of (6) tends to zero by [Lemma 2](rules.md#2-frequency-of-poor-predictions). For the second, at a retained pair the projected gap frequency in the common residue is precisely $`b_p(h,z_{\mathrm{root}}\bmod p)`$ by the typical point projection. Hence by [the single-prime estimate (7)](../prime-lags/single.md#2-absolute-error), the total absolute error from $`a(h)`$ summed over agreements and divided by $`H(P)`$ tends to zero in mean. This applies conditional on each rate as in [Ordering §1](order.md#1-the-selections), with domination for the rate average by the bounded pair density and Haar agreement count. For these three estimates take a subsequence giving almost sure convergence simultaneously in a countable exhaustion of root intervals, gap intervals, choices of $`\epsilon`$ and indices. Since each observed gap has $`a(h)>0`$ this gives (6).

## 2. Consequences of a good test

At a prime with $`m_p\ge1-\epsilon`$ take a finite mixture of rules whose error is less than $`2\epsilon`$ conditionally on every true label. In this paragraph $`B_0`$ denotes the subgroup of a random rule in this mixture. Statements of membership $`h\in B_0`$ refer to the diagonal image of the rational vector $`h`$ at $`p`$.

When $`b_p(h,j)>a(h)/2`$ one has

```math
\Pr_{\mathrm{rule}}(h\notin B_0)\le 8\epsilon/a(h). \tag{7}
```

Indeed take a separate Palm sample conditioned on label $`j`$ and use the same random rule at both endpoints. On the agreement event defining $`b_p(h,j)`$ a failure to include $`h`$ in $`B_0`$ requires at least one wrong prediction. The root error probability is bounded by $`2\epsilon`$. On this event the other endpoint too has label $`j`$. Its contribution is at most $`2\epsilon`$ by shifting the root count by the fixed gap $`h`$ and dropping the demand for the previous point. The shift is valid in the stationary hidden lift, and each partner can come from at most one root. The mixture is independent of the sample. Division by $`b_p(h,j)`$ proves (7).

For every other atom $`h'`$ write $`D_{h'}`$ for failure of the two labels to agree, defined on $`B_{h'}`$. By the same two error bounds, now without conditioning on a label,

```math
\Pr^*(B_{h'}\cap D_{h'})
  \le 4\epsilon+\Pr_{\mathrm{rule}}(h'\notin B_0). \tag{8}
```

Indeed two successful predictions must give equal labels whenever the difference lies in the subgroup of the rule.

For every sufficiently large $`p`$ in the fixed component,

```math
\Pr_{\mathrm{rule}}(\mathbb Z_p^r\subset B_0)
  \le 4\epsilon. \tag{9}
```

If the subgroup contains the integral module, a rule is constant or always fails there. Its success probability is at most $`1/p+\Pr^*(Y_p\notin\mathbb Z_p^r)`$, tending to zero since the finite position is adèlic. Use the unconditional error bound $`2\epsilon`$ for the mixture.

## 3. Synchronization and a span restriction

**Lemma 3.** Almost surely the following hold simultaneously for the real cosets, within the ordinary cell.

1. Given an observed gap $`h\ne0`$ in $`R`$, there are infinitely many primes in a sequence such that each observed pair in $`R`$ with time gap a nonzero rational multiple of $`h`$ agrees at all but finitely many primes of the sequence.
2. If finitely many observed pairs in $`R`$ have agreement sets coinciding up to finite differences, their time gaps cannot span $`U`$ over the rationals.

**Proof.** For the first assertion work in a typical real component and consider a positive atom $`h`$. There are arbitrarily large primes with $`m_p\ge1-2^{-k}`$ and $`b_p(h,j)>a(h)/2`$ for some $`j`$, for every $`k`$. Indeed (6) holds almost surely at all occurrences, and the gap has positive frequency. Choose a strictly increasing sequence $`p_k`$ of such primes using only the component, for example the first available prime above the previous one.

For fixed $`h'=t h`$ with $`t`$ a positive rational, $`p_k`$ eventually avoids the denominator of $`t`$. Then $`h\in B_0`$ implies $`h'\in B_0`$ since the open subgroup is also a $`\mathbb Z_{p_k}`$ module. By (7) and (8) the probabilities of failure at $`h'`$ are summable in $`k`$. Thus all occurrences of this gap agree eventually along the sequence, by the Palm formula on unit intervals. Use countability in the component, then reverse pairs for negative signs.

For the second assertion orient each pair to have positive gap. Choose $`\epsilon`$ so small that

```math
4\epsilon+\sum_h 8\epsilon/a(h)<1
```

for the finite list. By (6) and the agreement set hypothesis there are arbitrarily large primes where (6) holds for every pair on the list. At each such prime (7) and (9) furnish one subgroup containing all the gaps but missing part of $`\mathbb Z_p^r`$. A fixed finite list spanning $`U`$ generates the entire integral module over $`\mathbb Z_p`$ at every sufficiently large prime, by taking any nonzero rational basis determinant. This proves the second assertion. $`\square`$
