# A uniform neighborhood of the middle third

[Back to the results](README.md) · [Rational checker](check.py)

This result is independent of the number,
sizes and multiplicities of all prime factors, except for the
exclusion of two, three and five. Its only finite numerical input
is the rational [moment checker](check.py) in §4.

**Theorem.** Let $`n`$ be coprime to 30. Put $`\lambda=1/l`$ for
the least prime divisor $`l\equiv2\bmod3`$, or zero if none.
Let $`A\subseteq G=\mathbf Z/n`$ contain no $`x,y,x+y`$ with
$`\gcd(x,y,n)=1`$. Let $`\pi:G\to\mathbf Z/m`$ be any cyclic quotient
of order $`m>1`$, write $`m=3k+\epsilon`$ with $`\epsilon\in\{1,2\}`$,
and take the open middle third $`I=[k+1,m-k-1]`$.

Suppose

```math
|\pi^{-1}(I)\setminus A|\le n/25.
```

Then $`3|A|\le(1+\lambda)n`$. When all prime divisors of $`n`$ are
one modulo three the hypothesis can be weakened to
$`|\pi^{-1}(I)\setminus A|\le n/20`$.

At equality in the integer maximum there are further conclusions.

* If $`\lambda>0`$, we must have $`m=l`$ and $`A=\pi^{-1}(I)`$.
* If $`\lambda=0`$, the possibilities are exactly those listed in
  [the main statement](README.md), subject to the vacancy hypothesis
  and choice of quotient. The classification is proved in §5.

In particular this applies to bounded as well as growing quotient
orders. Only the vacancies in the middle third are assumed small.
The quotient may omit prime divisors of $`n`$ and need not give
an ordinary extremizer. For the proof, every decimal below denotes
an exact rational number.

## 1. Pairs and counts

Write $`r`$ for the product of primes dividing $`n`$ but not $`m`$.
Work with the label of a point given by its $`\pi`$ image and
its residue modulo $`r`$. These are independent by the Chinese
remainder theorem. A **lift** of $`i\bmod m`$ is a pair $`(i,z)`$
with $`z\bmod r`$. Each lift has the same capacity $`n/(mr)`$.
A lift is occupied if it contains a point of $`A`$. Use **mass**
for the fraction of its capacity in $`A`$, and **vacancy** for
the rest. At a label $`i`$ modulo $`m`$ alone, masses and vacancies
are averages over all its lifts.

Fix an occupied lift $`(i,z)`$, and a triple of residues
modulo $`m`$ including $`i`$ with one equal to the sum of the
other two and with gcd one together with $`m`$. Pair the lifts
of the other two residues according to the equation. The
fraction of these pairs giving primitive labels at all primes is

```math
\eta(z)=\prod_{p\mid\gcd(z,r)}(1-1/p).
```

Indeed, at a prime dividing both $`r`$ and $`z`$ just one residue
is excluded. For every permitted pair its two masses sum to
at most one by translating or reflecting by an actual point in
the occupied lift. These operations give bijections between the
paired fibers, and any encounter with $`A`$ at both ends would
give a forbidden triple. Thus the two averaged vacancies sum to at least
$`\eta(z)`$, and either averaged vacancy is at least the other
averaged mass minus $`1-\eta(z)`$.

Let $`D`$ be the sum of vacancies on $`I`$ and $`L`$ the sum of masses
outside it. Suppose either $`3|A|>(1+\lambda)n`$, or $`3|A|=(1+\lambda)n`$
with $`\lambda>0`$. Since $`|I|=k+\epsilon-1`$,

```math
\Delta=L-D\ge\delta_\epsilon,\qquad
\delta_1=1/3,\qquad\delta_2=0. \tag{1}
```

For $`\epsilon=2`$, some prime dividing $`m`$ is two modulo three,
so $`\lambda m\ge1`$. If $`L=0`$ we must have
$`\epsilon=2`$, $`D=0`$, $`\lambda m=1`$, proving the assertion in
this case. Henceforth $`L>0`$.

Index the vacancies inside from the two ends by $`H_s,H'_s`$
at labels $`k+1+s,m-k-1-s`$ for $`0\le s<|I|`$. Use $`u_b,v_b`$
for the outside masses at $`k-b,m-k+b`$, for $`0\le b\le k`$,
counting the corner $`b=k`$ only once in $`L`$. Put

```math
g_b=\operatorname{rad}\gcd(3b+\epsilon,m)
  =\operatorname{rad}\gcd(k-b,m),\qquad
\rho(g)=\prod_{p\mid g}(1-1/p).
```

