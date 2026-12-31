# One prime per addition gives the asymptotically worst race

This draft uses [A1–12](blueprint.md). It addresses the specific list in [the opening review §§8–15](../../r1/audit/blueprint.md), including the range where the central formula by itself fails. We give a finite minimization with an absolute error and a limiting law. No threshold or covering theorem is required. See the [review map](../../blueprint.md) for the scope of subsequent checks.

## B. Finite formula

**B1.** Take $`1\le m=o(N)`$, $`L=N-1-m`$ and

```math
W=([1,L]\setminus\{2\})\cup\{N-1\},\qquad
V=QW\cup\{Q a_i/b_i:1\le i\le m\},
```

with m distinct additions, $`a_i,b_i`$ positive coprime, $`1<b_i\mid Q`$. Choose once between allowing all Q or just odd Q. Denote the allowed primes by $`\mathcal P`$. The radius stays $`1/N`$. Write

```math
C=\frac1{2N}-\frac{\mathbf 1_{2\mid N}}{N(N-1)},\quad w_2=C,\qquad
w_s=\sum_{\substack{u+v=s,\ u,v\ge m\\(u,v)=1}}\frac{N-s}{Nuv}
  \quad(N-m\le s\le N-2).
```

Use only the displayed indices, identifying 2 with the central interval. For each s let $`q_{s,j}`$ be the j-th member of $`\mathcal P`$ not dividing s, in increasing order. Let $`A_s(k)=\prod_{j=1}^k(1-1/q_{s,j})`$, $`A_s(0)=1`$.

**B2.** As $`N/m\to\infty`$,

```math
\inf_{Q,a_i,b_i} p_N(V)=
  \min_{\substack{n_s\ge0\ {\mathrm{integers}}\\\sum_s n_s=m}}
\sum_s w_s A_s(n_s)+O(m^2/N^2). \tag{4}
```

The right side is minimized by taking the m largest numbers
$`w_s A_s(j-1)/q_{s,j}`$, breaking ties by earlier j within s. These are exactly successive savings, decreasing in j. For each selection $`(s,j)`$ add $`Qs/q_{s,j}`$, taking Q to be the product of the distinct selected primes. The resulting list is primitive with exactly $`N-1`$ speeds. This is an asymptotic optimum. At finite N the errors have both a geometric and a counting origin. Section B7 shows they are always small compared with the minimum.

**B3. Central interval.** Separate W-clear x according as speed 2 would fail or pass. Where 2 fails, speed 1 excludes the parts near 0 and 1. At $`x=1/2\pm z/N`$ the even and odd constraints become $`wz>1`$ and $`wz<N/2-1`$, respectively. The least even speed is 4 and the largest odd speed is at most $`N-2`$ for odd N and exactly $`N-1`$ for even N. Thus $`1/4<z<1/2`$, with upper end decreased by $`1/(2(N-1))`$ for even N, has total length C.

For any row with $`b\ge N/8`$, the grid cost at each x is at most $`2/N+1/b\le10/N`$. For $`b<N/8,\ a\ge N/2`$, the range traced by $`ax`$ on each full sign interval has length $`a/(4N)\ge1/8`$, so the fraction where $`\|ax\|\le b/N`$ is at most $`18b/N`$ by splitting into unit intervals and one remainder. Given contact the lift cost is $`1/b`$. All these discarded rows therefore cost $`O(m/N^2)`$ in absolute length. For $`b<N/8,\ a<N/2`$, odd a cannot hit, and even a hits exactly when $`az\le b`$ and $`b\mid 2k+1`$ at $`t=(k+x)/Q`$. Only these even rows need be charged to s=2. Their numerators are too small for assignment at any s in the upper range.

**B4. Remaining intervals.** Now x clears the whole prefix $`[1,L]`$ and also $`N-1`$. Use A4–7. At $`s=N-1`$ all cells fail the extra constraint since $`|z|\le1/N`$ in the coordinates of A4. On every retained cell at $`s\le N-2`$ it always passes. In detail, orient $`u\le v`$, write $`y=ux-a_0,\ w=c_0-vx`$ and $`d=D-1\in[1,m-1]`$. Then $`vy+uw=1,\ y,w>1/N`$, so both exceed $`1/N`$ by at most $`D/(Nu)`$, and $`y\le2/N`$. We have

