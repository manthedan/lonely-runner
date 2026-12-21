# Summing over candidate frequencies at the first crossing

[Theorem](README.md) · [Scores](scores.md) · [Input](input.md)

## 1. The mesh and the crossing

Take disjoint compact intervals $`I_R,I_L`$, both of positive
length. Use [the prime ranges and scores](scores.md#1-blocks-and-coordinates)
with the following choices. For each $`1\le j\le n`$ divide $`I_R`$
into intervals of a common length $`d_j`$ with

```math
\tfrac12 e^{-t_j}L^{-2}\le d_j\le e^{-t_j}L^{-2}.
```

Use dyadic subdivisions so that each partition refines the preceding
one, allowing equality. Endpoints of null measure can be assigned
consistently. For $`c\in I_R`$ use the centers $`c_j=c_j(c)`$ of the
successive intervals containing $`c`$ in (5). In particular
$`S_{\le j}`$ depends on $`c`$ only through its interval at stage $`j`$.

Set

```math
a_j=3t_j-H_j+b\sqrt L,\qquad 1\le b\le2
  \qquad(0\le j\le n). \tag{11}
```

Use $`P_j(c,b)`$ for the projection onto the simultaneous spectral
conditions

```math
S_{\le j}\ge a_j,\qquad S_{\le i}<a_i
  \quad(1\le i<j). \tag{12}
```

Choose $`D=D(L)>0`$ tending to infinity arbitrarily slowly, say with
$`D\sqrt{t\log t}\le t/2`$ for $`t_0\le t\le L`$.
Take an input $`f`$ using $`V_p`$ throughout $`G`$ and on its support
assume at most

```math
m_i=t_i-D\sqrt{t_i\log t_i} \tag{13}
```

positive indices among $`G_1,\ldots,G_i`$ for each $`i\ge1`$.
Here the count of positive indices is the count of nonintegral
coordinates, as in (9).

**Lemma.** For $`\tau\in I_L`$ the sum

```math
\sum_{j=1}^n \sum_{J\text{ at stage }j}
\|P_j(c_J,b)f\|^2
  \ll_A L^{-A}\|f\|^2 \tag{14}
```

for every fixed $`A>0`$ and all sufficiently large $`L`$, uniformly
in $`\tau,G,b`$ and the input. Here $`c_J`$ denotes the center of $`J`$.
The starting point for the bound can depend on $`D(\cdot)`$.
Each projection in (14) may also be replaced in the quadratic
form by a continuous majorant of (12) between zero and one,
supported where $`S_{\le j}\ge a_j-1`$ and
$`S_{\le i}\le a_i+1`$ for $`i<j`$.

## 2. Two consequences of the mesh

First, for $`0\le i\le j\le n`$ one has

```math
C_{\le j}-C_{\le i}
  \le (t_j-t_i)-(H_j-H_i)+O(1). \tag{15}
```

Replacing all $`c_h`$ by $`c`$ costs $`O(1/L)`$ since
$`|c_h-c|\log p\le L^{-2}`$ for $`p\in G_h`$. In this range of
$`\log\log p`$ the omitted reciprocal mass is
$`(t_j-t_i)-(H_j-H_i)+O(1)`$ by the reciprocal prime estimate.

For completeness, on any compact set away from zero the sum over
all $`p\le y`$ of $`\cos(u\log p)/p`$ is bounded in **absolute** value
uniformly in $`y\ge3`$. By
[the Euler product calculation](../dilation-groups/spectral.md#2-recovering-the-real-frequency)
this sum is $`\log|\zeta(\sigma+i u)|+O(1)`$ for
$`\sigma=1+1/\log y`$. The zeta function is analytic through the
line away from the pole, by integral comparison with the series.
It has no zero there, since for $`\sigma>1`$

```math
\zeta(\sigma)^3|\zeta(\sigma+i u)|^4
|\zeta(\sigma+2i u)|\ge1
```

by $`3+4\cos v+\cos(2v)\ge0`$ in the logarithmic Euler products.
A zero at $`1+i u`$ for $`u\ne0`$ would make the left side tend to
zero. Compactness proves the bound, hence (15) by subtraction.

Second, put $`A_j(c)=\sum_{p\in G_j}r_p\bar\zeta_p L_p`$.
Then

```math
\int_{I_R}\|A_j(c)f\|^2\,dc
  \ll e^{-t_{j-1}} L\|f\|^2. \tag{16}
```

To prove this, first replace the sampled $`c_j`$ by the continuous
variable $`c`$ and denote the resulting operator by $`\widetilde A_j(c)`$
in this paragraph, with the tilde indicating continuous
evaluation. Put

```math
y_k=\sum_{\substack{p\in G_j\\k<\log p\le k+1}}
r_p\|L_p f\|.
```

Bound the integration cutoff by a nonnegative smooth compactly
supported function. Expansion and Fourier decay bound the continuous
integral by

```math
O\left(\sum_{k,h}\frac{y_k y_h}{(1+|k-h|)^2}\right)
  \ll\sum_k y_k^2
  \ll e^{-t_{j-1}}\sum_{p\in G_j}\|Q_p f\|^2
  \le e^{-t_{j-1}} L\|f\|^2
```

up to fixed constants. Use Cauchy–Schwarz and the reciprocal mass
$`O(e^{-t_{j-1}})`$ in one bin. The integral of the squared norm of
the derivative of $`\widetilde A_j(c)f`$ has the same bound times $`e^{2t_j}`$.
On each interval of length $`d_j`$ apply the fundamental theorem of
calculus to bound $`d_j`$ times the squared norm at its center by
twice the integral of the squared norm plus twice $`d_j^2`$ times
the derivative integral. Sum and use $`d_j e^{t_j}\le1`$ to prove
(16).

## 3. Controlling a prefix with a cap

Write $`S_{\le0}=0`$. If $`h`$ uses $`V_p`$ at the primes of the
first $`i`$ blocks and has at most $`m_i`$ positive indices there,
then for $`i\ge1`$

```math
\left\| e^{S_{\le i}/2}
1_{\{S_{\le i}\le a_i+1\}}h \right\|^2
  \ll \exp\left(a_i-\tfrac14 D^2\log t_i\right)\|h\|^2. \tag{17}
```

In fact for $`0\le v\le1`$ the square uses a spectral multiplier
bounded by $`\exp((1-v)(a_i+1)+vS_{\le i})`$. By (8), its
exponent after taking the quadratic form is bounded by

```math
\begin{split}
&(1-v)a_i+v^2 H_i+2v C_{\le i}+2v\sqrt{m_i H_i}+O(1)\\
&\hspace{1cm}\le a_i+v^2 t_i-vD\sqrt{t_i\log t_i}+O(1).
\end{split}
```

Use $`H_i\le t_i`$, (15), and $`2\sqrt{m_i H_i}\le m_i+H_i`$.
Take $`v=(D/2)\sqrt{(\log t_i)/t_i}`$. This proves (17).
At $`i=0`$ we may use the same right side with $`\log t_0`$,
since $`a_0\ge3t_0`$ and $`D^2\log t_0\le t_0/4`$.

## 4. Successive exponential estimates

At a fixed $`c`$ put

```math
h_0'=f,\qquad
h_j'=e^{S_{\le j}/2}
\prod_{i\le j}1_{\{S_{\le i}\le a_i+1\}} f,\qquad
R_j(c)=\|e^{S_j/2}h_{j-1}'\|,\qquad R_0(c)=\|f\|.
```

Here and for $`h_j'`$ the block index starts at 1. In particular
$`\|h_j'\|\le R_j`$. The lemma will follow from

```math
d_j^{-1}\int_{I_R} e^{-a_j}R_j(c)^2\,dc
  \ll_A L^{-A}\|f\|^2\qquad(1\le j\le n), \tag{18}
```

since on the last crossing condition the bound $`e^{1-a_j}e^{S_{\le j}}`$
suffices. This also covers the continuous majorant in §1.

To bound $`R_j`$ use (6)–(7) just on $`G_j`$ with all parameters one.
The input $`h_{j-1}'`$ still has at most $`L`$ positive indices in
this block, since all previous operations use other coordinates.
The exponent of the right triangular product has norm $`O(1)`$
on that subspace, by $`H_j-H_{j-1}\ll 1/L`$. Thus its difference
from the identity, applied to $`h_{j-1}'`$, has norm bounded by

```math
O\left(\|A_j(c)h_{j-1}'\|
  +\sqrt{L/R}\|h_{j-1}'\|\right),
```

using the exponential series. By (6) we obtain for some fixed $`C`$

```math
R_j(c)\le \exp\!\left(\tfrac12(H_j-H_{j-1})+C_j+
  C L/\sqrt R\right)
  \left(R_{j-1}(c)+C\|A_j(c)h_{j-1}'\|\right).
```

Now $`A_j(c)`$ acts on a new block. It commutes with all preceding
score operators, and $`A_j(c)f`$ retains (13) on all preceding
blocks. Thus (17), dropping all earlier caps, gives

```math
\|A_j(c)h_{j-1}'\|^2\ll
\exp\!\left(a_{j-1}-\tfrac14 D^2\log t_{j-1}\right)
\|A_j(c) f\|^2. \tag{19}
```

This applies also for $`j=1`$ as noted after (17).

Iterate the recurrence from $`0`$ to $`j`$ at fixed $`c`$.
The squared factor from blocks $`i+1,\ldots,j`$ is bounded by

```math
O\!\left(e^{2(t_j-t_i)-(H_j-H_i)}\right)
```

by (15) and $`n L/\sqrt R=o(1)`$. Use Cauchy–Schwarz with cost
$`n+1`$ on the resulting sum. After multiplying by $`e^{-a_j}d_j^{-1}`$
the squared factor from those blocks costs at most

```math
O\!\left(L^2 e^{t_i-a_i}\right)
```

by the choice (11). The initial term $`R_0^2`$ therefore contributes
$`O(L^2\exp(-2t_0-b\sqrt L))\|f\|^2`$ to (18) before the Cauchy
cost. For the term from $`A_{i+1}`$, combine (19) and (16) to bound
its contribution by

```math
O(L^3 t_i^{-D^2/4})\|f\|^2.
```

Since $`t_i\ge L^{1/3}`$ and $`D\to\infty`$, this dominates every
fixed polynomial loss from Cauchy and the two sums over stages.
It proves (18) and hence (14).
