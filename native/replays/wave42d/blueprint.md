# Wave 42D · Uniform subsets, arbitrary phases and the height transition

Sample a uniform $`k`$-subset $`V`$ of $`M`$ distinct positive real speeds with fixed phases. Write $`L=\sup_t\min_{v\in V}\|vt+\alpha_v\|`$ with real time and distance to the nearest integer. For integer speeds use the unit circle. Interval upper bounds always mean unshifted $`[1,M]`$. Logs are natural, $`k\ge2`$, and high probability means as $`k\to\infty`$.

## THM_W42D_FLOOR

For $`0<\gamma\le1/2`$, every time has at least
$`b=\lceil(M+1)\gamma\rceil-1\ge\lceil(M+1)/\lceil1/\gamma\rceil\rceil-1`$
strict hits among the first $`M\ge1`$ integers. Slide a half-open arc of length $`\gamma`$ uniformly over the indexed points $`0,t,\ldots,Mt`$. Its mean occupancy is $`(M+1)\gamma`$. In a maximizing arc subtract the smallest index from each other index. The differences are distinct positive speeds and lifted coordinates differ by strictly less than the arc length even with coincidences. At $`t=\gamma=1/d`$ for integral $`d\ge2`$ only multiples of $`d`$ hit, giving equality and precluding uniform doubling.

## THM_W42D_NET

For $`M\ge k`$, $`0<\gamma<\delta\le1/2`$, put $`T=\lceil M/(2(\delta-\gamma))\rceil`$. Then

```math
\Pr(L\ge\delta)\le T\binom{M-b}k/\binom Mk\le T\exp(-b S),\qquad S=\sum_{i=0}^{k-1}(M-i)^{-1}\ge k/M+k(k-1)/(2M^2).
```

Indeed the maximum exists and the nearest of the equally spaced circle points loses at most $`M/(2T)`$ by Lipschitz continuity. Avoid the strict hits there. The sampling product has factors $`1-b/(M-i)`$ when feasible and probability zero otherwise. Expand reciprocals to first order for the last inequality.

For $`M\ge2k`$ and $`1/k<\delta\le1/2`$ take $`\gamma=\delta-1/k`$, giving at most $`Mk\exp(3/2-k\delta)`$. Thus for fixed $`\delta`$ probability at least half requires $`M\ge e^{k\delta-3/2}/(2k)`$, and probability at least $`1/M`$ requires $`M\ge e^{(k\delta-3/2)/2}/\sqrt k`$.

## THM_W42D_SHIFT

Use normalized time on the closure of the phase orbit before translation, with Haar probability. Equivalently choose a rational basis for the speeds' span and clear denominators so each speed has an integer row in the rescaled basis. Uniform independent circle coordinates mapped by these rows give the time law. Indeed time averages of each nonconstant basis character vanish by direct integration and trigonometric polynomials approximate continuous functions uniformly. Hence every open set of positive measure is visited. Each phase is uniform.

Let $`I_v`$ indicate a closed hit of radius $`q/2`$, $`0<q<1`$, and $`P`$ be time measure avoiding all sampled hits. Write $`A=M/(M-k+1)`$. Then

```math
\Pr(P\le (1-Aq)_+^k-s)\le e^{-2s^2/(kq^2)}\qquad(s>0).
```

At a time with hit fraction $`g=M^{-1}\sum I_v`$, sequential sampling gives avoidance at least $`(1-Ag)_+^k`$. Integrate and apply Jensen since $`\int g=q`$. Expose a random permutation through the first $`k`$ positions. Transposing two alternative next labels couples completions with at most one exchange. This changes avoidance by at most $`q`$ in either direction. Thus each Doob increment has conditional range width at most $`q`$. A centered variable of width $`q`$ has log moment generating function at most $`\lambda^2q^2/8`$ by integrating twice its tilted variance, bounded by the mean square about the range midpoint. Iterate conditionally and optimize at $`\lambda=-4s/(kq^2)`$.

For $`M\ge2k`$ take $`q=\log k/(16k)`$. Since $`Aq\le1/2`$ and $`\log(1-y)\ge-2y`$ there, the center is at least $`k^{-1/4}`$. Taking $`s=k^{-1/4}/2`$ bounds failure of $`L>q/2`$ by $`\exp(-128\sqrt k/\log^2 k)`$. More generally take $`q=(1-\varepsilon)\log k/(2Ak)`$ for fixed $`0<\varepsilon<1`$. The center is $`(1+o(1))k^{-(1-\varepsilon)/2}`$ by Taylor expansion, so taking half the center gives vanishing failure. For $`M\ge(1+\eta)k`$ the resulting coefficient of $`\log k/k`$ is at least $`(1-\varepsilon)\eta/(4(1+\eta))`$, approaching the dense-supply coefficient as $`\eta\to\infty`$.

## THM_W42D_PAIR

Two phases with irrational speed ratio are independent by the character test. For rational ratio with larger reduced term $`h`$, the centered hit correlation $`R_{uv}=\int(I_u-q)(I_v-q)`$ has modulus at most $`q/h`$. Indeed the joint law comes from the two coprime multiples of one uniform circle coordinate plus shifts. Conditional on the larger phase the smaller runs over a rotated grid of size $`h`$, with arc frequency error at most $`1/h`$. This includes equal speeds.

For independent times define $`D(t,s)=M^{-1}\sum_v(I_v(t)-q)(I_v(s)-q)`$. With $`H=1+\log M`$,

```math
\int D^2=M^{-2}\sum_{u,v} R_{uv}^2\le 3Hq^2/M,\qquad
\int(g-q)^2\le q\sqrt{3H/M}.
```

