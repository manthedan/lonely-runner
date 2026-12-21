# Wave 44C · First arrival and local returns

Write $`d=1/(k+1)`$ for the target and normalize speeds by their minimum, so time is measured in laps. All speeds are positive real unless specified. Norm means distance to the integers.

## PEAK · A finite obstruction to the proposed disproof

For a tight integer tuple $`a`$ with $`k\ge2`$, the feasible points modulo one are isolated by piecewise linearity and nonzero slopes. Each has both rising and falling contacts at residues $`d,1-d`$, respectively. For speeds $`qa_i+e_i`$ put $`x_i=e_i/a_i`$. The scaled time $`s=qt`$ stops at $`N/(a_1+e_1/q)`$. Near a positive lifted peak $`u`$, the exact local constraints are

$`\max_{i\in R}u/(1+x_i/q)\le s\le\min_{j\in F}u/(1+x_j/q)`$.

Thus killing requires $`\max_F x>\min_R x`$, and reflection exchanges the sets. Mere closed overlap is insufficient. Both strict comparisons are necessary and sufficient. Off peak neighborhoods compactness gives a strict deficit on each fixed bounded window. Hence simultaneous killing would refute uniform timeliness, whereas one simple peak protects one orientation for every sufficiently small perturbation. For any fixed base this is a finite permutation test, since strict witnesses persist on breaking ties and rational orders realize integral perturbations after scaling.

For $`3\le k\le12`$ in $`[1,18]`$ the tight counts including dilates are respectively 6,6,5,3,4,2,2,1,1,1. Every one has a simple peak. The replay starts at the first possible rising boundary and skips any blocking open interval to its right endpoint. At a feasible point absence of falling contacts gives strict feasibility immediately to the right. Otherwise record contacts and move to the next rising boundary, since each feasible component begins at one. Empty cases would also trigger failure. This includes the exceptional tuple $`(1,4,5,6,7,11,13)`$. No general simplicity theorem is assumed.

## LAPS · Lower bounds and sharp small dimensions

For $`D=k+1\ge3`$, let $`h`$ be the smallest unit residue above $`D/2`$. The supremal first lap time is at least $`h/D`$. Indeed for speeds $`1,\ldots,k`$ the points $`0,t,\ldots,kt`$ are pairwise separated by at least $`1/D`$ at feasibility, forcing a regular polygon. Thus the only peaks are $`r/D`$ for units $`r`$, with contacts $`r^{-1},-r^{-1}`$ modulo $`D`$. Distinct mirror pairs use disjoint contacts. Set the perturbation of each faller at a lower-half peak to one and all others to zero. The local test kills precisely the lower half, so first times converge to $`h/D`$ as $`q`$ grows. This also gives finite counterexamples to any smaller proposed bound.

