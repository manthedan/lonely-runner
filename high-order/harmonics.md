# Harmonic cancellation outside a set of multiples

[Main results and proof index](README.md)

## 1. Counting hypotheses

Fix $`\xi,\eta,C,K>0`$. Let $`g\le N^C`$ and $`W\subset[1,N^C]`$ be a set of at most $`N`$ positive integers. Use additive orders and residue multiplicities

```math
d_v=g/\gcd(g,v),\qquad r_v=\#\{w\in W:w\equiv v\pmod g\}.
```

Let $`\beta=2.7139795787\ldots`$ be the [lifting exponent](../modular-lifts/descent.md#1-statement-and-strategy). Assume for every $`v\in W`$ that

```math
r_v\le N^{1-\eta},\qquad
d_v>N^\xi\max\{N^2,(N/r_v)^\beta\}.\tag{1}
```

For a pair $`v,w`$ consider signed multipliers

```math
0<|a|,|b|\le KN,\qquad av-bw=kg. \tag{2}
```

Only $`k\ne0`$ will contribute to the harmonic count. For any fixed pair all solutions of the congruence in this box are on the same rational line through zero. Indeed their determinants are divisible by $`d_v`$ and have magnitude at most $`2K^2N^2<d_v`$. Thus if there are solutions, take the shortest nonzero integer vector $`(a_*,b_*)`$ on the line satisfying the congruence, with $`a_*>0`$. Every solution is an integer multiple of it by the subgroup property. It depends only on the two residue classes and the chosen box. Write

```math
H_*=\max(|a_*|,|b_*|).
```

This need not be the height of a reduced fraction.

**Harmonic estimate.** Discard $`o(N^2)`$ ordered pairs. For $`k\ne0`$ let $`F(k)`$ be the number of solutions of (2) on the remaining pairs, counting all the multipliers. Then

```math
\sum_{k\ne0}F(k)^2=o(N^4).\tag{3}
```

Both losses can be taken to be fixed powers of $`N`$ relative to their respective scales, depending only on the fixed parameters.

Use dyadic bands for $`r_v,r_w,H_*`$ among pairs admitting solutions. For a band with $`B`$ pairs let $`f(k)`$ count its solutions at $`k\ne0`$ and $`f_*=\max_{k\ne0} f(k)`$. Write $`H`$ for its lower height endpoint. It suffices to show that some $`\epsilon>0`$ satisfies

```math
B<N^{2-\epsilon}\quad\text{or}\quad (N/H) f_*<N^{2-\epsilon}\tag{4}
```

for every band for all sufficiently large $`N`$. Indeed discard bands of the first type. In each other band $`\sum_{k\ne0} f(k)\le 2KN B/H`$, so (4) bounds its squared norm by $`2K N^{2-\epsilon} B`$. The subpower number of bands gives (3) by Cauchy.

Suppose (4) fails. Work along a sequence of bands with $`B\ge N^{2-o(1)}`$ and $`(N/H) f_*\ge N^{2-o(1)}`$. Pass to limits of logarithms to base $`N`$ and write

```math
[r_v]=\rho,\quad [r_w]=\sigma,\quad [H]=1-\ell.
```

Thus $`0\le\rho,\sigma\le1-\eta`$, $`0\le\ell\le1`$ and $`f_*\ge N^{2-\ell-o(1)}`$.

## 2. The two exponent constraints

First

```math
f_*\le N^{2-\max(\rho,\sigma)+o(1)}.\tag{5}
```

Indeed at fixed nonzero $`k`$ and fixed $`v`$ there are at most $`N^{1-\sigma+o(1)}`$ residue classes of $`w`$ in the band. Each fixes $`a_*,b_*`$. The signed multiplier $`j`$ in $`(a,b)=j(a_*,b_*)`$ divides the nonzero integer $`k`$, which is polynomially bounded for a solution. Thus there are subpower many choices of $`j`$, and then $`w`$ is determined. Reverse the roles for the other bound. This also shows each fixed residue pair accounts for at most $`N^{\min(\rho,\sigma)+o(1)}`$ solutions at that $`k`$. A fixed pair of labels contributes at most once to $`f(k)`$.

Next we show

```math
\ell\le(\rho+\sigma)/2.\tag{6}
```

Suppose to the contrary that $`\ell>(\rho+\sigma)/2`$. Use all the pairs in the band, independent of the maximizing harmonic. Fix the orders

```math
D=d_v=Me,\qquad D'=d_w=Mf,\qquad
e=\gcd(D,a_*),\quad f=\gcd(D',b_*),
```

where $`M`$ is the additive order modulo $`g`$ of the common residue $`a_*v\equiv b_*w`$. This retains at least $`N^{2-o(1)}`$ pairs since the three orders divide $`g`$. Define

```math
X=v/(g/D),\qquad Z=w/(g/D').
```

The unit ratio $`Z/X`$ modulo $`M`$ has lift $`(a_*/e)/(b_*/f)`$, with both parts units. This is the [common-order reduction](../modular-boxes/orders.md#1-removing-nonunit-factors). Write $`s=[e]`$, $`t=[f]`$ and $`\mu=[M]`$.

Passing from $`v`$ modulo $`g`$ to $`X`$ modulo $`M`$ merges at most $`e`$ residue classes, and similarly at most $`f`$ for $`Z`$. Take common dyadic bands of the two resulting label multiplicities retaining $`N^{2-o(1)}`$ pairs. The two sets of distinct units used have size exponents $`u,u'`$ with

```math
u+u'\ge 2-\rho-\sigma-s-t.
```

Indeed their multiplicities are bounded by $`N^{\rho+s+o(1)},N^{\sigma+t+o(1)}`$. The retained pairs project to $`N^{u+u'-o(1)}`$ distinct pairs by the common bands. For each choose one reduced lift, with numerator and denominator exponents bounded above by

```math
p=1-\ell-s,\qquad q=1-\ell-t.
```

Consequently

```math
p+q<u+u',\qquad
\mu\ge\beta\left(1-\frac{\rho+\sigma}{2}\right)+\xi-\frac{s+t}2
  >\frac\beta2(p+q)
```

by averaging (1). Thus the [lifting theorem](../modular-lifts/descent.md#1-statement-and-strategy) supplies $`N^{u+u'-o(1)}`$ exact ratios between distinct rational representatives on each side.

For such representatives the number of exact ratios with these bounds is at most

```math
N^{(u+u'+p+q)/2+o(1)}.
```

Indeed take absolute values at cost at most two per side, and clear all denominators by a common integer. Every pair supplies an equality of products with one multiplier of size at most $`N^{p+o(1)}`$, the other at most $`N^{q+o(1)}`$. Apply Cauchy with [the integer energy estimate](../ratio-boxes/pairs.md#1-two-counting-estimates) separately on the two sides. This contradicts $`p+q<u+u'`$ and proves (6).

By (5), (6) and the supposed lower bound on $`f_*`$, we have

```math
\ell=\rho=\sigma,\qquad f_*=N^{2-\rho+o(1)}.
```

Fix one nonzero $`k`$ realizing this maximum.

## 3. Many labels per residue

Suppose $`\rho>0`$. Write $`\mathcal R,\mathcal S`$ for the first and second residue classes modulo $`g`$ in the band. There are at most $`N^{1-\rho+o(1)}`$ classes on each side. For each class pair with solutions reduce the ratio $`a_*/b_*`$ to $`A/B_0`$, choosing $`A>0`$, $`B_0`$ signed. Thus

```math
|A|,|B_0|\le N^{1-\rho+o(1)},\qquad
Av-B_0 w=kg/c
```

for a signed common multiplier $`c\mid kg`$. Fix a common $`c`$ among $`N^{2-\rho-o(1)}`$ solutions by the divisor bound, and put $`L=kg/c\ne0`$.

We may retain this many solutions on class pairs each carrying at least $`N^{\rho-o(1)}`$ solutions for the fixed $`c`$. Indeed there are at most $`N^{2-2\rho+o(1)}`$ class pairs, and we take the loss in this threshold tending to zero sufficiently slowly. In each retained class pair all first labels in its solutions are distinct, since $`v`$ determines $`w`$. Likewise all second labels in it are distinct.

At a fixed first class $`\mathcal R`$, the different values of $`B_0`$ among the retained class pairs number at most $`N^{o(1)}`$. In each pair, every difference of two distinct first labels in its solutions is divisible by $`B_0`$ since $`(A,B_0)=1`$. Thus each $`B_0`$ divides the nonzero difference at $`N^{2\rho-o(1)}`$ ordered pairs in $`\mathcal R`$. There are at most $`N^{2\rho+o(1)}`$ such ordered pairs in all, and each difference is polynomially bounded. The divisor bound proves the assertion. At a fixed second class $`\mathcal S`$, the same reasoning bounds the number of possible $`A`$ by $`N^{o(1)}`$.

Take $`\delta=(1-\rho)/3>0`$. If

```math
|B_0|/\gcd(B_0,L)>N^\delta,
```

fix $`v`$ and one of its subpower many $`B_0`$. The congruence $`Av\equiv L\bmod |B_0|`$ restricts $`A`$ to one class modulo $`|B_0|/\gcd(B_0,v)`$ when soluble. This modulus exceeds $`N^\delta`$ since $`\gcd(B_0,v)\mid L`$. Thus there are at most $`N^{1-\rho-\delta+o(1)}`$ choices of $`A`$, each fixing $`w`$. This case costs at most $`N^{2-\rho-\delta+o(1)}`$ solutions.

In the complementary case there are at most $`N^{\delta+o(1)}`$ possibilities for $`B_0`$ globally by the divisor bound on $`L`$. Fix $`w`$, then one of its subpower many $`A`$ and such a $`B_0`$. Now $`v`$ is determined, for at most $`N^{1+\delta+o(1)}`$ solutions overall. Both estimates contradict the retained count. This rules out $`\rho>0`$.

## 4. A fixed nonzero determinant

It remains that $`\rho=0`$ and $`f_*\ge N^{2-o(1)}`$. Now apply the order reduction of Section 2 to these solutions at $`k`$, using their actual multipliers $`a,b`$ in place of $`a_*,b_*`$. Again fix $`D,D',M`$, use $`e=\gcd(D,a)`$, $`f=\gcd(D',b)`$ and write $`X=v/(g/D)`$, $`Z=w/(g/D')`$. The equations are

```math
(a/e)X-(b/f)Z=k M.
```

Fix dyadic multiplicity bands of the reduced classes $`X,Z\bmod M`$, retaining at least $`N^{2-o(1)}`$ solutions. For support exponents $`u,u'`$ we have

```math
p+q=2-s-t\le u+u',\qquad
\mu\ge\beta+\xi-(s+t)/2>\beta(p+q)/2
```

with $`p=1-s`$, $`q=1-t`$. There are at most $`N^{u+u'+o(1)}`$ pairs of classes. Each carries at most $`N^{2-u-u'+o(1)}`$ solutions by the common multiplicity bands and uniqueness for a pair of labels. Restrict to pairs of classes carrying at least $`N^{2-u-u'-o(1)}`$ solutions, taking the loss sufficiently slowly vanishing. At least $`N^{u+u'-o(1)}`$ pairs of classes remain. On each, the quotient $`(a/e)/(b/f)`$ is unique since two such lifts have determinant of magnitude at most $`N^{p+q+o(1)}<M`$.

By the lifting theorem there are nonzero rational representatives $`A_v/B_v`$ and $`A_w/B_w`$ in reduced form with positive denominators, depending on the respective reduced classes, such that

```math
\frac{a/e}{b/f}=\frac{A_w B_v}{A_v B_w}
```

exactly on at least $`N^{u+u'-o(1)}`$ such class pairs. This represents at least $`N^{2-o(1)}`$ original solutions. Use two labeled copies of the vertices if the lists overlap. The representatives have polynomial height. Write

```math
T=\gcd(A_w B_v,A_v B_w)=\gcd(A_v,A_w)\gcd(B_v,B_w).
```

We may assume a single value of $`T`$ on $`N^{2-o(1)}`$ solutions. Indeed it divides both nonzero integers $`A_v B_v,A_w B_w`$. For each $`T`$, let $`n_T,n_T'`$ count vertices on the two sides at which this divisibility holds. The sums of these counts over $`T`$ are each at most $`N^{1+o(1)}`$ by the divisor bound. Values with $`n_T<N^{1-o(1)}`$ thus contribute negligibly via $`\sum n_T n_T'`$ with a sufficiently slow loss. Only subpower many values remain.

We have $`(a/e,b/f)=j(A_w B_v/T,A_v B_w/T)`$ as an ordered pair for a nonzero integer $`j`$ dividing $`kM`$. Fix $`j`$ at subpower cost too. Then the points

```math
P_v=(A_v,B_v X),\qquad P_w=(A_w,B_w Z)
```

satisfy

```math
\det(P_v,P_w)=-kMT/j\ne0
```

on $`N^{2-o(1)}`$ pairs.

Each point has subpower multiplicity. For example $`B_v`$ divides the nonzero polynomially bounded second coordinate, then $`X`$ and $`v`$ are determined. After forgetting multiplicities we still have $`N^{2-o(1)}`$ pairs of distinct points on the two sides with this same nonzero determinant. But two distinct first points can have at most one common second point. Indeed if proportional they have none, and otherwise two independent linear equations determine the second point. Cauchy on degrees therefore bounds the count by $`O(N^{3/2})`$.

This final contradiction proves (4), hence (3). The bounds are uniform in all the lists and moduli under (1) with fixed parameters, since any failure could have been used in the initial subsequence.

## 5. Allowing larger multiplicities

The estimate (3) after discarding $`o(N^2)`$ pairs still holds when the first part of (1) is replaced by

```math
R=\frac{N}{\max_{v\in W} r_v},\qquad
  \frac{\log R\ \log\log N}{\log N}\longrightarrow\infty .\tag{7}
```

The empty list needs no estimate. The losses can now be taken to be fixed powers of $`R`$ relative to the original scales.

Indeed the number of divisors of any nonzero integer of size $`N^{O(1)}`$ is $`R^{o(1)}`$. For primes larger than $`\sqrt{\log N}`$ use $`e+1\le2^e`$ and bound the total exponent at these primes by $`O(\log N/\log\log N)`$. The smaller primes cost at most $`(O(\log N))^{\sqrt{\log N}}`$ possibilities. The number of dyadic bands used above is also $`R^{o(1)}`$.

In (4) we can replace $`N^{2-\epsilon}`$ by $`N^2 R^{-\epsilon}`$. Suppose otherwise and take bands with

```math
B\ge N^2 R^{-o(1)},\qquad f_*\ge NH R^{-o(1)}.
```

With exponents relative to $`N`$, Sections 2 through 4 still force $`\rho=\sigma=\ell`$. They exclude all common values less than one, since the upper bound $`1-\eta`$ was only needed to ensure $`\delta>0`$ in Section 3. Therefore $`\rho=\sigma=\ell=1`$.

Let $`R_1,R_2`$ be $`N`$ divided by the lower multiplicity endpoints of these bands, respectively. Put $`T=\max(R_1,R_2)`$, so $`R\le T=N^{o(1)}`$. Work with exponents relative to $`T`$, passing to limits along subsequences. Put $`\alpha_i=\lim\log_T R_i`$ for $`i=1,2`$, so $`\max(\alpha_1,\alpha_2)=1`$. The proof of (5) gives

```math
NH T^{-o(1)}\le f_*\le N\min(R_1,R_2)T^{o(1)}.
```

Thus $`\theta=\lim\log_T H`$ is finite with $`\theta\le\min(\alpha_1,\alpha_2)`$.

We claim $`2\theta\ge\alpha_1+\alpha_2`$. Otherwise use the order reduction in Section 2 on the $`B`$ pairs, keeping at least $`N^2 T^{-o(1)}`$ pairs after fixing the orders and the bands for resulting multiplicities. Write $`s=\lim\log_T e`$, $`t=\lim\log_T f`$. Before reduction the multiplicities are bounded by $`2N/R_1,2N/R_2`$ and after it by $`2eN/R_1,2fN/R_2`$. Therefore the two sets of distinct units used have sizes $`T^{u+o(1)},T^{u'+o(1)}`$ with

```math
u+u'\ge\alpha_1+\alpha_2-s-t>2\theta-s-t.
```

These exponents are finite since there are at most $`R_i`$ original residue classes on side $`i`$. Common multiplicity bands again yield $`T^{u+u'-o(1)}`$ distinct residue pairs. The two multiplier bounds have exponents $`\theta-s,\theta-t`$. Since $`M=D/e>N^{2+\xi}/(2H)`$ exceeds every fixed power of $`T`$, the lifting theorem applies at size parameter $`T`$. The integer energy estimate then contradicts the last strict inequality just as in Section 2. Thus $`\theta=\alpha_1=\alpha_2=1`$.

Now $`f_*\ge NT^{1-o(1)}`$. Repeat the argument of Section 3 at a maximizing $`k`$, with $`T^{o(1)}`$ losses. First fix $`c`$ dividing $`kg`$, then keep residue pairs each supporting at least $`(N/T)T^{-o(1)}`$ solutions, retaining at least $`NT^{1-o(1)}`$ solutions in all. This is possible since there are at most $`T^2`$ class pairs. There are at most $`(N/T)T^{o(1)}`$ labels in each class. Since $`N/T`$ exceeds every fixed power of $`T`$, each retained class pair provides at least $`(N/T)^2 T^{-o(1)}`$ pairs of distinct first labels with differences divisible by $`B_0`$. Thus at each first class there are only $`T^{o(1)}`$ choices of $`B_0`$, and similarly at each second class for $`A`$.

When $`|B_0|/\gcd(B_0,L)> T^{1/3}`$, at each first label the congruence for $`A`$ with $`|A|\le T^{1+o(1)}`$ gives at most $`T^{2/3+o(1)}`$ solutions. Otherwise $`B_0`$ has at most $`T^{1/3+o(1)}`$ possibilities globally, giving that same bound per second label. This contradicts $`NT^{1-o(1)}`$ and proves the extension.

In fact, for each fixed $`\xi,C>0`$ there are constants $`A,\epsilon>0`$ with $`2\epsilon<\xi`$ such that the band assertion (4) with $`N^2 R^{-\epsilon}`$ holds whenever

```math
R\ge\exp\left(A\,\frac{\log N}{\log\log N}\right),\qquad 1\le K\le R^\epsilon,\tag{8}
```

for all sufficiently large $`N`$ under the order condition of (1). Otherwise for each positive integer $`i`$ take $`A=i`$, $`\epsilon=1/i`$ and a failure at some arbitrarily large $`N_i`$, choosing these successively increasing. Then (7) holds, $`K=R^{o(1)}`$, and the failed bands give the two initial lower bounds of this section. The argument just given still applies. Indeed $`K=N^{o(1)}`$ ensures $`2K^2N^2<d_v`$ and polynomial bounds on all nonzero $`k`$ in (2). It also ensures $`0\le\ell\le1`$ in the limit. No upper bound involving $`K`$ enters the later comparison at scale $`T`$ since the band endpoints themselves bound both multipliers of the shortest vector. This is a contradiction. Thus under (8), for each fixed $`K`$ the assertion (3) holds with fixed power losses relative to $`R`$, absorbing the logarithmic number of bands.
