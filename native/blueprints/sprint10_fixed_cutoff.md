# Fixed cutoffs and the density of equal pair sums

Sprint 10 follow-up, 29 December 2026. The proof below is complete in this file, elementary, and assumes no structural result on near coverage. No second reader reviewed it in the sprint; Step 19 says what was checked on import. Throughout, $`N`$ is the integer in the radius $`1/N`$; when $`m=N-1`$ it counts the stationary runner. $`t`$ is uniform on the circle, limits are $`N\to\infty`$ with everything else fixed unless stated, and no bound is effective. Nothing here decides the Lonely Runner Conjecture.

See also the [original-list test](frontier_cutoff.md) for the consequence of this bound on selected majority prefixes of almost covers. The bound remains open.

## Question and result

**Step 1 [definitions; OBJ_FULL_CUTOFF_TRIPLES, OPEN_FIXED_CUTOFF_TRIPLES].** Fix $`N\ge5`$ and $`N/2<m=|W|\le N`$ distinct positive integer speeds. Let $`x>0`$ solve $`\sum_{v\in W}\min(vx,1)=(2m-N)/5`$. The left side increases strictly up to saturation. Use $`b_v=(1-vx)_+`$, $`r_N=2\sum b_v/N=1+3(2m/N-1)/5`$. At a uniform time $`t\bmod1`$ count different rational centers $`a/v\bmod1`$ hit by $`|vt-a|<1/N`$ in $`D`$, and by $`|vt-a|<b_v/N`$ in $`Z`$. At a shared center the smallest speed has the widest arc at both widths. Define

```math
T_K(W)=\mathbb E_t[(Z)_3\,1_{D\le K}],\qquad (z)_j=z(z-1)\cdots(z-j+1),\qquad
e(W)=N^{-3}\#\{(a,b,c,d)\in W^4:a+b=c+d\}.
```

The proposed bound is $`T_K\le r_N^3+o(1)`$ for each fixed integer $`K`$ when $`e(W)\to0`$ and $`\liminf m/N>1/2`$. The cube uses every label before merging. The cutoff uses the full count after merging. Changing either changes the question.

**Step 1a [THM_S10_CUTOFF_THREE; pair bound for actual integer speeds].** At $`K=3`$ every list in Step 1 satisfies $`T_3\le r_N^2\le r_N^3`$, with no energy assumption. Indeed $`(Z)_3\,1_{D\le3}\le(Z)_2`$. For two different labels $`v,w`$, let $`F(t)`$ be the real overlap of the two symmetric intervals of radii $`b_v/(Nv), b_w/(Nw)`$ with centers separated by $`t\ge0`$. It is decreasing in the weak sense and supported below $`1/2`$. Write $`g=(v,w)`$. Each possible difference modulo one occurs with multiplicity $`g`$ on a grid of spacing $`g/(vw)`$. Excluding zero difference, the total contribution is at most

```math
2g\sum_{j\ge1}F(jg/(vw))\ \le\ 2vw\int_0^\infty F(t)\,dt
  = (2b_v/N)(2b_w/N).
```

The integral identity follows by translating one interval across the other. Merging only decreases this upper bound. A label cannot hit two of its own centers at once. Summing over ordered label pairs proves the claim, since $`r_N>1`$. This is the decreasing-overlap argument already used in the earlier arithmetic criterion, here applied at unequal widths.

**Step 1b [BARRIER_S10_PAIR_MEASURES; obstruction to using only first and second factorial measures].** On the phase window $`[-1,1]`$ consider the following abstract simple point process. For $`D=1,\ldots,5`$ take probabilities

```math
(2/3,0,0,1/3,0)+(-2,3,3,-7,3)/10000.
```

All five counts occur, $`\mathbb E D=2`$, $`\mathbb E(D)_2=4`$, and zero count is impossible. Given $`D=d`$, assign the number $`Z`$ in $`[-4/5,4/5]`$ the binomial law with parameters $`d,4/5`$, except at $`d=4`$ where $`Z=2,3,4`$ have probabilities $`(6,8,11)/25`$. Choose the inner slots uniformly given $`Z`$, then draw each point independently and uniformly in its assigned region. At every $`d`$, the first two conditional factorial moments are $`4d/5`$ and $`16(d)_2/25`$. Thus every slot is uniform on the full window and every distinct pair is independent given $`D`$. The expected single and ordered distinct-pair counts on arbitrary measurable tests agree with intensity-one Poisson first and second factorial measures. Nevertheless

