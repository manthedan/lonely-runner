# Wave 46C · Three forbidden classes and the random interval maximum

## THM_W46C_RATIONAL

Take a uniform $`k`$-subset of $`[1,M]`$, with $`M/k`$ bounded away from one on the high side and $`\log M=O(k)`$. Write $`L=\max_t\min_{v\in V}\|vt\|`$ and put

```math
J=\log k,\quad N=kM,\quad F=-M\log(1-k/M),\quad
S=\frac{2}{3F}(2J-3\log J),\qquad T=\frac{1-N^{-1/k}}2.
```

When $`M\le k^2`$, for each fixed real $`z`$ we have $`\Pr(L\ge S+z/k)\ge(1+C e^{3Fz/(2k)})^{-1}`$ in the sense of an asymptotic lower bound with additive $`o(1)`$ and uniform constant independent of fixed $`z`$. In particular the suggested typical endpoint prediction fails at small heights.

Indeed for radius $`d\in(0,1/2)`$ a nonempty closed winning set has a left endpoint (zero loses), necessarily $`(m+d)/v`$ since only exits from strict forbidden arcs start components. Thus the exact expected number of successful **labels**, counting ties, is

```math
\frac{k}{M}\sum_{v=1}^M\sum_{m=0}^{v-1}
  \frac{\binom{M-1-b((m+d)/v)}{k-1}}{\binom{M-1}{k-1}},
  \qquad b(t)=\#\{1\le w\le M:\|wt\|<d\}.
```

The distinguished speed is outside the strict count. This bounds the probability from above, but replacing every count by its typical value misses the following witnesses.

Set $`d=S+z/k`$. For integers $`n`$ with $`2-2/J<nd<2-1/J`$ take every unit $`a`$ modulo $`n`$ up to sign. At time $`a^{-1}/n`$ the forbidden speeds are exactly the classes $`0,\pm a`$ modulo $`n`$. Write $`Q=1/d\asymp k/J`$. There are $`H\asymp Q^2/J`$ witnesses. Indeed summing $`\varphi(n)=n\sum_{l\mid n}\mu(l)/l`$ by multiples gives the interval integral of $`x`$ divided by $`\zeta(2)`$ with error $`O(Q\log Q)`$ before halving.

For any union of at most two such sets of size $`b=O(MJ/k)`$ the avoidance probability is

```math
P(b)=\prod_{i=0}^{b-1}(1-k/(M-i))=\exp(-Fb/M+O(kb^2/M^2)).
```

This follows by differentiating the log factor. Each single count is $`3M/n+O(1)`$, hence its probability is comparable to $`H^{-1}e^{-3Fz/(2k)}`$ with comparison constants independent of the fixed shift for sufficiently large $`k`$. For distinct witnesses with equal denominator the intersection consists only of multiples, so their contribution divided by squared mean is $`O((J/Q)\exp((2J-3\log J)/3+O_z(1)))=o(1)`$.

For distinct denominators the intersection size $`I`$ is at most $`9(1+M\gcd(n,n')/(nn'))`$ by the Chinese remainder theorem. Thus $`FI/M=O(1)`$ since the gcd is at most the interval length. Its average tends to zero. For the gcd term use $`\sum_{n,n'\le 2Q}\gcd(n,n')\le\sum_{l\le2Q}l(2Q/l)^2`$ and at most $`4Q^2`$ choices of residues per pair. For $`M/k\to\infty`$ this suffices. For bounded $`M/k`$, pairs sharing any speed are negligible: each speed admits at most one unit up to sign per denominator unless divisible by it, so belongs to $`O(Q/J+Q\tau(w))`$ witnesses where $`\tau(w)=k^{o(1)}`$ by the elementary divisor bound. Summing squared degrees over speeds gives $`o(H^2)`$. Subsequences cover all cases.

Thus off-diagonal contributions are at most one plus a vanishing error after normalization, using $`e^x-1=O(x)`$ on bounded positive ranges. The diagonal contributes the reciprocal mean. Cauchy on the number of witnesses proves the assertion.

