# Two uniform cancellation arguments

<!-- Sprint 10 (29 December 2026) source file chair/marked/polynomial.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

All degrees and implicit constants in the test functions are fixed. Write $`e(x)=\exp(2\pi i x)`$. The first argument uses a version of the unit scaling behind the [inverse estimate in gln](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/MaassForms/Automorphic/SpectralGap/Kloosterman.lean#L59-L121). We give the proof for higher degree here. It requires no theorem from that repository.

## 1. An inverse phase twisted by any real polynomial

Fix $`s\ge2`$. For integers $`q>1,h\ne0`$ let $`q_1`$ be the product of the primes $`p`$ occurring exactly once in $`q`$ and not dividing $`h`$. For a real polynomial $`P`$ of degree $`<s`$, on any integer interval of at most $`q`$ entries,

```math
\left|\sum_{(v,q)=1} e(h\bar v/q+P(v))\right|
  \ll_s q^{1+o(1)}q_1^{-1/2^s}. \tag{1}
```

The sum is restricted to that interval, $`\bar v`$ denotes an inverse modulo $`q`$, and the error exponent is independent of $`h,P`$.

Here are the details of the cube estimate. On a finite cyclic group write

```math
\|F\|_{U^s}^{2^s}=\mathbb E_{x,t_1,\ldots,t_s}
\prod_{\omega\in\{0,1\}^s}\mathcal C^{|\omega|}F(x+\omega\cdot t),
```

with $`\mathcal C`$ conjugation. This quantity is nonnegative by averaging the last direction first to get a mean square. We use the triangle inequality and $`|\mathbb E F|\le\|F\|_{U^s}`$. For completeness, in the multilinear expression with distinct vertex functions, hold all directions but $`i`$ fixed. The two faces average over independent basepoints. Cauchy in the other directions bounds the square by a product of two cube expressions, each duplicating one face. Repeating with each direction gives the product of the vertex norms. Expand the sum of two functions at each vertex to get the triangle inequality. All but one function equal to one gives the mean bound. Multiplying by a character preserves the norm, by the alternating second difference.

For $`F(v)=1_{(v,q)=1}e(h\bar v/q)`$ these cube averages factor over the prime powers by CRT, with local frequencies multiplied by units. A factor for $`p\mid q_1`$ is at most $`(2^s-1)/(p-1)`$, which serves equally since only $`C_s^{\omega(q)}/q_1`$ is used. Indeed, on a tuple with all vertices nonzero, scale the whole tuple by a common uniform nonzero field element. The mean phase becomes $`-1/(p-1)`$ unless the alternating sum of the reciprocals is zero. Clearing denominators, the latter condition forces a nonzero polynomial of total degree $`2^s-1`$ to vanish. To see nonvanishing, set the linear form of one vertex to zero as a formal substitution. The other forms remain nonzero on this hyperplane, so one product survives. A nonzero polynomial of degree $`d`$ in $`l`$ variables has at most $`dp^{l-1}`$ zeros by induction on the last-variable degree and its leading coefficient. All other factors are at most one.

Split the given interval into a bounded number of intervals each having span strictly less than $`q/2`$. The sum of absolute normalized Fourier coefficients of such an indicator is $`O(\log(2q))`$ by the geometric series. Hence restriction costs at most this factor in the cube norm. On a cube lying inside the short interval the actual integer lifts form an affine cube, since every face's second difference is zero modulo $`q`$ and has absolute value below $`q`$. Thus the alternating sum of $`P`$ vanishes exactly. Inserting the polynomial phase in this restricted function preserves its cube norm. This proves (1), since $`C_s^{\omega(q)}=q^{o(1)}`$, with $`\omega(q)`$ the number of distinct prime divisors.

For $`q\asymp N`$ and $`0<|h|\le N^8`$, at most $`N^{3/4+o(1)}`$ of the moduli have $`q_1\le\sqrt N`$. Indeed write $`q=q_1 q_2 q_3`$ with $`q_2\mid h`$ and $`q_3`$ squarefull. There are $`O(\sqrt X)`$ squarefull integers through $`X`$ by writing them $`a^2 b^3`$ and summing over $`b`$. Sum the resulting bound $`O(\sqrt{N/q_1})`$ over the small $`q_1`$ and the possible $`q_2`$. We use $`\tau(n)=n^{o(1)}`$ and $`n/\varphi(n)=n^{o(1)}`$ throughout, obtained by absorbing each large-prime factor into $`p^{\epsilon a}`$ at $`p^a\Vert n`$, allowing fixed constants at small primes.

## 2. An inverse result along a sieved progression

Let $`L\to\infty,\ 1\le D\le L^{C}`$, $`b`$ any integer, $`J`$ an interval in $`[-CL,CL]`$, and $`P(t)=\sum_{j=0}^d a_j t^j`$ a real polynomial. If for some fixed $`\epsilon>0`$

```math
\left|\sum_{t\in J\cap\mathbb Z,\ (t-b,D)=1} e(P(t))\right|
  \ge\epsilon L\varphi(D)/D, \tag{2}
```

then there is a **bounded** integer $`m\ge1`$ with $`\|ma_j\|\ll L^{-j}`$ for all $`j\ge1`$. The constants depend only on $`C,d,\epsilon`$. We allow $`D=1`$.

### 2a. Coarse inverse

First take an unsieved sum of size $`L^{1-o(1)}`$. We claim a common denominator $`L^{o(1)}`$ approximating every nonconstant coefficient with errors $`L^{-j+o(1)}`$. The linear case is the geometric series. For degree $`l\ge2`$ expand the square into sums over differences and apply Cauchy between further differencings, $`l-1`$ differences in total. At each new difference the domain remains an interval, zero differences cost $`O_l(1/L)`$ in the normalized bound, and the final linear coefficient is $`l!a_l h_1\cdots h_{l-1}`$. Thus the $`2^{l-1}`$ power of the original absolute sum divided by $`L`$ (normalizing before the power) is bounded by a constant times

```math
L^{-1}+L^{-l+o(1)}
\sum_{m\le (2CL)^{l-1}}\min(L,1/\|l!a_l m\|).
```

Here signed nonzero products have multiplicity $`L^{o(1)}`$, by the divisor bound. If $`l!a_l`$ has a reduced approximant $`a/q`$ within $`1/q^2`$, group $`m`$ in blocks of length at most $`\max(1,\lfloor q/2\rfloor)`$. In each block phases are $`1/(2q)`$-separated, giving $`O(L+q\log(2q))`$ per block. For $`q\le L^l`$ the normalized bound becomes
$`L^{o(1)}(1/q+1/L+q/L^l)`$.
Choose the pigeonhole approximation with $`q\le L^l/G`$ and error at most $`2G/(qL^l)`$, for $`G=L^{o(1)}`$ growing fast enough to absorb the subpower losses and the inverse normalized sum to power $`2^{l-1}`$. More precisely, use the integer cutoff $`\lfloor L^l/G\rfloor`$, so the error is also at most $`1/q^2`$. Then $`q=L^{o(1)}`$. Clear $`l!`$ into the denominator. On residue classes of this denominator, the remaining top-degree error phase has variation $`L^{o(1)}`$. By partial summation some resulting subinterval has an unsieved lower-degree sum of size $`L^{1-o(1)}`$ on that progression. Induct and substitute back. In making the substitution choose a residue representative between zero and the step minus one. The factors introduced have subpower size and do not spoil any scale of approximation.

With the sieve in (2), expand by Möbius inversion. Divisors greater than $`G=L^{o(1)}`$ cost $`O(\tau(D)(L/G+1))`$, negligible by choosing $`G`$ sufficiently large relative to $`\tau(D)D/\varphi(D)`$. Thus one progression of subpower step has a sum of size $`L^{1-o(1)}`$. Use the preceding argument there and substitute back again.

### 2b. Remove the subpower losses

Write $`P=P(0)+R/m+E`$ with $`m=L^{o(1)}`$, $`R`$ an integer polynomial with constant zero and $`\gcd(m,R_1,\ldots,R_d)=1`$ for its coefficients. The coefficients of $`E`$ are $`O(L^{-j+o(1)})`$. For each residue modulo $`m`$, count the admissible integers in any subinterval by Möbius inversion on the primes of $`D`$ outside $`m`$, with error $`O(\tau(D))`$. The limiting weights after dividing by $`\varphi(D)/D`$ are uniform among residues $`u\bmod m`$ with $`(u-b,\gcd(m,D))=1`$. Thus up to a unit scalar, the normalized sum in (2) differs by $`o(1)`$ from

```math
\mathbb E_{u\bmod m,\ (u-b,\gcd(m,D))=1} e(R(u)/m)
\ \cdot\ \frac1L\int_J e(E(t))\,dt.
```

Indeed the unsummed absolute error is $`O(m\tau(D)L^{o(1)})`$ by partial summation, since the variation is subpower.

If $`m`$ is unbounded, pass to a subsequence with a largest prime power $`w=p^a\Vert m`$ tending to infinity. The first factor splits by CRT into factors of modulus at most one. At $`w`$ the polynomial is multiplied by a unit and has at least one nonconstant coefficient a unit modulo $`p`$. If $`p\to\infty`$ the forbidden class modulo $`p`$ changes the mean by $`o(1)`$. Otherwise take $`p`$ fixed and split into the permitted classes $`u=pv+c`$. In the latter case the common denominator of the new nonconstant coefficients is still at least $`w/p^d`$, by the inverse substitution. Each full mean under consideration is the average over $`1,\ldots,w^2`$ by periodicity. A nonvanishing mean contradicts §2a at length $`w^2`$, since even the coarsest nonconstant error is $`w^{-2+o(1)}`$, smaller than the distance between distinct rationals of denominators $`w`$ and $`w^{o(1)}`$. Thus $`m`$ is bounded.

Finally $`\max_{j\ge1}|E_j|L^j`$ is bounded as well. If it tended to infinity along a subsequence, normalize $`E(Lx)`$ by that maximum. After extraction it converges in coefficients to a nonconstant polynomial. Outside arbitrarily short neighborhoods of its finitely many derivative zeros the original phase derivative tends uniformly to infinity in magnitude. Split into a bounded number of monotonicity intervals of the derivative, and integrate by parts to get $`o(1)`$ there, uniformly in the endpoints of $`J/L`$. This contradicts the second factor. All these contradictions on arbitrary subsequences give the stated uniform constants.

## 3. Many small values

Let $`H\to\infty,\ \delta\to0`$. If a real polynomial $`P`$ of fixed degree is within $`\delta`$ of integers at $`\gg H`$ integers of $`[-CH,CH]`$, some bounded positive integer $`m`$ satisfies $`\|mP_j\|\ll\delta H^{-j}`$ for **all** coefficients, including the constant.

For linear polynomials two good sites have a bounded nonzero gap $`b`$, giving $`e_0=\|bP_1\|\le2\delta`$. In a residue class modulo $`b`$, if $`e_0>0`$ the number of good sites is $`O((1+H e_0)(1+\delta/e_0))`$ by monotone travel along a lifted progression. Hence $`e_0\ll\delta/H`$. This also holds when $`e_0=0`$. Use one good site for the constant. In degree $`l\ge2`$ there are $`\gg H`$ shifts $`h`$ for which $`\gg H`$ pairs of good sites differ by $`h`$, by counting pairs. Induct on the difference polynomials with tolerance $`2\delta`$, making the resulting multipliers common by taking a fixed lcm. Then a fixed multiple of $`l h P_l`$ is within $`O(\delta H^{1-l})`$ of an integer for all those $`h`$. The linear case gives the top coefficient with the required precision. Multiply by the bounded denominator and remove the top term modulo one with error $`O(\delta)`$ on the original interval. Induct on the remainder.

For a bivariate polynomial with $`\gg H^2`$ good sites in $`[-CH,CH]^2`$, apply this argument first on the $`\gg H`$ dense vertical slices, use a common lcm, and then apply it to each coefficient as a function of the first coordinate. The precision is $`O(\delta H^{-i-j})`$ at bidegree $`(i,j)`$.
