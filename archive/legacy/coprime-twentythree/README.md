# Coprime sums at density eight twenty-thirds

**AI-assisted preprint for independent review, 16 December 2026.**
This addresses [Eberhard and Mellon, Problem 1.2 and Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13)
for cyclic groups whose least prime factor congruent to two
modulo three is twenty-three. We allow arbitrary exponents
and arbitrarily many other primes. A finite certificate is
part of the proof. There is no formal verification.

The [normal-covering application](alternating.md) gives an exact formula for alternating groups of sufficiently large degree divisible by twenty-three and prime to 5610. It also calculates the sharp cost of two exceptions to a minimum pattern.

## 1. The theorem

On $`G=\mathbf Z/n\mathbf Z`$ write $`\mu`$ for uniform probability.
An additive triple $`a,b,a+b`$ is **primitive** if
$`\gcd(a,b,n)=1`$. Repeated positions are allowed. Put

```math
T=8/23,\qquad R=2\cdot3\cdot5\cdot11\cdot17=5610.
```

**Theorem.** Suppose $`\gcd(n,R)=1`$ and $`A\subseteq G`$ has no
primitive triple. Then $`\mu(A)\le T`$. Equality holds precisely
when $`23\mid n`$ and $`A`$ is the inverse image modulo twenty-three
of a nonzero dilate of $`\{8,\ldots,15\}`$. If
$`\epsilon=T-\mu(A)\le1/10^8`$, then $`23\mid n`$ and one such inverse
image $`F`$ satisfies

```math
\mu(A\triangle F)\le18\epsilon.
```

These inverse images are ordinary sum-free. In particular the
two maxima coincide when $`23\mid n`$. The bound need not be
sharp for orders without twenty-three.

The proof extends the [six-seventeenths method](../coprime-seventeen/).
The main new difficulty is that the first prime removal can
start with an exterior of density below a third. We control
the number of troublesome shifts by showing that translation by
three times such a shift nearly preserves the exterior set on
many layers. A short Kneser argument bounds how often this
can happen. We also use a
difference estimate combining all divisibility patterns, add
five-cycles to the lattice inequalities and iterate the
comparison of different rounding times.

## 2. Nine primes

Put $`P=(7,13,19,23,29,31,37,41,43)`$. Let $`D`$ be cyclic with precisely
these distinct prime divisors. Suppose $`X\subseteq W\subseteq D`$
and no primitive triple in $`W`$ meets $`X`$. Let $`U(X)`$ consist of the
labels that **do not** complete two points of $`X`$ to a primitive
triple, allowing any position for the completing label.
Thus $`W\subseteq U(X)`$. Write $`x,w,u`$ for the densities of
$`X,W,U(X)`$, respectively, and $`b=(2x+w)/3`$. Write $`v_+=\max(v,0)`$.

**Nine-prime lemma.** We have

```math
u\le T+\frac{69}{2}(T-b)+\frac6{25}(w-T)_+. \tag{S}
```

If $`x>345/1000`$, then $`U(X)`$ is contained in a full inverse image
$`F`$ of a nonzero dilate of $`\{8,\ldots,15\}`$ modulo twenty-three.

The proof is in [§§5–7](bounds.md), [the shift estimate](shifts.md),
[§8](split.md) and [§§9–10](lattice.md). As $`u\ge w\ge b`$, (S)
excludes $`b>T`$. With $`\delta=T-b`$, (S) and $`2x=3b-w`$ give

```math
\delta\ge0,\qquad (u-T)_+\le\frac{1725}{38}\delta,\qquad
x\ge T-25\delta. \tag{1}
```

## 3. Comparing rounding times

Enlarge the order $`n`$ by adjoining one copy of each missing
prime in $`P`$, and take the inverse image of $`A`$. Its density is
unchanged, and a primitive triple in this inverse image would
project to one in $`A`$. The enlarged group is $`D\times H`$, with $`D`$
containing the full prime powers of $`P`$. Every prime of $`|H|`$
is at least forty-seven.

For $`i\in D`$ let $`f_i`$ be the fiber density of the enlarged set.
Put

```math
z_i=L_{47}(f_i),\qquad
L_Q(v)=\min\left(Qv-1,\frac{Qv-1}{Q-1}\right).
```

Every primitive triple $`i,j,k=i+j`$ in $`D`$ satisfies

```math
z_i+z_j+z_k\le1. \tag{2}
```

Indeed $`L_{47}`$ sends indicator values to $`1,-1`$, giving the
corresponding inequality on the full group. Average away one
prime power of $`H`$ at a time. With the other labels fixed to a
primitive triple, the test at the prime $`p`$ being removed passes
at every first-digit solution except the pair $`(0,0)`$. For
passing digits, the inequality holds at every compatible choice
of higher digits. Average from highest to lowest digit by the
[rank lemma, §1](../coprime-thirds/rank.md) with $`Q=47\le p`$.
A carry from lower digits just translates the output row.
Only the lowest digit has the exception $`(0,0)`$. This proves
(2), including for repeated labels.

Put $`h_i=(z_i)_+`$, $`s_i=1+\min(0,z_i)`$, so $`47f_i=46h_i+s_i`$.
For $`0\le t\le1`$ put

```math
X_t=\{i:h_i>1-2t/3\},\qquad W_t=\{i:h_i>t/3\}.
```

