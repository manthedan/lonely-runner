# The matched frequency

[Statement](README.md) · [Scores](scores.md) · [Initial factors](initial.md)

## 1. Characteristic functions

In the notation of [Scores §3](scores.md#3-a-commutator), put

```math
\varphi_A(t)=\langle e^{\mathrm i tT}F_A,F_A\rangle.
```

For real $`t`$ we have

```math
\sum_{\mathrm{kept}\ A}\left|\varphi_A(t)-e^{-Wt^2}\|F_A\|^2\right|
  \ll_{F,K} e^{-J/4}(|t|+t^2+|t|^3). \tag{16}
```

The parameters $`W,Z`$ used here can depend on the piece.

Indeed, for $`t\ge0`$ differentiate using $`T=A_*+A_*^*+D_*`$. In the $`A_*^*`$ term move that operator to the second vector after applying $`e^{\mathrm i tT}`$ to $`F_A`$, using $`T e^{\mathrm i tT}=e^{\mathrm i tT}T`$. In the $`D_*`$ term move the self-adjoint $`D_*`$ to the second vector, giving $`D_*F_A`$ there. For the remaining term use

```math
A_* e^{\mathrm i tT}F_A=e^{\mathrm i tT}A_*F_A+
  \mathrm i\int_0^t e^{\mathrm i(t-s)T}[A_*,T]e^{\mathrm i sT}F_A\,ds.
```

Moving the commutator past the exponential on the right costs at most $`s\|[T,[A_*,T]]\|\|F_A\|`$. Thus (15) and Cauchy over pieces give

```math
\sum_{\mathrm{kept}\ A}|\varphi_A'(t)+2Wt\varphi_A(t)|
  \ll_{F,K} e^{-J/4}(1+t+t^2).
```

Integrate with kernel $`e^{-W(t^2-s^2)}\le1`$ and use conjugation for negative $`t`$. This proves (16).

## 2. Restrictions on completed blocks

Write $`\Psi(t)=\min(1,\max(0,t))`$. For a complete block $`j`$ put

```math
H_j=\sum_{p\text{ active in }j}1/p=M_j/20+O(1)
```

on a kept piece, and let $`S_j`$ be its score with weights $`u_p=v_j`$. At a matched angle, so $`\sigma,\tau`$ lie in the same finest interval, consider its spectral mass at $`F_A`$ where

```math
S_j/v_j\le 3H_j/2+1. \tag{17}
```

Use also at **every cut** in the block the failure test

```math
S_{\mathrm{part}}/v_j\le 3H_{\mathrm{part}}/2+1-M_j/100,
```

with the partial score and reciprocal sum starting at $`M_j`$. For each test the sum of the indicated masses over the kept pieces is $`O_{F,K}(\exp(-M_j/2000))`$.

Use (16) with $`J=M_j`$, taking weights one so $`W=H_j`$. It compares the distribution of $`S_j/v_j-2Z`$ to a centered normal of variance $`2H_j`$. Convolve both distributions with an independent standard normal. For any real threshold the smoothed cumulative masses differ by at most

```math
\frac{1}{2\pi}\int_{\mathbb R}
|\varphi_A(t)-e^{-H_j t^2}\|F_A\|^2|e^{-t^2/2}
  \frac{dt}{|t|}.
```

Indeed the difference has total mass zero. Fourier inversion of its smoothed density followed by taking a primitive gives this bound, since the divided transform is integrable and its inverse transform vanishes at infinity. The summed error is $`O_{F,K}(e^{-M_j/4})`$. The unsmoothed lower tail is at most twice the smoothed one at the same threshold. By (12) our centered threshold is at most $`-H_j/2+O(1)`$, so the normal with variance $`2H_j+1`$ has mass there at most $`e^{-H_j/30}`$ for large $`B`$. For the partial test use the same comparison with $`W=H_{\mathrm{part}}`$ and threshold at most $`-W/2-M_j/100+O(1)`$. The normal tail is at most $`e^{-M_j/1000}`$, since for all large $`M_j`$ and every $`W\ge0`$,

```math
(W/2+M_j/200)^2/(4W+2)\ge M_j/1000.
```

This proves the bound.

Use the joint spectral calculus of the scores on the kept pieces. At the final stage take the test

```math
\Psi\left((S_{\mathrm{end}}-2V_{\mathrm{end}})/\sqrt L-2\right)
```

using all later stages in (11). Apply this to the part of $`f`$ on each finest frequency interval using the corresponding ancestor centers, undo the coordinate changes and sum on those intervals and the kept pieces, giving zero on all other pieces. Denote the vector by $`f_{\mathrm{term}}`$. Multiply by

```math
\prod_{j<n}\Psi(S_j/v_j-3H_j/2)
```

and by all the partial factors

```math
\Psi(S_{\mathrm{part}}/v_j-3H_{\mathrm{part}}/2+M_j/100)
```

in the same calculation to form $`f_{\mathrm{new}}`$. Both vectors have norm at most $`\|f\|`$. We obtain

```math
\|f_{\mathrm{new}}-f_{\mathrm{term}}\|\ll_{f,K} e^{-20B}. \tag{18}
```

Indeed the squared error is bounded on sequences by the spectral mass of the union of the failures at the complete and partial blocks. Sum the bounds over $`j`$, allowing $`O(M_j e^{3\epsilon M_j})`$ tests per block, use $`M=10^6 B`$ and integrate with the weights in (5). The resulting inequality for continuous multipliers passes to the Gram space by [Reduction §3](reduction.md#3-first-shell-lowering).

## 3. Weak convergence

For fixed $`B`$ we have

```math
f_{\mathrm{term}}\rightharpoonup\beta P_{B,\infty} f,
  \qquad \beta=\mathbb E\Psi(\sqrt2\,X-2)>0 \tag{19}
```

where $`X`$ is standard normal. In fact (16) at $`t/\sqrt L`$ gives convergence of the summed characteristic functions for $`(S_{\mathrm{end}}-2V_{\mathrm{end}})/\sqrt L`$ to $`e^{-t^2}`$ times the summed initial mass, up to $`o(1)`$. Use (12) and $`W_{\mathrm{end}}/L\to1`$. Consequently the corresponding integral of $`\Psi(\cdot-2)`$ equals $`\beta`$ times that mass up to $`o(1)`$. This follows by the continuity theorem for characteristic functions along any subsequence where the bounded masses have a limit. The estimates are uniform in the horizontal data and in the matched frequencies.

For testing against a fixed comparison vector use [the omission and polarization procedure](../prime-moving/moments.md#3-the-terminal-test-and-its-weak-limit). Omit finitely many initial stages of the scores and centering if needed so the comparison vector has the properties in Reduction §3. The cost is $`O_{\mathrm{test}}(L^{-1/2})`$ by commutativity, boundedness of each fixed score and the Lipschitz property of $`\Psi`$. Use the local operators (7) without outside rotations in computing on the initial input, since the rotations preserve (5) and commute with all the remaining local operations on these tests. Polarize with those same local operators even if rotations at omitted primes would have changed the comparison vector. Projections at omitted primes are just additional orthogonal projections commuting with the lowerings in (13). We may use arbitrary fixed cylinder tests there. Integrating against the base and scalar weights gives the mixed estimate with $`\beta P_{B,L} f`$ up to $`o(1)`$. The strong limit of the projections and density prove (19).