## THM_W46C_UPPER

For each fixed $`z\ge0`$, at $`d=\max(S,kT/F)+z/k`$ we have $`\Pr(L\ge d)\le C e^{-c_0 z}+o(1)`$ with positive constants independent of $`z`$. Use a randomly translated uniform grid of $`N`$ times at reduced radius $`u=d-1/k`$. Lipschitz continuity guarantees a success. Its expected count is $`N\int P(b(t))\,dt`$ with radius now $`u`$. Always $`P(b)\le\min(e^{-Fb/M},(1-b/M)^k)`$ by the two sampling orders.

Put $`D=Mu`$, $`B=\log N`$. Consider the planar lattice $`(uv,M(vt-p))`$ for integer $`v,p`$, of determinant $`D`$. Its shortest nonzero sup length $`h`$ is at most $`\sqrt D`$ by Minkowski, with primitive vector from $`(n,p)`$, $`n>0`$. Write $`r`$ for the smaller absolute coordinate. The strict count satisfies

```math
b(t)=D f(h,r)+O(h+1),\qquad
f(h,r)=\frac{1+2\mathbb E\lfloor h+U\rfloor}{h},
  \quad U\sim\mathrm{Unif}[-r,r].
```

Ignore null ties in the grid integral. Indeed in the symmetric square of radius $`D`$ the parallel lattice lines have determinant against the primitive vector equal to $`jD`$ for integral $`j`$. At fixed dominant-axis coordinate $`Dx`$, $`-1<x<1`$, they meet the square for $`|j-rx|<h`$ after reflections. Each line has mesh $`h`$ along that axis. Integrating the integer count and halving gives the formula with unit rounding per line, including removal of zero. In particular $`f\ge2-1/h`$.

If $`h<1`$, the first $`\lceil D\rceil-1`$ multiples of $`n<1/u`$ are forbidden. Union over these denominators costs $`O(u^{-1}e^{-Fu+O(1)})=o(1)`$ by $`S`$. For $`h\ge1`$ we have $`f\ge3/2`$, with a uniform positive gap outside a small fixed neighborhood of $`(2,0)`$, and locally

```math
f\ge 3/2+c_1(|h-2|+r).
```

Here are details. For $`1\le h\le3/2`$ the mean floor is at least $`1/2+(h-1)/2`$ by averaging (use the upper tail as well). More explicitly, for $`r\le h`$, ignoring values above one gives at least $`\min(1,1/2+(h-1)/(2r))`$ and the tail above two adds $`(h+r-2)_+/(2r)`$ for $`r>0`$, proving the bound. Thus $`f\ge1+1/h`$. For $`3/2\le h<2`$ symmetry gives mean at least one, hence $`f\ge3/h`$. For $`h\ge2`$ use $`2-1/h`$. At $`h=2,r>0`$ the mean is $`3/2`$ by symmetry. Continuity for positive $`r`$ and, near two, the tail above two of probability at least $`1/4`$ when $`|h-2|\le r/2`$ give both gap statements.

For $`h\ge B^2`$ the count is at least $`2D-O(D/B^2)`$ since $`h^2\le D`$. Hence the grid contribution is $`O(e^{-2z})`$ by $`T`$ when $`M>k^{1.1}`$ (then $`kT-k^2T/F=o(1)`$), and by $`2Fu\ge(8/3-o(1))J`$ otherwise using the exponential sampling bound, since $`ku=O(B)`$ and $`1-2u`$ stays bounded below. The region $`h\le A`$ has measure $`O(A^2/(Mu))`$ by summing $`\|nt\|\le A/M`$ over $`n\le A/u`$. For a sufficiently large fixed $`A`$, on $`A<h<B^2`$ we have $`b\ge1.8D`$ by the rounding estimate. Its contribution is $`o(1)`$ since $`kB^4/u`$ times $`\exp(-1.8Fu)`$ vanishes using $`Fu\ge\max((4/3-o(1))J,ku)`$ and $`ku\gg B`$ (split at $`B=J^2`$). The bounded region away from $`(2,0)`$ likewise vanishes by the fixed gap and $`k/u=O(k^2/J)`$.