```math
(N-1)x=h+d a_0/u + y-w+d y/u.
```

Since $`d<u,\ (a_0,u)=1`$, the distance is at least $`(1-3m/N)/u>1/N`$ for $`N\ge8m`$. The trimming error is at most $`6m^2/N^2`$.

**B5. Reduction and attainment.** By A6–8 each row can be assigned to at most one of the upper orders, with combined absolute error at most $`43m^2/N^2`$. For fixed s, even imposing all its assigned tests over entire retained intervals leaves probability at least $`A_s(n_s)`$. Indeed $`sk+h`$ is uniform modulo their joint modulus. Selecting a prime divisor from each b and avoiding all these primes costs at most as much as avoiding the first $`n_s`$ allowed primes away from s. The identical argument for $`2k+1`$ works on the central interval. Unassigned rows may be counted anywhere to weaken this lower bound. This proves the lower side of (4).

For the indicated construction, every selected event $`q_{s,j}\mid sk+h`$ actually hits on the whole retained cell since $`|z|\le D/(Nm)\le1/N`$. At the center use $`h=1,\ |2x-1|\le1/N`$. The exclusions therefore cost at least the desired amount. Any additional hits only help. All fractions are distinct in lowest terms. The prefix contains 1, and for each prime in Q one constructed speed lacks this prime. This proves the upper side, with the count and primitivity assertions.

**B6. Individual races.** There is also a formula before optimization. Combine B3's integral of the current avoidance probability over both signs, omitting the discarded rows, with (3) of A8 restricted to $`s\le N-2`$. The absolute error is $`O(m^2/N^2)`$. Alternatively add B3's integral to the leading term of (1), still restricted to those s, with error $`O(m^2/N^2)+o(B_N)`$. This permits every $`m=o(N)`$. For example when all added numerators are 2, the second term is untouched. They can wipe out almost all central length while leaving the other intervals essentially intact when those are significant.

**B7. Relative error.** If $`m<N^{1/3}`$, the central minimum is at least $`C/(m+1)`$ by $`q_{2,j}\ge j+1`$, and in fact $`\gg C/\log(2+m)`$ by the elementary prime reciprocal bound [E2](../interval/blueprint.md). Thus $`m^2/N^2`$ is negligible. For $`m\ge N^{1/3}`$ use A9 to obtain uniformly

```math
w_s=\frac{2DR}{N^2}\frac{\varphi(s)}s+O(D/N^2).
```

Indeed $`1/(uv)=(1/u+1/v)/s`$, and extending the reciprocal sum's endpoint from $`s-m`$ to N costs $`O(1)`$. Also $`Rm/N=O(1)`$. At least half the upper orders have $`n_s\le4`$ for large m. There $`A_s(n_s)\ge1/5`$. A12 now gives minimum $`\gg B_N`$, proving relative precision also in this range. The same conclusions for the unmodified prefix family A1 with all $`b_i>1`$ use the upper costs alone, including $`s=N-1`$, in the range $`m\ge N^\delta`$, any fixed $`\delta>0`$.

## B. The limit and the two scales

**B8.** There is a constant $`0<\kappa_{\mathcal P}<c_0=\prod_p(1-1/p^2)`$ such that for the family of B1

```math
\inf p_N(V)=(1+o(1))\left(\frac{A_2(m)}{2N}+
  \kappa_{\mathcal P}\frac{m^2\log(N/m)}{N^2}\right). \tag{5}
```

By comparison $`p_N(W)=(1+o(1))(1/(2N)+c_0 B_N)`$. Thus $`m\asymp\sqrt N/\log N`$ is where the two contributions to the *minimum* balance. The transition in the length before additions, and the sharp failure of the earlier central approximation for the *relative* length, occur at $`m\asymp\sqrt{N/\log N}`$. The latter conclusion on the maximum error uses [the opening audit §§14–15](../../r1/audit/blueprint.md). Both transitions concern this specified family. No ordinary failure is produced.

