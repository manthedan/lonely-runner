# Propagation from a single missing label

[Main results and proof index](README.md)

We prove the [strip assertion (3)](README.md#3-limiting-inputs). Suppose a positive measure set of eligible $`q`$ is missing and use a typical such $`q`$. Write $`T`$ for its prime divisors and use

```math
\int D\le\delta=.00111
```

from [the column count](columns.md). In every application to an index $`v`$ we check that $`0<v<.99`$ and $`(v,q)=1`$, so that $`D(v)=(F(v)+F(q+v)-1)_+`$.

## 1. Tools

Apply [the two regions of (2)](README.md#3-limiting-inputs) with $`Y=q+a`$. For positive $`H`$ and shift $`a`$, if

```math
a>.006,\quad H+a<.99,\quad (H,q+a)=1,\qquad
H+2a<.998\quad\text{or}\quad 2H+a>1.012,
```

where the first three requirements apply to both cases, then

```math
\max(F(H),F(q+a),F(q+a+H))=1. \tag{1}
```

Indeed $`q+a>C/2`$, and the two last alternatives give the mixed and ordinary regions respectively. All choices below can be made using Fubini on the positive measure sets of hypotheses. For the pair tests the substituted forms have full rank in the varying labels. In particular we vary $`q`$ before fixing typical other labels. All affine substitutions in one variable with slope a signed power of two preserve product measure onto their images, on the congruence classes where defined.

Here are four elementary prime estimates. See [the exact check](check_mill.py).

1. For Haar compact coordinates,

```math
\Pr(\rho<.4)<.003,\qquad
\Pr\Big(\prod_{p>3,\ p\mid v}(1-1/p)\le.70\Big)<.09. \tag{2}
```

Enumerate primes through 19 in the indicated products. If their partial product is $`a_0`$ above the threshold $`a`$, failure implies $`\sum_{p>19,\ p\mid v}1/p\ge1-a/a_0`$. For the first test use the upper second moment $`(\sum_{p>19}p^{-2})^2+\sum_{p>19}p^{-3}`$. For the second use the first moment. Prime sums stop at 10000 with integral upper bounds on the remaining integer tails.
2. A uniform choice avoiding one specified residue at odd primes dividing $`A`$ and one at odd primes dividing $`B`$ succeeds with probability at least $`.65\rho(A)\rho(B)`$. This follows from $`\prod_{p>2}(1-1/(p-1)^2)>.65`$ by multiplying through 200 and using $`1-1/199`$ for the rest. The bound persists when a subset of primes is omitted.
3. At $`p\in T`$, avoiding up to $`j=2,3,5,6`$ residues each has total probability at least $`.799,.69,.50,.426`$ respectively. For $`j=2,3,5`$ the factor $`1-j/p`$ is at least $`(1-1/p)^a`$ with $`a=2.12,3.5,6.5`$ respectively. To check on $`0\le x\le1/11`$ take the logarithmic derivative of $`(1-jx)/(1-x)^a`$. Its numerator is affine and decreasing so it suffices to check the endpoints. Use $`\rho(q)\ge.90`$. For $`j=6`$ and $`11\notin T`$ use the same argument with $`a=7.75`$ on $`0\le x\le1/13`$. If $`11\in T`$ the remaining primes have product at least $`.99`$, so they are at least $`101`$. Use $`a=6.2`$ for those primes and $`5/11`$ for eleven.
4. We also need

```math
\Pr(\rho<.50)<.025,\quad \Pr(\rho<.49)<.020,\quad
\Pr(\rho<.43\text{ or }\rho_{>17}<.89)<.004, \tag{2a}
```

where $`\rho_{>17}`$ denotes the product restricted to primes above seventeen. For each bound use the enumeration through 61 with ten moment bounds from [the tail calculation](averaging.md#4-the-tail-probabilities-for-the-strip), beginning at three or nineteen as appropriate. In the last test add the two risks.

## 2. A five-term bound

Let $`H`$ be missing with real size $`0<r<.126`$. Use

```math
r+.012<M,\qquad r+2M<.998,\qquad u=(M-H)/2.
```

If $`H`$ is even require $`M\equiv H\bmod4`$. Otherwise require $`M`$ odd. Call $`M`$ admissible when it also satisfies

```math
(H,q+u)=(H,q+2u)=1,\qquad
M-H,\ M,\ M+H\text{ all primitive to }q.
```

Then

```math
F(M)\le E(M):=D(u)+D(u+H)+D(M-H)+D(M)+D(M+H). \tag{3}
```

Indeed all five indices are primitive to $`q`$ since it is odd. Apply (1) with $`a=u,2u,M`$, the last primitivity condition following from $`(H,q+2u)=1`$. If $`F(q+M)=1`$, then $`D(M)=F(M)`$. Otherwise $`F(q+2u)=F(q+2u+2H)=1`$ and one of $`F(q+u),F(q+u+H)`$ is one. For one of $`v=u,u+H`$ we thus have $`D(v)+D(2v)=F(v)+F(2v)\ge1`$ by the pure pair, since $`v<.32`$. This proves (3).

When $`M,L`$ are both required admissible, with $`L`$ an affine function of $`M`$ of slope a signed power of two, the restrictions at primes in $`T`$ exclude at most six residues per prime. The primitivity to $`H`$ is automatic there since $`u,2u`$ are units. At two there is no extra restriction since for even $`H`$ the specified $`u`$ is even. At other odd primes the admissibility conditions cost at most $`4e(H)`$ by the union bound. If also $`(M,q+X)=1`$ is required with compatible parity, this gives a lower bound on the proportion within the prescribed two-adic class of

```math
.426\big(\rho(q+X)-4e(H)\big). \tag{4}
```

At primes in $`T`$ the extra condition holds since $`M`$ is a unit there. Without the extra condition replace $`\rho(q+X)`$ in (4) by one.

We often integrate

```math
E(M)+E(L)+D(2L). \tag{5}
```

Fix $`M`$ modulo four for odd $`H`$, and modulo eight for $`H\equiv2\bmod4`$. The two half-size images in $`E(M)`$ are disjoint by parity in the first case and modulo four in the second. Its three other images are disjoint modulo four and eight respectively. Thus its multiplicity is at most two.

Suppose $`L`$ ranges over an interval $`(a,a+b)`$ with $`a\ge3b/2`$ and $`a>r`$. Then $`E(L)+D(2L)`$ has multiplicity at most **two**. In fact, among $`L-H,L,L+H`$ the center is disjoint from the others by parity or modulo four. The image $`2L`$ can meet only $`L+H`$, by real sizes. The halves $`(L\pm H)/2`$ both lie below $`L+H`$ throughout. For both halves and a third image to meet would require that third image to be $`L-H`$ since the lower half lies below $`L`$. This would require both $`2r<b`$ from overlap of the halves, and $`b+r>a`$ from overlap of the lower half with $`L-H`$. These contradict $`a\ge3b/2`$. Thus (5) costs at most $`4\delta`$ under this interval requirement, and $`3\delta`$ if in addition the two halves from $`E(M)`$ lie entirely below its three other images.

First dispose of $`4\mid H`$, throughout $`r<.126`$ with $`e(H)\le.062`$. Take $`M`$ divisible by four with $`M,2M`$ admissible. The union of the two tests at a prime dividing $`q`$ excludes at most five residues, since the central unit conditions are identical. Use §1 part 3 and the union bound $`4e(H)`$ elsewhere. The pure pair gives $`E(M)+E(2M)\ge1`$.

* For $`r<.065`$ take $`.09<M<.23`$. The available measure is at least $`.14\cdot.50(1-4(.062))/4>10\delta`$, already impossible.
* For $`.065\le r<.126`$ take $`.141<M<.216`$. The measure is at least $`.075\cdot.50(1-4(.062))/4>5\delta`$. The five terms of $`E(M)`$ have multiplicity at most three. Its two halves are disjoint and the two outside shifts $`M\pm H`$ are disjoint. A triple overlap lies below $`.216-r\le.151`$, because both halves lie below $`M+H`$. The terms of $`E(2M)`$ also have multiplicity at most three. Both halves $`M\pm H/2`$ lie below $`2M`$ throughout, so below $`2M`$ the only other possible image is $`2M-H`$. Any triple overlap lies above $`.282-r\ge.156`$. Thus the total multiplicity is at most five, a contradiction.

The real inequalities for admissibility hold on both ranges.

## 3. Small missing evens

Suppose $`H\equiv2\bmod4`$, $`0<r<.065`$ and $`e(H)\le .024`$. We claim

```math
F(q+X)=1\qquad
(.69<X<.98,\ X\equiv2\bmod4,\ \rho(q+X)>.70). \tag{6}
```

Take

```math
.34<M<.46,\qquad M\equiv X-4\bmod8,\qquad L=(X-M)/2.
```

Then $`L\equiv2\bmod4`$ and $`.115<L<.32`$. Require $`M,L`$ admissible and $`(M,q+X)=1`$. By (4) the measure is at least

```math
.12\cdot .426(.70-4(.024))/8>3\delta.
```

If (6) fails then $`F(M)=1`$ or $`F(q+2L)=1`$ by (1) with first label $`M`$ and shift $`2L`$, since $`M+X>1.03`$. In the second case $`D(2L)=F(2L)`$ and $`F(L)+F(2L)\ge1`$. Either way (5) is at least one, contradicting its integral bound. Indeed the $`L`$ range has length $`.06`$ with lower endpoint above $`.115`$, and the halves in $`E(M)`$ have sizes below $`.263`$ while the other images there exceed $`.275`$.

Choose

```math
.69<X<.743,\qquad X\equiv2\bmod4,\qquad
V=2X-q,\qquad X'=2V.
```

We have $`.379<V<.487`$, $`.758<X'<.974`$ and $`X'\equiv2\bmod4`$. Require $`X`$ primitive to $`q`$, so $`V,X'`$ are too. Also require $`3\mid X`$ and $`\rho(q+X),\rho(q+X')>.70`$. Both tested labels are units at three and at all primes in $`T`$. At other primes above three use (2) separately. Thus the measure is at least

```math
.053\cdot .90(1-2(.09))/12>\delta.
```

By (6), $`D(X)=F(X)`$ and $`D(X')=F(X')`$. Since $`q+V=2X`$, the pure pairs at $`X>C/3`$ and $`V<(1-c)/2`$ give

```math
D(X)+D(V)+D(X')\ge1.
```

The images are disjoint in size, a contradiction.

## 4. A small missing odd label

Suppose $`H`$ odd, $`0<r<.065`$, $`e(H)\le .024`$. We claim

```math
F(q+X)=1\qquad
(.008<X<.99,\ X\text{ odd},\ \rho(q+X)\ge.50). \tag{7}
```

In the following choices require $`M,L`$ admissible and $`(M,q+X)=1`$.

* For $`X<.39`$ take $`L=(M+X)/2`$, $`M\equiv2-X\bmod4`$ and

```math
\max(.082,.18-X)<M<\min(.465,.998-2X).
```

Then $`M+2X<.998`$, so (1) applies with first label $`M`$ and shift $`X`$.
* For $`X\ge.39`$ take $`L=(X-M)/2`$, $`M\equiv X-2\bmod4`$ and

```math
\max(.082,\min(2X-.998,1.012-X))<M<\min(.465,X-.18).
```

Then $`2X-M<.998`$ or $`M+X>1.012`$, so (1) applies with first label $`M`$ and shift $`2L`$.

Both $`M,L`$ are odd and in $`(.082,.465)`$, with $`L>.09`$. The real width for $`M`$ exceeds $`.12`$ in both cases, by evaluating the piecewise affine bounds at their breaks. Restrict to a subinterval of length $`.12`$, giving an $`L`$ interval of length $`.06`$ as in §2. By (4) the measure of choices exceeds

```math
.12\cdot .426(.50-4(.024))/4>4\delta.
```

Failure of (7) thus gives $`F(M)=1`$ or $`F(q+2L)=1`$ and the same contradiction via (5).

Translate (7) by $`q`$ to count high evens. Also use $`F(X)=D(X)`$ when $`X`$ in (7) is primitive to $`q`$. The pure pair on odd $`.008<X<.495`$ then gives

```math
\begin{aligned}
  \int_{1<v<2,\ 2\mid v}(1-F(v))\,dv
  &\le .018/2+.982(.025)/2,\\
  \int_{0<v<1,\ v\equiv2\bmod4}(1-F(v))\,dv
  &\le .026/4+.487(.10+.025)/2+\delta.
\end{aligned} \tag{8}
```

Here multiplication by two preserves product measure onto its image, and the excluded proportion in the lower estimate is at most $`1-\rho(q)+.025`$.

Now suppose a label $`J`$ divisible by four is missing, of size $`0<s<.95`$ with $`\rho(J)\ge.4`$. Take $`v\equiv2\bmod4`$ with

```math
.016<v<.99-s,\qquad 2v+s<.998\quad\text{or}\quad v+2s>1.012.
```

The interval applies to both choices. For $`s\ge.5`$ the second condition holds throughout. Below $`.5`$ the permitted length is

```math
.974-s-\big(\min(.99-s,1.012-2s)-(.998-s)/2\big)_+>.44.
```

Thus the length is always above $`.024`$. Require $`v,v+J`$ primitive to $`q`$ and $`(J,q+v)=1`$, and require $`\rho(q+v/2),\rho(q+(v+J)/2)\ge.50`$. The eligible measure is at least

```math
.024\big(.799(.4)-2(.025)\big)/4>\delta.
```

Indeed the primes of $`T`$ require avoiding at most two residues each and the remaining primitivity condition costs a factor at least $`.4`$ at the other odd primes. Bound both failures of the $`\rho`$ tests by (2a) on the entire congruence class. For $`s<.5`$ use $`.44`$ in place of $`.024`$ to get measure above $`4\delta`$.

For some $`a=v,v+J`$ we have $`F(q+a)=1`$ by (1). Then $`D(a)=F(a)`$, $`D(a/2)=F(a/2)`$ by (7), and these sum to at least one by the pure pair. Integrating the four possible terms costs at most $`4\delta`$. For $`s\ge.5`$ they have disjoint images, by parity for the halves versus the whole positions and by real disjointness of the two translates, so the cost is then at most $`\delta`$. Both cases give a contradiction. Thus the missing mass at low multiples of four is at most $`(.05+.95(.003))/4`$. Adding (8) contradicts [separation (1)](README.md#3-limiting-inputs) for the even template.

We conclude that for both parities

```math
F(H)=1\qquad(0<H<.065,\ e(H)\le .024). \tag{9}
```

## 5. Enlarging the initial interval

We claim

```math
F(H)=1\qquad(0<H<.126,\ e(H)\le .062). \tag{10}
```

If such an $`H`$ were missing, §2 excludes $`4\mid H`$. Take

```math
.013<X<.065,\qquad X\equiv H\bmod4,\qquad (X,q)=1,\qquad
e(X)\le.024,\quad\rho(q+X)\ge.70.
```

The proportion in this congruence class is at least $`.90(.10)`$. To check this, require $`X`$ a unit through all odd primes at most 47 and at all primes of $`T`$, and $`q+X`$ a unit at three. This costs a factor at least

```math
\frac{.90}2\prod_{2<p\le47}(1-1/p).
```

The conditional chance of $`e(X)>.024`$ is at most $`\sum_{p>47}p^{-2}/.024`$. For $`\rho(q+X)`$, divisibility of $`q+X`$ at primes from five through nineteen has probabilities at most $`1/(p-1)`$, independently. At primes of $`T`$ the sum is automatically a unit. Enumerate the six primes and use Markov on the sum of reciprocal prime divisors above nineteen, of conditional expectation at most $`\sum_{p>19}1/(p(p-1))`$. Subtracting the two failure bounds gives the stated proportion by [the exact check](check_mill.py).

Thus the measure exceeds $`\delta`$ and we may choose $`D(X)<1`$. By (9) we have $`F(X)=1`$, so $`F(q+X)<1`$. Take

```math
.267<M<.433,\qquad L=(M+X)/2.
```

If $`H`$ is odd require $`M\equiv2-X\bmod4`$. For $`H\equiv2\bmod4`$ require $`M\equiv2H-X\bmod8`$. These ensure the necessary congruences for $`M,L`$, and $`.14<L<.249`$. With both admissible and $`(M,q+X)=1`$ the measure is at least

```math
.166\cdot .426(.70)(.737)/8>4\delta.
```

Here we strengthened (4) by imposing the extra primitivity first at the odd primes outside $`T`$. Conditional on $`(M,q+X)=1`$, the cost at each remaining $`p\mid H`$ is at most four residues among at least $`p-1`$. Every such $`p`$ is at least seventeen by $`e(H)\le.062`$. We have

```math
\prod_{p>2,\ p\mid H}(1-4/(p-1))
  \ge \exp(-4.9e(H))>.737.
```

Indeed $`\log((1-5x)/(1-x))+4.9x`$ is concave on $`[0,1/17]`$ and nonnegative at both ends. The checker uses Taylor lower bounds on the exponential.

Since $`M+2X<.565`$, (1) gives $`F(M)=1`$ or $`F(q+2L)=1`$. Again (5) is at least one throughout. The $`L`$ interval has length $`.083`$ and lower endpoint above $`.14`$, so §2 applies and proves (10).

Call a label regular if $`\rho\ge.43`$ and $`\rho_{>17}\ge.89`$. By (2a) irregular labels have proportion below $`.004`$. We next prove

```math
F(H)=1\qquad(0<H<.08,\ H\text{ regular}). \tag{11}
```

For a missing regular $`H`$ in this range take even $`.006<u<.126-r`$ with

```math
e(u),e(u+H)\le .062,\qquad
(u,q)=(u+H,q)=(H,q+u)=1.
```

At odd primes through seventeen require $`u,u+H`$ both units. If $`p\mid H`$ require $`q+u`$ a unit as well. This forbids at most two residues. Above seventeen, first impose primitivity of $`u,u+H`$ to $`q`$, costing a factor at least $`.799`$. At primes of $`T`$ larger than seventeen both labels are thus units. The remaining condition $`(H,q+u)=1`$ at other primes larger than seventeen costs a factor at least $`.89`$ by regularity. At each $`p>17`$ divisibility of either specified label $`u`$ or $`u+H`$ has conditional probability at most $`1/(p-1)`$, independently over primes, since outside $`T`$ only a single residue can have been removed. The probability for a specified label that $`e>.062`$ is then below $`.047`$. Use the [ten-moment calculation](averaging.md#4-the-tail-probabilities-for-the-strip) for the sum of reciprocals itself, enumerating from nineteen through 61 with probabilities $`1/(p-1)`$ and replacing $`p^{-i-1}`$ by $`1/(p^i(p-1))`$ in the larger-prime sums. Bound the integral remainder there by $`1/(i\,9999^i)`$.

Consequently a lower bound for the measure per unit length is

```math
\tfrac12\prod_{2<p\le17}(1-2/p)\cdot.799(.89)
  \left(1-2(.047)\right)>.028.
```

If $`r\le.04`$ the real length is at least $`.08`$, giving measure above $`2\delta`$. Otherwise restrict it to length $`.04`$, giving measure above $`\delta`$ on a set disjoint from its translate by $`H`$. By (10) both $`u,u+H`$ are full and by (1) $`D(u)+D(u+H)\ge1`$. Integration contradicts either bound, proving (11).

## 6. Continuing to the unit interval

We show that (11) holds with $`.95`$ in place of $`.08`$. Otherwise let $`r_0`$ be the essential infimum of sizes of missing $`H`$ among regular labels. Take typical such $`H`$ with $`r_0\le r<\min(.95,r_0+.00005)`$. Thus any required label below $`r-.00005`$ that is regular can be taken full, up to null sets.

### Sizes below $`.37`$

Use even labels $`u,v`$ with sizes in

```math
\begin{array}{c|cc}
  &u&v\\\hline
  .08\le r<.23 &(.077r,.168r)&(.669r,.999r)\\
  .23\le r<.37 &(.04r,.12r)&(.64r,.84r).
\end{array}
```

Put $`M=H+u`$, $`J=H+v`$, $`w=2M-J`$. Then $`w`$ lies in $`(.155r,.667r)`$ or $`(.24r,.60r)`$ respectively. All three shifts $`u,v,w`$ are in $`(.006,r-.00005)`$. We have $`M<.495`$, $`J<.99`$, $`2M<.99`$. We use (1) with first label and shift $`(H,u),(H,v),(J,w)`$. For the first two $`r+2v<.998`$. For the third use $`J+2w=3r+4u-v<.998`$ if $`r<.28`$ and $`2J+w=3r+v+2u>1.012`$ otherwise.

First require

```math
(u,q)=(M,q)=(H,q+u)=1,\qquad
u\text{ regular},\quad \rho(q+2M)\ge.49.
```

The available measure is at least

```math
\tfrac{.00728}2\big(.79(.43)-.024\big)>\delta.
```

Indeed the primes in $`T`$ exclude at most two residues, the remaining primitivity condition costs a factor at least $`.43`$ and (2a) bounds both failure probabilities. The three images $`u,M,2M`$ are disjoint in size. Choose $`u`$ with $`D(u)+D(M)+D(2M)<1`$. Since $`F(u)=1`$, $`F(q+u)<1`$. Hence $`F(q+M)=1`$ by (1), so $`F(M)=D(M)`$. The pure pair yields $`F(2M)\ge1-D(M)>D(2M)`$, whence $`F(q+2M)<1`$.

Now require

```math
(v,q)=(J,q)=(w,q)=1,\quad (H,q+v)=(J,q+2M)=1,\quad
v,w\text{ regular}.
```

At primes in $`T`$ exclude at most three residues, making the two further primitivity conditions automatic there since $`M`$ is primitive to $`q`$. At other odd primes apply §1 part 2 with $`A=H,B=q+2M`$. At two use $`v`$ even and $`q`$ odd. Thus the available measure is at least

```math
\tfrac{.0264}2\big(.69(.65)(.43)(.49)-.008\big)>\delta.
```

The images $`v,J,w`$ have disjoint real ranges. Choose $`v`$ with $`D(v)+D(J)+D(w)<1`$. Both $`F(v)`$ and $`F(w)`$ equal one. Then $`F(q+v),F(q+w)<1`$. By (1) we have $`F(q+J)=1`$ and thus $`F(J)=D(J)<1`$. Since $`(J,q+w)=(J,q+2M)=1`$, a final application of (1) gives $`F(q+2M)=1`$, a contradiction.

### Sizes from $`.37`$ to $`.95`$

Choose $`u`$ even with

```math
a<M=H+u<a+.009,\qquad
a=\max(.671,r+.007),\qquad V=2M-q.
```

The sizes of $`u,V`$ are between $`.006`$ and $`r-.00005`$. Indeed $`V<.361`$ when $`a=.671`$, and $`V<2r-.967`$ otherwise. We have $`M<.99`$ and $`r+M>1.012`$. Require $`u,M`$ primitive to $`q`$, so $`V`$ is too, and $`(H,q+u)=1`$, $`u,V`$ regular. The measure is at least $`.009(.79(.43)-.008)/2>\delta`$. The images $`u,M,V`$ are disjoint because $`M`$ is larger than the other two throughout and $`u,V`$ have opposite parities. Choose $`D(u)+D(M)+D(V)<1`$. Since $`F(u)=1`$, (1) gives $`F(q+M)=1`$. Since $`F(V)=1`$ too,

```math
D(M)+D(V)=F(M)+F(2M)\ge1
```

by the pure pair at $`M>C/3`$, a contradiction.

This proves the extension. By (2a) the missing mass on the unit interval is at most $`.05+.95(.004)<.075`$, contrary to [separation (1)](README.md#3-limiting-inputs). The strip assertion follows.
