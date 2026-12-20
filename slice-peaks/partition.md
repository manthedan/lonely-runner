# Cutting off the terms on separate pieces

[Main results](README.md#2-results)

## 1. Choosing the partition

Assume (3). Use Theorem 1 with tolerance $`\kappa/2`$ in place of $`\kappa`$. Choose one fixed exponent $`0<\xi_1<\tau`$ sufficiently small for this theorem.

For some fixed $`\lambda_0,\delta_0>0`$, the conclusion (2) with $`\delta_0`$ still holds in the slightly enlarged range

```math
B\subset\{b+g x:|x|\le N H^{\lambda_0}\},\qquad
g\le 2h H^{\lambda_0},\quad (g,b)\le h H^{-\kappa/2},
  \qquad b\in B \tag{14}
```

on replacing $`V`$ by the sublist $`B`$ in (2) and using $`\xi_1`$. Indeed, otherwise take $`\lambda_0,\delta_0`$ decreasing to zero and successively large counterexamples. These obey (1) with the indicated tolerance, contrary to Theorem 1. In diagonal choices, keep the common compact support and ensure the coefficient bounds and derivative bounds through successively higher fixed orders remain subpower. This is possible as each fixed test family satisfies these bounds.

Choose $`0<\lambda<\min(1/10,\lambda_0,\kappa/2,\tau,\delta_0/4)`$. As long as there is a translated progression of positive integer step $`g`$ and length at most $`N H^\lambda`$ containing at least $`N H^{-\lambda}`$ remaining labels, take those labels as a piece $`B`$. Fix any $`b\in B`$. Its representations relative to $`b`$ have $`|x|\le N H^\lambda`$. Also $`g\le 2 h H^\lambda`$ by comparing the distances between those labels with $`Y`$ for large $`N`$. If $`(g,b)>h H^{-\kappa/2}`$, then every label in this piece belongs to

```math
(g,b)[1,N H^{\kappa/2}],
```

contrary to (3). Thus (14) holds and the selected pieces number at most $`H^\lambda`$.

Use $`\xi_1`$ on these pieces. Summing their estimates (2), the sum of $`|L_{B,\xi_1}|+|Z_B|`$ is bounded by $`H^{\lambda-\delta_0}`$ except on measure at most $`H^{\lambda-\delta_0}M/N`$.

If the remaining set is nonempty, take it as one final piece $`B_0`$. It satisfies the translated progression exclusion at exponent $`\lambda/C`$ in [Assigned Peaks Theorem 2](../assigned-peaks/README.md#2-large-fourier-values). By [the cutoff corollary there](../assigned-peaks/deletion.md#1-statement), take a sufficiently small fixed $`0<\xi_2<\tau`$ to get a fixed power saving for $`L_{B_0,\xi_2}-Z_{B_0}`$ in the sense of (4). In detail, take $`\xi_2`$ strictly smaller than the corollary's upper cutoff exponent. The taper equals one on the required smaller range since $`H^{-\xi_2}/2`$ exceeds that lower threshold eventually. If necessary normalize $`\psi`$ by a subpower factor to make every fixed derivative uniformly bounded as in [Conditional Peaks §2](../conditional-peaks/deletion.md#2-from-one-large-residual-to-assignments).

This last estimate is needed only once, regardless of the size of its saving. Summing and using $`Z_V=\sum_B Z_B`$ proves (4). There are at most $`1+H^\lambda\le H^\tau`$ pieces eventually, and the choices of pieces involve only the original labels and the fixed scales and tolerances. In particular the exponents can be fixed uniformly for tests on a given common compact support with the stated derivative bounds.

## 2. Square of the remaining terms

For any partition into disjoint pieces and any $`0<\xi_B\le\tau`$,

```math
|P(t)|\lesssim H^\tau
\sum_{0<|m|\ll M}\sum_B |F_B(mt)|^2.
```

Indeed outside the taper's plateau a term of magnitude $`z`$ costs at most $`2 H^\tau z^2`$ before the multiplier weight.

Expand the square of the sum on the right and put $`r(x)=\sum_B\#\{(v,w)\in B^2:v-w=x\}`$. We have

```math
\int\left(\sum_{0<|m|\ll M}\sum_B |F_B(mt)|^2\right)^2\,dt
  \lesssim \frac1{N^4}\sum_{0<|m|,|n|\ll M}
\sum_{m x+n y=0} r(x)r(y).
```

Here $`r(x)\le N`$ and $`\sum_x r(x)\le N^2`$ by disjointness. The zero differences cost $`O(M^2/N^2)`$. Otherwise fix $`m,x`$. There are subpower many choices of $`n`$ by $`n\mid m x`$, then $`y`$ is fixed. Thus the cost is $`\lesssim M/N`$, proving (5).

## 3. Three lists

For example, take three lists obeying the hypotheses of Theorem 2 at the same scales. Choose any sufficiently small fixed $`\beta>0`$ and then take $`\tau`$ sufficiently small depending on $`\beta`$ and the fixed scale bounds. Except on a set of measure at most $`H^{-c}M/N`$ for some fixed $`c>0`$, every simultaneous choice of nonzero contributing multipliers $`m_i`$ in the three functions $`P_i(t)`$ satisfies

```math
\gcd(m_1,m_2,m_3)\ge M H^{-\beta}.
```

Indeed use [Paired Peaks §1](../paired-peaks/README.md#1-event-theorem) at each pair of pieces, taking its height threshold $`N^\omega`$ with $`\omega>0`$ small enough for the multiplier range and $`2C\omega<\beta`$. Each individual Fourier value in use exceeds $`H^{-\tau}/2`$. Choose $`\tau`$ small enough for the theorem's threshold after subpower normalization and so the union over $`O(H^{2\tau})`$ pairs preserves a power saving. The assertion follows since $`|m_1|/\gcd(m_1,m_2,m_3)`$ is the least common multiple of the ratios to the two pairwise gcds, each below $`N^\omega`$ outside this exception.
