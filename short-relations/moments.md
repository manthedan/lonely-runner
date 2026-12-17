# Triple counts at distinct centers

[Main theorem](README.md) · [Finite checks](check.py)

Use the [scale-mass theorem](../scale-mass/), especially its pair estimates (6) and (7). Suppose $`N\to\infty`$ and $`U`$ consists of at most $`N`$ different positive integer speeds satisfying

```math
\#\{(v,w)\in U^2:H(v,w)\le LN\}=o_L(N^2),\qquad
H(v,w)=\max(v,w)/\gcd(v,w)
\tag{1}
```

for each fixed $`L`$. Assume that $`p_N(U)\to0`$ at radius $`1/N`$. As in the scale-mass theorem, these hypotheses apply after pruning any near-cover having no positive fraction in a grid $`g[1,O(N)]`$.

At each rational center on the circle retain only the interval with least speed there. Let $`X=X(t)`$ count retained intervals covering uniform $`t`$, and $`M=\mathbb E X\le2`$. Put $`(x)_2=x(x-1)`$ and

```math
T(x)=(x)_2\min\big((x-2)_+,13/2\big).
```

**One displacement.** Under the hypotheses above,

```math
\mathbb E T(X)\ \ge 18-18M+\frac{13}2M^2+\frac{(6-M)^2}{34}-o(1)
\ \ge\ M^3+\frac8{17}-o(1). \tag{2}
```

Thus after each ordered pair of active labels is charged for at most $`13/2`$ other labels, a fixed surplus over the product of means is still necessary. In particular high multiplicity alone cannot give this surplus unless it also carries significant pair mass.

## 1. Two nearby times

Write $`\ell_v=2/(Nv)`$, and let $`\alpha_v`$ be the fraction of centers retained at speed $`v`$. The retention mask is a function of the gcd of numerator and speed. Define

```math
s(u)=\sum_{v\in U}v\alpha_v\min(u,\ell_v),\quad u\ge0.
```

Its values rise continuously from zero to $`M`$, reached by $`2/N`$. For any $`0<s_0<M`$, choose $`0<h\le2/N`$ with $`s(h)=s_0`$. Take $`u`$ uniformly on $`[h,(1+\theta)h]`$, independently of $`t`$, with $`0<\theta<1`$ fixed. Let $`A,B,C`$ count, respectively, the retained intervals covering both $`t,t+u`$, just $`t`$, just $`t+u`$. Then $`X(t)=A+B`$, $`X(t+u)=A+C`$. The conditional means given $`u`$ are $`M-s(u),s(u),s(u)`$.

**Pair claim.** For each of $`A,B,C`$ the second falling factorial moment equals the average of the square of its conditional mean plus $`o_\theta(1)`$. Each mixed second moment likewise equals the average of the product of conditional means plus $`o_\theta(1)`$.

For later use, two fixed labels hit at different centers at the same time with probability at most $`4/N^2`$. Indeed the differences of their centers form the lattice of mesh $`1/\operatorname{lcm}(v,w)`$ with multiplicity $`\gcd(v,w)`$. Include integer translates to account for wraparound, and omit zero. The overlap length of the two centered intervals as a function of displacement is even and nonincreasing on the positive half-axis. Bound the two sums by the corresponding integrals times the reciprocal mesh. The full integral equals $`\ell_v\ell_w`$.

To prove the claim, at speed $`v`$ the three individual sets tested relative to a center are the intersection and the two differences of $`I_v=[-\ell_v/2,\ell_v/2]`$ and $`I_v-u`$. For speeds $`v,w`$ put $`a=\max(\ell_v,\ell_w)`$, $`b=\min(\ell_v,\ell_w)`$. An ordered pair contributes the integral of the overlap of the corresponding two sets at the signed center displacement. For these second moments identical centers are omitted, since each center has a unique retained interval and the three types are disjoint.

* If $`a\ge h`$, each overlap kernel is supported in $`[-3a,3a]`$ and has sup norm and total variation $`O(b)`$, uniformly in $`u`$. Indeed each set is a union of at most two intervals of total length at most its original $`\ell`$. Apply (6) of the scale-mass theorem separately to both signs, reversing labels on the negative side, and then average in $`u`$. The main term for the pair is $`vw\alpha_v\alpha_w`$ times the product of the two tested lengths, because the integral of an overlap is the product of lengths.
* If $`a<h`$, the intersection type is empty and each difference is one of the two entire intervals. For equal types the original (6) applies. For opposite types write $`J`$ for the even overlap kernel of $`I_v,I_w`$. It has integral $`ab`$, with support in $`[-a,a]`$. With one choice of sign the averaged overlap is