For any occupied lift on either side at distance $`b`$, and any
$`s,t\ge0`$ with $`s+t=b+\epsilon-2`$ and $`\gcd(k+1+s,g_b)=1`$,
we have

```math
H_s+H'_t\ge\eta(z). \tag{2}
```

Indeed the two interior labels differ by $`k-b`$ up to sign.

The following counts include both orientations modulo three
of the primes dividing $`m`$. For $`g=g_b`$ write

```math
\begin{aligned}
  A(b)&=\#\{0\le s<b+\epsilon-1:\gcd(k+1+s,g)=1\},\\
  C(b)&=\#\{0\le c\le b:\gcd(3c+\epsilon,g)=1\}.
\end{aligned}
```

Then

```math
\begin{aligned}
  A(b)+2C(b)&=(3b+\epsilon)\rho(g)+\mathbf{1}_{g=1},\\
  A(b)&\ge .9 b\rho(g),
\end{aligned} \tag{3}
```

and the second bound holds with factor one when $`\epsilon=2`$
or all primes dividing $`m`$ are one modulo three.

To see this use inclusion-exclusion over $`e\mid g`$. Write
$`j=\lfloor e/3\rfloor`$. For $`e\equiv1\bmod3`$ we have
$`b\equiv\epsilon j\bmod e`$, and for $`e\equiv2\bmod3`$ we have
$`b\equiv 2j+1`$ or $`j`$ for $`\epsilon=1`$ or $`2`$ respectively.
The residue for $`s`$ excluded by divisibility by $`e`$ is $`-b-1`$,
and that for $`c`$ is $`b`$. Thus for the two counts the contributions
before the Möbius sign are respectively

```math
\begin{array}{c|cc}
  e\bmod3&A&C\\\hline
  1&\lfloor b/e\rfloor+\epsilon-1&\lfloor b/e\rfloor+1\\
  2&\lfloor b/e\rfloor+2-\epsilon&\lfloor b/e\rfloor+1.
\end{array}
```

The combination $`A+2C`$ contributes $`(3b+\epsilon)/e+1`$.
The count $`A`$ alone contributes $`(b+\epsilon/3)/e`$ plus
$`2\epsilon/3-1`$ in the first row and its negative in the second.
For $`g>1`$ this correction cancels unless all its prime factors
are two modulo three, when its sum is $`(2\epsilon/3-1)2^{\omega(g)}`$.
At $`\epsilon=1`$ in this last case it suffices to check
$`(.1 b+1/3)\rho(g)\ge2^{\omega(g)}/3`$. For a single prime
$`g\ge11`$ use $`b\ge(2g-1)/3`$. Otherwise the left side is at
least $`\varphi(g)/30\ge10^{\omega(g)}/30`$. The case $`g=1`$
is immediate. This proves (3).

By summing (2), allowing double counting when the two
ends meet, we now have for every occupied lift

```math
b\le\frac{20}9 D Z(b,z),\qquad
Z(b,z)=\frac1{\rho(g_b)\eta(z)}. \tag{4}
```

## 2. The furthest occupied lift with moderate $`Z`$

Call a lift good if $`Z(b,z)\le10/7`$. The distribution estimate
proved in §4 gives two bounds used below.

1. The total mass at positive distances in lifts which are not
   good, averaging over lifts and counting both sides, is at most
   $`D/40`$.
2. Write $`H(t)=\Pr_{z\bmod r}(\eta(z)\le t)`$. We have
   $`H(t)\le.4t`$ for $`0\le t\le.7`$, and

```math
\begin{array}{c|cccc}
  t&.76&.845&.90&.98\\\hline
  H(t)\ \le&.02&.15&.28&.78.
\end{array} \tag{5}
```

First assume some good lift is occupied at positive distance.
Take the largest such distance $`M`$ and there maximize $`\eta=\eta(z)`$
among all occupied lifts on both sides. Reflect if necessary to
obtain an occupied lift of $`u_M`$. With $`g=g_M`$ we have
$`\rho(g)\eta\ge.7`$. Then

```math
D\le L\le2(M+1)+D/40,\qquad
D\le80(M+1)/39. \tag{6}
```

We will use disjoint intervals of vacancies from the two ends,
so we check

```math
4M\le k-\epsilon-1. \tag{7}
```

Put $`a=1`$ for $`\epsilon=2`$ or all primes one modulo three,
and $`a=.9`$ otherwise. Equations (2)–(3) give $`M\le2D/(.7a)`$.
This implies $`2(M+\epsilon-1)\le |I|`$, so the pairs of (2)
use distinct interior positions and we obtain $`M\le D/(.7a)`$.
The latter implies (7). Here are the integer details.

