# The tensor estimate on unequal steps

## 1. Proposition

Use $`N,H,D,V,\delta`$ and the loss convention $`\lesssim`$ from [the inverse theorem](inverse.md#1-the-count). Use three lists of positive integers with $`\lesssim N`$ distinct labels each, of the forms

```math
\begin{gathered}
v_1=z\asymp_* NH,\qquad v_2=b u,\qquad v_3=c v,\qquad
b\asymp_* H,\qquad 1\le c\le H,\quad u,v\asymp_* N,\\
(b,c)\lesssim1,\qquad (z,bc)\lesssim1.
\end{gathered} \tag{1}
```

The pair $`b,c`$ is fixed on the lists. For a fixed $`\epsilon>0`$ suppose

```math
\#\{z\in a[1,N^{1+\epsilon}]\}\le N^{1-\epsilon}
  \qquad (a\in\mathbb N). \tag{2}
```

Give the labels complex weights $`|f_i(v_i)|\lesssim1`$ such that every triple on their support is primitive. Use primes $`\pi\in[D,2D]`$ coprime to $`bc`$ with arbitrary weights $`|a_\pi|\lesssim1`$. For each $`i`$ take a smooth function $`\psi_i`$ supported in $`[-S,S]`$ with $`S\lesssim1`$ and with derivative bounds $`\lesssim1`$ at each fixed order.

**Proposition.** With $`\mathbf y=\mathbf v/(NH)`$, there exists $`\gamma>0`$ such that

```math
\begin{aligned}
  &\frac1{N^2H}\sum_{\mathbf v,\mathbf m:\,\mathbf m\cdot\mathbf v=0,\ m_1m_2m_3\ne0}
    \left(\sum_{\pi\mid m_1}a_\pi\right)
    \prod_i f_i(v_i)\psi_i(m_i/H)\\
  &\quad=\left(\sum_\pi\frac{a_\pi}{\pi}\right)
    \frac1{N^3}\sum_{\mathbf v}\frac{\prod_i f_i(v_i)}{|\mathbf y|}
    \int_{\mathbf y^\perp}\prod_i\psi_i(t_i)\,d\mathcal H^2(\mathbf t)
    +O(D^{-\gamma}).
\end{aligned} \tag{3}
```

The vectors $`\mathbf m`$ are integral and the planes use Euclidean area. The saving is uniform in the sense of subsequence contradiction for fixed $`\epsilon,\delta`$.

As in the [comparable-step proof](../interior-lifts/tensor.md#1-proposition), suppose the discrepancy is $`\gtrsim1`$ along a sequence, and choose $`T=D^{o(1)}`$ tending to infinity so rapidly that all initial $`D^{o(1)}`$ losses, including this reciprocal discrepancy, are $`T^{o(1)}`$. Put $`e(t)=\exp(2\pi i t)`$ and

```math
G_1(\theta)=\frac1N\sum_{z,\pi} f_1(z)a_\pi
\sum_{n\in\mathbb Z\setminus\{0\}}\psi_1(\pi n/H)e(\pi n z\theta).
```

Define $`G_2,G_3`$ similarly using $`v_i,f_i,\psi_i`$ and replacing the prime by the single value $`1`$ of weight one. Thus the first term of (3) equals $`V\int G_1G_2G_3`$. Parseval and the divisor bound on nonzero frequencies give

```math
\int |G_i|^2\le T^{o(1)}/V,\qquad
|G_i|\le H T^{o(1)}
```

since each has at most $`NH T^{o(1)}`$ summands.

## 2. Rational arcs with a random displacement

Put $`g=(b,c)`$, $`B=b/g`$, $`C=c/g`$, $`L=gBC`$. Independently sample $`x`$ uniformly in $`[0,1]`$, $`j`$ uniformly modulo $`L`$, and $`r`$ with a fixed smooth probability density $`\chi`$ supported in $`[-1,1]`$. Take

```math
\theta=\frac{x+r/N+j}{L},\qquad
\beta_2=\frac{x+r/N+j}{C},\quad
\beta_3=\frac{x+r/N+j}{B}.
```

Time is uniform modulo one even given $`r`$. The two lift coordinates $`j_C=j\bmod C`$ and $`j_B=j\bmod B`$ are independent. We will keep $`r`$ with $`j_C`$ and expand the third factor in a Fourier series in $`r`$. The displacement smooths the small modulus $`C`$ at the same time as it will restrict one increment in the fourth trace.

Use $`q_2=C,q_3=B`$. Suppressing the index, at $`q=q_i`$ the scalar factor $`G_i`$ is

```math
F(\beta)=\frac1N\sum_u f_u\sum_{m\ne0}\psi(m/H)e(mu\beta).
```

For reduced fractions $`a/t`$ set

```math
W_t=T\left(\frac{H(t,q)}{t^2}\right)^{1/8},\qquad
  \frac{t^2}{(t,q)}\le H/T^{10},\qquad
\|\beta-a/t\|\le \frac{2W_t}{NH}. \tag{4}
```

These arcs are disjoint by separation, since $`t\le H/T^{10}`$, $`W_t\le T(H/t)^{1/8}`$ and $`H\le N`$. Fix a smooth function $`\eta`$ taking values in $`[0,1]`$, equal to one on $`[-1,1]`$ and zero outside $`[-2,2]`$. On each arc let $`Z`$ be the terms with $`t\mid u`$ including $`m=0`$, multiplied by $`\eta(NH(\beta-a/t)/W_t)`$ in local coordinates. Take $`Z=0`$ elsewhere. Set $`U=F-Z`$.

The following estimates hold for either index. For index three they also hold for the first derivative in $`r`$ of each indicated quantity $`Z,U`$, with the derivative taken at fixed $`x,j`$.

```math
\begin{aligned}
  |Z|&\le T^{o(1)}(H/t)(1+NH\|\beta-a/t\|)^{-5} &&\text{on its arc},\\
  \int |Z|^2\,d\beta+\int |U|^2\,d\beta&\le T^{o(1)}/V,\\
  \sup_x\mathbb E_{j_C,r}|U_2|^2&\le T^{10+o(1)},\\
  \sup_{x,\,|r|\le 2}\mathbb E_{j_B}|U_3|^2&\le T^{10+o(1)}.
\end{aligned} \tag{5}
```

Indeed Poisson summation including zero gives a bound

```math
(H/N) T^{o(1)}(1+H\|u\beta\|)^{-10}
```

for the contribution per label. For the derivative at index three the additional multiplier is $`2\pi i (m/H)(u/N)(H/B)`$, which obeys the same smooth bounds in $`m/H`$. On the central terms $`\|u\beta\|=u\|\beta-a/t\|`$ since $`u\asymp_* N`$ and $`W_t/H`$ is small. A derivative of the cutoff costs $`O(H/(B W_t))`$, hence at most $`T^{o(1)}`$. This proves the pointwise bound by counting multiples. Integrate its square, using at most $`t`$ numerators per denominator and $`\sum_{t\le H}1/t\le T^{o(1)}`$. Parseval as above for $`F`$ and its indicated derivative gives the second assertion.

For the last two bounds the original omission of $`m=0`$ costs $`T^{o(1)}`$ pointwise. Follow the [scalar lattice count](../rectangle-transfer/tensor.md#2-conditioning-and-the-scalar-arcs), grouping $`H\|u\beta\|`$ by dyadic sizes $`R`$ from 1 to $`H`$, with the first group including zero. For each group the pairs $`(u,n)`$ with $`|u\beta-n|\le R/H`$ in the size range have either rank two or lie on a single line. In rank two the count by area is $`O((NR/H)T^{o(1)})`$, which suffices pointwise by the decay above. In the line case all labels are multiples of its primitive denominator $`t`$ and

```math
\|\beta-a/t\|\le R T^{o(1)}/(NH),\qquad
\text{amplitude}\le T^{o(1)} R^{-10}H/t.
```

Only $`H e_0/t^2\le T^{10}+R^8`$, $`e_0=(t,q)`$, can contribute to this residual. Otherwise (4) applies with cutoff identically one in this range. This also handles the derivative of the cutoff.

For fixed $`e_0`$ and $`t\asymp J`$, the projected fractions $`q a/t`$ lie within $`R T^{o(1)}/N`$ of $`x`$ modulo one. Their reduced denominators $`t/e_0`$ give at most $`T^{o(1)}(1+R J^2/(N e_0^2))`$ possibilities. Each has at most $`e_0`$ preimages of the specified denominator. For each original fraction the probability in the lift and displacement at position two is at most

```math
\frac{T^{o(1)}}{C}\min(1,C R/H)\le T^{o(1)} R/H.
```

Indeed $`x+r/N+j_C`$ must lie within $`CR T^{o(1)}/(NH)`$ of $`C a/t`$ modulo $`C`$. This allows at most $`T^{o(1)}`$ lifts and cuts the $`r`$ interval as stated, including possible wraps. At position three the lift alone costs $`T^{o(1)}/B\le T^{o(1)}/H`$ at fixed displacement. Hence the square contribution in either case is at most

```math
T^{o(1)} R^{-19}
  \left(\frac{H e_0}{J^2}+\frac{R H}{N e_0}\right)
  \ll T^{o(1)}R^{-19}(T^{10}+R^8).
```

Summing by the triangle inequality over the dyadic and divisor choices proves (5).

## 3. A fourth trace with one short side

In a term with $`F_i`$ chosen from $`Z_i,U_i`$ for each $`i=2,3`$ and at least one residual, set

```math
A_2(x)^2=\mathbb E_{j_C,r}|F_2|^2.
```

Multiply $`F_3`$ by a smooth cutoff in $`r`$ supported in $`(-2,2)`$, one on $`[-1,1]`$. Expand the result on the circle of length four with coefficients $`b_k(x,j_B)`$. Set

```math
A_3(x)^2=\sum_k (1+k^2)\mathbb E_{j_B}|b_k|^2.
```

By Cauchy, $`\sum_k\|b_k(x,\cdot)\|_2\ll A_3(x)`$, giving the same bound for $`\|F_3(x,\cdot,r)\|_2`$ uniformly on the displacement support. By Parseval in $`r`$ and (5), using uniformity of $`\beta_3`$ after integrating in $`x,j_B`$ at each fixed $`r`$,

```math
\begin{gathered}
\int A_2^2+\int A_3^2\le T^{o(1)}/V,\qquad
\int A_2 A_3\le T^{o(1)}/V,\\
\int |F_2 F_3|^2\,d\theta\ll \int A_2^2 A_3^2
  \le T^{10+o(1)}/V.             \end{gathered}\tag{6}
```

In the last estimate use the uniform bound for the residual factor and the integrated bound for the other factor. The first inequality on that line follows by conditioning first on $`x,r`$.

As in the [comparable-step calculation](../interior-lifts/tensor.md#3-residuals), discard $`n`$ in $`G_1`$ with $`(n,bc)>T^{100}`$. There are at most $`H T^{-100+o(1)}/D`$ of them per prime by the divisor bound, so the discarded sum has integrated square at most $`T^{-100+o(1)}/V`$. Cauchy with (6) makes this negligible even with the outside factor $`V`$.

Separate the sign $`\sigma`$ of $`n`$ and $`g_1=(z,g)`$. Given $`j_B,j_C`$ average over the $`g`$ remaining lifts of $`j`$. Only $`g\mid\pi n z`$ remains, giving a kernel

```math
\mathcal K_x(j_B;j_C,r)
  =\frac1N\sum_{w\in W}\alpha_w
e\!\left(\frac{\sigma w(x+r/N+j)}{BC}\right),
  \qquad w=\pi\frac{|n|}{g/g_1}\frac z{g_1},
```

with $`|\alpha_w|\le T^{o(1)}`$ by the divisor bound. Use the operator norm between the probability spaces of $`(j_C,r)`$ and $`j_B`$. For each Fourier mode of the third factor incorporate $`e(kr/4)`$ into the test on the $`(j_C,r)`$ side. Summing the resulting bounds gives

```math
\big|\mathbb E_{j_B,j_C,r}\mathcal K_x F_2 F_3\big|
  \ll \|\mathcal K_x\|_{\mathrm{op}} A_2 A_3.
```

The fourth power of the operator norm is at most $`\operatorname{tr}((\mathcal K_x\mathcal K_x^*)^2)`$. Integrate in $`x`$ after expanding this trace. The result is bounded by

```math
\frac{T^{o(1)}}{N^4}
\sum_{\substack{w,l,m\in\mathbb Z\\w,w+B l,w+C m,w+B l+C m\in W}}
  \left|\widehat\chi\left(\frac{m}{NB}\right)\right|^2.
\tag{7}
```

Here $`\widehat\chi(s)=\int\chi(r)e(-sr)\,dr`$. To see the argument of this transform, put the four frequencies in a two-by-two array, with rows indexed by $`j_B`$ and columns by $`(j_C,r)`$. Summation over each row coordinate forces the difference within that row to be divisible by $`B`$, and likewise within each column by $`C`$. Thus the alternating sum is divisible by $`BC`$. Integration over $`x`$ forces this sum to be zero. The two column differences now equal $`C m`$ in parallel orientation, so the two independent displacements in the trace supply the displayed squared transform.

We apply [the short-increment theorem](inverse.md#1-the-count) with steps $`B,C`$. Its hypotheses hold for these frequencies and labels $`z/g_1`$. In particular the reduced first list still satisfies (2), and $`(w,BC)\lesssim1`$ by the multiplier cut. For some $`\gamma_0>0`$, the unweighted count in (7) with $`|m|\le D^{\gamma_0}NH`$ is at most $`D^{-\gamma_0}N^3H`$ eventually. Otherwise choose a subsequence with exponents tending to zero and apply that theorem, contradicting (2).

For $`M\ge1`$, the count with $`|m|\le M NH`$ is at most $`T^{o(1)} M N^3 H`$. Indeed there are at most $`NH T^{o(1)}`$ choices of $`w`$, at most $`N T^{o(1)}`$ choices of its neighbor in the same residue modulo $`B`$, and at most $`MN T^{o(1)}`$ for the other neighbor. For the last bound, given its label the multiplier lies in an interval of length $`O(M C T^{o(1)})`$ and is specified modulo $`C`$ up to a divisor $`T^{o(1)}`$. Since $`B=H T^{o(1)}`$, rapid decay and a dyadic sum on the tail now give

```math
\int\|\mathcal K_x\|_{\mathrm{op}}^4\,dx
  \le V^{-1} D^{-\gamma_0+o(1)}.
```

Hölder with (6) gives $`\|A_2 A_3\|_{4/3}\le T^{5/2+o(1)}V^{-3/4}`$. Thus even after multiplying by $`V`$ and summing the $`T^{o(1)}`$ choices, these terms are negligible. Undo the displacement and retain only the integral $`V\int G_1 Z_2 Z_3\,d\theta`$ with the original $`G_1`$.

## 4. The central terms

We specify the changes to the [central calculation](../interior-lifts/tensor.md#4-the-central-terms). This time use $`x=L\theta\bmod 1`$ with no displacement. Each arc projects to within

```math
\Delta_i=2q_i W_{t_i}/(NH)
```

of a reduced fraction of denominator $`s_i=t_i/(t_i,q_i)`$. Distinct preimages of the two central fractions at a common time give distinct projected fractions. Otherwise those preimages, both within $`o(1/L)`$ of the time, would differ by a multiple of $`1/L`$. For fixed projected fraction and $`t_i`$, at most $`(t_i,q_i)`$ original fractions occur. Thus the conditional first absolute moment for this arc family is at most $`T^{o(1)}H/(q_i s_i)`$ by (5).

For each denominator pair the number of distinct projected fraction pairs close enough is $`O(s_2s_3(\Delta_2+\Delta_3))`$, by counting nonzero cross differences. Each intersection has length at most $`2\min_i\Delta_i`$. Using conditional independence of the lifts and the preceding moment bounds, the integral of $`|Z_2 Z_3|`$ over these terms is at most $`T^{o(1)}W_{t_2}W_{t_3}/N^2`$. For either $`q_i`$, (4) gives

```math
\sum_t W_t\le T\sum_{e_0\mid q_i}
(H/e_0)^{1/8}\sum_{s\le\sqrt{H/e_0}/T^5}s^{-1/4}
  \le T^{-11/4+o(1)}\sqrt H.
```

Therefore $`|G_1|\le H T^{o(1)}`$ makes the total contribution with the outside factor $`V`$ at most $`V^{-1}T^{-11/2+o(1)}`$.

On matching preimages put $`M=(v_2,v_3)`$, $`M_\pi=(\pi z,M)`$. A common reduced fraction $`a/q`$ has $`q\mid M`$ since both labels have resonant inner indices. Conversely for $`q\mid M`$ require (4) for $`t_2=q/(q,b)`$ and $`t_3=q/(q,c)`$. Put

```math
s=NH^2(\theta-a/q),\qquad
J_i(s)=\int\psi_i(t)e(s y_i t)\,dt.
```

The two cutoffs have product one for $`|s|\le T^{1/2}`$, and their common support is contained in $`|s|\le 2H W_{t_2}/b\le H^{1/4}`$. Here $`V\,d\theta=ds/H^3`$. Divide each multiplier sum by $`H`$, retaining the global normalization $`N^{-3}`$. At the last two positions the normalized sums before the cutoffs are $`J_i(s)+O(N^{-10})`$ by Poisson summation, using $`H\ge N^\delta`$ and arbitrarily high fixed derivative bounds. We use rapid decay at the **second** position alone. For each fixed $`k`$,

```math
|J_2(s)|\le T^{o(1)}(1+|s|)^{-k},\qquad
|J_1(s)|+|J_3(s)|\le T^{o(1)}.
```

Indeed $`y_2`$ is bounded below by $`T^{-o(1)}`$, even for $`c=1`$.

At a fixed denominator the first normalized sum over all reduced numerators is bounded in absolute value by

```math
\frac{T^{o(1)}}H
\sum_{1\le |n|\le SH/\pi}(q,\pi zn)
  \le T^{o(1)} M_\pi/\pi
```

by the Ramanujan sum bound and the divisor bound. This also bounds the integral with the other two factors after summing $`q\mid M`$. The continuum term has the same bound because its normalized plane integral is $`\int\prod_i J_i(s)\,ds`$ and its prime coefficient is $`a_\pi/\pi`$.

By primitivity $`M_\pi=1`$ except if $`\pi`$ divides both $`v_2,v_3`$, in which case $`M_\pi=\pi`$. This exception costs $`D^{-1+o(1)}`$ in total since each of these two positions then has at most $`N T^{o(1)}/\pi`$ labels for that prime. On the rest, $`M>D^{1/4}`$ also costs a negative power of $`D`$. If $`M/(M,c)>D^{1/8}`$ then given $`v_2`$, $`v`$ must be divisible by one of at most $`T^{o(1)}`$ divisors of $`v_2`$ exceeding that threshold. Otherwise $`(M,c)>D^{1/8}`$ and a divisor of $`c`$ of this size divides $`bu`$, restricting $`u`$ since $`(b,c)\le T^{o(1)}`$.

For the remaining terms all $`q\mid M`$ are eligible, and the tail $`|s|>T^{1/2}`$ costs $`O(T^{-3+o(1)}/\pi)`$ per prime and triple before the global normalization. Summing the first normalized multiplier over all the reduced fractions gives

```math
\frac M H\sum_{n'\ne0}\psi_1(\pi M n'/H)
e(s y_1\pi M n'/H)
  =\frac{J_1(s)}{\pi}+O(H^{-1+o(1)}).
```

The complete numerator sum is $`M\mathbf1_{M\mid n}`$ as $`M_\pi=1`$. The equality then follows by Poisson summation at length $`H/(\pi M)`$, including the cost of omitting zero. Restore the continuum tails and sum the errors over primes. We obtain (3) to within an error smaller than the assumed discrepancy, proving the proposition.
