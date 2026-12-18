# Dispersion of small-prime valuations

[Main results and proof index](README.md)

Let $`P`$ be as in [the prime product lemma](cutoff.md), $`H=H_B`$ and $`B=B_j`$ its sequence of cutoffs. The primes and the cutoff always refer to the limiting system, after $`N\to\infty`$. We show that nonzero bounded vectors with a sufficiently regular spectral measure force sums of valuations of the winning labels to disperse on a scale larger than $`\sqrt H`$.

## 1. Phase separation

Use $`\mathcal R,\mathcal D`$ and $`V_p`$ from [the center action](centers.md#3-bounded-functions). A fixed unit character in $`\mathcal R`$ is immaterial and we remove it. Suppose $`h`$ is bounded and square integrable, and its spectral measure for $`\mathcal R`$ has density in $`L^{1+\epsilon}`$ for some $`\epsilon>0`$.

Let $`M_B`$ be a unitary satisfying, for a fixed nonzero real $`\beta`$,

```math
V_p M_B=e^{-i\beta/\sqrt H}M_B V_p
  \quad(p\in P,\ p\le B). \tag{1}
```

We claim

```math
\langle M_B h,h\rangle\to0. \tag{2}
```

Use $`c>0`$ with $`e^{-ic\beta}\ne1`$ in the prime product. First take a smooth real convolution $`h_w`$ as in [the strong convergence result](centers.md#3-bounded-functions). Denote the joint spectral variables of $`\mathcal R_{1/q}`$ and $`\mathcal D_{-u}`$ by $`\theta,t`$ and write

```math
z_p=\theta_p p^{-it},\qquad
Z_B=\frac1H\sum_{\substack{p\in P\\p\le B}}z_p p^{-1/2}.
```

In the joint spectral measure of $`h_w`$ we have $`Z_B\to1`$ in measure. Indeed

```math
\log |A_B|=c\sqrt H\,(\operatorname{Re} Z_B-1)+O_c(1)
```

by the Taylor estimate, and $`A_B\to1`$ in measure by (5) there. Further $`\limsup |Z_B|\le1`$ almost everywhere. This follows from the exponential maximum estimate in [the cutoff proof](cutoff.md#1-an-estimate-on-haar-measure) on each fixed compact interval, applied also with each of a countable dense set of common phase rotations. The resulting full Haar measure set of $`\theta`$ has full measure here. These two facts imply the assertion.

Replace each $`V_p`$ in $`A_B`$ by $`e^{-i\beta/\sqrt H} V_p`$, obtaining $`A_B'`$. In the same spectral coordinates,

```math
\log(A_B'/A_B)=
  c\sqrt H\,(e^{-i\beta/\sqrt H}-1) Z_B + O_{c,\beta}(H^{-1/2}).
```

Use the sum of the logarithms defined near one. The error follows by summing $`O(\lambda^2 p^{-1}|\beta|/\sqrt H)`$. Hence $`A_B'\to e^{-ic\beta}`$ in measure. The uniform integrability in [the cutoff argument](cutoff.md#2-applying-the-maximum-estimate) also applies with this varying rotation, since the Haar moment bounds at every $`B`$ are unchanged. Thus $`A_B'h_w\to e^{-ic\beta}h_w`$ in norm. Now (1) gives

```math
\langle M_B h_w,A_B^* h_w\rangle
  =\langle M_B A_B' h_w,h_w\rangle.
```

Using strong convergence on both sides proves (2) for $`h_w`$. The approximation of $`h`$ by these convolutions proves (2) itself. The unitaries need no common limit.

## 2. Restricting the primes

Both the cutoff proof and §1 apply along any sequence with $`H_B\ge 2^{j-1}`$ for all sufficiently large $`j`$, by the same summability. We can therefore choose each $`B_j`$ as the least cutoff with

```math
H_j^*=\sum_{p\le B_j}1/p\ \ge 2^j,
```

independently of $`P`$. We have $`H/H_j^*\to1`$.

Let $`J_j`$ be any predetermined subset of the primes through $`B_j`$ with reciprocal sum at least $`\alpha H_j^*`$ for fixed $`\alpha>0`$. In (1) we may impose the phase $`e^{-i\beta/\sqrt{H_j^*}}`$ on $`J_j\cap P`$ and require commutation at all other primes of $`P`$ through $`B_j`$. To prove this, pass to any subsequence with the proportion

```math
H^{-1}\sum_{p\in P\cap J_j} 1/p \longrightarrow b
```

convergent, so $`b\ge\alpha`$. We claim in the joint spectral measure of $`h_w`$ that

```math
Z_{B,J}=\frac1H\sum_{p\in P\cap J_j}z_p p^{-1/2}\to b
  \quad\text{in measure}. \tag{3}
```

Here is the Haar bound needed for this claim. For fixed complex $`d_1,d_2`$ and $`d_p=d_1`$ on $`J_j`$, $`d_p=d_2`$ off $`J_j`$, set $`W(t)=2\operatorname{Re}\sum_{p\in P,p\le B_j} d_p z_p p^{-1/2}`$. Then on each fixed compact interval,

```math
\mathbb E\sup_t e^{W(t)}\ll_{d_1,d_2,I}
\exp\left(H+\sum_{p\in P,p\le B_j}|d_p|^2/p\right).
```

Indeed rotate each Haar phase separately. The moment at a fixed point follows by the Taylor expansion with error $`O_{d_1,d_2}(p^{-3/2})`$ in the logarithm. Under the tilted measure the derivative has mean zero by symmetry at each coordinate and standard deviation $`O_{d_1,d_2}(\log B)`$, as in [the cutoff estimate](cutoff.md#1-an-estimate-on-haar-measure). Integrating the derivative proves the bound.

Thus along our subsequence, simultaneously for all complex rational $`d_1,d_2`$, almost surely

```math
\limsup \ 2\operatorname{Re}\big[d_1 Z_{B,J}+d_2(Z_B-Z_{B,J})\big]
  \le 1+b|d_1|^2+(1-b)|d_2|^2.
```

Indeed the probability of any fixed excess is summable. Pass further to almost sure convergence $`Z_B\to1`$ in the joint spectral measure. The bound makes $`Z_{B,J}`$ bounded, and at any limit point $`w`$ we may take $`d_2=1`$, $`d_1=1+\epsilon`$ for arbitrary complex $`\epsilon`$, by continuity. This gives $`2\operatorname{Re}(\epsilon(w-b))\le b|\epsilon|^2`$, so $`w=b`$. This proves (3). The proof of §1 now gives (2), using $`c`$ with $`e^{-ic\beta b}\ne1`$, on every such subsequence.

## 3. A test for dispersion

For a finite prime set $`J`$ put

```math
\Omega_J(v)=\sum_{p\in J}\nu_p(v).
```

Use any fixed clock $`j_0`$ and its centered window $`E`$ of radius $`K`$. Give each label the numerical value $`\Omega_{J_j}(v)`$, and allow a center $`r_{j,N}\in\mathbb R`$ depending on $`N`$ and $`j`$. For a fixed $`D>0`$ let $`E_j`$ restrict the winning label in $`E`$ by

```math
|\Omega_{J_j}(v)-r_{j,N}|\le D\sqrt{H_j^*}.
```

For every $`h`$ as in §1,

```math
\int_{E_j\times\mathbb R}|h|^2\to0. \tag{4}
```

Use the construction of [the center space](centers.md#1-counting-measure-on-centers), including the indicated sets and the following countably many extra label tests.

On the finite space one has a unitary multiplication operator

```math
M_j=\exp\bigg(
  \frac{i\beta}{\sqrt{H_j^*}}\bigg[
\sum_{p\in J_j}\nu_p(a_p)+r_{j,N}
  +\Omega_{J_j}(j_0)-\sum_{p\in J_j}\frac1{p-1}
\bigg]\bigg)
```

for each rational $`\beta`$, using signed valuations on rationals. It gives precisely the restricted commutation law of §2 by the change $`a\mapsto a/p`$. To obtain it on the limiting space, at a clock $`l`$ with winner $`v`$ use

```math
\sum_{p\in J_j}\nu_p(a_p)
  =\Omega_{J_j}(n)-\Omega_{J_j}(lv),
  \qquad n=lva. \tag{5}
```

Include arbitrary fixed mesh approximations to the phases of the label-dependent constants on the right after adding the centering terms. Taking finer meshes recovers the unit phases. Include also the numerator valuations up to every fixed precision. At any fixed prime the tail $`\nu_p(n)\ge L`$ on a window of radius $`K'`$ has mass at most $`2K'p^{-L}`$ by (1) of [Centers](centers.md#1-counting-measure-on-centers). Thus all phases are measurable almost everywhere on these windows. Consistency on overlaps and the commutation laws follow from the finite identities on exhausting the windows, since the phases are approximated in measure by the indicated tests. No convergence of the integer valuations of the labels is necessary.

For any fixed nonzero rational $`\beta`$ and any nonzero integer $`k`$, (2) applies to $`M_j^k`$. Hence if $`h\ne0`$ the laws of the unit phases in probability $`|h|^2/\|h\|^2`$ converge to uniform measure on the circle, by trigonometric polynomial approximation.

On $`E_j`$ the phase angle before reduction modulo $`2\pi`$ has absolute value at most $`|\beta|(D+R)`$ except on a set of $`\nu`$-measure at most $`C K/R^2`$ for any $`R>0`$, with $`C`$ absolute. In fact use (5) at $`j_0`$. On integral Haar the mean and variance of $`\nu_p(n)`$ are $`1/(p-1)`$ and $`p/(p-1)^2`$, independently across primes. Apply Chebyshev to $`\Omega_{J_j}(n)`$, dropping the election as in the tail estimate. The bound passes to the limit by finite valuation truncation.

The exceptional set times the whole real coordinate has uniformly small $`|h|^2`$ integral as $`R\to\infty`$, by absolute continuity of the integrable marginal $`\int |h|^2 ds`$ against $`\nu`$. First choose $`R`$ and then take $`\beta`$ arbitrarily small in the uniform limit for the closed arc of angular radius $`|\beta|(D+R)`$. This proves (4). The argument also covers a bounded number of such intervals, with the extra phase tests included for each choice.

In particular, if on each $`E`$ the winning labels lie up to arbitrarily small limiting mass in boundedly many windows of the indicated width, along any further sequence of $`j`$ with the bounds fixed at each accuracy, then $`h=0`$. Indeed (4) and absolute continuity force its integral of squared modulus on $`E`$ times the real line to vanish. The centered clock windows cover the space.
