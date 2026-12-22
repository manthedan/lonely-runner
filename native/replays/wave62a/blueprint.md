# Wave 62A · Hyperplane cubature and sparse affine relations

## THM_W62A_CUBATURE

Step 1 [screen]. Use normalized circle Haar, total Fourier degree $`\max|n|_1`$, and $`m>d\ge1`$ integers.
On the grid of order $`d+1`$ change the binomial weights for the number $`j`$ of zero coordinates to
$`[\binom mj d^{m-j}-(-1)^j\binom{d+1}j d^m]/(d+1)^m`$.
This removes all mass at count zero and preserves moments through $`d`$ by finite differences.
When nonnegative (e.g. $`d=1,2,3,4`$ at $`m=2,6,11,19`$ respectively), uniform sampling within counts
matches every marginal on up to $`d`$ coordinates by falling factorials, hence integrates all degree-$`d`$ modes exactly.

Step 2 [reduction]. For $`m-1`$ variables define a functional on modes of degree at most $`d`$ by support size $`s`$:

```math
g_s=(-1)^s/\binom{m-1}s=m\int_0^\infty(-y)^s(1+y)^{-m-1}\,dy.
```

Substitute $`y=t/(1-t)`$ and integrate by parts. If this functional is positive on nonnegative real polynomials,
it has a probability representation by finite-dimensional separation from the compact convex hull of evaluations (constant fixed).
Insert zero at a uniformly chosen position. Each nonconstant mode averages to $`[s g_{s-1}+(m-s)g_s]/m=0`$.
Conversely, permute any such exact hyperplane law uniformly and mark one of its zero positions uniformly.
Conditionally on the mark, the others are exchangeable. Induction on support in the same averaging identity forces their moments to equal $`g_s`$.
The constructed law rules out **any** mean-one real test nonpositive on the union of coordinate hyperplanes, also on any thickening.

Step 3 [kernels]. Let $`D`$ be the least power of two at least $`d`$, $`L=1+\log_2 D`$, $`m\ge10^6 d L^2`$.
Use $`K_n`$ with Fourier coefficients $`(1-|j|/n)_+`$ (normalized squared geometric sum), $`c_j(x)=\cos(2\pi jx)`$.
For dyadic $`n`$ put $`F_n=2K_{2n}-K_n`$, reproducing frequencies through $`n`$ with coefficient one. From $`K_{2n}=K_n(1+c_n)`$,

```math
F_1-1=2c_1,\qquad F_{2n}-F_n=K_n(2c_{2n}+c_{3n}).
```

Thus every increment is $`B=3K_n b`$ with $`|b|\le1`$ and spectrum at absolute frequencies at least $`n`$ (use $`n=1`$ also for the initial increment).

Step 4 [sign bound]. A nonzero nonnegative multilinear polynomial $`f`$ of degree at most $`h`$ on $`a`$ fair signs
gives their sum a tilted mean of magnitude at most $`\sqrt{4ah\log 3}`$.
Indeed $`\|f\|_4\le3^{h/2}\|f\|_2`$ by splitting $`f=u+\sigma v`$ on the last sign:
Cauchy gives $`\|f\|_4^2\le\|u\|_4^2+3\|v\|_4^2`$, so induct on sign count with degrees $`h,h-1`$ (constants immediate).
Interpolation gives $`\|f\|_2\le3^h\|f\|_1`$. Normalize mean one. Under the tilt, Jensen gives
$`E_f\log f\le\log E f^2\le2h\log3`$ and $`E_f(t\sum\sigma-\log f)\le\log E\exp(t\sum\sigma)\le at^2/2`$
by the cosh series. Optimize both signs of $`t`$.

