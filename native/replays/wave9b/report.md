# Wave 9B • Multiplicative averaging and the maximum endpoint

**Main result (Case 2, all fixed heights).** Let $`C\ge1`$ be fixed, $`N\to\infty`$, $`V_N\subset[1,CN]\cap\mathbb Z`$, $`|V_N|\le N+o(N)`$, and suppose

```math
|\{t\in\mathbb R/\mathbb Z:\min_{v\in V_N}\|vt\|>1/N\}|=o(1).
```

Here and below times have probability Lebesgue measure. Pass to a subsequence on which $`N^{-1}\sum_{v\in V_N}\delta_{(v/N,v)}`$ converges weakly to $`f(x,r)\,dx\,dr`$, where $`G=\widehat{\mathbb Z}`$ has probability Haar measure. Such subsequences exist by compactness and the full integer sequence gives the domination $`0\le f\le1`$ by ordinary interval and residue counts. Extend by zero and put $`F(x,r)=f(x,r)+f(-x,-r)`$. Define

```math
T=\{s\in G^\times:\ \sum_{j\in\mathbb Z}F(x+2j,r+js)=1\ \text{a.e. in }(x,r)\}.
```

If $`T\ne\varnothing`$, there is an integer $`1\le M\le C`$ such that $`|V_N\triangle M[1,N]|=o(N)`$ on this subsequence.

