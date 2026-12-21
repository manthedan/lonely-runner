# Replacement rigidity and uncovered measure

Let $`I_n=\{1,\ldots,n-1\}`$, with $`n\ge4`$, and let $`g`$ be any positive
integer. Delete the speeds $`gq`$ for $`q\in D\subseteq I_n`$ and insert a set
$`W`$ of $`r=|D|`$ distinct positive integers outside $`gI_n`$. Write

```math
V=g(I_n\setminus D)\cup W,\qquad
L(V)=\max_{t\in[0,1]}\min_{v\in V}\|vt\|,\qquad
\|y\|=\min_{z\in\mathbb Z}|y-z|.
```

There is no upper bound on the dilation or on any insertion. The
[Lean package](lean/README.md) contains the [statements](lean/Challenge.lean),
[proofs](lean/Solution.lean) and verification instructions. Both this report
and the package use the [MIT license](lean/LICENSE).

## Results

* **Elementary replacement bound.** If $`n\ge10^8`$ and
  $`101(1+\log_2 n)r\le n`$, then $`L(V)\ge1/n`$. In case of equality,
  the insertions are exactly $`gk_q q`$ for $`q\in D`$, with $`k_q\ge2`$ and
  $`2k_q(n-q)<n`$. Every $`a/(gn)`$ with $`\gcd(a,n)=1`$ is optimal.
* **Equality.** Given such a pairing, even allowing $`2k_q(n-q)=n`$,
  equality follows if $`[n-q,k_q(n-q))`$ has no integer coprime to $`q`$ for
  each hole. For one pair this condition is equivalent to equality.
  For several pairs a failed condition requires the cross-hole blocking
  test below at every phase.
* **One exchange, all sizes.** Clearance $`1/n`$ always holds. Equality
  holds exactly when the new speed is $`gkq`$ with $`k\ge2`$ and the stated
  coprime gap, or when $`(n,q,w)`$ is $`(5,2,7g)`$ or $`(6,2,9g)`$.
* **Obstructions to strict clearance.** Doubling $`g(n-2)`$ gives equality
  for $`n\equiv2\pmod6`$, $`n\ge8`$. Iterated factorials give examples with
  $`r+2\le\log^*n\le r+3`$, using natural logarithms stopped at one.
* **Deletion measure.** Write $`U_n(D)`$ for the measure of times clear
  at level $`1/n`$ for $`I_n\setminus D`$. Then
  $`U_n(D)\le\min(1,2r/n)`$. There is an exact formula for every single
  deletion. The singleton maximum is $`(2\log 2+o(1))/n`$. For $`r=o(n)`$
  the maximum is at least $`(2\log 2-o(1))r/n`$.

We use an elementary weighted count to obtain the same replacement
threshold for every dilation. The extremal measure argument uses an
arithmetic progression and a reciprocal-square tail. Neither argument
requires a prime number theorem or an explicit analytic prime estimate.

## 1. Phases and the retained grid

Rounding gives a nearest integer, so either strict or weak comparison
with the distance is equivalent to the corresponding comparison with
every integer. The distance function is 1-Lipschitz by the triangle
inequality. Thus $`L`$ is attained, and $`L(V)>1/n`$ is equivalent to positive
measure of the strict times. Indeed any strict time gives an open
interval by continuity, and all speeds are integral. Replacing $`t`$ by
$`1-t`$ preserves every distance.

For $`q\in I_n`$ put $`d=n-q`$. Use the inverse convention

```math
qt=p-x/n,\qquad pF\equiv1\pmod q,\qquad d\le F<n,\qquad
c_q=\begin{cases}1/2&2q<n,\\0&2q\ge n.\end{cases}
```

Each primitive numerator has exactly one such $`F`$, since the interval
has length $`q`$. Conversely each unit $`F`$ determines a unique $`p`$ in
$`[1,q]`$. This includes $`q=1`$, where $`p=1`$ and $`F=n-1`$.

For $`x\ge0`$ and a positive integer speed $`m`$, a hit
$`\|mt\|\le1/n`$ is equivalent to the existence of an integer $`h`$ with

