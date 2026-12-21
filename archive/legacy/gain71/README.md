# An asymptotic gain of 7.1 percent from auxiliary fractions

**AI-assisted computational preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For $`x\in\mathbb R`$ write $`\|x\|`$ for the distance to the nearest integer. Give the circle $`\mathbb R/\mathbb Z`$ uniform probability measure.

**Theorem.** There are constants $`\delta_0>0`$ and $`n_0`$ such that for every $`n\ge n_0`$ and every set $`V`$ of $`n`$ distinct positive integers,

```math
\Pr_t\left(\|vt\|>\frac{1.071}{2n}\quad\text{for every }v\in V\right)
\ \ge\ \delta_0.
```

This gives a gain of $`7.1`$ percent relative to $`1/(2n)`$ in the common-start Lonely Runner problem. The conjectured radius $`1/(n+1)`$ remains open. Neither $`\delta_0`$ nor $`n_0`$ is evaluated. All terminating decimals below are exact. The proof includes finite calculations and has not been formally verified.

Earlier arguments pair points inside and outside the intervals around the rational times $`i/v`$. Here we replace part of that test by sampling reduced fractions with new denominators. A congruence keeps the relevant arithmetic of the old denominator, while varying it leaves fewer ways for two centers to coincide. The resulting estimates are strongest for pairs with large reduced speeds. A relative entropy estimate across all scales bounds the number of pairs with enough common divisibility to escape this improvement.

We use [the 5.5 percent argument](../../../gain55-preprint/gain55.md) for the basic charges and translation estimates and [the weighted translations in the 7 percent argument](../gain70/shifts/README.md) for four small-prime bounds. The new verification is split between [pair profiles](profiles.md) and [the arithmetic loss](entropy.md).

## 1. Setting up a contradiction

Put

```math
\eta=.071,\quad\mu=1+\eta,\quad N=n/\mu,\quad d=1/(2N).
```

Write $`X(t)`$ for the number of speeds $`v`$ with $`\|v t\|\le d`$. Failure of the theorem gives a sequence with $`n\to\infty`$ and $`\Pr(X=0)\to0`$.

We may assume all speeds are bounded by $`N W`$, $`W=(\log N)^{1/10}`$. Indeed, let $`M=\lfloor 2N\rfloor`$. Eventually $`n\le.5759M`$ and we have almost coverage at radius $`1/M`$. Use [Theorem 1 of the height reduction](../light-grid/README.md) with divergent factor $`(\log M)^{1/10}/4`$. Divide the retained speeds by their gcd, preserving missed probability. The speeds are now at most $`NW`$ and returning to radius $`d`$ increases the missed probability by at most $`2n(1/M-d)=o(1)`$. Restore size $`n`$ by adding arbitrary distinct speeds within the height bound. This preserves almost coverage.

Use §§2–4 of the 5.5 percent proof with $`b=.086`$ and $`c=1-2b=.828`$. In particular $`b-2b^2>.071`$. Pass to a subsequence with $`\int(X-2)_+\to J\in[0,\eta]`$. Use $`G=\prod_p p^{e_p}`$ where $`e_p`$ is the largest exponent such that at most $`bN`$ speeds are nonmultiples of $`p^{e_p}`$. The regular speeds are $`Gu`$ for $`u\in R`$. The exceptional speeds have the form $`Gk/D`$ in lowest terms relative to $`G`$, so $`D\mid G`$ and $`(k,D)=1`$. After further extraction write $`z`$ for the limiting exceptional mass, dividing all cardinalities by $`N`$, and $`r=\mu-z`$ for the limiting regular mass. Applying the proofs of (1) and (11) of that paper with the stated constants gives

```math
C_R\le 2\eta-J-cz+o(1),\qquad C^\to=\eta+o(1).
```

Here $`C_R`$ sums over regular hits that have a competing hit. The quantity $`C^\to`$ sums over all hits with a competing hit at a later right endpoint, breaking ties by speed as there. Thus $`z\le.172`$, $`r>.898`$ and by distinctness $`G\le 2W`$ eventually. Fix all divisibility estimates of [the arithmetic argument](entropy.md) using the full list at this point. Now remove all speeds $`v<N^{.95}`$ without changing $`G`$. This costs $`o(1)`$ of the mass and coverage and can only reduce either charge.

## 2. Profiles at a primary interval

Use $`v`$ for the primary speed, $`w`$ for the partner, and put

```math
x=v/(N g),\qquad y=w/(N g),\qquad g=(v,w).
```

