# Completeness through half the interval

[Main results and proof index](README.md)

Assume tightness, almost coverage and $`|A_N|\le N`$ as in [direct replacements](direct.md). Use its §1 notation for the horizontal profile and the full pattern law, omitting the bound $`1/40`$ on $`B`$.

**Theorem.** Suppose

```math
\big|\{1,\ldots,\lfloor N/2\rfloor\}\setminus A_N\big|=o(N),\qquad
  \limsup_N |A_N\setminus[1,N]|/N < 1/2.
```

Then $`|A_N\triangle\{1,\ldots,N-1\}|=o(N)`$.

There are no congruence assumptions. The result also holds with the second condition replaced by $`\liminf_N |A_N\cap(N/2,N]|/N>0`$, by the size bound. We work throughout on any subsequence carrying the limiting law, with

```math
F=1\text{ a.e. on }(0,1/2),\qquad
B=\int_1^\infty F<1/2,\qquad G=\int_0^1(1-F)\ge B.
```

## 1. Moving the boundary

Use parameters $`0<u<1`$ and $`0<d<u`$, additive Haar $`\alpha`$ and independent uniform profinite unit $`\gamma`$. Consider

```math
V_{M,r}=1_{\{|Md-r u|<u\}}\,
f(M-Md+r u,M\alpha+r\gamma),\qquad
M\ge1,\quad 0\le r\le M.
```

The arguments have positive horizontal coordinate. Write $`V=\sum_{M,r}V_{M,r}`$. For every fixed $`u`$, almost everywhere in the other variables,

```math
V\ge1,\qquad
V\ge1+V_{M,r}V_{M',r'}\quad\text{if } r/M\ne r'/M'. \tag{1}
```

The second assertion applies to each pair separately.

