# A tensor estimate with two unequal weights

[Main results and proof index](README.md)

## 1. Statement

Let $`x\to\infty`$ and use any finite sets of primes $`\mathcal B\subseteq[1,x]`$ such that

```math
\min \mathcal B\longrightarrow\infty,\qquad
H=\sum_{p\in\mathcal B}1/p\sim\log\log x,
  \qquad \sup_{\sigma\in I}
  \left|\sum_{p\in\mathcal B}p^{-1+i\sigma}\right|=o(H)
```

for every fixed compact interval $`I`$ of the real line avoiding zero. The last hypothesis follows from the other two by the elementary Euler product argument in [Coincidences §1](../marked-completion/aliases.md#1-two-estimates-for-primes).

Take two fixed disjoint compact real intervals $`I_L,I_R`$. Let $`E_i=L^2(I_i;\mathcal H_i)`$ for $`i=L,R`$ and arbitrary Hilbert spaces $`\mathcal H_i`$. Write $`\tau,\tau'`$ for the output and input variables respectively. For each subset $`T\subseteq\mathcal B`$ take any contraction $`C_T:E_R\to E_L`$. We shall apply matrix multipliers to the $`C_T`$. A monomial multiplier $`Me^{ia\tau+ib\tau'}`$ with $`M`$ a scalar matrix means the operator

```math
M\otimes (e^{ia\tau} C_T e^{ib\tau'}).
```

Extend by linearity to finite sums. This convention requires no integral kernel for $`C_T`$.

Fix $`0<\epsilon<1`$. Put

```math
a=\sqrt2,\qquad
s_L=(1-\epsilon)\sqrt a,\qquad s_R=(1-\epsilon)/\sqrt a,
  \qquad w=a s_R,\qquad d=(1+a s_R^2)/2.
```

At prime $`p`$ use $`Z=\exp(-i(\tau-\tau')\log p)`$ and $`A=1+Z`$. For any constants $`|u_p|\le 2`$ define

```math
M_{p,0}=
  \begin{pmatrix}
1-2/p&-w/\sqrt p\\
  -s_R A/\sqrt p &u_p/p
\end{pmatrix},
  \qquad
M_{p,1}=
  \begin{pmatrix}
A/p&s_R A/\sqrt p\\
s_L Z/\sqrt p&s_Ls_R Z
\end{pmatrix}.
\tag{1}
```

Use the multiplier $`\bigotimes_{p\in\mathcal B}M_{p,1_{p\in T}}`$ on $`C_T`$ and sum the resulting operators over all $`T`$. Denote the sum by $`S`$, mapping $`\ell^2(2^{\mathcal B})\otimes E_R`$ to $`\ell^2(2^{\mathcal B})\otimes E_L`$.

**Proposition.** Uniformly in the contractions and constants above,

```math
\|S\|\le \exp\big((\sqrt2-3/2+o(1))H\big).
\tag{2}
```

The estimate still holds for the following sum of perturbations in addition to $`S`$. For each $`D\subseteq\mathcal B`$ with $`D\ne\varnothing`$ apply (1) only to primes outside $`D`$. On $`D`$ use any single matrix unit in place of the whole product there. Allow a fresh family of contractions indexed by $`T\subseteq\mathcal B\setminus D`$, and multiply the sum over $`T`$ by any scalar of modulus at most $`\prod_{p\in D}C p^{-3/2}`$. Include up to $`C^{|D|}`$ such expressions for every $`D`$, with $`C`$ fixed.

In particular take any $`C_0<\infty`$ and restrict the output to subsets $`B`$ of size $`b`$ and input to subsets $`B'`$ of size $`b'`$ where

```math
C_0 H\ge b\ge b'\ge0.
```

If $`-2 C_0\log(1-\epsilon)\le 1/100`$, multiplying this restriction by $`s_L^{-b}s_R^{-b'}`$ still leaves norm at most $`\exp(-.07H)`$ for all sufficiently large $`x`$. Indeed the multiplier is $`(1-\epsilon)^{-b-b'}a^{(b'-b)/2}\le\exp(H/100)`$. Thus summing all such restrictions costs at most a polynomial factor in $`H`$.

## 2. The two local weights

Use the positive matrices

```math
W_{p,1}=\begin{pmatrix}a/p&w/\sqrt p\\ w/\sqrt p&d\end{pmatrix},
  \qquad W_{p,0}=1-W_{p,1}.
```

Indeed $`ad-w^2=a(1-a s_R^2)/2>0`$, $`d<1`$, and every prime in use tends to infinity. Write

```math
K_p^2=\left\|\sum_{j=0}^1 M_{p,j}W_{p,j}^{-1}M_{p,j}^*\right\|.
```

In this section we allow $`\tau'`$ to move off its real interval by at most $`1/(H^2\log x)`$ in the complex plane, keeping $`\tau`$ real. Thus $`|Z|=1+O(H^{-2})`$ and $`Z`$ differs by $`O(H^{-2})`$ from its value on the real interval.

Omit the subscript $`p`$. The two columns of $`M_1`$ are proportional, with second column $`s_R\sqrt p`$ times first. This is also the ratio of the entries in the first row of $`W_1`$. Therefore

```math
M_1 W_1^{-1} M_1^* =
  \frac1a
\begin{pmatrix}A/\sqrt p\\s_L Z\end{pmatrix}
\begin{pmatrix}A/\sqrt p\\s_L Z\end{pmatrix}^*.
```

For $`M_0`$ its first row agrees with the first row of $`W_0`$ up to an addition $`(a-2)/p`$ in the first coordinate. The inverse of $`W_0`$ is bounded in norm in terms of $`\epsilon`$. It follows that

```math
M_0 W_0^{-1} M_0^*=
  \begin{pmatrix}
1+(a-4)/p+O_\epsilon(p^{-2})&
  -s_R\overline A/\sqrt p+O_\epsilon(p^{-3/2})\\
  -s_R A/\sqrt p+O_\epsilon(p^{-3/2})&O_\epsilon(1/p)
\end{pmatrix}.
```

In the sum the upper right entry is $`O_\epsilon((H^{-2}+p^{-1})/\sqrt p)`$, since $`s_L/a=s_R`$ and $`A\overline Z-\overline A=|Z|^2-1`$. The lower diagonal entry is $`(1-\epsilon)^2+O_\epsilon(H^{-2}+p^{-1})`$, hence smaller than the upper one by a fixed amount. The quadratic formula raises the upper entry by at most a constant times the squared modulus of the off-diagonal. In particular

```math
\log K_p=
  \frac{-2+a/2+|A|^2/(2a)}p
  +O_\epsilon\left(\frac1{p^2}+\frac1{p H^2}\right).
\tag{3}
```

The prime hypothesis and the separation of the intervals give $`\sum |A|^2/p=2H+o(H)`$ uniformly in this range. Consequently

```math
\prod_{p\notin D} K_p
  \le \exp\left((\sqrt2-2+o(1))H+
  O_\epsilon\Big(\sum_{p\in D}1/p\Big)\right).
\tag{4}
```

Here and below the products are over the primes in $`\mathcal B`$ outside $`D`$. The error $`o(1)`$ is uniform in $`D`$.

## 3. A single input frequency

Fix $`D`$, allowing the empty set. The matrix unit on $`D`$ is a contraction, so we omit those tensor coordinates. At a fixed complex point $`z`$ in the permitted neighborhood of $`I_R`$, replace $`\tau'`$ in the multipliers by $`z`$. This freezes just the multipliers. The contractions $`C_T`$ still use the full input space $`E_R`$. Let $`S_D(z)`$ be the resulting sum over subsets $`T`$ of $`\mathcal B\setminus D`$ without the extra scalar. We claim

```math
\|S_D(z)\|\le\sup_{\tau\in I_L}\prod_{p\notin D} K_p(\tau,z).
\tag{5}
```

Indeed let $`W_T`$ and $`M_T`$ be the respective tensor products in those coordinates. On an input $`f`$, the output at $`\tau`$ is a row operator with entries $`M_T(\tau,z)W_T^{-1/2}`$ applied to the column with entries

```math
\big((W_T^{1/2}\otimes C_T)f\big)(\tau).
```

By tensoring the sum of two matrices defining $`K_p^2`$, the norm of this row is exactly $`\prod K_p(\tau,z)`$. Integrate the squared bound. The sum of squared column norms after integration is at most

```math
\sum_T\langle (W_T\otimes 1) f,f\rangle=\|f\|^2,
```

using $`\sum_T W_T=1`$. This proves (5). It is essential that the weights are independent of the output frequency.

## 4. Restoring a continuum of input frequencies

Put $`r=1/(H^2\log x)`$. Split $`I_R`$ into at most $`X=O_{I_R}(1+1/r)`$ consecutive pieces of length at most $`r`$. For $`f`$ supported in one such piece centered at $`c`$ the operator with the true multipliers sends $`f`$ to

```math
\int_0^{2\pi} S_D(c+r e^{i\theta})
  \left[\frac{f(\tau')}{1-(\tau'-c)e^{-i\theta}/r}\right]
  \frac{d\theta}{2\pi}.
```

The input in brackets denotes multiplication by a bounded scalar function on that piece. This identity follows from the Cauchy formula on each monomial before taking the finite sum. The denominator has modulus at least $`1/2`$. Thus (4) and (5) bound the norm on this piece by twice the right hand side of (4). Orthogonality of the input pieces and Cauchy–Schwarz cost at most $`\sqrt X=\exp(H/2+o(H))`$ to sum their outputs. This is (2) for $`D=\varnothing`$. For all perturbations the additional factor is at most

```math
\prod_{p\in\mathcal B}
  \left(1+C^2p^{-3/2}\exp(O_\epsilon(1/p))\right)=1+o(1).
```

This completes the proof.

The weighted row estimate in §3 adapts the finite-frequency calculation in the preliminary note on operator norms with signed annuli by the audit collaborator. The two asymmetric weights here permit the same row estimate at all output frequencies simultaneously.

## 5. A rough bound for tails

The same proof, allowing $`I_L=\mathbb R`$ and $`I_R`$ any interval of length one, gives the bound $`\exp(O_\epsilon(H))`$ throughout, including perturbations. Indeed use $`|A|\le 2+O(H^{-2})`$ in (3) with no cancellation over primes. The row estimate uses the supremum over output frequencies, so no output length enters. Splitting inputs into intervals $`[j,j+1)`$ and summing by Cauchy with weights $`(1+|j|)^{-2}`$ gives

```math
\|S f\|\le \exp(O_\epsilon(H))\,\|(1+|\tau'|)f\|_2.
\tag{6}
```

The same conclusion with the size restrictions and multiplier of §1 follows with constants allowed to depend also on $`C_0`$. All sizes may be summed over at polynomial cost. This permits replacing a smooth real test by its truncation when its first Sobolev norm on the discarded tail decreases faster than every exponential in $`H`$.
