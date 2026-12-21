# Finite witness density and congruence bands

Daniel Dubats

Let $`V`$ be a finite set of positive integer speeds bounded by $`H`$. Write
$`\|x\|=\min_{k\in\mathbb Z}|x-k|`$. For an integer $`N\ge2`$ put

```math
p_N(V)=\left|\{t\in(0,1):\ \|vt\|>1/N\text{ for every }v\in V\}\right|,
```

where the bars denote Lebesgue measure. For $`M\ge1`$ count the numerators
$`0\le b<M`$ coprime to $`M`$ for which $`b/M`$ satisfies the same strict test.
Call the count $`K(M)`$ and write $`K_{\le D}=\sum_{M=1}^D K(M)`$.

**Finite density theorem.** If $`V`$ is nonempty and $`H\ge N`$, then

```math
\boxed{\quad s^2/24\le p_N(V)\le4\sqrt{s},\qquad s=K_{\le2H}/H^2.\quad}
```

In particular $`p_N(V)=0`$ exactly when $`K_{\le2H}=0`$.
The bounds are uniform in $`N,H`$ and $`V`$. Along any sequence satisfying the
hypotheses, vanishing miss is equivalent to $`K_{\le2H}=o(H^2)`$.

The [Lean package](lean/README.md) gives the declaration guide and
verification procedure. The [statement file](lean/Challenge.lean) and
[proved interface](lean/Solution.lean) use the same definitions. The
arguments below include the finite results from the Wave 5A, 5B and 5C
analyses with the Wave 6A corrections. They make no general stability
claim about almost-covers.

## 1. From a rational point to an interval

Rounding gives a nearest integer, including either choice at a tie.
Replacing the strict test by a weak one changes only a null set. An equality
at speed $`v`$ occurs at $`(k\pm1/N)/v`$, a countable collection, and the
endpoints of the unit interval also have measure zero. At a rational point
the strict test is exactly

```math
M<N|vb-kM|\qquad(v\in V,\ k\in\mathbb Z).
```

Set $`\kappa_M=\lfloor M/N\rfloor`$. The integer on the right before
multiplication by $`N`$ is at least $`\kappa_M+1`$. Define

```math
w_M=\min\left\{\frac{(\kappa_M+1)N-M}{MNH},\ \frac1{2D^2}\right\}.
```

**Robust transfer.** For $`D,H\ge1`$,

```math
2\sum_{M=1}^D w_M K(M)\le p_N(V).
```

Indeed each distance changes by at most $`H|t-b/M|`$. The open interval
of radius $`w_M`$ therefore consists of strict survivors. For nonempty $`V`$
the center is strictly between zero and one, at distance at least $`1/M`$
from the boundary. Distinct reduced fractions differ by at least $`1/D^2`$
by cross multiplication. The intervals are disjoint and their lengths
add. For empty $`V`$ the miss is one and the cap alone works since
$`K_{\le D}\le D(D+1)/2\le D^2`$.

**A boundary example.** Take $`V=\{2\}`$, $`N=H=3`$ and $`D=6`$. The clear
times form $`(1/6,1/3)\cup(2/3,5/6)`$, of measure $`1/3`$. The four
witnesses are $`1/4,3/4,1/5,4/5`$. The endpoints meet the weak test
but fail the strict one. All four witness radii attain the cap $`1/72`$,
so transfer certifies $`1/9`$.

**Lower density bound.** Take $`D=2H`$ and $`r=s/24`$. Counting at most $`M`$
numerators per denominator gives $`K_{\le2H}\le2H^2+H\le3H^2`$, so
$`r\le1/8`$. Call a witness thin if the positive integer
$`e=(\kappa_M+1)N-M`$ is less than $`2rN`$. The triple $`(\kappa_M,e,b)`$
determines the witness. There are at most $`2H/N+1\le3H/N`$ choices for the
first entry, at most $`2rN`$ for the second and at most $`2H`$ for the last.
At most $`12rH^2=K_{\le2H}/2`$ witnesses are thin. All others have
$`w_M\ge r/H^2`$, which gives $`p_N(V)\ge s r`$ by transfer.

## 2. Why every surviving time is close to a witness

