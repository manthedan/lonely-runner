# A distinct-time tail from the abstract pair laws

[Statement and proof index](README.md)

Take the hypotheses and notation of [cluster levels](cluster-levels.md) through §1, **omitting** its additional tail hypothesis (1). We use product pair intensities at all real scales, and the valuation-class compatibility and dilation and shear invariance there. No realization by finite lists is needed. Write $`c`$ for the rate of times and $`c_0`$ for the rate of individual roots in a fixed label gate with integral finite marks.

**Theorem.** For $`0<s\le T`$, $`A\ge2`$ and any $`\epsilon>0`$,

```math
\Pr_s(C_s>A)\ll_{T,\epsilon}
(1+\log^+(1/s)) A^{-1+\epsilon}. \tag{1}
```

Constants may also depend on $`c,c_0`$. Here $`\Pr_s`$ is the probability formed by summing over ordered pairs of occupied times and dividing by $`c^2s^2`$. In particular the count $`C_s`$ has all moments below three at each fixed $`s`$. The proof adapts the dilation step of the [finite distinct-center estimate](../distinct-tails/README.md). A second power of a prime is useful for the case of dispersed levels.

## 1. Two projections

The projection of [cluster levels §1](cluster-levels.md#1-the-largest-level-in-a-cluster) works with $`h=p^j`$ for $`j=1,2`$. Start in a window of length $`h s`$. At two distinguished times take representatives of maximal level and put $`e`$ equal to the smaller of those levels. Require some digit $`b\bmod h`$ for which the shear at $`e`$ sends both marks into $`h\mathbb Z_p`$. The digit is unique on success, since a chosen root of level $`e`$ has a unit coefficient in the shear. Keep all roots of levels at least $`e`$ passing this same test, then shear and divide by $`h`$. In the inverse direction a pair in the window of length $`s`$ gives all $`h`$ digits, with every root at or above the cut surviving.

Indeed above the cut an eligible higher root at a selected time also vanishes whenever its lower companion does modulo $`p^j`$ after the shear, by proportionality. Thus the maximal levels at the distinguished times survive and agree in both directions. The projection identity states that the normalized large-window integral of a successful test is $`1/h`$ times the normalized small-window integral with the cut, averaging over uniform inverse digits. This follows by summing over levels and digits as for a prime. In particular, for an event of small-window ordered pairs whose retained part has a specified large-window property in at least half the digits, its probability is at most twice $`h`$ times the large-window pair probability of that property. This use needs just an upper bound on the large side, since the image of the event can be enlarged.

Fix a large integer $`K`$ and work on $`K\le C_s<2K`$. Take $`P=K/(128cs)`$, which is large for $`K`$ sufficiently large in terms of $`T,c`$. For each prime $`P\le p<2P`$, split the configurations in this range into two cases, according to the maximal levels at their occupied times.

## 2. A large level

Suppose at least $`K/8`$ times share one level. A fixed positive fraction of ordered pairs use two such times. For these pairs the cut retains at least that many times. Project with $`h=p`$. For the nonzero digits in the inverse direction both lifted representatives at the two times have unit marks. At either lifted time any other eligible root has the same level, since a lower level is impossible by compatibility and a higher level would contradict maximality. Hence any fixed representatives at these times agree at $`p`$.

Set $`u=2Ps`$, so $`\mathbb E C_u=cu=K/64`$ and $`\operatorname{Var} C_u=cu`$ by the pair law. Take one arbitrary representative per time in this larger window, independently of the choice of $`p`$. Let $`J_p`$ indicate their agreement at $`p`$ for the distinguished pair. The projection and inclusion into this common window bound the probability under $`\Pr_s`$ of the large-level case in our band by

```math
O\!\left(P\,\mathbb E_u[J_p1_{\{C_u\ge K/8\}}]\right).
```

There is no new root at an already included time on enlarging the real window. It follows by the mean and variance above that
$`\Pr_u(C_u\ge K/8)\ll K^{-1}`$. Under $`\Pr_u`$ the representative law is dominated by $`c_0^2/c^2`$ times the individual pair law. Under the latter the agreement indicators are independent with means $`1/p`$. Thus for each fixed positive integer $`b`$ their sum over $`[P,2P)`$ has bounded $`b`$-th moment, by expansion. Averaging the displayed bound in $`p`$, using $`\gg P/\log P`$ primes, and applying Hölder shows that the average large-level case costs

```math
O_b\big((\log P) K^{-1+1/b}\big). \tag{2}
```

## 3. Dispersed levels

Suppose each level has fewer than $`K/8`$ times in our band. Order the times by their maximal levels. Take the first member of the distinguished pair in the bottom quarter and the other member in the top quarter. These choices are again a fixed positive fraction of all ordered pairs. Every time in the top quarter has level at least two integer steps above the cut, or belongs to a strictly higher class. Indeed the cut level and its immediate successor together contain fewer than $`K/4`$ times, less than the rank separation between the quarters for large $`K`$.

Project with $`h=p^2`$, writing $`u=hs`$. The inverse lift of every top-quarter time has some mark divisible by $`h`$ before shearing, since the perturbation is in $`p^2\mathbb Z_p`$ or is zero. Write $`D`$ for the number of times with such a divisible mark in the large window. Thus $`D\ge K/5`$, including the second distinguished time. By the raw pair law

```math
\mathbb E (D)_2\le c_0^2 (u/h)^2=c_0^2s^2.
```

The large-window property is now bounded by $`C_u D1_{\{D\ge K/5\}}`$ choices of pairs. By projection the dispersed probability under $`\Pr_s`$ is therefore at most

```math
\begin{aligned}
  \frac{O(h)}{u^2}\mathbb E[C_u D1_{\{D\ge K/5\}}]
  &\ll \frac{h}{u^2}\left(u\,\frac{s^2}{K}+\sqrt u\,s\right)\\
  &\ll \frac sK+\frac1{\sqrt u}
    \ll_T K^{-1}.
\end{aligned} \tag{3}
```

For the first bound split $`C_u`$ into its mean $`cu`$ and a centered term of variance $`cu`$, then apply Cauchy to the latter. Both estimates on $`D`$ use the displayed factorial moment, as $`D^2\le2(D)_2`$ on this event. The final step uses $`u=p^2s\gg K^2/s`$.

Average the two cases using (2),(3). Since $`\log P\ll_T 1+\log K+\log^+(1/s)`$, choose $`b>2/\epsilon`$ and sum over dyadic bands to obtain (1). This proves the required small-window bound for [finite common agreement](finite-common.md) from just the abstract pair hypotheses.