```math
m\equiv hF\pmod q,\qquad |mx-nh|\le q. \tag{1}
```

Indeed $`h=mp-qz`$ for some integer $`z`$. Such an $`h`$ is nonnegative
since $`q<n`$. For $`m\in I_n\setminus\{q\}`$ a hit is impossible when

```math
c_q<x<d/F. \tag{2}
```

If $`h=0`$, then $`m`$ is a multiple of $`q`$ at least $`2q`$, so $`2q<n`$ and
$`mx>q`$. For $`h\ge1`$, congruence forces $`m\le hF`$ since otherwise
$`m\ge hF+q\ge n`$. Hence $`mx<hd`$ and $`nh-mx>q`$.
The lower endpoint in (2) matters whenever the grid retains $`2q`$.

For the converse we use the reduced form of Dirichlet approximation.
Among the $`n`$ points $`0,t,\ldots,(n-1)t`$ on the circle a circular gap
is at most $`1/n`$. Taking the difference gives a denominator in $`I_n`$.
Reducing the fraction can only decrease the error $`|qt-p|`$. For time in
$`[0,1]`$ one can take $`0\le p\le q`$. Reflecting time if needed gives
the displayed phase with $`0\le x\le1`$. At a strict time for the retained
grid this denominator must be a hole. If $`F`$ is retained, (1) with $`h=1`$
forces $`Fx<d`$, since $`Fx<n`$. If $`2q<n`$ and $`2q`$ is retained, testing
$`2q`$ forces $`x>1/2`$.

## 2. The elementary bound for arbitrary dilation

Assume no time gives strict clearance. Call a hole paired if some
$`gkq\in W`$ has $`k\ge2`$ and $`2kd<n`$. Such partners cannot be shared,
since $`kq\in(kn-n/2,kn)`$ determines $`k`$ and hence $`q`$. Choose one
partner per paired hole. If $`u`$ holes remain unpaired, there are at most
$`u`$ insertions outside the lattice $`g\mathbb Z`$.

### The test and its nonzero errors

Fix an unpaired hole and set $`Y=\max(n/2,2d)`$, $`C=4d/(3Y)`$.
For each unit $`F\in[d,n)`$ with $`F\le3Y/4`$, take all $`U\in[0,gq)`$
with $`UF\equiv1\pmod q`$. Test the times

```math
t=\frac{x-nU}{gqn},\qquad 3C/4<x<C.
```

The normalized time $`-gt`$ satisfies (2), since $`x>d/Y`$ and $`xF<d`$.
For $`2q<n`$ we have $`Y=2d`$. All retained speeds are therefore strict.
Different $`F`$ give disjoint sets of lifts $`U`$.

An insertion $`v`$ hits precisely if some signed integer $`e`$ satisfies

```math
e\equiv vU\pmod M,\qquad |vx-ne|\le M,\qquad M=gq.
```

First count $`e\ne0`$. With $`h=\gcd(M,v)`$, only multiples of $`h`$ occur
and each has at most $`h`$ possible lifts, by cancellation modulo $`M/h`$.
The negative and positive ranges separately have at most $`M/(nh)`$
and $`(M+vC)/(nh)`$ multiples. Each strip covers length at most
$`w=\min(C/4,2M/v)`$. Thus the sum of blocked lengths over all lifts
for this insertion is at most

```math
\frac{(2M+vC)w}{n}\le\frac{10M}{n}\frac C4.
```

If each of $`T`$ tested units has at least $`g/P`$ lifts free of zero errors
throughout the interval, the nonzero errors must cover length at least
$`(Tg/P)(C/4)`$ in total. Comparing with the upper bound for $`r`$ insertions
and cancelling $`gC/4`$ gives

```math
Tn\le10Prq. \tag{3}
```

### Zero errors and the choice of hole