This is a research proof for independent audit. It uses the shifted tests available for actual almost-covers, not a claim that arbitrary measurable solutions of just the unshifted inequalities are binary. The conductor is never computed or searched. The new steps are a multiplicative average that pays for **all** parallel blockers at once (§2), the doubling rule for cuts (§5), and two closure maps for the extreme endpoints (§6). The Fourier passage in §3 adapts Wave 8A §7 (`/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-f73908f2/report.md`) and Wave 7A-1 §6 (`/home/ddbb/.t3/scratch/2026-12-20-act-as-the-review-sub-a89d00f2/audit_report.md`). The starting references were the [frontier index](https://raw.githubusercontent.com/manthedan/lonely-runner/research-index/FRONTIER_INDEX.md) and those reports.

## 1. Testing rules

For fixed $`a,B,\gamma>0`$, only $`o(N^2)`$ distinct reduced fractions of denominator at most $`aN`$ admit a shift by at most $`B/N^2`$ attaining clearance at least $`(1+\gamma)/N`$. Intervals of radius $`\gamma/(2CN^2)`$ around the shifted points have bounded overlap by spacing and are good. The alternative hypothesis of $`o(N^2)`$ good reduced fractions through $`2\lfloor CN\rfloor`$ implies the measure hypothesis. Indeed each complementary gap between bad arcs with endpoints $`(a+1/N)/v,(b-1/N)/w`$ has $`(a+b)/(v+w)`$ strictly inside by cross multiplication. Thus there are $`o(N^2)`$ gaps. By pigeonholing $`0,t,\ldots,Nt`$ every time is within $`1/(qN)`$ of a reduced fraction with $`q\le N`$. Denominators below $`\eta N`$ cost $`O(\eta)`$ total length. Otherwise good points are within $`1/(\eta N^2)`$ of a gap endpoint or counted fraction. Send $`\eta`$ to zero. The empty case is excluded by the elementary coprime count below.

Write $`q/N=y`$, $`h/N=x`$, and choose $`a h\equiv1\pmod q`$ for $`(q,h)=1`$. At time $`a/q+t/(Nq)`$ the candidate signed speeds have

```math
v=kh+mq,\quad X=v/N=kx+my,\quad |k+tX|\le y.
```

Indeed $`k`$ is the small representative of $`av`$ mod $`q`$. With bounded parameters on compact sets away from $`y=0`$, allowing a small fixed extra margin still leaves boundedly many $`(k,m)`$. The same reduced fraction arises from boundedly many pairs in a bounded box. In any fixed open rectangle of $`(x,y)`$ with $`y>0`$ and fixed classes of $`h,q`$ mod $`L`$ having no common prime factor with $`L`$, there are $`\gg N^2`$ coprime pairs. Sieve through a fixed prime cutoff by CRT and then bound the tail by $`O(N^2/P+N\log N)`$ for primes above $`P`$, using the positive product $`\prod_{p}(1-p^{-2})`$. Consequently any open region with a uniform margin of failure of the candidate test, up to $`o(N)`$ speed edits, is impossible. Each edit costs $`O(N)`$ pairs for each nonzero coefficient pair.

Call $`q`$ free if no positive multiple is selected. For $`1<y<2`$ on compact subwindows, all but $`o(N^2)`$ coprime pairs with free $`q`$ have some signed speed $`h+jq`$ by the unshifted test. We also need the following low-height fact. Fix $`H=\lfloor C\rfloor+1`$. For sufficiently small positive $`x`$,

```math
\sum_{j=1}^H f(jx,jr)\ge1\qquad\text{a.e.} \tag{1}
```

Take a fixed window $`H<y<H+1`$ and $`x`$ small enough that $`y-Hx>C`$. Only the positive multiples $`jh`$ through $`H`$ can hit up to sign. On compact inner x-windows all but $`o(N)`$ h have such a multiple. Indeed for $`h/\varphi(h)\le D`$ there are $`\gg_D N`$ coprime q by inclusion-exclusion with error $`O(2^{\omega(h)})=O(\sqrt h)`$ by the divisor bound. The remainder costs $`O(N/D)`$ by expanding $`h/\varphi(h)=\prod_{p\mid h}(1+1/(p-1))`$ and summing with mean bounded by $`\prod_p(1+1/(p(p-1)))`$. Send D to infinity. Weak convergence gives (1) by testing intervals and cylinders, since multiplication by j dilates real length by j and divides cylinder mass by j.

## 2. The multiplicative blocker average

Fix $`s\in T`$. Let $`\mathcal B`$ consist of all products of primes $`\le H`$ with exponents from 0 to $`D-1`$. Choose finite D so large that

```math
\sum_{k=1}^H |k\mathcal B\triangle\mathcal B|/|\mathcal B| <1/(4H).
```

This follows by counting boundary layers in an exponent box. Write $`J=\max\mathcal B`$ and use $`\mathbb E_n`$ for its uniform average. Define the blocker sum

```math
U_n(x,r)=\sum_{k=1}^H F(2k-knx,ks-knr).
```

For a.e. sufficiently small positive x and a.e. r,

```math
\mathbb E_n(1-U_n)\ge 1/(2H). \tag{2}
```

Indeed (1) at $`(nx,nr)`$ yields $`\mathbb E_n F(nx,nr)\ge(1-1/(4H))/H`$ by replacing $`jn`$ by n under the average. In $`U_n`$ replace $`kn`$ by n separately for each k at total error $`<1/(4H)`$. At the common offset $`(-nx,-nr)`$ the tiling identity bounds the sum of these new terms by $`1-F(nx,nr)`$. This proves (2), including $`H=2`$. Pullbacks of null sets here are null by finite index and ordinary scaling.

**Free directions.** If $`r_0\in G`$ and all $`s-nr_0`$ for $`n\in\mathcal B`$ are units, then at least one belongs to T. Moreover for $`r_0=0`$ the proportion of free q in class $`s\bmod Q`$, $`2-\epsilon<q/N<2`$, has liminf at least $`\rho=1/(2HJ)`$ for every $`Q=P!`$ and all sufficiently small $`\epsilon>0`$.

To prove this, average (2) on $`(0,\epsilon/J)\times(r_0+QG)`$. Some n has mean deficit at least $`1/(2H)`$. Under $`(x,r)\mapsto(2-nx,s-nr)`$ this is uniform on an interval of length $`n\epsilon/J`$ and a class mod $`nQ`$. The empirical mean of $`1-\sum_{k\le H}\mathbf1_{V_N}(kq)`$ there tends to this deficit by the cylinder calculation in §1. It is bounded above by the free indicator, since no higher multiple is possible. Enlarging to the full $`\epsilon`$ window and class mod Q costs exactly a factor J in relative density. This proves the assertion for $`r_0=0`$.

In general send $`P\to\infty`$, $`\epsilon\to0`$ along a subsequence with n fixed. At each fixed stage, the mean of $`1-\varphi(q)/q`$ on the enlarged class is $`\le 1/P+o(1)`$ by summing $`1/p`$ over divisors $`p>P`$ with frequency $`\le 1/p+O_{Q,\epsilon}(1/N)`$. Trim a terminal strip of relative width $`\rho/4`$ at 2. The free q remaining have $`o(N^2)`$ primitive misses in total by §1. Diagonal selection now gives individual q with $`q/N\to2`$, $`q\to s-nr_0`$ in G, and $`o(N)`$ missing signed residues including nonunits. For each such q sum the signed representatives at $`0<h<q`$ against nonnegative continuous tests of $`(h/N,h)`$ supported inside $`(0,2)\times G`$. Translating each of the finitely many sheets and passing to the limit gives the periodization at $`s-nr_0`$ at least 1. Its integral is $`2\int f\le2`$ so equality holds, extending by reindexing. This proves the free-direction claim.

**Finite dependence without a conductor search.** Fix a finite consecutive index range $`[-K,K]`$ covering all possible sheets on $`0<x<2`$ and for spacings sufficiently near 2, for instance $`K=\lceil C\rceil+4`$. For a character of order q with nonzero coefficient function in F, Fourier transformation in r of the tiling at each unit of T gives a Laurent polynomial in the character value of that unit, with coefficients the sheet Fourier functions and exponents in $`[-K,K]`$. For nontrivial characters it vanishes. Thus T occupies at most $`2K`$ residues mod q, since otherwise the Vandermonde matrix forces every coefficient to vanish a.e. For $`l=p^a\mid q`$, vary $`r_0`$ only at p. At least $`(p-|\mathcal B|)p^{a-1}`$ residues are allowed and in any event at least $`p^{a-1}`$ by using multiples of p. Each must solve $`s-nr_0\in T\bmod l`$ for some n. Hence

```math
\max(1,p-|\mathcal B|)p^{a-1}\le 2K\sum_{n\in\mathcal B}\gcd(n,l)\le 2K\sum_{n\in\mathcal B} n.
```

Only finitely many prime powers can occur. By Fourier completeness F factors through a finite quotient mod L. We never need its size. Reindex this quotient by the unit s so its step is 1.

## 3. From free denominators to ordered intervals

Here are the details of the Fourier step to make explicit the uniformity in the number of blockers. Fix $`Q=P!`$ divisible by L and a small fixed $`\epsilon`$. Let $`q_0`$ be the largest integer $`\le2N`$ congruent to s mod Q. Write the free q in the §2 window and class as $`q_0+tQ`$, $`t\in B`$, with B contained in a consecutive interval ending at 0 of length $`T_N=\epsilon N/Q+O(1)`$ and $`|B|\ge\rho T_N/2`$ eventually. For a fixed representative $`0\le c<Q`$ in original coordinates, put $`n=\lfloor2N/Q\rfloor`$, $`h=c+iQ`$, $`0\le i<n`$, $`X=\mathbf1_{\pm V_N}`$ and

```math
Z_t(i)=\sum_{j=-K}^K X(c+iQ+jq_0+jtQ).
```

The proportion of zeros over $`(t,i)\in B\times[0,n)`$ is $`O_C(\epsilon+1/P)+o(1)`$. The portion outside $`0<h<q`$ costs $`O(\epsilon+1/n)`$, primitive misses follow by trimming at 2 then letting the trim vanish, and common primes cost at most
$`\sum_{P<p\le 3N}(\epsilon N/(Qp)+O(1))(2N/(Qp)+O(1))`$
before division by $`n|B|`$. The mean over i at zero tends to 1 by tiling and weak convergence. Translating index ranges changes this by $`O_C(\epsilon+1/n)`$. Thus the mean squared deviation from 1 over B and i is $`O_C(\epsilon+1/P)+o(1)`$ by boundedness and $`|Z-1|=Z-1+2\mathbf1_{Z=0}`$.

Let $`u_j(v)=F(2v+2j,c+js)`$ on $`(0,1)`$ using original residues, $`U_j(i)`$ its cell average on $`[i/n,(i+1)/n)`$, and $`a_j(i)=X(c+iQ+jq_0)-U_j(i)`$. On each fixed progression of i these errors tend weakly to zero against continuous functions of $`i/n`$ with normalization $`1/n`$, by weak convergence on the finer progression and finite dependence of F, and continuous approximation of $`u_j`$ in $`L^1`$. Make indices cyclic at wrap cost $`O_C(\epsilon+1/n)`$. Since $`\sum U_j=1`$, Jensen and periodic $`L^2`$ translation continuity give

```math
\mathbb E_{t\in B,i\bmod n}\left|\sum_j a_j(i+jt)\right|^2
  \le O_C(\epsilon+1/P+\omega(\epsilon))+o(1),
```

where $`\omega\to0`$ bounds squared translation moduli at shifts $`O_C(\epsilon)`$ for the finite family of sheets.

At frequency $`\theta=k/n`$ normalize the vector of Fourier coefficients to norm one if nonzero. The resulting Laurent polynomial has modulus at least some $`\gamma>0`$ off $`2K`$ arcs each of length $`\lambda`$ in turns, uniformly on the coefficient sphere. Cover the roots of each polynomial, take a positive minimum outside the arcs, then a finite subcover in coefficient space. Choose $`\lambda`$ small and $`D_0`$ large so $`4K(\lambda+3/D_0)<\rho/4`$. Outside the $`1/T_N`$ neighborhoods of rationals of denominator $`\le D_0`$, Dirichlet approximation gives reduced $`a/d`$ with $`D_0<d\le T_N`$, $`|\theta-a/d|\le1/(dT_N)`$. Each arc contains at most $`(T_N/d+1)(d\lambda+3)`$ points $`t\theta`$ counted with multiplicity by comparison with $`ta/d`$. Thus at least half B gives modulus $`\ge\gamma`$. The exceptional neighborhoods contain $`O_{C,\epsilon}(1)`$ frequencies, at which each normalized-by-n Fourier coefficient of $`a_j`$ tends uniformly to zero by separating progressions mod d and using a finite net for $`e^{2\pi i\xi v}`$ with $`|\xi|\le n/T_N`$. Parseval bounds the limiting sum of mean squares of $`a_j`$ by $`O_C(\epsilon+1/P+\omega(\epsilon))/\gamma^2`$. That sum tends to $`\sum_j\int u_j(1-u_j)`$ by $`X^2=X`$, cell-average convergence and continuous approximation in the cross term. Holding c fixed mod L and sending P to infinity and $`\epsilon`$ to zero proves binarity for every sheet.

For every sufficiently small $`\epsilon`$ the set of y in $`(2-\epsilon,2)`$ with $`\sum_{k\le H} f(ky,ks)<1`$ has positive measure (use the deficit argument of §2 with $`r_0=0`$ and $`L\mid Q`$). At almost every such y,

```math
\sum_j F(x+jy,c+js)\ge1\quad\text{for a.e. x and all c mod L}. \tag{3}
```

Indeed for the signed binary finite-quotient profile the empirical membership indicators on any fixed bounded box can be approximated in normalized counting error by finite unions of intervals in each class with arbitrarily small limiting error. This follows by approximating the measurable sets in measure and using weak convergence on the approximants to compute symmetric differences. For the forms $`kq`$ and $`h+jq`$ each error costs $`O_C(N)`$ pairs per edit on bounded boxes. On compact windows of $`1<y<2`$, $`0<x<y`$, the limiting number divided by $`N^2`$ of primitive failing pairs in the indicated classes for interval approximants is a positive constant times the area of failure, by the CRT sieve in §1 on polygons (s is a unit). The approximant failure areas converge to the measurable failure area by the bounded pushforwards of the finitely many nonzero forms on boxes. This proves (3) by §1, Fubini and reindexing.

In reindexed coordinates the unique active index at spacing 2 is $`J_c(x)`$, with $`F(x+2J_c(x),c+J_c(x))=1`$. Subtract the tiling identity from (3) at $`y=2-t`$, integrate against smooth compactly supported $`\psi\ge0`$, translate variables, divide by t and send $`t\downarrow0`$ along these spacings. This gives $`\int J_c\psi'\ge0`$, so $`J_c`$ is a.e. nonincreasing (convolve with a nonnegative smooth approximate identity). Only finitely many indices occur on compact windows. In particular its zero level in each fiber is an interval up to null sets. Write these signed intervals $`I_i=(A_i,B_i)`$ for active i, empty otherwise, periodically indexed on $`\mathbb Z`$. They satisfy $`I_{-i}=-I_i`$. In the coordinate $`W=2i-X`$ the intervals

```math
D_i=(2i-B_i,2i-A_i)
```

partition the line in increasing order of active i, up to endpoints, by taking $`c=0,x=-W`$. Call a common endpoint a **cut**. The actual sets now differ from the interval model by $`o(N)`$ edits. Class 0 is active with $`B_0\ge1`$ by the unshifted test just below $`y=1`$ with q of class 0 and h of class 1, since only multiples can hit and $`I_0`$ is symmetric. In particular all positive indices have $`D_i`$ strictly to the right of 0 when active.

## 4. The geometric test

We use the following necessary condition for these intervals. For any real $`y>0,x,t`$ and residues $`b,c`$ with $`\gcd(b,c,L)=1`$, there is a nonzero pair of integers $`(k,m)`$ such that

```math
X=kx+my\in\overline I_{kc+mb},\qquad |k+tX|\le y. \tag{4}
```

Empty fibers have empty closure. Failure persists on an open neighborhood with a positive margin, since the bounds on k and m are locally uniform. Apply §1 with the actual classes multiplied by s and use the $`o(N)`$ edits. Thus we may test even limiting parameter triples, without assuming pointwise weak convergence. By reflection either sign of a candidate is equivalent.

## 5. Doubling cuts

**Lemma.** If d is a cut between active indices $`i<j`$, then d is an integer and $`2d\in\overline D_d`$. If $`2i<d`$ then $`B_d>0`$.

Take $`b=1,c=0`$, $`y=2+\delta`$, $`x=-d-\delta w`$, $`i<w<j`$, $`\delta>0`$ small. Write m for the index, so $`W=kd+\delta(kw-m)`$. Take $`t=\lambda\delta`$ for any fixed real $`\lambda`$. We can restrict to $`0\le k\le2`$ for sufficiently small $`\delta`$. At $`k=0`$ only index 0 can be near the interior point 0 in W, excluded by nonzeroness. At $`k=1`$ both adjacent cells are missed by the strict choice of w. At $`k=2`$ the only possible indices have $`2d\in\overline D_m`$. If there are two, say $`u<v`$, only u can work for $`2w<u`$, only v for $`2w>v`$, and neither in between. Choose w generically avoiding equality. Thus at most one index can work, independently of $`\lambda`$. If $`2m-2d\ne0`$, choose $`\lambda`$ with $`\lambda(2m-2d)>1`$ to violate the vertical inequality. Necessarily $`m=d`$. For $`2i<d`$ choose w close to i with $`2w<d`$. Then $`W<2d`$ at index d, proving $`B_d>0`$. This proves the lemma. All endpoints are therefore integers.

## 6. Maximum endpoint descent

Let $`M=\max B_i\ge1`$, also $`-\min A_i`$ by reflection. Define the **maximum endpoint set** $`E=\{i:A_i=-M\}`$, a nonempty periodic set. The following two maps on E suffice:

```math
i\longmapsto -M-i,\qquad i\longmapsto -M-2i. \tag{5}
```

**First map.** Write $`j=-i`$, so $`B_j=M`$, and $`a=2j-M`$ is the cut just before j. By §5, $`2a\in\overline D_a`$. Test (4) at

```math
b=M-j,\quad c=1,\quad y=M-\epsilon,\quad x=2-3\epsilon,\quad t=0.
```

For $`1\le k<M`$ put $`m=-\ell`$. Only $`\ell=0,1,2`$ are possible by $`|X|\le M`$ for small $`\epsilon`$ (negative $`\ell`$ give $`X>M`$, and $`\ell\ge3`$ give $`X<-M`$). Index and W are

```math
r=k+\ell(j-M),\qquad W=\ell a+\epsilon(3k-\ell).
```

At $`\ell=0`$ W is near 0 with positive index, impossible. At $`\ell=1`$ W is strictly right of the cut before j with $`r<j`$. At $`\ell=2`$ W is strictly right of $`2a`$ with $`r<a`$. These are impossible by order. Thus only $`k=0`$ remains up to sign, forcing $`B_{M-j}=M`$ by letting $`\epsilon\downarrow0`$. Reflect to obtain the first map.

**Second map.** For $`i\in E`$ put $`d=2i+M`$, the cut just after i. Then $`B_d>0`$ and $`A_d\le0`$ by §5. We will prove $`B_d=M`$. Test

```math
b=-i,\quad c=1,\quad y=M+\epsilon,\quad x=2+\alpha,\quad t=\lambda\epsilon,
  \qquad 0<\alpha<1.
```

For fixed $`\alpha,\lambda`$ and all sufficiently small $`\epsilon>0`$, we need $`1\le k\le M`$ up to sign. Indeed $`k=0`$ has no nonzero horizontal lift. Again $`m=-\ell`$, and

```math
r=k+\ell i,\qquad W=\ell d-\alpha k+\ell\epsilon.
```

Negative $`\ell`$ or $`\ell\ge4`$ are outside the height. For $`\ell=0`$ W is negative with positive index. For $`\ell=1`$ W is left of d with index above i. Thus only rows $`\ell=2,3`$ remain.

At $`\alpha=\epsilon=0`$ row 2 has W equal to $`2d`$ in $`\overline D_d`$, strictly above its lower endpoint since $`B_d>0`$. For all sufficiently small fixed positive $`\alpha`$ and then sufficiently small $`\epsilon`$, no $`k<M`$ can hit this row because its index is below d. In row 3, $`k<M`$ is then outside the height by $`X<-M`$. At $`k=M`$ the two limiting X values as $`\epsilon\to0`$ are $`\alpha M`$ and $`-M+\alpha M`$. **Both rows must be available** whenever smaller k are excluded: choose $`\lambda`$ of either sign large enough to discard the other row via $`\lambda X>1`$, and pass to the limit in the closed intervals. In particular $`e=M+3i`$ has $`A_e=-M`$ by sending $`\alpha\downarrow0`$.

Let

```math
\tau=\min(B_d/M,(B_e+M)/M)>0.
```

If $`\tau<1`$, choose $`\tau<\alpha<1`$ so close that $`\alpha(M-1)<\tau M`$. For $`1\le k<M`$ the W values in rows 2 and 3 are strictly above the lower endpoints of $`D_d,D_e`$, respectively, since these endpoints are $`2d-B_d`$ and $`3d-(B_e+M)`$. Their indices are strictly smaller than d and e, respectively. Neither row can therefore hit at smaller k. At $`k=M`$ at least one limiting X now strictly exceeds its upper endpoint, contradicting the two-row necessity. Hence $`B_d=M`$, which proves the second map by reflection.

Composing (5) in both orders gives $`2i,2i+M\in E`$. Iteration yields $`2^a i+jM\in E`$ for $`0\le j<2^a`$. Taking $`2^a\ge L`$ gives an entire coset of $`g\mathbb Z`$ in E, $`g=\gcd(L,M)`$. By the first map its negative coset also lies in E, hence at every site of the original coset $`I_i=(-M,M)`$ by reflection. These cells in W have length $`2M`$ at spacing $`2g`$, so disjointness and $`g\le M`$ force $`g=M`$. They fill the line and class 0 is active. The original coset is therefore exactly $`M\mathbb Z`$. Undoing multiplication by the unit does not change it. This proves the main result.


## 7. Case 1 • a two-sided necessary condition at every height

**Theorem.** If $`T=\varnothing`$, there exist $`\eta,\epsilon>0`$ such that, apart from $`o(N)`$ exceptions, every integer q with

```math
|q/N-2|<\epsilon,\qquad 1-\varphi(q)/q<\eta
```

divides some speed. In particular for $`C<4`$ these q are themselves selected after decreasing $`\epsilon`$. Equivalently a positive limiting proportion (in units of N along subsubsequences) of free almost-unit denominators arbitrarily close to 2, even **from above**, forces a grid under the hypotheses of the main result. The upper-side proof uses a second application of multiplicative averaging.

The left side follows by contradiction. Failing the claim would give for arbitrarily small fixed parameters a positive limsup of the free count divided by N. Trim a still smaller fixed terminal interval at 2 to retain positive limsup. The primitive miss bound of §1 and diagonal extraction give free individual q tending to 2 in scale, with $`o(N)`$ missing signed residues and $`\varphi(q)/q\to1`$. By compactness a profinite subsequential limit is a unit, and the individual-q argument of §2 puts it in T. Fix left-side parameters $`\eta_0,\epsilon_0`$ with $`\epsilon_0<1/2`$, so any selected multiple there has multiplier at most H.

Suppose the upper-side assertion fails. Similarly choose along a diagonal free q with $`q/N\to2^+`$, $`\varphi(q)/q\to1`$ (in particular q odd) such that for

```math
z(h)=\#\{v\in\pm V_N:v\equiv h\pmod q\},\qquad e(h)=\mathbf1_{z(h)=0},
```

all but $`o(N)`$ residues have $`e(h)=0`$ or $`z(2h)\ge2`$. Indeed for fixed small $`a>0`$ use $`2<q/N<2+a`$, discarding nonunits and $`\|2h/q\|q<\sqrt a N`$. If $`z(h)=0`$ and $`z(2h)\le1`$, there is at most one candidate at signed residue 2. If present shift with $`|t|=3\sqrt a`$ and sign moving it outward, giving distance at least $`2+3a`$ in grid units. All absolute residues $`\ge3`$ stay at distance at least $`3-3C\sqrt a`$, and residue zero is absent. By §1 the number of such primitive failures summed over q is $`o(N^2)`$ for fixed small a. This justifies diagonal selection even when the limsup proportion depends on a.

The total $`\sum_h z(h)\le q+o(N)`$ and doubling permutation give

```math
z(u)=1-e(u)+e(u/2)+R(u),\qquad \sum_{u\bmod q}|R(u)|=o(N). \tag{6}
```

In fact the negative part is supported on the exceptions just proved and is bounded by one, while the signed sum is at most $`o(N)`$. This is a discrete difference along doubling.

Take the exponent box B of §2, enlarged in exponent length if necessary so $`B'=\bigcup_{j=1}^H jB`$ satisfies $`|B'|<1.1|B|`$ and $`|(B'/2)\triangle B'|<0.1|B|`$ as sets of rationals. This follows by enclosing the union in an exponent box with boundedly many extra layers in each coordinate. Fix $`0<\beta`$ so small that $`2\beta\max B'`$ is below $`\epsilon_0`$ and the low-height threshold of §1, and $`4\beta\max B'<1`$. Choose h uniformly among multiples of $`Q=P!`$ in $`(\beta N,2\beta N)`$ for a sufficiently large fixed P above all prime factors of B. For each $`n\in B`$, $`q-nh`$ lies in the left window eventually and avoids primes through P since $`\varphi(q)/q\to1`$. The mean of $`1-\varphi(q-nh)/(q-nh)`$ is at most $`1/P+o(1)`$ by the same progression count as §2. Hence the probability that $`q-nh`$ divides a speed is $`\ge0.9`$ eventually, taking P large relative to $`1/\eta_0`$ and using the $`o(N)`$ left exceptions. Also $`nh`$ has some multiple $`jnh`$ selected with $`1\le j\le H`$ with probability $`1-o(1)`$ by §1.

Each such low selection contributes a positive representative at $`u=jnh`$, and each selected $`j(q-nh)`$ contributes a negative representative there. All charges are distinct as pairs (residue, signed speed): the residue determines the integer $`jn`$ since $`jnh<q`$, and the negative representative then determines j as well. Thus

```math
\mathbb E_h\sum_{m\in B'}z(mh)\ge(1.9-o(1))|B|.
```

On the other hand (6) gives at most $`|B'|+|(B'/2)\triangle B'|+o(1)`$ since the e terms cancel on common rational indices (2 is invertible), and for fixed m the sampled residues $`mh`$ have bounded multiplicities and sample size $`\gg N`$. This contradiction proves the theorem.

This does not exclude two-sided saturation. For $`C\ge4`$ the assertion is about the union of parallel blockers, with no claim that the first multiple must be present.

## 8. Pairwise coprime • a forced common multiple and a whole tail of large speeds

Let $`V`$ consist of n distinct pairwise coprime positive integers and $`L(V)=\max_t\min_{v\in V}\|vt\|`$. In this section put $`K=n+1`$, or more generally take an integer $`K\ge3`$ and suppose $`L(V)<1/K`$.

**Theorem.** There is one even speed A divisible by

```math
D_* = \prod_{p\le K/2} p^{\lfloor\log_p K\rfloor}
```

and for every real $`1<R\le K-1`$,

```math
\#\{v\in V\setminus\{A\}:v>(K/2-1)A/R\}
\ \ge\ \frac K2(1-1/R)^2. \tag{7}
```

In particular a fixed positive fraction of the speeds must exceed a fixed positive multiple of $`K D_*`$ as K grows with $`n=K-1`$. This gives exact LRC on the subclass violating any one of these constraints. Even for $`K=n`$ the conclusion holds under the corresponding strict failure.

Indeed every integer $`2\le d\le K`$ must divide a speed by testing $`1/d`$. There is a unique even A. For each odd prime $`p\le K/2`$, the denominator $`2p`$ forces $`p\mid A`$, so the maximal power of p through K must also divide A by uniqueness. The 2-power assertion is immediate.

For (7) take $`t=1/2+X/A`$, where X is the difference of two independent uniforms on $`[0,R/K]`$. On $`|X|\ge1/K`$ the even speed is safe, and this event has probability $`(1-1/R)^2`$. Every other speed is odd and can obstruct only if $`(v/A)X`$ is within $`1/K`$ of a half-integer. This is impossible for the excluded smaller speeds. For each remaining speed the probability is at most $`2/K`$. In fact the periodization of a symmetric triangular density of any scale h is nonincreasing with distance from zero on the circle. It is the normalized autocorrelation of the periodization of an interval of length h, which is constant plus an arc indicator up to normalization. An arc of length $`s\le1`$ has self-overlap $`(s-u)_++(s+u-1)_+`$ at distance $`0\le u\le1/2`$, nonincreasing there. Thus the average density on the arc centered at the antipode is at most the full average. The union bound proves (7).

**Exact small tests.** For $`2\le n\le7`$ the minima over pairwise coprime subsets of $`[1,18]`$ are respectively $`1/3,1/4,1/5,2/11,1/6,1/6`$. In particular $`\{1,3,4,7\}`$ attains $`1/(n+1)`$, excluding the proposed stronger universal $`1/n`$. The lower envelope of the distance tents at a positive maximum has active slopes of opposite signs, possibly from one tent, so a maximizing time is $`a/(v+w)`$ allowing $`v=w`$. Reflection reduces to $`[0,1/2]`$. This proves completeness of the finite check.

## 9. Pairwise coprime • a family with vanishing clearance

**Theorem.** For each integer $`k\ge8`$ one can deterministically construct $`n=64k^2+1`$ pairwise coprime speeds with $`L(V)\le 3/k`$. Thus no fixed positive clearance holds in this class. The rate is $`O(n^{-1/2})`$, leaving a substantial gap to the requested scale $`1/n`$. Intermediate n can be obtained by adding fresh primes, which preserves pairwise coprimality and cannot increase clearance.

Use $`D=\operatorname{lcm}(1,\ldots,k)`$ and $`H=4kD`$. We first construct $`J\subset\{0,\ldots,H-1\}`$ of size at most $`64k^2`$ with the property

```math
\|D\alpha\|\ge2/k\quad\Longrightarrow\quad
\min_{j\in J}\|u+j\alpha\|\le3/k\quad\text{for all }u\in\mathbb R/\mathbb Z. \tag{8}
```

On the product grid of denominators $`8kH,8k`$ for $`(\alpha,u)`$ retain pairs with $`\|D\alpha\|\ge1/k`$. At any retained pair choose reduced $`a/q`$ with $`q\le H`$ and $`|\alpha-a/q|\le1/(qH)`$ by pigeonholing. Then $`q>k`$, since otherwise $`q\mid D`$ gives $`\|D\alpha\|\le D/(qH)<1/k`$. In every full block of q consecutive j, the points $`u+j\alpha`$ are within $`1/H`$ of a rotated q-grid by comparison starting at the first point in the block. At least $`\lfloor 2q/k\rfloor\ge q/k`$ are therefore within $`2/k`$ of zero. Full blocks occupy at least half of H. In particular at least $`1/(4k)`$ of all indices cover the pair.

For the grid size bound, $`D\le2^{4k}`$. Indeed with $`m=\lceil k/2\rceil`$ the ratio $`D/\operatorname{lcm}(1,\ldots,m)`$ divides $`\binom{k}{m}`$: each prime can gain at most one exponent and a power in $`(m,k]`$ contributes one to the factorial valuation difference. Induct using $`\binom{k}{m}\le2^k`$ and $`k+4m\le4k`$ for $`k\ge2`$. Hence $`64k^2H<2^{16k}`$ (use $`k\le2^k`$). Greedily take the least j maximizing newly covered pairs until none remain uncovered. Each step removes at least $`1/(4k)`$ of the remaining pairs, so $`64k^2`$ steps suffice since $`(1-1/(4k))^{4k}<1/2`$. Rounding both coordinates to the grid incurs total phase error at most $`1/(8k)`$ and preserves the retained condition under the hypothesis in (8). This proves (8).

Pad J with distinct nonnegative indices if necessary to size $`64k^2`$, and let W be any common multiple of D and all positive differences of indices, with $`W\ge2`$. Take

```math
V=\{WD\}\cup\{1+jW:j\in J\}.
```

The speeds are distinct since $`WD`$ is zero mod W. Any common prime of two nonanchor speeds would divide their index difference and hence W, impossible. Every prime of the anchor divides W as well. At any time t use $`\alpha=Wt`$, $`u=t`$ in (8), or the anchor itself when $`\|D\alpha\|<2/k`$. This proves the theorem.

More precisely, for this construction the two-variable maximum of $`\min(\|D\alpha\|,\min_{j\in J}\|u+j\alpha\|)`$ differs from $`L(V)`$ by between 0 and $`1/(2W)`$: at fixed $`\alpha`$ the allowed $`u=t`$ with $`Wt=\alpha`$ form a W-grid and the objective is 1-Lipschitz in u. This gives an exact limiting formulation as a rotation covering problem. No equivalence to general LRC is asserted.

## 10. Reproduction and scope

Run [reproduce.sh](reproduce.sh) with Python 3.9+ and Bash. It needs only the standard library. The checks are exact finite tests, independent of any LP or SAT package. They do not formalize the analytic proof.

* [geometry.py](geometry.py) checks the exponent-box estimates for $`2\le H\le50`$ and the signed error bookkeeping of (6) on 286 small symmetric count arrays. It generates ordered integral cuts for periods through 10 and half-integral cuts through 7, with $`B_0\ge1`$. Choose the active positive indices up to $`L/2`$ and increasing cuts between 1 and L on the half-period. The central cell at 0 is symmetric. At L either a cell centered there corresponds to index $`L/2`$ or there is a cut. Reflection supplies the other half. Of 3,821 generated cases (including repeated grids at different periods or meshes), 3,575 fail the cut test, 157 the first map, 20 the second-map entry test and 26 its exit test. For each rejection the script searches all possible integer pairs in (4) at an explicit rational witness and verifies that none works. The other 43 cases are exactly the grids and pass control tests. These computations are diagnostics only. The argument of §§5–6 does not invoke the enumeration.
* [pairwise.py](pairwise.py) computes the exact tent maxima for all 1,493 sets in §8, checks the common divisor implication and triangular probabilities, and checks the net estimates and coprime lift on finite samples. It does not enumerate the exponentially large net of §9.

The all-height Case 2 conclusion is for weak limits of actual sequences satisfying the stated measure hypothesis. In particular it subsumes both orientations of a unit tiling with no need to assume a second direction. The remaining obstruction for these sequences is Case 1 with the two-sided property in §7. I have no exclusion of that case below 3 or in general, so the unrestricted small-doubling conclusion remains open here. I also have no proof of exact pairwise LRC or reduction of general LRC to it. The exact equality example is finite and the asymptotic construction does not reach order $`1/n`$.
