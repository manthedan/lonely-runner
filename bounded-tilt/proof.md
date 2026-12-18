# Transport of the centered valuation count

[Main results and proof index](README.md)

We prove [the conditional pair theorem](README.md#1-conditional-pairs) under the hypothesis

```math
\liminf_{B\to\infty}
  \frac{\sum_{p\in D,\ p\le B}p^{-1}}{\sqrt{H^*(B)}} <\infty,
  \qquad H^*(B)=\sum_{p\le B}1/p. \tag{1}
```

Choose $`B=B_j`$ increasing with $`H^*(B_j)\ge 2^j`$ and the ratio bounded. By [the extension argument](../tilt-frame/exceptional.md), it suffices to prove [Positive valuations (1)](../tilt-frame/positive.md) using the same sequence, without assuming the strong convergence of the prime product. For the marked first moment the primes $`1\bmod m`$ at any fixed modulus $`m`$ have harmonic weight asymptotic to $`H^*/\varphi(m)`$, so the harmonic weight $`o(H^*)`$ omitted along the chosen sequence is negligible. The ordinary action and spectral smoothing need only the conditions at individual primes of the acting group. The last projection omits a negligible harmonic fraction too. Here the prime product may have a larger norm. We use its local convergence on bounded windows and show that its unitary part translates a centered valuation count.

At a fixed tuple of invariant data let $`P`$ be the available primes, allowing fixed further finite omissions. Write $`H=\sum_{p\le B,\ p\in P}1/p`$ and use only these primes in unqualified sums. For some fixed $`C>0`$ and all sufficiently large $`j`$,

```math
H^*(B)-H\le C\sqrt H.
```

Use [the center space](../tilt-frame/centers.md) times the real line, and let $`h`$ be a bounded square-integrable vector with spectral density in $`L^{1+\epsilon}`$ under the simultaneous rational action, removing a fixed character twist if needed. Include label and numerator divisibility at all prime powers at each rational clock, together with the other fixed tests of the center space. As there, the numerator tests use divisibility and finite Boolean combinations of divisibility. We can assume $`h`$ has received a smooth compactly supported convolution in the simultaneous real dilation, since such convolutions approximate in norm and all the final multiplications are bounded by one. In the proof $`h`$ denotes this smoothed vector.

## 1. The real part of the generator

Use the commuting normal operators $`V_p f(y,a,s)=f(y,a/p,s)`$ from [Centers §3](../tilt-frame/centers.md#3-bounded-functions) and write

```math
T+iR=H^{-1/2}\Big(\sum_p V_p-H\Big)
```

with $`T,R`$ commuting self-adjoint operators depending on $`B`$. Use the prime product $`A_c`$ of [the cutoff proof](../tilt-frame/cutoff.md) at parameter $`c>0`$, so each prime factor is $`(1+cV_p/\sqrt H)/(1+c/(p\sqrt H))`$. For fixed $`c>0`$ we have

```math
\left\|A_c^* h-e^{-icR}\min(e^{cT},e^{cC})h\right\|_2\to0. \tag{2}
```

Also $`A_c^*h-h`$ tends to zero in $`L^2`$ on every fixed union of finitely many centered clock windows times a bounded real interval. Indeed the physical comparison of [Centers (3)](../tilt-frame/centers.md#3-bounded-functions) needs only $`H\to\infty`$ and gives local $`L^1`$ convergence. The adjoint is a convex average of compositions, so the boundedness of $`h`$ gives the $`L^2`$ version.

For (2) use joint coordinates $`\theta,t`$ in which $`V_p`$ has multiplier $`z_p/\sqrt p`$ with $`z_p=\theta_p p^{-it}`$. Then

```math
T=\frac{\operatorname{Re}\sum_p z_p/\sqrt p-H}{\sqrt H}.
```

By [Cutoff §1](../tilt-frame/cutoff.md#1-an-estimate-on-haar-measure) on every unit interval $`I`$ of the $`t`$ variable,

```math
\mathbb E_{\theta}\sup_{t\in I}\exp(2\sqrt H T)
  \ll \exp(H^*-H)\le\exp(C\sqrt H).
```

Here the derivative estimate costs $`O(\log B)`$, and $`\theta`$ has Haar measure.
Thus $`\limsup_j T\le C/2`$ almost surely on each compact interval, uniformly in that interval by the same exponential estimate and summability. Jensen also gives bounded moments at every fixed order of $`\sup_{t\in I}\exp(cT)`$. Summing over unit intervals with a factor $`(1+|t|)^{-1}`$ inside the supremum gives bounded moments of every fixed order of the corresponding supremum over the real line. The quadratic sum $`H^{-1}\sum_p z_p^2/p`$ tends to zero almost surely on every fixed compact interval by the derivative second-moment estimate in the same proof, applied to both components.

The log expansion in [Positive valuations §1](../tilt-frame/positive.md#1-the-first-order-operator) gives $`\log A_c=c(T+iR)+o(1)`$ almost everywhere in the joint spectral measure, with errors bounded by a constant depending on $`c`$. The preceding moment bounds imply uniform integrability of $`e^{2cT}`$ in this measure for $`h`$. Indeed the unsmoothed vector has $`L^{1+\epsilon}`$ marginal density, and smoothing supplies a factor decaying faster than any power of $`1+|t|`$. Hölder thus even bounds a higher moment. The same majorant up to a constant controls $`|A_c|^2`$, proving (2).

## 2. Two auxiliary operators

Use the measurable valuations of [Positive valuations §2](../tilt-frame/positive.md#2-detecting-a-valuation-change). Set

```math
\begin{aligned}
  S&=\sum_p1_{\{\nu_p(a)>0\}},&
  L&=\sum_p1_{\{\nu_p(a)\ge0\}}/p,&
  F&=(S-L)/\sqrt H,\\
  U&=H^{-1}\sum_p1_{\{\nu_p(a)=0\}}/p,&
  P_B&=H^{-1}\sum_p1_{\{\nu_p(a)=1\}} V_p.
\end{aligned}
```

We identify scalar functions with multiplication operators. The following norm bounds hold for $`D=T,R`$,

```math
\|[D,P_B]\|+\|[D,P_B^*]\|+\|[D,U]\|=O(H^{-1/2}). \tag{3}
```

Only the same prime contributes a nonzero commutator, and both $`V_p`$ and $`V_p^*`$ have norm $`p^{-1/2}`$. Summing the products of norms proves (3).

On a dense family of fixed vectors $`g`$ we have

```math
\|(P_B-U)g\|_2+\|(P_B^*-U)g\|_2\to0. \tag{4}
```

Take bounded simple cell functions with a bounded real support. Each lies in a finite union of centered clock windows. Ignore the finitely many primes in the clocks or numerator moduli, which costs $`o(1)`$ in operator norm for $`P_B,P_B^*`$ and $`U`$. For the remaining primes, when $`\nu_p(a)=1`$ all labels at each of these clocks are integral on the $`p`$-part at both $`a`$ and $`a/p`$. Thus all eligibility decisions, winning labels, intervals and fixed numerator divisibility tests agree. The same holds for $`a`$ and $`pa`$ when $`\nu_p(a)=0`$. This gives, up to $`o(1)`$ in $`L^2`$,

```math
P_B g = H^{-1}\Big(\sum_p1_{\{\nu_p(a)=1\}}\Big)g,
  \qquad P_B^*g=Ug.
```

Here the adjoint uses $`V_p^*g(y,a,s)=p^{-1}g(y,pa,s)`$. The agreements are exact on the finite spaces and pass to the limit by fixed-level approximation of the valuations at each fixed prime.

On any one of the supporting clock windows the difference between the first multiplier and $`U`$ tends to zero in $`L^2`$. Indeed drop the election using [Centers (1)](../tilt-frame/centers.md#1-counting-measure-on-centers) and consider a label $`v`$ at that clock. At all the unexcluded primes $`\nu_p(a)=\nu_p(n)-\nu_p(v)`$ for the integral numerator $`n`$. Thus $`1_{\{\nu_p(a)=1\}}-p^{-1}1_{\{\nu_p(a)=0\}}`$ are independent with mean zero and second moment at most $`2/p`$ before election. The integrated square is $`O(1/H)`$ as desired.

## 3. Transport on the center space

Let $`\phi`$ be smooth and compactly supported on $`\mathbb R`$, and let $`\chi`$ be smooth on $`[0,1]`$. For fixed $`c`$ put $`M_c=\phi(F-cU)\chi(U)`$. We claim, on every fixed vector $`g`$,

```math
\begin{aligned}
  \|(M_0 e^{-icR}-e^{-icR}M_c)g\|_2&\to0,\\
  \|[M_c,e^{itT}]g\|_2&\to0\qquad(t\in\mathbb R\text{ fixed}).
\end{aligned} \tag{5}
```

Here are the operator computations. For a smooth $`\Psi(F,U)`$ supported on a compact range of $`F`$, also writing $`\Psi_1`$ for its first partial derivative, [Positive valuations (3)](../tilt-frame/positive.md#2-detecting-a-valuation-change) gives

```math
\begin{aligned}
  [T+iR,\Psi]&=-\Psi_1 P_B+o(1),\\
  [T-iR,\Psi]&=\Psi_1 P_B^*+o(1)
\end{aligned} \tag{6}
```

in operator norm. Indeed under $`a\mapsto a/p`$ the change of $`U`$ is at most $`1/(pH)`$, costing $`O(H^{-3/2}\sum_p p^{-3/2})`$. For the second formula take adjoints, using $`\|[P_B^*,\Psi_1]\|=o(1)`$. To check the latter by taking adjoints again, at $`\nu_p(a)=1`$ the change of $`\Psi_1`$ is $`O_\Psi(H^{-1/2})`$ supported on $`S\le2H`$. Apply the bound $`\|1_{\{S\le2H\}}P_B\|\le\sqrt2`$ to absolute values as in the cited proof. The estimates are uniform for $`M_c`$ with $`c`$ on a fixed compact interval.

For $`g`$ in the dense family of (4), that estimate remains true with $`g`$ replaced by $`e^{itD}g`$ uniformly for bounded $`t`$, $`D=T,R`$. This follows immediately from (3) by integrating the derivative of the unitary conjugation. Thus on these vectors we can replace both $`P_B`$ and $`P_B^*`$ by $`U`$ in (6). This gives $`[T,\Psi]=o(1)`$ and $`i[R,\Psi]=-\Psi_1 U+o(1)`$ when applied to the vectors in question. Integrate the derivatives of

```math
e^{isR}M_{c-s}e^{-isR}g,\qquad e^{isT}M_c e^{-isT}g
```

from zero to $`c,t`$ respectively. The two derivative terms in the first expression cancel up to $`o(1)`$. This proves (5) on the dense family. The operators in (5) are uniformly bounded, so the result holds on all fixed vectors.

For fixed $`c>0`$ put $`W_c=\min(e^{cT},e^{cC})\zeta(T)`$ with a smooth factor $`0\le\zeta\le1`$ equal to one below $`C`$ and zero above $`C+1`$. We conclude that

```math
\|M_0 e^{-icR}W_c h-e^{-icR}W_c M_c h\|_2
  \to0. \tag{7}
```

Equation (2) remains valid with $`W_c`$ in place of the minimum since the mass of $`T>C`$ tends to zero. Now $`W_c`$ is a function of $`T`$ vanishing at both infinities. Approximate it uniformly by smooth compactly supported functions and use Fourier inversion. For each fixed $`t`$ the first estimate of (5) also holds on $`e^{itT}h`$ by the same proof. Indeed (3) allows the additional fixed unitary in (4), including on the whole orbit $`e^{-isR}e^{itT}g`$ for bounded $`s`$. Apply the first estimate with this extra unitary and then the second estimate of (5) to commute $`M_c`$ past $`e^{itT}`$. Integration with absolutely integrable Fourier coefficients and the uniform approximation prove (7).

## 4. A tail estimate in the limiting law

For every fixed $`b>0`$ and every fixed square-integrable vector $`g`$,

```math
\limsup_j\int 1_{\{F\ge b\}}|g|^2
  \le e^{-b^2/2}\|g\|_2^2. \tag{8}
```

We give details about conditioning in this estimate. First work with $`g`$ supported on a centered clock window of integral radius $`K`$ at fixed clock $`l`$, times the real line. Record there the two sequences of valuations of the winner $`v`$ and its integral numerator $`n`$ at this clock. In the resulting product space with coordinates in $`\mathbb N_0\cup\{\infty\}`$ the image of the unweighted center measure on this window is dominated by

```math
2K\,\sigma\otimes\gamma.
```

Here $`\sigma`$ is a weak limit of the label measure with mass $`1/N`$ per sparse label recording its valuation sequence, and $`\gamma`$ is the valuation law of integral Haar. Indeed before taking the limit each finite-level cylinder satisfies this bound with the actual label measure, by [Centers (1)](../tilt-frame/centers.md#1-counting-measure-on-centers) on dropping the election. Pass to a subsequence by compactness and use the generating cylinder algebra. The image of $`|g|^2`$ times the full measure, forgetting the extra real coordinate, therefore has an integrable density against $`\sigma\otimes\gamma`$.

Approximate this density in $`L^1`$ by nonnegative functions of finitely many coordinates. For each such approximation condition on all the label coordinates and the finitely many numerator coordinates used. Ignore these primes and those of $`l`$ in $`F`$ at cost $`O(1/\sqrt H)`$ for fixed approximation. On the others the summands before normalization,

```math
1_{\{\nu_p(n)>\nu_p(v)\}}
  -p^{-1}1_{\{\nu_p(n)\ge\nu_p(v)\}},
```

are independent, centered, of absolute value at most one and second moment at most $`1/p`$. They vanish almost surely at $`\nu_p(v)=\infty`$.

For each fixed $`t>0`$ this bounds the conditional exponential moment of $`tF`$ by $`\exp(t^2 e^{t/\sqrt H}/2+o(1))`$ using Taylor's theorem on each factor. Taking $`t=b`$ and then the upper limit gives (8) for the approximants. Pass by $`L^1`$ approximation to the full density. Finally partition the center space using its countable covering by these windows. Sum (8) on any finite part of this partition and bound the remainder by the squared norm there. This proves (8) without a support restriction. The corresponding lower-tail estimate follows with $`-F`$.

## 5. Conclusion

Use $`0\le\phi,\chi\le1`$ supported on $`[-b,b]`$ and $`[\delta,1]`$ respectively, with $`b,\delta>0`$. For every fixed $`c>b/\delta`$, equations (2), (7) and the local convergence in §1 give

```math
\begin{aligned}
  \limsup_j \|M_0h\|_2
  &\le \limsup_j \|M_0 A_c^*h\|_2\\
  &\le e^{cC} \limsup_j \|M_ch\|_2
    \le e^{cC-(c\delta-b)^2/4}\|h\|_2.
\end{aligned}
```

For the first inequality restrict the left side to finite unions of windows times bounded real intervals, then exhaust using $`|M_0|\le1`$ and the integrability of $`|h|^2`$. For the last one observe that $`M_c\ne0`$ requires $`F\ge c\delta-b`$, and apply (8).

Send $`c`$ to infinity. Since the cutoffs were arbitrary, (8) on both sides of zero implies $`\int U|h|^2\to0`$. Approximation by the smooth real convolutions gives the same result before smoothing. Now [the last step of Positive valuations](../tilt-frame/positive.md#4-returning-to-the-winning-labels) proves the required statement on the winning labels. Reinstating omitted primes costs $`o(1)`$ since their reciprocal sum through $`B`$ is $`O(\sqrt H)`$. This proves the extension (1).
