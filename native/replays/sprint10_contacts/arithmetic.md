# Arithmetic used in the proof

<!-- Sprint 10 (29 December 2026) source file round1/overlap/arithmetic.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

1. **Convention.** Write $`v=ga,w=gb`$, $`(a,b)=1`$, $`H=\max(a,b)`$, $`R=H/N`$, $`W(d)=\prod_{p\mid d}(1-p^{-3/4})^{-8}`$. For each speed choose a Boolean mask of its numerator gcd, decreasing under divisibility. Write $`f_v,f_w`$ for their means. At signed center displacement $`n/(gab)`$ there are $`g`$ pairs up to simultaneous integer translation. Let $`P(n)`$ be the fraction passing both masks. For an interval $`I\subset[-U,U],\ U>0`$,

```math
\left|\sum_{0\ne n\in I\cap\mathbb Z}P(n)-|I|f_vf_w\right|\ll f_vf_w U^{3/4} W(ab). \tag{1}
```

This relative two-sided form by local differences is convenient even on very short intervals. Compare the one-sided product bound §2 (project file archive/legacy/uniform-turnover/product.md at c87e930c) and retained pairs §§7–11 (project file native/blueprints/THM_RETAINED_PAIRS.md at c87e930c).

2. **Local differences.** Solve $`a k-b j=n`$ by $`(j,k)=(un+a t,zn+b t)`$, $`az-bu=1`$, $`t`$ uniform modulo $`g`$. For primes dividing $`vw`$ the two numerator valuations capped at their speed exponents have independent laws across primes. At $`p`$ their joint law $`L_i`$ depends only on $`i=\nu_p(n)`$ by unit multiplication and stabilizes at $`\nu_p(gab)`$. Mixing over geometric $`i`$ of tail $`p^{-i}`$ gives the independent law $`B_p`$ by unimodularity (one may use uniform $`n,t`$ modulo a sufficiently large power). For fixed $`n`$, higher digits of $`t`$ beyond those in $`g`$ do not affect the caps.

3. Expand the product of $`L_0+\sum_{i\ge1}1_{p^i\mid n}(L_i-L_{i-1})`$ on the two masks to write $`P(n)=\sum_{d\mid n}c_d`$. Thus $`\sum c_d/d=f_vf_w`$. We claim $`\sum |c_d|d^{-3/4}\ll f_v f_w W(ab)`$. Take absolute measures on the differences and replace one prime at a time with $`B_p`$, keeping all other coordinates fixed. Any positive local measure of mass $`m`$ costs at most $`m(1-1/p)^{-2}`$ by testing both valuations zero, the maximum of the mask product. For $`p\mid ab`$ use this for all terms, with difference mass at most two. The local factor is at most $`(1-1/p)^{-2}(1+2\sum_{i\ge1}p^{-3i/4})\le (1-p^{-3/4})^{-8}`$.

4. At $`p\nmid ab`$ both marginals are correct for every $`i`$. At $`i=0`$ both valuations cannot be positive, so the two decreasing functions have nonpositive covariance by subtracting their values at zero. This term costs at most one. Each difference has absolute mass $`O(1/p)`$ since both measures put mass $`1-O(1/p)`$ at the origin. The resulting factors $`1+O(p^{-7/4})`$ have bounded product. This proves the claim. Count the nonzero multiples of $`d`$ in $`I`$ by $`|I|/d+O((U/d)^{3/4})`$, also for $`d>U`$, to obtain (1).

5. **Graph calculation.** We include the weighted variant of Scale Mass §§1–2 (project file archive/legacy/scale-mass/README.md at c87e930c) and Period Grid P4 (project file archive/legacy/period-grid/power.md at c87e930c), using the maximization from One Hit §§3–5. On each side use distinct positive integers in a dyadic interval with weights in $`[0,1]`$, totals $`m,l`$. If marked pairs have product-weight density $`\rho>0`$ and $`ab/W(ab)^k\le B`$ there for $`k=0`$ or $`80`$, then