The primary speed comes first in these coordinates. In units of $`1/(2\operatorname{lcm}(v,w))`$ the radii of the primary and partner intervals are $`y`$ and $`x`$ respectively. At an interval with center $`i/v`$ define its row $`h`$. For an exceptional primary take $`h=4`$. For a regular primary $`v=Gu`$ use row zero when $`u`$ is odd, two when $`u`$ is even, then add one if $`(i,u)=1`$.

The table [fixed.txt](fixed.txt) specifies two nonnegative densities for each row, on $`1\le a\le3`$, with cumulative integrals $`F_{h,j}(a)`$ for $`j=1,2`$. Extend cumulative functions by constants. For each odd row there are also densities on $`1\le a\le2`$, one per scale $`\lambda`$, with cumulative functions $`I_{h,\lambda}(a)`$. Take them zero on other rows. In the file the first line gives the number of equal bins and of scales, the second gives $`40\lambda`$, and subsequent masses are in ten-millionths. Line three gives caps

```math
\beta=.6510711,\qquad\gamma=.3489289,\qquad (b_1,b_2)=(\beta,\gamma).
```

The fourth line lists cost bounds. The rest of the file gives, for each row in order, the masses in the bins of $`F_{h,1}`$ then $`F_{h,2}`$ then, for odd rows, the $`I_{h,\lambda}`$ in order. Each $`F_{h,j}`$ has total at most $`b_j`$. The combined total on each row is one except row four with total $`\gamma`$ in its second profile alone.

For each $`F`$ profile use an inside parameter $`0<t<F_{h,j}(3)/b_j`$ with weight $`b_j\,dt`$. Relative to the center, using units $`d/v`$, the inside displacement is $`1-jt`$ and the outside displacement is $`a=F_{h,j}^{-1}(b_j t)`$. Use both signs by reflection with equal weights when $`j=1`$. The interval itself carries weight $`1/(Nv)`$. At an inside point pay for a competing hit when $`j=1`$, or for a competing hit with later right endpoint when $`j=2`$, as in (4) of the 5.5 percent proof, at cost at most $`\beta C_R+\gamma C^\to`$. Indeed the parameter traverses at most the full interval with density $`b_j`$ after including the factor $`1/(Nv)`$ and the specified sign weights. The error for a missed outside point at an unpaid parameter is $`o(1)`$ by the proof of (4a) applied separately to each $`j`$, since only the slowest interval at a repeated center can have unpaid mass, and all slopes are bounded.

After reflection if needed, take a partner interval covering the outside point at an unpaid parameter. Its right endpoint is past the primary right endpoint and it misses the inside point. With centers $`i/v`$ and $`i'/w`$, their displacement is $`2m`$ in the pair units, $`m=i'(v/g)-i(w/g)`$. Thus

```math
2m>(1-jt)y+x,\qquad |2m-ay|\le x.
```

These imply $`m>0`$ on adding the two lower bounds. For fixed $`m`$ there are exactly $`g`$ representations with $`0\le i<v`$ and $`i'\in\mathbb Z`$ by the reduced coprimality. Their combined cost in units $`1/N^2`$ for a fixed $`m\ge1`$ and row $`h`$ is the following, before multiplying by the fraction of the $`g`$ representations in that row. Write $`L=2m-x-y`$.

```math
A_h(x,y;m)=\frac1x\sum_{j=1}^2\left[
  F_{h,j}((2m+x)/y)-F_{h,j}((2m-x)/y)
  +\frac{b_j}{j}\min(0,L/y)\right]_+. \tag{1}
```

Indeed the inside condition gives $`t>-L/(jy)`$ and the outside condition is $`(2m-x)/y\le a\le(2m+x)/y`$. At $`L\le0`$ the lower cumulative term vanishes. Reflection preserves the row fractions.

For $`v=Gu`$ and $`w=Gk/D`$ (including $`D=1`$) write $`g_0=(u,k)`$, so $`g=(G/D)g_0`$. The primitive fraction of representations, those with $`(i,u)=1`$, is

```math
\chi_m=\mathbf1_{(m,u/g_0)=1}
\prod_{p\mid g_0,\ p\nmid u/g_0}(1-1/p). \tag{2}
```

In fact $`m\equiv -i(k/g_0)\bmod D u/g_0`$. This tests unit status at each prime of $`u/g_0`$. Remaining primes of $`u`$ divide $`k`$, hence are coprime to $`D`$. They give independent unit probabilities over the $`g`$ representations.

