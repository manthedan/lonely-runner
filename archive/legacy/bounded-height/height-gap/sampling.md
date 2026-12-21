# Selecting nearly complementary reflections

[Main results and proof index](README.md)

From now on take $`c=10^{-10}`$ and $`C=2+c`$. Work with a [limiting profile](README.md#3-limiting-inputs) of an almost cover at this height. We will use an upper denominator just beyond the cap to select a lower denominator where reflection nearly complements the speed profile.

The doubling argument is related to [Peng, Lemmas 2.3–2.5](https://arxiv.org/pdf/2612.20846#page=7). We randomize the first step using the limiting density and retain two candidate denominators.

## 1. Small surplus above the cap

For $`q`$ of size $`Q=2+d`$ with $`c<d<2c`$ and prime to six, put

```math
\rho(q)=\prod_{p\mid q}(1-1/p),\qquad \Delta(q)=1-\rho(q).
```

These are the proportions of compact labels primitive and nonprimitive relative to $`q`$. The product is positive almost surely by integrability of the sum of the reciprocals involved.

For $`(h,q)=1`$ with $`d<h<1`$, define

```math
S_q(h)=F(2h)F(q-2h)-(1-F(h))(1-F(q-h)).
```

Then, almost everywhere,

```math
S_q(h)\ge0,\qquad
\int_{d<h<1,\,(h,q)=1} S_q(h)\,dh\le d+\Delta(q). \tag{S}
```

Indeed $`q`$ is always absent, and on these rows the extra terms in [rows, (2)](../rows.md#4-the-limiting-tests-with-fractional-densities) vanish. The $`3h`$ condition requires $`1-d<h<7/9`$, impossible. Also $`2(q-h)>2+2d`$ exceeds our cap. The row implication sends joint absence of $`h,q-h`$ to joint presence of $`2h,q-2h`$. Pairwise independence in the two pairs gives the sign, precisely the first inequality of the cited row estimate.

For the integral, $`h\mapsto 2h`$ preserves product measure onto its image since the real factor two cancels the compact index two, and it preserves primitivity relative to odd $`q`$. Fold values above $`Q/2`$ by $`j\mapsto q-j`$. The two pieces are disjoint by parity and together lie in $`(d,Q/2)`$. Consequently the first integral in the difference is at most the integral of $`F(h)F(q-h)`$ over primitive $`h`$ in $`(d,Q/2)`$. Subtract the second integral there and add back its part over $`(1,Q/2)`$. This gives at most

```math
\int_{d<h<Q/2,\,(h,q)=1} (F(h)+F(q-h)-1)\,dh
  +\rho(q)d/2
  \le 1-\rho(q)(1-d),
```

which proves (S).

## 2. A law supported entirely on lower gaps

Set

```math
c=10^{-10},\qquad \delta=10^{-6},\qquad P=10^6,\qquad P'=10^{15}.
```

Take $`d`$ uniform in $`(c,1.001c)`$, and $`x`$ uniform in $`(2c,\delta)`$, independently. A gap means a label where $`F<1`$. Write $`q,h`$ for labels of real sizes $`2+d,x`$. Their compact components are selected as follows.

Given a label $`h`$, set

```math
R(h)=\prod_{\substack{3\le p\le P\\p\nmid h}}\frac{p-3}{p-1}.
```

Take the compact component of $`h`$ with density $`R(h)/m`$ relative to Haar. The normalizer is

```math
m=\tfrac13\prod_{5\le p\le P}(1-2/p)>.00435.
```

The normalization follows by averaging one factor at a time. At each odd prime $`p`$ the average is $`1-2/p`$, with the factor at three interpreted as an indicator of divisibility by three. The [finite rational bound](check_gap.py) follows by starting at $`1/3`$ and rounding down to a multiple of $`10^{-15}`$ there and after each factor. In particular the selected $`h`$ satisfies $`3\mid h`$.

Set $`H=h`$ with probability $`F(h)`$ and $`H=2h`$ otherwise. In either branch its probability is at most $`F(H)`$ by the low pure test.

Take the compact component of $`q`$ Haar conditioned to be a unit at all primes through $`P'`$, and further conditioned that $`q-2H,q-4H`$ are units at all primes through $`P`$. This further conditioning has probability $`R(H)=R(h)`$ by counting the two forbidden unit residues whenever $`p\nmid H`$ at odd $`p\le P`$.

Declare failure if $`(q,h)\ne1`$ or if $`F(q-2H)=F(q-4H)=1`$. Write $`\alpha`$ for its probability. Then

```math
\alpha\le 1/P'+\frac{4(1.001c+1/P')}{m(\delta-2c)}<.093. \tag{1}
```

Indeed at $`p>P'`$ both original components are independent Haar, giving the first term by the sum of reciprocal squares. On primitive failure of the two gap tests,

```math
S_q(H)+S_q(2H)=F(2H)+F(4H)-(1-F(H))(1-F(q-H))\ge F(H),
```

again by the low pure test. Relative to independent compact Haar $`h`$ and $`q`$ conditioned only to be a unit through $`P'`$, the joint density in either branch is its branch probability divided by $`m`$, restricted to the stated unit conditions. Thus on the event considered this density is at most the sum of surpluses divided by $`m`$. Drop the extra unit conditions using nonnegativity. In each branch the two changes $`h\mapsto H,2H`$ preserve product measure onto their images and preserve primitivity relative to $`q`$. Their sizes lie between $`d`$ and one. Apply the surplus bound (S) four times, using $`\mathbb E\Delta(q)\le1/P'`$ for the reference law, proving (1).

Select $`q'`$ to be the first of $`q-2H,q-4H`$ with $`F(q')<1`$, using the first candidate if neither works. Let $`\nu`$ be its law **conditional on success**. All labels selected here have absolutely continuous laws by the construction and projection. We have $`q'`$ odd of size $`2-s`$ with $`0<s<8\delta`$.

## 3. Reflection estimate

Restrict $`F`$ to $`[0,2)`$ and periodize the real coordinate, obtaining $`f`$ on the compact group $`\mathcal G=(\mathbb R/2\mathbb Z)\times G`$. Use probability Haar measure hereafter for norms on this group. Put $`R_vf(u)=f(v-u)`$, reading $`v`$ modulo two in the real coordinate. We claim

```math
\mathbb E_\nu\|f+R_{q'}f-1\|_2^2\le\epsilon,\qquad
\int f(1-f)\le\epsilon,\qquad \epsilon=.000016. \tag{2}
```

Before conditioning on success we have $`s\le8x`$, and

```math
\mathbb E\Delta(q')\le 2\sum_{p>P}\frac{1}{p(p-1)}\le\frac1{P-1}.
```

Indeed conditional on $`H`$, $`q`$ modulo $`p>P`$ is uniform on units or on all residues. Each candidate is divisible by $`p`$ with probability at most $`1/(p-1)`$. Sum over both candidates and telescope over odd $`n>P`$ using $`2/(n(n-1))\le1/(n-2)-1/n`$. Consequently

```math
\mathbb E_\nu(3s/2+c+\Delta(q'))
  \le \frac{6(\delta+2c)+c+1/(P-1)}{1-\alpha}<\epsilon/2.
```

On success, at almost every primitive pair $`(q',u)`$ with

```math
s+c<u<2-2s-c,
```

the only possible hits at the inverse fraction of denominator $`q'`$ are $`q',u,q'-u`$. Here $`q'+u,2q'-u,2q'`$ exceed the height and the size of $`q'`$ is strictly between one and two. Use the [limiting inverse test](README.md#3-limiting-inputs). Conditional independence of these three pairwise nonproportional forms, together with $`F(q')<1`$, forces one of $`F(u),F(q'-u)`$ to equal one.

The excluded real length is $`3s+2c`$, normalized by two. With the nonprimitive labels, the average probability of exclusions is therefore at most $`\epsilon/2`$.

Write $`e`$ for this probability. The mean of $`f+R_{q'}f-1`$ is nonpositive since $`\int_{\mathcal G}f\le1/2`$, and the negative part is supported on exclusions. Thus its expected squared norm is at most its expected $`L^1`$ norm, at most $`2e`$. On the good part, the sum of variances $`f(1-f)+(R_{q'}f)(1-R_{q'}f)`$ is at most $`f+R_{q'}f-1`$. Everywhere this sum is at most $`1/2`$. Its integral in expectation is at most $`e+e/2`$, giving the second bound of (2).