Then $`X_t\subseteq W_t`$ and a primitive triple in $`W_t`$ meeting
$`X_t`$ would violate (2). Denote the quantities of §2 by
$`x_t,w_t,u_t,b_t,\delta_t`$ and put $`r_t=(u_t-T)_+`$. We have

```math
\mathbb E h=\int_0^1 b_t\,dt,\qquad
\mathbb E s\le\frac43\int_0^{3/4}u_t\,dt. \tag{3}
```

Indeed, when $`h_i\le1/3`$ the times spent in $`W_t,X_t`$ are $`3h_i,0`$,
and otherwise they are $`1,(3h_i-1)/2`$. Also $`i\notin U(X_t)`$
implies $`z_i<-1+4t/3`$ by (2). In particular $`i\in U(X_t)`$ for
all $`t<3s_i/4`$.

There is a second inclusion,

```math
W_t\subseteq U(X_{\phi(t)}),\qquad
\phi(t)=(3+t)/4.
```

Two entries greater than $`1-2\phi(t)/3=1/2-t/6`$ and one greater
than $`t/3`$ would violate (2). Consequently (S) gives

```math
r_t\le\frac{69}{2}\delta_t+\frac6{25}r_{\phi(t)}.
```

The intervals $`I_j=\phi^j([0,3/4))`$, $`j\ge0`$, partition $`[0,1)`$.
Integrating on each interval and changing variables, we obtain

```math
\int_{I_j}r_t\,dt\le\frac{69}{2}\int_{I_j}\delta_t\,dt+
  \frac{24}{25}\int_{I_{j+1}}r_t\,dt.
```

Iterate from $`j=0`$. The remainder tends to zero since $`r_t\le1`$,
so

```math
\int_{I_0}r_t\,dt\le\frac{69}{2}\sum_{j\ge0}
  \left(\frac{24}{25}\right)^j\int_{I_j}\delta_t\,dt.
```

Since $`(4/3)(69/2)=46`$, combining with (3) yields

```math
47(T-\mu(A))\ge\frac{46}{25}\int_{3/4}^1\delta_t\,dt.
\tag{4}
```

This proves $`\mu(A)\le T`$.

## 4. Stability and equality

Suppose $`\epsilon\le1/10^8`$. By (4) choose
$`3/4<t<151/200`$ with $`\delta_t\le5110\epsilon`$. Then
$`x_t\ge T-25\cdot5110\epsilon>345/1000`$ by (1). Fix this time.
The nine-prime lemma puts $`X_t\subseteq F`$ for a full inverse
image $`F\subseteq D`$ as in the theorem.

For each $`k\notin F`$ there are two of the eight residues
modulo twenty-three summing to $`k\bmod23`$, as seen by adding
the interval $`[8,15]`$ to itself. In the full inverse images of
this pair of residues there are at least $`c|D|`$ ordered primitive
representations $`i+j=k`$, where

```math
c=\frac1{23}\prod_{p\in P,\ p\ne23}(1-1/p).
```

Indeed $`i`$ varies freely off twenty-three, and when $`p\mid k`$
we exclude a zero digit at $`p`$. Losing either entry to
$`F\setminus X_t`$ costs at most $`2(T-x_t)|D|`$ representations.
Thus more than $`\rho|D|`$ remain with both inputs in $`X_t`$, where

```math
\rho=c-2(T-345/1000)>225/10000.
```

On $`X_t`$ put $`d_i=1-h_i`$. We have $`h_i>149/300`$ there. For any of
these representations (2) gives

```math
1+z_k\le d_i+d_j,\qquad z_k<1/150.
```

When $`z_k\le0`$ we have $`47f_k=1+z_k`$, and otherwise
$`47f_k=1+46z_k<196/150`$ and $`d_i+d_j>1`$. In either case

```math
47f_k\le(196/150)(d_i+d_j).
```

Sum over $`k\notin F`$ and the indicated representations.
Each entry of $`X_t`$ occurs at most $`2T|D|`$ times counting both
positions. As $`(196/150)\cdot2T/\rho<41`$, we have

```math
47\sum_{k\notin F}f_k\le41\sum_{i\in X_t}d_i
  \le\frac{41}{46}\,47\sum_{i\in F}(1-f_i).
```

The last inequality uses $`47(1-f_i)=46d_i`$ on $`X_t`$.

The mass outside $`F`$ is therefore at most $`41/46`$ of the missing
mass inside $`F`$. Their difference in the other order equals
$`\epsilon`$, so their sum is at most $`87\epsilon/5\le18\epsilon`$.
If twenty-three had to be adjoined, the enlarged set would be
independent of that digit and its symmetric difference from
$`F`$ would have density at least $`T`$, impossible. Thus twenty-three
was present, and projecting back preserves the distance to this
inverse image. This proves stability and equality.

## Verification

The external mathematical inputs are the
[rank lemma](../coprime-thirds/rank.md) and
[Kneser's addition theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf).
The shift estimate is proved [here](shifts.md).
Keep [check.py](check.py) and [covers.dat](covers.dat) together.
Use Python 3.10 or later to run

    python3 -IB check.py

The checker uses standard-library exact arithmetic. It verifies
the successive prime removals, the eight-point sets modulo
twenty-three, 690 density intervals, and four lattice covers
with 22,689 positive weights and 1,357 assignments of primes to
groups. See the [certificate description](lattice.md).

OpenAI Codex and collaborating AI agents developed these
arguments under human direction. The proofs and finite
arithmetic are offered for independent review.