**B9. Defining the constant.** Take a uniform $`X\in[0,1]`$ independent of a random set of primes $`\mathcal D`$ containing each p independently with probability $`1/p`$. Set $`Y=\prod_{p\in\mathcal D}(1-1/p)`$, positive almost surely by summability of expected log losses, with mean $`c_0`$. List $`\mathcal P\setminus\mathcal D`$ as $`q_1<q_2<\cdots`$, almost surely infinite. Write

```math
Z_j=XY\,\frac{1}{q_j}\prod_{i<j}(1-1/q_i),\qquad
\kappa_{\mathcal P}= c_0-2\min_{0\le z\le1}
  \left(z+\mathbb E\sum_{j\ge1}(Z_j-z)_+\right).
```

This is a bounded one-dimensional minimization with uniformly truncatable series. It describes the sharp limiting loss from the largest savings. The constant may depend on the choice to allow even Q.

**B10. Verification.** Suppose $`m\ge N^{1/3}`$. Replace the upper weights by B7's main term and scale by $`N^2/(2mR)`$, giving $`X_sY_s`$ with $`X_s=D/m,\ Y_s=\varphi(s)/s`$. The cost of this replacement in the original sum is $`O(m^2/N^2)`$, since each term has a multiplier between zero and one. For each fixed finite set of primes, periodic counting and Riemann sums give convergence of uniform averaging over $`s=N-m,\ldots,N-2`$ to the independent model for X and membership in $`\mathcal D`$. For $`Y_s`$ the mean absolute error after retaining primes through H is at most

```math
\frac1m\sum_{H<p\le N}\frac{m/p+1}{p}
  \ll H^{-1}+(\log N)/m.
```

For any fixed j, with asymptotically arbitrarily high probability the first j permitted primes outside $`\mathcal D`$ also occur below a sufficiently large fixed H. This follows by the finite-prime limit and the almost sure infinitude above. Thus the first j savings converge jointly in distribution and are bounded. The total tail after J savings is at most the product of $`1-1/p`$ over the first J primes of $`\mathcal P`$, uniformly for every s and the limit law. Indeed each such prime is either in the factors of Y or among the first J eligible primes. This tends to zero.

**B11.** The sum of the largest m savings divided by m equals the minimum over z of z plus $`1/m`$ times the sum of all their positive excesses above z, using **all** candidates in this latter sum. Take a threshold between the m-th and $`(m+1)`$-st to see equality, including ties. Step B10 gives uniform convergence on $`[0,1]`$ by truncation and a finite mesh for the remaining Lipschitz functions. The original scaled upper mass divided by m tends to $`c_0/2`$. Thus the optimized upper cost alone with m additions is $`(\kappa_{\mathcal P}+o(1))B_N`$. Positivity follows from B7, and assigning one prime to each upper order gives strict improvement over $`c_0`$ in expectation.

**B12.** Optimizing separately with m additions at the center and another m at the upper orders gives a lower bound. To attain it up to relative $`o(1)`$, allocate $`k=\lfloor m/\log m\rfloor`$ additions at the center for large m, the rest optimally at the upper orders. Dropping k upper selections costs $`O(kmR/N^2)=o(B_N)`$. Also $`A_2(k)/A_2(m)\to1`$ since the sum of prime reciprocals from index k to m is $`O(\log(m/k)/\log k)=o(1)`$ using $`p_j\gg j\log(2j)`$. For $`m<N^{1/3}`$, allocate all additions at the center. The entire upper mass is $`O(B_N)=o(C A_2(m))`$ by a harmonic sum, whether m grows or stays bounded. This proves (5). Taking no exclusions gives the comparison for W. The prime estimates are stated in E2, and $`A_2(m)\asymp1/\log(2+m)`$ follows there by including the primes through m and bounding the additional reciprocal sum by one.
