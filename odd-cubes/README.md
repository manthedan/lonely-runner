# Four cycles and the lower limit for symmetric groups of odd degree

**AI-assisted preprint for independent review, 17 December 2026.** Write $`\gamma(G)`$ for the smallest size of a family of proper subgroups of $`G`$ whose conjugates cover $`G`$. We obtain

```math
\boxed{\displaystyle\liminf_{\substack{n\to\infty\\ n\ \mathrm{odd}}}\frac{\gamma(S_n)}n=\frac16.}
```

This determines the odd symmetric lower limit left in the range $`[1/12,1/6]`$ by [Eberhard and Mellon, Theorem 6.1](https://arxiv.org/pdf/2410.06999#page=18). Their even symmetric lower limit is also $`1/6`$. Thus $`\liminf_{n\to\infty}\gamma(S_n)/n=1/6`$ without a parity restriction.

## The additive result

Let $`A\subseteq\{1,\ldots,n-1\}`$ be symmetric, meaning $`A=n-A`$. A primitive cube in $`A`$ is an ordered triple of positive integers $`x,y,z`$ with $`\gcd(x,y,z,n)=1`$ and

```math
x,\ y,\ z,\ x+y,\ x+z,\ y+z,\ x+y+z\in A.
```

The sums are in the integers. Summands may repeat.

**Theorem.** Along any sequence of odd orders $`n\to\infty`$, if $`A`$ is symmetric with $`o(n^3)`$ primitive cubes, then

```math
|A|\le (2/3+o(1))n.
```

In particular every fixed positive density excess above $`2/3`$ forces a positive proportion of primitive cubes at all sufficiently large odd orders. When $`3\mid n`$ the nonmultiples of three attain $`2n/3`$ with no cube at all, since three partial sums together with zero give a repeated residue modulo three.

This proves the sharp uniform constant in [Eberhard and Mellon, Remark 5.8](https://arxiv.org/pdf/2410.06999#page=15) for odd orders. The exact maximum at each order asked for in [Problem 1.3](https://arxiv.org/pdf/2410.06999#page=3) remains a stronger question. The present argument uses oddness in §1. For the related problem of forbidding all cubes under cyclic addition, see [Ranđelović, §1](https://arxiv.org/pdf/2611.23559#page=1).

**Idea.** Fix one summand $`x`$. A primitive cube becomes an additive triple modulo $`n-x`$ with coprimality tests. Varying $`x`$ changes the modulus. We compare the links at successive choices by keeping track of the missing integers in a common set of residue classes. A matching along cycles of residues pays for a possible period in Kneser's theorem. Earlier links then restrict later ones by a sum-free condition. Counting classes gives a contradiction. [Section 7](#7-the-group-application) explains why the group application allows $`o(n^3)`$ exceptional triples.

We use [uniform removal of primitive additive triples](../archive/legacy/coprime-finite-primes/primitive-removal.md), Kneser's addition theorem and the elementary numerical estimate in [tail.py](tail.py). No removal lemma for cubes is needed. All group averages are normalized counting averages.

## 1. A finite profile lemma

Let $`G=\mathbb Z/g`$ be of odd order, let $`U`$ be its units, and let $`f:G\to[0,1]`$ be symmetric and supported in a symmetric set $`S`$. Assume that

```math
f_i+f_j+f_{i+j}\le1
  \quad\text{if }i,j,i+j\in S\text{ and }\gcd(i,j,g)=1. \tag{1}
```

For $`u\in G`$ set $`d_u(i)=(f_i+f_{i+u}-1)_+`$, and for $`\kappa\ge0`$ put

```math
D=\{u\in U:\mathbb E_i d_u(i)\le\kappa\}.
```

**Lemma 1.** Suppose $`\mathbb E f>1/3+\kappa`$. Then $`D`$ is symmetric, contains $`S\cap U`$, and is ordinary sum-free. If also $`\delta=1-|U|/g\le1/6`$, then $`|S|\le g/2`$.

For $`g=1`$ a positive mean would put the only element in $`S`$ and (1) would give $`3f_0\le1`$. For the other orders, the symmetry of $`D`$ follows by shifting the average. For $`u\in S\cap U`$, whenever $`f_i,f_{i+u}>0`$ apply (1) with difference $`u`$ to get $`d_u(i)=0`$.

Suppose $`a,b,a+b\in D`$. Write

```math
T_i=f_i+f_{i+a}+f_{i+a+b}-1,\qquad
E_i=d_a(i)+d_b(i+a)+d_{a+b}(i).
```

If one of the three values vanishes, then $`(T_i)_+\le E_i`$. Otherwise add the inequalities for the three pairs of inputs. Each difference is a unit. When a pair sum lies outside $`S`$, its $`f`$ value vanishes, and the corresponding term of $`E_i`$ covers any excess of the two input values over one. Thus

```math
f_{2i+a}+f_{2i+a+b}+f_{2i+2a+b}
  \le 3-2(T_i+1)+E_i.
```

By symmetry the left side is $`1+T_{\sigma(i)}`$ with $`\sigma(i)=-2i-2a-b`$. In both cases

```math
(T_i)_+\le E_i+\tfrac12(-T_{\sigma(i)})_+.
```

The map $`\sigma`$ is a permutation, so $`3\mathbb E f-1=\mathbb E T\le\mathbb E E_i\le3\kappa`$, a contradiction.

For the second assertion use $`\mu`$ for normalized size and put $`s=\mu S`$. The ordinary sum-free bound at odd orders is at most $`2/5`$. To see this, for an ordinary sum-free set $`V`$ project modulo the stabilizer of $`V+V`$. Its image in the quotient of order $`d`$ is sum-free because the sumset is a union of full cosets, and by Kneser's theorem the size of this image is at most $`(d+1)/3`$. For $`d=3`$ use integrality, and for $`d\ge5`$ the assertion follows immediately. Consequently $`s\le2/5+\delta<2/3`$.

Suppose $`s>1/2`$. For $`0<t<1/2`$ define

```math
X=\{i:f_i>1-t\},\qquad W=\{i:f_i>t\},
  \qquad x=\mu X,\quad w=\mu W.
```

We have $`X\subseteq W\subseteq S`$ and primitive sums in $`X+W`$ avoid $`S`$. Since $`\int_0^{1/2}(x+w)\,dt=\mathbb E f`$, some choice has $`x+w>2/3`$.

If $`X`$ contains a unit, apply Kneser's theorem to $`X+(W\cap U)`$, which avoids $`S`$. It contains zero by symmetry, so its stabilizer of index $`d`$ lies outside $`S`$. All multiples of $`d`$ are nonunits, as $`d>1`$. Therefore $`W`$ contains at most $`\delta-1/d`$ nonunits in normalized size. The period correction in Kneser's bound cancels and gives $`x+w+s\le1+\delta\le7/6`$, impossible.

Otherwise $`x\le\delta`$ and $`\mu(W\cap U)\ge w-\delta>2/3-2\delta\ge1/3`$. The ordinary quotient argument applied to $`W\cap U`$ puts it in a union of classes modulo $`d>1`$ of density at most $`(d+1)/(3d)`$. A multiple of $`d`$ in $`X`$ would translate $`W\cap U`$ to a disjoint copy inside this union, impossible. Hence $`x\le\delta-1/d`$ and

```math
x+w\le 2\delta-1/d+(d+1)/(3d)<2/3.
```

This proves Lemma 1.

## 2. A family of eligible classes

Fix a large constant $`L`$. Form the divisor

```math
M=\prod_{p\mid n,\ p\le L}p^{\min(v_p(n),5)}.
```

In what follows the constants are fixed before $`n`$ tends to infinity. On a subsequence $`M`$ is constant. Call a class $`u\bmod M`$ eligible if

```math
(u,\gcd(M,15))=1,\qquad
p^5\nmid\gcd(u,M)\text{ for all primes }p,\qquad
\sum_{p\mid\gcd(u,M)}1/p\le1/6.
```

The first condition alone has density $`U_0\ge8/15`$. In the uniform law on the classes, conditioning on the first test leaves the prime digits at $`p\ge7`$ independent and uniform.

**Lemma 2.** The eligible classes have density at least $`0.899U_0`$.

The chance of failing the prime power test is at most $`\sum_{j\ge7}j^{-5}<0.001`$. For the reciprocal sum include all primes starting at seven, each independently selected with probability $`1/p`$, which can only increase the upper tail. Condition on the selections among $`7,11,13,17,19,23`$. The remaining sum $`Z`$ has mean at most $`t=9/1000`$ by summing $`1/p^2`$ through 3000 and bounding the remainder by $`1/3000`$. Set $`r=1/6-\sum_{p\text{ selected through }23}1/p`$ and use the minimum of the applicable bounds

```math
1,\qquad t/r\quad(r>0),\qquad
  \frac{t^2}{r(r-1/24)}\quad(r>1/24)
```

for the probability of $`Z>r`$. In the last case the sum of products over ordered pairs of distinct selected tail primes is at least $`Z(Z-1/24)`$ and has mean at most $`t^2`$. Averaging the 64 bounds gives less than $`1/10`$. The [checker](tail.py) verifies all the numerical comparisons with rational arithmetic.

## 3. Choosing the links

Suppose, to the contrary, that along a sequence as in the theorem the holes $`B=[1,n-1]\setminus A`$ number at most $`(1/3-\epsilon)n`$ for a fixed $`\epsilon>0`$. Set $`\lambda=\epsilon/100`$. For $`x\in A`$, $`x\le n/2`$, put $`m=n-x`$ and

```math
Y_x=\{v\in[1,m-1]:v,m-v\in A\}
  =\{v\in[1,m-1]:v,v+x\in A\}.
```

It is symmetric modulo $`m`$. The number of ordered additive triples in $`Y_x`$ tested at the prime divisors of $`\gcd(x,n)`$ is twice the number of primitive cubes with first summand $`x`$. Indeed a nonwrapping pair gives exactly such a cube, and simultaneous negation modulo $`m`$ interchanges the wrapping and nonwrapping pairs. The output zero never occurs.

Writing $`C_n`$ for the number of ordered primitive cubes, put $`\eta_n=\sqrt{C_n/n^3}+1/n`$. Call $`x`$ good if it has at most $`\eta_n m^2`$ tested triples. Since $`m\ge n/2`$, at most $`8C_n/(\eta_n n^2)=o(n)`$ choices under consideration are not good. Apply uniform primitive removal with loss $`\lambda/6`$ per input set to obtain a symmetric $`Y'_x\subseteq Y_x`$ after deleting at most $`\lambda n`$ elements, with no triples tested at the prime divisors of $`\gcd(x,n)`$ through a fixed cutoff. Intersect the three survivors and then intersect the result with its negative. The loss is at most $`\lambda m`$. Choose $`L`$ in Section 2 at least this cutoff and at least $`1/\lambda`$. Increasing the cutoff only reduces the set of tested solutions. For every eligible good $`x`$, put $`g=\gcd(x,M)`$. The retained link has no triples tested at the primes of $`g`$. Also

```math
\gcd(n,gq)=g\qquad(q\mid m/g,\ q\le1/\lambda). \tag{2}
```

Indeed at every prime through $`L`$ the valuation of $`g`$ is the true common valuation of $`n,m`$ by eligibility and the definition of $`M`$.

Read the eligible good elements $`x\le n/2`$ in increasing order. On the first occurrence of a pair of classes $`\{x,-x\}\bmod M`$ mark both classes and remember this $`x`$ as their representative. Write $`F`$ for the marked classes, initially empty. Put $`c=11/42`$. We use uniform measure $`\mu_M`$ modulo $`M`$ and aim to bound the marked proportion by $`cU_0`$. Stop immediately after the first marking exceeding this proposed bound. Such a stopping point must exist. Otherwise the unmarked eligible classes have density at least

```math
U_0(0.899-11/42)\ge(8/15)(0.899-11/42)>1/3.
```

Among all their positive representatives below $`n`$, only $`o(n)`$ can belong to $`A`$, by symmetry and the definition of good elements. This contradicts the bound on $`B`$.

The stopped list has bounded length. Pass to a subsequence so all of its residue labels, signs chosen for representatives and all finite supports below are fixed and all normalized counts converge. Include the final representative when considering this list. For every bounded quotient used below also stabilize its availability, the residues of representatives and the exact images of the links. There are only finitely many such choices. An occupied row or lift has a point at each finite stage, even if its limiting density is zero.

## 4. The profile at each marking

At a given marking $`x`$, let $`E`$ be the eligible classes unmarked just **before** this marking. Thus $`E=-E`$ and $`\mu_M E>1/3`$. Among the integers below $`x`$ in $`E`$, all but $`o(n)`$ are holes. Write $`a_i`$ for the conditional proportion of $`E`$ over $`i\bmod g`$. Then $`a_i=a_{-i}`$. In every class $`r\bmod gq`$ lying over $`i`$ with $`q`$ as in (2), the holes below $`x`$ number at least $`xa_i/(gq)-o(n)`$. Indeed $`\gcd(M,gq)=g`$ by (2), so the Chinese remainder theorem gives this proportion on the refined class.

Let $`S`$ be the support of $`Y'_x`$ modulo $`g`$. With $`H_i`$ the number of holes in class $`i\bmod g`$ and $`C_i`$ the number of deletions from $`Y_x`$ in that class, use the limits of

```math
h_i=\frac{gH_i-xa_i}{m},\qquad
e_i=\frac{gC_i}{m},\qquad
f_i=(1-2h_i-2e_i-\lambda)_+.
```

Here $`h_i,e_i`$ are nonnegative in the limit. The symmetry of $`A`$ and $`E`$, together with $`g\mid x,n`$ and symmetry of the cleaned link, makes the profiles symmetric. We have

```math
\mathbb E h\le1/3-\epsilon,\qquad
\mathbb E e\le2\lambda,\qquad
\mathbb E f\ge1/3+2\epsilon-5\lambda>1/3+4\lambda. \tag{3}
```

The first inequality uses $`\mu_M E>1/3`$ and the second uses $`m\ge n/2`$.

**Lemma 3.** The profile $`f`$ is supported in $`S`$ and satisfies (1).

Let $`w_i`$ be the limiting density of $`Y'_x`$ within the $`i`$ row. The overlap bound gives $`w_i\ge1-2h_i-e_i`$. Indeed the holes in row $`i`$ on $`[1,m-1]`$ number at most $`H_i-xa_i/g+o(n)`$ by reflecting the removed tail, and the same estimate holds at $`-i`$. Thus $`f_i\le w_i`$.

Consider a primitive triple of occupied rows $`i,j,k`$ with $`i+j=k\bmod g`$. In the subgroup $`\mathbb Z/(m/g)`$ their sets have no solution of the sum equation, after absorbing the carry. If a profile value is zero, the other two densities sum to at most one by fixing a point in the remaining row. If $`w_i+w_j+w_k\le1+\lambda`$, (1) follows directly from the overlap bound and the subtraction of $`\lambda`$ at each positive value.

In the other case at every sufficiently large finite stage the sum of the densities still exceeds $`1+\lambda`$. Kneser's theorem gives a subgroup of index $`q\le1/\lambda`$ stabilizing the sumset of the first two sets. Use the full stabilizer and fix its index along the subsequence. The three supports over these rows in $`\mathbb Z/(gq)`$ have fixed positive sizes $`s_i,s_j,s_k`$ with

```math
s_i+s_j+s_k\le q+1.
```

Repeated rows are counted with multiplicity. In each of the three rows, say $`i`$, the $`q`$ lifts form one cycle under addition of $`n`$ by (2). Denote the full hole counts at this resolution by $`H'_r`$ and the deletion counts by $`C'_r`$. If a lift $`r`$ is missing from the link support, then

```math
H'_r+H'_{r+n}\ge (m+2xa_i)/(gq)-C'_r-o(n). \tag{4}
```

Pair $`v`$ and $`m-v`$ on $`[1,m-1]`$ with $`v`$ in this lift. The two classes are $`r,-r`$. Reflect the full holes at $`-r`$ to those at $`r+n`$. Each of the two removed tails has at least $`xa_i/(gq)-o(n)`$ holes by the refined prefix bound at $`n-r,n+r`$.

Because the row support is nonempty, the edges $`\{r,r+n\}`$ at the missing lifts form paths. There are at least $`\lceil(q-s_i)/2\rceil`$ disjoint edges by taking alternate edges. For $`q=2`$ one missing lift gives one edge as well. Sum (4) on these edges, using the refined prefix bound at unmatched vertices, to get

```math
2h_i+2e_i\ge 2\lceil(q-s_i)/2\rceil/q.
```

Over the three rows the ceilings sum to at least $`q`$, since their arguments sum to at least $`(2q-1)/2`$. As we only need this case when the three $`f`$ values are positive, this proves (1).

By (3) apply Lemma 1 with $`\kappa=4\lambda`$. Eligibility gives $`\delta\le1/6`$ by the union bound. We have proved at every marking that

```math
|S|\le g/2,\qquad D\text{ is symmetric and ordinary sum-free}. \tag{5}
```

Also $`g\ne1`$, and $`g`$ has no prime factor below seven. The ordinary quotient argument in Section 1 gives $`|D|/g\le4/11`$. Indeed a nontrivial quotient has order seven or at least eleven, and at seven one uses integrality.

## 5. Earlier markings restrict the later ones

**Lemma 4.** At a marking $`x`$, every earlier representative $`y`$ with $`\gcd(y,g)=1`$ satisfies $`y\bmod g\in D`$ for the current profile.

Put $`d=\gcd(y,M)`$, so $`d,g`$ are coprime and $`gd\mid M`$. Let $`S_y`$ denote the support of $`Y'_y`$ modulo $`d`$ at the earlier marking. By (5) it occupies at most half the rows. Work in classes $`r\bmod gd`$. Write $`a'_r`$ for the conditional proportion of the **current** $`E`$ in the class $`r`$. Let $`H'_r`$ count all holes there and let $`C'_r`$ count the deletions from the earlier link $`Y_y`$ there. Put

```math
h'_r=(gdH'_r-xa'_r)/m.
```

These values are nonnegative in the limit and average to $`h_i`$ over $`r\equiv i\bmod g`$.

If $`r\bmod d\notin S_y`$, count pairs $`v,v+y`$ for $`1\le v<n-y`$ in the class $`v\equiv r\bmod gd`$. Every pair has a hole except for at most $`C'_r`$ pairs. The first class misses a tail of length $`y`$ from its full count, and the second misses a prefix of that length. Both contribute at least the respective baseline from $`E`$, by reflection and by $`E=-E`$.

For $`1\le v<x-y`$ the number of pairs with **both** entries holes is at least

```math
\frac{x-y}{gd}(a'_r+a'_{r+y}-1)-o(n).
```

In fact, among these pairs the two conditions $`v\in E`$ and $`v+y\in E`$ have the indicated marginal proportions, and both entries lie below $`x`$. Their simultaneous occurrence forces both holes outside $`o(n)`$ exceptions. Counting these double contributions gives

```math
\begin{aligned}
  H'_r+H'_{r+y}
  &\ge \frac{n-y+y(a'_r+a'_{r+y})+(x-y)(a'_r+a'_{r+y}-1)}{gd}
    -C'_r-o(n)\\
  &=\frac{m+x(a'_r+a'_{r+y})}{gd}-C'_r-o(n).
\end{aligned}
```

Thus $`h'_r+h'_{r+y}\ge1-gdC'_r/m-o(1)`$. For each $`i\bmod g`$ sum this over the missing lifts above $`i`$ and use nonnegativity elsewhere. At least half the lifts are missing by coprimality and (5). With $`C_i`$ now counting all deletions from $`Y_y`$ in class $`i\bmod g`$, this gives

```math
h_i+h_{i+y}\ge\tfrac12-gC_i/m-o(1).
```

When both $`f_i`$ and $`f_{i+y}`$ are positive, this bounds $`d_y(i)`$ by $`2gC_i/m+o(1)`$, and otherwise $`d_y(i)=0`$. Its limiting mean is at most $`4\lambda`$ by the total deletion bound and $`m\ge n/2`$. This proves Lemma 4.

## 6. Counting the marked classes

Choose the last representative in the stopped list. Its own marked classes share a prime with its divisor $`g`$. Every earlier marked class either shares a prime with $`g`$, or belongs modulo $`g`$ to the set $`D`$ of that representative by Lemma 4 and symmetry. Set aside the first group, including the last representative's classes. Retain only the second group and choose its last representative. Repeat until no classes remain.

The divisors chosen at different stages are pairwise coprime because each retained class is a unit modulo every earlier chosen divisor. They all avoid three and five. At each stage the proportion sharing a prime with the chosen divisor is at most $`1/6`$, and the proportion in its $`D`$ is at most $`4/11`$. By the Chinese remainder theorem these tests on the different chosen divisors are independent under uniform sampling modulo $`M`$, even conditional on avoiding three and five. Thus the total measure of all marked classes is at most

```math
U_0\sum_{j\ge0}(4/11)^j/6=(11/42)U_0.
```

This contradicts the stopping rule and proves the theorem.

## 7. The group application

We give the counting argument for $`G=S_n`$ at odd $`n`$. It works also for $`G=A_n`$ at even $`n`$, with the corresponding cube bound as input. A normal covering consists of proper subgroups whose conjugates cover $`G`$, and $`\gamma(G)`$ is its minimum possible size. Enlarge the members of a minimum covering to maximal subgroups. Record in $`K`$ the two complementary orbit sizes of each intransitive subgroup. Indeed such a maximal subgroup equals the intersection with $`G`$ of a set stabilizer in $`S_n`$. Put $`X=\{1,\ldots,n-1\}\setminus K`$. Then $`X`$ is symmetric and

```math
\gamma(G)\ge (n-1-|X|)/2.
```

A primitive cube in $`X`$ supplies an ordered four-part composition $`(x,y,z,n-x-y-z)`$ with relatively prime parts. All nonempty proper subsums lie in $`X`$ by symmetry. Thus a permutation of that type avoids every selected intransitive subgroup and its conjugates. Its sign is $`(-1)^{n-4}`$, so it belongs to $`G`$ and, in the symmetric case, lies outside $`A_n`$.

There are only $`O(n^2\tau(n))`$ primitive ordered compositions with four parts that can be covered by any imprimitive transitive subgroup. Indeed [Eberhard and Mellon, Lemma 3.1](https://arxiv.org/pdf/2410.06999#page=7) gives a partition of the four parts into $`l=2`$ or $`3`$ cells, a block size $`b\mid n`$, and positive integers $`d_i`$ summing to $`n/b`$, with the parts of cell $`i`$ divisible by $`d_i`$ and summing to $`b d_i`$. For fixed partition and $`b`$ there are at most $`(n/b)^{l-1}`$ choices of the $`d_i`$ and at most $`b^{4-l}`$ ordered splittings inside the cells, after division by the respective $`d_i`$. Their product is at most $`n^2`$.

For primitive transitive subgroups other than $`A_n,S_n`$, [their Lemma 3.2, cases 6–10](https://arxiv.org/pdf/2410.06999#page=8) gives only $`O(n^2)`$ further ordered types for $`n>36`$. Cases 6–8 have a part equal to one. Case 9 has at most $`n`$ choices for the two parameters at a fixed square degree. In case 10 one can count just the types having a repeated part. Permuting the entries costs a bounded factor. The number of primitive cubes is therefore $`O(n^2\tau(n))=o(n^3)`$, since the number $`\tau(n)`$ of divisors is at most $`2\sqrt n`$. The cube bound at odd orders gives $`|X|\le(2/3+o(1))n`$, hence

```math
\gamma(S_n)\ge n/6-o(n)\qquad(n\ \mathrm{odd}).
```

For the reverse liminf inequality, [Eberhard and Mellon, Proposition 2.5](https://arxiv.org/pdf/2410.06999#page=6) gives an upper bound $`n/6+\phi(n)/2+\omega(n)+1`$ when $`3\mid n`$, where $`\omega(n)`$ counts distinct prime factors. Apply this along products of the first odd primes. Then $`\omega(n)/n`$ and $`\phi(n)/n`$ both tend to zero, as in [their Theorem 6.1](https://arxiv.org/pdf/2410.06999#page=19). This proves the asserted lower limit. $`\square`$

## Checks

The [short exact calculation](tail.py) verifies the numerical estimates in §2 and the stopping margin in §3. Run `python3 -IB tail.py` in this directory. The remaining reasoning is a written proof.