Step 5 [uses 3–4]. Fix nonzero $`P\ge0`$ of degree at most $`d`$ in $`m-1`$ variables, normalized to Haar mean one.
For a probability density $`\rho\ge1/2`$ let $`G=\int P\prod_i\rho(x_i)`$ and
$`R(U)=G^{-1}\sum_i\int P U(x_i)\prod_{j\ne i}\rho(x_j)`$, the logarithmic directional derivative.
Put $`M=\max_{n\le D\ \mathrm{dyadic}}R(K_n)`$. Independently label each coordinate active with probability $`1/(2n)`$.
Give active coordinates densities $`K_n(1+\sigma b)`$ with independent fair signs, inactive ones the residual density
$`(\rho-K_n/(2n))/(1-1/(2n))`$, valid since $`K_n\le n`$. This mixture gives $`\rho`$.
Tilt the joint law by $`P/G`$. Given active labels of positive tilted probability, the sign density has degree at most $`\lfloor d/n\rfloor`$
since each sign in a monomial requires a frequency of size at least $`n`$ in its own coordinate.
The tilted expected active count is $`R(K_n)/(2n)`$ and the expected active sign sum is $`R(B)/(6n)`$.
Jensen and Step 4 yield $`|R(B)|\le10\sqrt{dM}`$.

Step 6 [uses 5]. Since $`R(1)\le2m`$ and $`K_{2n}=(K_n+F_n)/2`$,
$`M\le2m+10L\sqrt{dM}`$, hence $`M\le4m`$. Thus $`|R(F_n-1)|\le20L\sqrt{dm}`$ for dyadic $`n\le D`$.
Integrating this derivative along a segment from density one bounds $`|\log G|`$ by $`20L\sqrt{dm}`$ times
the sum of absolute coefficients in $`\rho-1`$ expressed in these directions, provided $`\rho\ge1/2`$.

Step 7 [uses 2,3,6]. Write $`G(y)`$ for the polynomial integral with factors $`1-y(F_D-1)`$, so integrating it
against $`m(1+y)^{-m-1}`$ gives Step 2's functional on $`P`$. For $`|y|\le u=1/(32D)`$ these factors exceed $`1/2`$
since $`|F_n-1|\le4n`$ by Fourier coefficients. To control $`u<y\le1`$, if $`y\le1/32`$ take the largest dyadic
$`N\le1/(32y)`$ and replace the factors by $`1-y(F_N-1)-z(F_D-F_N)`$.
Otherwise use $`1-z(F_D-1)`$. At $`z=y`$ both prescriptions recover $`G(y)`$.
The integral has degree $`h\le64dy`$ in $`z`$ by the frequency gap (in the second case just use $`d`$).
For $`|z|\le u`$ the factors exceed $`1/2`$, and the integral is at most $`\exp(60L\sqrt{dm}\,y)`$ by Step 6.

Step 8 [uses 7]. Extrapolation from $`[-u,u]`$ costs at most $`[e(1+y/u)]^h`$ by Lagrange interpolation
on $`h+1`$ equally spaced nodes (denominators $`(2u/h)^h j!(h-j)!`$, $`h!\ge(h/e)^h`$, constants immediate).
For $`y\le1`$ the bracket is at most $`\exp(7L)`$, so $`|G(y)|\le\exp(my/4)`$ on $`[u,1]`$.
On $`[1,\infty)`$ extrapolate $`G`$ directly to get $`|G(y)|\le\exp(20L\sqrt{dm}\,u+7Ld)y^d\le e^{m/8}y^d`$.
The weighted absolute tails are at most $`4e^{-mu/4}`$ and $`e^{m/8}m2^{d-m}/(m-d)`$ respectively
by $`\log(1+y)\ge y/2`$ up to one and $`y^d\le(1+y)^d`$ thereafter.
Both are below $`1/100`$ since $`mu\ge10^6/64`$. On $`[0,u]`$ the integral polynomial is positive,
with weighted contribution at least $`e^{-2}`$ from $`[0,1/m]`$ by Step 6.
This proves positivity and the unrestricted lower bound $`d^*(m,r)=\Omega(m/\log^2 m)`$ for every $`r\ge0`$.

## THM_W62A_AFFINE_CORE

