# Testing reduced fractions above the grid scale

[Main results and proof index](README.md)

Use [the bounds on coprime labels and the finite array](README.md#2-the-mass-lost-by-avoiding-a-prime). In particular $`\rho\le R=19/25`$ and $`\delta=2/5`$.

## 1. When a multiple is forced

For a horizontal row with $`L\le b<2L`$ take

```math
I=(b/L,t_b),\qquad t_b=(b+1)/L,\qquad
z_b=\max\left(\frac b{2L},\ t_b-\frac{4(t_b-1)}{2-t_b}\right),
```

omitting the second entry when $`t_b=2`$. For a positive integer $`j`$ put

```math
\phi_j=\frac{\varphi(j)}j,\qquad
W_j=\frac1N\#\{w\in A_N:\gcd(w,j)=1\}.
```

For each fixed $`\xi>0`$, all but $`o(N)`$ of the indices

```math
s=j/N\in I,\qquad W_j\le z_b\phi_j-\xi \tag{1}
```

have $`mj\in A_N`$ for some $`1\le m\le3`$.

To prove this, consider an index satisfying (1) with no such multiple. All higher multiples are out of range. At times

```math
\theta=\frac{n+a/N}{j}
```

take $`n`$ a unit modulo $`j`$ and $`0<a<(2-s)/4`$. A hit by $`w\in A_N`$ requires

```math
|aw/N-q|\le s,\qquad q\equiv-wn\bmod j
```

for some integer $`q`$. Since $`aw/N<2-s`$ and $`1<s<2`$, only $`q=0,\pm1`$ can occur. Zero is impossible since $`j\nmid w`$. For each sign, a hit requires $`\gcd(w,j)=1`$, and $`w`$ then determines $`n`$ uniquely modulo $`j`$.

If $`z_b=b/(2L)`$, there are at most $`2NW_j\le Ns\phi_j-2N\xi`$ possible numerators, compared to $`\varphi(j)=Ns\phi_j`$. Use any fixed open interval of positive length in

```math
0<a<(2-t_b)/4
```

when $`t_b<2`$. When $`t_b=2`$, first restrict $`s<2-\eta`$ for any fixed $`\eta>0`$ and use $`0<a<\eta/4`$.

In the other case $`t_b<2`$. For $`q=-1`$ we must have $`w/N\le(s-1)/a`$. The number of such $`w`$ coprime to $`j`$, even in the full integer grid, is at most

```math
N\frac{s-1}{a}\phi_j+O(\sqrt N),
```

by inclusion-exclusion, since $`j\le2N`$ has $`O(\sqrt N)`$ divisors. Take a fixed open interval of $`a`$ just below $`(2-t_b)/4`$ so that

```math
s-\frac{s-1}{a}\ge z_b-\xi/2\qquad(s\in I).
```

This holds since the left side decreases in $`s`$ and takes value $`z_b`$ at the upper endpoints. The count of possible numerators for the two signs together is at most $`NW_j+N(s-1)\phi_j/a+O(\sqrt N)`$. Thus at least $`\xi N/3`$ numerators are missed for large $`N`$ in either case, at each $`a`$ in the chosen interval.

These time intervals from different reduced fractions are disjoint on the circle. The distance between fractions is at least $`1/(jj')`$, whereas the sum of the displacement bounds is at most $`(j+j')/(4Njj')<1/(jj')`$. Integrating the count of missed numerators with $`d\theta=da/(Nj)`$ gives a missed measure of order at least $`1/N`$ per such denominator. Almost coverage proves the assertion on the whole bin, letting $`\eta`$ decrease to zero in the terminal case.

## 2. Which denominators pass

Use only rows with $`z_b>R`$. For $`e=0,1,2`$ set

```math
r_{b,e}=\frac{R-\delta}{z_b-\lambda_e\delta}.
```

Use integers $`j`$ with $`s=j/N\in I`$ and $`\gcd(j,6)=1`$. For $`P\ge293`$ use $`H_P(j)`$ and $`e=e(j)`$ of the main argument. Write

```math
V_P(j)=\prod_{\substack{p>P\\p\mid j}}(1-1/p),
  \qquad \phi_j=H_P(j)V_P(j).
```

Fix $`\gamma>0`$. If

```math
H_P(j)>r_{b,e}+\gamma,\qquad V_P(j)>1-\tau
\tag{2}
```

for sufficiently small fixed $`\tau>0`$ depending on $`\gamma`$ and the bin, then (1) holds with a fixed $`\xi>0`$ at all sufficiently large $`N`$ for each fixed $`P`$. Indeed by [the coprime estimate (4)](README.md#2-the-mass-lost-by-avoiding-a-prime)

```math
z_b\phi_j-W_j
  \ge (z_b-\lambda_e\delta)\gamma-z_b\tau-o(1).
```

Here $`z_b-\lambda_e\delta>0`$ for each $`e`$.

Use the uniform distribution over the specified $`j`$, of which there are $`(1/3+o(1))N/L`$. For fixed $`P`$ the prime divisibility events for $`5\le p\le P`$ converge jointly to independent events with probabilities $`1/p`$, by counting complete residue classes. The fraction failing the second condition of (2) has upper limit at most

```math
\tau^{-1}\sum_{p>P}p^{-2}
```

by Markov's inequality, since $`1-V_P(j)\le\sum_{p>P,\ p\mid j}1/p`$. Indeed counting multiples of $`p`$ coprime to six costs an additional $`O_L(1/N)`$ per prime in their probability, giving total error $`O_L(\log N/N)`$ after weighting by $`1/p`$.

The fraction of these $`j`$ with $`mj\in A_N`$ for some $`m=1,2,3`$ has upper limit at most

```math
\sum_{m=1}^3 Y_{b,m,m}.
```

For each such $`m`$, the labels $`w=mj`$ from indices coprime to six are precisely those of class $`\gcd(w,72)=m`$, and $`\pi_m=1/(3m)`$. Thus each term is the limiting marginal fraction, after truncating to $`4N`$. By §1 and (2), the displayed sum is at least the limiting probability that $`H_P(j)>r_{b,e}+\gamma`$, less $`\tau^{-1}\sum_{p>P}p^{-2}`$.

## 3. The finite lower bound

In the independent law of §2 take $`U=10000`$ and start with $`i=U`$. Process the primes from five to 293 in increasing order. On inclusion of $`p`$ replace $`i`$ by $`\lfloor i(p-1)/p\rfloor`$, leaving $`i`$ alone otherwise. Track $`e`$ as well. This gives a finite law on $`(i,e)`$ with $`H_P\ge(i/U)V`$ where $`V`$ is the independent product over included primes in $`(293,P]`$. Its mean loss satisfies

```math
\mathbb E(1-V)\le\sum_{p>293}\frac1{p^2}<\frac1{1900}.
```

The [checker](check_fourheight.py) sums upper bounds rounded up to $`10^{-12}`$ through 100000 and uses $`1/100000`$ beyond.

If $`i>U(r_{b,e}+\gamma)`$, Markov's inequality applied to $`1-V`$ gives conditional probability at least

```math
\left(1-\frac1{1900(1-U(r_{b,e}+\gamma)/i)}\right)_+
```

for the first condition in (2). Use zero otherwise. This lower bound is independent of $`P`$. In the conclusion of §2 first let $`P`$ tend to infinity to remove the error for the fixed $`\tau`$, then let $`\gamma`$ decrease to zero. The finite expectation converges term by term. Put

```math
G(i,e)=
\begin{cases}
  \left(1-\dfrac1{1900(1-U r_{b,e}/i)}\right)_+, & i>U r_{b,e},\\
  0, & \text{otherwise}.
\end{cases}
```

After rounding down, the horizontal row is

```math
\sum_{m=1}^3 Y_{b,m,m}
  \ge\mathbb E_{i,e}\left[\frac{\lfloor10^8G(i,e)\rfloor}{10^8}\right].
```