Write $`v/g=a/b`$ in lowest terms. A zero error requires $`bq\mid aU`$.
Since $`\gcd(a,b)=\gcd(U,q)=1`$, we have $`b\mid U`$ and $`q\mid a`$.
Writing $`a=\ell q`$, the phase inequality gives $`\ell x\le b`$. In particular
$`\ell d<bY`$. If $`b=1`$, then $`\ell q\ge n`$, so $`\ell\ge2`$.
The strict inequality would give $`2\ell d<n`$, contrary to the choice
of hole. For $`b>1`$ call the insertion active at $`q`$ if $`q\mid a`$ and
$`\ell d<bY`$, and let $`H_q`$ be the sum of $`1/b`$ over active insertions.

For fixed $`F`$, at least

```math
g\prod_{v\text{ active}}(1-1/b_v)\ \ge\ g\,4^{-H_q}
```

lifts avoid every active divisor. Here is a direct count. In the residues
modulo $`g`$, first exclude multiples of any previously tested divisors of
$`g`$. For each remaining multiple $`j`$ of the next divisor $`b`$, all $`b`$
preimages of $`j`$ under multiplication by $`b`$ still survive. Any old
divisor of a preimage would divide $`j`$. Thus at most a fraction $`1/b`$
is lost. Iterate this argument, even for repeated divisors. To pass to
the inverse lifts, choose $`U_0F\equiv1\pmod q`$ with $`U_0`$ divisible
by the product of the active denominators coprime to $`q`$. Such a choice
exists by inversion. Send $`j`$ to $`U_0+jq`$ modulo $`gq`$. The other
denominators cannot divide any lift because it is a unit modulo $`q`$.
Finally, convexity on $`[0,1/2]`$ gives $`4^{-z}\le1-z`$ there.

Count an active incidence twice for $`2q\ge n`$ and once otherwise.
Fix an insertion and write $`s=\lfloor a/n\rfloor`$. The multipliers
$`\ell`$ are distinct across holes. We have $`s<\ell`$ and either
$`\ell<2b`$ or $`\ell\le s+b`$, by expanding $`\ell d<bY`$.
For $`2q\ge n`$ also $`\ell\le2s+1`$. Hence the total number of active
holes for this insertion is at most $`\max(2b-1-s,b)`$, of which at
most $`s+1`$ are counted again. If $`s\ge b-1`$, twice the total is at
most $`2b`$. Otherwise adding $`s+1`$ gives the same bound. Dividing by
$`b`$ and summing shows

```math
\sum_{q\text{ unpaired}}(1+\mathbf1_{2q\ge n})H_q\le2u.
```

If $`u>0`$, some unpaired hole has $`H_q\le1`$ in the upper half or
$`H_q\le2`$ in the lower half. In (3) we can therefore take $`P=4`$
or $`P=16`$, respectively.

### Elementary density and contradiction

Write $`f(q)=q/\varphi(q)`$ and $`s=\omega(q)`$, the number of distinct
prime factors. On a half-open interval of nonnegative reals of length
$`A`$, the count of integers coprime to $`q`$ differs from $`A/f(q)`$ by
at most $`2^s`$. Indeed each squarefree divisor contributes a count of
multiples with error at most one. Equivalently, insert each prime in
turn, subtracting the count on the interval with both endpoints divided
by that prime. The error at most doubles each time.

The following estimates suffice, with $`1\le q\le n`$ and $`n\ge10^8`$.

```math
16^s\le 2^{10}q,\qquad
f(q)^2\le2\log_2 q+16,\qquad
f(q)\le0.305(1+\log_2 n).
```

For the first inequality bound the excess by
$`16^6/(2\cdot3\cdot5\cdot7\cdot11\cdot13)<2^{10}`$.
For $`j`$ distinct odd primes, the square of the product of $`p/(p-1)`$
is at most $`2j+1`$. The $`i`$th prime is at least $`2i+1`$ and
$`(2i-1)((2i+1)/(2i))^2\le2i+1`$. Thus when two divides $`q`$,
$`f(q)^2\le8s-4`$ and otherwise $`f(q)^2\le2s+1`$. The second estimate
follows from $`4s\le10+\log_2 q`$ and $`\log_2 q\ge0`$. For the third,
$`z=\log_2 n\ge26.5`$ by $`2^{53}\le10^{16}`$, and
$`2z+16\le0.305^2(1+z)^2`$ throughout this range by expansion at 26.5.
Also $`f(q)\le2^s`$, so $`2^sf(q)\le32\sqrt q\le q/150`$ for
$`q\ge25\,000\,000`$.