```math
K(x)=\frac1{\theta h}\int_h^{(1+\theta)h}J(x-u)\,du.
```

It has support in $`[0,3h]`$, sup norm at most $`ab/(\theta h)`$ and variation at most $`2ab/(\theta h)`$, by the difference of the two endpoint translates of $`J`$. Reverse the pair for the other sign.

The claim includes pairs of different intervals at the same label. They are included in the exceptional pairs below, exactly as in the scale estimate. For the last kernel put $`g=\gcd(v,w)`$, $`l=\operatorname{lcm}(v,w)`$, $`R=H(v,w)/N`$. At displacement $`D/l`$ there are $`g`$ representatives with average mark product $`P_D`$ as in (7) of the scale-mass theorem. Take $`T_0=3hl`$, which lies between $`R`$ and $`l`$ for large $`N`$ since $`al=2R`$ and $`h\le2/N`$. The prefix estimate there gives

```math
\sum_{1\le D\le T}P_D=T\alpha_v\alpha_w+o(T_0),\qquad 0\le T\le T_0
```

on the nonexceptional pairs as $`R\to\infty`$. Partial summation therefore gives main term $`gl\alpha_v\alpha_w ab`$ with error $`o_\theta(glab)=o_\theta(N^{-2})`$ per such pair. For the exceptional pairs the trivial bound using the sup norm and $`\lfloor 3hl\rfloor`$ positive lattice points is $`O_\theta(glab)=O_\theta(N^{-2})`$. Their total is negligible by exactly the exceptional-prime estimate there and (1), discarding bounded $`R`$ first and then increasing that bound. All kernels can be viewed on the real line since the supports shrink to zero. This proves the pair claim.

In particular $`\mathbb E(X)_2=M^2+o(1)`$. Since $`s_0\le s(u)\le(1+\theta)s_0`$, in any fixed quadratic expression in the conditional means one may replace $`s(u)`$ by $`s_0`$ at cost $`O(\theta)`$.

## 2. An integer inequality

Set

```math
g(n)=T(n)-6(n)_2+16n-16,\qquad
f(n)=\tfrac12(n-1)(n-4).
```

For nonnegative integers $`A,B,C`$ with $`A+B,A+C\ge1`$ we have

```math
\frac{g(A+B)+g(A+C)}2\ \ge f(A)+2(B+C)-\tfrac32\big((B)_2+(C)_2\big)-6BC.
\tag{3}
```

Indeed for $`1\le n\le8`$, $`g(n)=(n-1)(n-4)^2`$. For $`n\ge9`$, $`g(n)=\tfrac12(n)_2+16(n-1)`$. Hence $`g(n)\ge0`$ and $`g(n)\ge f(n)`$ on positive integers. When $`A\ge1`$, $`g(A+k)\ge f(A)`$ for all $`k\ge0`$, since $`f(A)\le0`$ through $`A=4`$ and $`f`$ increases thereafter.

If $`B,C\ge1`$, then $`2(B+C)-6BC\le-2`$, covering even $`A=0`$ as $`f(0)=2`$. Otherwise take $`C=0`$ by symmetry, so $`A\ge1`$. The only cases requiring a further bound are $`B=1,2`$. For $`A\ge6`$ use $`f(A+1)-f(A)=A-2\ge4`$. For $`A=1,\ldots,5`$, the two lists of values of
$`g(A+B)+g(A)-2f(A)`$
at $`B=1`$ and $`B=2`$ are respectively

```math
(4,8,4,4,20),\qquad (2,6,8,20,54).
```

These are at least $`4`$ and $`2`$ as needed. This proves (3).

When either total is zero, (3) still holds after subtracting an absolute constant on its right. Indeed then $`A=0`$ and one of $`B,C`$ is zero. The remaining quadratic on the right is bounded above, while $`g\ge-16`$. This adjustment costs $`o(1)`$ in expectation by $`p_N(U)\to0`$ and stationarity.

