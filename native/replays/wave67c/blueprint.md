# Wave 67C · Simultaneous valuation bands and signed transport

Step 1 [setup, THM_W66C_AFFINE_POLARIZATION]. For $`k\ge2`$ distinct positive integer speeds $`V=(v_i)`$ of gcd one, put $`L(V)=\max_{t\in\mathbb T}\min_i\|v_it\|`$, with distance to integers.
For $`0<\delta<1/2`$ use the unit-mass box of length $`r=1/2-\delta`$ and its autocorrelation $`\phi(x)=(r-\|x\|)_+/r^2`$.
Write $`\Lambda=\{m\in\mathbb Z^k:m\cdot V=0\}`$, $`\Sigma m=\sum m_i`$, $`w_m=\prod_i\widehat\phi(m_i)`$.
The coefficients are nonnegative and summable by Parseval on the box. With $`e(x)=\exp(2\pi i x)`$ and $`z=\mathbf1/2`$, integration gives

```math
G(x)=\int_{\mathbb T}\prod_i\phi(v_it+x_i)\,dt=\sum_{m\in\Lambda}w_m e(m\cdot x),\qquad
D:=\Delta_h(V,\delta;0)=G(z)=\sum_{\Sigma m\ {\mathrm{even}}}w_m-\sum_{\Sigma m\ {\mathrm{odd}}}w_m.
```

Thus $`D>0`$ iff $`L(V)>\delta`$ by continuity and strict interior positivity. Both signs include all their affine levels, with opposite levels paired by negation.

## THM_W67C_BAND_TRANSPORT · simultaneous bands

Step 2 [1]. Fix an integer $`N\ge3`$, prime $`p`$, $`R=\max_i\nu_p(v_i)`$, $`0\le w\le R`$ integral and $`B=p^s`$ with $`s\ge1`$, $`p^w B<N`$.
Take $`a`$ uniformly modulo $`p^R B`$ subject to $`B\nmid a`$, and $`t=a/(p^RB)`$. This mixes the reduced denominators $`p^{R+j}`$, $`1\le j\le s`$.
At depth $`d=R-\nu_p(v)`$ put $`q=p^d`$. The unit part of $`v`$ permutes the residues modulo $`Bq`$ outside the multiples of $`B`$, each with equal multiplicity.
Of the $`(B-1)q`$ residues, the number at distance at most $`Bq/N`$ from zero is $`2(\lfloor Bq/N\rfloor-\lfloor q/N\rfloor)`$, counting each side separately.
This is zero for $`d\le w`$. Thus, writing $`m_w=\#\{v:d>w\}`$, the grid probability of a strict witness is at least

```math
1-\sum_{d(v)>w}\frac{2(\lfloor Bq_v/N\rfloor-\lfloor q_v/N\rfloor)}{(B-1)q_v}
\ \ge\ 1-\frac{2B m_w}{(B-1)N}.
```

Either positive bound implies $`D>0`$ at $`\delta=1/N`$. For $`p=2`$ take the largest allowed power $`B`$ if it exists.
Then $`N/(2B)\le 2^w`$, so $`m_w<N/2-2^w`$ suffices even for a growing band. At $`N=k+1`$ this approaches half the speeds whenever $`2^w=o(k)`$.

More quantitatively, let $`Q=p^RB`$ and let $`f`$ be the fraction of good points among the $`Q(1-1/B)`$ sampled points.
The clearance margin is at least $`1/(NQ)`$ there. Disjoint arcs of radius $`1/(2NQ\max V)`$ retain half this margin. Thus at $`\delta=1/N`$,

```math
D\ge \frac{f(1-1/B)}{N\max V}\left(\frac{1}{2NQr^2}\right)^k.
```

