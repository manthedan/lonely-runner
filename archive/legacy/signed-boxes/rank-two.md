# A rational test for a large two-dimensional progression

[Main results and proof index](README.md)

The procedure is effective and uses only elementary arithmetic. Write $`\|x\|`$ for distance to an integer and

```math
p_N(V)=|\{t\in\mathbb R/\mathbb Z:\ \|vt\|>1/N\quad(v\in V)\}|
```

with normalized length.

**Theorem.** Let $`P_0\le P\le N^{1/100}`$, where $`P_0`$ is a sufficiently large absolute constant. Take integers $`I,J\ge1`$, positive integers $`A,B`$ with $`\gcd(A,B)=1`$, and suppose

```math
N\le IJ\le\sqrt P\,N,\qquad L=\max(B/I,A/J)\ge P^5.
```

Let $`V`$ contain at most $`N`$ distinct positive integers. Suppose every member has a representation

```math
v=iA+jB,\qquad |i|\le I,\quad |j|\le J,
```

with $`\max(|i|,|j|)\le N/(2P)`$ whenever $`ij=0`$. Then

```math
p_N(V)\ge P^{-10}. \tag{1}
```

An arbitrary common integer factor on all speeds is allowed. If $`m`$ additional speeds are present, the conclusion becomes $`p_N\ge P^{-10}-2m/N`$.

One can take $`P=K^2`$ for $`K\le N^{1/200}`$ sufficiently large, giving a bound $`K^{-20}`$ for $`N\le IJ\le KN`$ and $`L\ge K^{10}`$. Neither side length is required to grow. A single translate $`V\subset B+A[-I,I]`$ can use $`J=1`$ if the size and height bounds hold. Multiple translates with offsets $`jB`$ use the same test. For bounded $`IJ/N`$, the [qualitative result](../progressions/README.md) for boundedly many generalized progressions is more general. This argument also applies to growing volume, with an explicit dependence on the volume ratio. It does not give a uniform positive lower measure for arbitrary growing ratios.

## 1. Choosing a prime

Write $`\tau=1/(1000P^2)`$ and $`c=\tau/16`$. Use one representation for each speed. For now ignore the two axes. Let $`\Lambda`$ be the number of different directions of the non-axis coefficient pairs. Every such pair is a positive integer times a primitive pair oriented to give a positive speed.

There are two possibilities.

* If $`\Lambda\le N-10\tau N`$, put $`p=1`$.
* Otherwise we can select a prime $`p\le P`$ for which the number $`B_p`$ of directions having **any** pair with both coordinates divisible by $`p`$ satisfies

```math
p^2B_p\le N/8. \tag{2}
```

To prove the second statement, take one representative per direction and write $`g=\gcd(|i|,|j|)`$ for it. There are at most $`4IJ/T^2`$ representatives with $`g\ge T`$ since their primitive pairs lie in the correspondingly divided box. Thus those with $`g>P^2`$ cost at most $`4\sqrt P\,N/P^4`$ directions. For the rest

```math
\sum_{p\le P\text{ prime}}p^2\#\{g\le P^2:p\mid g\}
  \le\sum_{g\le P^2}g^2\ll IJ\log P.
```

All sums on $`g`$ count representatives. The first inequality follows by bounding the sum of squares of the distinct prime divisors by $`g^2`$, and the second follows on dyadic intervals. There are $`\gg P/\log P`$ primes up to $`P`$, as follows by bounding the exponent of each prime in $`\binom{2n}n`$ by $`\log(2n)/\log p`$ and taking $`n=\lfloor P/2\rfloor`$. Averaging gives a prime with this contribution $`o(N)`$ uniformly as $`P`$ grows. The representatives with larger $`g`$ add $`o(N)`$ after multiplication by $`p^2`$. There are at most $`10\tau N`$ additional pairs, adding at most $`N/100`$. This proves (2).

## 2. Denominators

Use integers

```math
q=pr,\qquad (1-4\tau)N\le q\le(1-3\tau)N,
```

where $`r`$ has no prime divisor at most $`P^6`$ and