## 3. Proof of the theorem

Take $`s_0=(6-M)/17`$, which is in $`(0,M)`$ for large $`N`$ since $`M\ge1-p_N(U)`$. Apply (3), noting $`f(A)=2-2A+\tfrac12(A)_2`$. By the pair claim and stationarity,

```math
\mathbb E g(X)\ \ge  2-2M+\tfrac12 M^2+(6-M)s_0-\tfrac{17}2s_0^2-O(\theta)-o_\theta(1).
```

Substitute $`\mathbb E(X)_2=M^2+o(1)`$ and send $`\theta\downarrow0`$ after $`N\to\infty`$. This gives the first inequality of (2). The difference of its right side and $`M^3`$ is decreasing on $`[0,2]`$, by differentiation, and equals $`8/17`$ at two.

### Weights on retained triples

For $`x\ge3`$ let $`a(x)=\min(1,13/(2(x-2)))`$, with $`a(x)=0`$ below three. Let $`I_v(t)`$ indicate that speed $`v`$ is retained and hits. On each ordered triple of distinct speeds define

```math
w_{vwr}=\int I_v(t)I_w(t)I_r(t)\,a(X(t))\,dt,
  \qquad \mu_v=\int I_v(t)\,dt.
```

The sum of these weights is $`\mathbb E T(X)`$. For any distinct $`v,w`$, the load in prescribed positions is at most $`(13/2)\int I_v I_w\le26/N^2`$. In fact for any measurable choice of pair events $`F_{vw}`$, the same bound holds with $`\int_{F_{vw}} I_v I_w`$ in place of $`\int I_v I_w`$ in the first inequality when the triples are restricted accordingly. The per-pair estimate uses the elementary nonzero-displacement bound with no masks, since distinct retained intervals cannot have the same center. Thus deleting arbitrary triples through pair events having total expected active-pair count $`o(1)`$ loses $`o(1)`$ weight. In particular one may delete any graph of $`o(N^2)`$ label pairs.

Since $`\sum_{v,w,r}\mu_v\mu_w\mu_r=M^3`$, we obtain

```math
\sum_{v,w,r\ \mathrm{distinct}}
(w_{vwr}-\mu_v\mu_w\mu_r)_+\ \ge\ \frac8{17}-o(1).
```

If also $`E(U)=o(N^3)`$ in the notation of the [phase comparison](phases.md), any fixed finite family of exact three-speed relations with nonzero coefficients accounts for $`o(1)`$ weight, by the same Cauchy–Schwarz argument used there. Consequently the excess on such a sequence must persist outside every fixed coefficient range. This leaves open whether growing coefficients can sustain that excess.

## 4. Two displacements

Write $`R`$ for the number of raw hits at $`t`$, so $`W=\mathbb E R=2|U|/N\le2`$. Let $`Y=R-X`$ be the number of hits discarded because a slower speed has the same center. Put $`(n)_2=n(n-1)`$ and

```math
T_8(n)=(n)_2\min((n-2)_+,8).
```

**Two displacements.** With no restriction on the multiplicity at a center,

```math
\mathbb E T_8(X)\ \ge\
6M^2-18M+20+\frac43\left(M-\frac{67}{40}\right)^2
  +\frac1{80}-o(1). \tag{4}
```

In particular the expected number of ordered triples of raw hits at three **different centers** is at least

```math
W^3+\frac1{80}-o(1).
\tag{5}
```

The numerical constants come from two shifts at which the amount of coverage leaving the original interval is respectively $`1/5`$ and $`2/5`$. The two pairs of counts have the same individual count law. This lets one use separate integer inequalities whose additional single-count terms cancel in expectation.

### The integer inequalities

Split $`T_8(n)/2=F(n)+G(n)`$ using

```math
F(n)=-2n+\tfrac54(n)_2+\tfrac32\mathbf1_{n=2}+\tfrac12\mathbf1_{n=3}.
```

For $`A,B,C`$ nonnegative integers with $`A+B,A+C\ge1`$,

```math
F(A+B)+F(A+C)\ \ge -4A+\tfrac52(A)_2+2A(B+C)-4BC, \tag{6}
```

```math
6\big(G(A+B)+G(A+C)\big)\ \ge 136-112A-44(B+C)+29(A)_2+32A(B+C)
  +9\big((B)_2+(C)_2\big)-24BC. \tag{7}
```