## 3. Auxiliary fractions

For each regular speed $`Gu`$ the primitive centers have fraction $`\psi(u)`$. The two interval tests leave mass $`\psi(u)\sum_\lambda I_{h,\lambda}(2)/N`$, where $`\psi(u)=\varphi(u)/u`$ and $`h`$ is its odd row. To test this mass we draw, for each scale, $`u'`$ uniformly from

```math
|u'-\lambda u|\le N^{.7},\qquad u'\equiv u\bmod M,\qquad
M=\operatorname{lcm}(1,\ldots,\lceil(\log N)^{2/3}\rceil).
```

Here $`M=N^{o(1)}`$ by the factorial bound. All windows have positive lower endpoint since $`u\ge N^{.95}/(2W)`$. Use every primitive center with test and measure

```math
t=\frac{i'+ad}{G u'},\quad i'\bmod Gu',\ (i',u')=1,
  \qquad \frac{dI_{h,\lambda}(a)}{NGu'}. \tag{3}
```

Averaged over $`u'`$ this replaces $`\psi(u)`$ by $`\mathbb E\psi(u')`$ in that mass.

For fixed $`u'`$ and $`\lambda`$ the sum of the sampling probabilities over all $`u\in R`$ is at most $`1/\lambda+o(1)`$ uniformly. Indeed the numerator count is bounded by $`2N^{.7}/(\lambda M)+1`$ and the denominator is $`2N^{.7}/M+O(1)`$. Hence replacing $`\psi`$ costs $`o(1)`$ in total, since the part from primes in $`M`$ agrees, and

```math
\frac1N\sum_{h'\le4NW}\sum_{p\mid h',\,p\nmid M}1/p
  \le4W\sum_{k>(\log N)^{2/3}} k^{-2}=o(1).
```

The time density of (3) summed with the sampling probabilities has bounded second moment. Indeed the weights per auxiliary denominator are bounded with sum $`O(N)`$. Centers at different $`u'`$ are distinct because multiplication by $`G`$ gives reduced fractions with those denominators. Thus the distinct-center estimate from the proof of (4a) bounds the double integral for a pair by $`O(1/N^2)`$, and each diagonal by $`O(1/N)`$. Each arc in (3) has phase radius at most $`2d`$ and bounded density per time after including $`1/(NGu')`$. Cauchy–Schwarz now gives sampled missed mass $`o(1)`$.

Consider the cost of a nonzero center difference $`m`$ in absolute value against $`Gk/D`$. For the odd row use

```math
Q_h(x,y;m)=\frac1x\sum_\lambda
  \frac{I_{h,\lambda}((2m+\lambda x)/y)
  - I_{h,\lambda}((2m-\lambda x)/y)
  + I_{h,\lambda}((\lambda x-2m)/y)}{\lambda}. \tag{4}
```

In units of $`1/N^2`$, the cost is $`\chi_m Q_h(x,y;m)`$ up to an overall $`o(1)`$ after summation with the normalization. Indeed before the replacement $`u'\mapsto\lambda u`$ the two signs require
$`|ay\pm 2m|\le Du'/(N g_0)`$ when $`(u',k)=g_0`$. The first two terms in the numerator concern one sign, the last the other. The denominator $`\lambda x`$ comes from the number of center representations times their weight.

For the error estimate take $`D_N=\lceil(\log N)^{2/3}\rceil`$. Discard the pairs for which either $`(u,k)`$ or $`(u',k)`$ exceeds $`\sqrt{D_N}`$. Their weighted count divided by $`N^2`$ is $`O(W^3/\sqrt{D_N})=o(1)`$ by counting multiples up to $`4NW`$, summing $`O(W^2/j^2)`$ over $`j>\sqrt{D_N}`$, and allowing at most $`G\le 2W`$ representations at any $`k`$. The bound on sampling probabilities handles the $`u'`$ count. Each sum of nonzero displacement costs is bounded uniformly, since each term is $`O(1/\max(x,y))`$ by total mass and bounded density and there are $`O(\max(x,y))`$ terms. This works also on the sampled coordinates before replacement.

On all remaining pairs the gcds agree by congruence and the next prime power after each exact prime power in $`g_0`$ occurs in $`M`$. Thus every factor of (2) agrees, since $`m=O(W)`$ for contributing terms. Both coordinates are at least $`N^{-.05-o(1)}`$, and $`Du'/(Ng_0)-\lambda x=O(WN^{-.3})`$. Bounded slopes in (4) give a uniform error $`o(1)`$ even after summing over the $`O(W)`$ indices.

