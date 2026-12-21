# Transporting triples into polynomially narrower windows

[Main results and proof index](README.md)

We transfer scores on simultaneous hits to a narrower radius using a prime divisor of all three pair displacements. Two pointwise pair bounds suffice for choosing the prime. A single deletion works for every radius in the theorem, and each surviving speed triple keeps its own weight after the square rescaling.

Let $`V\subset[1,N^C]`$ have at most $`N`$ distinct positive integer speeds, with $`C`$ fixed. Use uniform time on the circle. Write $`\mathbf v=(x,y,z)`$, $`G=\gcd(x,y,z)`$ and $`\mathbf b=\mathbf v/G`$. Use nonnegative measurable scores $`w_{xyz}(t)`$ on ordered triples of distinct speeds. They vanish unless there is a hit at each speed with a common real lift

```math
\|t\mathbf v-\mathbf n\|_\infty\le 1/N,\qquad \mathbf n\in\mathbb Z^3,
```

at three distinct centers $`n_i/v_i\bmod1`$. Put

```math
\mathbf A=\mathbf b\times\mathbf n,\qquad k=\gcd(A_1,A_2,A_3)>0.
```

These are independent of the lift. At a central hit for a chosen primitive relation $`\mathbf a`$ with $`\mathbf a\cdot\mathbf n=0`$, we have $`\mathbf A=\pm k\mathbf a`$.

**Theorem.** Assume the aggregate mass $`\sum_{xyz}\int w_{xyz}\ge c>0`$, and for fixed $`\delta>0`$ require $`k\ge N^\delta`$ on the scores. Assume at almost every time

```math
\sum_z w_{xyz}\le1,\qquad \sum_y w_{xyz}\le1,\qquad \sum_x w_{xyz}\le K
\tag{1}
```

at each of the three respective fixed pairs, with $`K\ge1`$ arbitrary. There exist $`\lambda>0`$ and $`C_1<\infty`$ depending only on $`c,C,\delta`$ with the following property for large $`N`$.

One can make a **single** deletion costing at most $`c/2`$, leaving scores $`w^*`$. For every real $`1\le Q\le N^\lambda`$ there are scores $`W_{xyz,Q}(s)`$ on hits at radius $`1/(QN)`$ with three distinct centers, satisfying (1) with right sides multiplied by $`C_1`$, and

```math
Q^2\int W_{xyz,Q}(s)\,ds=\int w^*_{xyz}(t)\,dt
  \qquad\text{for every triple}. \tag{2}
```

Each transported hit has the same three gcds $`(v_i,n_i)`$ and the same primitive direction $`\mathbf A/k`$. The vector of three signed errors and the displacement vector $`\mathbf A`$ are both multiplied by one common positive factor in $`[1/(C_1Q),1/Q]`$. Thus every central hit remains central. At the center $`n_i/v_i`$, the speeds sharing it are the multiples in $`V`$ of $`v_i/(v_i,n_i)`$. Hence the status of each of the three labels as a winner or a discarded label is preserved.

## 1. A usable prime of the common displacement

For each pair $`x,y`$ let

```math
g=\gcd(x,y),\quad u=g/G,\quad H=\max(x,y)/g,\quad R=H/N,\quad
d_{xy}=\frac{|x n_y-y n_x|}{g}.
```

Then $`1\le d_{xy}\le2R`$ and $`|A_3|=u d_{xy}`$. In fact

```math
k=\gcd(d_{xy},d_{xz},d_{yz}). \tag{3}
```

One direction follows since each displacement divides the corresponding entry of $`\mathbf A`$. For the other choose an integer vector $`\ell`$ with $`\mathbf b\cdot\ell=1`$. Then

```math
\mathbf n-(\mathbf n\cdot\ell)\mathbf b=\mathbf A\times\ell
```

is divisible by $`k`$. The integer functional $`\mathbf m\mapsto (x/g)m_y-(y/g)m_x`$ vanishes on $`\mathbf b`$ and has absolute value $`d_{xy}`$ on $`\mathbf n`$. This gives $`k\mid d_{xy}`$ and likewise at the other two pairs.

