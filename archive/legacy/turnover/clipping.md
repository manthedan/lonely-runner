# A strict increase in retained mass

[Main results and proof index](README.md)

Let $`V=V_N`$ be a list of at most $`N`$ distinct positive integer speeds. At each rational center $`m/v`$ keep only the interval of the smallest label present there. Its length is $`\ell_v=2/(Nv)`$. Call the resulting centers retained. For $`U\subseteq V`$ take the retained centers with labels in $`U`$, preserving the original assignment in $`V`$. Write $`\alpha_v`$ for the retained fraction at label $`v\in U`$ and

```math
M=\frac2N\sum_{v\in U}\alpha_v
```

for their total length. Assume that their union leaves uncovered length $`o(1)`$, and that for each fixed $`A`$,

```math
\#\{(v,w)\in U^2:\max(v,w)/\gcd(v,w)\le AN\}=o_A(N^2). \tag{1}
```

**Theorem.** Under these assumptions,

```math
\boxed{\displaystyle \liminf_{N\to\infty} M\ge \frac32+2^{-280}.} \tag{2}
```

In particular this holds for the entire retained mass if the original list almost covers and $`|V\cap g[AN]|=o_A(N)`$ uniformly in $`g\ge1`$ for every fixed $`A`$. Here $`g[AN]=\{gj:1\le j\le AN,\ j\in\mathbb N\}`$. Indeed [the reduction to large ratios](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) gives the required $`U`$ at a loss of $`o(1)`$ in mass and in covered length.

The [earlier lower bound](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion) is $`3/2`$. We study what near equality would require of very close pairs. Multiplying time by a prime moves these pairs to separations where almost all pairs must be consecutive. Controlling the mass on the remaining scales makes the increment explicit.

## 1. The unused charges in the clipping argument

Suppose along a subsequence $`M\to m\le3/2+2^{-280}`$. By the earlier bound $`m\ge3/2`$. Write $`i`$ for a retained center with label in $`U`$ and $`\ell_i`$ for its length. Choose $`L>0`$ so that

```math
\ell'_i=\min(\ell_i,L),\qquad
\sum_i\ell'_i=1,\qquad z_i=(\ell_i-\ell'_i)/2.
```

These lengths are constant at each label. Enlarge the intervals to lengths $`s\ell_i`$ with $`1\le s\le1+\eta`$ for fixed $`0<\eta<1`$. Denote uncovered length by $`D_N(s)`$. At this scale remove intervals contained in others and consider the forward spans between consecutive remaining centers. Write $`x`$ for the forward distance on the circle. On each overlapping span use the portions within $`s z_i`$ and $`s z_j`$ of its two ends, assigning a common portion to just one end. All assigned portions have disjoint interiors. The unassigned length of the span is

```math
k_{ij}(x,s)=
  \mathbf1_{s|\ell_i-\ell_j|/2\le x\le s(\ell_i+\ell_j)/2}
\big(x-s(z_i+z_j)\big)_+.
```

In fact the inequalities in the indicator hold because the consecutive intervals overlap and neither contains the other.

Let $`E_1(s)`$ be the unused length in the total allowance $`\sum_i2s z_i=s(M-1)`$ after these assignments. In particular the entire allowance of a removed center is unused. Let $`E_2(s)`$ be the sum of $`k_{ij}(x,s)`$ over all ordered pairs of different retained centers except the consecutive pairs used on overlapping spans. Both errors are nonnegative. Put $`E(s)=E_1(s)+E_2(s)`$. By [the span identity and averaged pair calculation](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion), for almost every $`s`$,

```math
E(s)=s(M-1)+\sum_{i\ne j}k_{ij}(x,s)
  -\big(1-D_N(s)+sD_N'(s)\big).
```

The sum includes pairs involving removed intervals. Its average over $`[1,1+\eta]`$ is $`\mathbb E_s[s^2]/2+o_\eta(1)`$ by the common clipping rule. Since $`0\le D_N(s)\le D_N(1)\to0`$ and $`D_N`$ is nonincreasing and Lipschitz, we have

```math
\lim_{\eta\downarrow0}\lim_{N\to\infty}\mathbb E_s E(s)
  =m-\frac32. \tag{3}
```

## 2. Moving close pairs by a prime dilation

Set

```math
B_0=(129/128)L,\qquad R=2^{20},\qquad B_j=R^jB_0\quad(1\le j\le4).
```