```math
\mathbb E[(Z)_3\,1_{D\le4}]-(8/5)^3=8779/156250>1/20.
```

This also defeats every larger cutoff by monotonicity. For every cutoff $`K\ge4`$ it rules out an argument from those two measures alone; at $`K=3`$ Step 1a is such an argument. No stationary extension, energy condition, or realization by integer runners is asserted.

**Step 2 [BARRIER_FIXED_CUTOFF_DENSITY; claim].** Put $`m=N-1,\ H=fN,\ B=(NH)^6`$, with integer $`f\ge1`$. Choose $`A`$ uniformly among the $`m`$-subsets of $`\{0,\ldots,H-1\}`$ and set $`W=B+A`$. Write $`s=8/5`$, $`J=\zeta(2)=\sum_{j\ge1}j^{-2}`$ and let $`\gamma`$ be Euler's constant. For any $`f=f_N`$, $`e(W)=2/(3f)+o_{\Pr}(1)`$. Each race clears strictly at $`1/(2B)`$. For fixed $`K\ge4`$ we obtain two conclusions.

* If $`f_N\to\infty`$, then $`T_K\to s^3 e^{-2}\sum_{j=0}^{K-3}2^j/j!<s^3`$ in probability. For $`K=3`$ the same formula holds. Smaller cutoffs give zero.
* If $`f`$ is fixed, let $`C=3s^2/(fJ)`$ and $`b_K=216(18/(K-2))^{K-2}`$. With probability tending to one the following bounds hold up to any prescribed additive error on either side.

```math
C\!\left(\log\frac{K-3}{s}+\gamma-J-\frac32-\frac58-\frac1{sf}\right)-b_K
\ \le\ T_K-r_N^3\ \le\
C\!\left(\log\frac{f(K-2)+1}{sf}+\frac32\right). \tag{1}
```

In particular $`K=128,\ f=1000`$ gives examples for all sufficiently large $`N`$ with excess greater than $`53/10000>1/200`$ and energy tending to $`1/1500`$. The energy limit is positive. For any fixed energy tolerance one can force excess above $`1/200`$ at some sufficiently large, then fixed, cutoff. There is no counterexample here with energy tending to zero at one fixed cutoff.

**Step 3 [interpretation of (1)].** First take $`N`$ large at each fixed $`f,K`$. Then, for $`K\to\infty,\ f=f(K)\sim c\log K`$ with $`0<c<\infty`$, both bounds tend to $`3s^2/(cJ)`$. Thus the transition within this sampling model occurs at energy of order $`1/\log K`$. This is an iterated limit. The earlier growing-cutoff construction in the sprint report used lower bounds for selected collinear triples. The new calculation also controls the contribution of triples off a line and subtracts the loss caused by the full-count cutoff.

## Passage to an affine model

**Step 4 [uses Step 1].** Put $`s_N=2-2(2m-N)/(5m)`$, so $`r_N=ms_N/N`$. The formula $`x=(2m-N)/(5\sum v)`$ gives $`vx<1`$ and $`|b_v-s_N/2|\le H/(5B)`$. For independent uniform $`u,y\bmod1`$, the time $`t=(\lfloor Bu\rfloor+y)/B`$ is uniform. The phase of $`B+i`$ differs modulo one from $`y+iu`$ by at most $`H/B`$. A union bound over the two boundaries of each width gives probability at most $`10NH/B`$ of any discrepancy before merging. Any pair $`v,w`$ hits a common center with probability $`2\gcd(v,w)/(N\max(v,w))\le 2H/(NB)`$, since the gcd divides $`v-w`$. The capped statistic therefore changes by at most $`11K^3NH/B`$ on passing to raw counts for the affine phases with full width $`2/N`$ and shortened width $`w=s_N/N`$. Width here is total length.

**Step 5 [uses Step 4].** Swapping a chosen and an unchosen label changes the integrated affine statistic by at most $`4K^3/N`$, since one affected label must hit at full width. The change in $`e(W)`$ is at most $`8m^2/N^3`$ by fixing the exchanged entry and two others. Expose the sample in random order. Two possible next choices can be coupled by transposing them in the rest of the permutation. Each conditional expectation increment is bounded by the relevant swap bound. The increments are orthogonal, so variances are $`O_K(1/N)`$. It suffices to compute expectations. The parent interval has $`(2H^3+H)/3`$ ordered equal sums by summing the squared triangular counts. Terms with three or two distinct positions number $`O(H^2)`$, and those with one number $`H`$. Multiplying the counts with $`j`$ positions by $`(m)_j/(H)_j`$ yields $`\mathbb E e(W)=2/(3f)+O(1/N)`$ uniformly in $`f`$.