Start with $`0/1,1/1`$ bracketing a time $`t`$. For a bracket $`a/q,b/r`$ with
$`bq-ar=1`$, insert $`(a+b)/(q+r)`$ whenever $`q+r\le2H`$ and retain a half
containing $`t`$. The determinant stays one and the denominator sum rises
strictly. The final bracket has $`q,r\le2H<q+r`$ and length $`1/(qr)`$.
Both endpoints are reduced. Any integer fraction $`k/w`$ strictly inside has
$`kq-wa\ge1`$ and $`wb-kr\ge1`$. Multiplying these by $`r,q`$ respectively
and adding gives $`w\ge q+r`$.

Suppose $`t`$ is clear and both endpoints fail. Choose speeds $`v,w`$ and
integers $`i,j`$ witnessing failure at the left and right endpoints. As speeds
are positive, $`vt-i>1/N`$ and $`wt-j<-1/N`$. The endpoint failures give

```math
(v+w)a/q < i+j < (v+w)b/r.
```

This puts a fraction of denominator $`v+w\le2H`$ strictly inside, a
contradiction. Thus one endpoint passes. Neither 0 nor 1 can pass for
nonempty $`V`$. This proves the zero-count case without dividing by the count.

Otherwise put $`R=\sqrt{K_{\le2H}}`$. Brackets with $`qr\ge RH`$ are covered
at clear times by intervals of radius $`1/(RH)`$ around witnesses, costing
at most $`2K_{\le2H}/(RH)`$. In each remaining bracket the larger denominator
exceeds $`H`$ and the smaller one, say $`q`$, is at most $`R`$. For each such
$`q`$ use the right intervals starting at $`i/q`$ and the left intervals ending
at $`(i+1)/q`$, $`0\le i<q`$, all of length $`1/(qH)`$. These cover either
orientation, including the end brackets. They cost at most $`2R/H`$ in total.
Adding yields $`4R/H=4\sqrt{s}`$.

## 3. Inversion and the first bands

A modulus is **free** when no speed is divisible by it. For a unit $`b`$
write $`s=b^{-1}\pmod M`$, now using $`s`$ for a residue. The integer test
excludes exactly the congruences

```math
v\equiv js\pmod M,\qquad |j|\le\kappa_M.
```

This includes the outermost indices when $`N`$ divides $`M`$. Inversion
permutes units, so counting passing $`s`$ gives $`K(M)`$. The zero index
kills every blocked modulus and is the only test below $`N`$. At $`M=1`$ the
unit representative is 0 and every nonempty speed set blocks it.

If $`v\equiv\pm js`$, then $`\gcd(v,M)=\gcd(j,M)`$ by reduction modulo each
divisor of $`M`$. For a free modulus a speed with $`g=\gcd(v,M)>\kappa_M`$
cannot obstruct a unit. For each other speed there are at most
$`\lfloor\kappa_M/g\rfloor`$ positive indices divisible by $`g`$. For either
sign the congruence $`vb\equiv\pm j`$ has at most $`g`$ solutions modulo
$`M`$, since any two agree modulo $`M/g`$. The total loss is at most
$`2\kappa_M`$ times the number of speeds with $`g\le\kappa_M`$.

Write $`f_M(v)=\min(v\bmod M,M-(v\bmod M))`$. Equality of folds means
congruence up to sign. In the first band $`N\le M<2N`$ a free modulus tests
only the fold of $`s`$. In the second band $`2N\le M<3N`$ it also tests the
fold of $`2s`$. Two useful specializations follow.

* For coprime $`x,z>0`$ and $`M=2x+z>H`$ in the second band, $`x`$ is a unit.
  The positive representatives of $`\pm x,\pm2x`$ are $`x,x+z,2x,z`$.
  Hence $`x^{-1}/M`$ passes exactly when all four are absent.
* For coprime $`0<x<y`$, $`M=x+y`$ in the first band and $`2x+y>H`$, the only
  possible blocking multiple is $`M`$. The next lifts $`x+M,y+M`$ are above
  $`H`$. Thus $`x^{-1}/M`$ passes exactly when $`x,y,M`$ are absent. This
  permits $`y\ge N`$. At fixed $`M`$ distinct such pairs give distinct
  representatives $`x<M/2`$, each worth two witnesses. The number of pairs
  is at most half the first-band count.

## 4. Collisions, walls and translation

Assume $`M\ge3`$ is free in the first band. A unit and its negative are
distinct, since otherwise $`M\mid2`$. Put $`r_M=\#\{v\in V:(v,M)=1\}`$,
let $`h_M`$ count occupied unit folds, and put $`c_M=r_M-h_M`$. Then