Step 3 [2, sharp first-moment obstruction]. Let $`p=2,\ N=2M,\ M=2^S,\ S\ge2,\ R\ge S`$. Allow any probability on the union of shells $`t=a/2^{R+j}`$ with odd $`a`$ and $`1\le j\le S`$.
For a speed of depth $`d\ge1`$ average the odd part uniformly modulo $`2^{S+d}`$. At each point in shell $`j`$ its bad probability times $`M`$ is respectively $`0,2,1`$ for $`d+j\le S,\ d+j=S+1,\ d+j>S+1`$, by counting odd residues.
Randomize $`d=1,\ldots,S`$ with probabilities $`2^{d-1}/(M-1)`$. The scaled mean in each shell is $`(2\cdot2^{S-j}+\sum_{d=S+2-j}^S2^{d-1})/(M-1)=M/(M-1)`$.
Some lower speed therefore costs at least $`1/(M-1)`$. Step 2 with $`B=M`$ attains it. Equality forces all depth averages to equal the mean, hence shell masses $`2^{j-1}/(M-1)`$ by the triangular equations in increasing depth.
This minimax statement concerns a uniform per-speed charge before seeing the lower speeds. It allows no inference that a cover exists.

Step 4 [2, simultaneous equality]. Now allow every $`R`$. Let $`p=2`$, $`m=m_0\ge2`$, $`N=2m+2`$, and $`M=2^S`$ the largest power strictly below $`N`$.
Step 2 with $`B=M`$ works if $`2M>N`$. Otherwise $`N=2M`$, $`m=M-1`$ and a cover would force equality of all charges and exactly one bad speed per point.
Depths with $`q>M`$ lose strictly by the subtracted floor, hence $`q\le M`$ throughout. At shell 1 only $`q=M`$ can hit.
For each odd numerator class modulo $`2M`$ exactly one such speed hits, with unit product congruent to $`\pm1`$. At shell 2 that speed hits exactly one of the two lifts modulo $`4M`$.
No other speed with $`q=M`$ can hit either lift, since an odd product of norm at most two must be $`\pm1`$. Every smaller $`q`$ sees both lifts identically.
Covering the other lift would therefore cause a double hit. This proves $`L(V)>1/(2m+2)`$ even at the first-moment ceiling.

Step 5 [2, power endpoint]. If $`m\ge2`$ is a power of two, set $`M=2m,\ N=M+1,\ B=M`$. The numerator half-count in Step 2 is
$`q-\lceil q/(M+1)\rceil-\lfloor q/(M+1)\rfloor\le q-q/M`$, with equality only at $`q=M`$.
Indeed the subtracted sum is one for $`q\le M`$, and for $`q>M`$ the floor is at least $`q/(2M)`$ while the ceiling exceeds it (odd $`M+1`$ cannot divide $`q`$).
Thus a cover requires all $`m`$ lower speeds to have $`q=M`$ and exactly one hit at each point. In the group of odd units modulo $`4M`$ up to sign, let $`U`$ be their inverse unit parts.
Shell 1 makes $`U`$ a transversal over the classes modulo $`2M`$ up to sign. At shell 2 the allowed bad products are $`\pm1,\pm3`$, so $`U,3U`$ partition the group.
Hence $`9U=U`$. But $`3^{M/2}\equiv1+2M\pmod{4M}`$ by squaring from $`M=4`$, and this even power swaps the two lifts of every class, a contradiction. Thus $`L(V)>1/(2m+1)`$.

Step 6 [2,4–5]. At $`k\ge4`$ a strict majority at the top dyadic level gives $`2m+2\le k+1`$ and strict LRC.
For $`m=0`$ or $`1`$ use the half time for all odd speeds or Step 2 with $`B=2,N=k+1`$, respectively. Exactly half at the top also suffices when $`k`$ is a power of two.

Step 7 [2, comparison with THM_W66C_2ADIC_REGIME_COLLAPSE]. For $`M=2^S\ge8`$, take $`M-3`$ initial odd speeds, $`M/2+2`$ initial odd multiples of $`M/2`$, and $`M/2-1`$ initial odd multiples of $`M`$ plus $`M\operatorname{lcm}(1,3,\ldots,2M-1)`$.
Here $`N=k+1=2M`$. The top gcd is $`M`$. Every old top peak is killed by the lower odds representing all odd classes modulo $`2M`$ up to sign. Even the Step 2 sum with $`B=M`$ charges every lower speed $`1/(M-1)`$ and fails.
With $`w=1,B=M/2`$ only the initial odds cost anything, each $`1/(M-2)`$. The good probability is at least $`1/(M-2)`$.
The difference gcd is one by the speeds 1, 3 and an even speed. The last speed is divisible by every positive integer below $`2M`$, while no speed is divisible by $`2M`$.
Thus the least missing even divisor is $`2M`$ and the even-sector lcm bound follows from Wave 66C Step 10. A relation between 1 and an even speed gives both projected odd girths one.
The initial odds alone give $`M-5`$ independent affine second differences (distinct leading columns), hence the required asymptotic half-rank core.

