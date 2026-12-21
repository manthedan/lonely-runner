# From the original graph to two degree ranges

[Statement](README.md) · [High degree](dense.md) · [Mixed graphs](graphs.md)

## 1. Normalization

Suppose the graph assertion fails at some fixed $`\alpha`$ in the stated range. Put

```math
\beta_0=3-1/\alpha<.30.
```

Use [Active Lifts, Normalization §§1–3](../active-lifts/normalize.md#1-fixed-hypotheses-first) with **one** sequence. At fixed assignment exponent, limiting $`\log_N h`$ and positive lower bound on $`\log_N\ell`$, minimize first $`\lim\log_N P`$, then $`\lim\log_N(P/\ell)`$. Use limits on subsequences throughout. Write

```math
\nu=\lim\log_P N,\qquad \beta=3-\nu,\qquad
k=2+\lim\log_P h,\qquad t=\lim\log_P(P/\ell).
```

Subpower is equivalent in bases $`N,P`$. From now on all count and degree exponents are to base $`P`$, with uniform subpower factors allowed. We have

```math
\lambda=P/\ell,\qquad R=K/\lambda^2,\qquad
K\asymp_*P^k,\quad R\asymp_*P^{k-2t},\quad
Y\asymp_*P^{k+1-\beta},\quad X=PY,\quad T=PX. \tag{2}
```

For precision, the scale checks for the cited normalization are as follows.

* If $`\nu\ge3`$ and $`k>2`$, [Dense Completion, Lemma 1](../dense-completion/README.md#1-a-graph-lemma) applies directly. Otherwise the first steps give $`t\le\max(0,\beta)`$, using $`K/Y=P^{2-\nu+o(1)}`$ and the strict saving in $`KP/(\lambda Y)`$ if this bound fails. For the small divisor step $`\nu>2.6`$ gives the required saving in $`P^{1.2}K/X`$. We may take prime multipliers after a common subpower cofactor change. The resulting graph still obeys (1) with the same exponent by pulling back each family. It has the same limiting exponents, so a later construction retaining $`P,h`$ and lowering $`t`$ still contradicts minimality.
* We have $`\asymp_*K`$ rows each with $`\asymp_*\ell`$ labels and $`\lesssim R`$ original bins, and may use the multiplicity bounds $`\lesssim P^t`$ at a fixed bin and label, $`\lesssim P^{1+t}`$ at a fixed bin. The selected ordered pairs $`\Omega`$ number $`\asymp_* RP^2`$. At a pair write the first edge as

```math
qx-b=I+O(P^{o(1)}/Y)
```

with integer $`I`$ and original bin $`b`$, and let $`r`$ be the second label. Take representatives in $`[0,1)`$. For $`t>0`$, fixed $`b,r`$ and rational $`f`$ of height at most $`P^{1000}`$ we have

```math
\#\{\text{pairs there with } f\equiv-I\bmod q\}<P^{1-\xi} \tag{3}
```

for some fixed $`\xi>0`$, requiring a unit denominator. This is [the class selection](../active-lifts/normalize.md#2-pairs-and-classes). For each $`t>0`$ one can take a sufficiently large fixed number of labels and then $`\xi`$ sufficiently small as in [Prime Paths §2](../prime-paths/setup.md#2-the-pairs-to-be-used). At $`t=0`$ take all pairs of distinct labels.
* At coarse bins $`z`$ of width comparable to $`P/Y`$, write $`m_{r,z}`$ for the number of original bins $`b`$ with $`\|r b-z\|\lesssim P/Y`$ and $`A_z=\sum_r m_{r,z}`$, using all positive integer multipliers in the common range and enough slack. Select a band $`A_z\asymp_*P^{1+\sigma}`$ accounting for $`\gtrsim RP^2`$ pairs via $`qr x`$ in $`z`$. As in [Prime Paths, Bins §2](../prime-paths/bins.md#2-the-coarse-bin-range), $`\sigma\ge0`$. Put

```math
\zeta=(\beta-2t)_+,\qquad
\rho_0=\max(\zeta,\sigma),\qquad \delta=\rho_0 1_{\{\sigma>\zeta\}}.
```

Then $`\delta\le t`$, and we may retain the same count with $`m_{q,z},m_{r,z}\lesssim P^{\rho_0}`$ at each pair.

Use [the two margins (4)](../active-lifts/normalize.md#3-the-comparison-for-four-edges) there. Their use of Branch Parity requires $`t,\rho_0<1/3`$, true since $`\max(t,\rho_0)\le\max(0,\beta)`$. In the remaining case $`\beta\le0`$ we have $`k=2`$ and both margins are positive, impossible. For $`0<\beta<1/4`$ the margins are at least $`1-4\beta`$ and $`4-k-3\beta`$, both positive by $`k\le 2+3\alpha`$. Thus

```math
1/4\le\beta\le\beta_0,\qquad
2\le k\le 2+(3-\beta)\alpha<3.019,\qquad
0\le t\le\beta,\qquad k-3+5\beta\le5\beta_0. \tag{4}
```

The last bound follows by maximizing the expression at $`\beta=\beta_0`$.

The second margin remains positive. If $`\delta=0,\rho_0>0`$, the first is at least $`1-4\beta+2t`$, forcing $`t\le2\beta-1/2<.10`$. Otherwise it is at least $`1-4t+2\sigma`$ since $`\rho_0=\delta=\sigma`$. We obtain the alternatives

```math
t<.10,\qquad\text{or}\qquad t\ge1/4,\quad 0\le\sigma\le 2t-1/2.
\tag{5}
```

## 2. A last restriction from completion

In the second alternative $`\zeta=0`$ and

```math
0\le\sigma\le\beta-t<.05. \tag{6}
```

Indeed suppose $`\sigma>\beta-t`$. Use [Dense Completion §2](../dense-completion/completion.md#2-two-labels-at-a-row) at the chosen band. Its hypothesis (4) there can be replaced here by the following checks in that proof. The square bounds use $`RP/Y=P^{\beta-2t+o(1)}\lesssim1`$ and $`K/Y\lesssim1`$. The final comparison of the mean term uses, with $`R_1\asymp_*P^\sigma`$ denoting the band parameter called $`R`$ there,

```math
KP/(\lambda R_1 T_1Y)
  \lesssim P^{\beta-t-\sigma}
```

for its $`1\lesssim T_1\lesssim R_1`$. This saves a fixed power. Thus on $`\gtrsim K`$ rows a new graph uses $`\gtrsim P/T_1`$ labels per row and $`\lesssim K/T_1^2`$ bins. It preserves (1) on those rows. Since $`\sigma\le2t-1/2<t`$, the loss exponent $`\lim\log_P T_1`$ is strictly smaller than $`t`$, impossible by minimality. This proves (6).

## 3. The candidate parameter

In both alternatives we will use [Active Lifts, Candidates §§2–4](../active-lifts/candidates.md#2-a-candidate-on-two-legs) with a fixed upper exponent $`\gamma<1.50`$ for $`W^2/T`$. The proof there applies for any fixed $`\gamma<2`$ in place of its stated upper bound $`1.30`$. It uses this numerical upper bound only to ensure $`W^2/(P^2T)=o(1)`$ for uniqueness on the exceptional legs. Its lattice count gives $`\lesssim P^\omega`$ candidates per leg with $`\omega=(\gamma-1)_+`$ as stated. The sufficient condition in its §3 for obtaining a single candidate is that the endpoint degree exponent exceed $`2\omega`$. For the first four-step count in either alternative here, we use its §§1–2 regardless of this latter comparison.