```math
K(M)+2h_M=\varphi(M),\qquad 2c_M+\varphi(M)=K(M)+2r_M.
```

A fold of positive multiplicity $`m`$ contributes $`m-1`$ collisions. There
are $`K(M)/2`$ empty folds and at most $`c_M`$ repeated folds. Repeated
folds account for at most $`2c_M`$ speeds since $`m\le2(m-1)`$ for $`m\ge2`$.

For $`d\mid M`$, every eligible speed is coprime to $`d`$. This proves
$`K(M)\ge[\varphi(M)-2r_d]_+`$, where the positive part truncates at zero.
Sum over free multiples of $`d`$ to lower bound the first-band count. At
$`d=2`$ this uses exactly the odd speeds. Below height $`3M`$ the only possible
blockers are $`M,2M`$ and below $`2M`$ only $`M`$ can block.

For $`d\ge3`$ let $`a`$ range over unit representatives below $`d/2`$ and
$`m_d(a)`$ count speeds with fold $`a`$ modulo $`d`$. Reduction of units is
onto. Indeed choose the specified unit modulo $`d`$ and impose residue 1 at
every prime dividing $`M`$ but not $`d`$ by the Chinese remainder theorem.
Multiplication by lifted units gives equal fiber sizes on folds. Each
fiber contains $`\varphi(M)/\varphi(d)`$ folds, of which at most $`m_d(a)`$
are occupied. Consequently

```math
K(M)\ge2\sum_a[\varphi(M)/\varphi(d)-m_d(a)]_+.
```

The single unit modulo 2 is its own negative, which explains the separate
parity formula.

**Translation.** Write $`A+C=2B`$, $`A,B\ge3`$, $`3B,3C>2H`$ and take $`C`$
free in the first band. These conditions include the stated progression
below $`3N`$ in either direction. Select $`z\in V`$ with $`k=z+C-A>0`$,
$`k+C>H`$, $`k\notin V`$, and with $`z`$ a unit at $`A,B`$ and $`k`$ a unit at $`C`$.
The formula $`k=z+2d`$ holds for the signed step $`d=B-A`$.

For $`1\le w\le H`$ congruent to $`k`$, the bounds $`w<k+C`$ and $`k<2C`$
give $`w=k`$ or $`w=k-C=z-A`$. For the opposite sign, $`0<w+k<3C`$ gives
$`w=A-z`$ or $`w=2B-z`$. The latter three candidates, if present, repeat
the fold of $`z`$ at $`A`$ or $`B`$. A self-collision would force $`A=2z`$ or
$`B=z`$, impossible by coprimality. If none is present, $`k`$ passes at $`C`$.
Each passing residue accounts for at most two translates, determined by
the residue and the quotient of $`k`$ by $`C`$. The number selected is at most
$`2c_A+2c_B+2K(C)`$.

## 5. A missing speed and the one-third law

Write $`T=V\cap(N,H]`$. Suppose $`u\notin V`$, $`1\le u<N/2`$ and let $`S`$
contain any moduli $`N+u<M<2N`$ coprime to $`u`$. Write $`u_S`$ for the number
where $`u`$ passes the inverse-residue test. Define

```math
m(N,L)=\max_{1\le W\le L}\#\{j\in\mathbb N:jN<W<2jN\},
```

with empty maximum zero. A failed test supplies a speed $`v=jM+e`$ with
$`e\in\{-u,0,u\}`$. Since $`u`$ is absent and $`M>N+u`$, one has $`j\ge1`$
and $`v>N`$. For fixed $`v,e`$ the value $`W=v-e`$ lies in $`[1,H+u]`$, and
each allowed $`j`$ determines at most one $`M=W/j`$. Thus

```math
|S|\le3m(N,H+u)|T|+u_S.
```

The charging argument even works for the avoidance predicate without
coprimality. Distinct eligible $`u<N/2`$ give different folds at each $`M`$.
For a family $`S_u`$ of such tests, $`2\sum_u u_{S_u}\le\sum_{M\in\cup_u S_u}K(M)`$.

The open interval for $`j`$ has length $`W/(2N)`$, giving
$`m(N,L)\le\lceil L/(2N)\rceil`$. For $`L\le3N`$ only 1 or 2 can occur
and they require opposite strict inequalities at $`2N`$. Hence the maximum
is at most one. It can be zero. If $`H\le CN`$, the multiplier of $`|T|`$
is at most $`3\lceil(2C+1)/4\rceil`$.