For (6), omitting the two indicator bonuses leaves slack

```math
(A/2-2)(B+C)+\tfrac54((B)_2+(C)_2)+4BC.
```

This is nonnegative for $`B,C\ge1`$. Otherwise take $`C=0`$, so $`A\ge1`$. The only negative cases $`(A,B)`$ are $`(1,1),(2,1),(3,1),(1,2)`$, with deficits $`3/2,1,1/2,1/2`$ covered by the bonuses.

For (7), set

```math
L_A=12G(A)-136+112A-29(A)_2,\qquad
P_A(b)=6(G(A+b)-G(A))+(44-32A)b-9(b)_2.
```

The slack is $`L_A+P_A(B)+P_A(C)+24BC`$. For $`n\ge5`$,

```math
6(G(n+1)-G(n))\ge32n-44.
```

Indeed on $`5\le n<10`$ the left side is $`9n^2-24n+12`$, and from $`10`$ it is $`33n+12`$. Hence $`P_A(b+1)-P_A(b)\ge14b`$ when $`A+b\ge5`$, and $`L_{A+1}-L_A\ge6A+24`$ when $`A\ge5`$. The following entries suffice, with $`b=0,\ldots,5-A`$ listed from left to right.

| $`A`$ | $`L_A`$ | $`P_A(b)`$ | minimum slack with both totals positive |
|---:|---:|:---|---:|
| 0 | −136 | 0, 56, 70, 84, 98, 130 | 0 |
| 1 | 0 | 0, 0, 0, 0, 18 | 0 |
| 2 | 30 | 0, −14, −28, −24 | 2 |
| 3 | 38 | 0, −28, −38 | 0 |
| 4 | 24 | 0, −24 | 0 |
| 5 | 24 | 0 | 24 |

The same bounds with an absolute additive error hold when either total is zero. Indeed the slack in (6) at $`A=C=0`$ is bounded below by a quadratic in $`B`$ with positive leading coefficient, and the $`A=0`$ row and monotonicity handle (7). Such errors have expectation $`o(1)`$.

### Applying the shifts

At turnover value $`s`$ use $`A,B,C`$ for the common, departing and arriving counts from the pair claim in Section 1. Their first and second falling factorial moments agree with the products from the mean vector $`(M-s,s,s)`$, up to errors tending to zero when $`N\to\infty`$ and then the relative shift width goes to zero. Both totals $`A+B,A+C`$ have the law of $`X`$. The values $`s=1/5,2/5`$ are available since $`M\ge1-o(1)`$.

At $`s=1/5`$ take expectations in (6) to get

```math
2\mathbb E F(X)\ge\tfrac52 M^2-(4+s)M+4s-\tfrac{11}2s^2-o(1).
```

At $`r=2/5`$ divide (7) by six and take expectations to obtain

```math
2\mathbb E G(X)\ge
  \tfrac{68}3-\tfrac{56}3 M+\tfrac{29}6 M^2+(4+M)r-\tfrac{41}6 r^2-o(1).
```

Adding and completing the square gives (4).

### Raw triples

The mixed second moment of a discarded hit and a retained hit at different centers gives

```math
\mathbb E[Y(X-1)]=M(W-M)+o(1)
```

by (6) of the scale-mass theorem, using the complementary gcd masks on the two positions. At a discarded hit the slower retained interval at that center covers $`t`$, so the number of choices at other centers is exactly $`X-1`$.

Raw ordered triples at distinct centers include those with three retained hits and those with exactly one discarded hit. Their count therefore dominates

```math
T_8(X)+3Y(X-1)\min((X-2)_+,2)
\ \ge\ T_8(X)+6Y(X-2).
```

The last inequality follows separately at $`X=1,2`$ and $`X\ge3`$. The expectation of the second term on the right is $`6(M-1)(W-M)+o(1)`$. Since $`M\le W\le 2`$,

```math
6M^2-18M+20+6(M-1)(W-M)-W^3
  =(2-W)\big(W^2+2W+10-6M\big)\ge0.
```

This proves (5). The capped mixed term gives load at most two per ordered pair with one discarded and one retained hit in fixed roles. Its load over two retained hits may be large if many discarded hits occur at a third center. The argument here does not claim a bounded load on that pair.
