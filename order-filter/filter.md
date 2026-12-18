# A short Fourier estimate on each congruence class

[Main results and proof index](README.md)

Let $`N\to\infty`$, $`R=\log\log N`$, $`3\le A\le N`$, and $`L`$ a positive integer. Let $`H`$ be a positive integer with

```math
R\log A=o(\log H).
```

Use uniform averages $`\mathbb E_*`$ on $`m\bmod L`$ and $`\mathbb E_H`$ on integers $`m\in[0,H)`$. Take any finite collection of tests $`m\equiv c_i\bmod d_i`$, where $`d_i\mid L`$ and $`1\le d_i\le A`$. Write $`J`$ for the indicator of their union, $`K`$ for the sum of their indicators and $`\sigma=\sum_i1/d_i`$.

**Lemma.** There is a real trigonometric polynomial $`P`$ of period dividing $`L`$, on frequencies of reduced denominators at most $`A^{O(R)}`$, with

```math
\mathbb E_* P^2\le\mathbb E_* J,\qquad
\mathbb E_* K(1-P)^2+\mathbb E_H K(1-P)^2\ll\sigma/R^2.
\tag{1}
```

Consequently

```math
\mathbb E_H J\le\mathbb E_* J+ O(\sqrt{\sigma}/R)+o(1).
\tag{2}
```

The error $`o(1)`$ is uniform in the period and collection. The same statements apply to an interval of $`H`$ consecutive integers with arbitrary starting point.

## 1. Imaginary powers

For $`\alpha\in L^{-1}\mathbb Z/\mathbb Z`$ let $`o(\alpha)`$ denote the positive denominator of the reduced fraction. Define the unitary operator $`U_s`$, for real $`s`$, on the Fourier basis by

```math
U_s e(m\alpha)=
  \exp\left(is\frac{\log o(\alpha)}{\log A}\right)e(m\alpha),
  \qquad e(t)=\exp(2\pi it).
```

Let $`E`$ be any one test, of modulus $`d`$. We have

```math
\|U_s J-1\|_{L^2(*\mid E)}
  \le \min\left\{\sqrt A,\ \exp(2|s|)-1\right\}. \tag{3}
```

The $`\sqrt A`$ bound follows by unitarity on $`J-1`$ and $`\Pr_*(E)=1/d`$.

To see the other bound, split the symbol by

```math
\log o(\alpha)=\log\gcd(d,o(\alpha))+\log o(d\alpha).
```

The unitary for the second summand commutes with multiplication by $`1_E`$, since this multiplication uses only frequency shifts by multiples of $`1/d`$. It also fixes constants. It thus suffices to estimate the unitary from the first summand, in sup norm.

For each $`p^j\mid d`$ with $`p`$ prime and $`j\ge1`$, the Fourier projection onto $`p^j\mid o(\alpha)`$ has sup operator norm at most two. Its complement projects onto a subgroup of characters and so is an averaging operator. Summing these projections with weights $`\log p`$ gives the multiplier with symbol $`\log\gcd(d,o(\alpha))`$, of sup operator norm at most $`2\log d`$. The power series for the exponential bounds the difference between the first unitary and the identity by $`\exp(2|s|)-1`$ in that operator norm. Use $`J=1`$ on $`E`$ and $`\|J\|_\infty\le1`$ to prove (3).

## 2. A kernel

Put $`\ell=\lceil\log_2\log A\rceil`$ and $`\operatorname{sinc}(x)=\sin(x)/x`$ with value one at zero. Take the probability density $`k(s)`$ proportional to

```math
\operatorname{sinc}(Rs)^4
\prod_{j=0}^{\ell}
\operatorname{sinc}(2^{-j}s)^{256\cdot 2^j}. \tag{4}
```

The normalizing multiplier is $`O(R)`$. Indeed on $`|s|\le 1/(100R)`$ use $`\log\operatorname{sinc}(x)\ge -x^2`$ for $`|x|\le1/2`$ and $`\sum 2^{-j}\le2`$ to bound (4) below by a positive constant. Its Fourier transform in angular frequency is supported in

```math
[-4R-256(\ell+1),\,4R+256(\ell+1)].
```

This follows by convolution since $`\operatorname{sinc}(cs)`$ is the characteristic function of the uniform law on $`[-c,c]`$. In particular the support has width $`O(R)`$.

We claim

```math
\int_{\mathbb R} k(s)
\min\{\sqrt A,\exp(2|s|)-1\}\,ds\ll 1/R. \tag{5}
```

On $`|s|\le1`$ use $`k(s)\ll R(1+R|s|)^{-4}`$ and $`\exp(2|s|)-1\ll |s|`$. For $`1\le|s|\le 2^\ell`$ choose $`j=\lfloor\log_2|s|\rfloor`$. Since $`|\operatorname{sinc}(x)|\le 9/10`$ for $`|x|\ge1`$, this factor alone costs at most $`\exp(-12|s|)`$. For $`|s|>2^\ell`$ the last factor costs at most $`\exp(-24\cdot2^\ell)\le A^{-24}`$. In these last two ranges the initial factor still supplies $`O((R|s|)^{-4})`$ before normalization. This proves (5).

## 3. Proof of the lemma

Use

```math
P=\int_{\mathbb R} k(s)U_s J\,ds.
```

The kernel is even, so the frequency multiplier is real and equal at opposite frequencies. The support estimate gives the claimed denominator bound. Unitarity gives the first part of (1), and (3)–(5) give $`\|P-1\|_{L^2(*\mid E)}\ll1/R`$ on every test. Summing proves the second bound in (1) for the full period.

For any nonnegative trigonometric polynomial $`D`$ on $`\mathbb Z/L`$ whose frequencies have denominator at most $`B`$, every coefficient has magnitude at most $`\mathbb E_*D`$. There are at most $`B^2`$ frequencies for integer $`B\ge1`$. The average of each nonconstant character over $`H`$ consecutive integers is $`O(B/H)`$, so

```math
\mathbb E_H D=(1+O(B^3/H))\mathbb E_*D. \tag{6}
```

Apply (6) to $`K(1-P)^2`$ and $`P^2`$, with $`B=A^{O(R)}=H^{o(1)}`$ since denominators are submultiplicative under frequency addition. This proves (1). Finally

```math
\mathbb E_H J\le \mathbb E_H P^2+
  2(\mathbb E_H K(1-P)^2)^{1/2}
```

by $`1-P^2\le 2|1-P|`$ and $`J\le K`$. This gives (2). The truncation error in (6) is uniform even when $`H`$ is replaced by any integer at least $`H/(2A)`$.