If $`3q\le n`$, all $`q`$ representatives are available and $`T=q/f(q)`$.
Otherwise $`q>25\,000\,000`$. Starting at $`d`$, an interval of length
$`q/6`$ fits below $`3Y/4`$ in the upper half, since
$`Y\ge\max(2d,n/2)`$. In the lower half length $`q/2`$ fits since
$`q\le d`$. After the error, $`Tf(q)/q`$ is at least $`0.16`$ in the upper
half and at least $`0.49`$ in the lower half. But (3) and the hypothesis
on $`r`$ give

```math
Tf(q)/q\le 10P\cdot0.305/101,
```

strictly smaller in each case. Thus $`u=0`$.

The partners exhaust $`W`$. In template units each retained speed is
nonzero modulo $`n`$, and each insertion has residue $`-k_qd`$ with
$`0<k_qd<n/2`$. Multiplication by any unit modulo $`n`$ preserves these
nonzero residues, proving the claimed clearance. Since we assumed
strict clearance impossible, all these witnesses attain equality.

## 3. Paired equality and cross-hole blocking

Allow $`2k_qd\le n`$ for this section. We still have $`L(V)\ge1/n`$
by the residue argument. The common dilation can be removed because
$`t\mapsto gt`$ is onto the circle. Each hole satisfies $`q\ge3n/4`$.

Suppose every interval $`[d,k_qd)`$ contains no unit modulo $`q`$. It
contains a power of two, namely the least one at least $`d`$, so every
hole is even. A strict time would give a primitive hole phase as in
Section 1. Its inverse representative $`F`$ is odd, hence retained. Thus
$`Fx<d`$. But $`F\ge k_qd`$ by the gap, which gives $`k_qx<1`$ and a hit
on $`k_q q`$. This proves equality.

If a unit $`F`$ occurs in that interval, test the open range
$`1/k_q<x<d/F`$. All retained labels are strict by (2). A blocker
$`k_j j`$ must satisfy (1) for some $`e\ge0`$. The case $`e=0`$ would give
$`k_j j=\ell q`$ with $`\ell x\le1`$, hence $`\ell<k_q`$. Now
$`\ell(n-q)<n`$ and $`k_j(n-j)<n`$ imply both multipliers equal
$`\lceil k_j j/n\rceil`$, forcing $`j=q`$ and $`\ell=k_q`$, a contradiction.
Since $`x<1`$ and $`q<n`$, (1) also gives $`e\le k_j`$. For $`j=q`$ the
congruence would force $`q\mid e`$ while $`0<e\le k_q<q`$.

Consequently, if there is no strict time, **for every such x** another
hole $`j`$ and an index $`1\le e\le k_j`$ must satisfy both

```math
k_j(n-q)\equiv eF+k_j(n-j)\pmod q,\qquad |k_j j x-ne|\le q.
```

If the congruence is an integer equality, then $`n-j<n-q`$ and
$`e<k_j`$ since $`F\ge n-q`$. This proves necessity of the gap for one
pair. For several pairs it gives a necessary test, with the blocker
allowed to vary across the interval.

## 4. A complete single-exchange test

Let $`D=\{q\}`$ and $`W=\{w\}`$. Suppose there is no strict time.
For any unit representative $`F`$ the interval (2) has positive length.
When $`2q<n`$, this follows from $`2d>n>F`$. Choose its inverse $`p`$.
For each nonnegative integer $`j`$, the inserted speed must block every
time

```math
\frac{(p-x/n)/q+j}{g},\qquad c_q<x<d/F.
```