We justify this specialization of [the boundary argument](direct.md#3-a-second-choice-of-frames). Take $`s=1-d`$, $`a=d/u`$ and real basis

```math
(s,a),\qquad (w,(aw-1)/s),\qquad d<w<d/a.
```

The columns are $`x=Ms+rw`$, $`z=(ax-r)/s`$. Under the ordinary frame law, almost surely there is a hit with $`x>0`$, $`|z|\le1`$. The sum of the individual probabilities given the ordinary data is at least one plus the probability of simultaneous hits on any two specified eligible columns, by the pointwise count. The latter probability factors for different slopes by [the two-line law](../grid-lines/pairs.md#1-horizontal-profiles). Eligibility requires $`r\ge0`$, $`M\ge1`$, $`r\le M`$, exactly as in direct replacements. The strict bound $`w<d/a`$ excludes $`(M,r)=(0,1)`$ even when we approach the boundary.

First pass from ordinary profinite inputs to $`\alpha,\gamma`$ as above, then pass to $`w=d/a`$ from below. Here are the regularity details for (1). Work locally away from $`a=0,s=0`$ and exhaust the open region. The $`r=0`$ terms cause no tail since $`Ma\le1`$ for those terms. With $`\gamma`$ required to be a unit only at primes through $`P`$ and $`\alpha`$ additive there, the law at all larger primes is a primitive pair, differing from the independent Haar pair by $`O(\sum_{p>P}p^{-2})`$ in total variation. For a fixed column and $`P>M`$ the unit restriction on $`\gamma`$ beyond $`P`$ under an independent pair leaves its output unchanged in law, by invertibility of $`M`$. Thus every fixed index marginal tends in total variation to the desired output. The full joint input converges weakly. Continuous approximation of $`f`$ in each of finitely many columns therefore gives joint convergence in law, since each fixed limiting density relative to additive Haar is bounded. The uniform integrated tail in $`da\,dw`$ follows from (10) of [direct replacements](direct.md#4-passing-to-8), using $`r\gg x`$ for $`r\ge1`$ on this region. At the resulting unit input the density of $`M\alpha+r\gamma`$ relative to additive Haar is

```math
\rho_{M,r}(J)=\frac M{\varphi(M/g)}1_{\{(J,M)=g\}},
  \qquad g=(M,r),\qquad \sum_{r=1}^M\rho_{M,r}=M. \tag{2}
```

Next put $`w=(1-\epsilon)d/a`$ along a full-measure sequence $`\epsilon\downarrow0`$. At fixed $`d`$ integrate in $`a`$ on compact subintervals of $`(d,1)`$. As in that same proof, $`M`$ is within $`w<1`$ of $`(1+\epsilon d/s)x`$, now giving at most two choices. We have $`aM\le 1+(1+\epsilon d/s)r\ll r`$ for $`r\ge1`$, and the absolute derivative of $`x`$ in $`a`$ is $`r(1-\epsilon)d/a^2`$. Substitution and (2) bound the integrated tail for $`M>T`$ by $`O_d(\int_{x>sT}F)`$. The fixed noncentral terms converge in mean by continuous approximation and the null sets of vertical boundaries. For $`r=0`$ the horizontal argument stays unchanged. Thus both passes preserve (1) by the closed inequalities on summable lists. At the boundary $`z=Ma-r`$ and $`x=M-u z`$. This gives (1) initially for almost every $`u`$.

Finally, for fixed $`u`$ and $`x`$ with $`0<|x-M|<u`$, the value

```math
d=(M-x+r u)/M
```

lies in $`(0,u)`$ exactly for $`r=0,\ldots,M-1`$ if $`x<M`$, and $`r=1,\ldots,M`$ if $`x>M`$. Thus in $`dd\,d\alpha\,d\gamma`$, the sum for this $`M`$ has integral

```math
\int_{M-u}^{M+u}F(x)\,dx. \tag{3}
```

Indeed $`dd`$ contributes $`1/M`$ and (2) a factor $`M`$. This gives uniform tails and finite integrals, since the bands overlap at most twice. With varying $`u`$, extend each term by zero outside $`(0,u)`$. Fixed terms converge in mean as $`u`$ tends to any $`u_0\in(0,1)`$, by continuous approximation after changing $`d`$ to $`x`$. The inequalities follow at $`u_0`$ as asserted.

## 2. Equality and ordering of the slopes

For $`u\le1/2`$, the only column with $`x<1`$ is $`(1,0)`$. By (1) and (3)

```math
\int_0^u (1-F(1-d))\,dd
  \le \int_{x>1:\ \|x\|<u}F(x)\,dx\le B. \tag{4}
```

At $`u_*=1/2`$ the left side is $`G`$. Consequently $`G=B`$, equality holds throughout, and $`V=1`$ almost surely for $`u=u_*`$. Different slopes cannot occur together with positive values by (1). Denote by $`\lambda(d,\alpha,\gamma)`$ the unique slope with positive contribution. The sum over this slope is one.

We claim that, for almost all $`\alpha,\gamma`$, the function $`\lambda`$ has a nondecreasing representative in $`d`$. Use a sequence $`t\downarrow0`$ in (1) with $`u=u_*-t`$. Each eligible column at depth $`d`$ has the same arguments as at $`u_*`$ and depth $`d+(r/M)t`$. This depth lies in $`(0,u_*)`$ and the former eligibility implies the latter. Hence for $`E_l=\{d:\lambda(d,\alpha,\gamma)=l\}`$,

```math
\sum_{l\in\mathbb Q\cap[0,1]}1_{E_l}(d+l t)\ge1
  \qquad (0<d<u_*-t)
```

almost everywhere. Integrate against a nonnegative smooth function $`\phi`$ compactly supported inside $`(0,u_*)`$. Subtract the equality at zero, divide by $`t`$, and pass to the limit after changing variables in each summand. The difference quotients of the test are uniformly bounded and the $`E_l`$ partition almost all of the interval, so

```math
-\int\lambda(d)\phi'(d)\,dd\ge0.
```

This gives the claim, for instance by smoothing on compact subintervals and passing to Lebesgue points. In particular, positive slope anywhere on a set of depths of positive measure forces $`f(1-d,\alpha)=0`$ almost everywhere sufficiently near $`d=1/2`$.

## 3. Rough indices exclude interior slopes

Call $`\alpha`$ deficient at the endpoint if $`f(s,\alpha)=0`$ almost everywhere on $`(1/2,1/2+c)`$ for some $`c>0`$. We claim that for some finite $`P`$, up to a null set there is no such $`\alpha`$ with

```math
p\nmid\alpha\ (p\le P),\qquad
\psi(\alpha)=\prod_{p\mid\alpha}(1-1/p)>1-1/P. \tag{5}
```

Otherwise select a sequence with $`P\to\infty`$ from the full-measure set where the conditioned transverse inequality (2) of [direct replacements](direct.md#1-patterns-and-a-transverse-window) holds for almost every $`s`$ and $`a`$. Use $`m=2`$ and $`s\downarrow1/2`$ through the respective deficient windows. Average in $`a\in(1/2,1/2+\eta)`$ for fixed $`0<\eta<1/2`$.

Indeed that inequality gives

```math
\min(s,(1-s)(1/a-1))\le
  \int_{x>1}\!\int f(x,J)
  \frac{h}{\psi(\alpha)}
\sum_{\substack{q\ge1\\h\mid q}}1_{\{|ax-q|\le s\}}\ dJ\,dx,
  \qquad h=(J,\alpha).
```

For $`h=1`$ the sum converges to at most one for almost every $`a,x`$, and is bounded by two. For $`h>1`$ we have $`h>P`$, and the sum requires $`x>P-1`$. Integrating in $`a`$, its product with $`h`$ is bounded by an absolute constant because there are at most $`(x+1)/h`$ possible $`q`$ and each interval costs at most $`2/x`$. Thus as $`P\to\infty`$ the averaged right side has upper limit at most $`B`$, by integrability. Letting $`\eta\downarrow0`$ now gives $`B\ge1/2`$, proving the claim.

We deduce for almost every $`x>1,J`$ with $`f(x,J)>0`$, denoting by $`M`$ the nearest integer to $`x`$, that

```math
M\mid J,\qquad x>M\ \Longrightarrow\ J/M\text{ odd}. \tag{6}
```

Suppose first that $`(M,J)=g<M`$ on a set of positive measure in one band, taking $`g`$ fixed. Put $`m=M/g`$, $`K=J/g`$. We may assume a fixed parity of $`K`$. Choose $`h=1`$ unless $`m,K`$ are both odd, in which case choose $`h=2`$. Thus $`1\le h<m`$ and $`(h,m)=1`$. Take $`r=gh`$ in the parametrization of (3) at $`u_*`$. The law of the profinite index is positive throughout this gcd class, by (2). The slope $`h/m`$ is positive. Given the index, the profinite variables obey

```math
m\alpha+h\gamma=K.
```

The conditional law of $`\alpha`$ assigns positive probability to (5). To see this prime by prime, at $`p\mid m`$ the unit $`K_p`$ permits every $`\alpha_p`$, with uniform additive law. At $`p\nmid mh`$, $`\alpha_p`$ is additive Haar excluding the class $`K/m`$ modulo $`p`$. For $`h=1`$ the only possible obstruction to choosing units here is at $`2`$ with $`m,K`$ odd, which was excluded. For $`h=2`$ we have $`\alpha_2=(K_2-2\gamma_2)/m`$ odd with $`\gamma_2`$ a unit. These conditional laws follow by the coordinate changes and are independent across primes. At all sufficiently large primes the probability of $`p\mid\alpha`$ is at most $`1/(p-1)`$. Require unit choices through a sufficiently large finite cutoff and use the expectation of $`\sum_{p\mid\alpha}1/p`$ beyond it to get (5) with positive probability.

Thus a positive slope occurs on a positive-measure set of $`(d,\alpha,\gamma)`$ with (5), contradicting the endpoint claim by §2 and Fubini. For $`M\mid J`$ and $`x>M`$, use $`r=M`$, $`m=h=1`$ and $`K=J/M`$. If $`K`$ is even the same argument applies. This proves (6).

## 4. A possible threshold

At $`u_*`$, (6) leaves only $`r=0`$ for $`x<M`$ and $`r=M`$ for $`x>M`$, since $`\gamma`$ is a unit. The first also includes the low column. The equality reads

```math
C(d,\alpha)+A(d,\alpha+\gamma)=1, \tag{7}
```

where $`C`$ sums the former terms and $`A`$ the latter terms as a function of the indicated index. Both are zero or one almost everywhere, and $`A(d,\beta)=0`$ for even $`\beta`$. For almost every $`d`$, translation of $`A`$ by almost every profinite unit gives the same function in additive Haar $`L^1`$. By continuity of translation and full support on units, this holds for all units. Differences of units exhaust $`2\widehat{\mathbb Z}`$ by choosing residues prime by prime. Thus $`A`$ and $`C`$ are constant on each parity class, up to null sets. Since $`\gamma`$ is odd, $`\lambda=0`$ for odd $`\alpha`$. By the monotonicity in §2 there is $`D\in[0,1/2]`$ such that for even $`\alpha`$,

```math
\lambda=0 \text{ on }(0,D),\qquad
\lambda=1 \text{ on }(D,1/2)
```

almost everywhere.

We first exclude $`D<1/2`$. Fix $`0<t<1/2-D`$, put $`u=1/2+t`$ and take a nonempty open interval $`I`$ with closure in

```math
(D,D+t)\cap(t,1/2)
```

if $`D>0`$, choosing $`t<D`$ then. If $`D=0`$ instead take $`I=(t/3,2t/3)`$. Use (1) on $`I`$ with $`\alpha=L\alpha'`$, $`\alpha'`$ additive Haar and $`L=2\operatorname{lcm}(1,\ldots,T)`$ for large integer $`T`$. This restriction is absolutely continuous.

Write $`(n,r)`$ for a contributing column at $`u`$, and $`M`$ for the nearest integer to $`x=n-nd+r u`$. If $`M=n`$, then only $`r=0,n`$ are possible. For $`r=0`$ the identical candidate at $`u_*`$ is absent by $`d>D`$ and (7). For $`r=n`$ we must have $`d>t`$ to be within half of $`n`$, and the identical candidate at $`u_*`$ is absent at $`d-t<D`$. Thus $`M=n\pm1`$ and $`x>1`$. In particular $`M\mid n\alpha+r\gamma`$.

The case $`r=0`$ requires $`x<n`$, $`M=n-1`$ and $`nd<u`$. This bounds $`n`$ in terms of $`I`$. Since $`x>M`$, (6) requires $`n\alpha/M`$ odd, impossible for $`T`$ large. For $`r\ge1`$ and $`M\le T`$, divisibility requires $`M\mid r`$. If $`M=n+1`$ this is impossible. If $`M=n-1`$, then $`x<n-1/2`$ requires

```math
1/2<nd-r u<(n-r)/2,
```

so $`r<n-1=M`$, again impossible.

## 5. Uniform cost on the divisible inputs

For fixed $`n`$ and almost every $`J`$, (2) gives

```math
\sum_{r=1}^{n}\rho_{nL,r}(J)
  \le\frac{n}{\psi(nL)}. \tag{8}
```

Indeed with $`g=(nL,J)`$ the individual density is at most $`g/\psi(nL)`$ and requires $`g\mid r`$. Change $`d`$ to $`x`$ at cost $`1/n`$ in the integral of (1) on $`I`$. By (8), the remaining possible contribution for each $`M>T`$ and $`n=M\pm1`$ is at most

```math
\frac{1}{\psi(nL)}
\int_{|x-M|<1/2} F(x)\,dx.
```

Two elementary bounds suffice. First, $`\psi(n)^{-1}\ll n^{1/4}`$ by using $`(1-1/p)^{-1}\le p^{1/4}`$ at all sufficiently large primes. Also

```math
\psi(L)^{-1}
  \le 2\prod_{1\le j\le T/2}(1+1/(2j))\ll\sqrt T
```

by including all odd integers through $`T`$. Second, for $`R\ge2`$ we have

```math
\sum_{R\le M<2R}\int_{|x-M|<1/2}F(x)\,dx\le 1/R. \tag{9}
```

In fact each mass equals the integral of the $`M`$-sum at $`u_*`$ by (3). Its contribution for $`r=0`$ is supported on $`d<1/(2R)`$, and for $`r=M`$ on $`d>1/2-1/(2R)`$. There are no other contributions by (6). Use $`V=1`$ on those two strips.

Consequently the integral of $`V`$ over $`I`$ with our restricted inputs is

```math
\ll \sqrt T\sum_{j\ge0}(2^jT)^{-3/4}=O(T^{-1/4}),
```

contradicting (1). This excludes $`D<1/2`$.

## 6. Only slope zero

Now $`D=1/2`$, so there is no upper-band contribution and, by (3) and (6), almost all the exterior mass is at $`M-1/2<x<M`$ with $`M\ge2`$ and $`M\mid J`$. The depth $`d`$ of its only contribution at $`u_*`$ is $`(M-x)/M<1/4`$. Thus all the omissions inside the interval have $`d<1/4`$. Equality must hold in (4) at $`u=1/4`$, so in fact almost all exterior mass has $`M-x<1/4`$. Iterating with $`u=1/8,1/16,\ldots`$ gives $`B=0`$. Since $`G=B`$, this proves the theorem.