By the displacement estimate of [the raw surplus proof](../triple-heights/central.md), at a fixed pair $`x,y`$ each possible positive $`d`$ costs at most $`4/(R N^2)`$ in time probability. With $`Y=N^\eta`$ for small fixed $`\eta>0`$, write $`d_{\le Y}=\prod_{p\le Y}p^{v_p(d)}`$. We have

```math
\frac1{2R}\sum_{1\le d\le 2R}\log_N d_{\le Y}
  \le\sum_{p\le Y}\frac{\log_N p}{p-1}\ll\eta+o(1).
```

The estimate follows by summing over divisibility by prime powers and the elementary upper bound on the prime counting function. If $`k`$ has no prime above $`Y`$, (3) gives $`\log_N((d_{xy})_{\le Y})\ge\delta`$. The first cap in (1), followed by the displacement bound and summation over pairs, shows that all these hits cost $`O((\eta+o(1))/\delta)`$.

Also discard hits where a prime $`r>Y`$ divides both $`k`$ and $`xyz`$. Choose one of the pairs $`(x,y)`$ and $`(x,z)`$ containing a speed divisible by $`r`$. By (3) its displacement is divisible by $`r`$. At either fixed pair at most $`2C/\eta`$ such primes divide the product, and a given prime costs at most $`8/(rN^2)`$ by counting multiples among the displacements. Using the first two caps in (1), the aggregate loss is $`O_C(N^{-\eta}/\eta)`$. Choose $`\eta`$ sufficiently small and then $`N`$ large to make the two losses at most $`c/2`$. On each remaining hit select one prime $`r>N^\eta`$ dividing $`k`$, say the largest. It is prime to $`xyz`$.

## 2. Switching the prime

Take $`\lambda=\eta/3`$. For every contributing hit and $`1\le Q\le N^\lambda`$, select a prime $`r'`$ uniformly from

```math
\frac{r}{LQ}\le r'\le\frac rQ,\qquad r'\nmid xyz,
```

where $`L`$ is a sufficiently large absolute constant. The number of choices is $`\gg_C r/(Q\log N)`$. Indeed the elementary bounds $`\pi(X)\asymp X/\log X`$ suffice on such a fixed-ratio interval, and $`r'\ge N^{\eta/2}`$ for large $`N`$. Only $`O_C(1/\eta)`$ primes are excluded. For the lower prime bound, the central binomial coefficient $`\binom{2n}n\ge4^n/(2n+1)`$ has each prime-power contribution at most $`2n`$, by the factorial valuation formula. The upper bound follows from the primes between $`n`$ and $`2n`$ dividing that same binomial coefficient and summing over dyadic scales.

Since $`r\mid\mathbf A`$, the vectors $`\mathbf n`$ and $`\mathbf v`$ are proportional modulo $`r`$. Choose the unique $`j`$ modulo $`r`$ for which $`\mathbf n+j\mathbf v`$ is divisible by $`r`$. Use the new time and numerators

```math
s=\frac{r'}r(t+j),\qquad
\mathbf n'=\frac{r'}r(\mathbf n+j\mathbf v). \tag{4}
```

Subtract a common integer lift from $`s`$ and the corresponding multiple of $`\mathbf v`$ from $`\mathbf n'`$ if needed. This is well defined on the circle. The signed errors and $`\mathbf A`$ are multiplied by $`r'/r`$. Each pair displacement remains a nonzero integer since $`r`$ is prime to the speeds and divides all three displacements. The new centers have nonzero differences of absolute value below one on the common real lift, so they remain distinct modulo one. Each numerator retains its gcd with its speed, since both primes are units modulo that speed.

For each triple push forward $`w^*_{xyz}(t)\,dt`$ by this randomized map and divide by $`Q^2`$. The resulting measure has a density $`W_{xyz,Q}`$, since after partitioning into hits with specified discrete data the map is affine with nonzero slope. Its mass gives (2).