The bad intervals around consecutive integers are disjoint because
$`n\ge4`$. By continuity, for fixed $`j`$ the affine expression obtained
by multiplying this time by $`w`$ remains within $`1/n`$ of a single
integer $`z_j`$, including at both limiting endpoints. At the midpoint
the inequality is strict because $`w>0`$. Thus
$`|w/g-(z_{j+1}-z_j)|<2/n\le1/2`$. The integer difference is constant,
say $`k`$. Comparing $`j=0`$ and $`j=g`$ gives $`|w-gk|<1/2`$, so $`g\mid w`$.

Write $`w=gm`$, with $`m\ge n`$ because the insertion is genuine.
The same integer at both interval endpoints gives a common $`h`$ in
(1), for each fixed $`F`$.

**Upper half, $`2q\ge n`$.** At $`x=0`$, (1) forces $`h=0`$ and $`m=kq`$,
$`k\ge2`$. At $`x=d/F`$ it gives $`kd\le F`$. Thus every one of the unit
representatives is at least $`kd`$, and $`kd<n`$ since a representative
exists. This is precisely the gap condition.

**Lower half, $`2q<n`$.** At $`x=1/2`$ the integer $`h`$ satisfies
$`|m/2-nh|\le q`$. It is positive since $`m\ge n>2q`$, and unique since
$`2q<n`$. Thus the same $`h`$ works for all $`F`$. The two unit classes
$`1,-1`$ give $`m\equiv h\equiv-h\pmod q`$. In particular $`q\mid2h`$.
The endpoint inequalities are

```math
2nh-2q\le m\le2nh+2q,\qquad md\le(nh+q)F.
```

For $`q=1`$ take $`F=d`$ to obtain $`nh\le3`$, impossible. Otherwise
$`m\ge(n-2)q`$. Combining the bounds gives
$`m(2d-F)\le4qF`$ and hence $`2(n-2)d\le(n+2)F`$ for every unit
representative. Except when $`q=2`$ and $`n=5,6`$, the following choices
contradict that inequality.

* For $`n\ge2q+4`$, use any unit representative. Here $`n\ge8`$,
  $`2d\ge n+4`$ and $`(n-2)(n+4)>(n+2)(n-1)`$.
* For $`n=2q+1`$, use $`F=q+1=d`$. Now $`n\ge7`$.
* For $`2q+2\le n\le2q+3`$ and $`d\le2q-1`$, take $`F=2q-1`$.
  The difference $`2(n-2)(q+2)-(n+2)(2q-1)=5n-8q-6`$ is positive.
* The remaining $`(n,q)=(7,2),(9,3)`$ allow $`F=5,7`$ respectively.

For $`(5,2)`$ the only representative is $`3`$ and for $`(6,2)`$ it is $`5`$.
The inequalities imply $`h=1`$ in both cases. They give $`6\le m\le7`$
and $`8\le m\le10`$, respectively. The congruence requires odd $`m`$,
leaving $`7`$ and $`9`$.

**Sufficiency and clearance.** If the gap holds with $`k\ge2`$, it
forces $`q`$ even and $`kd<n`$ as above. The primitive phase of any strict
time for the retained grid has $`F\ne q`$ since $`q>1`$. As $`F`$ is retained,
$`Fx<d`$ and hence $`kx<1`$. For either exception the retained speed
$`2q`$ forces $`x>1/2`$ and the sole representative forces $`x<d/F`$.
On that entire interval (1) holds with $`h=1`$ for the indicated insertion.
In all three cases $`n\nmid m`$, so $`1/(gn)`$ gives weak clearance.
In every other case the argument by contradiction gives strict clearance.
Deleting $`q=n-1`$ always allows strict clearance after one genuine
exchange, since the gap would contain 1 and neither exception applies.

## 5. Explicit obstructions

For $`n\equiv2\pmod6`$, $`n\ge8`$, set $`q=n-2`$ and $`k=2`$.
The integers in $`[2,4)`$ both divide $`q`$. The weak pairing inequality
$`2kd\le n`$ includes $`n=8`$.

