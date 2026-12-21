# Matching at a state

[Main results and proof index](README.md)

## 1. Coordinates and weights

Use the weighted inputs (8), keeping all restrictions from [Inputs](inputs.md). We may impose in addition

```math
\sum_{\log r\le h^D}v_r((z,n_z))\le h^2 \quad(h\ge H_*,\ h\text{ integral}). \tag{9}
```

Indeed for the original inputs the divided pair bound at $`x,z`$ gives $`O_D(1+\log h)`$ in expectation at each $`h`$ by summing $`O(1/(r-1))`$ and allowing at most $`K`$ choices of $`y`$ on $`R_s\le K`$. Thus the total cost is $`o(1)`$ by summing over integers $`h\ge H_*`$. The subsequent shifts can only decrease this sum.

Use [Last Prime, Pairing §1](../last-prime/pairing.md#1-selection-weights) without clipping for the moment. Thus there is a uniform choice of $`R`$ from at least $`B`$ allowed common primes, and at fixed anchors the state is $`(S,l_0,v)`$ given by

```math
\begin{aligned}
  n_x&=P_0J+Xl,\qquad n_y=Q_0J+Y_0l,\qquad XQ_0-Y_0P_0=1,\\
  J&=SU_i,\quad U_i=\pm p_i R_i,\quad S>0,\quad
    v=\frac{N(xt-n_x)}s\frac{W_s}{J},\\
  l&\equiv (U_i/r^{v_r(U_i)}) l_0\bmod r^{v_r(\gamma)}
    \quad(r\mid\gamma).
\end{aligned}
```

Use $`i`$ for an index $`(z_i,a_i,b_i,c_i,p_i)`$ with the same notation for an underlying branch if $`R_i`$ and sign have been specified. Write $`w_i/p_i`$ for the weights at this state as in that reference, and set

```math
\begin{aligned}
  d\mu&=N^{-2}\sum_{x,y}\sum_{S,l_0}
    \frac{dv}{\gamma S B\log(W_s/S)},\\
  F&=\sum_i w_i/p_i,\qquad
    d\Pi_{ij}=\frac{w_iw_j}{p_i p_j}\,d\mu.
\end{aligned}
```

The measure $`\mu`$ has bounded mass with the ranges on $`v,\log(W_s/S)`$ of that reference, and $`\int F\,d\mu\asymp1`$. Its branch-density calculation gives

```math
\sum_{i:p_i=q}w_i\ll(\log q)^{1/4},\qquad
w_i\ll W_{z_i}\,1_{\{\text{unit tests of (8)}\}}. \tag{10}
```

In fact for fixed signed $`U_i`$ there are at most $`K`$ possible extensions by the retained count cutoff. At any fixed index the unit tests are read on the contributing branches. We can also use the second inequality after restricting to any subset of these branches.

Let $`\Pi`$ sum over all ordered choices. Discard

```math
p_i=p_j,\quad p_i\mid u_j,\quad p_j\mid u_i
```

at cost $`O(P_N^{-c})`$ for some fixed $`c>0`$, by (7), (10), symmetry and integration against $`F`$.

For the other pairs take the output of [Last Prime, Reversal §1](../last-prime/reversal.md#1-output-at-a-variable-width), with $`U'=p_i p_j`$ replacing the input multipliers. Write $`J'=S U'`$, $`l'`$ for its matched residue and $`t'`$ for the time. This gives hits at radius $`s'/N`$ for $`s'=s2^{-m}`$, with

```math
s J'/(\lambda W_s)\le s'<2s J'/(\lambda W_s).
```

Integrality of the two extensions, ranks at most $`K`$ of both anchors and scaling of the two triangles hold just as there, with no distinctness needed between the two extension centers. The centers coincide exactly for repeated directions $`\lambda_{*,i}=\lambda_{*,j}`$. Note for all outputs

```math
\lambda^2 s'/(4N)\le |z_i t'-n'_{z_i}|\le s'/N \tag{11}
```

and likewise for $`j`$, by scaling the errors by $`|J'/J_i|`$.

## 2. A crossing at the chosen prime

Take a repeated direction and write

```math
A_{ij}=u_j/(u_i,u_j),\qquad A_{ji}=u_i/(u_i,u_j).
```

We first remove pairs where $`q=p_j`$ divides $`u_j`$. Since $`q\nmid u_i`$, at this prime $`x,y`$ have the same level $`e\ge1`$, $`z_j`$ is lower and $`z_i`$ has level at least $`e`$. At the output $`n'_x,n'_y`$ are units, while $`q\mid D'_{xz_i}`$ by scaling from input $`i`$ since $`R_i>L^2`$. If $`v_q(z_i)=e`$, the numerator of $`z_i`$ must be a unit by agreement with $`x`$, impossible at the same center as $`z_j`$. Thus $`v_q(z_i)>e`$.

For fixed $`q`$, the first inputs with $`q\mid(z_i,n_{z_i})`$ here have mass $`O_K(1/q)`$, using the original pair $`x,z_i`$ and at most $`K`$ hits for $`y`$. Indeed $`q`$ is outside $`\mathcal D_i`$ by the higher level, so the divisibility persists back to the input before all shifts. Discard these at a summable cost $`O_K((\log q)^{1/4}/q^2)`$ in $`\Pi`$ by (10).

For the remaining inputs the residue matching gives

```math
n'_{z_i}=(p_iq/U_i)n_{z_i}
  +(z_i/\gamma)\big(l'-(p_i q/U_i) l_i\big),
  \qquad l'\equiv(p_i/U_i)l_i\bmod q^e. \tag{12}
```

The equality follows from the normal, using rational arithmetic with denominators that are units at $`q`$ in the last summand combined. Since $`n_{z_i}`$ is a unit while $`v_q(n'_{z_i})\ge v_q(z_i)-v_q(z_j)\ge2`$, we must have $`v_q(z_i)=e+1`$.

Dividing (12) by $`q`$ and reducing gives

```math
n_{z_i}+\frac{z_i}{q\gamma}(1-q)l_i=0\bmod q. \tag{13}
```

This test does not use $`R_i`$ or the sign. It also holds on the original triple before any shifts. A translation by a multiple of $`r^{-e_r}`$ with $`r\ne q`$ changes $`l_i`$ by a multiple of $`\gamma/r^{e_r}`$, divisible by $`q^e`$, and changes $`n_{z_i}`$ by a multiple of $`q`$.

For the original triples at fixed $`q`$ satisfying these levels and (13), translate uniformly by $`j/q^e`$. Require both new anchor numerators to be units at $`q`$, retaining at least half the shifts for large $`q`$. Then the reduced denominators of the anchors can only increase by divisibility, so both retain ranks at most $`K`$. Conversely at a translated time we have at most $`K^2`$ choices of the two anchors per ordered pair of distinct centers. They specify $`e`$, and there are at most $`K`$ admissible $`z_i`$ since every hit on a multiple of $`q^e`$ persists in any one witnessing inverse shift with $`R_s\le K`$. For each choice at most $`1/q`$ of inverse shifts satisfy (13), since $`l_i`$ moves by the unit $`\gamma/q^e`$ per step and $`n_{z_i}`$ is fixed modulo $`q`$. Thus the original triple measure of this event is $`O_K(1/q)`$ by $`\mathcal E_s(1)\ll1`$. The same bound passes to the weighted inputs by transport.

As before, (10) pays for all partners at $`q`$. Summing and using symmetry, the repeated directions with $`p_j\mid u_j`$ or $`p_i\mid u_i`$ cost $`O(P_N^{-1/2})`$.

## 3. The remaining repeated directions

We have

```math
z_i\asymp z_j,\qquad
  \frac{A_{ij}}{A_{ji}}\asymp\frac{f_i}{f_j},\qquad
v_r(n_{z_i})\ge v_r(z_i/G_i)+v_r(A_{ij})\quad(r\mid A_{ij}), \tag{14}
```

and the same inequality with indices exchanged in the last test. These are [Divisor Scales (6)–(7)](../divisor-scales/count.md#1-which-factors-must-be-active), using only displacement scaling, comparable errors and the common direction, without its factor-count restriction. The exception $`r=p_j`$ there cannot occur by §2.

For $`r\ge U`$ dividing $`A_{ij}`$, (14), the square and two-divisible exclusions give $`v_r(A_{ij})=1`$ and the $`r`$-bit of $`i`$ active in $`\mathcal R_{0,i}`$ as in the same reference. If $`\log r\ge(\log\log p_i)^D`$ then $`r\notin\mathcal T`$, which is the same for both indices. Use both directions of these statements.

Put

```math
h=\left\lceil\log\log\max(p_i,p_j,P^+(A_{ij}A_{ji}))\right\rceil
```

using $`P^+`$ for the largest prime divisor, with $`P^+(1)=1`$. Thus $`H_*\le h\le B/3`$ eventually. Orient to have the maximum either $`q=p_j`$ or a divisor of $`A_{ij}`$. Write $`A_{ij}=m_0M`$ with $`m_0`$ supported on primes with $`\log r<h^D`$. Its logarithm is at most $`h^{D+2}`$ by (9) and (14), as for the corresponding small part of $`A_{ji}`$. At the first input the following expression lies in a union of at most $`\exp((\log2)h/10+o(h))`$ unit intervals prescribed before reading any bits of its marked orbit:

```math
\log M+\log q=
  \log A_{ji}-\log m_0+\log f_i-\log(f_j/p_j)+O(1). \tag{15}
```

Indeed (15) follows from (14). The large part of $`A_{ji}`$ has at most $`2^{h/10}`$ choices by (2) at $`i`$, since it divides $`u_i`$, is squarefree and uses only primes outside $`\mathcal T`$ through log-log $`h`$. The smaller parts cost $`O(1+h^{D+2})`$ intervals in total per choice. As in [Divisor Scales §2](../divisor-scales/count.md#2-the-list-before-using-any-bits), the factor $`f_j/p_j`$ divides $`S\mid J_i`$ with only $`\exp(o(h))`$ possibilities determined from $`J_i,h`$, using the retained block and divisor tests and $`p_j`$ maximal up to $`L^2`$. These data are all invariant on the orbit of $`i`$.

At fixed $`i`$ the partner cost at $`q`$ is $`O(e^{h/4}/q)`$ by (10). We may bound it by summing over all $`q,M`$ as in (15) with

```math
h-1<\log\log\max(q,P^+(M))\le h.
```

The squarefree $`M`$ has at most $`h/10`$ prime factors by (2) at $`j`$, all of which must be active at $`i`$ and outside $`\mathcal D_i`$. This bound on the partner sum is independent of $`R_i`$ and of shifts at primes in $`\mathcal D_i`$. Hence integrate it against the original full measure on good marked orbits of bounded total mass at the selected $`Q`$. The maximum prime cannot occur in $`m_0`$, since $`e^{h-1}>h^D`$ for large $`h`$. At each eligible $`M`$ the cost of activation is $`1/M`$.

Take out the largest prime in $`qM`$. Once the other factors are fixed, the reciprocal sum for this prime is $`\ll e^{-h}`$ for each interval in (15) by the prime counting bound. The remaining reciprocal cost is at most

```math
(1+h+O(1))\sum_{\ell\le h/10}\frac{(h+O(1))^\ell}{\ell!}
  \le \exp\big((1+\log 10)h/10+o(h)\big).
```

Here the single extra factor allows for $`q`$ when it is not the largest prime, and squarefree products are counted without order. Combining with (15) and $`e^{h/4}`$ leaves $`O(e^{-h/4})`$ at each $`h`$. Summing and reversing orientations, all the pair deletions so far cost

```math
O(e^{-H_*/5}). \tag{16}
```

This estimate is before any clipping.