**Step 6 [uses Steps 4–5].** For distinct indices the two affine phases are independent uniform variables. Indeed their difference is a nonzero integer multiple of uniform $`u`$, independent of the first phase. For the whole interval of $`H`$ indices write $`D_*,Z_*`$ for the two counts. Their means are $`2f,s_N f`$, with variances at most their means. If $`f_N\to\infty`$, the two counts divided by $`f`$ converge in probability to $`2,s`$. Given the phases, sample without replacement. With $`d=D_*,z=Z_*`$, the probability of $`i`$ short hits and $`j`$ full-only hits is

```math
\frac{\binom zi\binom{d-z}j\binom{H-d}{m-i-j}}{\binom Hm}.
```

For bounded $`i,j`$ the zero-count ratio is $`\prod_{a=0}^{m-1}(1-d/(H-a))\to e^{-2}`$ in probability by taking logarithms. Dividing the displayed expression by that ratio gives the limit $`s^i(2-s)^j/(i!j!)`$. The finite sum with $`i+j\le K`$, weighted by $`(i)_3`$, gives Step 2. For fixed $`f>1`$ the expected full miss is at least $`\binom{H-2f}m/\binom Hm\to(1-1/f)^{2f}>0`$ by convexity in the integer $`d`$ of $`\binom{H-d}m`$ (its second difference is nonnegative). The same swap estimate and coupling give positive strict safe length bounded away from zero with high probability in this case.

## Triples before the cutoff, with fixed f

**Step 7 [uses Step 4].** Lift each parent full hit to the lattice point $`(i,n_i)`$ with $`|y+iu-n_i|<1/N`$, taking $`u,y\in[0,1)`$. If the full set is noncollinear, a triangulation using every point has at least $`D_*-2`$ nondegenerate triangles. Start with the hull and insert boundary or interior points, subdividing edges as needed. Each triangle has area at least $`1/2`$. The containing strip over $`[0,H-1]`$ has area $`2(H-1)/N`$. Hence $`D_*\le4f+2`$ in that case. A collinear triple may still sit in a noncollinear full set.

**Step 8 [uses Steps 4, 6].** Consider sorted indices $`i,i+ag,i+hg`$, $`0<a<h,\ (a,h)=1`$. Both endpoints are short with probability $`w^2`$. Conditional on their errors, $`u`$ is uniform on the $`hg`$ inverse images of the phase difference. Thus the endpoint numerator difference modulo $`hg`$ is uniform. At the middle index the interpolated numerator modulo one is uniform on the $`h`$-grid, independently of the two errors. Let $`U,V`$ be independent uniform on $`[0,1]`$, $`\alpha=a/h,\ p_\alpha(t)=\Pr((1-\alpha)U+\alpha V\ge t)`$, $`x=wh`$ locally. Conditional on short endpoints, the middle is short with probability

```math
\frac{1+2\sum_{\ell\ge1}p_\alpha(\ell/x)}h.
```

The first term is precisely collinearity. Each offset $`\pm\ell/h`$ permits a corresponding side of the interpolated error interval of width $`w`$. Symmetry gives the two equal contributions, and $`w<1/2`$ prevents aliasing.

**Step 9 [uses Step 8].** Set $`\lambda=(m)_3/(H)_3,\ C_N=3\lambda w^2H^2\to3s^2/f`$. Let $`U_N`$ be the expected ordered shortened triple count from noncollinear triples before cutoff, including sample selection. With $`\delta_\alpha(x)=x-2\sum_{\ell\ge1}p_\alpha(\ell/x)`$, a bar denoting the average over the $`\varphi(h)`$ allowed $`a`$, and $`\{t\}`$ the fractional part, one has

```math
\frac{(m)_3w^3-U_N}{C_N}
  =\sum_{h=2}^{H-1}\frac{\varphi(h)}{h^2}W_0(h/H)\overline{\delta}(wh),\qquad
W_0(z)=2z\sum_{g\ge1}(1-gz)_+=1-z+z^2\{1/z\}(1-\{1/z\}).
```

