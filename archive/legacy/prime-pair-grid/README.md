# A three-quarter bound with unrestricted powers of two primes

**AI-assisted preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We allow two exceptional primes in the divisibility distribution on a single grid. Their powers can occur in arbitrary proportions on each interval of scaled positions. To handle the two smallest prime pairs we use a rational time test on the entire list supplied by the [scalar frame theorem](../scalar-frames/README.md#2-results). It compares counts at two different scales, including a scale at which a finite covering law is not required.

## 1. Theorem

Let $`A_N`$ be sets of at most $`N`$ distinct positive integers. Assume tightness on the scale $`N`$ and almost coverage at uniform time $`\theta`$ modulo one,

```math
\lim_{C\to\infty}\limsup_{N\to\infty}
|A_N\setminus[1,CN]|/N=0,\qquad
\Pr_\theta(\exists a\in A_N:\|a\theta\|\le 1/N)\longrightarrow1.
```

Here $`\|x\|`$ denotes distance to the nearest integer. Fix two distinct primes $`p<q`$ and let $`d(m)`$ be the largest divisor of $`m`$ supported on $`p,q`$. On each interval $`0<a<b<\infty`$ put

```math
L_N(m)=\#\{j\in A_N:a<j/N<b,\ m\mid j\}.
```

**Theorem.** If for every such interval and every fixed positive integer $`m`$,

```math
L_N(m)=\frac{d(m)}{m}L_N(d(m))+o(N), \tag{1}
```

then

```math
\liminf_{N\to\infty}|A_N|/N>189/250=0.756.
```

This includes limits with a horizontal density depending on the scaled position and on both $`p`$-adic and $`q`$-adic coordinates. More generally (1) restricts only divisibility counts of individual labels. The selection need not be independent between labels, even on a fixed list of multiples. The statement also applies after removing $`o(N)`$ labels and dividing the remaining list by a common factor, provided the resulting sets satisfy tightness and (1). The removed labels cost $`o(1)`$ in hit probability and the division preserves it.

The [earlier two-prime result](../diagonal-frames/sparse.md#3-two-primes-to-the-first-power) used only the first powers in the modulus. The case of unrestricted dependence of the divisibility counts on all primes remains open in this argument.

## 2. Two scales from one finite cover

Pass to a subsequence approaching the lower limit $`\rho`$, then to a further subsequence giving the [profiles of the scalar frame theorem](../scalar-frames/README.md#1-setting-and-profiles). Use $`c=(1-1/p)(1-1/q)`$ and let $`F_d(x)`$ be the mean profile on the class where the part supported on $`p,q`$ is exactly $`d`$. The class has Haar measure $`c/d`$. For $`t>0`$ define

```math
\rho=c \sum_d\frac1d\int_0^\infty F_d(x)\,dx,\qquad
S(t)=\sum_{m\ge1} F_{d(m)}(m/t), \tag{2}
```

where $`d`$ runs over $`p^i q^j`$ with $`i,j\ge0`$. The first identity uses tightness.

For almost every $`t>1`$ there is a random finite list $`A`$ of distinct positive integers which almost surely covers the circle at radius $`1/t`$. Thus at every time some $`m\in A`$ hits within that radius. Its inclusion probabilities are $`F_{d(m)}(m/t)`$, so its expected size is $`S(t)`$. This is [Scalar frames, Theorem 1](../scalar-frames/README.md#2-results), applied with $`s=1/t`$.

We use the finite Lonely Runner theorem through fourteen positive speeds. The last two cases are [Allikvere, Theorem 1.1](https://arxiv.org/pdf/2609.02604v2#page=1). For the earlier cases see [Sungkawichai and Trakulthongchai, Theorem 1.3](https://arxiv.org/pdf/2604.23906#page=2) and the references there. We rely on those computer-assisted results. For nonintegral $`t>1`$ each such covering list has size at least

```math
K(t)=\min(15,\lfloor t\rfloor).
```

Indeed if it had $`k<K(t)`$ speeds, some time would have all distances at least $`1/(k+1)>1/t`$.

We will sometimes use a further prime $`\ell>31`$ outside $`\{p,q\}`$. For $`\ell/2<t<\ell`$ consider all the times $`a/\ell`$, $`1\le a<\ell`$. Each label coprime to $`\ell`$ hits at just two of these times since only residues $`\pm1`$ qualify. Consequently, unless a multiple of $`\ell`$ occurs, the list has at least $`(\ell-1)/2`$ labels. Put $`g=(\ell-1)/2-15`$. In both cases

```math
|A|+g\,\#(A\cap\ell\mathbb Z)\ \ge\ 15+g.
```

Since $`d(\ell m)=d(m)`$, the expected count of multiples is exactly $`S(t/\ell)`$. In particular

```math
S(t)+g S(t/\ell)\ge K(t)+g
  \qquad(\ell/2<t<\ell) \tag{3}
```

almost everywhere. Only the inclusion probabilities of the list at $`t`$ have been used. No covering assumption at $`t/\ell<1`$ enters (3).

## 3. The weights

For $`q\ge19`$ the [single-prime estimate with the other prime charged by its unit density](../scalar-frames/README.md#3-numerical-consequences-of-theorem-1) already gives $`\rho>.801(1-1/q)>.756`$. For the remaining pairs use the table. A blank prime means to omit (3) and use $`g=0`$.

| Prime pair | Upper endpoint $`T`$ | Extra prime $`\ell`$ | Scale $`b`$ |
| --- | ---: | ---: | ---: |
| $`(2,3)`$ | 30 | 43 | 1 |
| $`(2,5)`$ | 27 | 41 | 1 |
| $`(2,7),(2,11)`$ | 23 | | 1 |
| $`(2,13),(2,17)`$ | 22 | | 1 |
| $`(3,5)`$ | 21 | | 1 |
| $`(3,7)`$ | 20 | | 1 |
| $`(3,q)`$ with $`11\le q\le17`$, or $`p=5`$ | 19 | | 1 |
| $`7\le p<q\le17`$ | 18 | | $`15/16`$ |

With $`\mu`$ the Möbius function, put

```math
f(t)= b\,\mathbf1_{1<t<T}
  \left(\sum_{\substack{r\le T/t\\(r,pq)=1}}\frac{\mu(r)}r\right)_+.
```

Let $`h(t)=g\mathbf1_{\ell/2<t<\ell}`$ when the extra prime is used, and zero otherwise. Multiply the lower bounds of §2 by $`c f(t)\,dt/t^2`$ and use $`u=t/\ell`$ in the second term of (3). This gives

```math
D:=c\int_1^T f(t)(K(t)+h(t))\,\frac{dt}{t^2}
  \le c\int_0^\infty B(t)S(t)\,\frac{dt}{t^2},
  \qquad B(u)=f(u)+\frac{h(\ell u)}{\ell}f(\ell u), \tag{4}
```

where $`B=f`$ without an extra prime. By Tonelli, writing $`m=dr`$ and substituting $`x=m/t`$, the right side is

```math
c\sum_d\frac1d\int_0^\infty F_d(x) W(x/d)\,dx,
  \qquad W(y)=\sum_{(r,pq)=1}\frac{B(r/y)}r. \tag{5}
```

All sums over $`r`$ are over positive integers. The form of $`f`$ comes from formally inverting the sum in (5) with the Möbius function. The truncation, positive part and the extra prime terms are included in the check below.

In all 21 cases the [exact calculation](check_pair.py) gives $`W\le1`$ off the breakpoints and

```math
D\ge\frac{5409374800157}{7153632228600}>\frac{189}{250}.
```

Together with (2), (4) and (5) this proves the theorem.

## 4. Finite verification

The endpoints for integrating (4) are $`T/j`$ for $`1\le j\le T`$ and half-integers from $`1`$ through $`T`$. Evaluate the constants at midpoints. A subinterval $`(a,b')`$ contributes the factor $`1/a-1/b'`$ under $`dt/t^2`$. For the combined weight $`B`$ include a second copy of the interval divided by $`\ell`$ with the corresponding weight in (4) whenever (3) applies.

For $`0<y\le128`$ start $`W`$ at zero. Each jump $`z`$ of $`B`$ at $`x`$ gives a jump $`-z/r`$ of $`W`$ at $`r/x`$ for each $`r\le128x`$ coprime to $`pq`$. Combine coincident jumps before checking each constant value. Common denominators in the sweep allow integer arithmetic.

For $`y>128`$ put $`J(t)=B(t)/t`$, taking the right-continuous version of the step weight. The count of positive integers $`r\le x`$ coprime to $`pq`$ differs from $`cx`$ by less than two by inclusion and exclusion. By summation by parts,

```math
W(y)=\frac1y\sum_{(r,pq)=1} J(r/y)
  \le c\int J(t)\,dt+\frac{2}{128}\operatorname{Var}(J).
```

Here $`\operatorname{Var}`$ denotes total variation. Between jumps $`J`$ is nonincreasing and it vanishes at both ends, so its variation is twice the sum of the positive jumps $`z/x`$. The integral on every interval of constant $`B`$ is bounded above by the trapezoidal sum on eight equal parts, by convexity of $`1/t`$. The resulting upper bounds are all less than $`0.919`$.

Run the [checker](check_pair.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_pair.py
```

It checks the 21 prime pairs with 34,008 breakpoints in total. It does not rerun the finite Lonely Runner proofs.