## 3. Pointwise control after switching

Fix a target pair $`x,y`$ and time $`s`$. Its nonzero displacement $`d'`$ is determined. Any contributing $`r'`$ divides $`d'`$, so there are only $`O_C(1/\eta)`$ candidates, using $`r'\ge N^{\eta/2}`$ and $`d'\le2N^C`$. For a fixed $`r'`$ the old prime is in $`[Qr',LQr']`$, giving $`O_{\eta,L}(Qr'/\log N)`$ possibilities. Given both primes, the old time is determined by the target pair alone. Indeed choose $`\ell`$ modulo $`r'`$ from $`n'_x+\ell x=0\bmod r'`$ and put

```math
t=\frac r{r'}(s+\ell)\bmod1.
```

This inverts (4) on its image, as seen by first using the unadjusted lift in (4). The inverse is the same for every completing $`z`$. For fixed $`r,r'`$ there is at most one preimage per triple because the chosen source numerator at each speed is unique at a given time.

The inverse Jacobian is $`r/r'`$. The probability of this particular new prime is $`O_C(Q\log N/r)`$. Including the normalization, the factor multiplying a source score in the density is at most

```math
\frac1{Q^2}\frac r{r'} O_C\left(\frac{Q\log N}{r}\right)
  =O_C\left(\frac{\log N}{Qr'}\right).
```

Summing first over $`z`$ with (1), then over the candidate primes, gives a constant depending only on $`C,\eta,L`$. For the pair $`x,z`$ this reasoning gives the same bound, and for $`y,z`$ it gives $`K`$ times that bound. Enlarge $`C_1`$ to include $`L`$. This proves the theorem.

## 4. Consequence for almost covers

Assume the [almost-cover and energy hypotheses](prime-windows.md) on the polynomially bounded list. Use the actual hit scores in [the raw surplus construction](../triple-heights/central.md) after moving the discarded label to the first position, with a fixed constant normalization so that (1) holds. The weights in that construction are proportional to $`N^2`$ times these integrals. Suppose that for some fixed $`\rho>0`$, triples of height $`D=\max(x,y,z)/G>N^{2+\rho}`$ have total weight $`\gg N^2`$. These hits are central for a shortest primitive relation $`\mathbf a`$ of norm $`h\le L_0N`$. At the pair $`x,y`$ we have $`H\ge D N^{-o(1)}`$. With $`R=H/N`$, removing $`d_{xy}<R N^{-\rho/4}`$ costs $`o(1)`$ by the first pair cap. Hence

```math
k\ge d_{xy}/h\ge\frac{D}{Nh}N^{-\rho/4-o(1)}\ge N^{\rho/2}
```

for large $`N`$. The theorem applies. The same reasoning works whenever $`D/(Nh)`$ is bounded below by a fixed positive power of $`N`$, since noncentral triples have $`D\le N^2\log N`$ and $`h>N/4`$.

Let $`P_Q(s)`$ count ordered pairs of **raw** hits at distinct centers at radius $`1/(QN)`$, and let $`X_Q`$ count the winners there. A hit at three distinct centers forces $`X_Q\ge3`$, since the least speed at each center has the longest interval there. The first pair cap in the theorem gives

```math
\inf_{1\le Q\le N^\lambda}
Q^2\mathbb E[P_Q\,\mathbf1_{X_Q\ge3}]\ \gg\ 1. \tag{5}
```

The constants depend on the height and mass margins. If all the input scores use three winners, one can replace $`P_Q`$ by $`(X_Q)_2`$. For the mixed scores that replacement requires a separate argument. For example, a vanishing normalized raw pair statistic in (5) at some subpower choice $`Q=N^{o(1)}`$ would force the positive weight of [the triple-height theorem](../triple-heights/README.md) down to $`D\le N^{2+o(1)}`$. The same obstruction excludes central weight with a polynomially large $`D/(Nh)`$ in that case.