Indeed there are $`H-hg`$ placements for positive span $`hg<H`$ and six orderings. The comparison value uses independent phases. Its difference from $`r_N^3`$ is $`O(1/N)`$.

**Step 10 [uses Step 9].** For $`x\le1`$, $`\delta=x`$. For $`x\ge1`$, $`|\delta-1|\le1/(2x)`$. In fact $`\int_0^\infty p_\alpha=1/2`$. The trapezoidal sum with mesh $`1/x`$ minus this integral is $`(1-\delta)/(2x)`$. On each cell $`[l,r]`$ the error is $`\frac12\int_l^r(t-l)(r-t)p_\alpha''(t)\,dt`$ by two integrations. The density $`-p'_\alpha`$ is the convolution of two uniform densities, increasing, then constant, then decreasing, of height at most $`1/\max(\alpha,1-\alpha)\le2`$. Each sign of $`p_\alpha''`$ has integral mass at most two. The kernel before the factor $`1/2`$ lies between zero and $`1/(4x^2)`$, proving the bound.

**Step 11 [uses Steps 9–10].** Write $`A_0=sf`$. The lower and upper limits of the deficit in Step 9 lie between

```math
(\log A_0-3/2)/J\quad\text{and}\quad(\log A_0+5/8+1/A_0)/J.
```

Indeed $`\sum_{h\le t}\varphi(h)/h=t/J+O(\log(2t))`$ by expanding $`\sum_{d\mid h}\mu(d)/d`$ and summing over multiples. The reciprocal $`1/J=\sum_{d\ge1}\mu(d)/d^2`$ follows by absolute convergence. The bounds in Step 10 thus give Riemann integrals with measure $`dz/(Jz)`$, $`z=h/H`$. The factor $`x=s_N f z`$ cancels the singularity at zero. Below $`1/A_0`$ the integral before division by $`J`$ lies between zero and one. Above it use $`1-z\le W_0(z)\le1-z+z^2/4\le1`$. The integral of $`W_0(z)/z`$ there lies between $`\log A_0-1`$ and $`\log A_0-1+1/A_0+1/8`$. The $`\delta-1`$ error is at most $`1/2`$.

## Collinear triples and the full-count cutoff

**Step 12 [uses Steps 7–9].** Group a triple on a line by the reduced denominator $`q`$ of its slope and endpoint distance $`lq`$, $`l\ge2`$. Among the $`lq`$ equally likely endpoint numerator differences modulo $`lq`$, exactly $`\varphi(q)`$ have that denominator, including $`\varphi(1)=1`$. There are $`l-1`$ choices of the middle index and all the intervening lattice points on the line are short by convexity. The contribution to the uncut expected count divided by $`C_N`$ is

```math
M_{l,q}=\frac{2}{H^2}\frac{l-1}{l}\frac{\varphi(q)}q(H-lq)_+.
```

**Step 13 [uses Step 12].** Conditional on including a particular triple, the other $`m-3`$ selected indices are uniform among $`H-3`$. Put all $`D_*-3`$ other full hits first in an ordering. The cutoff passes precisely if the selected position $`L_N`$ of rank $`r=K-2`$ in that ordering exceeds $`D_*-3`$. This distribution is independent of the phases and identical for every triple, so we may use one independent variable when integrating the conditional probabilities. Take $`N`$ large enough that $`m-3\ge r`$. Since $`D_*\ge l+1`$, the upper sum keeps only $`l\le L_N+1`$. For a collinear full set, $`D_*\le1+\lfloor(H-1)/q\rfloor`$. Thus $`q>H/L_N`$ suffices for the lower sum in that case.

**Step 14 [uses Steps 7, 12–13].** For the upper bound use $`U_N+C_N\mathbb E\sum_{2\le l\le L_N+1,\ q\ge1} M_{l,q}`$. For the lower bound use $`U_N+C_N\mathbb E\sum_{l\ge2,\ q\ge1}M_{l,q}1_{q>H/L_N}`$ minus one error for all noncollinear full sets. There the loss, including collinear triples in those sets, is at most

```math
\lambda(4f+2)^3\Pr(L_N\le4f+2)\le216(18/r)^r=b_K.
```

Indeed $`\lambda\le f^{-3}`$. A union bound over $`r`$ slots among at most $`6f`$ gives $`\binom{6f}r f^{-r}\le(18/r)^r`$. This avoids truncating the unbounded count of collinear triples before applying the sampling probability.

