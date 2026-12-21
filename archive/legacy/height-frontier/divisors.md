# Counting the possible displacements

[Main results and proof index](README.md)

We give a divisor estimate with explicit constants. Natural logarithms are used unless a base is specified. Write

```math
p_0=0.887,\quad H_0=0.113,\quad \lambda=0.774,\quad R_0=0.775,
  \qquad
\theta=1-\frac{1+\log\log 2}{\log 2}=0.0860713\ldots.
```

**Divisor lemma.** Fix $`0<\epsilon\le2^{-13}`$, set $`w=1.07\epsilon`$ and let $`I`$ be an interval of length $`w`$. Count the positive integers $`n\le X`$ with a factorization

```math
n=f d,\qquad \log_N f\in I,\qquad
p\mid f,\quad p\ge N^{p_0}\ \text{prime},\qquad
f/p\le N^{H_0},\qquad N^\lambda\le d\le N^{R_0}.
```

For $`1\le X\le N^2`$ their proportion, with denominator $`X`$, is at most $`T(\epsilon)+o(1)`$ uniformly in $`I,X`$ as $`N\to\infty`$. One can take

```math
\boxed{\displaystyle T(\epsilon)\le
  28\,\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}},
  \qquad 32T(2^{-80})<0.00927.} \tag{1}
```

Here $`T`$ can be taken to be the infimum in §3. The error is for each fixed $`\epsilon`$.

