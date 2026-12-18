# A twisted affine average

[Main results and proof index](README.md)

We prove the Fourier lemma used in [the residue argument](paths.md#5-fixing-a-dilation).

## 1. Statement

Take $`q=N^{1+o(1)}`$, integer parameters $`A,B>0`$, $`k\ne0`$, $`r>0`$, $`D`$, and $`M\ne0`$, with $`A,B`$ units modulo $`q`$ and $`(kr,q)=N^{o(1)}`$. Let $`F`$ be integer valued on a subset $`\mathcal X`$ of $`\mathbb Z/q`$. For a collection of integers $`n`$ in distinct unit classes modulo $`q`$, suppose $`n'=(B n-D)/A`$ is integral and a unit modulo $`q`$. Suppose there are at least $`N^{2-o(1)}`$ pairs $`n,h`$ with $`1\le h\le N^{1+o(1)}`$ satisfying

```math
\begin{aligned}
  x&=n h\bmod q,\qquad x'=T_n x
    =\frac{A n'}{B n}x+\frac{k r n'}B\bmod q,\qquad x,x'\in\mathcal X,\\
  B(F(x)-F(x'))&=M(D h-k r n').
\end{aligned} \tag{1}
```

Then the graph $`\{(x,F(x)):x\in\mathcal X\}`$ has at least $`N^{3-o(1)}`$ additive quadruples.

When $`D=0`$, $`T_n`$ is a translation. For each $`n`$, (1) prescribes one difference of graph points in both coordinates. A pair of graph points has only subpower possible indices $`n`$, by $`(kr,q)=N^{o(1)}`$, and then subpower many $`h`$. Thus $`N^{2-o(1)}`$ ordered pairs give at most $`N^{1+o(1)}`$ differences, proving the claim by Cauchy.

For $`D\ne0`$ use

```math
c=D/B,\qquad C=k r/A
```

as residues modulo $`q`$. Then $`n-c`$ is a unit, $`(C,q)=N^{o(1)}`$, and

```math
T_n x=(1-c/n)x+C(n-c).
```

There is no hypothesis on $`(c,q)`$.

## 2. Characters and rounding

Use $`e(t)=\exp(2\pi i t)`$ and $`e_q(t)=e(t/q)`$. Split the allowed $`h`$ into $`N^{o(1)}`$ blocks of $`q`$ consecutive integers and keep a single block supporting $`N^{2-o(1)}`$ solutions. For each $`n,x`$, use the unique representative $`h`$ of $`x/n`$ in this block. Set

```math
f_\theta(x)=1_{\mathcal X}(x)e(\theta B F(x))
```

with zero outside $`\mathcal X`$. Use normalized counting measure on $`\mathbb Z/q`$ and take $`\theta`$ uniform on $`[0,1]`$. By integrating the exact equality in (1), one obtains

```math
\int_0^1 \frac1q\sum_n e(-\theta M k r n')
\mathbb E_x\left[\overline{f_\theta(x)}
  f_\theta(T_n x)e(\theta M D h)\right]\,d\theta
\ \ge\ N^{-o(1)}. \tag{2}
```

Indeed this counts all solutions within the selected block divided by $`q^2`$.

Let $`t`$ be the nearest integer to $`q\theta M D`$ reduced modulo $`q`$, breaking ties arbitrarily. It is uniform modulo $`q`$. On the selected block write

```math
e(\theta M D h)=
  \sum_{-q/2<j\le q/2}b_j(\theta)e_q((t+j)h),
  \qquad |b_j|\ll 1/(1+|j|).
```

The bound follows by summing a geometric progression in the finite Fourier formula. Since the absolute coefficient majorants sum to $`O(1+\log q)`$, we may fix a single $`j`$ for which, writing $`s=t+j`$, we have

```math
\int_0^1|\langle L f_\theta,f_\theta\rangle|\,d\theta
  \ge N^{-o(1)}, \tag{3}
```

where

```math
L=\frac1q\sum_n w_n L_n,\qquad
L_n f(x)=e_q(s x/n) f(T_n x),\qquad |w_n|\le1.
```

The weights may depend on $`\theta`$, and $`s`$ is uniform modulo $`q`$. Each $`L_n`$ is unitary.

## 3. Counting twofold products

The operator $`L_n L_m^*`$ up to a scalar of modulus one is

```math
K_{V,R} f(x)=e_q(s V x)f((1-cV)x+R).
```

Its affine map is $`T_m^{-1}T_n`$. The parameters are

```math
V=\frac{m-n}{n(m-c)},\qquad
1-cV=\frac{m(n-c)}{n(m-c)},\qquad R=-C n m V. \tag{4}
```

The character coefficient comes from $`1/n-(1-c/n)/(m-c)=V`$.

Fix any small $`\delta>0`$. Discard ordered pairs with

```math
(m-n,q)>N^\delta
  \quad\text{or}\quad (m+n-2c,q)>N^\delta.
```

They number at most $`N^{2-\delta+o(1)}`$ by the divisor bound and distinct residues. For the remaining pairs a given $`V,R`$ has at most $`N^{2\delta+o(1)}`$ preimages. First $`(CV,q)\le N^{\delta+o(1)}`$, so the formula for $`R`$ leaves at most this many possible $`P=n m\bmod q`$. Then $`n`$ obeys

```math
(1-cV)n^2+VP n-P=0\bmod q
```

with $`m=P/n`$. Its derivative at $`n`$ equals

```math
(1-cV)n+m=\frac{m(n+m-2c)}{m-c},
```

with gcd at most $`N^\delta`$ with $`q`$. The leading coefficient is a unit.
To verify the resulting $`N^{\delta+o(1)}`$ bound on roots, fix one eligible root. Modulo each $`p^a\Vert q`$ the quadratic factors as a unit times two monic linear factors. Their roots differ by the derivative at the fixed root up to a unit. If the derivative has valuation $`b`$ capped at $`a`$, every root agrees with one of these roots modulo $`p^{a-b}`$, since at least one factor has valuation at most $`b`$ when $`b<a`$. There are at most $`2p^b`$ choices. Multiplication over primes proves the bound, including for $`p=2`$.

## 4. The Fourier consequence

Write $`f=f_\theta`$ and use normalized Fourier coefficients on $`\mathbb Z/q`$. By Parseval and the character action,

```math
\begin{aligned}
  \mathbb E_{V,R}|\langle K_{V,R} f,f\rangle|^2
  &=\sum_z |\widehat f(z)|^2\,
    \mathbb E_V |\widehat f(z+(s-cz)V)|^2.
\end{aligned} \tag{5}
```

We average over all pairs of residues. This identity uses no invertibility of $`1-cV`$, since orthogonality in $`R`$ separates the input frequencies.

For any fixed $`a\in(0,1/4)`$, except on a set of $`\theta`$ of measure $`N^{-a+o(1)}`$, we have $`(s,q)\le N^a`$ by uniformity and the divisor bound. At such $`\theta`$, the terms with $`(s-cz,q)\le q N^{-a}`$ contribute at most $`N^{-a}`$ in total. Every remaining $`z`$ satisfies $`c z\equiv s`$ modulo some divisor $`d>q N^{-a}`$ of $`q`$. Since $`(c,d)\mid s`$, the number of such $`z`$ is at most $`N^{2a+o(1)}`$.

Put $`H(\theta)=\max_z|\widehat f_\theta(z)|`$. Use Cauchy, expand $`L L^*`$, bound the discarded products trivially and apply (5) to the others with the multiplicity bound of §3. This gives

```math
\begin{aligned}
  |\langle L f,f\rangle|^2
  &\le\langle L L^* f,f\rangle\\
  &\le N^{-\delta+o(1)}
    +N^{2\delta+o(1)}
    \left(N^{-a/2}+N^{a+o(1)}H(\theta)\right).
\end{aligned}
```

Indeed every retained product is unitary, and replacing the average of its absolute inner product by $`N^{2\delta+o(1)}`$ times the uniform average over $`V,R`$ suffices. Outside the good set of $`\theta`$ the original inner product is bounded by one.

Take $`\delta=a/8`$. By (3) and Cauchy we obtain

```math
\int H(\theta)\,d\theta\ge N^{-5a/4-o(1)}.
```

As $`a`$ is arbitrary the integral is at least $`N^{-o(1)}`$. It follows that

```math
\int_0^1 \sum_z|\widehat f_\theta(z)|^4\,d\theta
  \ge N^{-o(1)}.
```

By orthogonality the left side is the graph's additive quadruple count divided by $`q^3`$. Here $`B\ne0`$ so testing $`B F`$ is equivalent to testing $`F`$. This proves the lemma.
