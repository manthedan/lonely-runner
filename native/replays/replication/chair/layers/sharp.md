# An exact all-double optimum and the limit of additivity

## S1. A finite certificate at arbitrary height

Keep [L1](blueprint.md), assume $`7L<N`$, and let all q in H be even. For each $`q=N-d`$ require

```math
E_q=\#\{d\le F<6d/5:(F,q)=1\}>36m.
```

Then **among all integral insertions** the all-double list is the unique minimizer even before passing to a limit. Its price is $`\pi_0=\sum C_q^{(2)}`$, where

```math
C_q^{(2)}=\frac2{Nq}\sum_{d\le F<2d,\ (F,q)=1}(d/F-1/2).
```

There are no double-failure cells since the q are even. For an all-double list the formula also follows from the project grid theorem. We need the absence of noncentral hits by a double only on the region $`F<2d`$, which contains both the entire all-double baseline and the extra cells used below. For a double at $`q'=N-e`$, the exact interval inequality gives

```math
j\le 2q'z/N+q/N<1+2d/F.
```

The congruence $`jF\equiv2(d-e)\bmod q`$ already forces j even, since q is even and F is a unit. On our restricted region $`jF<4L`$, so $`jF=2(d-e)`$ by $`7L<N`$. Only j equal to zero is possible since $`F\ge d>d-e`$.

If r doubles are absent, there are exactly r other insertions. A central integral contact at an affected site has threshold at most $`1/3`$, since its double is absent. Thus before noncentral hits there is no loss of baseline, and an additional z-length $`1/6`$ on each of the $`E_q`$ cells at each such site. The r other rows together cost at most $`12mr/N^2`$ from nonzero residuals by U4. The gain exceeds that since $`2E_q/(6Nq)>12m/N^2`$. This proves uniqueness.

## S2. Sharpness for every count, including one

Take $`Q=2`$. Every eligible q is even, so $`A_q(j)=1`$ always. Replace the doubles on a minimizing set S of k sites by the first k positive odd speeds. On S the entire original single cell costs at most $`w_q`$, and on the other sites at most the respective double price. Therefore

```math
\pi_0+M_k-\pi_k\ge \sum_{q\in S} C_q^{(2)}
  \ge \frac{2}{3N^2}\sum_{q\in S} E_q.
```

The factor $`1/3`$ in the second inequality comes from $`d/F-1/2`$.

To realize the order $`kL/N^2`$ simultaneously for every $`1\le k\le m`$, take even N with $`m\to\infty,\ m=o(N)`$, $`L=5004m`$. Consider all even d between $`5000m`$ and $`5004m`$. On this interval the mean of $`W_q=\prod_{3\le p\le 2L,\ p\mid q}(1-1/p)`$ is $`8/\pi^2+o(1)>4/5`$ by fixed residue counts. All but $`o(m)`$ candidates have $`E_q=dW_q/10+o(m)`$ with a uniform vanishing relative-to-m error. This follows by the same mean-absolute-error estimate as [A4](../beyond/blueprint.md) and discarding a vanishing fraction by Markov's inequality. Since $`W_q\le1`$, more than half the $`2m+1`$ candidates have $`W_q\ge1/2`$ with a fixed surplus. Select any m satisfying $`E_q\ge d/25`$. They meet S1 and give a gap at least $`kL/(50N^2)`$ for every k.

This sharpness is about subtracting the entire integral optimum from the mixed problem. It does not mean the constants in (11) are sharp, or that the same order is forced at every prescribed hole set.
