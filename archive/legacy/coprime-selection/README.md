# Smooth harmonics with arbitrary label gcds

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. The result

Consider [Smooth harmonics Theorem 2](../smooth-paths/fourier.md#1-fourier-bound) with all its scale and test assumptions. Take

```math
V_i\subset [Nh/2,Nh],\qquad
|V_i|\le N,\qquad E(V_i)\le N^3 H^{-\kappa}\quad(1\le i\le3)
```

with no gcd hypothesis.

**Theorem 1.** For some fixed $`\theta,\delta>0`$ the conclusion still holds. Thus

```math
\int |G_* R_2 R_3|\ll H^{-\delta} M/N
```

where $`R_2,R_3`$ use ordinary rational subtraction, and $`G_*`$ has arbitrary coefficients $`|b_m|\le1`$ supported on $`M/2\le |m|\le2M`$ with all prime factors of $`|m|`$ at most $`H^\theta`$. In particular all three lists may be the same.

The key is to choose the projecting divisor at each angle so that it is coprime to both entries of many hit pairs there. At the projected angle we retain all centers with weights that cap the effect of one large center. Stability under a bounded enlargement of the radius permits comparison of these weights before and after projection.

We use the subpower notation of that theorem throughout. Along any sequence of scales, $`A\lesssim B`$ means $`A\le H^{o(1)} B`$, and $`\asymp_*`$ denotes both comparisons. It suffices to prove [Smooth harmonics Lemma 3](../smooth-paths/fourier.md#3-a-recursive-obstruction) without the gcd restriction. Indeed the [bounded levels and transfer](../smooth-paths/fourier.md#4-bounded-levels-for-a-residual) use that restriction only in invoking the lemma.

## 2. A stable radius

Suppose therefore that a sequence in Smooth harmonics (14) exists. Use its notation $`M,\mathcal M,A_2,A_3,B,E`$, in particular

```math
|E|\gtrsim\frac{M/N}{A_2 A_3 B},\qquad
T_i(t;M)\ge A_i N/M,\qquad
J(t;\mathcal M)=\sum_{m\in\mathcal M}|F_1(mt)|\gtrsim B
  \quad(t\in E). \tag{1}
```

Here $`1\le M\le H`$ may be shorter than in §1, $`1\lesssim B\lesssim M`$, $`A_i\to\infty`$, and $`T_i`$ is the count of $`|vt-n|\le1/M`$ on $`V_i`$ after deleting one most populated center $`n/v`$. The $`|m|`$ are $`\asymp_* M`$ with all prime factors $`\lesssim1`$.

As in that proof take the minimum possible limiting exponent of $`M`$. This exponent is positive by its (15). Both $`A_i`$ must have positive limiting exponents as well. The [case of one count of subpower amplitude](../smooth-paths/fourier.md#one-count-of-subpower-amplitude) uses no gcd condition, since the physical hits and the assignment argument there involve only the single list with larger count.

For each $`t`$ choose $`r=4^k/M`$ with $`0\le k<\lfloor\sqrt{\log H}\rfloor`$. Require for each of $`i=2,3`$ that the following two positive counts increase by at most a subpower from radius $`r`$ to $`4r`$.

* The full hit count including all centers.
* The hit count after deleting a most populated center.

This is possible uniformly. All four counts are nondecreasing, so their product grows by at most $`N^4`$ over the sequence of radii, which eventually are all below $`1/2`$. Take a step where the ratio of products is at most $`N^{4/\lfloor\sqrt{\log H}\rfloor}`$.

Keep a common $`k`$ and dyadic bands $`[W_i,2W_i)`$ for the trimmed counts at radius $`r`$, losing only a subpower in measure. Write $`M`$ again for $`1/r`$, $`E`$ for the remaining set and $`A_i=W_i M/N`$. The new amplitudes still grow by fixed powers and (1) remains valid. Indeed the length has changed only by a subpower, each new count threshold $`W_i`$ is at least half the corresponding original threshold, and the multipliers and $`B`$ are unchanged. Relabel so $`A_2\ge A_3`$. By the same [raw tail argument](../smooth-paths/fourier.md#3-a-recursive-obstruction) as in (16) there,

```math
B\gtrsim A_2^2/A_3\ge A_3. \tag{2}
```

### Center weights

For a fixed role $`i`$ and $`t\in E`$ write $`n_c`$ and $`n_c^+`$ for the multiplicity of a center $`c`$ at $`r`$ and $`4r`$, using real lifts. We claim

```math
n_c^+\lesssim n_c+W_i. \tag{3}
```

If $`c`$ is not a largest center at $`4r`$, this follows from the trimmed count there. If $`c`$ is largest, the total of all other counts at $`r`$ is at most the trimmed count at $`4r`$, hence $`\lesssim W_i`$. Now the full count at $`4r`$ is at most the full count at $`r`$ times a subpower, proving (3).

Give each hit at $`r`$ and center $`c`$ weight

```math
\lambda=\min(1,W_i/n_c).
```

The total weight is at most $`3W_i`$, since one largest center contributes at most $`W_i`$ and the remaining trimmed count is below $`2W_i`$. The weight outside any specified center is at least $`W_i`$. Indeed the full count outside that center is at least $`W_i`$ and capping each center total there at $`W_i`$ preserves this lower bound.

Consequently the total product weight of ordered pairs of hits in roles $`2,3`$ at distinct centers is between $`W_2 W_3`$ and $`9 W_2 W_3`$. The two labels in each such pair are necessarily different.

## 3. Divisor selection

Given labels $`v,w`$ of any such pair write

```math
|m|=m_0 m_1,\qquad (m_1,vw)=1,
```

where all primes dividing $`m_0`$ divide $`vw`$. Uniformly over pairs the number of possible $`m_0`$ is $`\lesssim1`$. Indeed $`vw`$ has $`O(\log H/\log\log H)`$ distinct prime factors by the factorial lower bound on their product, and the sum of the exponents in $`m_0`$ is $`O(\log H)`$. The resulting binomial bound on the number of exponent vectors is subpower.

Choose a common subpower $`C_1\to\infty`$ so large that for each pair the number of $`m\in\mathcal M`$ with $`m_1<A_3/C_1`$ is less than half $`J(t;\mathcal M)`$ uniformly in $`t\in E`$. This is possible by (2) and the bound $`\lesssim A_3/C_1`$ just proved, whose subpower loss is independent of $`C_1`$. For every other $`m`$ there is a divisor

```math
d\mid |m|,\quad d\asymp_* A_3,\quad
d\le A_3/C_1,\qquad (d,vw)=1. \tag{4}
```

To obtain one multiply the primes of $`m_1`$, with multiplicities, until the next would first exceed the bound. The lower cutoff on $`d`$ may be taken to be $`A_3/(C_1 P)`$ with $`P\ge2`$ a common subpower bounding the prime factors of all $`|m|`$.

At fixed $`t,m`$ choose one divisor in the indicated size range maximizing the weight of distinct-center pairs with $`(d,vw)=1`$, assigning zero if the range is empty. This choice may depend on $`t`$, made measurably by a fixed tie rule. Let $`Q_m(t)`$ be the weight so obtained. Since $`|F_1|\le1`$, summing first over multipliers for each pair and then over pairs gives

```math
\sum_m |F_1(mt)| Q_m(t)
\gtrsim J(t;\mathcal M)\, W_2 W_3. \tag{5}
```

Indeed each pair had at least half the Fourier weight on multipliers admitting (4), and the maximum over divisors costs only a subpower compared with the sum.

As $`Q_m(t)\le9W_2 W_3`$, we may restrict to multipliers with $`Q_m(t)\gtrsim W_2 W_3`$, keeping Fourier weight $`\gtrsim B`$. Pigeonhole just as in [the shorter length argument](../smooth-paths/fourier.md#a-shorter-length-when-both-counts-are-large). On a subset $`E_0`$ with $`|E_0|\gtrsim|E|`$ there are $`l`$ distinct chosen divisors $`D\le d<2D`$ per angle, each having Fourier weight

```math
\sum_{m:\ d\ {\mathrm{chosen}}} |F_1(mt)|\gtrsim B/l
```

among the retained multipliers. The numbers $`D,l`$ are fixed. For every such $`t,d`$, the distinct-center pairs at $`t`$ with $`(d,vw)=1`$ have total weight $`\gtrsim W_2 W_3`$.

## 4. Projection

Set

```math
M'=M/(2D),\qquad B'=B/l,\qquad
\mathcal M'=\{m/d:m\in\mathcal M,\ d\mid |m|,\ D\le d<2D\}.
```

We include **all** such divisions to allow the angle dependence above. Since $`l\le2D\ll A_3`$ and by the number of multiples of each fixed $`d`$, we have $`1\lesssim B'\lesssim M'`$. At an image angle $`s=d t\bmod 1`$ the terms for this one $`d`$ are distinct in $`\mathcal M'`$, giving $`J(s;\mathcal M')\gtrsim B'`$.

Every original hit maps to a hit at $`s`$ of radius $`1/M'`$ by

```math
t=(s+j)/d,\quad 0\le j<d,\qquad
(v,n)\mapsto (v,dn-jv).
```

This is injective and transforms centers by $`c\mapsto c'=dc-j`$. So the projected trimmed count $`T_i(s;M')`$ is at least $`W_i`$, larger than $`N/M'`$ by a factor tending to infinity since $`2D\le2A_3/C_1`$. In particular $`M'\to\infty`$.

Let $`n_{c'}'`$ be the multiplicity of $`c'`$ at $`s`$ in role $`i`$. Weight every projected hit by

```math
\lambda'=\min(1,W_i/n_{c'}').
```

The total weight in this role is at most $`W_i+T_i(s;M')\le2T_i(s;M')`$.

For any mapped hit with $`(d,v)=1`$, we have $`n_{c'}'\le n_c^+`$. Indeed the denominator of $`c`$ divides $`v`$, hence is coprime to $`d`$ and is unchanged in $`c'`$. Any projected hit at $`c'`$ thus has a label $`u`$ for which $`uc`$ is integral. The bound $`|u(s-c')|\le2D/M`$ implies $`|u(t-c)|\le2D/(dM)\le 4r`$. This proves the multiplicity comparison. By (3) we obtain

```math
\lambda'\gtrsim\lambda. \tag{6}
```

Let $`\mathcal E(s)`$ count the incoming pairs $`(d,j)`$ with a selected $`d`$ at $`t\in E_0`$. For each one, (6) implies a contribution $`\gtrsim W_2 W_3`$ in projected product weight from pairs with distinct centers and $`(d,vw)=1`$. Any such projected pair $`(v,a),(w,b)`$ determines $`d`$ up to subpower choices since $`d\mid vb-wa\ne0`$ and the determinant is polynomially bounded. Then $`j`$ is unique modulo $`d`$ by $`a+jv\equiv0\bmod d`$. Hence

```math
\mathcal E(s)\lesssim
  \frac{T_2(s;M')T_3(s;M')}{W_2 W_3}. \tag{7}
```

The change of variables gives $`\int\mathcal E\ge Dl|E_0|`$. Pigeonhole dyadic bands $`T_i(s;M')\asymp A_i' N/M'`$ retaining $`\int_{E'}\mathcal E\gtrsim D l|E|`$ on the corresponding set $`E'`$ of projected angles. Then $`A_i'\to\infty`$ and by (7)

```math
|E'|\gtrsim
  \frac{Dl |E| A_2 A_3}{D^2 A_2' A_3'}
\gtrsim \frac{M'/N}{A_2' A_3' B'}.
```

This is (1) at a strictly smaller limiting length exponent since $`D\asymp_* A_3`$. The contradiction proves Theorem 1.

## 5. Checks

Run Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) tests 26,625 weight comparisons, including 6,459 where a formerly largest center ceases to be largest. It checks 10,083 coprime lifts and finds 3,596 failures of the multiplicity comparison without coprimality. For the divisor selection it checks 8,379 systems with 195,520 eligible pair products counted across those systems. These are finite diagnostics of the ingredients, leaving the asymptotic estimates to the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