```math
\sum_{d\mid r,\ d>1}1/d\le P^{-4}. \tag{3}
```

There are $`\gg\tau N/(p\log P)`$ such $`q`$. The convention $`p=1`$ gives $`q=r`$.

Apply the [elementary sieve](denominators.md#2-rough-numbers) with cutoff $`T=P^6`$ and interval length $`X=\tau N/p\ge P^{97}/1000`$. The required $`T^{10}=o(X)`$ holds uniformly as $`N`$ grows since $`P\le N^{1/100}`$ and $`X\ge N/(1000P^3)`$. We get $`\gg X/\log P`$ rough integers. The sum of the left side of (3) over these integers is at most

```math
\sum_{T<d\le N}\frac{X/d+1}{d}\ll X/T+\log N.
```

Thus imposing (3) loses at most $`O(P^4(X/T+\log N))`$ integers. For large absolute $`P_0`$ this is less than half the lower bound, proving the claim. Throughout this chapter $`o(\tau)`$ denotes a bound whose ratio to $`\tau`$ tends to zero uniformly as $`P`$ grows. It suffices that $`P_0`$ make each use of this error small enough.

## 3. Resonances in a thin strip

Assume $`L=B/I\ge A/J`$ by symmetry. Fix integers $`a_1,b_1`$ with $`Ba_1-Ab_1=1`$. Put $`H=cL`$. For each $`q`$ consider the integer states

```math
0\le k<q,\qquad 0<s<H,\qquad
a=Ak+a_1s,\quad b=Bk+b_1s.
```

Give each state weight $`2(1-s/H)/(q H)`$. The total weight is between $`1-1/H`$ and $`1`$. The following estimates have no error from short arithmetic progressions in $`s`$. For an integer $`d>0`$ the weight of $`d\mid s`$ is at most $`1/d`$. For $`p`$ prime and $`p\nmid d`$, the weight of $`d\mid s,\ p\nmid s`$ is at most $`(1-1/p)/d`$.

Indeed

```math
F(x)=\sum_{j\ge1}(1-j/x)_+=x/2-1/2+\{x\}(1-\{x\})/(2x)
```

for $`x>0`$. We have $`F(x)\le x/2`$ by integration and $`F(x)-F(x/p)\le(1-1/p)x/2`$. For the latter, the variance of the sum of $`p`$ independent Bernoulli variables of parameter $`\{x/p\}`$ is at least $`\{x\}(1-\{x\})`$. This follows by applying $`(Y-n)(Y-n-1)\ge0`$ to that integer sum $`Y`$ with $`n=\lfloor\mathbb E Y\rfloor`$. The two estimates follow on setting $`x=H/d`$.

When $`p`$ is prime discard states with $`p\mid a,b`$, of weight at most $`1/p^2`$ by unimodularity and the preceding estimate. At a direction with primitive pair $`(i_0,j_0)`$, put

```math
v_0=i_0A+j_0B,\qquad z_0=i_0a_1+j_0b_1,\qquad \gcd(v_0,z_0)=1.
```

Consider the forbidden relation

```math
ia+jb\equiv0\pmod q,\qquad
(i,j)=g(i_0,j_0). \tag{4}
```

Put $`d=\gcd(g,r)`$, $`r'=r/d`$ and $`e=\gcd(v_0,r')`$. Modulo $`r'`$ the relation for the primitive pair requires $`e\mid s`$ and then holds for a fraction $`e/r'`$ of the values of $`k`$. In particular its weight is at most $`d/r`$.

When $`p`$ is prime and $`p\nmid g`$, (4) among states retained at $`p`$ has weight at most

```math
(1-1/p)\,d/q. \tag{5}
```

If $`p\nmid v_0`$, it needs $`p\nmid s`$ and one value of $`k\bmod p`$. Use the bound for $`e\mid s,\ p\nmid s`$. If $`p\mid v_0`$, it needs $`p\mid s`$ and $`p\nmid k`$, so use the bound for $`pe\mid s`$. In both cases the $`k`$ conditions combine by the Chinese remainder theorem, proving (5). When $`p\mid g`$ we simply use the weight $`pd/q`$.

## 4. A positive fraction of good states

In each direction the labels with $`d=1`$ forbid the very same states modulo $`r`$. Use one cost for their union, taking the larger cost if any has $`p\mid g`$ for prime $`p`$. The remaining labels with $`d>1`$ can all be charged separately. In the entire non-axis box their cost is at most

```math
\begin{aligned}
  \frac p q\sum_{i j\ne0,\ d>1} d
  &\le \frac{2p}q\sum_{ij\ne0}(d-1)\\
  &\le \frac{8p I J}q\sum_{h\mid r,\ h>1}\frac{\varphi(h)}{h^2}
    \ll P^{-5/2}=o(\tau).
\end{aligned}
```

Here $`d=\gcd(i,j,r)`$ and the second inequality uses the divisor identity for $`d`$ itself, then counts pairs with both entries divisible by $`h`$. By (3) this bound is uniform. The main cost, from $`d=1`$, is at most

```math
\begin{cases}
  \Lambda/q & p=1,\\[2mm]
  ((1-1/p)\Lambda+p B_p)/q & p\text{ prime}.
\end{cases}
```

Also exclude (4) for every nonzero pair in the box

```math
|i|\le2cN/J,\qquad |j|\le4cN/I. \tag{6}
```

Its non-axis cost is at most $`32p c^2N^2/(q I J)+o(\tau)=o(\tau)`$, using the same estimate for $`d>1`$ since the box is contained in the original one.

Now handle the axes, including (6). For each prime $`\ell\mid r`$ the weight of $`\ell\mid a`$ is at most $`1/\ell`$. Indeed either $`A`$ is invertible at $`\ell`$ or the condition requires $`\ell\mid s`$. The same holds for $`b`$. Discard every state with either divisibility for any such $`\ell`$, costing at most $`2P^{-4}`$ by (3). All remaining states have $`\gcd(q,a,b)=1`$. Also both coordinates have order at least $`r>N/(2P)`$ modulo $`q`$, so no required axis pair forbids a remaining state.

Thus when $`p=1`$ the good states have total weight at least

```math
1-1/H-\frac{1-10\tau}{1-4\tau}-o(\tau)\ge\tau.
```

When $`p`$ is prime the corresponding lower bound is

```math
1-1/H-\frac1{p^2}-\frac{1-7/(8p)}{1-4\tau}-o(\tau)\ge\tau
```

by (2) and $`2\le p\le P`$. Here $`1/H\le 16000/P^3=o(\tau)`$. In particular each denominator gives at least $`\tau qH/2`$ good states.

## 5. Disjoint intervals

For a good state take the interval

```math
\left|t-\frac b{q B}\right|\le\frac c{q B J}
```

on the circle. On a suitable real lift

```math
|qBt-b|\le c/J,\qquad |qAt-a|\le2c/I.
```

The second estimate uses $`Ba-Ab=s`$ and $`A/J\le B/I`$. If $`\|vt\|\le1/N`$ for one of the given speeds, the integer $`ia+jb`$ would be within $`q/N+3c<1`$ of a multiple of $`q`$. This contradicts the exclusion of (4).

Two intervals that intersect have a common real lift after adjusting $`a',b'`$ for the second state by an integer multiple of $`q'(A,B)`$. Then

```math
(i,j)=(q b'-q'b,\ q'a-qa')
```

lies in (6) and satisfies (4). Hence the pair is zero. Both triples $`(q,a,b)`$ and $`(q',a',b')`$ are primitive with positive first coordinate, so they agree. It follows that $`s=s'`$ and $`k\equiv k'\bmod q`$, recovering the original state. This proves disjointness.

Summing lengths gives

```math
p_N(V)\gg \frac{\tau N}{p\log P}\cdot
  \frac{\tau H c}{B J}
  = \frac{\tau^2 c^2 N}{p I J\log P}
  \gg \frac{1}{P^{19/2}\log P}\ge P^{-10}
```

for sufficiently large $`P`$, with the final comparison absorbing the absolute constants. This proves (1).

The [finite checks](check_rank_two.py) test the triangular weights, the resonance estimates and the disjoint interval construction on small examples.