For any $`r\ge0`$ let

```math
d_0=4,\qquad d_{i+1}=d_i+(2d_i)!,\qquad
n=d_r,\quad D=\{n-d_i:0\le i<r\},\quad W=\{2gq:q\in D\}.
```

The first step gives $`40324`$. We have $`4d_i<d_{i+1}`$ since
$`(2d_i)!\ge d_i^{d_i}`$. All later factorial increments are divisible
by $`(2d_i)!`$, so every integer $`F\in[d_i,2d_i)`$ divides $`n-d_i`$.
This gives the required gap and strict pairing inequality. The holes
are distinct, and the doubled labels are distinct and above the grid.
Section 3 proves equality, with witness $`1/(gn)`$.

For $`d\ge4`$, put $`s=d+(2d)!`$. Then $`d<\log s`$ by the preceding
factorial lower bound and $`\log d>1`$. Conversely $`s\le2(2d)^{2d}`$.
Using $`\log 2<0.7`$ and $`\log(d/4)\le d/4-1`$ gives

```math
3\log s\le 3\log 2 + 6d\log(2d)
  \le 2.1+6d(1.1+d/4)\le d^3.
```

The last inequality follows from $`d^3\ge4d^2`$ and $`d\ge4`$.
By induction $`d_j\le\log^{(i)}d_{j+i}\le d_j^3`$. In particular
after $`r`$ logarithms the value is in $`[4,64]`$. One more logarithm
still exceeds one. Three more suffice since $`\log64<8`$,
$`\log8<2.1<e`$. The familiar estimates $`2.7<e<3`$ and
$`1/2<\log2<0.7`$ follow from the exponential series, and Lean uses
proved Mathlib bounds. This proves the stated range for $`\log^*`$.
The construction gives examples and makes no maximality claim.

## 6. Exact uncovered measure

Work on $`(0,1)`$ with Lebesgue measure. Remove the countable set where,
for any positive integer speed, its phase is integral or differs from
an integer by exactly $`1/n`$. This handles the holes as well as the
retained speeds and permits strict inequalities in the calculation.

For every remaining clear time, Section 1 gives a hole and a primitive
phase, up to reflection. For a fixed $`q`$ the full one-sided intervals
$`0<x<1`$ have lengths $`1/(qn)`$ for the $`q`$ possible numerators
$`1\le p\le q`$. They are mutually disjoint and disjoint from their
reflections. Thus a union bound gives $`U_n(D)\le2|D|/n`$, even for
the empty retained grid. The ambient measure also gives $`U_n(D)\le1`$.

For a singleton hole, condition (2) is sufficient and necessary up to
the discarded set. Indeed when $`q>1`$ the unit $`F`$ is retained. When
$`q=1`$, $`F=n-1`$ and the upper endpoint is already one. For $`2q=n`$
there is no retained multiple of $`q`$. Different representatives have
different inverse numerators, and the two orientations may share a
centre only at a discarded endpoint. Therefore

```math
U_n(\{q\})=\frac2{qn}
\sum_{\substack{d\le F<n\\(F,q)=1}}\left(\frac dF-c_q\right).
\tag{4}
```

For $`q=n-1`$ this becomes $`2/[n(n-1)]`$ times the sum of $`1/F`$
over $`1\le F\le n-2`$ coprime to $`n-1`$. For a prime $`q>n/2`$
only $`F=q`$ is omitted, giving

```math
\frac{2d}{qn}\left(\sum_{F=1}^{d-1}\frac1{F+q}
  +\sum_{F=d}^{q-1}\frac1F\right).
```

Every open singleton contribution hits its own hole and is strict at
every other label. Consequently these contributions for different
holes are disjoint and all lie inside the simultaneous safe set. Hence
$`U_n(D)\ge\sum_{q\in D}U_n(\{q\})`$.

## 7. Maximum bounds