* For $`\epsilon=1`$ use in turn $`M\le m/7,m/14`$, valid in
  both cases of the vacancy assumption. The first implication
  holds for $`m\ge7`$, the second for $`m\ge49`$. For
  $`m=7,13,19,31,37,43`$ use $`\lfloor m/14\rfloor`$.
* For $`\epsilon=2`$ use $`M\le4m/35,2m/35`$. The first implication
  holds for $`m\ge16`$, and the second for $`m\ge35`$. For
  $`m=11,17,23,29`$ use the corresponding floors.

The first set of pairs (2) thus gives $`\eta A(M)`$ vacancies,
at indices through $`M+\epsilon-2`$ from the two ends. At the
distinct indices $`M+c+\epsilon-1`$ for $`0\le c\le M`$ we use

```math
\begin{aligned}
  H'_{M+c+\epsilon-1}&\ge u_c-(1-\eta),\\
  H _{M+c+\epsilon-1}&\ge v_c-(1-\eta)
\end{aligned} \tag{8}
```

whenever $`\gcd(3c+\epsilon,g)=1`$. Indeed add the lower labels,
or subtract the chosen lower label from the upper one. The gcd
condition is exactly primitivity at $`m`$, and §1 gives the two
bounds. There are $`C(M)`$ admissible values of $`c`$. For omitted
values we lose at most one per mass. At $`c=M`$ we can reduce
the loss because both masses are at most $`H(\eta)`$ by maximality.
Thus (2), (8), the bound on the outer tail and (3) give

```math
\begin{aligned}
  D&\ge L-D/40+\eta(A(M)+2C(M))-2(M+1)+J,\\
  J&=
  \begin{cases}
    2(1-\eta-H(\eta))_+,&g=1,\\
    2(1-H(\eta)),&g>1.
  \end{cases}
\end{aligned}
```

In view of (1) and (6) we must have

```math
(\eta\rho(g))(3M+\epsilon)+\eta\mathbf{1}_{g=1}+J
  \le \frac{80(M+1)}{39}-\delta_\epsilon. \tag{9}
```

We detail the numerical contradiction to (9).

* If $`g=1,\epsilon=2`$, the left side is at least $`2.1(M+1)`$.
  If $`g=1,\epsilon=1`$, use $`\eta\ge.76`$ directly or else
  $`J\ge2(1-.76-.02)=.44`$ by (5). Either works for $`M\ge1`$.
* If $`g>1`$, the factor $`.7`$ alone suffices for $`M\ge21`$.
  For $`\eta\le.90`$ use $`J\ge1.44`$, which suffices at every $`M`$.
  In the remaining cases $`M\le20`$, so $`3M+\epsilon\le62`$.
  Thus $`g`$ is a single prime and $`\rho(g)\ge6/7`$. For
  $`.90<\eta\le.98`$ use $`\eta\rho(g)>27/35`$ and $`J\ge.44`$.
  For $`\eta>.98`$ use $`\eta\rho(g)>.84`$. These estimates suffice
  since $`M\ge2`$ when $`\epsilon=1,g>1`$, and otherwise $`M\ge1`$.

This proves that no good lift is occupied at a positive distance.

## 3. The endpoints

We have $`D\le L\le u_0+v_0+D/40`$. Hence at least one endpoint
lift is occupied. Choose one maximizing $`\eta`$ over both endpoints,
so $`D\le(80/39)H(\eta)`$. The bounds (8) at $`M=c=0`$ still hold.
For $`\epsilon=2`$ the pair (2) at $`s=t=0`$ contributes at least
$`\eta`$ more vacancies in disjoint positions.

If $`\epsilon=2,\eta\le.7`$, this gives $`D\ge\eta`$, impossible
by $`H(\eta)\le.4\eta`$. For $`\epsilon=2,\eta>.7`$, we have

```math
\Delta\le D/40+2(1-\eta)-\eta
  \le2/39+2-3\cdot.7<0.
```

If $`\epsilon=1,\eta\le.845`$, then
$`\Delta\le u_0+v_0\le2H(\eta)\le.30`$. Otherwise

```math
\Delta\le2H(\eta)/39+2(1-\eta).
```

For $`.845<\eta\le.90`$ this is less than $`1/3`$ by (5),
and for $`\eta>.90`$ the trivial bound $`H\le1`$ suffices.
All cases contradict (1).

## 4. Moment estimates

The [checker](check.py) uses only integer and rational
arithmetic. Here we give the bounds it verifies and the proof
that they imply the estimates of §2.