For fixed speed there are at most $`2h`$ partners of height $`h`$. Sum through $`M`$ and bound the remaining at most $`M`$ terms by $`1/M^2`$ each after removing $`q^2`$. Expand the square and use Cauchy on the average correlation. On the integer interval the stronger bound $`\int(g-q)^2\le2Hq/M`$ follows since each height admits at most $`2h`$ reduced pairs with at most $`M/h`$ multiples.

## THM_W42D_BRIDGE

For every fixed $`0<a<1`$ and $`M\ge k^{12}`$, uniformly over speeds and phases, with high probability

```math
L> (1-M^{-a/k})/2.
```

Put $`w=M^{-a/k},\ q=1-w,\ z=w^2/(kH)`$. Restrict times to $`G=\{|g-q|\le z\}`$, of measure $`m\ge1-q\sqrt{3H/M}/z^2`$. First sample independently with replacement. Let $`X`$ be avoidance measure inside $`G`$. Then

```math
\mathbb E X\ge m(w-z)^k,\quad
\mathbb E X^2\le (w^2+3z)^k+\frac{3Hq^2}{Mz^2}(w+z)^k.
```

Indeed the single-draw joint avoidance fraction is $`w^2-w(g(t)+g(s)-2q)+D(t,s)`$. On good pairs $`|D|\le z`$ use this identity, elsewhere use one marginal and the squared integral bound. No independence between different winning times is assumed.

Failure for the subset is at most $`1-(\mathbb E X)^2/\mathbb E X^2+\binom k2/M`$ when the mean is positive, by Cauchy and redrawing on collisions. Here $`1-m\le k^2H^2\sqrt{3H}M^{-1/2+4a/k}=o(1)`$. Dividing by $`w^{2k}`$, the first second-moment term tends to one and the second is at most

```math
3e^{1/H}H^5M^{a-1+4a/k}.
```

This vanishes since $`kq\le a\log M`$ and eventually $`4a/k<(1-a)/2`$. The normalized squared mean has lower limit at least one since $`kz/w\le1/H`$. This proves the result.

## THM_W42D_INTERVAL

For $`M\ge2k`$ one has uniformly $`\Pr(L\ge\log(Mk)/k)=o(1)`$. To see why coefficient one suffices, put $`N=Mk`$, $`\delta=\log N/k`$, discarding the impossible case above one half. Use the previous net with gap $`1/k`$, randomly rotated. Its expected number of successes is at most $`N\int(1-g)^k`$ for $`q=2(\delta-1/k)`$ (endpoints are null). For $`g\ge3q/4`$ the contribution is at most $`e^{3/2}/\sqrt N`$. Else the interval variance bound gives exceptional measure at most $`32H/(Mq)`$. The floor and sampling product therefore bound this contribution by

```math
\frac{32H}{Mq}\exp\left(3/2-(\log N-3/2)(k-1)/(2M)\right).
```

Indeed $`bk/M\ge\log N-3/2`$. The prefactor is $`O(k/M)`$, and $`x e^{-cx\log N}=O(1/\log N)`$ uniformly for $`x\ge0`$ and fixed $`c>0`$ by differentiation. Optimality of the global coefficient is unresolved here.

For fixed $`0<d<1/2`$ write $`r=-\log(1-2d)`$. If $`\limsup (\log M)/k<r`$ then $`\Pr(L\ge d)\to0`$. Use the same rotated net at $`\delta=d`$ and split at $`g=q-\epsilon`$ for small fixed positive $`\epsilon`$. The regular contribution is at most $`Mk(1-2d+2/k+\epsilon)^k=o(1)`$ by the strict margin. The exceptional contribution is at most $`2Hqk e^{3/2-kd}/\epsilon^2=o(1)`$ by variance and floor. Conversely if $`\liminf(\log M)/k>r`$, choose $`a<1`$ sufficiently near one in the bridge. Thus the critical exponential rate for one third is exactly $`\log 3`$, with no assertion at the boundary.

## THM_W42D_PHASE

Uniformly for $`2k\le M\le e^k`$ all populations with fixed phases satisfy $`L>\log M/(384k)`$ with high probability. Below $`k^{12}`$ use the shift bound. Above it use the bridge with $`a=1/2`$ and $`1-e^{-y}\ge y/2`$ on the unit interval. Beyond $`e^k`$ the same bridge gives $`L>(1-e^{-1/2})/2`$ with high probability for sufficiently large $`k`$. Thus the interval has order $`\min(1,\log M/k)`$, including order $`\log k/k`$ at polynomial heights with constants depending on the degree. No population can stay at the latter order with high probability along superpolynomial growth. An upper bound of interval order cannot hold universally at linear height since all speeds in $`[M,2M)`$ without shifts win at radius one third at time $`1/(3M)`$.

In particular if $`(\log M)/k\to c\in[0,\infty]`$, interval loneliness converges in probability to $`(1-e^{-c})/2`$ by the fixed-radius tests and the deterministic range. The arguments are self-contained. Replay checks finite instances of the proof ingredients.

There is also relative precision between polynomial and exponential heights. If $`\log k=o(\log M)`$ and $`\log M=o(k)`$, then $`2kL/\log M\to1`$ in probability on the interval. The lower side follows by taking any fixed $`a<1`$ in the bridge and expanding the exponential. For the upper side take $`\delta=(1+\epsilon)\log M/(2k)`$ for fixed positive $`\epsilon`$ and use the rotated net with gap $`1/k`$. Split at $`g=(1-\rho)q`$ with fixed $`0<\rho<\epsilon/(1+\epsilon)`$. The regular contribution is at most $`Mk e^{-(1-\rho)kq}=o(1)`$. The exceptional contribution is at most $`2Hk e^{3/2-k\delta}/(\rho^2q)=o(1)`$ since every fixed power of $`k`$ is $`M^{o(1)}`$.