```math
\rho^{5/2}ml\ll B. \tag{2}
```

For $`k=0`$, if $`\rho`$ and $`ml/B`$ are at least $`1/D`$, a subgraph of weight $`\ge ml/(C D^C)`$ has

```math
v=z_1 x/d,\quad w=z_2 y/e,\quad a=F_1 x e,\quad b=F_2 y d, \tag{3}
```

with fixed positive integers $`z_i`$, $`F_1/F_2=z_1/z_2`$ reduced, $`F_1 F_2\le C D^C`$, both vertex fractions reduced. The coordinates $`x,d,y,e`$ lie in boxes starting at 1 with upper bounds $`J,D_1,K,D_2`$ satisfying $`JD_1\le C D^C m, KD_2\le C D^C l`$. Throughout, $`C`$ may increase absolutely and $`D\ge1`$.

6. At a prime $`p`$ present in the speeds restrict to valuation classes $`i,j`$ with edges. Divide the two sides by the respective powers. For $`i\ne j`$ multiply $`B`$ by $`W(p)^k p^{-|i-j|}`$, otherwise leave it fixed. Maximize

```math
(\rho^{5/2}ml/B)\,z^{1/20} C_0^{-r}
```

using current quantities over all reachable states, with $`z`$ the fraction of original vertex mass product remaining, $`r`$ the number of present primes below a large absolute $`P_0`$. At an unfixed prime the valuation proportions $`u_i,v_j`$ and edge proportions $`\pi_{ij}`$ obey

```math
\pi_{ij}\le C_0^{-2\mathbf1_{p<P_0}/5} W(p)^{2k\mathbf1_{i\ne j}/5}p^{-2|i-j|/5}(u_i v_j)^{29/50}.
```

By Cauchy each diagonal sums to at most one before the prime factors. Taking $`C_0`$ absolutely large excludes all small primes.

7. For the rest put $`b_0=29/50,\ \lambda=p^{-2/5}`$. Choose $`h`$ maximizing $`u_h v_h`$, $`q=1-\sqrt{u_hv_h}`$. Each marginal outside $`h`$ has mass $`\le2q`$. The main diagonal contributes at most $`(1-q)^{2b_0-1}`$ by extracting the maximum to power $`b_0-1/2`$. The other diagonals together contribute $`O(\lambda q^{b_0})`$ by splitting at a noncentral index and applying Cauchy to the powers on that diagonal. Hence $`q\ll p^{-20/21}`$. The part with both indices noncentral is $`O(q^{2b_0})`$ by the same bound on both marginals. With only one noncentral, distance at least two costs $`O(\lambda^2 q^{b_0})`$. Thus the loss at $`|i-h|+|j-h|\ge2`$ is $`O(p^{-116/105})`$. Taking $`P_0`$ large leaves at least half the edge mass simultaneously.

8. Put $`M=\prod p^h`$ over these primes. In current units let $`v/M=x/d,w/M=y/e`$ reduced. On surviving edges at most one coordinate differs at each prime, so the reduced product is $`xdye`$ with pairwise coprime factors. There are $`O(T)`$ vertices with $`xd/W(xd)^k\le T`$. Indeed $`xd\le T`$ and the dyadic range of $`x/d`$ give a box of area $`O(T)`$. In $`2^jT<xd\le2^{j+1}T`$ use the analogous box and the bound $`W(x)^k W(d)^k>2^j`$. Square this inequality to get $`W(x)^{2k}W(d)^{2k}>2^{2j}`$. The average of $`W(n)^{2k}`$ up to any cutoff is bounded by expanding over squarefree divisors with Euler factors $`1+O_k(p^{-7/4})`$. Thus this box costs $`O(2^{-j}T)`$. Remove vertices of normalized product below $`c\rho m,c\rho l`$ respectively with $`c`$ small. Some edges remain, proving $`\rho^2ml\ll B`$ in the maximizing state. Its objective is $`O(\rho^{1/2}z^{1/20})`$, proving (2) by comparison to the initial state.