**Step 15 [uses Steps 11–14].** At fixed $`f,K`$, $`L_N`$ converges in distribution to the trial number $`L`$ of the $`r`$th success in independent trials of probability $`1/f`$, by sampling any fixed initial string without replacement. The mean of $`L_N`$ is $`r(H-2)/(m-2)`$ by equal expected gaps and $`\mathbb E L=fr`$. At each fixed $`l`$, summing $`M_{l,q}`$ by Step 11 gives $`(l-1)/(Jl^2)`$, with an additional factor $`(1-l/L)_+^2`$ for $`q>H/L`$ at each fixed $`L`$. The integral is triangular. The unrestricted finite sum over $`q`$ is at most $`1/l`$ by comparison with an integral. The expected tail over $`l>j`$ under either cutoff is at most $`\mathbb E(L_N+1)/j`$. This justifies both limits.

**Step 16 [uses Step 15].** The upper harmonic sum $`\sum_{l=2}^{L+1}(l-1)/l^2`$ is at most $`\log(L+1)`$, with mean at most $`\log(fr+1)`$. With $`H_L^{(a)}=\sum_{l\le L}l^{-a}`$ and $`H_L=H_L^{(1)}`$, the lower sum before division by $`J`$ is

```math
\sum_{l=2}^{L}\frac{l-1}{l^2}(1-l/L)^2
  =H_L-H_L^{(2)}-\frac32+\frac{2H_L-1/2}{L}
  \ge\log L+\gamma-J-3/2.
```

For $`r\ge2`$, $`\mathbb E[1/(L-1)]=1/(f(r-1))`$ since $`\binom{l-1}{r-1}/(l-1)=\binom{l-2}{r-2}/(r-1)`$ in the negative binomial law. Hence $`\mathbb E\log L\ge\log(f(r-1))`$ by Jensen. Combining with Step 11 gives (1). This finishes the draft proof.

## Reproduction and limits

**Step 17 [checks].** The verifier ([model_checks.py](../replays/sprint10_fixed_cutoff/model_checks.py), run by verify.py) integrates actual integer races by an exact endpoint sweep. It compares this with a separate midpoint partition, the project oracle, and common dilations on 13 controls. It checks the five-outcome distribution and its conditional moments in Step 1b by fractions. Another routine integrates the affine torus directly in eight small cases. Between consecutive crossings of phase boundaries as $`u`$ varies, each vertical slice length is affine, so midpoint integration is exact. The geometric collinear and noncollinear totals agree with Steps 8 and 12, and 23 sampled cutoffs satisfy the finite bounds. The logarithms are bounded with the geometric remainder for twice the odd-power series of $`(x-1)/(x+1)`$. Rational estimates give $`\log(625/8)>4.358,\ \gamma>0.56,\ J<1.65`$, yielding a lower bound above $`0.005317`$ after the tail at $`K=128`$. These checks do not prove the limiting argument.

**Step 18 [limits].** The [screen](../replays/sprint10_fixed_cutoff/results.txt) uses deterministic integer hashes, not uniform sampling. On import the screen was cut from 106 rows (102 distinct lists) to 32 rows (31 distinct lists) so that the run takes under a minute; the full screen was replayed once from the sprint copy and matched its recorded output. Scores are floored to units of $`10^{-4}`$ only after exact integration. Rows with the same speeds are counted once in the last line. A decisive falsifier would require a fixed $`K`$, a majority sequence with $`e(W)\to0`$, and a positive limiting excess. Look next at deterministic subsets chosen for concurrent near-linear alignments at several denominators, while controlling all repeated differences. Such a choice evades the uniform sampling law of Step 13. The general bound and unrestricted Lonely Runner remain open.

**Step 19 [import check, uses Steps 1–16].** Checked on import, by one reader: the algebra of Step 1 ($`r_N`$), Step 1a in full, the moments in Step 1b (also exact in the verifier), the energy count of Step 5, the Poisson limit of Step 6, the area bound of Step 7, the identity for $`W_0`$ in Step 9, the harmonic identity and the negative binomial mean in Step 16, the assembly of both sides of (1) from Steps 11, 14 and 16, and the number $`53/10000`$. Read but not rederived: the conditional law in Step 8, the trapezoid bound in Step 10 and the exchange of limits in Step 15. No gap was found and nothing was repaired. A full audit of 31 December 2026 then rederived every step, including Steps 8, 10 and 15, and found no gap in the mathematics. The barrier does not answer the question of Step 1: its energy stays positive.

