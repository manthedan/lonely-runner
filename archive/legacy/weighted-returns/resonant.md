# The resonant speeds and the election

[Main results and proof index](README.md)

We prove the line assertion stated in [the main results](README.md). Let $`W`$ almost cover and have the representation in [the far estimate](far.md#1-statement). Use an angle $`\alpha`$ with

```math
C_b(W,\{v\in W:\|v\alpha\|\le1/(NX)\})\le1+\delta_0,
```

where $`X=N^{o(1)}\to\infty`$, $`\log J+\log\log N=o(\log X)`$ and $`\delta_0`$ will be a small absolute constant. Use the [charge](cuts.md) $`C_b`$ with fixed $`b\ge1`$ and the original election on $`W`$ unless specified otherwise. We take $`N`$ large throughout.

## 1. A gap for denominators and errors

Take an integer $`k\to\infty`$ sufficiently slowly. For $`1\le i\le k`$ let

```math
\begin{aligned}
  Y_i&=X^{k^{3(i-k)}/1000},\qquad
    A_i=Y_i^{1/k},\qquad H_i^*=X^{3/4}Y_i^{-10}.
\end{aligned}
```

Take $`k`$ so slowly that $`\log J+\log\log N=o(\log A_1)`$. At a stage suppress the subscript $`i`$. Use narrow and wide approximations to $`v\alpha`$ by a reduced rational $`b_v/q_v^0`$ as follows,

```math
\begin{array}{lll}
  \text{narrow}&q_v^0\le A,&
    |v\alpha-b_v/q_v^0|\le1/(NH^*Y^2),\\
  \text{wide}&q_v^0\le Y^2,&
    |v\alpha-b_v/q_v^0|\le Y^2/(NH^*).
\end{array}
```

Any wide approximation is unique by spacing, and implies a narrow one at the next stage when there is a next stage. Indeed $`A_{i+1}=Y_i^{k^2}`$ and $`Y_i^2/H_i^*=X^{-3/4}Y_i^{12}`$. Choose a stage with at most $`N/k`$ speeds wide but not narrow. Discard these, leaving the resonant speeds with a narrow approximation, and the far speeds with no wide one. Every speed with $`\|v\alpha\|\le1/(NX)`$ is resonant with $`q_v^0=1`$.

Put

```math
L=\log A,\qquad R=\log L,\qquad P=L e^{-\sqrt R}/R^3,\qquad
D=\prod_{p<P}p^{\lfloor R^3/\log p\rfloor},
  \qquad \vartheta=D\alpha,\qquad H=\lfloor H^*\rfloor.
```

Here and below $`p`$ denotes a prime. We have $`\log D\le PR^3=o(\log A)`$ and the [tower condition (1)](towers.md#conditioning-on-several-avoided-sets-of-residues), since the sum of $`1/p`$ from $`P`$ through $`L`$ is $`o(1)`$ and each $`d\le A`$ has at most $`L/\log L`$ prime divisors above $`L`$. We will account separately for any small prime that still occurs to a low positive power after multiplication by $`D`$.

For this last purpose, in the definition of $`D`$ replace $`R^3`$ in the numerator of the exponent by a common $`T\in[R^3,2R^3]`$. Choose it so that only $`o(N)`$ resonant speeds have

```math
T<\max_{p<P}\nu_p(q_v^0)\log p\le T+6R.
```

This is possible by averaging over $`T`$, and keeps $`\log D=o(\log A)`$. Discard these speeds. No passing speed with $`q_v^0=1`$ is lost. Use this final $`D`$ and $`\vartheta`$ throughout.

For each remaining resonant speed write

```math
r_v=\frac{D b_v}{q_v^0 v},\qquad
v r_v=a'_v/q_v\ \text{in lowest terms},\qquad
v|\vartheta-r_v|\le D/(NH^*Y^2).
```

Then $`q_v=q_v^0/\gcd(q_v^0,D)\le A`$. Either $`q_v`$ has no prime below $`P`$ or it has a power of one of those primes greater than $`L^6`$. Take as core $`C`$ the speeds with $`q_v=1`$. Write $`W_r`$ for the other resonant speeds and $`W_f`$ for the far speeds. In particular

```math
C_b(W,C)\le1+\delta_0.
```

On $`W_f`$ we have $`|v\vartheta-a/q|>Y/(NH^*)`$ for all integers $`a`$ and $`1\le q\le Y`$, by division by $`D\le Y`$. Thus [the far estimate](far.md) applies and $`\log A=o(\log Y)`$.

## 2. Which earlier competitors matter

For each rational $`r`$ occurring as $`r_v`$, elect the smallest speed at each center within the class of all remaining resonant speeds with $`r_v=r`$, including its core members. Consider the new wins of $`W_r`$ in these separate elections, beyond their original wins in $`W`$. We claim that their total interval length per period is $`o(1)`$. The same error bound holds when all interval lengths $`2/(Nv)`$ are replaced by $`(2/(Nv)-h)_+`$ for any $`h\ge0`$.

At an original center $`z`$ a new win by $`v`$ requires an original winner $`w<v`$ from outside that class. The winners might be counted separately in many classes, so we first bound this multiplicity. Two distinct classes with a common center of $`v,v'`$ have

```math
\frac{\gcd(v,v')}{q_v q_{v'} v v'}
  \le |r_v-r_{v'}|
  \le \frac D{NH^*Y^2}(1/v+1/v').
```

Their common centers number $`\gcd(v,v')`$ per period. The sum of the shorter lengths at coincidences across all pairs of different classes is therefore

```math
O\left(\frac{D A^2}{H^*Y^2}\right)=o(1).
```

At each center the cost of all new wins except the widest is bounded by this sum with pairs taken against the widest one. We can thus charge at most one remaining interval per original winner at that center.

If $`w`$ was discarded, the total such cost is $`o(1)`$ since there were $`o(N)`$ discards. If $`w\le v/Y^{1/3}`$, the new interval fits inside the interval of $`w`$ narrowed by $`Y^{-1/3}`$, giving total cost at most $`2Y^{-1/3}`$. Otherwise write $`w/v=x/y`$ in lowest terms. Since $`yz w=xz v`$, we have $`x\mid\gcd(wz,w)`$. For uniform $`n`$ modulo $`w`$,

```math
\mathbb E\log\gcd(n,w)
  \le \sum_{p\mid w}\frac{\log p}{p-1}
  \ll \log(2+J+\log N)=o(\log Y).
```

This uses the [prime estimate for the reduced list](far.md#3-absolute-errors-and-frequency-estimates). Thus cases with $`x>Y^{1/3}`$ have total length $`o(1)`$ by Markov's inequality on original centers. In the remaining cases $`y<Y^{2/3}`$. Consequently

```math
\frac{x b_v}{y q_v^0}
```

is a wide approximation to $`w\alpha`$, since its denominator is at most $`Y^{2/3} A`$ and its error is no larger than the narrow error for $`v`$. As $`w`$ was not discarded, it is resonant with $`r_w=r_v`$ by uniqueness, contrary to a new win. This proves the claim.

## 3. Keeping the intervals we will count

On $`O=W_r\cup W_f`$ retain original wins subject to one further rule. For $`v\in W_r`$ of slope $`r_v`$, remove a won center $`z`$ if any $`u\in C`$ has

```math
r_u=r_v,\qquad u\le b v,\qquad uz\in\mathbb Z.
```

On $`W_f`$ keep all original wins. These masks are nonincreasing under divisibility of $`\gcd(n,v)`$ at a center $`z=n/v`$, since each deletion due to a competing speed persists on increasing the gcd. Denote the retained fractions by $`\beta_v`$. We claim

```math
M:=\frac2N\sum_{v\in O}\beta_v
  \le C_b(W,C)+o(1). \tag{R}
```

A retained center not charged in $`C_b(W,C)`$ must have a core competitor $`v<u\le b v`$. For resonant $`v`$ this must be a speed of a different slope. The sum of the lengths at $`u`$ for such coincidences is $`o(1)`$ by the cross-class estimate of §2. The lengths at $`v`$ are at most $`b`$ times as large.

For far $`v`$, write $`u/v=x/y`$ in lowest terms. At an original win by $`v`$, $`y`$ divides $`\gcd(vz,v)`$. As in §2 we can ignore $`y>Y^{1/3}`$ for a total cost $`o(1)`$. But then $`x\le b Y^{1/3}`$ and multiplying the original narrow approximation for $`u\alpha`$ by $`y/x`$ gives a wide approximation for $`v\alpha`$ of denominator at most $`b Y^{1/3} A`$, a contradiction. This proves (R).

## 4. Centers after shifting

Use independent uniform $`t`$ on the circle and $`m'`$ in $`[0,H)\cap\mathbb Z`$, with actual time $`t+m'\vartheta`$. Compare a resonant test with the one at $`t+m'r_v`$. Its time shift costs at most $`D/(NvY^2)`$. Over all resonant intervals the exceptional probability is $`O(D/Y^2)=o(1)`$, also for testing the same real interval at two times $`h`$ apart by using its midpoint interval of length $`(2/(Nv)-h)_+`$. The core tests in the comparison have ordinary raw union at $`t`$ since $`v r_v`$ is integral there.

At slope $`r`$, the possible centers at a speed with $`r_v=r`$ after this comparison are

```math
z=j/(q_v v),\qquad m' a'_v\equiv-j\pmod {q_v}.
```

A match means $`v(z+m'r)`$ is integral. At a fixed $`r,z`$, all congruences ask for one tower per prime. Indeed for $`r=b_1/s`$ reduced,

```math
q_v=s/\gcd(s,v),\qquad m'b_1\equiv-sz\bmod q_v.
```

The denominator of $`sz`$ is coprime to $`q_v`$, as follows by multiplying out $`sz=sj/(q_v v)`$ and using $`\gcd(v/\gcd(s,v),q_v)=1`$. Also $`b_1`$ is a unit modulo $`q_v`$.

Delete a prospective test of $`v\in W_r`$ at $`r,z`$ if a core speed $`w\le b v`$ of this same slope has $`wz`$ integral. This is the deletion in §3, since $`wr`$ is integral independently of $`m'`$. For the remaining tests at $`r,z`$, use their union under the ideal residue law. For a midpoint $`x`$ and a displacement $`h\ge0`$, use only tests whose intervals about $`z`$ of length $`(2/(Nv)-h)_+`$ contain $`x`$, ignoring zero lengths. Denote the resulting ideal probability by $`p_{r,z,h}(x)`$, and put

```math
p_{z,h}(x)=\sum_r p_{r,z,h}(x).
```

The notation $`W_r`$ denotes the entire resonant outside list even when the slope index $`r`$ varies.

At any fixed $`m'`$ the widest matched remaining interval at $`r,z`$ is exactly the surviving outside interval in the separate election with the further deletion of §3 at the original center $`z+m'r`$. Indeed all matched intervals there have the same center and their order by length is unchanged by narrowing. If the smallest matching outside speed is removed by a core speed under §3, all larger matching outsiders are removed as well. Translation by $`m'r`$ preserves the sum of the lengths per period within each class. Thus §2, averaged now over the ideal law, gives uniformly in $`h`$

```math
\int\sum_z p_{z,h}(x)\,dx
  \le \sum_{v\in W_r}\beta_v(2/N-vh)_+ +o(1). \tag{4}
```

Here and below the sums use real lifts, with $`x`$ integrated over one period. This formula charges actual wins and is the reason for working with a union of congruences.

## 5. Clipping the profiles

Each $`p_{z,h}`$ is symmetric nonincreasing in distance to $`z`$. Its shape is the same at every reduced numerator with the same denominator $`l`$ of $`z`$. Indeed availability of an interval requires just $`l\mid q_v v`$ and the core deletion test uses $`l\mid w`$. For a fixed slope all simultaneous intersections of congruences are compatible, so their ideal probabilities are the reciprocals of the corresponding least common multiples, independently of the numerator. Each radius is at most $`1/(2l)`$ since $`q_v\le A\le N/2`$.

Consequently for $`0<\lambda\le1`$ the count

```math
Q_{\lambda,h}(x)=\sum_z\min(\lambda,p_{z,h}(x))
```

has

```math
\big\|Q_{\lambda,h}-\mathbb E Q_{\lambda,h}\big\|_2
  \ll\lambda^{1/4}. \tag{5}
```

Decompose the nonincreasing step functions into positive sums of centered intervals. Their total weight per center is at most $`\lambda`$ and their mean is bounded by (4). Apply [the symmetric weighted estimate](../projection-cuts/scales.md#1-symmetric-intervals-and-triangles) with exponent $`1/2`$.

Outside a set of $`t`$ of measure $`o(1)`$, at each center $`z`$ active at displacement zero all the active tests there use the same slope. For two speeds of different slopes the number of their common projected centers per period is $`\gcd(q_v v,q_{v'}v')`$. By the separation of their rationals it is at most

```math
\frac{D q_v q_{v'}(v+v')}{NH^*Y^2}.
```

Multiply by $`2/(N\max(v,v'))`$ and sum over pairs as in §2. This proves the exceptional-set estimate. Narrowing at midpoint $`t+h/2`$ can only remove active tests from those at $`t`$.