Each factor in $`Z(b,z)`$ is $`p/(p-1)`$ present when $`p\mid3b+\epsilon`$
for $`p\mid m`$, or when $`p\mid z`$ for $`p\mid r`$. Write
$`S=\{7,11,13,17,19,23,29,31\}`$. The product outside $`S`$
is $`W(b,z)`$. Put $`Q=\{8,16,\ldots,144\}`$ and use upper bounds
$`M_q`$ for

```math
\prod_{p>31}\left(1+
  \frac{(p/(p-1))^q-1}{p}\right)\qquad(q\in Q).
```

The function upper_moment rounds the cumulative product
through $`R=10000`$ upwards to multiples of $`10^{-12}`$. For larger
primes the log of the tail is at most

```math
\sum_{j>R}\frac{q}{j(j-1)(1-q/R)}=\frac q{R-q},
```

since $`(1+1/(j-1))^q\le\exp(q/(j-1))\le1/(1-q/(j-1))`$.
The tail itself is at most $`(R-q)/(R-2q)`$.

For a squarefree $`d`$ on the primes in $`S`$ put $`z_d=d/\varphi(d)`$.
To bound $`H(t)`$, first allow all these primes and all larger
primes to occur independently with chance $`1/p`$. The probability
that the product on $`S`$ is associated with precisely the primes
of $`d`$ is $`(z_d/d)\prod_{p\in S}(1-1/p)`$. Conditional on this
choice, the probability that the full product is at least $`1/t`$
is at most

```math
\min(1,\min_{q\in Q} M_q(t z_d)^q).
```

Summing these bounds gives (5), as checked by distribution.
For $`t\le.7`$ the unrestricted eighth moment times $`.7^7`$
is less than $`.4`$ by the final check, giving $`H(t)\le.4t`$.

It remains to bound the exceptional mass in §2. Let $`B\ge0`$ be
real. For any squarefree $`e`$ on the primes of $`m`$, the number
of $`1\le b\le B`$ with $`e\mid3b+\epsilon`$ is at most
$`(11/3)B/e`$. For $`e>1`$ the least positive solution is at least
$`3e/11`$ since $`e\ge11`$ gives $`(e-2)/3\ge3e/11`$ and $`e=7`$
is immediate. Further solutions have spacing $`e`$.
For primes of $`r`$ the frequencies in $`z`$ are exactly independent
with probabilities $`1/p`$. Therefore

```math
\sum_{1\le b\le B}\mathbb E_z
[\mathbf{1}_{\text{all primes of }d\text{ present}}\ W(b,z)^q]
  \le (11/3)B M_q/d. \tag{10}
```

Indeed expand $`W^q`$ as a sum over products of its primes, with
positive factors $`(p/(p-1))^q-1`$. The single factor $`11/3`$
works for every product. If a prime of $`d`$ is absent from $`n`$
the left side is zero.

For a lift which is occupied and not good, take $`d`$ to be the
exact small-prime part. Then (4) gives

```math
W\ge\max(T_d,b/B_d),\qquad
T_d=\max(1,10/(7z_d)),\qquad
B_d=(20/9)Dz_d.
```

The case $`D=0`$ already excludes positive $`b`$ by (4), so we
may take $`D>0`$. Apply (10) with the decreasing weight
$`\max(T_d,b/B_d)^{-q}`$. Summation by parts and the integral
from zero to infinity of this weight bound the mass at these
distances for a single side by

```math
\frac{11M_q}{3d}\frac q{q-1}
B_d T_d^{1-q}.
```

In detail, a prefix bound $`cB`$ gives at most $`c`$ times the
sum of the weights, in turn at most $`c`$ times their integral.
Taking the best $`q`$ separately for each $`d`$, summing and
doubling for the two sides gives at most $`D/40`$ by the check
exceptional_mass. This proves both estimates and finishes the
proof of the bound and the equality assertion for $`\lambda>0`$.


## 5. Classification when every prime is one modulo three

Suppose $`|A|=(n-1)/3`$ and $`D\le m/20`$. Then $`\epsilon=1`$ and
with $`h=n/m`$ we have

```math
\Delta=L-D=(1-1/h)/3. \tag{11}
```

We use two refinements of the moment estimates. Call a lift
good when $`\eta(z)\rho(g_b)\ge.74`$. Then at positive distances
the total mass in lifts which are not good is at most $`D/100`$.
Also

```math
\begin{array}{c|cccc}
  t&.82&.85&.90&.98\\\hline
  H(t)\ \le&.025&.12&.17&.50.
\end{array} \tag{12}
```