By [Rifford, Theorem 1](https://arxiv.org/pdf/2111.13688), in dimensions two through four one lap suffices, hence the first time is at most $`1-d`$ by the slowest coordinate. Consequently the sharp real bounds for one through three are $`1/2,2/3,3/4`$ (one speed is immediate). For four the replay gives at least $`77/120`$. Exhaustive maxima over subsets of $`[1,35]`$ for two through four are $`68/105,99/136,77/120`$ at $`(17,35),(11,24,34),(7,19,24,29)`$ respectively.

For five speeds [Rifford, Theorem 2 and its example](https://arxiv.org/pdf/2111.13688) gives a sharp integer count of two. The replay computes the exact first lap time $`39083/32088`$ for $`(10285,26740,35319,46187,61005)`$.

## BOHR · What equation (23) measures

[Perarnau–Serra, §11 Problem 8](https://arxiv.org/pdf/2409.20160v3) uses simultaneous small norms on $`[0,1)`$. First extend the inequalities to the line. For $`0<b\le1/2`$ the tent $`\Phi(x)=(1-\|x\|/b)_+`$ minorizes the small-norm indicator. It is the circular autocorrelation of an interval of length $`b`$ divided by $`b`$, with coefficients $`b\,\mathrm{sinc}^2(bm)`$, using $`\mathrm{sinc}(x)=\sin(\pi x)/(\pi x)`$ continued at zero. Absolute summability permits termwise integration. The real tent $`K(t)=(1-|t|/W)_+`$ similarly has transform $`W\,\mathrm{sinc}^2(W\xi)`$. Hence

$`\int K(t)\prod_i\Phi(v_i t)\,dt=W b^k\sum_{m\in\mathbb Z^k}\mathrm{sinc}^2(Wm\cdot v)\prod_i\mathrm{sinc}^2(bm_i)\ge W b^k`$.

Full-window relative density is at least $`b^k/2`$ for every $`W>0`$, also on the positive half by symmetry. For the literal clipped set with integer speeds choose $`W=1/v_1\le1`$ using original speeds, giving at least $`d^k/4`$ relative to the entire symmetric window. The same holds for real speeds with minimum at least one. For arbitrarily small real minima clipping defeats that denominator as $`W`$ diverges. Relative to the clipped window the half-window result always applies at width $`\min(W,1)`$. Absolute mass cannot be uniform as $`W`$ shrinks. Simultaneous large norms are a different intersection, with zero measure at target for consecutive speeds by the polygon argument.

## ONE · Universal integer lap count

For $`k\ge2`$ put $`b=1/(2k)`$. On $`[b,1-b]`$ each faster speed $`v`$ can meet only bad arcs centered at positive indices up to $`\lfloor v(1-b)+b\rfloor<v`$. Each costs at most $`2b/v`$.

Thus total cost is strictly below $`2b(k-1)=1-2b`$, giving strict avoidance before $`1-b`$. One is the least integer lap count, including the single-speed case with weak inequality. [Rifford, pp. 8–9](https://arxiv.org/pdf/2111.13688) gives the stronger one-round weak bound $`1/(2k-1)`$. A fixed positive proportional gain in bounded laps remains open here.

## SAMPLE · One lap with arbitrary fixed phases

Choose a uniform $`k`$-subset of $`M\ge2k`$ distinct positive reals. Except with probability at most $`(3/4)^k`$, the minimum has rank at most $`\lceil M/4\rceil`$ by sampling without replacement. Condition on such a minimum. The remaining $`n=k-1`$ draws are uniform among $`P\ge3M/4-1`$ larger speeds. Normalize by this minimum. Each closed bad arc at radius $`b=\log(k)/(32k)`$ costs at most $`q=4b`$ on the unit window by counting complete periods and one remainder, regardless of phase.

Let $`Y`$ be uncovered length. Outside the minimum's arc let $`g(t)`$ be the fraction of remaining candidates hitting. Conditional survival at time $`t`$ is at least $`(1-Pg(t)/(P-n+1))_+^n`$ by sequential sampling. Jensen on the minimum's good region and $`P/(P-n+1)\le3`$ give

$`\mathbb E Y\ge A=(1-q)(1-3q/(1-q))_+^n=k^{-3/8+o(1)}`$.

Exchanging one label changes length by at most $`q`$. Couple completions for two possible next draws by transposing these labels, so each exposure martingale increment has conditional range at most $`q`$. Hoeffding's lemma iterated gives failure probability at most $`(3/4)^k+\exp(-2A^2/(nq^2))=o(1)`$ for $`k\ge2`$. Positive length gives strict clearance.

## TRIPLE · A finite local test with phases

For $`k\ge8`$ in normalized speeds set $`H=k^{18}`$ and $`m=100\lceil\log_2 k\rceil`$. On each triple count nonzero integer vectors of maximum modulus at most $`H`$ whose scalar product with the speeds has modulus below one, allowing zero coordinates. Suppose the average count is at most $`1/(1000k)`$. Then strict clearance above $`1/k`$ occurs within $`m`$ laps, with arbitrary fixed phases. For example powers of any integer above $`H`$ have zero count by reduction modulo the base.

Take time distributed as the sum of $`m`$ independent unit uniforms. A frequency of modulus at least one contributes at most $`2^{-m}`$ by the sinc formula. For each closed hit indicator at radius $`1/k`$, smooth on the circle with the probability Fejér kernel of order $`H`$, namely $`H^{-1}(\sin(\pi Hx)/\sin(\pi x))^2`$. Outside radius $`r=k^{-9}`$ its mass is at most $`1/(2Hr)`$ by the sine chord. Each phase has density at most two by conditioning on one uniform. Thus the expected absolute smoothing error is at most $`8r+1/(2Hr)`$ by the two boundary neighborhoods. Products of up to three factors cost at most $`27r`$ by telescoping.

Put $`p=2/k`$. For a subset of size $`j\le3`$ the smoothed joint expectation differs from $`p^j`$ by at most $`(2H+1)^3 2^{-m}`$ plus $`p^j`$ times its relation count, since each Fourier coefficient costs at most $`p`$. The two errors excluding relations sum to at most $`2/k^7`$. Average relation counts for pairs are at most the triple average by extension with zeros, and singles have none.

For hit count $`X`$ the polynomial $`(1-X)(3-X)(4-X)/12=1-X+5(X)_2/12-(X)_3/12`$ minorizes the zero indicator on nonnegative integers, with falling factorials. Substituting independent moments $`(k)_jp^j`$ gives $`(k-4)/(3k^2)\ge1/(6k)`$. Total error is at most $`3k^3/k^7+(5\cdot4+8)/(12000k)<1/(6k)`$ using $`k+5k^2/12+k^3/12\le3k^3/2`$. This proves positive avoidance. The replay checks the finite sweeps and samples the algebraic estimates, with the general arguments above supplying the proofs.