For $`N\ge3`$, $`H<3N`$, $`1\notin V`$ and $`p_N(V)=0`$, take $`u=1`$ and all
$`N+2,\ldots,2N-1`$. A passing test would give positive measure by transfer.
Since $`H+1\le3N`$, this yields $`3|T|\ge N-2`$. The multiplier alone gives
no fixed asymptotic proportion for arbitrary omissions.

## 6. Automatic witnesses above the height

Let $`C\ge1`$ be integral and $`H=CN`$. Choose integers $`U,L\ge0`$ with
$`CU\le L<N`$. For $`1\le u\le U`$ let $`B_u=\{u,2u,\ldots,Cu\}`$.
Whenever $`CN+L<M<(C+1)N`$, $`(u,M)=1`$ and $`B_u\cap V=\varnothing`$, the
inverse residue $`u`$ gives a witness. Indeed $`M`$ is free. For
$`1\le j\le C`$, $`ju\le L`$ and $`M-ju>CN`$. The only possible positive
hits are in $`B_u`$. Distinct seeds are distinct residues since $`U<M`$.

For any set $`S`$ of untouched seeds in $`[1,U]`$, the witness count over
$`(CN,(C+1)N)`$ dominates the number of coprime incidences in the smaller
window. Write $`F(U)=\prod_{p\le U}(1+1/(p(p-1)))`$ over primes $`p`$.
For $`U>0`$ the count is at least

```math
(N-L-1)\frac{|S|^2}{F(U)U}-U(1+\log U).
```

For $`U=0`$ use zero. Taking $`L=\lfloor\theta N\rfloor`$ and
$`U=\lfloor\theta N/C\rfloor`$, $`0<\theta<1`$, gives the fractional-window
form. Since $`F(U)`$ increases to a limit $`c_0\le2`$, the denominator
$`F(U)U`$ also gives the version with $`c_0 U`$. No infinite product evaluation
is needed for the finite result.

Here are the finite estimates used in this proof. Write $`\omega(n)`$ for
the number of distinct prime factors. In an integer interval $`(A,B]`$
the count coprime to $`n>0`$ differs from $`(B-A)\varphi(n)/n`$ by at most
$`2^{\omega(n)}`$. Expand the exclusion product over subsets of prime
factors. Each product $`d`$ of a subset contributes a multiple count
$`\lfloor B/d\rfloor-\lfloor A/d\rfloor`$ differing from $`(B-A)/d`$
by at most one. The main terms multiply to the totient ratio. Apply this
with $`A=CN+L`$ and $`B=(C+1)N-1`$. Each subset gives a distinct divisor,
so the summed errors are bounded by $`\sum_{d\le U}\lfloor U/d\rfloor \le U(1+\log U)`$ by integral comparison.

Expand $`n/\varphi(n)=\prod_{p\mid n}(1+1/(p-1))`$. A subset with product
$`d`$ occurs at most $`U/d`$ times. Hence

```math
\sum_{n\le U}\frac n{\varphi(n)}
  \le U F(U).
```

In fact $`1\le F(U)<2`$. The product through 11, over $`2,3,5,7,11`$, is
less than $`19/10`$ by multiplication. Pair every larger prime $`p`$ with
$`p-1`$. These pairs are disjoint, and the summand $`1/(k(k-1))`$ is larger
at the predecessor. Thus the sum of $`1/(p(p-1))`$ over the larger primes
is at most half the telescoping sum over integers $`k\ge11`$, or $`1/20`$.
The remaining product is at most $`\exp(1/20)\le20/19`$ by the exponential
and geometric series bounds. Cauchy–Schwarz gives
$`\sum_{u\in S}\varphi(u)/u\ge |S|^2/(F(U)U)`$.

Finally, let $`D>0`$ be divisible by all primes through $`C`$. For distinct
seeds coprime to $`D`$ the blocks $`B_u`$ are disjoint. Indeed $`iu=jv`$
forces $`u\mid v`$ and $`v\mid u`$ since both seeds are coprime to $`i,j`$.
Each speed in $`[1,L]`$ can touch at most one block. Applying the same
interval estimate, the number of untouched coprime seeds is at least
$`U\varphi(D)/D-2^{\omega(D)}-|V\cap[1,L]|`$.

## 7. Coprime pairs with coefficient one half

