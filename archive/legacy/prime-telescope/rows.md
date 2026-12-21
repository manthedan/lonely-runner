# The last changed prime block

[Theorem](README.md) · [Scores](scores.md) · [Input](input.md) · [Pairings](pairings.md)

We work on the left, with $`\tau\in I_L`$, and sample the products
$`J_{\le i}(w)`$ of [Scores §4](scores.md#4-compensating-the-first-row).
Use an input $`F`$ on the sequence spaces subject to the support
bound (4) on the nonintegral local coordinates. The right
frequency $`\sigma`$ is in $`I_R`$, disjoint from $`I_L`$.
All bounds here pass to the corresponding Gram norms by
[Incidence §3](incidence.md#3-lowering-operations-in-the-original-space).

## 1. The completed row

Fix a stage $`i`$. Write $`J`$ for intervals of its mesh and
$`c_J`$ for their centers. For each $`J`$ use $`\sigma=c_J`$
in the scores, and set $`w_J=c_J+d_i e^{i\theta}`$ with a common
real parameter $`\theta`$. All the estimates are uniform in
$`\theta`$.

At the last stage $`i=L`$ put

```math
P_J=\Psi(1+S^{(L)}-2V_L-b\sqrt L).
```

This continuous spectral multiplier is one on the support of the
terminal test for the interval. By (17),

```math
\begin{split}
\sum_{J\text{ at }L} \|P_J J_{\le L}(w_J)F\|^2
&\ll_K d_L^{-1}
  \sup_J e^{-2V_L-b\sqrt L+W_L+2 Z^{(L)}}\|F\|^2\\
&\ll_K L^3 e^{(M+2M_1-b)\sqrt L+O_\lambda(B+1)}\|F\|^2.
\end{split} \tag{20}
```

Use $`W_L\le V_L`$, $`V_L\ge L-M\sqrt L-O_\lambda(B+1)`$ from
(8) and the definition of the weights, and (13). Here and below
constants may include the fixed intervals. Take
$`b>M+2M_1+1`$. This sum tends to zero at fixed $`B`$.

## 2. The lowering in a new block

At $`i>2B`$ write

```math
A_i(w)=\sum_{p\in G_i}v_i r_p e^{i(\tau-w)\log p} L_p,
  \qquad J_i(w)=\exp(-A_i(w)).
```

For the new block alone we have

```math
\sum_{J\text{ at }i} \|A_i(w_J) F\|^2
  \ll_K i^4\|F\|^2. \tag{21}
```

This is the mesh estimate with the mesh factor canceled. Here are
the details, including the complex sampling.


Consider $`a(c)=A_i(c+d_i e^{i\theta})F`$ for real $`c`$.
The shift $`d_i e^{i\theta}`$ contributes factors bounded in modulus
by $`e^{d_i e^i}=O(1)`$. Grouping $`k<\log p\le k+1`$ define

```math
y_k=\sum_{p\in G_i\text{ in the group}}
r_p\|L_p F\|.
```

Majorize integration on $`I_R`$ by a smooth compactly supported
nonnegative cutoff, expand the square and use the decay of its
Fourier transform. This gives

```math
\int_{I_R}\|a(c)\|^2\,dc
  \ll\sum_{k,h}\frac{y_k y_h}{(1+|k-h|)^2}
  \ll\sum_k y_k^2
  \ll e^{-i}\sum_{p\in G_i}\|Q_p F\|^2
  \le Ki e^{-i}\|F\|^2
```

up to fixed constants. The reciprocal prime sum in each group is
$`O(e^{-i})`$ by the elementary prime counting upper bound, giving
the third comparison by Cauchy. The same estimate times $`e^{2i}`$
holds for the squared derivative. On each interval $`J`$ bound
$`d_i\|a(c_J)\|^2`$ by twice its integrated square plus twice $`d_i^2`$
times the integrated squared derivative. Since $`d_i e^i\le1`$ this
proves (21).

The support bound through $`i`$ persists under each lowering. On this
subspace the operator $`A_i(w_J)`$ has norm $`O_K(\sqrt i)`$ by Cauchy
and the bounded reciprocal sum of a single block. The exponential
series gives

```math
\|(J_i(w_J)-I)F\|\le e^{O_K(\sqrt i)}
\|A_i(w_J)F\|. \tag{22}
```

## 3. Sampling the correction by its last block

For $`i>2B`$ let

```math
P_J=\Psi(1+S^{(i-1)}-3V_{i-1}/2),\qquad
T_i(w)=J_{\le i-1}(w)(J_i(w)-I).
```

This $`P_J`$ is one on the part of the input selected by
[the restrictions](input.md#2-restrictions-at-earlier-stages),
at every finer interval contained in $`J`$. For some $`\eta>0`$
depending on the fixed parameters we have

```math
\sum_{J\text{ at }i}\|P_J T_i(w_J) F\|^2
  \ll e^{-\eta i}\|F\|^2. \tag{23}
```

Indeed (17) at $`i-1`$ applies with input $`(J_i(w_J)-I)F`$, since
the new operations preserve the earlier support bound. Its use
on the support of $`P_J`$ costs in squared norm at most

```math
O_K(1)\exp(-3V_{i-1}/2+W_{i-1}+2 Z^{(i-1)})
  \ll \exp(-V_{i-1}/2+O(\sqrt i)).
```

By (12) the negative term is at most $`-c_\lambda i`$. Apply
(22) and then (21), absorbing the subexponential losses.
This proves (23).

In particular the saving from the earlier blocks only needs to
beat a polynomial and an exponential in $`\sqrt i`$. The full
frequency mesh at $`i`$ has already been paid for by the oscillation
in the last block. This is why we use the decomposition

```math
J_{\le L}(w)=J_{\le 2B}(w)+\sum_{i=2B+1}^L T_i(w).
\tag{24}
```