Finally take coincident centers. Primitivity forces $`u'\mid k`$. Put $`k=j u'`$ so $`(D,j u')=1`$. Coincidence requires $`D\mid i'`$, and $`aj\le D`$, so $`j<D`$ up to a null endpoint. It can occur only with an exceptional partner. At fixed $`u'`$ the fraction of centers is $`\psi(u')/D`$. Since the original parity is preserved, the table and the weight bound above give a charge for each exceptional partner of at most

```math
\frac{1}{ND}\sum_{j\mid k,\,j<D}\psi(k/j)
  \left(\max_{h\in\{1,3\}}\sum_\lambda I_{h,\lambda}(2)/\lambda +o(1)\right)
  \le \frac{.12484+o(1)}N. \tag{5}
```

Indeed the maximum is below $`.24968`$ by direct addition. Write $`e=\nu_2(k)`$. At integers $`j<D`$ the totient factor costs at most $`1/2`$ for $`\nu_2(j)<e`$, at most one for equality, and zero when $`\nu_2(j)>e`$ with the divisibility restriction. This gives a sum at most $`D/2`$ since $`\lfloor(D-1)/2^e\rfloor-2\lfloor(D-1)/2^{e+1}\rfloor\le1`$.

## 4. Pair comparison

For each orientation sum over $`m\ge1`$ the expression

```math
(1-\chi_m)A_{h-1}+\chi_m(A_h+Q_h)
```

with odd row $`h`$ of the regular primary, or simply $`A_4`$ for an exceptional primary. Call the average of the two oriented costs $`K`$. Combining the tests gives

```math
r+\gamma z
  \le\beta(2\eta-J-cz)+\gamma\eta+.12484z+
  N^{-2}\sum_{v,w} K +o(1). \tag{6}
```

The sum is ordered and the comparison holds along the chosen subsequence. All these costs vanish on equal speeds. The regular pair bound uses $`g_0=(u,u')`$ for the pair $`Gu,Gu'`$, now without sampling. Let $`\omega(g_0)=1-\prod_{p\mid g_0,\,p>2}(1-1/p)`$. The [profile checks](profiles.md) give

```math
\begin{array}{ll}
  K\le.3493 &\text{two exceptional},\\
  K\le.6981 &\text{one exceptional},\\
  K\le.8100+.0903\mathbf1_{2\mid g_0}+.1908\,\omega(g_0)
  &\text{two regular},\\
  K\le.7785 &\text{two regular with } \max(x,y)\ge10^{10}.
\end{array} \tag{7}
```

The third estimate follows by linear interpolation from the checks with the odd-prime product in (2) restored to one, and with arbitrary values in $`[0,1]`$. Its two actual values on the two sides are both at least $`1-\omega(g_0)`$ so take a common convex combination. At each original point where the fourth bound applies we may replace the term $`\omega(g_0)`$ in the third by $`-.165`$ since $`.8100-.1908\cdot.165>.7785`$.

Make the same replacement for $`g_0>D_N`$ even if both coordinates are below $`10^{10}`$. Indeed in this case they are at most $`W/D_N=o(1)`$ and no displacement contributes.

Write $`E`$ for the sum divided by $`N^2`$ of these modified terms over regular pairs. In [the arithmetic argument](entropy.md) we prove the limiting upper bound $`E\le E_*(J,r)+o(1)`$ and also $`N^{-1}\#\{u\in R:2\mid u\}\le.299+o(1)`$. Inserting the estimates into (6) forces

```math
1\le .8100r^2+.0903(.299)^2+.1908E_*(J,r)+2(.6981)rz+.3493z^2
  +z(.12484+\beta)+\beta(\eta-J-cz).
```

The [final check](check_bounds.py) bounds the right side strictly below $`.998936`$. This contradiction proves the theorem.

## 5. Reproduction

Use Python 3.10 or later with assertions enabled and GNU C++17 with 128-bit integers. Run the following commands from this directory in a checkout that includes [the 7 percent proof](../gain70/README.md).

```sh
./verify.sh >fresh.out
cmp fresh.out replay.out
```

The [launcher](verify.sh) builds in a temporary directory. The [expected output](replay.out) covers the four small-prime substitutions, the 71 scalar intervals, both unbounded-range estimates on a 640-step mesh and the compact checks including 490368 vertex evaluations. Each checker stops on a failed assertion.
