# An explicit bound in the three-variable inequality

[Main results and proof index](README.md)

The constant in [(1) of the main text](README.md) can be taken to be $`200\,000`$, also with three different inputs and the product of their $`\ell^{3/2}`$ norms. Consequently the same constant works for (3) with $`\beta=1`$ at every tuple length $`k\ge3`$ by [the subset argument](README.md#4-passing-to-weights).

## 1. Prime factors of the quadratic form

Use $`s=8/3`$ and $`q=8/5`$. We claim that [(5) of the main text](README.md#2-an-incidence-estimate) holds with constant $`1000`$. All numerical bounds below use rounded rational comparisons detailed in [the arithmetic check](check_constant.py).

For $`t=p^{-1/2}`$ the matrix $`T_t(i,j)=t^{|i-j|}`$ has quadratic bound

```math
\left(\frac{1+p^{-2/3}}{1-p^{-2/3}}\right)^{3/4}
```

on the unit sphere of $`\ell^q`$ by Young's convolution inequality, since this is the $`\ell^{4/3}(\mathbb Z)`$ norm of the convolution kernel. Over $`p\le79`$ these bounds have product less than $`260`$. In fact for $`n_p=\lfloor100p^{2/3}\rfloor`$ we have

```math
\prod_{p\le79}\frac{n_p+100}{n_p-100}<1610,
  \qquad 1610^{3/4}<260.
```

For larger primes $`t\le1/9`$. On any finite interval of indices let $`C`$ be the maximum of the quadratic form for nonnegative $`b`$ with $`\|b\|_q=1`$. A single entry gives $`C\ge1`$. At a maximizing sequence write $`1-u=(\max b_i)^q`$. The row sums give $`1\le C\le(5/4)(1-u)^{1/4}`$, so $`0\le u<3/5`$. Isolating one maximal entry as in the main text and applying $`C`$ to the remaining entries gives

```math
C(1-u^{5/4})\le (1-u)^{5/4}+
  2.61\,t\,[u(1-u)]^{5/8}, \tag{1}
```

since $`2(2/(1-t^{8/3}))^{3/8}<2.61`$.

For $`0\le u\le1`$ put $`D(u)=1-u^{5/4}-(1-u)^{5/4}`$. Then

```math
D(u)\ge 4(1-2^{-1/4})u(1-u)>0.63 u(1-u)
```

in the interior. Indeed dividing by $`u(1-u)`$ gives $`g(u)+g(1-u)`$ with $`g(x)=(1+x^{1/4}+x^{1/2}+x^{3/4})^{-1}`$, convex as the reciprocal of a positive concave function. Thus the minimum occurs at $`1/2`$. If $`3/20\le u<3/5`$, then $`u(1-u)\ge51/400`$ and

```math
0.63[u(1-u)]^{3/8}>2.61/9,
```

contradicting (1). Hence $`u<3/20`$.

Now $`(1-u)^{1/4}\le 1-u/4`$, so $`D(u)\ge (1+(1-u)/4-u^{1/4})u\ge0.59u`$. Also $`1-u^{5/4}\ge0.90`$. It follows from (1) that

```math
C-1\le \frac1{0.90}\max_{y\ge0}(2.61 t y^{5/8}-0.59 y)
  = \frac{3\cdot2.61}{8\cdot0.90}
  \left(\frac{5\cdot2.61}{8\cdot0.59}\right)^{5/3} t^{8/3}
  \le 6 p^{-4/3}.
```

This holds on every finite interval. To sum the tail, bound each $`p^{-4/3}`$ by the average of $`x^{-4/3}`$ over $`[p-30,p]`$. Almost every $`x`$ occurs at most eight times, since the primes in question are coprime to $`30`$. Hence

```math
6\sum_{p>79}p^{-4/3}
  \le\frac{48}{30}\int_{50}^\infty x^{-4/3}\,dx
  <4/3.
```

The resulting product constant is less than $`260 e^{4/3}<1000`$, proving the claim.

## 2. Using all real heights

For real $`M>0`$ and a set $`S`$ of size $`n`$, apply [the incidence proof](README.md#2-an-incidence-estimate) with rows of length $`M`$. It gives

```math
\sum_d |S\cap d[M]|^{8/3}\le(1000 nM)^{4/3}.
```

Take three nonempty sets of sizes $`n_i`$ and let $`Q(M)`$ count their ordered triples with $`H_3\le M`$. The bound by rows and Hölder in [the mixed set proof](README.md#3-sets-of-different-sizes) gives

```math
Q(M)\le\prod_{i=1}^3 (1000 n_i M)^{4/9}
\min(M,n_i)^{1/9}.
```

Take the power $`2/3`$ of this and multiply by the power $`1/3`$ of the trivial bound $`\prod_i n_i`$. Writing $`\eta=1/27`$ gives

```math
\frac{Q(M)}{M}\le 1000^{8/9}
\prod_{i=1}^3 n_i^{2/3}\exp(-\eta|\log M-\log n_i|).
\tag{2}
```

Decompose each input $`f_i`$ by its superlevel sets. For $`f`$ one such function write $`f^*(j)`$ for its decreasing rearrangement, and for $`x\in\mathbb R`$ let

```math
A_f(x)=\sum_{j\ge1}(f^*(j)-f^*(j+1))
j^{2/3}\exp(-\eta|x-\log j|).
```

Because $`H^{-1}=\int_H^\infty M^{-2}\,dM`$, (2), linearity and $`x=\log M`$ imply

```math
G_{3,1}(f_1,f_2,f_3)\le
  1000^{8/9}\int_{\mathbb R}\prod_i A_{f_i}(x)\,dx.
```

Define

```math
F(y)=e^{2y/3}f^*(\lceil e^y\rceil),\qquad
K(u)=\big(2/3+\eta\,\operatorname{sgn}(u)\big)e^{-\eta|u|}.
```

Then $`A_f=K*F`$. Indeed the derivative with respect to $`y`$ of $`e^{2y/3}\exp(-\eta|x-y|)`$ is $`e^{2y/3}K(x-y)`$ almost everywhere. Integrate on $`(-\infty,\log j]`$, multiply by $`f^*(j)-f^*(j+1)`$ and sum. Also $`\|F\|_{3/2}=\|f\|_{\ell^{3/2}}`$ by substitution. By Young's convolution inequality,

```math
\|A_f\|_3\le\|F\|_{3/2}\|K\|_{3/2},
  \qquad
\|K\|_{3/2}^3=
  \left(18\left((19/27)^{3/2}+(17/27)^{3/2}\right)\right)^2<400.
```

Hölder in $`x`$ now gives the asserted constant, since $`400\cdot1000^{8/9}<200\,000`$.
