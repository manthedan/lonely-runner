# A quantitative inverse theorem for almost sum-free sets

**AI-assisted preprint for independent review, 16 December 2026.**
We give a bound on the distance to a sum-free interval in a cyclic
quotient of a finite abelian group. The bound is linear in the
density deficit and in the square root of the density of Schur
triples. Its constants are independent of the group. We give examples
for both orders of error.

The theorem applies to ordinary Schur triples. The
[application to coprime sums](collisions.md) uses a separate
estimate for triples concentrated inside one subgroup of prime index.
The [three-set theorem](supersaturation.md) gives a sharp count of triples just above the threshold, including the single-set case. The three papers share the popular sumset lemma in Section 2. There is no proof-assistant verification.

## 1. Statement

Let $`G`$ be a nontrivial finite abelian group with normalized counting
measure $`\mu`$. Write $`\lambda=1/l`$ for the least prime divisor $`l`$
of $`|G|`$ that is two modulo three, or zero if there is none. Put

```math
\begin{gathered}
B=(1+\lambda)/3,\qquad A\subseteq G,\qquad \alpha=\mu(A),\\
\kappa=(B-\alpha)_+,\qquad
\tau=\Pr_{x,y\in G}[x,y,x+y\in A].
\end{gathered}
```

The two inputs are independent and uniform. For $`m>1`$ write

```math
I_m=\{j\bmod m:m/3\le j<2m/3\},
```

with residues in $`[0,m)`$. This is a sum-free set. We allow reflection
by changing the sign of the quotient map.

**Theorem 1.** Suppose

```math
w=\sqrt{10^7\tau}+10^4\kappa\le1.
```

There is a surjective homomorphism $`j:G\to\mathbf Z/m`$ with
$`m>1`$ such that

```math
\mu(A\triangle j^{-1}(I_m))\le0.055w.
```

If $`3\nmid |G|`$, the bound is $`0.032w`$, and the one-sided bound
$`\mu(j^{-1}(I_m)\setminus A)\le0.016w`$ holds as well.

**Theorem 2.** For $`\lambda>0`$, assume
$`\tau\le\lambda^2/20`$ and $`\kappa\le\lambda/20`$, with no condition
on $`w`$. There is a prime quotient as in Theorem 1 with
$`l\le m<2l`$ and

```math
\mu(A\setminus j^{-1}(I_m))\le4.02\tau/\lambda,\qquad
\mu(j^{-1}(I_m)\setminus A)\le\kappa+4.02\tau/\lambda.
```