In the neighborhood split into shells $`j/J\le |h-2|+r<(j+1)/J`$. Either $`un`$ is within $`(j+1)/J`$ of two and $`M\|nt\|`$ within that distance of zero, or conversely. When $`B\le J^2`$ each shell thus costs at most

```math
C\frac{k}{u}\frac{(j+1)^2}{J^2}\exp(-3Fu/2-c_2 j)
```

including grid size and sampling, since $`u=o(1/J)`$. Summation gives the claimed bound by $`S`$. For larger $`B`$ the entire bounded region vanishes directly.

## THM_W46C_REGULAR

Suppose $`M\ge k^{1+\epsilon}`$ for fixed $`\epsilon>0`$. At $`d=T+z/k`$ for fixed real $`z`$, write $`q=2d`$, $`w=1-q`$. Then

```math
\Pr(L\ge d)\ge (1+C/(Nw^k))^{-1}-o(1).
```

We give the pair estimate in detail. Put $`B=\log N`$, $`R=B^{20}`$, $`D=Md`$. Then $`kd\asymp B`$, $`w`$ is bounded below and $`D`$ dominates every fixed power of $`B`$ (split at $`B=J^2`$). Retain times for which the lattice $`(v/M,(vt-p)/d)`$ has shortest sup length at least $`D^{-2/3}`$. The discarded measure is $`O(D^{-1/3})`$ by union over positive $`v\le MD^{-2/3}`$. The planar dual has minimum at least $`D^{1/3}`$ by rotation and scaling.

For retained $`t,s`$ the joint strict hit fraction is counted in the box $`(0,1]\times(-1,1)^2`$ of the lattice

```math
(v/M,(vt-p)/d,(vs-l)/d),\qquad
\text{dual } (M(c-at-bs),da,db),\quad a,b,c\in\mathbb Z.
```

For clarity, smooth each box from above and below by enlarging or shrinking each face by $`\eta=B^{-3}`$ and convolving with a smooth nonnegative unit mass supported in the sup ball of radius $`\eta`$ (scaled fixed bump). Poisson summation gives the fraction as bounded by $`d^2`$ times the corresponding dual Fourier sums. The transforms are $`O_m((1+\eta\|\xi\|_\infty)^{-m})`$ by integration by parts. The dual minimum is at least $`d`$, but we need a better count than cubic packing at that scale.

For a dual cube of radius $`Y\ge1`$ containing points of span rank at least two, their number is

```math
O(Y^2/(dD^{1/3})+Y^3/(dD)).
```

Indeed in rank two the plane covolume is at least $`Md^2 D^{-2/3}`$ since the cross product of two independent dual vectors belongs to $`Md^2`$ times the primal lattice by the cofactor identity, and either planar projection with first coordinate retained gives the minimum bound whenever nonzero. In rank three the determinant is $`Md^2`$. In either span a fundamental cell of diameter $`O(Y)`$ exists by taking a Voronoi cell, since independent vectors in the cube already give that covering radius. Volume comparison proves the count. Rank one costs $`O(1+Y/d)`$. Thus dyadic tails beyond $`R`$ contribute $`o(d/B^3)`$ after scaling (take $`m=10`$). Likewise planar smoothing with factor $`d`$ and planar dual minimum gives each marginal $`q+O(d/B^3)`$.

If the short dual vectors through radius $`R`$ span zero or at least two dimensions, the joint fraction is $`q^2+O(d/B^3)`$ by the count. Otherwise take the primitive generator indexed by $`(a,b,c)`$, necessarily $`ab\ne0`$. The remaining pair region has measure $`O(R^3/(Md^2))`$ by summing the strips $`\|at+bs\|\le R/M`$. On such a strip put $`e=M(at+bs-c)`$. The joint fraction equals, up to $`O(d/B^3)`$, the probability of both hits for uniform $`x\in[0,1]`$ and Haar phases $`(y,y')`$ on