9. Under the lower bounds in §5 both current $`\rho,z`$ are bounded below by inverse polynomials in $`D`$. For $`k=0`$ current $`B`$ is the original divided by the product of fixed-prime ratio factors $`F_1F_2`$, so the same comparison bounds this product polynomially. After the low cuts both $`xd,ye`$ are at most polynomial multiples of the respective original masses by their product bound and the other lower cut. Use the dyadic boxes again and undo the two uniform divisions. Multiplying $`M`$ by the respective removed factors gives $`z_1,z_2`$ in (3).

10. **Summations.** On dyadic speed bands with ratio $`r\le1`$ of lower endpoints, $`R\le A`$ gives $`ab\le 2A^2 N^2 r`$. Apply (2) with $`k=80`$ on $`W\ge\Omega`$ dividing this bound by $`\Omega^{80}`$, then sum dyadically to get

```math
\sum_{R\le A} f_vf_w W(ab)^{16}\ll A^{4/5}r^{2/5}N^{4/5}(ml)^{3/5}. \tag{4}
```

The bound holds summed over all pairs of bands of fixed ratio with total masses $`m,l`$ over the two lists by Cauchy on that diagonal. If one band has at most fraction $`\xi`$ of its total, summing those pairs gains $`\xi^{1/10}`$ by extracting this power and using Cauchy at exponent $`1/2`$. Summing also over ratios is geometric. If both totals are $`O(N)`$, this proves

```math
N^{-2}\sum f_v f_w W(ab) R^{-1/4}\ll1, \tag{5}
```

with uniformly negligible tails at zero and infinity. For $`R\le1`$ sum (4) directly on shells. For $`R>1`$ apply Hölder with the sixteenth moment, giving shell bound $`O(A^{1/20-1/4})`$.

11. **Capacity at a fixed numerator.** In (3) suppose each retained center is used at most once on a given side and the weights are retention fractions or smaller. For fixed $`x`$ and $`D'\le d\le2D'`$, the total weight of these vertices is at most $`2D'\tau(D')`$, where $`\tau(D')\to0`$ is the natural density of integers having some divisor in that range. Indeed $`d\mid z_1`$, so their centers on the $`z_1 x`$-grid occupy only such multiples, and vertex $`v`$ uses at least its weight times $`z_1x/(2D')`$ points. For the density fact take $`F(n)=\sum_{p\le Y}\nu_p(n)`$ at fixed $`Y`$. In natural density these valuations are independent geometric with mean sum $`M_Y=\sum_{p\le Y}1/(p-1)\to\infty`$ and variance sum $`O(M_Y)`$. The divisors with $`F(d)<3M_Y/4`$ have reciprocal sum $`O(1/M_Y)+o_{D'\to\infty}(1)`$ by Chebyshev. For the others, $`F(dm)\ge3M_Y/2`$ unless $`F(m)<3M_Y/4`$. Count the first event once and sum the latter exceptions with weights $`1/d`$. Then send $`Y\to\infty`$. This is also the divisor-window mechanism of Wave 72E Step 5 (project file native/blueprints/wave72e.md at c87e930c).

12. **Consequence.** For positive product weight $`\gg N^2`$ of pairs with $`H\le A N`$ at fixed $`A`$ and both totals $`O(N)`$, (4) discards small bands and extreme ratios, yielding one dyadic pair with weight $`\gg N^2`$. In (3) the box areas are $`O(N)`$. By §11 the weight with denominator $`d>L`$ is $`o_{L\to\infty}(N)`$, by summing dyadic intervals up to $`D_1`$ for each $`x`$. Likewise for $`e`$. Thus both vertex sets carry weight $`\gg N`$ on a *common* grid $`d_0[C N]`$, by clearing bounded denominators and the bounded ratio of $`z_1,z_2`$ (take the gcd of the finitely many integral steps $`z_i/d`$ actually used). This last assertion requires center uniqueness on each side.