## THM_W67C_BAND_TRANSPORT · lifting an inequality to individual frequencies

Step 8 [1]. Suppose $`V`$ has both parities and $`r>1/4`$. Let $`E,O`$ denote the even and odd parts of $`\Lambda`$ by sum. Take $`H=2\Lambda`$ or $`H=2\Lambda\cap\{\Sigma\equiv0\bmod4\}`$.
The latter adds exactly one bit since doubling an odd relation changes sum by two modulo four (a mixed-parity speed pair supplies one).
Choose representatives of the $`n`$ blocks on each side, including zero. Write $`a_j,b_i`$ for the even and odd weight sequences on $`H`$ in these coordinates, $`A_j,B_i`$ for their sums.
An $`H`$-periodic signed transport is a matrix of real $`\ell^1(H)`$ kernels $`K_{ij}`$ acting by convolution in the block coordinates.
Require its block totals $`P_{ij}=\sum K_{ij}`$ to have row and column sums one and $`\sum_j K_{ij}*a_j\ge b_i`$ pointwise. This gives unit row and column sums also on the lattice. Summing forces $`PA\ge B`$.

Step 9 [8, inverse]. The zero-block sequence $`a_0`$ has an absolutely summable convolution inverse. Its Fourier series is the average of $`G`$ over shifts by the group generated by coordinate half-shifts, adding $`\mathbf1/4`$ for the refined blocks, by character orthogonality.
For every phase, some half-shift puts all coordinates within $`1/4`$ of zero at time zero, so this average is strictly positive and continuous.
For detail, choose $`C`$ larger than its maximum. The series for $`f=\delta_0-a_0/C`$ has sup norm $`\rho<1`$ on the phase torus.
Truncate $`f=g+h`$ with $`\|h\|_1<\epsilon`$ and $`\rho+2\epsilon<1`$. For convolution powers, $`\|g^{*l}\|_1\le C_g(1+l)^k(\rho+\epsilon)^l`$ by polynomial support size and coefficient bounds from integration.
Binomial expansion gives $`\|f^{*l}\|_1\le C_g(1+l)^k(\rho+2\epsilon)^l`$, proving convergence of $`C^{-1}\sum_{l\ge0} f^{*l}`$ to the inverse.

Step 10 [8–9, signed lift]. Given any real balanced $`P`$ as in Step 8 with $`s_i=(PA)_i-B_i\ge0`$, start with $`K_{ij}=P_{ij}\delta_0`$ and add only to column zero

```math
a_0^{-1}*\left(b_i+s_i\delta_0-\sum_j P_{ij}a_j\right).
```

Equivalently, for $`u=b_i-\sum_jP_{ij}a_j`$, the parenthesis is $`\sum_{h\ne0}u(h)(\delta_h-\delta_0)`$, so forming the correction requires no prior gap value.
This correction has total zero and gives equality with slack $`s_i\delta_0`$. Thus the finite condition is sufficient, even if we require nonnegative block totals whenever $`P\ge0`$.
For such $`P`$ there is also a positive mass allocation, dropping unit column sums on the allocation fractions. For odd $`m`$ in block $`i`$ send fraction $`P_{ij}w_l/(PA)_i`$ of its demand to each even $`l`$ in block $`j`$.
Ignore zero demands. The fractions sum to one and each even load is at most $`w_l\sum_i P_{ij}=w_l`$.

