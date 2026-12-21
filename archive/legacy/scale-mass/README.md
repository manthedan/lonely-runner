# A speed scale carrying more than 53 percent

**AI-assisted preprint for independent review, 17 December 2026.** If a list almost covers the time circle at the conjectured radius, then either a positive fraction lies in one short progression of multiples, or over $`53\%`$ of the speeds are comparable in size. Along sequences with uncovered length tending to zero and no short progression containing a positive fraction, the total interval length is at least $`3/2-o(1)`$ even after merging identical centers. The main estimate bounds the measure left uncovered inside a set of times chosen using much slower speeds.

For a set $`V`$ of distinct positive integers, $`|V|\le N`$, write

```math
E_v=\{t\in\mathbb T:\|vt\|\le 1/N\},\qquad
p_N(V)=1-\left|\bigcup_{v\in V}E_v\right|,\qquad
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}.
```

Here $`\mathbb T=\mathbb R/\mathbb Z`$ has normalized length. At each distinct rational center retain only its longest interval, keeping its label $`v`$. For $`U\subseteq V`$ let the retained mass be

```math
M_V(U)=\frac2N\sum_{v\in U}\frac1v
\sum_{\substack{q\mid v\\v=\min(V\cap q\mathbb N)}}\varphi(q).
```

The merging is done in the entire list even when measuring a sublist. Write $`g[L]=\{gj:1\le j\le L,\ j\in\mathbb N\}`$.

**Theorem 1.** There are absolute constants $`C>1,\epsilon>0,N_0`$ such that if $`N\ge N_0`$ and $`p_N(V)<\epsilon`$, at least one of the following holds.

* Some $`g[CN]`$ contains at least $`\epsilon N`$ speeds.
* Some $`[B,CB]`$ has $`M_V(V\cap[B,CB])>53/50`$, so contains more than $`53N/100`$ speeds.

The constants are ineffective. More precisely, suppose $`N\to\infty`$ and

```math
\sup_{g\ge1}|V\cap g[CN]|=o_C(N)\quad\text{for every fixed }C.
```

After deleting labels of retained mass $`o(1)`$, the remaining list $`U`$ satisfies

```math
\#\{(u,v)\in U^2:H(u,v)\le LN\}=o_L(N^2)
  \quad\text{for every fixed }L. \tag{1}
```

If $`p_N(V)\to0`$, then

```math
M_V(V)\ge 3/2-o(1),\qquad
  \lim_{C\to\infty}\liminf_{N\to\infty}\sup_{B>0} M_V(V\cap[B,CB])>53/50. \tag{2}
```

No upper bound on the magnitudes of the speeds is needed.