Write $`M(n,r)=\max_{D\subseteq I_n,\ |D|=r}U_n(D)`$ for $`0\le r<n`$.
The maximum exists because the family is finite and nonempty. Let
$`S`$ denote the sum of $`d/F`$ over the unit representatives of $`q`$.
For every integer $`i\ge1`$, apply $`\log z\le z-1`$ to $`(i+1)/i`$
and its reciprocal to obtain

```math
\frac1{i+1}\le\log(i+1)-\log i\le\frac1i.
```

Telescoping bounds the sum of $`1/F`$ for $`d\le F<n`$ between
$`\log(n/d)`$ and $`\log(n/d)+1/d`$. The $`q-\varphi(q)`$ omitted terms
each cost at most one after weighting by $`d`$. Thus

```math
d\log(n/d)-(q-\varphi(q))\le S\le d\log(n/d)+1. \tag{5}
```

For prime $`q>n/2`$ this gives an absolute error at most $`2/(qn)\le4/n^2`$
in approximating $`U_n(\{q\})`$ by $`2d\log(n/d)/(qn)`$.
When $`2q<n`$, every summand in (4) is at most $`1/2`$, giving
$`nU_n(\{q\})\le1`$. When $`2q\ge n`$ we have $`d\le q`$ and

```math
d\log(n/d)\le d\log2+(q-d)/2\le q\log2.
```

Here we used $`\log(n/(2d))\le n/(2d)-1`$ and $`\log2\ge1/2`$.
Consequently $`nM(n,1)\le2\log2+4/n`$.

To get a lower bound for many labels at once, fix an integer $`B\ge2`$
and put $`K=B!`$, $`C=4BK`$. Assume $`n\ge(4BC)^2`$. Consider

```math
L=\lfloor n/C\rfloor,\quad a=\lfloor n/(2K)\rfloor+1,\qquad
q_j=K(a+j)+1\quad(0\le j<L).
```

These are distinct labels with $`n<2q_j\le n+n/B`$. Indeed
$`2q_j\le n+2KL+2`$, $`2BKL\le n/2`$ and $`2B\le n/2`$.
In particular $`q_j<n`$. Put $`\delta(q)=1-\varphi(q)/q`$.
The product formula for the totient gives
$`\delta(q)\le\sum_{p\mid q}1/p`$ over prime divisors. Every prime
dividing a $`q_j`$ exceeds $`B`$. For such a prime, divisibility selects a
single residue class of $`j`$ modulo $`p`$, hence at most $`L/p+1`$ indices.
Summing in the other order gives

```math
\sum_{j<L}\delta(q_j)
  \le L\sum_{i=B+1}^{n-1}\frac1{i^2}+\sum_{i=1}^{n-1}\frac1i
  \le L/B+\log n+1\le2L/B.
```

The square tail telescopes by $`1/i^2\le1/(i-1)-1/i`$. For the last
step take $`T=4BC`$. Since $`T^2\le n`$ and $`n\le2CL`$, we have
$`\log n+1\le\log T+n/T\le2n/T\le L/B`$.

At least $`L/2\ge n/(4C)`$ labels therefore have $`\delta(q)\le4/B`$.
For each of them $`q-d\le n/B\le2q/B`$ and $`\log(n/d)\ge\log2`$.
Equation (5) gives

```math
nU_n(\{q\})=\frac{2S}q
  \ge2\log2-\frac{2(q-d)}q\log2-2\delta(q)
  \ge2\log2-12/B.
```

Choose any $`r`$ such labels with $`4Cr\le n`$. By the disjoint singleton
contributions and the universal upper bound,

```math
(2\log2-12/B)r\le nM(n,r)\le2r.
```

Taking $`12/B<\varepsilon`$ gives a uniform range for every positive
error, and in particular the asserted lower estimate for $`r=o(n)`$.
For $`r=1`$ the sharper upper bound proves the limit.

## Scope

The lower phase cutoff in (2) is essential. The proofs use no numerical
scripts as certificates. The extremal statements concern maxima and
make no uniform claim about a fixed-size minimum. The cross-hole test
is necessary for equality and allows the blocking label to change with
the phase. No conclusion about a remaining outer wing of a Farey
interval is used.