Take the labels $`\mathcal B=\{v\in U:B_0\le\ell_v<B_4\}`$. Their lengths are at most $`CL`$ with $`C=2^{81}`$, and every associated $`z_i`$ is at least $`L/256`$. Fix a prime $`p\le 2^{32}`$. At label $`v\in\mathcal B`$ select each center $`n/v`$ for which $`pn/v`$ modulo one is retained with label $`v`$. This selection depends only on $`\gcd(n,v)`$, since $`\gcd(pn,v)`$ is determined by it. The selected center itself is retained with label $`v`$. Indeed, if a smaller label also has the center $`n/v`$, it has $`pn/v`$ as well. Write $`\gamma_{v,p}`$ for this selected fraction and

```math
\Gamma_p=\frac2N\sum_{v\in\mathcal B}\gamma_{v,p}.
```

Put $`d=2^{-9}`$. Let $`A_p`$ count ordered pairs of distinct selected centers at forward separation $`x/p`$ such that

```math
z_i+z_j+dL\le x\le z_i+z_j+2dL. \tag{4}
```

The marked pair estimate [equation (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) gives

```math
L A_p=\frac4{N^2}\sum_{v,w\in\mathcal B}\gamma_{v,p}\gamma_{w,p}
  \frac{dL^2}{p\ell_v\ell_w}+o(1)
\ \ge\ \frac{d}{p C^2}\Gamma_p^2+o(1). \tag{5}
```

Indeed in the notation of that estimate the test is $`L/\min(\ell_v,\ell_w)`$ times the indicator of (4) in the normalized displacement. The support and variation are bounded independently of $`N`$.

For any $`1\le s\le1+d/(2C)`$ the two selected centers have overlapping allowances of length at least $`dL`$. In fact $`z_i+z_j\ge4dL`$, so $`x/p\le3(z_i+z_j)/4`$, and both full allowances have lengths at least $`4dL`$. At least one of the two centers therefore leaves $`dL/2`$ or more of its allowance unused. There are at most $`2E_1(s)/(dL)`$ such centers.

The two images under $`t\mapsto pt`$ have the same labels and forward separation $`x`$ for all large $`N`$. They satisfy

```math
x-s(z_i+z_j)\ge dL/2,\qquad
s|\ell_i-\ell_j|/2\le x\le s(\ell_i+\ell_j)/2.
```

The first inequality uses $`z_i+z_j\le CL`$. The second uses $`|\ell_i-\ell_j|/2\le z_i+z_j=(\ell_i+\ell_j)/2-L`$. Consequently each image pair outside the overlapping consecutive spans contributes at least $`dL/2`$ to $`E_2(s)`$. Each image pair on those spans is incident with the image of one of the exceptional centers just counted. Each such image center belongs to at most two consecutive spans. Finally, an ordered image pair has at most $`p`$ ordered preimages counted in (4), since once the first preimage is chosen the displacement $`x/p`$ fixes the second. Thus

```math
L A_p\le\frac{p}{d}\big(4E_1(s)+2E_2(s)\big).
```

Average over $`1\le s\le1+\eta`$ for sufficiently small fixed $`\eta`$, then use (3) and (5) to get

```math
\limsup_{N\to\infty}\Gamma_p^2
  \le \frac{4p^2 C^2}{d^2}(m-3/2)\le2^{-34}. \tag{6}
```

## 3. A gap between the two lists

For each $`v\in\mathcal B`$ take uniform $`n\bmod v`$. For the primes $`p\le Q=2^{32}`$ dividing $`v`$ let $`I_p`$ be the event $`p\mid n`$. For the other primes up to $`Q`$ adjoin independent events of probabilities $`1/p`$ independent of $`n`$. All these events are mutually independent by the Chinese remainder theorem. For each prime, the probability of $`I_p`$ and retention of $`n/v`$ at $`v`$ equals $`\gamma_{v,p}/p`$. For $`p\mid v`$ this follows by sampling $`pn\bmod v`$ uniformly among multiples of $`p`$. For the other primes multiplication by $`p`$ permutes the residues.

Putting $`q=\prod_{p\le Q}(1-1/p)`$, the union bound gives

```math
\alpha_v\le q+\sum_{p\le Q}\frac{\gamma_{v,p}}p.
```

We have $`q<1/22`$, since $`1/q`$ includes the harmonic sum through $`Q`$ in its Euler product expansion and $`\log Q>22`$. Also $`\sum_{p\le Q}1/p\le\log Q<23`$. As $`\frac2N\sum_{v\in U}(1-\alpha_v)\le 2-M`$, the retained mass $`M_{\mathcal B}`$ on $`\mathcal B`$ satisfies

```math
\begin{aligned}
  (1-q) M_{\mathcal B}&\le q(2-M)+\sum_{p\le Q}\Gamma_p/p,\\
  \limsup M_{\mathcal B}&\le\frac1{42}+\frac{22}{21}\,23\cdot2^{-17}<\frac1{40}.
\end{aligned} \tag{7}
```

The number of primes is fixed as $`N\to\infty`$.

At least one of the four bands $`[B_j,B_{j+1})`$ has mass at most $`1/160`$ for all large $`N`$, taking the least massive band each time. Set $`B=B_j`$. Split the other labels into a fast list of lengths below $`B`$ and a slow list of lengths at least $`RB`$. Pass to limits of the fast and slow retained masses $`m_f,m_s`$. The estimates

```math
.46\le m_s\le .5001,\qquad .99\le m_f\le1.041 \tag{8}
```

follow directly from clipping. Indeed lengths below $`B_0`$ lose at most $`1/129`$ of their mass in clipping, and (7) controls all lengths between $`B_0`$ and $`B_4`$. The slow mass therefore covers at least $`m-1-m/129-1/40`$ of the clipping loss. Conversely, at least a fraction $`1-1/R`$ of each slow length is lost, so $`m_s\le (m-1)/(1-1/R)`$. For $`m_f`$ use the total and the omitted band bound.

## 4. Quantitative smoothing across the gap

Let $`F`$ be the portion left uncovered by the slow list at its original lengths. Write $`P_N=|F|`$ and take a subsequence with $`P_N\to P\ge1-m_s\ge.4999`$. Its boundary has at most $`2(m_s+o(1))/(RB)`$ points. For $`1\le s\le c=6/5`$ let $`D_N^f(s)`$ be the length of $`F`$ left uncovered by the fast list scaled by $`s`$. We have $`D_N^f(1)\le1/160+o(1)`$. Take a further subsequence with locally uniform convergence to $`D^f`$ on $`[1,c]`$, possible by the uniform Lipschitz bound.

We use the span calculation again on the fast list, now clipping to total $`b=.45`$. There is a new common threshold. Let $`X`$ count the centered allowances of lengths $`2s z_i`$ at the fast centers, where the $`z_i`$ now refer to this new clipping. Put $`Y`$ equal to $`X`$ smoothed by the uniform probability density on $`[-\Delta/2,\Delta/2]`$ with $`\Delta=4096 B`$. Their common mean is

```math
\mu_N=s(m_f-b)+o(1)\le .7092+o(1).
```

By the [proof of the averaging lemma](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points),

```math
\operatorname{Var}(Y)\le\frac{cB}{\Delta}\mu_N+o(1).
```

Here the ratio $`B/\Delta`$ is small and fixed. To spell out the estimate, each single smoothed interval has sup norm at most $`cB/\Delta`$, giving the stated diagonal term. The contribution from distinct centers is $`\mu_N^2+o(1)`$. Indeed their overlap kernel has support in $`[-2\Delta,2\Delta]`$, integral equal to the product of the two allowance lengths, and sup norm plus variation bounded by a constant times that product divided by $`\Delta`$. The prefix estimate (7) of the averaging proof applies up to $`2\Delta`$ times the pair lcm, since $`\Delta\ge B`$ and $`\Delta=o(1)`$, with errors uniform in $`s`$. Distinct retained centers exclude the zero displacement.

Let $`F^+`$ be the $`\Delta/2`$-neighborhood of $`F`$. Then $`|F^+|\le P_N+\Delta\,\#\partial F`$. By Cauchy–Schwarz applied to $`Y-\mu_N`$ and $`\mathbf1_{F^+}-|F^+|`$,

```math
\int_F X
  \le\int_{F^+}Y
  \le P_N\mu_N+
  \frac{2\cdot4096\,m_s}{R}\mu_N
  +\frac12\sqrt{\frac{c\mu_N}{4096}}+o(1).
```

The last two displayed error terms sum to less than $`.0102+o(1)`$ by (8). This bounds the contribution from the assigned portions of the overlapping spans inside $`F`$.

For spans with gaps, the cancellation of the covered length and derivative term in the [span identity](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion) has error at most $`c B\,\#\partial F`$ for almost every $`s`$. Indeed only disjoint end segments meeting the boundary matter, each of length at most $`c B/2`$. This costs less than $`.00001+o(1)`$. The remaining pair term, averaged in $`s`$ over any fixed subinterval of $`[1,c]`$, again has average $`\mathbb E_s[s^2] b^2/2+o(1)`$. Passing to the limit on each subinterval as in the span proof gives for almost every $`s\in[1,c]`$

```math
P-D^f(s)+s(D^f)'(s)
  \le P s(m_f-b)+s^2 b^2/2+.011.
```

After division by $`s^2`$ and integration the left side is at least $`P/6-1/160`$ because $`D^f(c)\ge0`$. Hence

```math
P\big(1/6-(m_f-b)\log(6/5)\big)-b^2/10
  \le 1/160+.011/6.
```

The left side exceeds $`.009`$ by (8), $`P\ge.4999`$ and $`\log(6/5)<.183`$. The right side is below $`.0081`$, a contradiction. This proves (2).
