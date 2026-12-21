# The support of a limiting count law is an interval

[Main results and proof index](README.md)

Use the count $`X`$, masks and retained fractions of [the weighted change estimate](weighted.md). There are at most $`N`$ distinct positive integer speeds of arbitrary sizes. At each real center there is at most one interval retained. Write $`p_j=\Pr(X=j)`$ and $`M=\mathbb E X`$.

**Theorem.** For each $`k\ge1`$ and every $`a>0`$ there is a $`\delta(k,a)>0`$ such that for all sufficiently large $`N`$,

```math
\boxed{\displaystyle
  \Pr(X<k)\ge a,\quad\Pr(X>k)\ge a
  \quad\Longrightarrow\quad p_k\ge\delta(k,a).} \tag{1}
```

Equivalently the support of every limiting count distribution consists of consecutive nonnegative integers, possibly unbounded above. Tightness is automatic from $`M\le2`$.

**Corollary.** There is an absolute constant $`c>0`$ such that $`p_0+p_2\ge c`$ for all sufficiently large $`N`$. In particular, on every almost cover, retaining the widest interval at each center, both $`p_1`$ and $`p_2`$ are bounded below by absolute positive constants for large $`N`$.

Indeed for any sequence with $`p_0\to0`$ one has $`M\ge1-o(1)`$ and $`p_1`$ bounded away from zero by [the adjacent count argument](counts.md#2-implications-for-almost-covers). This uses only the hypotheses just stated, including $`M\le2`$. If $`p_2\to0`$ as well, the consecutive pair of values with probabilities bounded below must both be at least three. Thus (1) at $`k=2`$ gives a contradiction.

## 1. Choice of a counterexample

Assume (1) fails for fixed $`k,a`$. Consider sequences satisfying, for some fixed $`1\le d\le k`$,

```math
p_d\to0,\qquad
\Pr(X<d)\ge a-o(1),\qquad \Pr(X>d)\ge a-o(1). \tag{2}
```

Pass to a sequence with $`M`$ converging to the smallest possible limit among these sequences. This is possible by a diagonal choice. More explicitly, take a sequence of candidate limits tending to their infimum, pass to a fixed $`d`$ among the finitely many choices and take from each sequence one term at increasing $`N`$, meeting the limits and bounds to within a tolerance tending to zero. We allow arbitrary subsequences of positive integers $`N\to\infty`$ throughout.

Pass further so all $`p_j`$ converge, and let $`r`$ be the largest index below $`d`$ with $`\lim p_r>0`$. Thus

```math
E=\{X=r\},\qquad A=\{X\le r\},\qquad
|E|\to e>0,\quad \varepsilon_N=p_{r+1}\to0,\qquad
|A|,\ |A^c|\ge a-o(1). \tag{3}
```

Here $`|\cdot|`$ denotes uniform measure on the circle. We will remove a positive amount of mean while retaining (2) for a possibly smaller $`d`$.

## 2. An upper bound for the fastest rows

Choose a small parameter $`0<\sigma<a/4`$ to be specified later, depending only on $`a,e`$ and absolute constants. Since $`M\ge a-o(1)`$ and each speed contributes at most $`2/N`$, choose $`B`$ among the speeds so that the total retained mean on speeds at least $`B`$ lies in $`[\sigma,\sigma+2/N]`$. For every integer $`j`$, put

```math
\begin{aligned}
  L_j&=2^jB,\qquad h_j=2/(NL_j),\\
  Y_j&=\text{count on speeds at least }L_j,\qquad m_j=\mathbb E Y_j,\\
  s_j&=S_f(h_j)=\frac2N\sum_v\alpha_v\min(1,v/L_j),\\
  P_i Y(t)&=\frac1{h_i}\int_{h_i}^{2h_i}Y(t+u)\,du.
\end{aligned}
```

After passing to a further subsequence, let $`\mu_j=\lim m_j`$, $`z_j=\lim s_j`$ for every integer $`j`$. Let $`\gamma=1/10000`$, $`p=1+\gamma`$.

The key estimate for each integer $`j`$ and each positive integer $`c`$ is

```math
\boxed{\displaystyle
  \sqrt{\mu_j}\ll_e z_{j-c}^{p/2}
  +\sum_{l\ge c}2^{-l/2}\sqrt{z_{j-l}}.} \tag{4}
```

The constant is independent of $`j,c,\sigma`$. First we bound $`\int_E P_{j-c}Y_j`$ from above. The displacement $`u\ge h_{j-c}\ge h_j`$ is at least the length of every interval contributing to $`Y_j`$, so every such interval at $`t+u`$ has arrived since $`t`$, up to null endpoints. Use real lifts even across an integer. When $`t\in E`$ a single change consisting of such an arrival would give $`X(t+u)=r+1`$. Otherwise any positive $`Y_j(t+u)`$ requires at least two changes, in which case $`Y_j(t+u)\le K(K-1)`$ for the change count $`K`$. Therefore by [the bound in terms of the retained mean](product.md),

```math
\int_E P_{j-c}Y_j\le (r+1)\varepsilon_N+
  O(s_{j-c}^p+N^{-\gamma}s_{j-c}). \tag{5}
```

For the lower bound we use [the weighted variance estimate](../fixed-height/scales.md). Enlarge the intervals counted by $`Y_j`$ by a factor $`F\in[1,N/2]`$ about their centers, assigning weight $`1/F`$ to each. The resulting count $`Y'_j`$ has mean $`m_j`$ and

```math
\|Y'_j-m_j\|_2^2\ll m_j/F + m_j^{3/2}/\sqrt F. \tag{6}
```

Indeed the masks depend only on the gcd, so the same radii and weights occur at every reduced numerator of a given denominator $`q`$. Each radius $`F/(Nv)`$ is at most $`1/(2q)`$ since $`q\mid v`$. Each center has weight at most $`1/F`$.

Suppose $`\mu_j>0`$, as otherwise (4) holds. Take a large constant $`H=H(e)\ge8`$ and let $`l_*`$ be the least integer $`l\ge c`$ for which $`2^l\mu_j\ge H`$. This is fixed as $`N\to\infty`$. At $`i=j-l_*`$ take $`F=2^{l_*}/4`$, which belongs to $`[1,N/2]`$ for large $`N`$. Then (6) gives $`\|Y'_j-m_j\|_2\le e m_j/4`$ on choosing $`H`$ large enough. Each enlarged interval has length at most $`h_i/4`$, so any enlarged interval meeting $`[t+5h_i/4,t+7h_i/4]`$ lies in $`[t+h_i,t+2h_i]`$. Its weighted mass equals the original interval length. It follows that

```math
P_iY_j(t)\ge\frac1{h_i}\int_{5h_i/4}^{7h_i/4} Y'_j(t+u)\,du,\qquad
\int_E P_iY_j\ge e m_j/4 \tag{7}
```

for large $`N`$, by Cauchy and $`|E|\to e`$.

At every intermediate scale $`i=j-l`$ with $`c\le l<l_*`$, use $`F=2^l`$ instead. Any original interval meeting $`[t+h_i,t+2h_i]`$ now enlarges inside $`[t,t+3h_i]`$, since the enlarged length is at most $`h_i`$. Hence

```math
P_iY_j(t)\le \frac1{h_i}\int_0^{3h_i} Y'_j(t+u)\,du,\qquad
\|P_iY_j\|_2\le3\|Y'_j\|_2\ll_e\sqrt{2^{-l}m_j}.
```

Here (6) applies with $`2^l m_j\le2H`$ for large $`N`$.

For $`d'=h_i`$ or $`2h_i`$, the probability that $`X(t+d')\ne X(t)`$ is at most the mean number of membership changes $`2S_f(d')\le4s_i`$. Thus $`\|\mathbf1_E(\cdot-d')-\mathbf1_E\|_2\le2\sqrt{s_i}`$. Since

```math
P_{i-1}Y_j(t)=\tfrac12(P_iY_j(t+h_i)+P_iY_j(t+2h_i)),
```

Cauchy gives

```math
\left|\int_E(P_{i-1}-P_i)Y_j\right|
  \ll_e\sqrt{s_i\,2^{-l}m_j}.
```

Telescope from (5) to (7), take limits and extend the nonnegative sum to infinity. We obtain

```math
\mu_j\ll_e z_{j-c}^p+
  \sqrt{\mu_j}\sum_{l\ge c}2^{-l/2}\sqrt{z_{j-l}}.
```

One of the terms on the right accounts for at least half the bound. This proves (4).

## 3. Decay and translation invariance

Choose a number $`\theta`$ with $`1/p<\theta<1`$. We claim, with $`\sigma`$ fixed sufficiently small, that

```math
z_j\ll_{a,e,\theta}2^{-\theta j}\quad (j\ge0). \tag{8}
```

For $`j\ge0`$ we have $`z_j\le\sigma+2^{1-j}`$ by splitting at $`B`$. For every integer $`j`$ we also have

```math
z_j\le(z_{j-1}+\mu_{j-1})/2,
```

since for speeds below $`L_{j-1}`$ the contribution to $`s_j`$ is half that to $`s_{j-1}`$, and for the others it is at most their full mean.

Set $`U_j=2^{\theta j/2}\sqrt{z_j}`$, $`V_j=2^{\theta j/2}\sqrt{\mu_j}`$ and $`\rho=2^{(\theta-1)/2}<1`$. We have $`U_j\le\rho(U_{j-1}+V_{j-1})`$. By (4), when $`j-c\ge0`$ and $`2^{1-(j-c)}\le\sigma`$,

```math
V_j\le C_e\left(2^{\theta c/2}(2\sigma)^{\gamma/2}
  +\sum_{l\ge c}\rho^l\right)\sup_{i\le j-c}U_i.
```

Choose $`c`$ large and then $`\sigma`$ small enough that the coefficient is less than $`(1-\rho)/\rho`$. This completes the choice of $`\sigma`$ made in §2, as $`\theta`$ can be fixed absolutely. The $`U_j`$ are bounded on every initial range $`j\le J`$ since $`z_j\le2`$. Once the displayed bound applies, $`U_{j+1}\le\sup_{i\le j}U_i`$. Induction proves (8).

For any event $`F`$ on the circle put

```math
D_F(h)=\frac1h\int_h^{2h}|F\triangle(F+u)|\,du.
```

A change of membership in $`A=\{X\le r\}`$ requires either an endpoint with count $`r+1`$ or at least two changes of retained interval membership. Thus

```math
D_A(h_j)\le 2\varepsilon_N+O(s_j^p+N^{-\gamma}s_j).
```

For any fixed nonnegative integer $`b`$ and $`j\ge0`$, divide a displacement on $`[h_{-b},2h_{-b}]`$ into $`2^{j+b}`$ equal steps. By the triangle inequality and translation invariance,

```math
\limsup_N D_A(h_{-b})\le
  \limsup_N 2^{j+b} D_A(h_j)\ll 2^{j+b}z_j^p.
```

Letting $`j\to\infty`$ and using $`\theta p>1`$ gives $`D_A(2^b h_0)\to0`$. For $`|u|\le h/2`$, compare the translations by $`0,u`$ through translations by $`y`$ with $`y,y-u\in[h,2h]`$. The eligible $`y`$ have length at least $`h/2`$, giving $`|A\triangle(A+u)|\le4D_A(h)`$. We conclude that, for every fixed $`C>0`$,

```math
\sup_{|u|\le C h_0}|A\triangle(A+u)|\longrightarrow0. \tag{9}
```

## 4. Passing the gap to the slower list

Choose integers $`J=J_N\to\infty`$ sufficiently slowly that (9) still holds with $`C=J^{J+1}`$ and $`J\le N`$. Among the $`J`$ bands

```math
[B/J^{l+1},B/J^l),\qquad 0\le l<J,
```

one has mean at most $`2/J`$. Write $`B'=B/J^l`$ for its upper endpoint. Remove that band and split the remaining speeds into fast speeds $`v\ge B'`$ and slow speeds $`v<B'/J`$. Keep the original masks on both lists. Write $`Y`$ for the fast count and $`Z`$ for the slow count. After a further subsequence the fast mean tends to $`m\ge\sigma`$.

For each fixed integer $`i\ge0`$ take either of the events

```math
F=A\cap\{Z=i\},\qquad F=A^c\cap\{Z=i\}.
```

We show

```math
\int_F Y=m|F|+o(1). \tag{10}
```

Let $`h'=2/(NB')`$ and $`H'=\sqrt J\,h'`$. For every $`|u|\le H'`$ the oscillation of $`A`$ tends uniformly to zero by (9) with our choice of $`J`$. For the slow count the probability of any change is at most

```math
2\sum_{v<B'/J}v H'\le4/\sqrt J.
```

Thus $`|F\triangle(F+u)|=o(1)`$ uniformly on the same range. By (6) at factor one, $`\|Y\|_2\ll1`$. Cauchy now shows that $`\int_F Y`$ differs by $`o(1)`$ from the integral over $`F`$ of the average of $`Y(t+u)`$ for $`0\le u\le H'`$.

Enlarge the fast intervals by $`J^{1/4}`$ with reciprocal weights as in (6), producing a count $`Y'`$ with $`\|Y'-m\|_2=o(1)`$. Each enlarged length is at most $`J^{1/4}h'`$. In the averaging interval $`[t,t+H']`$ omit this length at both ends. Any enlarged interval meeting the remaining interior has its entire original interval inside $`[t,t+H']`$. As in (7), the average of $`Y`$ is therefore bounded below by the integral of $`Y'`$ over this interior divided by $`H'`$. Integrating over $`F`$ gives

```math
\int_F Y\ge (1-2J^{-1/4})m|F|-o(1).
```

Apply the same argument to the complement of $`F`$ for the upper bound, proving (10).

On $`A`$ the full count is at most $`r`$. On $`A^c`$ it is at least $`r+2`$ except on a set of measure $`\varepsilon_N`$. The removed band has mean $`o(1)`$. Equation (10) therefore implies, for every fixed $`i`$,

```math
\begin{aligned}
  (i+m-r)\Pr(A,\ Z=i)&\le o(1),\\
  (r+2-i-m)\Pr(A^c,\ Z=i)&\le o(1).
\end{aligned}
```

Since $`Z\le r`$ on $`A`$ and $`|A|\ge a-o(1)`$, we have $`m\le r`$ or an immediate contradiction. Set

```math
d'=\lfloor r-m\rfloor+1.
```

Then $`1\le d'\le r+1\le k`$. On $`A`$ one has $`Z<d'`$ except on a set of measure $`o(1)`$ by the first inequality. On $`A^c`$ one has $`Z>d'`$ up to measure $`o(1)`$ by the second, since $`d'+m\le r+1`$. Thus $`Z`$ satisfies (2) with $`d'`$, and its limiting mean is smaller by $`m\ge\sigma`$. The masks on the slow list still satisfy all initial requirements. This contradicts the minimal choice in §1 and proves the theorem.
