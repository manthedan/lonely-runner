# Charging the nonzero levels with only a gap between relations

[Main results and proof index](README.md)

This estimate applies to individual triples. It uses no bound on speeds or coefficient-box sizes. We impose omission of the central level by a bandlimited function before averaging.

## 1. Statement

Use $`M=10^{10}`$ and $`L=2M`$. Let $`v=(v_1,v_2,v_3)`$ be a triple of positive integers, let $`N\ge3`$, and use Haar probability on the time circle. A hit at all three speeds means $`\|tv-m\|_\infty\le 1/N`$ for an integral triple $`m`$, unique on choosing the lift of $`t`$. Then the following hold.

* If there is no nonzero integer relation of sup norm at most $`LN`$ on $`v`$, the probability of three hits is at most $`(8+1/320)/N^3`$.
* Let $`a`$ be a primitive integral relation on $`v`$ of sup norm at most $`LN`$. If every integral relation on $`v`$ of sup norm at most $`2LN`$ belongs to $`\mathbb Za`$, then the probability of three hits with $`a\cdot m\ne0`$ is at most $`(8+1/320)/N^3`$.

These conclusions permit repeated labels and zero entries of the relation. The integer $`a\cdot m`$ is invariant under changing the time lift. The factor $`1/320`$ can be made arbitrarily small by increasing $`L`$.

For example, suppose $`v_j=n\cdot b_j`$ with $`n,b_j\in\mathbb Z^d`$ and $`|(b_j)_i|\le L_i`$. Suppose the $`b_j`$ span a space of dimension at least two. If

```math
\max_i |\nu_i|/L_i> 6LN
  \quad\text{for every }0\ne\nu\in\mathbb Z^d,\quad n\cdot\nu=0,
\tag{1}
```

then one of the two alternatives applies. In fact every scalar relation of size at most $`2LN`$ gives a relation on the rows $`b_j`$, since the sum of the rows with these coefficients has scaled norm at most $`6LN`$. The space of row relations has dimension at most one.

## 2. An even decreasing majorant

Write $`s(t)=\sin(\pi t)/(\pi t)`$ with $`s(0)=1`$, and use the Fourier transform with phase $`e^{-2\pi i t\xi}`$. Consider

```math
D(t)=\int_{|t|}^\infty u s(u)^4\,du.
```

This is nonnegative, even, decreasing on $`[0,\infty)`$, and $`D(t)\le 1/(2\pi^4 t^2)`$ away from zero. Since $`D'(t)=-t s(t)^4`$ and $`\widehat{s^2}=(1-|\xi|)_+`$, the transform of $`D'`$ is supported on $`[-2,2]`$. Thus so is $`\widehat D`$. By integration in the opposite order and Plancherel on the derivative of the triangle,

```math
\int_{\mathbb R}D(t)\,dt=\int_{\mathbb R}t^2s(t)^4\,dt
  =\frac{2}{4\pi^2}.
```

For $`\epsilon=10^{-5}`$ set $`K(t)=2\pi^2 M D(Mt)`$. Its integral is one and

```math
\int_{|t|>\epsilon} K(t)\,dt\le 2/(\pi^2 M\epsilon)<\epsilon.
```

Consequently

```math
\phi(t)=\frac1{1-\epsilon}\left(\mathbf1_{[-1-\epsilon,1+\epsilon]}*K\right)(t)
```

majorizes the indicator of $`[-1,1]`$, is even and nonincreasing on the positive half-line, and is bandlimited to $`[-L,L]`$. Its integral is $`b=2(1+\epsilon)/(1-\epsilon)`$, with $`b^3<8+1/320`$. The monotonicity here and below follows by decomposing even nonincreasing functions into positive mixtures of indicators of centered intervals. A convolution of two such indicators is the overlap as a function of the displacement.

## 3. Excluding the central level

Put $`P(r)=\prod_{i=1}^3\phi(Nr_i)`$. In the first case periodize $`P`$ over $`\mathbb Z^3`$ and integrate on $`r=tv`$. Its Fourier support is in the box of sup norm $`LN`$, so only the constant term remains and the integral is $`b^3/N^3`$.

In the second case periodize instead

```math
Q(r)=\big(1-s(a\cdot r)^2\big)P(r).
```

This is nonnegative. On $`r=tv-m`$ the first factor is exactly $`\mathbf1_{a\cdot m\ne0}`$ since $`a\cdot v=0`$. The periodization thus majorizes the event under consideration. Its transform uses only frequencies of sup norm at most $`2LN`$ because multiplication by $`s(a\cdot r)^2`$ averages frequency translates of $`P`$ by $`ua`$ for $`|u|\le1`$ with triangular density. Both periodizations converge uniformly on a fundamental cube by the quadratic decay in each coordinate, and their Fourier coefficients are the corresponding transforms at integral frequencies. Hence they are trigonometric polynomials.

Only frequencies in $`\mathbb Za`$ survive integration on $`tv`$. By the hypothesis on short relations these give exactly the Haar integral of the periodization on

```math
\mathbb T_a=\{r\in\mathbb T^3:a\cdot r=0\bmod1\}.
```

Indeed $`a`$ is primitive, so it extends to the first row of a unimodular integral change of variables. In these variables one integrates on the last two coordinates of the torus, with the first equal to zero. Unfolding the periodization and using the same change of variables gives

```math
\int_{\mathbb T_a}\sum_{m\in\mathbb Z^3}Q(r-m)\,dr
  =\sum_{k\in\mathbb Z\setminus\{0\}} f(k),\qquad
f(y)=\frac1{|a|}\int_{a\cdot r=y} P(r)\,dA(r)
```

where $`|a|`$ is Euclidean length. The omitted term vanishes exactly. The normalization of $`f`$ is the ordinary slice Jacobian for the first coordinate $`a\cdot r`$.

The function $`f`$ is even and nonincreasing on $`[0,\infty)`$. In fact each nonzero $`a_i`$ contributes the convolution factor $`\phi(Ny/a_i)/|a_i|`$, and each zero $`a_i`$ contributes the scalar $`b/N`$. Thus

```math
\sum_{k\ne0}f(k)\le 2\int_0^\infty f(y)\,dy
  =\frac{b^3}{N^3}.
```

This proves both bounds.

The same construction works for any fixed number of speeds when the short relations are all multiples of one primitive relation. The monotone projection onto one coordinate is what permits the omission of the zero slice.