The logarithmic order in (1) is familiar from [Ford, *The distribution of integers with a divisor in a given interval*, Theorem 1](https://annals.math.princeton.edu/wp-content/uploads/annals-v168-n2-p01.pdf#page=5). For example, in the application $`X`$ has exponent near $`1.774`$ and the divisor interval is near exponent one. Taking $`X`$ divided by the endpoints gives an interval below $`\sqrt X`$ to which the short-interval estimate applies. Our argument keeps the large prime condition to obtain numerical bounds, and works for every prefix $`X`$ needed for partial summation.

## 1. A harmonic sum over the large factors

We first record

```math
\sum_{\substack{m\le N^{R_0}\\q\mid m\ \Rightarrow\ q>N^{H_0}}}\frac1m
  \le 4.5+o(1), \tag{2}
```

where $`q`$ denotes a prime. To see this, scale the prime exponents by $`H_0`$. For fixed $`t`$ the limiting harmonic sum up to $`N^{tH_0}`$ is

```math
1+\sum_{j\ge1}\frac1{j!}
\int_{\substack{v_i\ge1\\\sum v_i\le t}}\prod_{i=1}^j\frac{dv_i}{v_i}.
```

Only boundedly many terms occur. Repeated primes cost $`o(1)`$ and the formula follows by the prime reciprocal sum on intervals and Riemann approximation. Write this as $`1+\int_1^t u(v)\,dv`$ for $`t\ge1`$. Multiplying the density by $`v=\sum_i v_i`$ and singling out one variable gives

```math
v u(v)=1+\int_1^{v-1}u(s)\,ds
```

with the integral zero below $`v=2`$. Thus $`u(v)=1/v`$ on $`[1,2]`$ and $`u(v)=(1+\log(v-1))/v`$ on $`[2,3]`$. The latter is at most $`0.57`$, since $`\log s\le0.57s-1-\log(0.57)`$ and $`-\log(0.57)<0.57`$. Starting at $`v=3`$, the bound $`u\le0.57`$ propagates by integration over successive unit intervals. Consequently the sum in (2) is at most

```math
1+\log 2+0.57(R_0/H_0-2)+o(1)<4.5
```

eventually.

## 2. Removing two primes and grouping the rest

Choose a fixed integer $`K\ge1`$, set $`r=H_0\,2^{-K}`$ and $`Y=N^r`$. Write $`S(n)`$ for the full part of $`n`$ supported on primes up to $`Y`$. Delete integers divisible by $`q^2`$ for some prime $`q>Y`$ at cost $`o(X)`$ by the convergent sum of inverse squares. Choose one witness $`f,d,p`$ per remaining integer. From

```math
\lambda\log N\le\log d\le \log S(n)+\sum_{\substack{q\mid d\\q>Y}}\log q
```

the smooth term costs at most $`r/\lambda+o(1)`$ in proportion. Indeed

```math
\sum_{n\le X}\log S(n)\le X\sum_{q\le Y}\frac{\log q}{q-1}
  =(1+o(1))X\log Y.
```

For a term with $`q>Y`$, write $`n=pqm`$. The two primes are distinct. The part of $`m`$ on primes above $`N^{H_0}`$ divides $`d`$, so (2) applies to that part. Write $`f=p e s`$ with $`s\mid S(m)`$ and $`e`$ a product of a subset of the primes of $`m`$ in $`(Y,N^{H_0}]`$. Then $`\log_N p`$ lies in the union $`\mathcal I(m)`$ over all such subsets of

```math
\big(I-\log_N e+[-\log_N S(m),0]\big)\cap[p_0,2].
```

Summing first over $`Y<q\le X/(pm)`$ and using the prime number theorem for $`\sum_q\log q`$, the further proportion is bounded by

```math
\frac{1+o(1)}{\lambda\log N}
\sum_m\frac1m\sum_{\log_N p\in\mathcal I(m)}\frac1p. \tag{3}
```

Here $`m\le N^2`$ has no repeated prime above $`Y`$, and its part above $`N^{H_0}`$ is at most $`N^{R_0}`$. The estimate for the $`q`$ sum is uniform since a nonempty sum requires $`X/(pm)>Y`$.

For $`i=1,\ldots,K`$ count the primes of $`m`$ in the exponent interval $`(r2^{i-1},r2^i]`$ by $`a_i`$, and let $`M_i`$ be their total exponent. Put

```math
P_j=\sum_{i\le j}a_i,\qquad V_j=j-P_j,\qquad
  -D=\min_{0\le j\le K} V_j,\qquad J=\min\{j: V_j=-D\}.
```

For each fixed subset of the primes in bins later than $`J`$, all choices of earlier primes give intervals inside a single interval of length at most $`w+\log_N S(m)+\sum_{i\le J}M_i`$. Thus

```math
\sum_{\log_N p\in\mathcal I(m)}\frac1p
  \le\frac{2^{P_K}r2^{-D}}{p_0}
  \left(2^{-J}\left(\frac{w}{r}+\frac{\log S(m)}{\log Y}\right)
  +\sum_{i\le J}\frac{M_i}{r2^J}\right)+o(1). \tag{4}
```

Indeed there are at most $`2^{P_K-P_J}`$ intervals, and the prime reciprocal sum on an exponent interval is bounded by its length divided by $`p_0`$, up to $`o(1)`$. The error is uniform since $`P_K\le2/r`$ and $`K`$ is fixed. Its contribution to (3) is $`o(1)`$.

Use (4) in (3), then relax the size bound $`m\le N^2`$ on the nonnegative main terms while keeping $`P_K\le2/r`$ and (2). The sums over $`S`$ supported on primes up to $`Y`$ satisfy

```math
\sum_S\frac1S\sim e^{\gamma_E}\log Y,\qquad
\sum_S\frac{\log S}{S\log Y}\sim e^{\gamma_E}\log Y,
```

by Mertens' product and the preceding smooth logarithm sum over primes. Here $`\gamma_E`$ is Euler's constant. Let

```math
a=\log 2,\qquad \rho=2a,\qquad b=1/\rho.
```

For each fixed vector of counts, the harmonic factor from the bins tends to $`\prod_i a^{a_i}/a_i!`$. In a term containing $`M_i`$, its limiting harmonic mean for that vector is $`a_i r2^{i-1}/a`$, since integration against $`dv/v`$ in bin $`i`$ gives mass $`a`$ and first moment $`r2^{i-1}`$. These assertions follow by the same finite product calculation as in (2).

Extend the limiting sum over counts to all nonnegative vectors. Under independent Poisson counts $`a_i`$ of mean one, define

```math
Z=2^{-D}\rho^{-V_K}=a^D b^{V_K+D}.
```

The factor $`2^{P_K-D}\prod_i a^{a_i}/a_i!`$ is $`(e\rho)^K Z`$ times the Poisson probability. Since $`r^2=H_0^2/4^K`$, (3) is at most

```math
\frac{4.5 e^{\gamma_E}H_0^2}{\lambda p_0}
  \left(\frac{e\rho}4\right)^K
\mathbb E\left[ Z\left( (1+w/r)2^{-J}
  +b\sum_{i=1}^J 2^{i-J}a_i\right)\right]+o(1). \tag{5}
```

## 3. A walk estimate and finite formulas

For the walk $`V_j`$ above put

```math
\begin{aligned}
  A_j&=\mathbb E[a^{-V_j}\mathbf1_{\max_{0\le i\le j}V_i\le0}],&
  B_j&=\mathbb E[b^{V_j}\mathbf1_{\min_{0\le i\le j}V_i\ge0}],\\
  C_K&=\sum_{j=0}^K A_j B_{K-j},&
  U_K&=\sum_{j=0}^K 2^{-j} A_j B_{K-j}.
\end{aligned}
```

Reversing the first $`j`$ increments gives

```math
\mathbb E[Z\mathbf1_{V_j=-D}]=A_j B_{K-j}.
```

Consequently $`E_K=\mathbb E[Z2^{-J}]\le U_K`$.

For $`i\le j`$, use the Poisson identity $`\mathbb E[a_i F(\mathbf a)]=\mathbb E[F(\mathbf a+\mathbf e_i)]`$. Inserting one count lowers the walk by one from time $`i`$ onwards. If the new first minimum is at $`j`$, the original walk had a minimum at $`j`$ as well. Indeed the times before $`i`$ had integer values strictly above the new minimum. The new $`D`$ is larger by one and the final value smaller by one, so $`Z`$ is multiplied by $`\rho/2`$. Since $`b\rho=1`$, the contribution of the last sum in (5), inside the expectation, is at most

```math
\sum_{j=0}^K A_j B_{K-j}\sum_{i=1}^j 2^{i-j-1}= C_K-U_K.
```

The entire expectation is thus at most $`C_K+(w/r)E_K`$. We may take $`T(\epsilon)`$ to be the infimum over $`K\ge1`$ of

```math
\boxed{\displaystyle
  \frac{r}{\lambda}+
  \frac{4.5\cdot 1.782\,H_0^2}{\lambda p_0}
  \left(\frac{e\rho}4\right)^K
  \left(C_K+\frac{w}{r}E_K\right).} \tag{6}
```

Here $`e^{\gamma_E}<1.782`$, for example from $`\gamma_E\le\sum_{i=1}^{1000}1/i-\log 1000`$. Taking an infimum is legitimate for the limit superior since the argument works for every fixed $`K`$.

We derive the finite formulas

```math
\begin{aligned}
  A_0=B_0&=1,\qquad \kappa=\frac2{ea},\\
  A_n&=\kappa A_{n-1}-\frac{e^{-n} n^{n-1}}{a n!},\\
  B_n&=\frac{e^{-n}}{n+1}\sum_{h=0}^n
    \frac{(h+1)b^h (n+1)^{n-h}}{(n-h)!},\qquad n\ge1.
\end{aligned}\tag{7}
```

For $`h>0`$ let $`T_h`$ be the first time the walk reaches $`h`$, and $`W(z)=\mathbb E z^{T_1}`$ on $`0<z<1`$, with zero contribution for infinite times. Steps are at most one, so the generating function of $`T_h`$ is $`W^h`$. Conditioning on the first Poisson count gives $`W=z\exp(W-1)`$. Also

```math
\Pr(T_h=m)=\frac{h}{m}\Pr(V_m=h).
```

To verify this, reverse the increments. The first-passage condition becomes strictly positive partial sums. For a sequence of $`m`$ integer steps at most one and positive sum $`h`$, exactly $`h`$ cyclic shifts, with starting indices counted, satisfy this condition. Extend the steps periodically in both directions. Each integer height has a last visit, and the good starting indices are exactly these last visits, since a later fall below that height would force a return. Translation by $`m`$ indices adds $`h`$ to the height, proving the count. The probability identity follows by cyclic invariance.

Write $`A(z),B(z),C(z)`$ for the ordinary generating functions. Splitting the unrestricted walk at its first visit to $`1`$ and using $`\mathbb E a^{-V_1}=\kappa`$ gives

```math
A(z)=\frac{1-W(z)/a}{1-\kappa z}.
```

For $`B_n`$ ending at height $`h\ge0`$, prepend a step $`+1`$ (probability $`e^{-1}`$) and reverse. This gives first passage to $`h+1`$ at time $`n+1`$. Hence

```math
B(z)=\frac{e W(z)}{z(1-bW(z))}.
```

The first-passage probabilities give (7). Substitution in (6) with $`U_K`$ in place of $`E_K`$ gives $`32T(2^{-74})<0.01450`$ at $`K=71`$ and $`32T(2^{-80})<0.00927`$ at $`K=77`$. The [rational check](check_poisson.py) verifies these inequalities with outward bounds.

## 4. Uniform estimate

For $`K\ge10`$ we claim

```math
C_K\le\frac{192}{(K+2)^{3/2}},\qquad
E_K\le\frac{32}{(K+2)^{3/2}}. \tag{8}
```

The largest mass of a Poisson variable of integer mean $`m\ge1`$ is attained at $`m-1`$ and $`m`$ and is at most $`1/\sqrt{2\pi m}`$ by Stirling's inequality. Thus

```math
B_n\le\frac{e}{\sqrt{2\pi}(1-b)^2(n+1)^{3/2}}
  \le\frac{14}{(n+1)^{3/2}}.
```

Write $`D(z)=(1-W(z)/a)B(z)=(1-\kappa z)C(z)`$. In the expansion of $`D(z)`$ in powers of $`W`$ after removing $`e/z`$, the coefficient of $`W`$ is one and those of $`W^{h+1}`$ for $`h\ge1`$ are $`-b^h`$ because $`ab=1/2`$. The positive term at degree $`n`$ in $`z`$ uses the modal Poisson mass at $`n`$ for mean $`n+1`$, which dominates all the other masses. Therefore

```math
-D_n\le \frac{e((1-b)^{-2}-2)}{\sqrt{2\pi}(n+1)^{3/2}}.
```

Since $`W(1/\kappa)=a`$ by its defining equation and monotonicity of $`v e^{-v}`$ on $`[0,1]`$, we have $`D(1/\kappa)=0`$. Consequently

```math
C_n=-\sum_{j\ge1}\kappa^{-j}D_{n+j}
  \le \frac{e((1-b)^{-2}-2)}{\sqrt{2\pi}(\kappa-1)(n+2)^{3/2}}
  <\frac{192}{(n+2)^{3/2}}.
```

In the expression for $`E_K`$, reversing up to the **first** minimum requires strictly negative partial sums in the reversed prefix. For $`j\ge1`$ the weighted probability for that prefix is at most $`1-2/e`$ by its first step and $`a<1`$. For $`j=0`$ it is one. Put $`z=(K+2)^{3/(2(K+1))}\le1.404`$ for $`K\ge10`$. By convexity of the negative logarithm on the segment from $`K+2`$ to one,

```math
((K+2)/(K-j+1))^{3/2}\le z^{j+1}.
```

The bound for $`B_{K-j}`$ and a geometric sum now give

```math
(K+2)^{3/2} E_K\le14z\big(1+(1-2/e)z/(2-z)\big)<32.
```

Finally choose $`x=\log_2(1/\epsilon)\ge13`$ and $`K=\lceil\log_2(H_0/\epsilon)\rceil\ge10`$. Then $`v=r/\epsilon\in[1/2,1]`$, $`K=x+\log_2(H_0/v)`$ and $`e\rho/4=2^{-\theta}`$. Multiply (6) by $`(\log(1/\epsilon))^{3/2}\epsilon^{-\theta}`$. The smooth term is at most $`2^{-13(1-\theta)}(13a)^{3/2}/\lambda<0.01`$, using monotonicity for $`x\ge13`$. The rest is at most

```math
\frac{4.5\cdot1.782\,H_0^{2-\theta}a^{3/2}}{\lambda p_0}
  \left(192+\frac{32\cdot1.07}{v}\right)
  \left(\frac{13}{15+\log_2(H_0/v)}\right)^{3/2}.
```

Here we used $`v^\theta\le1`$ and $`x/(K+2)`$ decreasing in $`x`$ for fixed $`v`$. The expression is log-convex in $`\log v`$, so it suffices to test $`v=1/2,1`$. Using $`\theta<0.087`$, $`H_0^{2-\theta}<0.0156`$, $`a^{3/2}<0.578`$ and $`\log_2 H_0>-3.15`$ gives less than $`27.92`$ at both endpoints. This proves (1).