The proof uses a marked pair estimate, valid even between widely separated speeds. Merging is essential to the interpretation of the second alternative. Counting the same arc at many speeds would distort its weight. The estimates also apply to subfamilies selected by speed and reduced denominator. The arithmetic input is [Green and Walker, *Extremal problems for GCDs*, Lemma 2.1](https://arxiv.org/pdf/2012.02078#page=3). The [finite checks](check.py) illustrate identities used below. The proof does not depend on their range.

## 1. A weighted GCD graph estimate with structure

For $`y=0`$ or $`y\ge 20`$, set

```math
T(a,b)=\frac{ab}{(a,b)^2},\quad
W_y(n)=\exp\Big(y\sum_{p>y,\ p\mid n}\frac1p\Big),
  \qquad T_y(a,b)=T(a,b)/W_y(T(a,b)).
```

Here and below $`p`$ in a sum or product over primes denotes a prime. Let $`A\subset[X,2X]`$, $`B\subset[Y,2Y]`$ be positive integers and let a bipartite graph of density $`\rho>0`$ on $`A\times B`$ consist of pairs with $`T_y(a,b)\le T_0`$. We claim, uniformly in $`y`$,

```math
\rho^q|A||B|\ll T_0,\qquad q=5/2. \tag{3}
```

We modify the Green–Walker argument to retain positive fractions of both sides in the dense case.

Choose a set of primes $`S`$ dividing elements of $`A\cup B`$, and fix one valuation $`i_p,j_p`$ on each side for each prime in $`S`$. The resulting parts $`A',B'`$ have edge density $`\rho'`$. Put $`F=\prod_{p\in S}p^{|i_p-j_p|}`$, $`F_y=F/W_y(F)`$. Set $`\theta=9/10`$ and maximize

```math
1000^{\#\{p\in S:p\le P\}} (\rho')^q |A'||B'| F_y^{\theta}
```

over all such choices, including $`S=\varnothing`$, with $`P`$ a sufficiently large absolute constant. For any as-yet unfixed prime in the original support, denote by $`\alpha_i,\beta_j`$ the two vertex proportions and by $`\mu(i,j)`$ the edge proportion of its valuation pair. Comparing with the further restriction to $`(i,j)`$ gives

```math
\mu(i,j)\le 1000^{-\mathbf1_{p\le P}/q} \lambda_p^{|i-j|}(\alpha_i\beta_j)^{1-1/q},
  \qquad \lambda_p=p^{-\theta/q}\exp\big(\mathbf1_{p>y}\theta y/(pq)\big)\le4/5.
```

By Green–Walker Lemma 2.1 (take $`q'=q/(q-1)`$, $`x_i=\alpha_i^{1/q'}`$, $`y_j=\beta_j^{1/q'}`$), every remaining prime exceeds $`P`$. For each there is $`k_p\ge0`$ such that the proportion of edges with $`|i-k_p|+|j-k_p|\ge2`$ is $`O(\lambda_p^{2q-2})=O(p^{-27/25})`$. Choose $`P`$ large enough that the sum of these error bounds over primes above $`P`$ is at most $`1/2`$. At least half the maximizing edges thus have $`|i-k_p|+|j-k_p|\le1`$ at every unfixed prime.

Set $`z_A=(\prod_{p\in S}p^{i_p})\prod_{p\notin S}p^{k_p}`$, using only primes in the original support. Define $`z_B`$ similarly. Write $`a/z_A=r/s`$ in lowest terms and $`h_{A,y}(a)=rs/W_y(rs)`$, with analogous notation for $`B'`$. Every surviving edge satisfies

```math
F_y h_{A,y}(a)h_{B,y}(b)=T_y(a,b)\le T_0.
```

The number of vertices on either side with $`h_{A,y}(a)\le R`$ is $`O(R)`$. Indeed the raw height condition $`rs\le R`$ gives $`r\le\sqrt{2XR/z_A}`$, $`s\le\sqrt{Rz_A/X}`$, giving at most $`\sqrt2 R`$ possibilities. For $`2^jR<rs\le 2^{j+1}R`$, $`j\ge0`$, we have $`W_y(r) W_y(s)>2^j`$. The corresponding box now contributes $`O(2^{-j}R)`$ by

```math
\sum_{n\le Z}W_y(n)^2\le Z\prod_{p>y}\left(1+\frac{e^{2y/p}-1}{p}\right)\ll Z.
```

The inequality follows by expanding the product, and the bound follows from $`y\sum_{n>y}n^{-2}\ll1`$.

Some surviving edge has both $`h_{A,y}(a)\gg\rho'|A'|`$, $`h_{B,y}(b)\gg\rho'|B'|`$, by deleting the lowest heights on each side. This yields $`F_y(\rho')^2|A'||B'|\ll T_0`$, proving (3) by maximality and $`F_y\ge1`$.

**Dense case for $`y=0`$.** If $`|A|,|B|\le N`$, the original edge count is $`\gg N^2`$ and $`T_0\ll N^2`$, the same comparison gives

```math
1\ll (\rho')^q |A'||B'| F^{\theta}/N^2\ll(\rho')^{q-2} F^{\theta-1}.
```

Thus $`F\ll1`$, $`|A'|,|B'|\gg N`$ and $`\rho'\gg1`$. The exponent $`\theta<1`$ ensures a large maximizing subgraph, while $`\theta(2q-2)/q>1`$ ensures summable losses over primes. Deleting the vertices of height below $`c_0N`$ for sufficiently small $`c_0>0`$ leaves $`\gg N^2`$ surviving edges. On them both heights are $`\asymp N`$. In particular $`\gg N`$ different $`a`$ have

```math
a=z_A r/s,\qquad s\mid z_A,\qquad s\asymp D:=\sqrt{Nz_A/X},\qquad r\ll N/D. \tag{4}
```

**Sum over dyadic scales.** Let $`x_i=|V\cap[2^i,2^{i+1})|/N`$ so $`\sum x_i\le1`$. Consider edges satisfying $`H(v,w)\le LN`$ and $`W_y(T(v,w))\ge Z`$. For parts $`i,j`$ one has $`T_y(v,w)\le2 L^2N^2 2^{-|i-j|}/Z`$. By (3) the edge count divided by $`N^2`$ is

```math
\ll (L^2/Z)^{1/q} 2^{-|i-j|/q}(x_i x_j)^{1-1/q}.
```

At fixed $`i-j`$ the sum of $`\sqrt{x_i x_j}`$ is at most one. Therefore the total number of edges is

```math
\ll N^2(L^2/Z)^{1/q}. \tag{5}
```

The contribution from pairs of parts with $`\min(x_i,x_j)<\eta`$ saves a further factor $`\eta^{1/2-1/q}`$.

## 2. Reduction to large reduced ratios

Fix $`L,\delta,\varepsilon>0`$. Suppose at least $`\delta N^2`$ ordered pairs satisfy $`H(v,w)\le LN`$. There are $`c=c(L,\delta)>0`$ and $`C=C(L,\delta,\varepsilon)\ge1`$ such that either some $`g[CN]`$ contains at least $`N/C`$ speeds or there is a set $`W\subset V`$ of at least $`cN`$ speeds with $`M_V(W)\le\varepsilon`$.

Indeed set $`y=0, Z=1`$ and choose $`\eta`$ small in terms of $`L,\delta`$ in (5) and its refinement. There remain only boundedly many parts, giving one pair with $`\gg_{L,\delta}N^2`$ edges. Apply (4) to obtain $`W`$.

**Retained mass.** When $`D`$ is bounded in terms of the parameters, pigeonhole one denominator $`s`$ and use $`g=z_A/s`$. Otherwise fix $`r`$. A center with speed $`z_A r/s`$ is $`m/(z_A r)`$, where $`m`$ is divisible by some such $`s`$. These allowed numerators are periodic modulo $`z_A r`$. Their density is at most the natural density $`\tau(D)`$ of integers having a divisor in $`[c_1D,C_1D]`$, with fixed positive constants from (4). Each distinct center carries length at most $`2 C_1 D/(Nz_A r)`$. Thus the retained mass is $`O((D/N)\tau(D))`$ per $`r`$, giving $`M_V(W)\ll\tau(D)`$ after summing over $`r\ll N/D`$. This works unchanged if the edges and $`W`$ come from a sublist, keeping the original center assignment.

For completeness, $`\tau(D)\to0`$ by an elementary small-prime argument. For fixed $`Y`$ write $`F(n)=\sum_{p\le Y}v_p(n)`$. In natural density these valuations are independent geometric random variables by CRT, so $`F`$ has mean $`M_Y=\sum_{p\le Y}1/(p-1)\to\infty`$ and variance $`O(M_Y)`$. For large $`D`$ the divisors $`s`$ with $`F(s)<3M_Y/4`$ have total reciprocal weight $`O(1/M_Y)+o_{D\to\infty}(1)`$ in the given interval. For each other $`s`$, a multiple $`n=sm`$ has $`F(n)\ge3M_Y/2`$ unless $`F(m)<3M_Y/4`$, an exception of density $`O(1/(sM_Y))`$ among all integers. The integers with $`F(n)\ge3M_Y/2`$ have density $`O(1/M_Y)`$ themselves. Sum and take $`D\to\infty`$ and then $`Y\to\infty`$. This proves the dichotomy.

To achieve (1), apply the dichotomy repeatedly with fixed $`L=j,\delta=1/j,\varepsilon=c(j,1/j)/j`$. At most $`1/c`$ deletions are needed, costing at most $`1/j`$. The short progression alternative is excluded for each fixed $`j`$ once $`N`$ is sufficiently large. Let $`j`$ tend to infinity sufficiently slowly. This gives (1) with total loss of retained mass $`o(1)`$, always keeping the original assignment.

## 3. Marked pair correlation away from identical centers

Let $`U`$ satisfy (1), with no covering assumption. Give $`m/v`$, $`m\bmod v`$, a weight $`f_v(m)\in[0,1]`$ depending only on $`(m,v)`$, and write $`\alpha_v=v^{-1}\sum_{m\bmod v}f_v(m)`$. Write

```math
\ell_v=2/(Nv),\quad A_{vw}=\max(\ell_v,\ell_w),\quad h_{vw}=\min(\ell_v,\ell_w).
```

For each ordered pair choose any function $`F_{vw}`$ supported on $`[0,K]`$ with sup norm and total variation at most $`K`$, for a fixed $`K`$. Let $`x=(n/w-m/v)\bmod1\in[0,1)`$. The next estimate is uniform over marks and tests with the stated bounds along any given sequence satisfying (1). The rate may depend on the rate in (1).

```math
\sum_{v,w\in U}\sum_{\substack{m\bmod v,\ n\bmod w\\x>0}}
f_v(m) f_w(n) h_{vw} F_{vw}(x/A_{vw})
  =
  \frac4{N^2}\sum_{v,w\in U}\alpha_v\alpha_w\int_0^K F_{vw}(u)\,du+o_K(1). \tag{6}
```

The proof also allows separate weights on the two sides, and any bounded function of the pair of gcd marks in place of the product, with corresponding expectation under independent marks on the right.

Fix $`v=ga,w=gb`$, $`(a,b)=1`$, and put $`R=H(v,w)/N=\max(a,b)/N`$. The distance $`x`$ ranges over $`D/(gab)`$, where $`D=an-bm\bmod gab`$. Each $`D`$ has $`g`$ representatives, obtained from any integer solution by $`(m,n)=(m_0+ak,n_0+bk)`$, $`k\bmod g`$. In the summand we only need $`1\le D\le 2KR`$. Thus each pair contributes $`O_K(1/N^2)`$ even without weights since $`gh_{vw}R=2/N^2`$. Bounded $`R`$ costs $`o_K(1)`$ by (1), with the bound on $`R`$ fixed first.

**Exceptional large primes.** For $`2^j\le R<2^{j+1}`$ with $`j`$ large, put $`y=j^2`$. By (5) the number of such pairs with

```math
\sum_{p>y,\ p\mid ab}1/p>j^{-1/2}
```

is $`O(N^2(2^{2j+2} e^{-j^{3/2}})^{1/q})`$. This is summable in $`j`$ with arbitrarily small tail after dividing by $`N^2`$. We work with the other pairs.

**Small-prime distribution of the determinant.** We prove a prefix estimate also usable for larger windows. Choose any $`R\le T_0\le gab`$. For $`1\le D\le T\le T_0`$, the empirical counts of $`(v_p(D))_{p\le y}`$ differ in total absolute error by $`o(T_0)`$ from $`T`$ times the law of independent geometric valuations $`\Pr(v_p\ge k)=p^{-k}`$. This holds uniformly in $`T,T_0`$ as $`R\to\infty`$. To see it, encode the vector by $`d=\prod_{p\le y}p^{v_p(D)}`$. The contribution of $`d>R^{1/4}`$ to either law is $`o(T_0)`$, by Markov on $`\log d`$, using $`\lfloor T/p^k\rfloor\le T_0/p^k`$ and $`\sum_{p\le y}\log(p)/(p-1)\ll(\log y)^2`$. For each smaller $`d`$ with no prime factor above $`y`$, the count is

```math
\#\{n\le T/d:(n,\prod_{p\le y}p)=1\}
  =\frac{T}{d}\prod_{p\le y}(1-1/p)+O\big((1+y)^{J+1}+(T/d)B_J\big),
```

where $`J=\lfloor\sqrt{\log R}\rfloor`$, $`B_J=\sum_{k\ge J}(\sum_{p\le y}1/p)^k/k!`$. This follows from the two Bonferroni bounds at successive orders $`J,J+1`$. Since $`(1+y)^{J+1}=R^{o(1)}`$ and $`B_J=o(1/\log R)`$, summing proves the assertion.

**Conditional marks.** For fixed $`D`$, choose a uniform representative $`k\bmod g`$. The local gcd marks at different primes are independent by CRT. Their law at $`p`$ depends only on $`v_p(D)`$, since multiplying by a local unit does not affect valuations. More explicitly, take integers $`u,z`$ with $`az-bu=1`$ and use

```math
m=uD+ak,\qquad n=zD+bk.
```

With $`D,k`$ independently Haar in $`\mathbb Z_p`$, the two outputs are independent Haar because the matrix is unimodular. For fixed $`D`$, sampling $`k\bmod p^{v_p(g)}`$ gives exactly the same local gcd marks as Haar $`k`$. Therefore the small-prime estimate above replaces all marks at $`p\le y`$ by independent Haar gcd marks with $`o(T_0)`$ total error over the prefix.

For clarity, first replace the marks at primes $`p>y`$ by independent Haar gcd marks, with the following total variation bounds.
* If $`p\nmid ab`$, only primes of $`g`$ matter. Each marginal is already correct. The probability that both local marks are nonzero in valuation equals $`\mathbf1_{p\mid D}/p`$, compared with $`1/p^2`$ independently. The full total variation error is $`O(\mathbf1_{p\mid D}/p+1/p^2)`$, since the joint law off the two axes determines all remaining probabilities given the marginals.
* If $`p\mid a`$, then $`p\nmid b`$, so $`p\mid m`$ iff $`p\mid D`$. The other mark has its correct marginal since $`b`$ is a unit. Comparing both laws with that in which the first valuation is zero costs $`O(\mathbf1_{p\mid D}+1/p)`$. Interchange roles for $`p\mid b`$.

Summing these errors over $`D\le T`$ costs $`O(T_0(\sum_{p>y}p^{-2}+j^{-1/2}))=o(T_0)`$ by the exceptional-prime exclusion. This justifies the replacement of the large primes independently of the small ones.

Perform the large-prime replacement first. For the remaining small primes the map from the valuation vector of $`D`$ to the conditional mark law is a probability kernel. It contracts the total variation of the discrepancy summed over the prefix. This gives, for the average $`P_D`$ of the product of marks over the $`g`$ representatives,

```math
\sum_{1\le D\le T} P_D = T\alpha_v\alpha_w+o(T_0),\qquad 0\le T\le T_0. \tag{7}
```

Take $`T_0=\max(1,2K)R`$, which is admissible for large $`N`$. Partial summation against $`F_{vw}(D/(2R))`$ and multiplication by $`gh_{vw}`$ proves (6), first discarding bounded $`j`$ and then sending that bound to infinity.

## 4. Averaging inside a set with few boundary points

From now on let $`U`$ satisfy (1). For each $`v\in U`$ select a subset of its centers $`m/v`$ using any rule depending on $`v`$ and $`(m,v)`$, with **no center selected twice**. In particular we may use all globally retained centers with labels in $`U`$. Write $`\alpha_v`$ for the selected fraction. Each selected center with label $`v`$ is given a centered interval of length $`d_v\in[0,K\ell_v]`$, where $`\ell_v=2/(Nv)`$ as before. Let $`X`$ count intervals covering a time, with multiplicity, and put $`L_*=\max_{v\in U}\ell_v`$ (zero for the empty list).

**Lemma 2.** If $`F=F_N\subset\mathbb T`$ is a finite union of arcs with $`L_*\#\partial F=o(1)`$, then

```math
\int_F X(t)\,dt=|F|\int_{\mathbb T} X(t)\,dt+o_K(1). \tag{8}
```

This holds uniformly over the length and center choices for the given $`U,F`$.

**Proof.** Take $`\Delta\to0`$ with $`L_*/\Delta\to0`$ and $`\Delta\#\partial F\to0`$. Smooth $`X`$ by the uniform probability density on $`[-\Delta/2,\Delta/2]`$ to get $`Y`$. We show that $`Y`$ has variance $`o_K(1)`$.

In $`\int Y^2`$, squares of individual smoothed intervals contribute at most

```math
\sum_{v\in U}v\alpha_v d_v^2/\Delta
  \le (K L_*/\Delta)\int X=o_K(1),
```

since $`\int X\le 2K`$. For two different centers at signed separation $`x\in[-1/2,1/2)`$, the cross kernel is the convolution of the two centered interval indicators with the triangle $`(\Delta-|x|)_+/\Delta^2`$. It has integral $`d_v d_w`$, support in $`[-2\Delta,2\Delta]`$ for large $`N`$, and sup norm plus variation $`O(d_v d_w/\Delta)`$. The kernel is even.

Use (7) on both sides of zero with $`T_0=2\Delta gab=4R\Delta/A_{vw}\ge R`$. Partial summation, including the $`g`$ representatives of each nonzero determinant, gives total for this ordered speed pair

```math
g^2ab\,\alpha_v\alpha_w d_v d_w+o_K(1/N^2)
  =vw\,\alpha_v\alpha_w d_v d_w+o_K(1/N^2).
```

Indeed $`gT_0 d_v d_w/\Delta=O_K(1/N^2)`$. As in (6), the small or exceptional pairs, including equal speeds with distinct centers, are harmless by this same bound using just $`\lfloor T_0\rfloor\le T_0`$ on each side. No zero determinant occurs between different selected centers. Summing gives $`\int Y^2=(\int X)^2+o_K(1)`$.

The integral of $`X`$ on $`F`$ is bounded above and below by the integrals of $`Y`$ on the outer and inner $`\Delta`$-neighborhoods of $`F`$. Their measures differ by $`o(1)`$, so Cauchy–Schwarz gives (8).

## 5. A lower bound on the uncovered portion

Now give the selected centers their original lengths, writing $`\ell_i=\ell_v`$ for a center indexed by $`i`$ with label $`v`$. Suppose

```math
m_N=\sum_i\ell_i\longrightarrow m,\qquad |F_N|\longrightarrow p,\qquad L_*\#\partial F_N=o(1).
```

For $`s\ge0`$ write $`D_N(s)`$ for the length in $`F_N`$ left uncovered by the intervals of lengths $`s\ell_i`$. These are nonincreasing functions with Lipschitz constants at most two. Along a further subsequence they converge locally uniformly to $`D`$, with $`D(0)=p`$.

**Theorem 3.** Every such limit satisfies, for almost all $`s>0`$,

```math
p-D(s)+sD'(s)\le H_p(sm),\qquad
H_p(v)=
\begin{cases}
  v^2/2 & 0\le v\le p,\\
  pv-p^2/2 & v\ge p.
\end{cases} \tag{9}
```

In particular, for $`p>0`$ the limit $`D(1)`$ is positive whenever $`m<1+p/2`$.

**Proof.** Fix $`0\le b\le m`$ and $`b_N\to b`$ in $`[0,m_N]`$. Choose a common threshold $`L`$ such that

```math
\ell'_i=\min(\ell_i,L),\qquad \sum_i\ell'_i=b_N,\qquad z_i=(\ell_i-\ell'_i)/2.
```

Throughout the calculation take $`s`$ in a fixed interval $`[a,c]`$ with $`0<a<c<\infty`$. The case of no centers is immediate. For large $`N`$ the intervals are all shorter than $`1/2`$. Remove the intervals contained in others. Lifting periodically to the line, the left endpoints, centers and right endpoints of the remaining intervals are in the same order.

Partition the circle into spans between consecutive remaining centers. For almost every $`s`$, up to $`O(cL_*\#\partial F_N)=o(1)`$, the quantity

```math
|F_N|-D_N(s)+sD_N'(s)
```

is the total length in $`F_N`$ of spans on which the consecutive intervals overlap. To see this, on each span with a gap the covered portions are two end segments of lengths $`s\ell_i/2,s\ell_j/2`$. The contribution to $`D_N'(s)`$ from that gap is minus the sum of $`\ell_i/2,\ell_j/2`$ for the respective moving endpoints that lie inside $`F_N`$. Thus the covered lengths cancel the derivative term except for end segments meeting the boundary. Those segments have disjoint interiors and length at most $`cL_*/2`$. Endpoint crossings give only finitely many exceptional $`s`$ since endpoints are affine in $`s`$. The argument includes a single remaining center by taking its next periodic copy.

On an overlapping span of length $`x`$, the two intervals are incomparable under inclusion, so

```math
s|\ell_i-\ell_j|/2\le x\le s(\ell_i+\ell_j)/2.
```

Charge the part in $`F_N`$ within distances $`s z_i,s z_j`$ of the two ends to the corresponding centered intervals of lengths $`2s z_i,2s z_j`$. Each side of a center is charged at most once. By (8) applied to all the selected centers the total charge is at most

```math
|F_N|s(m_N-b_N)+o_c(1).
```

Here $`z_i`$ is constant on each label. Bound the remaining contribution by summing over **all** ordered pairs of different selected centers the nonnegative test below, with $`x`$ now the forward distance modulo one and $`A=\max(\ell_i,\ell_j),\ h=\min(\ell_i,\ell_j)`$. Average in $`s`$ uniformly over $`[a,c]`$, writing $`\mathbb E_s`$ for this average. The test is

```math
K_{ij}(x)=\mathbb E_s\!\left[\mathbf1_{s(A-h)/2\le x\le s(A+h)/2}
  (x-s(z_i+z_j))_+\right].
```

It has the form $`hF_{vw}(x/A)`$ of (6) with bounds depending only on $`a,c`$. For $`h\ge A/2`$ this follows by bounding the variation before averaging. For $`h<A/2`$, substitute $`u=x/s`$ to write

```math
K_{ij}(x)=\frac1{c-a}\int_{(A-h)/2}^{(A+h)/2}
  \frac{x^2}{u^3}(u-z_i-z_j)_+\mathbf1_{au\le x\le cu}\,du.
```

At each $`u`$ the integrand has bounded sup norm and variation in $`x`$ and the integration length is $`h`$. This averaging allows arbitrarily disparate lengths.

For every $`i,j`$,

```math
\int_0^\infty K_{ij}(x)\,dx=\tfrac12\mathbb E_s[s^2]\,\ell'_i\ell'_j.
```

Indeed, after subtracting $`s(z_i+z_j)`$ the upper endpoint is $`s(\ell'_i+\ell'_j)/2`$ and the positive part of the lower endpoint is $`s|\ell'_i-\ell'_j|/2`$, by the common clipping rule. Integrating the positive part gives the identity. Since $`Ah=4/(N^2vw)`$, (6) gives total pair cost $`\tfrac12\mathbb E_s[s^2]b_N^2+o_{a,c}(1)`$.

Integrating the derivative term by parts and using local uniform convergence now gives

```math
\mathbb E_s[p-D(s)+sD'(s)]\le \mathbb E_s[p s(m-b)+s^2 b^2/2].
```

This holds on every positive interval. Differentiate the integral inequality in the sense of Lebesgue differentiation, simultaneously for a countable dense set of $`b`$'s in $`[0,m]`$. Minimizing at $`sb=\min(sm,p)`$ gives (9).

Finally $`(D(s)/s)'\le (H_p(sm)-p)/s^2`$. When $`0<m<1+p/2`$, integrate from $`1`$ to $`(1+p/2)/m`$ and use $`D\ge0`$ to get

```math
D(1)\ge m\int_m^{1+p/2}\frac{p-H_p(v)}{v^2}\,dv. \tag{10}
```

This is strictly positive for $`p>0`$. When $`m=0`$, $`D(1)=p`$ by the union bound. This proves the theorem.

## 6. One scale must carry a majority

For the whole time circle, (10) and nonnegativity give $`D(1)\ge G(m)`$, where

```math
G(m)=
\begin{cases}
  1-(1+\log(3/2))m+m^2/2 & 0\le m\le 1,\\
  3/2-m-m\log(3/(2m)) & 1\le m\le 3/2,\\
  0 & m\ge 3/2.
\end{cases} \tag{11}
```

Thus $`G`$ is nonincreasing and positive below $`3/2`$. In particular, if $`p_N(V)\to0`$ and the short progression alternative is excluded asymptotically as in Theorem 1, remove the labels from Section 2, losing only $`o(1)`$ of retained mass. For the remaining centers, $`D_N(1)=o(1)`$. Every subsequential limit of their mass is at least $`3/2`$, proving the first assertion of (2).

Suppose the second assertion in (2) fails. Passing to a subsequence we may choose integers $`j\to\infty`$ such that every speed interval of ratio at most $`j^{2j}`$ has retained mass at most $`53/50+o(1)`$. Indeed, for each fixed ratio the liminf of the maximum mass is then at most $`53/50`$. Take a median speed $`T`$ for the remaining mass. The speeds strictly below it and those strictly above it each have mass at most one since the total is at most two. Of the $`j`$ disjoint intervals

```math
[Tj^{-k-1},Tj^{-k}),\qquad 0\le k<j,
```

one has mass at most $`1/j`$. The same holds on the right for $`(Tj^k,Tj^{k+1}]`$. Delete these two intervals. The three remaining lists in increasing speed order have successive nonempty parts separated by a ratio at least $`j`$. The middle one has speed ratio at most $`j^{2j}`$. Taking subsequences, let their masses tend to $`m_1,m_2,m_3`$. Then

```math
m_1,m_3\le1,\qquad m_2\le53/50,\qquad m_1+m_2+m_3\le2.
```

Let the uncovered lengths after the first and the first two lists tend to $`p_1,p_2`$. By (11), $`p_1\ge G(m_1)>0`$. At each next step we may take $`F_N`$ to be the preceding uncovered set. Indeed for preceding maximum speed $`w`$ it has at most $`2Nw`$ boundary points, so $`L_*\#\partial F_N\le4/j`$ by separation. Empty lists may be skipped. If $`p_2>0`$, then Theorem 3 forces $`m_3\ge1+p_2/2>1`$ since the final uncovered length tends to zero. Consequently $`p_2=0`$ and $`m_2\ge1+p_1/2`$ by the same theorem.

Write $`m_2=1+u`$. Then $`0<u\le 3/50`$, $`m_1\le1-u`$, so

```math
2u\ \ge\ G(1-u)
  =1/2-\log(3/2)+u\log(3/2)+u^2/2.
```

This is impossible. The difference between the right side and $`2u`$ decreases on this interval and is positive at $`3/50`$, using $`\log(3/2)<203/500`$ from the fourth order Taylor lower bound for the exponential. This proves (2).

If the uniform dichotomy in Theorem 1 failed, choose counterexamples with $`C=j,\epsilon=1/j,N\ge j`$. They satisfy the asymptotic hypotheses but violate (2), finishing the proof.

The theorem leaves two substantive possibilities. Almost covering the circle may force a short progression, or there may be a large group of comparable speeds with very few reduced ratios of height $`O(N)`$. The argument gives no contradiction in the latter case. In particular it does not prove the Lonely Runner Conjecture.

## Appendix. Fixed congruences and rational changes of time

The estimate (6) admits additional marks. For fixed primes $`p\in P_0`$, allow $`m\bmod p^{\min(k_0,v_p(v))}`$ and a fixed number of valuations $`v_p(m+c_{v,p,j})`$ truncated at $`v_p(v)`$, with arbitrary integer shifts depending on the speed. Truncate all these valuations at a fixed $`k\ge k_0`$. In the small-prime argument record $`D\bmod Q`$ with $`Q=\prod_{p\in P_0}p^k`$, taking the valuation vector only at primes outside $`P_0`$. Apply the same Bonferroni argument in each residue class modulo $`Q`$, since every sieving divisor is coprime to $`Q`$, multiplying the error by at most the fixed $`Q`$. The unimodular change gives independent uniform model residues of $`m,n`$ modulo $`p^k`$, lifting the representative parameter modulo $`g`$ to higher precision if needed. The possible error from truncating a shifted valuation requires a specified residue at precision $`k`$. Hence, uniformly for $`0\le T\le T_0`$ as in (7),

```math
\sum_{1\le D\le T}\Pr(\text{truncation error}\mid D)\ll 2^{-k}T+o_k(T_0),
```

with constants depending on the fixed primes and number of shifts. This is an averaged estimate. The individual conditional probabilities can be one. Let $`k\to\infty`$ last.

For finitely many affine changes $`t\mapsto (a/b)t+c/d`$, with $`a,b,d`$ positive integers and $`c`$ an integer, take a common period $`Q_0`$ divisible by each $`b`$ times each requested numerator modulus. Give $`[0,Q_0)`$ normalized length. In the coordinate $`u=t/Q_0`$, a transformed center has the form $`m/(adQ_0v)`$ with $`m=bd n-bc v`$. This bijects $`n`$ modulo $`aQ_0v/b`$ with the admissible $`m`$ modulo $`adQ_0v`$. Each transformed interval has length $`bd`$ times the standard length at the new speed. The congruences on $`n`$, condition $`m\equiv-bcv\pmod{bd}`$, and mark $`(n,v)`$ are allowed. Outside the fixed primes recover $`(n,v)`$ from $`(m,v)`$. At the fixed primes use valuations of $`m+bcv`$ truncated at $`v_p(bdv)`$, then subtract $`v_p(bd)`$.

Condition (1) persists since $`H(v,w)\le c_1 c_2 H(c_1v,c_2w)`$ for fixed positive integers $`c_1,c_2`$. A fixed number of transformed lists changes the dyadic count bounds only by constant factors. We can sum separately over ordered pairs of changes. Thus (6) controls correlations at rational shifts after separating exact coincidences.