Step 9 [statement]. Strict clearance means $`\min_i\|v_it+\alpha_i\|>1/(k+1)`$ at uniform circle time.
For every fixed $`0<\xi<1/2`$ there exist an integer $`S`$ and $`0<\delta<1`$ such that for all sufficiently large $`k`$,
a list of $`k`$ positive integer speeds with a core of size $`m\ge(1/2+\xi)k`$ having no nonzero **balanced** integer relation
(coefficient sum zero) of support at most $`S`$ and length $`|b|_1\le k^{1-\delta}`$ has strict clearance above $`1/(k+1)`$
on time measure at least $`\xi e^{-2}`$ for **every** choice of phases. Work by contradiction along failures with
$`S=j,\delta=1/j,k\to\infty`$ as $`j\to\infty`$, taking $`m/k\to\theta`$ along a subsequence.

Step 10 [uses 9]. Fix a positive integer truncation order $`s`$ and $`0<a<1/4`$, and set $`\epsilon=a/(4(s+2))`$.
Optionally mark one outside speed $`u`$. After deleting $`O_{s,a}(1)`$ core indices, there is no nonzero relation
on at most $`2s+5`$ indices in the remaining core plus mark of maximum coefficient at most $`k^{1-\epsilon}`$.
Indeed choose $`p>6/\epsilon`$ integral. Given $`p`$ independent such rows, combine with multipliers from zero through
$`\lfloor k^{\epsilon/2}\rfloor`$. The two records (coefficient sum and marked coefficient, zero if absent)
each have $`O_{p,s}(k)`$ values. A collision gives a nonzero balanced core relation of bounded support and length
$`O_{p,s}(k^{1-\epsilon/2})`$, impossible. Delete pivot columns of their span (all short rows), chosen in the core
since projection away from the mark is injective there by $`u>0`$. This works uniformly for each mark separately.

Step 11 [uses 10]. Height means maximum absolute coefficient. Fix $`C\ge1`$, and $`t\le s`$ distinct anchors $`w`$ from the retained list including the mark if present.
Count pairs of a fresh core index $`i`$ and positive $`q\le Ck`$ with $`qv_i=c\cdot w`$, $`|c|_\infty\le Ck`$.
For $`t=0`$ there are none. For each $`i`$ there are $`O_{s,C}(k^{(t+1)\epsilon})`$ representations by partitioning
the coefficient box including $`q`$ into cells of side $`k^{1-\epsilon}`$ and subtracting within cells.
For each divisor $`b\ge k^a`$ at most $`t`$ different indices occur with $`b\mid q`$.
Otherwise combine one row for each of $`t+1`$ indices with multipliers through $`\lceil b^{t/(t+1)}\rceil`$.
Two combinations agree on all anchor coefficients modulo $`b`$. Subtract and divide by $`b`$, obtaining a nonzero row
on at most $`2t+1`$ indices of height $`O_{s,C}(k b^{-1/(t+1)})`$, contradicting Step 10.

Step 12 [uses 11]. Divisors in $`[k^a,k^{2/3}]`$ thus account for $`o(k)`$ pairs by the per-index bound.
For each $`q<k^a`$ there are $`O_{s,C}(k^{t\epsilon})`$ indices by the same cell subtraction on $`c`$ with two fresh positions.
All remaining $`q`$ equal $`fp`$ with $`f<k^a`$ and $`p>k^{2/3}`$ prime: multiply small primes below $`k^a`$ until crossing
$`k^a`$ (would give a forbidden divisor), and two large primes exceed the budget.
There are $`O_C((a+1/\log k)k)`$ such numbers by summing $`O(Ck/(f\log k))`$ over $`f`$.
Indeed $`\pi(x)=O(x/\log x)`$ by bounding primes in $`(n,2n]`$ with $`\binom{2n}n\le4^n`$ and summing dyadically above $`\sqrt x`$.
Each such $`q`$ allows at most $`t`$ indices by Step 11. Thus the pair count is $`O_{s,C}(a k)+o_{s,C,a}(k)`$.

