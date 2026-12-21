# A multiplier and its correction

[Statement](README.md) · [Schedule](scores.md#1-schedule) · [Frequency comparison](comparison.md)

## 1. Two factors

Fix a real parameter $`a\le\lambda\le2a`$, with $`a=10^{-7}`$. On each piece use the **same** denominator

```math
b(\lambda)=\prod_{p\in\mathcal E}(1+\lambda/p)
```

including inactive initial primes. Define the operator on the first entry of the pairing, at frequency $`\sigma`$, by

```math
A_\lambda(\sigma)=b(\lambda)^{-1}
\prod_{p\in G\cap\mathcal E}
(I+\lambda r_p e^{-\mathrm i\sigma\log p} U_p^*). \tag{20}
```

This acts without real frequency factors in the original variables, by (7). We apply it after the input multipliers in [the matched calculation](matched.md).

In the second entry use, at frequency $`\tau`$ and complex parameter $`w`$,

```math
\begin{split}
J_E(w)&=\prod_{p\in G\cap\mathcal E}
(I-\lambda r_p e^{\mathrm i(\tau-w)\log p}L_p),\\
B_\lambda(w)&=b(\lambda)^{-1}
\prod_{p\in G\cap\mathcal E}
(I+\lambda r_p e^{\mathrm i w\log p}U_p).
\end{split} \tag{21}
```

The factor $`B_\lambda`$ arises by transferring $`A_\lambda`$ across the incidence with complex frequency sampling. Only $`J_E`$ is inserted as a correction. Here $`E`$ as a subscript on $`J`$ refers to the initial prime set.

Use a mesh interval at stage $`i\ge 2B`$ with center $`c_i`$ and take $`|w-c_i|\le d_i`$, with $`d_i`$ from [Scores §1](scores.md#1-schedule). For $`i\ge M`$ we claim on sequences at $`\tau\in I_L`$ that

```math
\|B_\lambda(w)J_E(w)F\|^2
  \ll_K e^{-1.9\lambda B}\|F\|^2. \tag{22}
```

The initial factors of $`F`$ at the active primes must use $`V_p`$ with the support bound of [Reduction §3](reduction.md#3-first-shell-lowering). The outside rotations in (7) are understood to preserve the vectors on which we compute. All the applications on the second entry use the projected $`g^{(L)}`$ or $`g^{(2B)}`$, also after lowerings and applying scores on disjoint stages.

## 2. Compression

At an initial active prime set $`\eta=e^{\mathrm i(w-\tau)\log p}`$. In (21) compute locally with $`I+\lambda r_p\eta Z_p`$. Compress its squared norm matrix to $`V_p`$. The $`h_0`$ entry is

```math
a_p^0=1+(2\lambda\operatorname{Re}\eta+\lambda^2|\eta|^2)/p.
```

Dividing the matrix by $`a_p^0`$, factor it as

```math
(I+b_p L_p)^*\mathcal D_p(I+b_p L_p),\qquad
b_p=\lambda r_p\bar\eta\sqrt{1-r_p^2}/a_p^0. \tag{23}
```

Indeed this is its upper row off $`h_0`$, by the computation of (14). The block diagonal $`\mathcal D_p`$ fixes $`h_0`$ and differs from identity on the other indices by $`O(r_p)`$ in norm, by subtracting the outer product of the row there. All coefficients are bounded uniformly since $`|\operatorname{Im} w|\log p\le d_i e^{2B}\le1`$.

By (3) the product of the block diagonals has norm $`1+o(1)`$ on the stated support, since $`K e^{2\epsilon B}/\sqrt R=o(1)`$. Multiplying the upper factors by $`J_E(w)`$ leaves a product of the form

```math
\prod_p (I+c_p L_p)=\exp\Big(\sum_p c_p L_p\Big),
  \quad |c_p|=|b_p-\lambda r_p\eta^{-1}|
  \ll r_p^3+r_p d_i e^{2B}.
```

These lowerings commute and square to zero at each prime. By Cauchy, the sum in the exponent has norm on this support at most

```math
O_K\left(e^{\epsilon B}
  \left((\sum_{p>R}p^{-3})^{1/2}+\sqrt B\,d_i e^{2B}
\right)\right)=o(1)\qquad(i\ge M).
```

Lowering preserves the support condition.

Use (12) on the initial segment, with common center $`c_i\in I_R`$ in place of the stage centers. The same separated cosine bound holds by the same partial sums, and the complex shift costs $`O(Bd_i e^{2B})`$. It follows that

```math
\log\left(b(\lambda)^{-2}\prod_p a_p^0\right)
  \le -2\lambda B+\lambda^2 B+O(1).
```

Here the numerator product is over the active initial primes and the reciprocal sum of all initial primes is $`B+O(1)`$. This proves (22). The same proof gives (22) also on a mesh at stage $`3B`$, since the only condition on the mesh beyond $`i\ge 2B`$ used in the two estimates is $`e^{\epsilon B}\sqrt B\, d_i e^{2B}=o(1)`$.

We record a cruder bound. In (20) on an initial piece the norm of $`A_\lambda`$ on inputs using $`V_p`$ with the indicated support is bounded by

```math
\exp(C_K e^{2\epsilon B}). \tag{24}
```

This holds on discarded pieces as well. Use (23) for $`I+\lambda r_p Z_p^*`$, which gives the same squared norm matrix as for $`I+\lambda r_p Z_p`$. The scalar factors cost $`\exp(O(B))`$ and without correction the sum of upper rows costs $`O_K(\sqrt B\,e^{\epsilon B})`$ in the exponent, by (3). The same proof applies to any input of form (5) with general scalar real factor $`b_0`$. On the left, for $`g'`$ equal to $`g^{(2B)}, g^{(L)}`$ or their difference, one has

```math
\sum_{D\subseteq G\cap\mathcal E}
\lambda^{|D|}d_D^{-1/2}\|L_D g'\|
  \le \exp(C_K e^{2\epsilon B})\|g'\|. \tag{25}
```

This is on a piece, or before the projections with all initial primes. Indeed Cauchy costs $`\prod_{p\in\mathcal E}(1+1/p)^{1/2}`$ times the square root of $`\sum_D\lambda^{2|D|}\|L_D g'\|^2`$. At most $`K e^{2\epsilon B}`$ primes per occupied pattern can enter $`D`$, giving (25).

## 3. The pairing

For a fixed $`B,L`$ and right input $`h`$ supported in $`I_R`$, consider

```math
{\mathcal{B}}_E(h,g')=
  \sum_{D\subseteq G\cap\mathcal E}(-\lambda)^{|D|} d_D^{-1/2}
  \left\langle C D_{1/d_D} A_\lambda h,
D_{1/d_D} L_D g'\right\rangle. \tag{26}
```

We use this first on a piece, and also write it for the sum over kept pieces. By (10) all these expressions exist in the Gram space.

Here is the [complex sampling argument](../prime-moving/completion.md#2-the-form) including (20). Split the input at a mesh interval $`I`$ of stage $`i\ge 3B`$, with center $`c_i`$, writing $`h_I`$ for the restriction. For $`\theta`$ uniform modulo $`2\pi`$ put $`w=c_i+d_i e^{\mathrm i\theta}`$. The contribution from this interval is the mean of

```math
\left\langle C
  \left[\frac{h_I(\sigma)}{1-(\sigma-c_i)e^{\mathrm i\theta}/d_i}\right],
B_\lambda(w)J_E(w)g'\right\rangle. \tag{27}
```

Indeed expand both products on the right. For a subset with product $`q`$ in $`B_\lambda`$, moving its unitaries to the first entry uses commutation with $`C`$. Complex conjugation leaves in the first entry the two scalar factors
$`e^{-\mathrm i\bar w\log q}e^{\mathrm i\bar w\log d_D}`$, and the angular mean with the displayed denominator evaluates them at $`\sigma`$ by Cauchy's formula. The remaining factor $`e^{\mathrm i\tau\log d_D}`$ in the second entry is the stated real dilation. All expansions are finite, and the denominator has modulus at least $`1/2`$.

Using (22) at the stage $`3B`$ mesh and Cauchy over its intervals and the kept pieces gives

```math
|{\mathcal{B}}_E(h,g')|\ll_K e^{2B}\|h\|\|g'\|. \tag{28}
```

Indeed the square root of the mesh size is $`O(B^{3/2}e^{3B/2})`$. Later we use (27) multiplied in the second entry by operators depending on $`I`$. In particular for a spectral multiplier $`P_I`$ of the scores with $`P_I h_I=h_I`$ and real values, we can insert $`P_I`$ next to $`B_\lambda(w)`$ there, by commutation with $`C`$ and frequency multipliers.