```math
ay+by'=ex\pmod 1.
```

Indeed extending the short line to all multiples costs the same tail. Integrating the smoothed box periodized in the two phase coordinates (arguments divided by $`d`$) against this law with Lebesgue $`x`$ on the real line gives precisely that line sum by character orthogonality, since the annihilator is generated by $`(a,b)`$ even for disconnected fibers. Boundary errors are $`O(d\eta)`$ by uniform phase marginals, including the end strips in $`x`$.

Unless $`|a|=|b|=1`$, the joint probability is at most $`q-c_3d`$. Conditional on one phase the other is a grid of size $`m=\max(|a|,|b|)`$ choosing the conditioning direction accordingly. Its hit fraction is at most $`q+1/m`$, sufficient for small $`q`$ or large $`m`$. For the remaining bounded $`m`$ and $`q`$ in a compact subinterval of $`(0,1)`$, strict loss is uniform by continuity in phase shift and radius. Indeed equality would make both hit indicators equal almost surely, impossible since translating the grid coordinate by $`1/m`$ preserves the law but not its proper hit interval. For unit coefficients the loss is exactly

```math
\int_0^1\min(q,w,\|ex\|)\,dx\gg\min(d,|e|),
```

by interval overlap and integration over full periods for $`|e|\ge1`$ (use the first half for smaller values).

Now integrate the success indicator over retained times to obtain $`X`$. Its mean is $`(1+o(1))w^k`$ by sequential sampling, since $`k d/B^3=o(1)`$ and $`k^2d/M=o(1)`$. Joint success is at most $`(1+o(1))w^{2k}`$ whenever the joint hit fraction is at most $`q^2+O(d/B^2)`$ by sampling with replacement as an upper bound. Here m denotes the larger absolute coefficient also in the unit case. This includes $`m>B^2`$ by the grid estimate. It also includes $`|e|>B^5d`$ for $`m\le B^2`$: the conditional joint probability as a function of the fiber shift is periodic, nonnegative and has mean $`q^2`$ by Haar averaging. Its average over length $`|e|`$ is at most $`q^2(1+1/|e|)`$.

The remaining strips have measure $`O(B^9d/M)`$. Except for unit coefficients with $`|e|<d`$ their contribution is at most

```math
O(B^9 d w^k e^{-c_4 kd}/M)=o(w^{2k}),
```

since $`Nw^k\asymp_z1`$ and $`kd\asymp B`$. The unit exceptions contribute at most $`Cw^k M^{-1}\int_0^d e^{-c_5 kx}\,dx=O(w^k/N)`$ by uniformity of the signed sum modulo one. Cauchy proves the assertion.

## THM_W46C_WINDOW

Consequently $`L=\max(S,kT/F)+O_{\Pr}(1/k)`$, and no deterministic centering gives $`o_{\Pr}(1/k)`$. Indeed $`S\ge kT/F`$ implies $`M\le k^2`$ eventually, while $`kT/F\ge S`$ implies $`M\ge k^{1.1}`$ eventually by monotonicity of $`T`$ and expansion at those powers. In the latter case $`kT/F=T+o(1/k)`$. The lower bounds with fixed negative shifts tending to minus infinity give tightness since $`Nw^k=(1-2zN^{1/k}/k)^k`$. At a sufficiently large fixed positive shift the upper bound is below half, whereas one further unit of shift still has positive limiting lower probability. This proves the width claim.

For $`M\asymp k^\alpha`$, $`\alpha>1`$, the coefficient of $`J/k`$ is $`\max(4/3,(1+\alpha)/2)`$. For $`M/k\to\lambda>1`$ it is $`4/(3\lambda\log(\lambda/(\lambda-1)))`$. Keep actual $`F`$ for window precision. When $`\log M/k\to c>0`$ finite, the center is $`T`$, exceeding $`(1-M^{-1/k})/2`$ by $`M^{-1/k}J/(2k)+O(J^2/k^2)`$. Replacing the varying rate by its limit need not preserve window precision. Replay checks finite identities, not the analytic limits.