For a family $`S`$ of free first-band moduli at least three, let $`E_+(S)`$
and $`E_-(S)`$ count coprime pairs $`x<y`$ in $`V`$ with $`x+y\in S`$ and
$`y-x\in S`$ respectively. Then

```math
2(E_+(S)+E_-(S))+\sum_{M\in S}\varphi(M)
  \le\sum_{M\in S}(K(M)+2r_M).
```

At fixed $`M`$ either equation puts the endpoints in the same unit fold.
Assign each edge to $`y`$. A sum has $`y<M`$ and a difference has $`y>M`$,
and either determines $`x`$ uniquely. Thus this assignment is injective.
The smallest speed of each occupied fold receives no edge, leaving
at most $`c_M`$ edges. Sum the collision identity. This needs no upper
bound on the number of lifts in a fold.

**Filtered window.** Let $`N\ge3`$, $`|V|\le N`$, $`0<\varepsilon\le1`$,
$`P\ge5`$ an integer with $`4\le\varepsilon(P+1)`$ and $`Q>0`$ divisible by
all primes through $`P`$. Write $`T=((2-\varepsilon)N,2N)\cap\mathbb N`$,
and keep in $`S`$ the free members of $`T`$ coprime to $`Q`$. Put
$`R=\varphi(Q)/Q`$, $`E=2^{\omega(Q)}+1`$, $`a=R\varepsilon^2/(32E)`$.
The formal estimate gives

```math
2(E_+(S)+E_-(S))\le\sum_{M\in T}K(M)+R\varepsilon^2N^2+cN,
  \qquad c=3+2E+2E/a.
```

The constant works uniformly in $`N,H,V`$. The statement quantifies
existentially over $`c`$. The original real prime threshold at least
$`4/\varepsilon`$ for $`\varepsilon<1/2`$ is covered by taking its floor.

Put $`A=\lfloor(2-\varepsilon)N\rfloor`$, $`B=2N`$, $`L=B-A\le\varepsilon N+1`$.
By the exact budget it suffices to bound $`\sum_{M\in S}(B-\varphi(M))`$.
For the part $`B-M`$, sum the counts in $`(A,j]`$ from $`j=A`$ through $`B-1`$.
The interval estimate gives at most $`RL^2/2+(E-1)L`$.

The remaining part $`M-\varphi(M)`$ counts nonunits in $`[1,M]`$.
Each lies among multiples of a prime $`p>P`$ dividing $`M`$. The loss per
such prime is at most $`B/p`$. Writing $`M=pm`$ leaves $`m`$ coprime to $`Q`$
in $`(\lfloor A/p\rfloor,\lfloor B/p\rfloor]`$, so there are at most
$`RL/p+E`$ choices. Sum over primes $`P<p\le B`$ to get

```math
BRL\sum_p p^{-2}+BE\sum_p p^{-1}.
```

All these primes are odd. Pair each with its predecessor. The disjoint
pairs contribute at least $`2/p^2`$ each to the telescoping sum of
$`1/(k(k-1))`$ over $`P\le k\le B`$. Thus $`\sum_p p^{-2}\le1/(2(P-1)) \le3\varepsilon/16`$. The elementary bound $`1/p\le a+1/(ap^2)`$ gives
$`\sum_p1/p\le aB+1/a`$. Substituting, the quadratic coefficients are
$`R\varepsilon^2`$ times $`1/2`$, $`3/8`$ and $`1/8`$. For the remaining terms
use $`L\le2N`$, $`L^2\le\varepsilon^2N^2+3N`$ and
$`R\varepsilon L\le R\varepsilon^2 N+1`$. Their total is at most $`cN`$.

## 8. Four families with zero bands

* The odds below $`2N`$ have zero first-band count. Odd moduli there are
  present, and every unit of an even modulus is odd and represented.
* For $`(N,2N]`$, every positive modulus through $`2N`$ is blocked. Use
  the modulus itself above $`N`$ and its first multiple above $`N`$ otherwise.
* Doubling that interval preserves these blockers and blocks every even
  modulus through $`4N`$ by applying the preceding argument to its half.
* For $`(2N,3N]`$, the first multiple above $`2N`$ works for $`M\le N`$.
  Doubling works for $`N<M\le3N/2`$, and every $`2N<M\le3N`$ is present.

These statements concern the indicated ranges alone. They do not give
a necessity criterion for almost-covers.

## License

The [MIT license](lean/LICENSE) applies to the report and Lean package.