The comparison density $`B`$ is the ordinary sum-free maximum except
when all prime divisors are one modulo three. In that case the
maximum density is $`1/3-1/(3e)`$ where $`e`$ is the exponent of the
group. See [Diananda and Yap](https://projecteuclid.org/journals/proceedings-of-the-japan-academy/volume-45/issue-1/Maximal-sum-free-sets-of-elements-of-finite-groups/10.3792/pja/1195520891.pdf)
and [Green and Ruzsa, Theorem 1.5](https://arxiv.org/abs/math/0307142).
For structure at and near maximum size in groups of the latter
type see [Balasubramanian, Prakash and Ramana](https://arxiv.org/abs/0711.4317).
On counting and estimates for almost sum-free sets see also
[Balasubramanian and Prakash](https://arxiv.org/abs/math/0507259).

The special direction and the initial use of a translated pair
follow [Green and Ruzsa, §7](https://arxiv.org/pdf/math/0307142#page=14).
The use of the two extreme translates is also motivated by the
restricted sumset arguments of
[Shao and Xu, §4](https://arxiv.org/pdf/1711.11060#page=6).
Our argument uses the symmetry and parity of the central vacancies
to control the order of the quotient. It then uses a first harmonic
on both copies of the exterior set. The finite quotient of order
divisible by three requires separate treatment at its two endpoints.

### Examples for the two errors

* Let $`G=\mathbf Z/7^a`$, $`7^a=3k+1`$, and take $`A=[k,2k+1]`$.
  Then $`\kappa=0`$ and $`\tau=6/|G|^2`$. The only sums in range
  before reduction or after one reduction come from the pairs
  $`k,k`$ and $`k,k+1`$ and their orders and negatives. Every candidate
  interval inverse image has size at most $`k`$, so the distance is
  at least $`2/|G|`$.
* In $`G=(\mathbf Z/3)^a`$, remove a positive mass $`\kappa`$ from a
  nonzero coset of a subgroup of index three. Then $`\tau=0`$ and
  every candidate interval inverse image has mass $`1/3`$, so
  the distance is at least $`\kappa`$.

These examples give the orders $`\sqrt\tau`$ and $`\kappa`$ as the two
parameters tend to zero.

## 2. Popular sums and the proof of Theorem 2

We record the part of
[Grynkiewicz and Wang, Theorem 1.8 and Proposition 2.1](https://arxiv.org/pdf/2601.17922#page=4)
used below and in the companion paper. For sets $`Y,P`$ in a finite
abelian group, write $`b,s`$ for their densities,
$`R(z)=\mu(\{h\in P:z-h\in Y\})`$ and let $`T=t|G|`$ be an integer
at least two and at most $`\min(|Y|,|P|)`$. If

```math
\int\min(t,R)< t(b+s)-4t^2/3,
```

put $`Q=\{z:R(z)\ge t\}`$ and let $`H`$ be its stabilizer,
$`g=\mu(H)`$. Then there are subsets $`Y'\subseteq Y`$, $`P'\subseteq P`$
with

```math
\begin{gathered}
Q=Y'+P',\qquad Y'=(Y'+H)\cap Y,\quad P'=(P'+H)\cap P,\\
y=\mu(Y'+H),\qquad z=\mu(P'+H),\qquad
\ell=\mu(Y\setminus Y')+\mu(P\setminus P')<t,\\
\rho=y+z-b-s+\ell<g-t,\\
\int\min(t,R)\ \ge\ t(b+s)-t^2-(t-\ell)(g-\rho-t)
\ \ge\ t(b+s-g).
\end{gathered} \tag{1}
```

Indeed take the enlarged subsets of their Proposition 2.1. The
strict inequality on $`\rho`$ follows also from the displayed lower
bound and the strict upper bound. In particular, our stronger hypothesis on the truncated integral implies theirs. Their theorem bounds the number of discarded elements, and their proposition permits taking all elements in each retained coset.

Write $`r(x)=\mu(A\cap(A-x))`$, so $`\int_A r=\tau`$.
For Theorem 2 choose an integral threshold with
$`0.249\lambda\le t\le0.25\lambda`$. To ensure such a choice we
may first pass to $`G\times\mathbf Z/7^j`$ with $`j`$ large, using
inverse images. The prime quotient obtained below has order two
modulo three and therefore factors through the original group.

Apply (1) to $`A,-A`$. Here $`R=r`$ and

```math
\int\min(t,r)\le t(1-\alpha)+\tau < t(2\alpha-4t/3)
```

since $`3\alpha-1\ge0.85\lambda`$ and $`\tau/t<0.201\lambda`$.
In particular $`g\ge 3\alpha-1-\tau/t>0.64\lambda`$.
Each coset occupied by either trimmed subset contains more than
$`t`$ of the ambient mass in that subset, since $`g-\rho>t`$. Thus
the two saturated sets $`Y'+H`$ and $`-P'+H`$ agree. Otherwise one
subset would miss more than $`t`$ from its parent. Denote this
common set by $`C`$. By (1) we have $`Y'=-P'=A\cap C`$. Each of its
occupied cosets contains at least $`g-\rho/2>g/2`$ from $`A`$. Since
$`\mu(A\cap Q)\le\tau/t<0.201\lambda`$, we have $`C\cap Q=\varnothing`$.
But $`Q=C-C`$, so $`C`$ is sum-free.

Write $`m=|G/H|`$ and $`c`$ for the number of occupied cosets. Then
$`c/m\ge\alpha-t/2>1/3`$. The difference set has trivial stabilizer
in this quotient, so by [Kneser's theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf)
we have $`3c\le m+1`$. Hence $`m`$ is two modulo three and $`c=(m+1)/3`$.
The bound $`m<2l`$ forces $`m`$ to be prime. Its sumset has size
$`2c-1`$ by [Cauchy–Davenport](https://isa-afp.org/entries/Cauchy_Davenport_Vosper.html) and disjointness, and is the complement
of the quotient set. For $`m\ge5`$ equality in Cauchy–Davenport
(Vosper's theorem) makes the quotient set an arithmetic progression,
since $`2c-1\le m-2`$. Its field mean agrees with that of its complement,
which in turn is twice its mean by the sum progression. Thus after
dilation the quotient set is $`I_m`$. For $`m=2`$ it consists of the
nonzero point, as required.

The same cardinality count gives $`Q=G\setminus C`$. Consequently
$`\mu(A\setminus C)\le\tau/t\le4.02\tau/\lambda`$. Since
$`\mu(C)\le B`$ this proves Theorem 2.

For clarity on numerical estimates below, all decimals are exact
rational bounds. The elementary trigonometric checks can use
$`3.141592<\pi<3.141593`$ and
$`1.73205<\sqrt3<1.732051`$. After reducing arguments to
$`[0,\pi]`$, the cosine Taylor polynomials of degrees 18 and 20
give lower and upper bounds. The sine polynomials of degrees 19
and 21 do the same.

## 3. A special direction and a sector with few points

We prove Theorem 1. Under its hypotheses, if Theorem 2 applies
we are done, since
$`4.02\tau/\lambda\le (4.02/\sqrt{20})\sqrt\tau`$.
Hence we may suppose

```math
\lambda\le0.002w. \tag{2}
```

Indeed either $`\lambda=0`$ or one of $`\sqrt{20\tau},20\kappa`$
is greater than $`\lambda`$. In particular the group is odd.
We may take $`w>0`$, since the argument works with any positive
upper bound at most one for $`w`$. In the zero case then pass to a
constant subsequence of quotient maps as the bound tends to zero.

Throughout the proof use the constants

```math
t=0.00025w,\qquad e=0.0004w.
```

Call a point of $`A`$ good if $`r(x)\le t`$. By Markov's inequality
and the definition of $`w`$,

```math
\mu(\{\text{points of }A\text{ not good}\})
  +\kappa\le \tau/t+\kappa\le e. \tag{3}
```

For the last step put $`q=\sqrt{10^7\tau}`$. Then $`\tau/t=0.0004q^2/w`$
and $`\kappa=0.0001(w-q)`$.

Choose a character minimizing the real part of the normalized
Fourier coefficient of $`1_A`$. Write the character in the form
$`x\mapsto\exp(2\pi i j(x)/m)`$, with $`j:G\to\mathbf Z/m`$ surjective.
The negative of the minimum real part satisfies

```math
F=-\int_A\cos(2\pi j(x)/m)\,dx
\ \ge\ \frac{\alpha^3-\tau}{\alpha(1-\alpha)}
\ >\ 0.1665. \tag{4}
```

Indeed $`\tau`$ is the sum over characters of their squared Fourier
magnitudes times the real parts. The trivial character contributes
$`\alpha^3`$, and Parseval gives $`\alpha-\alpha^2`$ for the sum of
the squared magnitudes elsewhere. We have
$`1/3-0.0001w\le\alpha<0.51`$ by $`\tau\ge\alpha(2\alpha-1)`$.
These bounds give the last inequality. The character is nontrivial.

First suppose $`m>3`$. We claim that no good point has representative
of absolute value at most $`m/6`$. Otherwise let $`x`$ be such a point,
with representative $`c`$. Integrate
$`-\cos(2\pi(j(y)+c/2)/m)`$ against $`1_A(y)+1_A(y+x)`$.
Subtracting the constant $`-1/2`$ from the test function and bounding
the result by its positive part gives

```math
2F\cos(\pi c/m)
  \le -\alpha+\frac1m\sum_{i\bmod m}
(1/2-\cos(2\pi(i+c/2)/m))_+ +\frac32t. \tag{5}
```

The last term counts the possible second copy on the overlap.

The sum with its factor $`1/m`$ is at most

```math
1/3+\sqrt3/(2\pi)+\pi^2/(6m^2).
```

Indeed the function $`f(u)=(1/2-\cos(2\pi u))_+`$ has integral
$`1/3+\sqrt3/(2\pi)`$ over a period and $`f(u)+2\pi^2u^2`$ is convex.
Apply the midpoint inequality on cells of length $`1/m`$ around
each sample and integrate the quadratic error. For $`m\ge13`$
the right side of (5) is below $`0.286`$. By (2), the only
remaining orders greater than three are $`7,9`$. Direct substitution
gives averages below $`0.615`$ for either grid shift (zero or a half)
at both orders, again sufficient. The left of (5) exceeds $`0.288`$
by (4), proving the claim.

If $`m=3`$, write $`a_0=\mu(A\cap j^{-1}(0))`$. Then
$`F=\alpha/2-3a_0/2`$, so the first inequality in (4) gives

```math
a_0\le\frac{\alpha(1-3\alpha)}{3(1-\alpha)}
  +\frac{2\tau}{3\alpha(1-\alpha)}
  \le\kappa/2+3.1\tau\le0.00006w. \tag{6}
```

We return to this case in §7.

## 4. Two extreme translates and the central vacancies

Let $`m>3`$. In the following table $`I`$ is the open middle third,
$`O`$ is the lower exterior interval under consideration, and
$`\theta=m/3-2k`$.

```math
\begin{array}{c|c|c|c}
  m&I&O&\theta\\\hline
  6k+1&[2k+1,4k]&[k+1,2k]&1/3\\
  6k-1&[2k,4k-1]&[k,2k-1]&-1/3\\
  6k+3&[2k+2,4k+1]&[k+1,2k]&1
\end{array}
```

By §3 the only possible good labels outside $`I`$ are in $`O,-O`$
and, for $`3\mid m`$, the endpoints $`\pm m/3`$.

Let $`X`$ be the good points over $`O`$ and $`V`$ the negatives of the
good points over $`-O`$. For $`i\in O`$ let $`f_i`$ be the average of
the relative masses of $`X,V`$ over $`i`$, and put $`f_i=0`$ elsewhere.
For $`j'\in I`$ let $`H_{j'}`$ be the average of the two relative
vacancies of $`A`$ over $`j',-j'`$. In particular $`H_{j'}=H_{-j'}`$.
Use the notation

```math
u=1/m,\qquad f=u\sum_{i\in O}f_i,\qquad
d=u\sum_{j'\in I}H_{j'}.
```

The target of §§4–6 is

```math
d\le0.0155w. \tag{7}
```

If $`3\mid m`$, put $`p_E=\mu(A\cap j^{-1}(\{\pm m/3\}))`$.
We use two cases.

* Case A covers $`3\nmid m`$, and also $`3\mid m`$ when neither endpoint
  carries a good point. Then (3) and $`|I|/m=1/3-\theta u`$ give
  the first bound below.
* Case B covers $`3\mid m`$ when an endpoint carries a good point.
  Translation by such a point pairs one endpoint fiber to the
  other, giving $`p_E\le u+t`$. Thus (3) gives the second bound below.

In the two cases we have

```math
\begin{array}{ll}
  d\le2f+e-\theta u-\lambda/3 &\text{in Case A},\\
  d\le2f+e+p_E-u\le 2f+e+t &\text{in Case B}.
\end{array} \tag{8}
```

In Case A the quantity $`\theta u+\lambda/3`$ is nonnegative,
since $`m`$ two modulo three implies $`u\le\lambda`$.

Suppose $`d>0.0155w`$, so $`X\cup V`$ is nonempty. Let $`a`$ be its
smallest label in $`O`$. In Case A take $`b`$ to be its largest
label. In Case B take $`b=m/3`$. In both cases for $`c=a,b`$,

```math
u\sum_{i\in O}(f_i-H_{i+c})_+\le t/2. \tag{9}
```

In this and subsequent displays, a term with $`f_i=0`$ in an expression
of this form is understood as zero. To prove (9), take an actual
point $`z`$ at $`c`$ in $`X\cup V`$, or a good endpoint point or its
negative in Case B. We have $`r(z)\le t`$ by evenness. Translating $`X`$
by $`z`$ and $`-V`$ by $`-z`$ lands over $`I`$. The number of hits on $`A`$
is at most $`t|G|`$ in total, since in the count for $`r(z)`$ the
starting points are respectively over $`O`$ and $`I`$. Apply the
elementary intersection bound in each fiber and average the signs.

Put $`U_c(j')=f_{j'-c}`$ on $`I`$. The symmetric envelope

```math
B(j')=\max(U_a(j'),U_b(j'),U_a(-j'),U_b(-j'))
```

has integral $`u\sum B(j')\ge 2f`$. At any positive level, the
two translates of the level set of $`f_i`$ overlap in at most one
position, namely $`a+b`$. This holds also if $`a=b`$, since then only
one position is occupied. The symmetric union has even cardinality, since the order is odd and the middle interval omits zero. It therefore
contains at least twice as many positions as the original
level set. Integration proves the assertion. It follows by (9)
that $`d\ge2f-2t`$. In Case B the two translates are disjoint,
since the label $`b`$ itself is beyond the support. Thus $`d\ge2f-t`$
in this case. The same conclusions hold without $`d>0.0155w`$,
since $`f=0`$ needs no proof.

Put $`W=U_a+U_b`$ on $`I`$, and define

```math
P=u\sum_{j'}(W(j')-H_{j'})_+,\qquad
N=u\sum_{j'}(H_{j'}-W(j'))_+.
```

By (8), (9) and the bound on the overlap,

```math
\begin{array}{c|c|c}
  &P&N\\\hline
  \text{A}&\le t+u &\le e+t+(1-\theta)u-\lambda/3\\
  \text{B}&\le t &\le e+2t
\end{array} \tag{10}
```

In Case A, $`\theta u+\lambda/3\le e+2t`$. Thus for
$`\theta=1/3,1`$ respectively, $`u\le 0.0027w,0.0009w`$.
For $`\theta=-1/3`$ use (2) to get $`u\le\lambda\le0.002w`$.
In particular throughout Case A,

```math
u\le0.0027w,\qquad N\le0.00265w. \tag{11}
```

In Case B the lower bound $`d\ge2f-t`$ also gives
$`p_E\ge u-e-t`$, by (8).

## 5. The extent of the exterior set

Still assume $`d>0.0155w`$. Define

```math
r_0=2k-a,\qquad s_0=2k-b,\qquad
M=6(r_0+\theta)u,\qquad v=6(s_0+\theta)u.
```

Thus $`0\le v\le M<1`$, with $`v=0`$ in Case B.
Let $`J`$ be the largest label in $`I`$. Translation by the point
over $`a`$ gives $`r_0`$ pairs of labels in $`I`$ at distance $`a`$,
with one entry in each of its two end segments of length $`r_0`$.
These segments are disjoint since $`r_0\le k`$. At most $`t|G|`$
actual pairs hit $`A`$ at both ends, so

```math
r_0u-t\le 2u\sum_{0\le i<r_0} H_{J-i}\le d. \tag{12}
```

### Case A

Using (8) gives

```math
f\ge M/12-(e+t)/2. \tag{13}
```

Let $`h=(3\theta-1)/2`$, so $`J=4k+h`$. In the indexing $`J-i`$, the
support of $`W`$ lies between $`2s_0+h`$ and $`2r_0+h`$. Since $`H`$ is
symmetric, we can use that support, and separately its reflection,
to get

```math
\begin{aligned}
  r_0u-t&\le2u(r_0-2s_0-h)_+ +2N,\\
  r_0u-t&\le2u(3r_0-2k+1+h)_+ +2N.
\end{aligned}
```

Here $`r_0u>t+2N`$. Indeed $`0.0155w<d\le2(r_0+1)u+e`$,
and we can use the simultaneous bounds from (10). At $`\theta=1/3`$,
$`u\le0.0027w`$, $`N\le0.00245w`$ and
$`d\le2(r_0+1)u+e-u/3`$. At $`\theta=1`$ use
$`u\le0.0009w`$, $`N\le0.00065w`$. At $`\theta=-1/3`$ use
$`u\le0.002w`$, $`N\le0.00265w`$. In each case $`r_0u\le t+2N`$
would give $`d\le0.0155w`$.

We can therefore remove both positive parts. With
$`D=6t+12N+6u<0.06`$ we conclude

```math
5M\ge4-D,\qquad 4v\le M+D,\qquad
0.788<M<1,\qquad 0<v<(M+0.06)/4. \tag{14}
```

### Case B

Write $`b=m/3=2k+1`$ and $`r'=b-a=r_0+1`$. Apply the pair
argument of (12) to the closed interval $`[b,2b]`$ this time.
There are $`r'+1`$ pairs. The two endpoints together have vacancy
$`2u-p_E\le u+e+t`$ by §4. The two segments of remaining entries
in $`I`$ have length $`r'\le k`$ each. Hence

```math
r'u-e-2t\le 2u\sum_{0\le i<r'} H_{J-i}\le d,\qquad
f\ge M/12-(2e+3t)/2 \tag{15}
```

by (8). In this case $`M=6r'u`$. In the same indexing as above the
support of $`W`$ lies between $`0`$ and $`2r'-1`$. Applying its reflection
to (15) gives

```math
r'u-e-2t\le2u(3r'-b+1)_+ +2N.
```

Here $`r'u>e+2t+2N`$ since $`0.0155w<d\le2r'u+e+t`$ and
$`N\le e+2t`$. Thus

```math
5M\ge4-12u-6e-12t-12N.
```

For $`m\ge21`$ this implies $`M>2/3`$. For $`m=9,15`$ use in addition
that $`r'`$ is a positive integer. These are all remaining odd
multiples of three greater than three, so

```math
2/3\le M<1,\qquad v=0. \tag{16}
```

## 6. A first harmonic on the two copies

Use the coordinates

```math
z_i=6(1/3-i/m),\qquad y_{j'}=6(2/3-j'/m),\qquad
\omega=\pi/3.
```

Thus $`v\le z_i\le M`$ on the support of $`f_i`$, and its two
copies in $`W`$ occur at $`y_{i+a}=z_i+M`$ and $`y_{i+b}=z_i+v`$.
Put

```math
C(y)=\cos(\omega(y-1))+L\sin(\omega(y-1)).
```

The sine term integrates to zero against $`H`$ by reflection.

The complete open interval $`I`$ contributes to $`F`$ the quantity
$`F_0=\sin(2\pi k/m)/(m\sin(\pi/m))`$. In Case A this is at most
$`0.2762`$ since

```math
\sin(2\pi k/m)\le\sqrt3/2+\pi u/6,\qquad
\sin(\pi u)\ge\pi u-(\pi u)^3/6
```

and (11) holds. In Case B we count also one complete endpoint.
Then $`F_0+u/2=(\sqrt3/(2m))\cot(\pi/m)\le\sqrt3/(2\pi)<0.276`$.
At most $`t/2`$ extra is needed since $`p_E\le u+t`$.
All points of $`A`$ outside $`I`$ have cosine at least $`-1/2`$,
so the contribution of those not good and not already counted
is at most $`e/2`$.

Set

```math
\beta=\omega(1+(M+v)/2),\qquad E=\omega(M-v)/2,\qquad
R=\omega(M+v-1),\qquad
L=\frac{(\cos\beta+\cos E)\tan R-\sin\beta}{\cos E}.
```

For $`v\le z\le M`$ the combined cost satisfies

```math
\begin{aligned}
  J_*(z)&=2\cos(\omega(2-z))+C(z+M)+C(z+v)\\
  &=\frac{2(\cos\beta+\cos E)}{\cos R}
    \cos(\omega(z-(M+v)/2))\\
  &\ge 4Q,\\
  Q&=\cos\big(\pi(1+M)/6\big)\cos\big(\pi(1+v)/6\big)
    \cos\big(\pi(M-v)/6\big).
\end{aligned} \tag{17}
```

The identity follows by expanding around $`\omega(z+(M+v)/2-1)`$.
The inequality uses $`\cos R\le1`$ and the cosine addition formula.

In Case A, (14) gives $`|\cos\beta|<0.14`$, $`|R|<0.278`$,
$`|\tan R|<0.286`$ and $`\cos E\ge\sqrt3/2`$. Hence $`|L|<1.55`$ and
$`-0.85<C(y)<1.85`$ on $`0\le y\le2`$. On the closed trapezoid
given by (14),

```math
Q<0.6,\qquad MQ/3>0.119. \tag{18}
```

The first inequality follows from $`M\ge0.788`$. For the second,
$`\log(MQ)`$ is concave, so it suffices to check the vertices.
At $`M=0.788`$ and respectively $`v=0,(M+0.06)/4`$, the lower bounds
on $`MQ/3`$ are $`0.1235,0.1197`$. At $`M=1`$ they are $`0.1249,0.1218`$.
For example these decimal inequalities follow by replacing $`\pi`$
in each cosine by $`3.141593`$ and using the Taylor polynomial through
degree ten as a lower bound.

Now (10), (11), (13) and (17)–(18) give

```math
\begin{aligned}
  F &\le F_0+e/2-2u\sum_i f_i\cos(\omega(2-z_i))
    -u\sum_{j'}H_{j'} C(y_{j'})\\
  &\le 0.2762+e/2+1.85P+0.85N-u\sum_i f_iJ_*(z_i)\\
  &\le 0.2762+e/2+1.85(t+u)+0.85N-4Qf\\
  &\le 0.2762+0.0002+1.85(0.00295)+0.85(0.00265)
    -0.119+1.2(0.00065)\\
  &<0.1665.
\end{aligned}
```

This contradicts (4).

In Case B use (16), which gives $`|\cos\beta|<0.18`$, $`|R|\le\pi/9`$,
$`|\tan R|<0.365`$. Thus $`|L|<1.7`$ and $`-1<C(y)<2`$. The same
logarithmic concavity with $`v=0`$ and $`M\in[2/3,1]`$ gives
$`MQ/3>0.115`$, and $`Q<0.6`$. Thus (10), (15) and (17) give

```math
\begin{aligned}
  F&\le0.276+(e+t)/2+2P+N-4Qf\\
  &\le0.276+0.000325+2(0.00025)+0.0009-0.115
    +1.2(0.00155)<0.1665,
\end{aligned}
```

again a contradiction. This proves (7).

## 7. Endpoints and conclusion

For $`m>3`$, (3), (7) and $`2f\le d+2t`$ give

```math
d+\mu\big(A\setminus j^{-1}(I\cup E_m)\big)
  \le 2d+2t+e\le0.032w,
```

where $`E_m`$ consists of the two endpoint labels if $`3\mid m`$
and is empty otherwise. If there are no endpoint labels, this proves
the result. For $`m=3`$ the same inequality follows directly from
(6), since the open interval $`I`$ is empty.

Let $`3\mid m`$. We must choose one endpoint fiber to be present
and the other absent. For $`u\le0.01w`$ this costs at most
$`2u\le0.02w`$, which suffices. Otherwise we claim that

```math
p_E\ge u-e-t.
```

Indeed for $`m>3`$ Case A would give $`u\le0.0009w`$, so the claim
follows by Case B of §4. For $`m=3`$ use (6) and the density of $`A`$.

Write $`y\ge z`$ for the relative masses on the two endpoint fibers.
Thus $`y+z\ge1-(e+t)/u\ge0.935`$. In the kernel of the quotient
translate the larger set to $`Y`$ and the smaller one to $`Z`$,
using the double of the larger fiber's representative as
representative of the other. With $`R=1_Y*1_Y`$ denoting normalized
convolution, we have

```math
\int_Z R\le\tau/u^2\le0.001.
```

Apply (1) with $`Y=P`$ and threshold $`t'=0.1`$. To ensure
an integer threshold at least two, take inverse images on a product
with a sufficiently large cyclic group of order $`7^j`$ and allow
$`t'\in[0.099,0.1]`$.
Every proper subgroup still has index at least three, by oddness.
Unless the popular sumset is the whole group, (1) or its generic
alternative gives

```math
\int_Z R\ge t'(2y+z-1-1/3)>0.001,
```

since $`2y+z\ge 1.4025`$. Hence the popular sumset is full and
$`z\le \tau/(0.099u^2)`$. The distance to taking the larger endpoint
fiber and discarding the other is

```math
u(1-y+z)\le e+t+\frac{2\tau}{0.099u}<0.001w.
```

Reflect the quotient if necessary to put the selected endpoint
at the lower end. This completes Theorem 1.

## 8. Consequence for coprime sums

Take $`G=\mathbf Z/n`$ with $`\gcd(n,30)=1`$. A set is
**coprime-sum-free** if it has no $`x,y,x+y`$ with
$`\gcd(x,y,n)=1`$. If such a set has density at least $`B`$ and

```math
\tau\le\max(10^{-7},\lambda^2/20),
```

either Theorem 1 or Theorem 2 gives at most $`1/25`$ vacancies in
an open middle third, as a proportion of the ambient group.
Indeed in Theorem 2 one uses
$`4.02\tau/\lambda\le 0.201\lambda<1/25`$. By the
[local theorem](../coprime-middle/local.md), the ordinary upper
bound holds, with equality at $`\lambda>0`$ forcing the full inverse
image of the middle third modulo $`l`$.

In particular every counterexample to the ordinary bound in
[Eberhard and Mellon's Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13)
in these orders must contain more than
$`\max(10^{-7},\lambda^2/20)n^2`$ ordinary Schur triples.
The [companion estimate](collisions.md) keeps this conclusion
quantitative even after omitting all triples inside a prescribed
subgroup of prime index.

## 9. Checks and scope

Run `python3 -IB check.py` here to verify the [rational bounds](check.py) on the trigonometric expressions, the endpoint comparison and the constants in the [prime-index argument](collisions.md). The [three-set paper](supersaturation.md#5-independent-finite-checks) also includes a small-group test. The computations supplement the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The [repository license](../../../LICENSE) covers code and excludes the written mathematics.
