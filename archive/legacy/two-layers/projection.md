# Avoiding two divisibility tests simultaneously

[Main results and proof index](README.md)

## 1. The stronger lower range

Keep the [hypotheses and notation of the theorem](README.md#1-statement). Decrease $`\delta`$ if necessary. Write

```math
q_i(v)=s_i/\gcd(s_i,v),\qquad U(v)=\max(1,Nv/L).
```

We may order $`B_1\le B_2`$ as there. If $`q`$ is a positive integer and $`a`$ is a positive integer write $`q:a=q/\gcd(q,a)`$.

**Theorem.** There exist absolute constants $`\lambda,c_0>0`$ and sets $`Y\subseteq E`$ with the following properties. All estimates on $`Y`$ are uniform with losses $`R^{o(1)}`$ in the notation $`\lesssim,\asymp`$.

```math
\begin{aligned}
  v/\gcd(v,L)&\asymp N,\qquad Nv/L\gtrsim1,\qquad v\lesssim B_2,\\
  q_1(v)q_2(v)U(v)&\asymp N^2,\qquad
    q_2(v)\gtrsim R,\qquad q_1(v)U(v)\gtrsim R.
\end{aligned} \tag{1}
```

There are at most $`R^{o(1)}`$ values of $`\gcd(v,L)`$ on $`Y`$. For every fixed $`0<\epsilon<1`$, eventually for **all** integers $`a,b\ge1`$ and reals $`T\ge1`$ with

```math
a\le N^2R^{-\epsilon},\qquad
bT\le N^2R^{-\epsilon},
```

at least $`\lambda`$ of the original winning length lies on $`v\in Y`$ satisfying both

```math
q_2(v):a>R^{c_0\epsilon},\qquad
\max\{q_1(v):b,U(v)/T\}>R^{c_0\epsilon}. \tag{2}
```

Thus one can require escape from the two tests while staying on the grids of the lower range.

We first work in the reduced list $`V'`$ of [§2](README.md#2-both-groups-persist) with factor $`c`$, using original labels $`v=c w`$ in the conditions on $`Y`$ and in (1)–(2). In the proof write $`A_i`$ for the ordinary miss of the surviving part of group $`i`$ after division, and $`C_i`$ for its own election count. Use $`Z`$ for the exterior count won in $`V'`$ and $`\beta'=\mathbb E Z\le1+\delta+o(1)`$.

## 2. The tests and their relevant labels

We use bounded tests on group $`i`$ obtained as finite products of translates of $`A_i`$, allowing moving translates. For either group, such a test has the polynomial approximations of [comparison (9)](../two-resonances/comparison.md#2-keeping-a-common-scale). Indeed its mean square translation differences are bounded by a fixed multiple of the sum of those for the individual translates. These estimates and all the following mixed-test identities also hold for fixed linear combinations and averages of such tests, with uniformly bounded total coefficient size for a fixed number of factors. We only use the identities for such averages, by integrating the uniform errors for products.

For any fixed $`\zeta>0`$ take $`Y_\zeta\subseteq E\cap cV'`$ to consist of the labels satisfying (1) with losses at most $`R^\zeta`$ in every inequality. The exterior count on labels outside $`Y_\zeta`$, using the masks in $`V'`$, factors from any product of one test from each group at a cost $`o(1)`$. That is, its integral against the product equals its mean times the integral of the product, up to $`o(1)`$. Any exterior sublist factors from a test on one group alone. These statements allow arbitrary further restrictions of the indicated exterior sublists.

In fact the single-group assertion is [the single-test comparison](../two-resonances/comparison.md#3-reducing-to-absolute-matches). For the other, a failure gives the absolute matches of that proof. We check that the surviving block used in [§5](README.md#5-locating-the-resonant-grids) meets (1). All notation for the block is as there. The first line of (1) is proved there. Write $`g_0=\gcd(s_1,s_2)`$ in the original data. We have

```math
g_0\mid cS\gcd(t_1,t_2),\qquad
\gcd(t_1,t_2)/g\lesssim1.
```

Here $`g=\gcd(t_1/q'_1,t_2/q'_2)`$ for the two fixed reduced frequency orders $`q'_i\lesssim1`$ in that calculation. Since $`g/\gcd(g,w')\lesssim1`$ and $`w'=D w/S`$, we get $`g_0/\gcd(g_0,v)\lesssim1`$. Thus

```math
q_1(v)q_2(v)=\frac{L}{\gcd(L,v)}
  \frac{g_0}{\gcd(g_0,v)}.
```

The first line of (1) gives the required product bound. The remaining two estimates follow from separation, using $`v/B_2\lesssim1`$ because $`T`$ in the arithmetic inverse is at most the ratio of the larger to the smaller comparison height up to the allowed losses. More explicitly, (3)–(4) of [that inverse](../two-resonances/resonance.md#1-a-quantitative-convention) give $`Nw'\lesssim N\max_i\max(1,D\widetilde B_i/S)`$, hence $`v\lesssim B_2`$. Also $`v/B_1\asymp Nv/L`$ since $`L\asymp NB_1`$. The surviving block therefore lies in $`Y_\zeta`$, giving a contradiction.

Choose $`\zeta=\zeta_N\to0`$ sufficiently slowly that the product assertion for the complement still holds for every fixed number of translates, by a diagonal choice. Put $`Y=Y_{\zeta_N}`$. To check the number of grids, fix $`e\le J`$ from the representation $`w=S a_w/e`$ in lowest terms for $`a_w/e`$, so $`e\mid S`$. With $`L'=L/\gcd(L,c)\mid S\ell`$ as in §5,

```math
\gcd(v,L)=\gcd(L,c)\gcd(L',S/e)\,
\gcd\left(\frac{L'}{\gcd(L',S/e)},a_w\right).
```

The last gcd is a divisor of $`e\ell`$, a polynomially bounded number. There are only $`R^{o(1)}`$ choices over all $`e`$, as required.

## 3. Two averaging operators

Fix $`\epsilon,a,b,T`$ as in the assertion, allowing all but $`\epsilon`$ to vary with $`N`$. In $`Y`$ put in class one those labels failing the first strict inequality of (2). Of the remainder put in class two those failing the second one. Write $`Z_i`$ for the count in $`V'`$ on class $`i`$, and $`Z_*`$ for the count on the remaining labels of $`Y`$. Let $`0<\sigma<1/16`$ stand for the constant $`c_0`$ in (2), to be chosen later.

Use $`\widehat s_i=S t_i`$, $`\widehat L=S\ell=\operatorname{lcm}(\widehat s_1,\widehat s_2)`$, so $`L\mid c\widehat L`$ with quotient $`\lesssim1`$. For $`i=1,2`$ take $`j`$ to be the other group and put

```math
a_1=a,\quad a_2=b,\qquad T_1=1,\quad T_2=T,\qquad
Q_i=\widehat s_j:a_i.
```

We will average over shifts of time preserving almost all of the hits in group $`j`$ and in class $`i`$, while averaging the count of group $`i`$ close to its mean.

Fix a large constant $`K\ge1`$. For each $`i`$ independently sample the prime powers

```math
p^h,\qquad \nu_p(\widehat s_i)<h\le\nu_p(Q_i),
```

using independent inclusion probabilities

```math
1-\exp\left(-\frac{K\log p}{\epsilon\log R}\right).
```

Let $`G`$ be the lcm of the sampled powers for that $`i`$. The first averaging operation is a uniform shift by $`l/G`$, $`0\le l<G`$ integral. For $`i=2`$ add an independent uniform shift in $`[-r,r]`$ where

```math
r=\frac1{\widehat L T R^{\epsilon/8}}.
```

For each fixed choice of powers, write $`P_i`$ for the resulting averaging operator. It is self-adjoint and preserves the uniform law.

For a function $`F`$ write

```math
V_i(F)=\int\mathbb E_s\, |F(t+s)-F(t)|\,dt
```

for the shift used in $`P_i`$. Write $`\mathbb E_*`$ for expectation over the sampled powers. With $`\mu_i=\mathbb E C_i`$, we claim

```math
\begin{aligned}
  \mathbb E_* \|P_i C_i-\mu_i\|_1&\ll e^{-K/8}+o(1),\\
  \mathbb E_* V_i(A_j)&=o(1),\qquad
    \mathbb E_* V_i(Z_i)\ll K\sigma+o(1).
\end{aligned} \tag{3}
```

The implied constants are absolute. The vanishing errors allow all the parameters $`K,\epsilon,\sigma`$ to be fixed.

### Averaging the count

For $`i=1`$ all the speeds $`w`$ in the reduced group satisfy $`N w\le\widehat L R^{\epsilon/4}`$ eventually. For $`i=2`$ temporarily set aside all speeds with $`Nw>\widehat L T R^{\epsilon/4}`$. For either group all but $`o(N)`$ of the speeds still under consideration satisfy

```math
Q_i/\gcd(Q_i,w)\ge R^{\epsilon/4}.
```

In fact $`w\le\widehat L T_i R^{\epsilon/4}/N`$, $`\widehat s_i/\gcd(\widehat s_i,w)\lesssim1`$, and $`M=\operatorname{lcm}(\widehat s_i,Q_i)\ge\widehat L/a_i`$. In a failure, $`d=M/\gcd(M,w)\le R^{\epsilon/4+o(1)}`$. This leaves $`R^{\epsilon/4+o(1)}`$ choices of $`d`$ and at most $`a_i T_i R^{\epsilon/2+o(1)}/N`$ multiples of $`M/d`$ per choice. Since $`a_i T_i\le N^2R^{-\epsilon}`$ the number is $`o(N)`$.

Take $`D_0=(\log\log N)^3`$. For a remaining speed call a power useful if $`p^{h-\nu_p(w)}\ge D_0`$. The total $`\log p`$ of useful powers in the sampling range is at least $`(\epsilon/8)\log R`$ eventually. Indeed start with $`\log(Q_i/\gcd(Q_i,w))`$, subtract at most $`\log(\widehat s_i/\gcd(\widehat s_i,w))=o(\log R)`$ at the lower endpoint, and subtract $`O(D_0\log D_0)`$ for the positive gaps too small to be useful. The latter require $`p\le D_0`$. Thus at most $`N e^{-K/8}`$ speeds in expectation see no useful sampled power.

The expected number of sampled powers is $`O(K/(\epsilon\eta))`$, using $`\widehat s_j/\gcd(\widehat s_i,\widehat s_j)\le N^{O(1)}`$ and $`R=N^\eta`$. Since $`\eta\ge1/\log\log\log N`$, this number is at most $`\log\log N`$ with probability tending to one. Under this bound, take all the speeds with at least one useful sampled power. For each of them $`G/\gcd(G,w)`$ contains a prime power at least $`D_0`$ on one of at most $`\log\log N`$ primes. Thus the parameter $`\omega`$ of [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) is at most $`(\log\log N)/D_0`$, by taking the smallest qualifying prime power per prime. The theorem applies with the masks inherited from $`C_i`$. Averaging over $`l/G`$ gives their mean up to $`o(1)`$ in $`L^2`$. The other speeds and the exceptional sampling choices cost $`O(e^{-K/8})+o(1)`$ in expected $`L^1`$, since each speed has mean at most $`2/N`$.

For the faster speeds set aside in the second group, use the real averaging. Enlarge every retained interval about its center by a factor $`F=R^{\epsilon/16}`$, giving weight $`1/F`$ instead of one. This has the same mean and variance $`o(1)`$ by [the weighted variance bound](../fixed-height/scales.md), since the enlarged radii at reduced denominator $`q`$ are at most $`F/(Nq)\le1/(2q)`$. After averaging over $`[-r,r]`$ the change in $`L^1`$ is $`o(1)`$. Indeed the mass of each interval was moved by at most $`F/(Nw)\le r R^{-\epsilon/16}`$, and the interval averaging kernel changes in $`L^1`$ by at most the displacement divided by $`r`$. The total mass is bounded. Both averaging operations commute and are contractions on $`L^1`$, giving the first assertion of (3).

### Preserving the other group and the selected exterior labels

For $`w`$ in group $`j`$ we have $`Q_i/\gcd(Q_i,w)\lesssim1`$. For $`v=cw`$ in class $`i`$ this order is at most $`R^{\sigma\epsilon+o(1)}`$. In fact

```math
\widehat s_j=\operatorname{lcm}(S,s_j/\gcd(c,s_j))
```

and $`S\mid e_w w`$ with $`e_w\le J\lesssim1`$. Also $`s_j\mid c w a_i(q_j(v):a_i)`$, giving the bound. The probability of any sampled power failing to divide $`w`$ is at most

```math
\frac{K\log(Q_i/\gcd(Q_i,w))}{\epsilon\log R}.
```

This is $`o(1)`$ for group $`j`$ and at most $`K\sigma+o(1)`$ for class $`i`$.

If $`G\mid w`$, a shift by $`l/G`$ preserves its ordinary hits. We check the original masks in class $`i`$ as well. For each $`p^h`$ the highest power of $`p`$ in $`G`$, the numerator changes by a multiple of $`p^{\nu_p(w)-h}`$. A change to that prime's contribution to the gcd requires the old or the new numerator to be divisible by $`p^{\nu_p(w)-h+1}`$. The proportion of affected numerators is therefore at most $`2p^{h-\nu_p(w)-1}`$. Sum over all sampled powers dividing $`w`$, which includes all required highest powers when $`G\mid w`$. The expected sum is at most

```math
\frac{2K}{\epsilon\log R}
\sum_{p\mid\widehat s_j}
  \frac{\log p}{p-1}=o(1).
```

Indeed $`\log \widehat s_j\ll J+\log N`$. Splitting at $`J+\log N`$ and using partial summation below the split bounds the sum by $`O(\log(J+\log N))`$. This is $`o(\log R)`$ by the bound on $`J`$.

For $`i=2`$ the extra real displacement changes a proportion at most $`O(N w r)`$ of the hit length of each speed. In group one $`Nw\lesssim\widehat L`$, and in class two $`Nw\le \widehat L T R^{\sigma\epsilon}`$ by the class restriction. These proportions are $`o(1)`$. Summing all errors with length at most $`2/N`$ per speed proves (3).

## 4. Positive weights on the misses

For each fixed pair of sampled lists define

```math
f_i=\frac1{\max(\kappa,P_i A_i)},\qquad
H_i=A_i P_i f_i.
```

Thus $`A_i\le H_i\le A_i/\kappa`$. Since $`P_i A_i\ge1-P_i C_i`$ and $`\mu_i\le1-2\kappa`$, (3) gives

```math
\mathbb E_* \|1-f_iP_i A_i\|_1\ll_\kappa e^{-K/8}+o(1).
```

Also $`V_i(H_j)\ll_\kappa V_i(A_j)`$ for $`j\ne i`$, since translations commute with averaging and the reciprocal cutoff is Lipschitz on $`[0,1]`$.

For $`Y_i=1`$ or $`Z_i`$ the preceding facts imply

```math
\mathbb E_*\left|\int H_i H_j Y_i-\int H_j Y_i\right|
  \ll_\kappa e^{-K/16}+K\sigma+o(1). \tag{4}
```

Indeed by self-adjointness the first integral is $`\int f_iP_i(A_iH_jY_i)`$. Replacing $`H_j(t+s)Y_i(t+s)`$ inside the average by $`H_j(t)Y_i(t)`$ costs at most a constant depending on $`\kappa`$ times

```math
V_i(Y_i)+\sqrt{V_i(H_j)}\,\|Y_i\|_2
```

by Cauchy and boundedness of $`H_j`$. Replacing $`f_iP_i A_i`$ by one now costs $`O_\kappa(\|1-f_iP_i A_i\|_1^{1/2})`$ by the uniform second moment. This proves (4).

The mixed identities of §2 apply to $`H_i`$ uniformly in the sampling choices. Indeed approximate $`1/\max(\kappa,x)`$ on $`[0,1]`$ uniformly by a fixed polynomial to arbitrary accuracy. Each resulting test is a fixed linear combination of averages of products of translates of $`A_i`$. The approximation error costs at most a constant depending on $`\kappa`$ times the accuracy against one count, by its bounded mean. In particular

```math
\int H_j Z_i=\int H_j\int Z_i+o(1).
```

Use (4) twice for each $`i`$ to factor $`Z_i`$ from $`H_1H_2`$ up to the indicated error in expectation. The exterior complement of $`Y`$ factors by §2. The remaining count $`Z_*`$ costs at most $`O_\kappa(\mathbb E Z_*)`$, by positivity. Hence

```math
\mathbb E_*\int H_1H_2(Z-\beta')
  \ll_\kappa e^{-K/16}+K\sigma+\mathbb E Z_*+o(1).
```

On the other hand [the one-time gap](one.md#1-the-assertion) gives an absolute positive lower bound after fixing $`\kappa`$ and decreasing $`\delta`$. Indeed the negative part of $`Z-\beta'`$ on $`A_1A_2`$ has integral at most $`\delta+o(1)`$ by almost coverage and the exterior mean bound. The positive part can only increase under the new weights and the negative part gains at most the factor $`\kappa^{-2}`$. Choose $`K`$ large enough, then $`\sigma`$ small enough, depending only on $`\kappa`$, to force $`\mathbb E Z_*`$ bounded below by a positive constant. The original winning length differs by $`o(1)`$ under the [height reduction](../weighted-returns/normalization.md#1-the-reduced-list). This proves (2) with $`c_0=\sigma`$ and a fixed $`\lambda>0`$.