Step 11 [1,8–10, universal signed choice]. Center $`A,B`$ by subtracting their separate means to get $`X,Y`$. Identify odd blocks with $`E/H`$ by subtracting a fixed odd relation.
For each character of $`E/H`$ evaluate at a phase $`x`$ extending it to $`\mathbb Z^k`$ (diagonalize the sublattice by integer basis changes and take roots).
The two block transforms are $`(G(x)+G(x+z))/2`$ and, up to phase, $`(G(x)-G(x+z))/2`$. Nonnegativity gives $`\|Y\|_2\le\|X\|_2`$ by Parseval off the trivial character.
Consequently $`P=\mathbf1\mathbf1^t/n+YX^t/\|X\|_2^2`$ (omit the second term for $`X=0`$) is balanced, has operator norm one and gives $`PA=B+(D/n)\mathbf1`$.
This realizes the exact gap. Strictness still needs a separate input, supplied by Steps 2–7 or the rational integrals below.

## BARRIER_W67C_ONE_BIT · exact sign boundary

Step 12 [8–10]. For nonnegative block totals a transport exists iff every decreasing prefix of $`A`$ dominates the corresponding prefix of $`B`$.
Necessity follows by summing the rows over the largest demands, since the resulting column coefficients lie in $`[0,1]`$ and sum to the prefix length.
For sufficiency raise $`B_i`$ to $`\max(B_i,\lambda)`$ so totals agree. Prefix inequalities persist by concavity of the sorted supply prefix curve over the flattened tail.
For sorted target $`y`$, mix adjacent sorted supplies $`a_j\ge y_1\ge a_{j+1}`$ by a doubly stochastic two-row average to output $`y_1`$ and $`a_j+a_{j+1}-y_1`$. Exact matches can simply be removed.
The remaining prefixes of length below $`j`$ dominate by ordering, longer ones by subtracting $`y_1`$ from the old inequalities at length one more. Iterate and undo sorting.

Step 13 [1,8,12, exact tests]. In order take `[5]` at $`99/600`$, `[6]` at $`99/700`$, then the five `EX_W31A_HALF_K6` $`6`$-sets in card order at $`1/7`$ (see `CASES` in `verify.py`).
For $`c=m\bmod2`$, Walsh inversion of $`G(u/2+x)`$ against $`(-1)^{u\cdot c}`$ over all binary $`u`$ isolates that parity block. Only $`c\cdot V=0\bmod2`$ occur, all attainable by gcd one.
Taking $`x=0,\mathbf1/4`$ gives the total and the cosine-weighted difference of the two refined parts for even parity. Odd blocks split equally by negation.
The replay further splits by $`m_1\bmod4`$, using $`x=(a\mathbf1+b e_1)/4`$, $`a,b\in\{0,1\}`$ and inverse factors $`\cos(\pi(aj+bl)/2)/4`$ for residues $`j,l`$ of sum and first coordinate. Sine terms vanish by negation.
The extra split is surjective within each refined block because in all seven sets another speed has the parity of the first. Put ones on this pair modulo two, lift to a relation by gcd one and double it.
Integrate between all tent knots by multiplying the affine factors on each segment rescaled to $`[0,1]`$ and integrating monomials exactly.

Step 14 [10–13, BARRIER_W66C_COSET_TRANSPORT]. In the seven cases the coarse prefixes fail at lengths $`4,6,4,4,-,5,-`$ respectively (dashes pass all).
This rules out even signed periodic kernels with nonnegative block totals at the five failures. With the extra sum bit all seven satisfy every proper prefix strictly even after adding $`D/n`$ to every demand, and $`D>0`$ in each.
The verifier constructs the nonnegative mixers and checks the lift modulo the extra first-coordinate split. In particular all three Wave 66C convolution obstructions admit this signed lift.
On those three it cannot be a single convolution. Every column outside block zero is nonnegative, so translation invariance would make all columns nonnegative, contradicting Wave 66C.
The five failing half-shifts give zero integral, as do `[5]` and `[6]` at their critical endpoints.

Step 15 [2–14, OPEN_W67C_RESIDUAL_GAP]. For residual sets beyond the band criteria, obtain strict slack for every $`0<\delta<1/(k+1)`$ without evaluating the full gap. Neither the centered contraction nor proper-prefix tests alone imply this.