Step 13 [uses 12]. Sum nonzero relation counts at height $`Ck`$ over ordered distinct $`l\le s`$ retained core indices,
appending the mark when present. The sum is at most $`(O_{s,C}(a)+o_{s,C,a}(1))k^l`$.
Induct on $`l`$, starting with count zero at $`l=0`$. Choose a nonzero core position and sign in at most $`2l`$ ways.
Fix the other positions as anchors. Each pair of Step 12 has multiplicity at most one plus the nonzero anchor relation count
at $`2Ck`$ by subtraction from one representation. Sum over anchors and apply induction with doubled constant.

Step 14 [uses 13]. Independently shift each phase by density $`K_{\lfloor Ck\rfloor}`$, enlarging bad radii to
$`1/(k+1)+\eta/k`$ for fixed $`0<\eta<1`$. Write $`q`$ for enlarged arc length and $`\lambda=2+2\eta`$.
The averaged indicator has mean $`q`$, degree at most $`Ck`$, coefficients bounded by $`q`$.
For retained core hit count $`X`$, averaging over time and shifts, for every $`0\le l\le s`$ we have

```math
E\binom Xl=(\lambda\theta)^l/l!+O_{s,C}(a)+o_{s,C,a}(1).
```

Indeed the constant product gives $`\binom{m-O_{s,a}(1)}l q^l`$ and time integration retains only relations,
so Step 13 bounds the rest. With a mark, the same formula holds inserting the marked hit indicator divided by $`q`$
inside the expectation: the extra factor $`q`$ in the coefficient bound cancels. Errors are uniform in mark and phases.

Step 15 [uses 14]. Use the unmarked retained core first. Its avoidance bounds full enlarged avoidance below after
subtracting deleted hits (cost $`O_{s,a}(q)`$) and each outside hit intersected with retained avoidance.
For each outside hit drop the additional core indices deleted for that mark (take the union of deletions).
Apply alternating binomial sums through the largest odd and even orders at most $`s`$ for lower and upper bounds respectively:
at count $`n>0`$ truncation through $`h`$ gives $`(-1)^h\binom{n-1}h`$.
Thus after taking liminf, then $`a\downarrow0`$ and $`s\to\infty`$, enlarged avoidance is bounded below by
$`e^{-\lambda\theta}(1-\lambda(1-\theta))`$ since outside errors are multiplied by at most $`kq`$.

Step 16 [uses 15]. Each shift exceeds circle distance $`\eta/k`$ with probability $`O(1/(C\eta))`$ by integrating
$`K_N(x)\le1/(4N\|x\|^2)`$ from the geometric sum. A lost original hit requires such a shift and an original hit,
independent with hit probability $`2/(k+1)`$. The union costs $`O(1/(C\eta))`$. Send $`C\to\infty`$ then $`\eta\downarrow0`$.
Original avoidance has liminf at least $`2\xi e^{-2}`$, contradicting Step 9.

Step 17 [uses 9–16]. On any miss, take a maximal core satisfying the relation exclusion in Step 9.
It has size below $`(1/2+\xi)k`$. Each outsider individually completes a forbidden row, giving a rational affine expression
on at most $`S-1`$ core speeds. These rows are independent by their private outsider columns.
For independent uniform speeds in $`[1,H]`$, the probability of **any** shifted miss is at most
$`((3k^2)^S/H)^{\lceil(1/2-\xi)k\rceil}`$: fix $`r=\lceil(1/2-\xi)k\rceil`$ outsiders $`O'`$ in $`\binom{k}{r}\le 2^k`$ ways.
For each known $`u\in O'`$ its nonzero coefficient has at most $`2k`$ choices and the other $`S-1`$ padded pairs at most $`(3k^2)^{S-1}`$, so $`\binom{k}{r}(2k(3k^2)^{S-1})^r\le(3k^2)^{Sr}`$ for large $`k`$. Condition on nonpivot speeds for each fixed independent system. In particular polynomial height $`H\ge k^{2S+1}`$ suffices
for failure probability $`k^{-\Omega_\xi(k)}`$. Neither the exact unrestricted degree nor the general conjecture follows.
