# Products of multipliers

[Main results and proof index](README.md)

## 1. The shared sample

Take

```math
\tau=\eta/20,\qquad \xi=\tau/10^4,\qquad
\delta=\tau \xi^3/(4\cdot10^6).
```

Use notation from the [statement](README.md). By positivity it suffices to prove (1) with $`f\ge0`$, and coefficients the indicators of (2). Call this operator $`T`$ before deletion, using ordinary counting measure on the $`p`$ coordinate. Write $`B_p(t)=1_{\{|F_p(pt)|\ge N^{-\delta}\}}`$.

For each row $`p,t`$ consider

```math
M(p,t)=\frac1P TT^*1(p,t)
  =\frac1P \sum_{m,p',m'\le P}
B_p(t)\,\frac1{m'}\sum_{j=0}^{m'-1}
B_{p'}((mt+j)/m'). \tag{3}
```

The sum requires both denominators $`\operatorname{den}(m/p),\operatorname{den}(m'/p')\ge N^\eta`$. Indeed the adjoint takes a uniform average over the preimages of $`mt`$ under multiplication by $`m'`$.

It is enough to bound $`M(p,t)\le N^{-\delta}`$ for all $`p`$ outside $`E`$. Deleting those times in the operator can only decrease the row sums. For the restricted operator the shared-sample measure on pairs of rows is symmetric and nonnegative, so $`2|ab|\le |a|^2+|b|^2`$ gives the asserted norm bound.

Define

```math
x=p m',\qquad y=p' m,\qquad
R(x,y)=\max(x,y)/\gcd(x,y).
```

Split (3) into $`M_+`$ using $`R(x,y)\ge N^\tau`$ and $`M_-`$ using the remaining terms.

## 2. Integrated bound at large reduced height

Take $`F(t)=N^{-1}\sum_{v\in V}e(vt)`$. For each fixed $`p,p',m,m'`$ we have

```math
\int B_p(t)\frac1{m'}\sum_{j=0}^{m'-1}B_{p'}((mt+j)/m')\,dt
  \le N^{4\delta}\int |F(xz)F(yz)|^2\,dz. \tag{4}
```

To see this, majorize each indicator by $`N^{2\delta}`$ times the corresponding squared Fourier magnitude. Expand the squares, with label differences $`u,w`$ in the two sums. Averaging over $`j`$ first imposes $`m'\mid p'w`$. Integrating in $`t`$ then requires $`xu+yw=0`$. Drop the divisibility restriction and bound every weight by one to get (4).

There are $`N^{o(1)}`$ possible quadruples for each $`x,y`$, by divisor bounds. Hence

```math
\sum_{p\le P}\int M_+(p,t)\,dt
  \le \frac{N^{4\delta+o(1)}}P
\sum_{\substack{x,y\le P^2\\R(x,y)\ge N^\tau}}
\int |F(xz) F(yz)|^2\,dz
  \le P N^{-1-8\delta}. \tag{5}
```

Indeed the [summed-square proposition](../paired-peaks/README.md#2-a-quantitative-inverse-for-the-summed-squares) applies at $`H=P^2\in[N^\tau,N^{1-\tau}]`$, with its saving parameter $`4\delta`$. If the sum on the right were at least $`P^2 N^{-1-16\delta}`$ along a sequence, a dyadic range of $`R(x,y)`$ would give its hypothesis with loss $`16\delta`$. A translate of length at most $`N^{1+\xi}`$ would contain at least $`N^{1-\xi^2}`$ labels, contrary to the assumption on $`V`$.

Delete times for which $`M_+(p,t)>N^{-\delta}/2`$ at any $`p`$. By (5) the cost is at most $`2P N^{-1-7\delta}`$.

## 3. Pointwise bound at small reduced height

Fix $`p,t`$ and choose $`d=\operatorname{den}(m/p)\mid p`$ in $`N^{o(1)}`$ ways. Write

```math
\frac m p=\frac r d,\qquad
  \frac{m'}{p'}=\frac{r'}{d'}
```

in lowest terms. In $`M_-`$ there are at most $`N^{2\tau}`$ choices of the reduced quotient

```math
\lambda=\frac y x=\frac{r d'}{r'd}.
```

The denominator $`d'`$ is at least $`N^\eta`$ by (3).

There are only $`N^{o(1)}`$ choices of $`d'`$ for fixed $`d,\lambda`$. Indeed $`d'/\gcd(d',d)`$ divides the numerator of $`\lambda`$ since $`\gcd(d',r')=1`$. Fix one of them. Each $`r'\le P`$ now determines $`r`$, hence $`m`$, and there are at most $`P/d'\le P N^{-\eta}`$ choices of $`p',m'`$ with this reduced fraction.

For each such choice, the second peak is tested on a complete translated grid of order $`r'`$ since $`p'/m'=d'/r'`$ in lowest terms. The average in (3) is at most

```math
N^{2\delta}\frac1{r'}\sum_{j=0}^{r'-1}
|F_{p'}(d'mt/r'+j/r')|^2
  \le N^{2\delta}K(r'),
  \qquad K(s)=N^{-2}\#\{v,w\in V:s\mid v-w\}.
```

The last estimate follows by expansion. The diagonal contributes at most $`P/N`$ to $`\sum_{s\le P} K(s)`$, and each nonzero difference contributes on at most $`N^{o(1)}`$ divisors since it is polynomially bounded. Consequently

```math
M_-(p,t)\le N^{2\tau+2\delta-\eta+o(1)}
  \le N^{-\delta}/2.
```

This completes the proof.