These follow from the identical proof of §4 with the primes
restricted to those one modulo three, $`S`$ the first eight
of them, $`10/7`$ replaced by $`1/.74`$ and $`20/9`$ by two, since
the factor .9 is unnecessary here in (3). The checker includes
this calculation.

### 5.1. An occupied good lift at positive distance

Take $`M`$ and $`\eta`$ as in §2 with this new threshold.
As in (6)–(9) we have

```math
D\le \frac{200(M+1)}{99},\qquad
(\eta\rho(g))(3M+1)+\eta\mathbf{1}_{g=1}+J
  \le\frac{200(M+1)}{99}-\Delta. \tag{13}
```

The position bound (7) is unchanged.

If $`g=1`$ and $`\eta\ge.82`$, the left side is at least
$`.82(3M+2)`$, impossible for $`M\ge1`$. If $`g=1,\eta<.82`$, use
$`J\ge2(1-\eta-.025)`$ to bound it below by $`3M\eta+1.95`$,
again impossible.

For $`g>1`$, $`.74(3M+1)`$ suffices once $`M\ge7`$. Thus $`(M,g)`$
is one of $`(2,7),(4,13),(6,19)`$. If $`\eta\le.90`$, use
$`J\ge1.66`$ to exclude all three. For $`\eta>.90`$ the last
two are already excluded by $`.90(12/13)(3M+1)`$.
At $`(2,7)`$ with $`.90<\eta\le.98`$ use $`J\ge1`$.
There remains $`(2,7)`$ with $`\eta>.98`$. Here the left side
of (13) exceeds $`5.88`$, forcing $`\Delta<2/7`$.
Thus $`h=1`$ by (11) and $`\eta=1`$.

Identify $`G`$ with $`\mathbf Z/m`$ by $`\pi`$. Masses and vacancies
are now zero or one. In particular $`D=L\le6`$ by (13) and no
occupied label can be at distance greater than two since the
exceptional mass is at most $`D/100`$. By reflection assume
$`u_2=1`$. The two pairs (2) give two vacancies on the four
positions $`H_0,H_1,H'_0,H'_1`$. Equation (8) forces
$`H'_{2+c}\ge u_c`$ and $`H_{2+c}\ge v_c`$ for $`c=0,1`$.
Thus $`D=L`$ forces $`v_2=1`$, equality in all those bounds and
no other vacancies.

The same-end pairs also give $`H_0+H_1\ge1`$ and
$`H'_0+H'_1\ge1`$, since $`k+1`$ and $`k+2`$ add to $`2k+3`$,
and their negatives add to its negative. Together with (2)
this gives

```math
H_0=H'_0,\quad H_1=H'_1,\quad H_0+H_1=1.
```

If $`u_1=1`$, doubling $`k-1`$ forces $`H'_2=1`$ since
$`\gcd(k-1,m)=1`$. Hence $`u_0=1`$. Now $`k`$ and $`k-1`$
have their sums $`2k,2k-1`$ absent from $`A`$, forcing
$`H'_0=H'_1=1`$, impossible. Reflection gives $`v_1=0`$ as well.
If $`u_0=1`$, doubling $`k`$ forces $`H'_0=1`$, and $`k+3`$ is absent
as its sum with $`k`$ is $`2k+3`$. Thus $`H_2=1`$, so $`v_0=1`$.
Again reflection applies. The three possibilities are the three
exchanges at a factor seven in the main statement.

### 5.2. Only the endpoints may have occupied good lifts

We have $`D\le L\le u_0+v_0+D/100`$. If there is no occupied
endpoint, we have $`D=L=0,h=1`$, giving the ordinary interval.
Otherwise maximize $`\eta`$ among occupied endpoint lifts. By (8)
at $`M=c=0`$ we have

```math
D\le (200/99)H(\eta),\quad
\Delta\le\min\big(2H(\eta),\ 2H(\eta)/99+2(1-\eta)\big).
```

This gives $`\Delta<4/13`$ by (12), splitting at $`.85`$ and
$`.90`$. Hence $`h=1`$ or $`7`$ by (11).

If $`h=7`$, then $`\eta=1`$ or $`6/7`$, and only the latter can give
$`\Delta=2/7`$. Thus $`7\nmid m`$, and the only possible endpoint
lifts are multiples of seven. We get $`\Delta\le2/7-99D/100`$.
Both such points must occur, and $`D=0`$, giving the stated
quotient example.

Finally suppose $`h=1`$. Here $`D=L\le2`$ by integrality. Again
the exceptional mass at positive distances is zero. Each occupied
endpoint forces the opposite inner endpoint vacant by doubling.
These account for all the vacancies and give the ordinary
exchanges in the main statement. This finishes the classification.
