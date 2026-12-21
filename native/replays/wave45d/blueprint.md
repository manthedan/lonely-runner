# Wave 45D · Positive translations

For [Perarnau–Serra, §11](https://arxiv.org/pdf/2409.20160v3#page=35), take $`V=\{v_1<\cdots<v_k\}`$ positive integral, $`k\ge2`$, $`a\ge1`$ integral. Write $`W=a+V`$, $`x=a+v_1`$, $`D=v_k-v_1`$, $`L(W)=\max_t\min_{w\in W}\|wt\|`$ on the unit circle and $`p_N(W)`$ for the measure where this minimum exceeds $`1/N`$.

## THM_W45D_DROP · F_W45D_MONO

Closure at $`1/(k+1)`$ is equivalent to LRC at the same size. Indeed for **any** target $`S`$, the odd set $`2S-1`$ has clearance one half at half time, and adding one gives $`2S`$ with clearance $`L(S)`$ by surjectivity. Thus the infimum ratio is exactly twice the infimum clearance. Taking $`S=[k]`$ gives $`2/(k+1)`$, optimal under LRC. Indeed among $`0,t,\ldots,kt`$ two points have circular spacing at most $`1/(k+1)`$, attained in the minimum at $`t=1/(k+1)`$.

Even for both sets primitive take $`k\ge3`$, $`M\equiv1\pmod k`$, $`M\ge k^2`$, and

```math
V=\{1,3,\ldots,2k-3\}\cup\{2M\},\qquad a=1.
```

At $`t=1/2-1/(4M)`$ the even speed hits half and all others have distance at least $`1/2-(2k-3)/(4M)`$. The target contains $`2[k-1]`$, hence has clearance at most $`1/k`$, attained at $`1/(2k)`$ since the last residue is $`3/(2k)`$. Both gcds are one. Thus the primitive infimum lies between $`1/k`$ (union bound at radii below $`1/(2k)`$) and $`2/k`$ by letting $`M`$ grow, asymptotically $`2/k`$ under LRC. Exact half cannot drop to a primitive target. After gcd removal simultaneous half times require all speeds odd by Bézout, so the original speeds have constant parity and a primitive translate must be odd throughout.

## THM_W45D_WINDOW

At $`t=1/(2x+D)`$ the clearance is $`x/(2x+D)`$, reaching the LRC threshold for $`a\ge(v_k-kv_1)/(k-1)`$ and exceeding it above that boundary. This includes every positive shift of an initial segment. Equality at the boundary occurs for $`W=2[k]`$.

Discard the largest $`r`$ speeds temporarily, write $`y=a+v_{k-r}`$ and $`\delta=1/(k+1)`$. The first block is strictly safe throughout $`I=(\delta/x,(1-\delta)/y)`$ of length $`b=\delta(k-y/x)/y`$ when positive. For one outlier $`z`$, strict success follows from $`zb>2\delta`$, since a connected bad component has length $`2\delta/z`$. This length test is sharp for arbitrary interval placement. In particular $`y\le(k-2)x`$ suffices, irrespective of the maximum. More generally for $`1\le r<(k+1)/2`$ it suffices that

```math
(1-2r\delta)b\ge 2\delta\sum_{z>y,\ z\in W}1/z,
  \qquad\text{in particular if}\quad
v_{k-r}+a\le\left(k-\frac{2r}{1-2r\delta}\right)(v_1+a).
```

Indeed each outlier costs strictly less than $`2\delta(b+1/z)`$ by full periods and a remainder. The quantile condition follows since every outlier exceeds $`y`$. For example $`W=\{2,3,4,100\}`$ passes the single outlier test while the endpoint time fails.

## THM_W45D_PHASE · F_W45D_ASYM

Put $`g=\gcd_i(v_i-v_1)`$, $`q=g/\gcd(g,x)`$ and $`E=1/2-L(W)`$. When $`q`$ is even, $`E=0`$. For odd $`q`$,

```math
\frac{\gcd(x,D)}{2(2x+D)}\le E\le\frac{D}{2q(2x+D)}
```

where the lower bound applies **only when** $`D/\gcd(x,D)`$ is odd (otherwise use zero). Indeed the endpoint errors from half, multiplied crosswise and subtracted, give a half-integer times the endpoint gcd in that odd case. At $`t=j/g`$ all phases coincide and run through the grid of order $`q`$. Start nearest half and adjust time toward half by $`1/(q(2x+D))`$ for odd order, balancing the endpoint errors. Even order already hits half.

For $`2x+D>2D^2`$ the upper bound is exact. At an optimum choose nearest integer $`n`$ to $`Dt`$, so $`|Dt-n|\le2E`$. For each difference $`d=v_i-v_1`$ we have $`\|dn/D\|\le4E<1/D`$, hence $`n/D=j/g`$ modulo one. Write $`t=j/g+s`$ modulo one with $`|s|\le2E/D`$. Endpoint errors use the same half-integer lift after removing the integral phase difference at the grid point, since $`4E<1`$. Extrapolating these errors to speed zero on the line with slope $`s`$ and intercept $`xj/g`$ minus that half-integer gives $`1/(2q)\le(2x+D)E/D`$ for odd order. Thus the leading deficit is $`D/(4qa)+O_V(a^{-2})`$ on odd-order classes. For $`V=\{1,3\}`$ every even shift has zero deficit, disproving the proposed universal expansion and eventual monotonicity relative to the source (odd shifts strictly drop).

## THM_W45D_ALL · Uniform exceptional counts

For any $`0<c<1/2`$ and integer $`m`$ with $`h=1/2-c-1/m>0`$, **at most** $`m^{k-1}/h^2`$ positive translations have $`L(W)\le c`$. Divide by $`A`$ for a failure probability on $`[A]`$. This holds even for fixed clearance independent of size.

Let $`B`$ consist of times with $`\|(v_i-v_1)t\|<1/m`$ for every index. Its measure $`b\ge m^{1-k}`$ by partitioning the difference phases into boxes of side $`1/m`$ and subtracting two independent uniform times in matching boxes (collision probability by Cauchy). On $`B`$, the tent $`K_h(xt)=(1-\|xt-1/2\|/h)_+`$ must vanish for a failed shift. The tent has mean $`h`$ and absolutely summable Fourier coefficients of total absolute mass one by normalized convolution of two centered interval indicators followed by translation. For each nonzero frequency $`n`$, the sequence over shifts of integrals of $`1_B(t)e^{2\pi inxt}`$ has squared norm at most $`b`$ by Bessel since the integer frequencies are distinct. The triangle inequality in sequence space thus bounds the squared deviations from $`hb`$ by $`b`$, proving the count.

At half time the largest gap is at least $`1/2`$, sharp there for mixed parity. This beats $`2/(k+1)`$ for $`k\ge4`$, yet integer shifts at that time always hit zero for mixed parity. Conversely if $`L(V)\ge c+\epsilon`$ with $`\epsilon>0`$, partition phases of $`0,t_*,\ldots,At_*`$ at a maximizing time into $`J=\lceil1/\epsilon\rceil`$ equal half-open bins. Differences from the first index in a fullest bin yield at least $`\lceil(A+1)/J\rceil-1`$ distinct strict successes by the triangle inequality.

## THM_W45D_SPARSE · Linear exceptional count

Take $`N=k\ge64`$ or $`N=k+1`$ with $`k\ge4`$. Average over unordered triples the **number** of nonzero integral coefficient vectors of sup norm at most $`400N`$ annihilating that triple with coefficient sum zero, counting both signs. Suppose this average is at most $`1/30`$ (thus also covering $`1/60`$). Then at most $`10000\cdot12000^2 k`$ shifts have $`p_N(W)\le1/300`$. All others give strict clearance above $`1/N`$. A fraction of triples without multiplicities is a different statistic.

Indeed each unbalanced vector fixes at most one shift. Outside a finite set the audited [Wave 41B triples proof](../wave41b/blueprint.md) therefore gives $`p_N(W)>7/2000`$ by its displayed final estimate, since

```math
4/3-31(362/72000)-24((801/800)^3(31/30)-1)-4/64-48/64^2>60(7/2000).
```

Let $`F(t,u)`$ indicate that all $`\|v_it+u\|>1/N`$, and $`P=\iint F`$. Then $`p_N(W)\to P`$ as $`a\to\infty`$ by equidistribution of the graphs $`u=at`$ (each fixed nonconstant Fourier mode integrates to zero eventually, and the boundary has area zero). Hence $`P\ge7/2000`$.

Smooth in $`u`$ with the unit-mass tent centered at zero of radius $`s=1/(10000k)`$. On any graph the integrated change is at most $`2ks`$ by symmetric differences of translated arcs, improved to $`2ks/3`$ by the tent's mean absolute displacement. Thus each failure has smoothed integral at distance at least $`1/12000`$ from $`P`$. The tent multipliers $`b_n`$ lie in $`[0,1]`$ and sum to $`1/s`$. For the Fourier coefficients $`F_n(t)`$ in the second variable, weighted Cauchy followed by Bessel gives

```math
\sum_{a\ge1}\left|\sum_{n\ne0} b_n\int F_n(t)e^{2\pi inat}\,dt\right|^2
  \le s^{-1}\sum_{n\ne0}b_n\int |F_n|^2\le s^{-1}
```

by Parseval. This proves the claim.

## OPEN_W45D_PRIMITIVE

The exact primitive infimum and existence of primitive tight targets of minimum at least two remain unresolved here. The replay excludes such targets through maximum 22 for sizes two through nine by enumerating all possible maxima (opposite slopes meet or a single phase peaks). No finite search implies global exclusion.
