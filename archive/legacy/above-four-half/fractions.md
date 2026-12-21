# Counting hits near reduced fractions

[Main results and proof index](README.md)

Use the [selection counts and constants](README.md#1-selection-counts). Fix $`1\le b<2L`$, and consider integer denominators $`j`$ in the bin

```math
s<\sigma=j/N<t,\qquad s=b/L,\qquad t=(b+1)/L.
```

Write $`c=\gcd(j,6)`$, $`\phi_j=\varphi(j)/j`$ and $`W_j=N^{-1}\#\{w\in A_N:\gcd(w,j)=1\}`$. We allow $`c=1,2,3,6`$ and put $`\gamma_1=1`$.

## 1. Multiples and numerators

For $`1\le k\le4`$ let

```math
M(b,k,c)=\sum_{m=1}^k\sum_{d\mid72}
\Pr(\gcd(mr,72)=d\,|\,\gcd(r,6)=c)\,Y_{b,m,d},
```

using uniform $`r`$ modulo 72. This is an upper bound for the upper limiting fraction of the $`j`$ in this bin and gcd class with $`mj\in A_N`$ for some $`1\le m\le k`$. In fact for each $`m\le4`$, the requirements $`m\mid w`$, $`\gcd(w/m,6)=c`$ are determined by $`\gcd(w,72)`$. This follows from $`6m\mid72`$ and the prime powers involved. Thus the $`m`$th summand is the limiting fraction with $`mj\in A_N`$, by counting these residues over the full dilated bin, truncating the numerator at $`CN`$. Apply the union bound.

For an index with none of those multiples, test times

```math
\theta=\frac{l+a/N}{j},\qquad l\bmod j\text{ a unit},\qquad 0<a<2/C.
```

A hit by $`w\in A_N`$ requires

```math
|aw/N-q|\le \sigma,\qquad q\equiv-wl\bmod j. \tag{1}
```

Zero is excluded whenever $`a>1/(k+1)`$, since it would give $`w=mj`$ and $`ma\le1`$. It is also excluded if $`(k+1)s\ge C`$. For each fixed $`q`$ prime to $`j`$, an admissible $`w`$ must be coprime to $`j`$ and determines $`l`$ uniquely.

In our tests, when a stated count has a fixed positive margin, the number of possible numerators under (1) will be at most $`N\sigma\phi_j-\xi N`$ for some fixed $`\xi>0`$ throughout a fixed open interval of $`a`$. Then all but $`o(N)`$ of the indices passing this test have one of the specified multiples. Indeed distinct reduced fractions have separation at least $`1/(jj')`$ on the circle. The intervals move only to the right and each displacement is less than $`2/(CNj)<1/(jj')`$ since $`j'<2N`$ and $`C>4`$. Integrating the missed numerators with $`d\theta=da/(Nj)`$ gives missed measure at least a fixed positive multiple of $`1/N`$ per such index without a multiple. We may first restrict $`\sigma<t-\eta`$ with fixed arbitrarily small $`\eta>0`$ and then send $`\eta`$ down to zero, losing a vanishing fraction.

## 2. Two basic tests

When $`b\ge L`$ put

```math
n=\left\lfloor\frac{B-1}b\right\rfloor,\qquad
z=z_0=\max\left(\frac s2,\ t-\frac{C(t-1)}{2-t}\right),
```

omitting the second entry for $`t=2`$. When $`b<L`$ put

```math
n=\left\lfloor\frac{B-1}{2L-b-1}\right\rfloor,\qquad
z=s,\qquad y=\min\left(\frac1{10},\frac{C(1-t)}{4(2-t)}\right),\qquad
z_0=s+\frac y2.
```

In both cases $`1\le n\le4`$. The following inequalities force a multiple with $`k=n`$ as in §1, whenever they hold with a fixed positive margin.

```math
\begin{array}{lll}
  W_j<z\phi_j &&\text{for every } c,\\
  W_j<z_0\phi_j &&\text{for }c=1.
\end{array} \tag{2}
```

For $`b\ge L`$ use $`(n+1)s\ge C`$ and $`a`$ just below $`(2-t)/C`$, leaving only $`q=\pm1`$. For $`t=2`$ first restrict $`\sigma<2-\eta`$ and take $`0<a<\eta/C`$. The two signs together cost at most $`2NW_j`$ numerators. Also $`q=-1`$ requires $`w/N\le(\sigma-1)/a`$, so by inclusion-exclusion in the full grid costs at most

```math
N\frac{\sigma-1}{a}\phi_j+O(\sqrt N).
```

The error is uniform since $`j\le2N`$ has $`O(\sqrt N)`$ divisors. For $`t<2`$ we can take $`\sigma-(\sigma-1)/a`$ at least $`t-C(t-1)/(2-t)`$ less any prescribed positive error, since the expression decreases in $`\sigma`$. Combining the two estimates gives (2) as in [the height-four argument](../wider-grid/horizontal.md#1-when-a-multiple-is-forced).

For $`b<L`$, restrict $`\sigma<t-\eta`$. Since $`(n+1)(2-t)\ge C`$, choose a fixed interval just above $`1/(n+1)`$ and below $`(2-t+\eta)/C`$. Only $`q=1`$ remains, costing at most $`NW_j`$ numerators. Also

```math
w/N\ge(1-\sigma)/a>C(1-\sigma)/(2-\sigma)
  \ge C(1-t)/(2-t)\ge4y.
```

For $`c=1`$ and $`y>0`$ this saves at least $`Ny\phi_j/2-o(N)`$ by [the estimate for small coprime labels](sampling.md#1-two-counts-of-multiples), equation (4). This proves both claims.

## 3. Three further tests

Use only $`c=1`$ in this section. Each test uses one of the masses $`P_i`$ from the main theorem. The following conditions force a multiple with $`1\le m\le k`$ as in §1, again with a fixed positive margin in the strict inequality.

* **Upper.** Take $`L\le b`$, $`t<2`$, $`k=n`$ and $`x_i\ge C(t-1)/(2-t)`$. The test is

```math
W_j+P_i<s\phi_j.
```

Indeed restrict $`\sigma<t-\eta`$ and take $`a`$ just below $`(2-t)/C`$. Only $`q=1,-1`$ remain. The negative sign uses $`w/N\le(\sigma-1)/a\le x_i`$ and thus costs at most $`NP_i+o(N)`$.

* **Lower.** Take $`b<L`$, $`n\le k\le4`$ and $`x_i\le(k+1)(1-t)`$. The test is

```math
R-P_i<s\phi_j.
```

Restrict $`\sigma<t-\eta`$ and take $`a`$ just above $`1/(k+1)`$, with $`Ca<2-t+\eta`$. Only $`q=1`$ remains. For a sufficiently small choice of the interval we have $`w/N\ge(1-\sigma)/a>x_i`$, so this sign costs at most $`N(R-P_i)+o(N)`$.

* **Third residue.** Take $`2\le k\le4`$, $`C\le(k+1)(3-t)`$ and $`x_i\le(k+1)(2-t)`$. The test is

```math
W_j+R-P_i<\big(s-(k+1)(t-1)_+\big)\phi_j.
```

Restrict $`\sigma<t-\eta`$. Take $`a`$ just above $`1/(k+1)`$ and small enough that $`Ca<3-t+\eta`$ and $`(2-\sigma)/a>x_i`$. Here $`1/(k+1)<2/C`$. Only $`q=1,2,-1`$ can occur. For $`q=1`$ use the bound $`NW_j`$. For $`q=2`$ the speed must have $`w/N\ge(2-\sigma)/a>x_i`$. Each such label determines at most one numerator since $`j`$ is odd. Thus the second positive residue costs at most $`N(R-P_i)+o(N)`$. For $`q=-1`$ the preceding full-grid bound gives at most $`N(k+1)(t-1)_+\phi_j+O(\sqrt N)`$.

## 4. The fraction of denominators passing a test

For a fixed prime cutoff $`P\ge293`$ put

```math
H=\prod_{\substack{5\le p\le P\\p\mid j}}(1-1/p),\qquad
V=\prod_{\substack{p>P\\p\mid j}}(1-1/p),\qquad
\phi_j=\gamma_c H V,\qquad
e=1_{\{5\mid j\}}+1_{\{7\mid j\}}.
```

Write $`D(r_0,r_2)`$ for the following computable lower bound for the fraction where $`H`$ exceeds the threshold $`r_0`$ if $`e<2`$, and $`r_2`$ otherwise, with $`V`$ arbitrarily close to one in the limit. Set $`D(r)=D(r,r)`$. All arguments are nonnegative.

Use the [prime calculation for height four](../wider-grid/horizontal.md#2-which-denominators-pass). The same calculation works conditional on any specified $`c`$, since it involves only primes at least five. For completeness, at fixed $`P`$ divisibility by these primes up to $`P`$ converges to independent events of probabilities $`1/p`$ by complete residue classes. The fraction failing $`V>1-\tau`$ has upper limit at most $`\tau^{-1}\sum_{p>P}p^{-2}`$ for fixed $`\tau>0`$. Indeed $`1-V\le\sum_{p>P,p\mid j}1/p`$, and the errors from the counts of multiples are $`O_L(\log N/N)`$ in the mean.

In the independent law take $`B_0=10000`$, start with $`I=B_0`$, and for each included prime from five through 293 in order replace $`I`$ by $`\lfloor I(p-1)/p\rfloor`$. Then $`H\ge(I/B_0)V'`$ with $`V'`$ the independent product for included primes above 293 up to $`P`$. Its mean loss is at most $`\sum_{p>293}p^{-2}<1/1900`$. This last comparison is checked by rounding up to $`10^{-12}`$ through 100000 and using $`1/100000`$ beyond. For threshold $`r`$ put

```math
G(I,r)=
\begin{cases}
  \left(1-\dfrac{I}{1900(I-B_0r)}\right)_+ & I>B_0r,\\
  0 & I\le B_0r.
\end{cases}
```

Define $`D(r_0,r_2)`$ to be the expectation of $`G(I,r)`$ using the threshold corresponding to $`e`$. Markov's inequality on $`1-V'`$ gives this lower bound. More precisely we can first require $`H>r+\epsilon`$ using $`G(I,r+\epsilon)`$ and $`V>1-\tau`$ as above. For any fixed $`\epsilon>0`$ take $`\tau`$ sufficiently small to give a fixed positive margin in the test, send $`P`$ to infinity after the limit in $`N`$, and then decrease $`\epsilon`$ to zero. The expectation is finite and continuous in the thresholds.

For $`c=1`$, a test $`W_j+E<Z\phi_j`$, with $`E\ge0`$, gives the lower bound

```math
S(Z,E)=
\begin{cases}
  D\left(\dfrac{R-\delta+E}{Z-\delta},
  \dfrac{R-\delta+E}{Z-7\delta/6}\right) & Z>R+E,\\
  0 & Z\le R+E
\end{cases}
```

for the corresponding $`M(b,k,1)`$. This follows from [the sieved estimate](sampling.md#1-two-counts-of-multiples), equation (3), with $`\delta=369/1000`$. Indeed at threshold plus $`\epsilon`$ the resulting margin is at least $`(Z-7\delta/6)\epsilon-Z\tau-o(1)`$ and $`Z-7\delta/6>0`$ in the first case. For $`c=2,3,6`$ we instead have $`W_j\le\gamma_c U_c+o(1)`$ by definition, giving $`D(U_c/z)`$ for the first test of (2).
