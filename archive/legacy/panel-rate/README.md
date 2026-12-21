# A quantitative lower bound for fourth moments from four-point dependence

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

## 1. Result

Use the [hypotheses and limiting laws of the wedge theorem](../panel-wedges/README.md#1-the-result). In particular, at most $`N`$ distinct positive integer speeds satisfy the homogeneous divisibility frequency hypothesis at some fixed $`a\in(0,1)`$. At uniform time modulo one count the distinct centers of hits in $`|N(vt-n)|\le R`$. In a joint limiting law on positive integer radii let $`X_R`$ denote this count and let

```math
\tau_R=\mathbb E(X_R)_4-(\mathbb E X_R)^4
```

denote the expected number of ordered four-circuits. Here $`(x)_4=x(x-1)(x-2)(x-3)`$. These expectations refer to the limiting law. We have $`\tau_R\ll_a R^3`$.

**Theorem.** If $`\tau_s>0`$ at one positive integer $`s`$, then

```math
\liminf_{R\to\infty,\ R\in\mathbb Z}
  \frac{(\log\log R)^{7/5}}{\log R}
\log\left(2+\frac{R^3}{1+\tau_R}\right)=0. \tag{1}
```

All logarithms are natural. In particular, for every $`c>0`$ there are arbitrarily large integer radii with

```math
\tau_R\ge R^3\exp\left(-\frac{c\log R}{(\log\log R)^{7/5}}\right).
```

Equivalently the same lower bound holds on these radii for the fourth central moment. The difference is $`3(\mathbb E X_R)^2+\mathbb E X_R=O(R^2)`$.

The wedge theorem gives the weaker conclusion $`\limsup \log(1+\tau_R)/\log R=3`$. The new argument keeps track of the loss when multiplying a hit numerator by primes from an interval of growing reciprocal mass. We truncate a product density before applying Bessel's inequality. A separate choice of weights for equal and unequal speed valuations in the transported pair permits the required longer intervals.

## 2. Parameters

We use the [records, pruning and estimates](../panel-wedges/preliminaries.md) of the wedge theorem. Suppose (1) fails. Use the same pool

```math
\mathcal P=\{p\text{ prime}:\lfloor\sqrt h\rfloor\le\log\log p<h\},
  \qquad H=\sum_{p\in\mathcal P}1/p\sim h,\qquad P_0=\min\mathcal P,
```

with $`h`$ a large integer. First take limits in $`N`$ at fixed $`h`$. All errors $`o(1)`$ involving both parameters below are in this successive order, unless otherwise specified. Set

```math
t_0=11/8,\quad M=\lceil\log H\rceil,\quad J=\lfloor1.43\log H\rfloor,
  \qquad \epsilon=H^{-1.42},\quad \delta=H^{-1.41}.
```

The parameter $`t_0`$ specifies a probability and is unrelated to time. Use at most $`M`$ primes in a multiplier from each unit block of $`\log\log p`$. Therefore each multiplier $`k`$ has

```math
\omega(k)\le M h,\qquad \log k\ll M e^h,
```

by a geometric sum. Here $`\omega`$ counts distinct prime factors. At most $`\exp(H+o(H))`$ dyadic ranges $`K\le k<2K`$ occur. As before use target radius $`R=2sK`$.

Throughout the range $`P_0/2<T\le K`$, the assumed failure of (1) implies, uniformly for large $`h`$,

```math
\tau_{\lceil2sT\rceil}\ll_s T^{3-\delta}. \tag{2}
```

Indeed $`\log\log\lceil 2sT\rceil\le h+O(\log h)`$ and $`\delta=o(h^{-7/5})`$. These are the only smaller-radius upper estimates we need. All constants outside explicit dependence on $`h`$ may depend on the limiting law and on $`s`$.

## 3. Election on growing bands

Use the original election mask $`r_v(n)`$, one when $`v`$ is elected at the center $`n/v`$ and zero otherwise. Let $`n`$ be a uniform profinite integer. For a band $`I`$ of $`J`$ consecutive unit blocks, intersected with the pool, choose each prime in $`I`$ independently with probability $`t_0/(p+t_0)`$ and write $`b`$ for the product. Define

```math
e_I=\frac1N\sum_v \mathbb E_{n,b}\,[r_v(n)-r_v(bn)]\ge0.
```

We claim, summing over all nonempty such bands including the ones meeting either end,

```math
J\sum_I e_I=o(H). \tag{3}
```

This estimate is uniform in $`N`$.

The new integer $`bn`$ has density

```math
\xi_I(n)=\prod_{p\in I}
  \frac{1+t_0 1_{\{p\mid n\}}}{1+t_0/p}
```

relative to Haar probability. Under this density the indicators are independent, of means $`(1+t_0)/(p+t_0)`$. Thus $`\log \xi_I`$ has mean at most

```math
(D+o(1))J,\qquad D=(1+t_0)\log(1+t_0)-t_0<.680.
```

Indeed each term has mean $`D/p+O(p^{-2})`$, and $`\sum_{p\in I}1/p\le(1+o(1))J`$ by the prime harmonic sum. The sum of the variances is $`O(J)`$ and the terms are bounded by an absolute constant. Consequently for some $`c>0`$,

```math
\mathbb E_n[\xi_I 1_{\{\xi_I>e^{.69J}\}}]\ll e^{-cJ}.
```

For example, under the new law the exponential moment of the centered log density at parameter $`0<\lambda<1`$ is at most $`\exp(C\lambda^2 J)`$ by Taylor's inequality on each independent term. Take a sufficiently small fixed $`\lambda`$.

Put $`Z_I=\min(\xi_I,e^{.69J})-\mathbb E\min(\xi_I,e^{.69J})`$ under the original law. Then $`\|Z_I\|_2^2\le e^{.69J}`$, and for $`r=N^{-1}\sum_v r_v`$ we have

```math
e_I\le|\langle Z_I,r\rangle|+O(e^{-cJ}).
```

Partition the bands by starting index modulo $`J`$. Within each part the centered functions are orthogonal by disjointness of the prime sets. Bessel's inequality and Cauchy therefore give

```math
\sum_I e_I\ll \sqrt{H J e^{.69J}}+H e^{-cJ}.
```

Since $`.69\cdot1.43<1`$, this proves (3).

## 4. Choosing the order of the circuit

Use the bounded-count source measure $`\int_s`$ from [Multipliers §2](../panel-wedges/multipliers.md#2-product-weights-at-a-source-circuit). It sums ordered elected circuits at radius $`s`$ on configurations with at most a fixed $`L`$ elected centers. Choose $`L`$ for positive limiting mass. At a source write $`A`$ for the first two labels with their numerators and $`B`$ for the other two. Use exactly the set $`\mathcal G`$ of allowed primes there. Its tests are the designated minimum level, the presence of a minimum in both $`A`$ and $`B`$, and the numerator unit tests at positive levels.

For each pool prime define

```math
Z_p(A)=\begin{cases}
  21/10&\text{if the two speeds in } A\text{ have different valuations at }p,\\
  11/10&\text{otherwise}.
\end{cases}
```

Write $`Z_p=Z_p(A)`$ when the pair is understood. Form the score

```math
S(A,B)=\sum_{p\in\mathcal P}\frac1p\left[
  \log Z_p-(Z_p-1)+
  1_{\{p\in\mathcal G\}}t_0(1-\log t_0+\log Z_p)\right]. \tag{4}
```

We can require $`S(A,B)\ge 1.004H`$ while retaining positive mass bounded below independently of the pool.

To prove this, average over the six possible choices of two members of a circuit for $`A`$. Except on source mass $`o(1)`$ the total reciprocal weight of primes with a unique minimum or failing the designation or numerator tests is $`o(H)`$, by the argument for (5) in the cited chapter. At any remaining prime let $`a_0`$ be the proportion of choices allowed, $`b_0`$ the proportion with unequal valuations on $`A`$, and $`c_0`$ the proportion satisfying both conditions. The four possibilities are as follows.

| Speed levels | $`a_0`$ | $`b_0`$ | $`c_0`$ |
| --- | --- | --- | --- |
| Two minima, two different higher levels | $`2/3`$ | $`5/6`$ | $`2/3`$ |
| Two minima, two equal higher levels | $`2/3`$ | $`2/3`$ | $`2/3`$ |
| Three minima | $`1`$ | $`1/2`$ | $`1/2`$ |
| Four minima | $`1`$ | $`0`$ | $`0`$ |

The average of the bracket in (4) is

```math
a_0 t_0(1-\log t_0)+(b_0+t_0 c_0)\log(21/10)-1.1 b_0
  +(1-b_0+t_0(a_0-c_0))\log(11/10)-.1(1-b_0).
```

It exceeds $`1.005`$ on every row, by substitution or the [rational bounds](check_rate.py). This proves the required lower bound by choosing an ordering.

For the signed displacement $`D_A`$ as in [Preliminaries §3](../panel-wedges/preliminaries.md#3-pair-and-triple-displacements), require

```math
\sum_{p\mid D_A,\ p\in\mathcal P}\log Z_p
  \ge\sum_{p\in\mathcal P}\frac{\log Z_p}{p}-.0005H. \tag{5}
```

This holds except on negligible source mass. Indeed under Haar integer residues with the label pair fixed, the left side has the specified mean before subtraction, and variance $`O(H)`$. The pair estimate in the cited chapter applies also to this label-dependent test. For each fixed pool use the same spacing bound at each pair, with the residue classes selected according to its labels. The number of classes is fixed before the limit in $`N`$, so the error still vanishes. Then use Chebyshev and the bounded number of completions.

Keep the second and third additional source tests of Multipliers §2, using $`\epsilon`$ of §2 above and the same $`1/1000`$ in the divisor threshold. The second test still costs $`o(1)`$ because the sum of its dyadic Markov bounds is at most

```math
O_s\left(e^{-H/1000}\sum_{j\ge0}(1+j)2^{-j\epsilon}\right)
  =O_s(e^{-H/1000}\epsilon^{-2}).
```

The third, excluding certain triples of simultaneous displacement divisibilities, is unchanged.

## 5. Drawing the multiplier

At each source draw $`k`$ from the subsets of $`\mathcal G`$ with independent probabilities $`t_0/(p+t_0)`$ as in §3. Write

```math
C_{\mathcal G}=\prod_{p\in\mathcal G}(1+t_0/p),
  \qquad \Pr(k)=\frac{t_0^{\omega(k)}}{k C_{\mathcal G}}.
```

Use both restrictions in [Multipliers §3](../panel-wedges/multipliers.md#3-reconstructing-labels-after-a-short-part-of-a-multiplication), namely the bound of $`M`$ primes per unit block and the election of all four source labels after every multiplication by the part in any band of length $`J`$.

Their joint success probability is at least $`\exp(-o(H))`$ outside source mass $`o(1)`$. For each block the first condition has failure probability $`O(1/M)`$ by bounded mean. At each band, the integral over the source of the failure probability for the second is $`O_{s,L}(e_I)`$ by raw single counting at each of the four positions. Indeed a source label is already elected, and its loss is only enlarged on drawing primes from the whole band by monotonicity. The other positions cost at most the fixed count cutoff to the third power. By (3) the sum of the failure probabilities times $`J`$ is $`o(H)`$ away from source mass $`o(1)`$. Every band has success probability at least $`\exp(-O(J))`$ by drawing no prime there. Thus the negative logarithm of each success probability is bounded by $`O(J)`$ times its failure probability, by the chord bound for $`-\log`$ on this interval. The joint bound follows from positive correlation of decreasing events for independent bits as in the cited chapter.

For the splitting (6) there the cost in the smaller factor is controlled by $`O(M e^{-J})=o(\epsilon)`$. In particular for every divisor $`r`$ of $`k`$, $`T\le r<2T`$, we have $`r=r_-r_+`$ with $`r_-\le(2T)^\epsilon`$ and all four labels still elected after multiplication by $`r_+`$.

Impose one more condition,

```math
\sum_{p\mid k}\log(Z_p/t_0)
  \ge t_0\sum_{p\in\mathcal G}\frac{\log(Z_p/t_0)}p-.0005H. \tag{6}
```

Before the other restrictions the sum has independent bounded summands with total variance $`O(H)`$ and the displayed mean before subtraction up to $`o(1)`$. Thus the failure probability is $`O(e^{-c'H})`$ for an absolute $`c'>0`$ by the exponential moment argument of §3. This leaves probability at least $`\exp(-o(H))`$ on the same good source set. Call the surviving choices admissible.

## 6. Transport and wedges

Use the graph and clean transports in [Transport](../panel-wedges/transport.md), keeping the admissibility conditions above. All labels of a left pair are unchanged on transport, in particular $`Z_p`$ is unchanged. The loss from nonclean branches is $`o(1)`$ uniformly since $`M h/P_0\to0`$. The proof of uniqueness of the multiplier and all partial inverse assertions apply without change.

Write $`\theta_{AB}`$ for the transported density times $`k`$ as in [Transport §3](../panel-wedges/transport.md#3-the-transport-graph). In particular $`0\le\theta_{AB}\le4`$. Write $`w_{AB}`$ for the same quantity with the additional factor

```math
t_0^{\omega(k)/2}/\sqrt{C_{\mathcal G}}
```

on each source that contributes to the edge. These factors may vary among inverse branches. At target left vertices use

```math
F_A=\prod_{p\in\mathcal P}
Z_p^{\nu_p(D_A)/2}\exp(-(Z_p-1)/(2p)),
```

where $`D_A`$ now uses the target representatives. The following comparison holds for all large pools and then all sufficiently large $`N`$, after choosing the target record cutoffs as in the cited chapter.

```math
\begin{aligned}
  \sum_K R^{-2}\mathbb E\sum_{A,B}w_{AB}^2&\ll_s1,\\
  \sum_K R^{-2}\mathbb E\sum_{A,B}F_A w_{AB}
  &\ge \exp((1.003-o(1))H/2).
\end{aligned} \tag{7}
```

For the first bound use Cauchy over the branches of $`\theta_{AB}`$ with their nonnegative weights, using $`\theta_{AB}\le4`$. In the resulting pushforward the factor $`k/R^2\asymp_s1/k`$ times the squared additional factor is comparable to $`\Pr(k)`$. Integrate this against the bounded source count.

For the lower bound compare with the same probability. After division by the squared additional factor, the product of $`F_A`$ and the additional factor becomes $`F_A\sqrt{C_{\mathcal G}}\,t_0^{-\omega(k)/2}`$. Twice its logarithm is at least

```math
\sum_{p\in\mathcal P}\left(1_{p\mid D_A^{\mathrm{src}}}\log Z_p
  -\frac{Z_p-1}p\right)
  +\sum_{p\mid k}\log(Z_p/t_0)+\log C_{\mathcal G},
```

since the displacement has multiplied by $`k`$. Here $`D_A^{\mathrm{src}}`$ denotes the source displacement. By (4)–(6) and $`\log C_{\mathcal G}=t_0\sum_{\mathcal G}1/p+o(1)`$ this expression is at least $`1.003H-o(1)`$. The admissible probability and the source mass in §§4–5 now give (7). The target cutoff discards can be made arbitrarily small for each fixed pool in this probability comparison, using exactly the uniform-time and finite-level argument in Transport §3.

We obtain in the limit in $`N`$

```math
\limsup_N\sum_K R^{-2}\mathbb E\sum_A
  \left(\sum_B w_{AB}\right)^2\ll 1. \tag{8}
```

Here are details of uniformity in the [wedge estimate](../panel-wedges/wedges.md). The Gram inequality, the rank-three exception and the equal-multiplier bound there use only $`a,L`$ and the first line of (7). For the other wedges at a given $`K`$, use $`g=\gcd(k,l)`$ for the two multipliers, $`T=K/g>P_0/2`$. The candidate count in §3 there is at most

```math
\exp(O(H\log H))T^{8\epsilon}.
```

Indeed the choices at $`g`$ and the divisor counts for squarefree factors cost at most $`2^{M h}`$ each. The remaining enumeration uses the splitting in §5 and the fixed source divisor threshold, giving at most $`O(T^{3\epsilon})`$ trials per multiplier and at most $`2^{M h} e^{H/1000}(2T)^\epsilon`$ candidates per trial. The individual weights are also bounded by $`\exp(O(H\log H))`$.

The outer circuit estimate of §4 there is at most a constant times $`g\tau_{\lceil R/g\rceil}\ll_s(R^2/g)T^{1-\delta}`$ by (2). The branch count still keeps at least half the inverse branches since $`M h/P_0\to0`$. The independent extension in §5 there costs $`O_s(1/T)`$. Consequently, after dividing by $`R^2`$, the remaining contribution at $`K`$ is bounded in upper limit by

```math
\exp(O(H\log H))\sum_{1\le g\le2K/P_0}
  \frac1g (K/g)^{-\delta+8\epsilon}
  \le \exp(O(H\log H)) P_0^{-\delta/2}
```

for large $`h`$. This follows by integral comparison, using $`8\epsilon=o(\delta)`$ and absorbing $`O(1/\delta)`$ in the first factor. The result still tends to zero after summing the dyadic ranges, since $`\log P_0\ge\exp(\lfloor\sqrt h\rfloor)`$. This gives (8).

## 7. Conclusion

Use the elementary pair divisor estimate of Preliminaries §3 at each fixed speed pair, as in [the weighted comparison](../panel-wedges/finish.md). Each local factor in the upper estimate for the second moment of $`F_A`$ is

```math
e^{-(Z_p-1)/p}\left(1+\sum_{j\ge1}\frac{Z_p^j-Z_p^{j-1}}{p^j}\right)
  =1+O(p^{-2}).
```

Indeed this is the nonnegative expansion in divisibility indicators times the normalizing constant. The fixed-pair estimate before summation is $`4R^2/(N^2 d)`$ at divisibility by $`d`$. Thus $`\mathbb E\sum_A F_A^2\ll R^2`$ counting even all raw left pairs of different centers. By Cauchy and (8) the square of the second quantity in (7) is at most $`\exp((1+o(1))H)`$ in upper limit, using the number of dyadic ranges. This contradicts (7), proving (1).

Run the finite checks with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check_rate.py
~~~

They check the local weight identities, valuation patterns, strict numerical margins and a finite truncation of the tilted-density calculation. They supplement the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
