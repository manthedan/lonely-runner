# Primitive columns almost partition the speeds

[Main results and proof index](README.md)

Use the [notation and inputs](README.md#3-limiting-inputs). Fix a typical missing $`q`$ as in the proposed strip (3), with real size $`Q=1+t`$, $`|t|<c`$. Let $`T`$ be the set of primes dividing $`q`$ and $`\rho=\rho(q)`$. In particular $`T`$ contains only primes at least eleven. Put

```math
D(v)=
\begin{cases}
  (F(v)+F(q+v)-1)_+ & 0<v<.99,\ (v,q)=1,\\
  0 & \text{otherwise}.
\end{cases}
```

Our claim is

```math
\int D\le\delta=.00111. \tag{1}
```

## 1. Speed mass on primitive labels

For any set $`S`$ of primes from eleven up with $`\sum_{p\in S}1/p<\infty`$, let $`K_S`$ denote the Haar law of speed labels conditioned on avoiding $`S`$, leaving real lengths unchanged. Use $`M_S`$ for the integral of $`F`$ in that law, and $`M_{S,p=0}`$ for the analogous integral with an additional condition of divisibility by $`p\notin S`$. We have

```math
M_T\le 1+\frac c3(\rho^{-5}-1). \tag{2}
```

Here is the upper input. Write $`m=1-c/3`$. At every finite $`S`$ and every prime $`p\ge11`$ outside $`S`$ we have

```math
M_S\ge m,\qquad
(1-\lambda)M_S+\lambda M_{S,p=0}\ge m
  \quad\text{for some }\lambda\ge1/5. \tag{3}
```

Apply the [above-cap count](../below-two/averaging.md#2-the-endpoint-comes-from-above-two) to a denominator in $`U`$ of size $`2+d`$ with $`c<d<1/3`$, decreasing to $`c`$. The published upper count is valid in the full ambient height $`7/3`$, and here every denominator above $`2+c`$ is empty. Thus the full set of units is available at the active prime. Dropping all additional nonnegative terms gives (3), initially for almost every mask in the independent law of denominator primes $`r\ge11`$ with inclusion probabilities $`1/r`$. Use for $`\lambda`$ the first ordinary rate in [the published table](../reflection/ordinary.txt) for the applicable base from [the level rule](../reflection/tail.md#1-prices-and-levels). Each is at least $`1/5`$. To get a prescribed finite mask, prescribe its initial membership through a cutoff tending to infinity, taking the cutoff beyond $`p`$ and $`S`$. This event has positive probability. The conditional expectation of the sum of reciprocals of the remaining denominator primes is bounded by the tail sum of reciprocal squares. Choose good masks with those tails tending to zero. Their speed laws, including the tilted ones, converge in total variation to the required laws.

By conditioning on $`p`$,

```math
M_{S\cup\{p\}}-m
  \le\left(1+\frac1{\lambda(p-1)}\right)(M_S-m)
  \le(1-1/p)^{-5}(M_S-m).
```

Now $`M_\varnothing\le1`$. This proves (2) by iteration and truncation, using the same total variation convergence.

## 2. Simultaneous absence just above the pure range

Write $`\Lambda(v)`$ for the conditional probability of simultaneous absence at $`v,2v`$. If $`.495<v<.507`$ and $`\Lambda(v)>0`$ then

```math
m_2(v):=\prod_{p>2,\ p\mid v}(1-2/p)<.011. \tag{4}
```

By the [primitive partner test](../below-two/rows.md#1-geometry-and-limiting-marks), every primitive partner $`Y`$ in $`C-v<Y<3-2v`$ is full. The open mixed segment in that test applies at our smaller height.

Take a separate denominator $`a`$ prime to six with real size $`A'=2+d`$, $`c<d<1.001c`$. For primitive $`d<h<1`$ the [upper row tests](../rows.md) give

```math
S_a(h)=F(2h)F(a-2h)-(1-F(h))(1-F(a-h))\ge0,\qquad
\int_{\substack{d<h<1\\(h,a)=1}} S_a(h)\,dh
  \le d/3+1-\rho(a). \tag{5}
```

Indeed the extra candidates $`3h`$ with $`h>1-d`$, and $`2(a-h)`$, exceed the height. Absence at both ordinary positions forces $`2h,a-2h`$ present. Each pair has independent marks and $`F(a)=0`$, proving the sign.

For the integral fold $`2h`$ about $`A'/2`$. The two branches have disjoint parity images in $`(d,A'/2)`$ and preserve measure and primitivity. Bound the first product integral by the full product integral there. Subtracting the second product and restoring its integral on $`(1,A'/2)`$ gives the upper bound

```math
\int_{d<h<2} F(h)\,dh
  -(1-d/2)\rho(a)+
  \int_{1<h<A'/2}(1-F(h))(1-F(a-h))\,dh
```

with both integrals restricted to primitive positions. In the last interval a vacancy forces $`a-2h`$ or $`2h`$ because $`2(a-h)>C`$. Their images are in the primitive odd part of $`(0,d)`$ and primitive even part of $`(2,A')`$. Thus both integrals together cost at most one less the primitive even mass below $`d`$. This omitted mass is at least $`d\rho(a)/6`$ by pairing $`h<d/2`$ of odd positive two-adic valuation with $`2h`$ by the pure test. This proves (5).

For even $`.061<h<.244`$ both $`Y_i=a-2^ih`$, $`i=0,1`$, have sizes in $`(1.512,1.941)`$, within the partner range in (4). When both are primitive to $`v`$, the integrand in (5) is $`F(2h)`$. Average in $`a`$ conditioned to be a unit at all primes through $`P`$, then send $`P`$ to infinity. The mean of $`1-\rho(a)`$ tends to zero. Dropping $`(h,a)=1`$ costs at most this mean. Ignoring the remaining partner conditions above $`P`$ costs at most $`2\sum_{p>P,\ p\mid v}1/p=o(1)`$ for typical $`v`$, bounding $`F`$ by one. The resulting weight on even $`h`$ is

```math
R_P(h)=\prod_{2<p\le P,\ p\mid v,\ p\nmid h}(1-2/(p-1)).
```

It has conditional mean at least $`m_2(v)`$ and $`R_P(2h)=R_P(h)`$. Pair $`(.061,.122)`$ with its double. On the smaller interval $`F(2h)+F(4h)\ge1`$ by the pure test. The even restriction ensures both partners are odd at both rows. Consequently $`.0305m_2(v)\le1.001c/3`$, proving (4).

The probability in (4) is below $`10^{-10}`$. Apply Markov with exponent sixteen, giving the bound

```math
.011^{16}\prod_{p>2}
  \left(1+\frac{(1-2/p)^{-16}-1}{p}\right).
```

The [checker](check_mill.py) uses factors through 1000, bounding the rest by $`1/(1-64/1000)`$ via $`(1-2/p)^{16}\ge1-32/p`$ and $`\sum_{n>1000}n^{-2}\le1/1000`$.

## 3. Displacement through one half

Return to $`q`$ of size $`Q=1+t`$. Let $`A=1-|t|`$. Condition on absence of $`q`$. At an integer row $`u`$ with $`0<u<A`$, $`(u,q)=1`$, take $`b u\equiv1\bmod q`$. Use the time

```math
(b-z/N)/q,\qquad z=1/2+0^+.
```

Here the time formula and congruence use integer representatives and size inequalities use units of $`N`$. A hit of size $`w`$ must have residue $`ju\bmod q`$ with $`|j-zw|\le Q`$. Multiples of $`q`$ are excluded since $`q`$ is absent and $`2z>1`$. Negative residues are impossible since $`Q-u>2t`$. For $`j\ge3`$ the height excludes all candidates. The ordinary column consists of

```math
u,\qquad q+u,\qquad 2q+u.
```

The only other possible terms have $`j=2`$. At zero increment they require $`w\ge2-2t`$, which excludes $`2u`$. Apart from endpoint lines the possibilities are these.

1. The position $`2q+2u`$ for $`u<(c-2t)/2`$, in the third slot of column $`2u`$.
2. The position $`q+2u`$ for $`(1-3t)/2<u<(1+c-t)/2`$. If $`2u<A`$, it lies in the second slot of column $`2u`$. If $`2u>Q`$, it lies in the third slot of column $`2u-q`$. Otherwise it is in the uncharged interval $`(Q+A,2Q)`$.

These ranges are disjoint. The integer test holds with $`o(N^2)`$ exceptional pairs by the [usual trimming](../rows.md#2-three-directions-besides-the-denominator). On compact subsets away from endpoint lines take a small fixed increment. Failure produces an interval of clearance of length $`\gg N^{-2}`$. The reduced fractions have spacing $`\gg N^{-2}`$ and determine the row uniquely, so the intervals have bounded overlap.

## 4. Paying for the extra positions

Still conditioning on absence of $`q`$, let $`n`$ count the occupied ordinary slots in a column and $`B`$ be its vacancy probability. A vacancy requires the extra, when available. At a source with $`\Lambda(u)=0`$, vacancy also forces $`2u`$.

The target maps of §3 are injective and preserve measure and primitivity onto their images. The index $`2u`$ gives even columns near zero in case 1 and above $`1-3t>.99`$ in the second-slot part of case 2. The index $`2u-q`$ gives odd columns near zero. These images are disjoint. In either third-slot case $`2u`$ is in the first two slots at the target. In the second-slot case it is the first.

Write $`I`$ for the probability of the incoming vacancy from a source with $`\Lambda(u)=0`$, set to zero where there is no such source. At each primitive column $`v`$,

```math
\mathbb E n-1\ \ge\ -B+I+D(v). \tag{6}
```

Indeed $`(n-1)_+`$ pays for joint presence of the first two slots below $`.99`$. It also pays one for the incoming event since the latter forces two occupied slots. When both charges apply, the incoming event forces the third slot, so on the overlap all three are present. The individual means of the slots conditional on absence of $`q`$ are their $`F`$ values, by independence of two directions. The union bound gives (6). Use the joint law of the source and target marks for this comparison. The ordinary vacancy law at a target is consistent with that obtained directly on $`(q,v)`$, by changing variables from $`(q,u)`$ onto the indicated image with the image congruence included in the label. Equivalently one may extract all these finitely many joint laws at once. The restricted integer pairs on the image correspond bijectively to the source pairs.

On integration, each outgoing vacancy at a primitive column with $`\Lambda=0`$ is thus paid once, either at a target or by its extra outside all columns. Those outside extras are distinct, primitive and in an unused real interval. In case 1 the pure pair gives $`\Lambda=0`$. In case 2 the entire real range is in $`(.495,.507)`$, so the exception costs less than $`10^{-9}`$ by (4). The total available speed mass on primitive labels is $`\rho M_T`$. Consequently

```math
\int D\le\rho(M_T-A)+10^{-9}
  \le c\rho(2+\rho^{-5})/3+10^{-9}<\delta.
```

The last expression before the strict inequality decreases on $`.90\le\rho\le1`$. This proves (1).
