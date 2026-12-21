# Uniform concentration of random subproducts

[Main result](README.md) · [Application to a lattice](sieve.md)

## 1. Statement

Let $`L=e^J\to\infty`$ with $`J`$ integral and take $`Y=\exp(e^m)`$ with $`m\to\infty`$ integral and $`m<J`$. On the primes $`Y<p\le \exp L`$ choose a random set $`F`$, independently with probabilities $`2/(p+1)`$. Use natural logarithms. Let

```math
\begin{aligned}
  W(F)&= L\,2^{-|F|}\sup_{u\in\mathbb R}
    \#\{E\subseteq F: u\le\sum_{p\in E}\log p\le u+1\},\\
  N_j(F)&=\#\{p\in F:\log p>Le^{-j}\}.
\end{aligned}
```

**Lemma 1.** For every fixed $`C`$ let $`\mathcal G`$ be the event

```math
N_j(F)\ge1.96j-C\qquad(1\le j\le J,\ j\in\mathbb Z).
\tag{3}
```

Then $`\mathbb E[1_\mathcal G W(F)^2]\ll_C 1`$.

This is a bound on the supremum over translated intervals. We need the shift to depend on other primes and on a lattice row. The lower bounds for prefixes of primes in decreasing order will be checked in [the exchange experiment](profiles.md). The lemma itself does not require that (3) be likely.

## 2. Keeping only the counts in blocks

Divide the primes into blocks

```math
Le^{-b}<\log p\le Le^{1-b},\qquad 1\le b\le J-m.
```

Write $`n_b`$ for their counts in $`F`$, using zero at missing blocks.

Start with independent Poisson multiplicities of means $`2/(p-1)`$ and condition on no prime being repeated. This gives exactly our law, and the conditioning event has probability tending to one by $`\sum_{p>Y}p^{-2}=o(1)`$. So it suffices to prove the moment bound for the multiset before conditioning, counting the two choices separately for each occurrence. Fix any block counts satisfying (3), now a lower bound for $`\sum_{b\le j}n_b`$. Under the Poisson law the draws are then independent, with probabilities proportional to $`1/(p-1)`$ within each block.

In a draw in block $`b`$ put $`u=\log p/L`$. For any fixed $`A>0`$ we have

```math
|\mathbb E e(tu)|\ll_A(1+|t|e^{-b})^{-1}
  \qquad (|t|\le A L),\qquad e(x)=\exp(2\pi i x). \tag{4}
```

Indeed with $`M=Le^{-b}`$ replace $`1/(p-1)`$ by $`1/p`$ at total cost $`O(\exp(-M))`$, then approximate the unnormalized sum by

```math
\int_M^{e M} e(ty/L)\frac{dy}y.
```

Here the upper endpoint uses Euler's number. The error is $`O_A(1/M)`$ by partial summation with $`\pi(x)=\operatorname{Li}(x)+O(x/\log^3 x)`$, for instance by [Fiori, Kadiri and Swidinsky](https://arxiv.org/abs/2206.12557). In fact the derivative of the weight $`e(t\log x/L)/x`$ has absolute value $`O_A(x^{-2})`$. Take $`t=0`$ to normalize, and integrate by parts on the main term for (4).

## 3. A high moment on one frequency band

At a realization of the draws write $`\rho`$ for the probability distribution of the random sum of the $`u`$'s, including each independently with probability $`1/2`$. Take $`h=128`$.

For $`1\le j\le J`$ let $`g_j`$ have Fourier transform $`m_j(t/e^j)\widehat\rho(t)`$, with each $`m_j`$ a smooth real even multiplier bounded by one in absolute value and supported on $`1/4\le |t|\le4`$ in its own variable. We claim

```math
\mathbb E \int_{\mathbb R}|g_j|^h
  \ll_C e^{-1.03 j}. \tag{5}
```

The expectation is over the independent draws given the counts. On the region

```math
\mathcal D=\{\xi\in\mathbb R^h:\textstyle\sum_i\xi_i=0,\
1/4\le|\xi_i|\le4\}
```

use $`d\xi_1\cdots d\xi_{h-1}`$. By Fourier inversion for the product of $`h`$ real functions, changing variables to $`t_i=e^j\xi_i`$, the left side of (5) is at most

```math
e^{(h-1)j}\int_{\mathcal D}
\prod_b\left(2^{-h}\sum_{\sigma\in\{0,1\}^h}
  |\mathbb E_b e(e^j u\,\sigma\cdot \xi)|\right)^{n_b}d\xi.
\tag{6}
```

Here $`\mathbb E_b`$ denotes one draw at block $`b`$. Each draw gives the average over the $`h`$ independent inclusion bits for this product. Formula (4) applies with $`A=4h`$.

Fix a sufficiently large constant $`D`$ depending only on $`h`$. For integers $`s=j-b`$ let $`V_s`$ be the real span of the columns $`\sigma`$ with

```math
|\sigma\cdot\xi|\le D e^{-s}.
```

Write $`d_s=h-\dim V_s`$. The spaces decrease with $`s`$ and contain the all-ones vector.

For $`s\ge s_0`$ with a sufficiently large fixed $`s_0`$ we have $`1\le d_s\le h-1`$. Indeed a full rank set of columns would force every coordinate of $`\xi`$ to be $`O_h(D e^{-s})`$ by the inverse matrix, which is impossible.

The factor in parentheses in (6), when $`s\ge s_0`$, is bounded by

```math
\min(2^{-d_s},2^{-h}\tbinom{h}{h/2}) + O_h(1/D)
  \le \exp(-c(d_s)),\qquad
c(d)=\max(2,.69d).
```

For columns outside the inequality defining $`V_s`$ use (4). The other columns inject into $`h-d_s`$ coordinates by linear algebra. They also form an antichain after flipping the bits corresponding to negative $`\xi_i`$, since $`2D e^{-s}<1/4`$ by choice of $`s_0`$. Their fraction is thus at most the central binomial probability, by counting along uniformly random maximal chains. The last bound follows from $`.69<\log 2`$ and $`2^{-128}\binom{128}{64}<.08`$, taking $`D`$ sufficiently large.

For any fixed sequence of the spaces $`V_s`$, $`s_0\le s<j`$, the volume it permits is

```math
\ll_h \exp\left(-\sum_{s=s_0}^{j-1}(h-d_s-1)\right).
```

Start with the all-ones vector and add independent small columns at successive levels in order of decreasing $`s`$, extending to a basis of each $`V_s`$. Each new column added at level $`s`$ costs $`O_h(e^{-s})`$ in volume. Indeed all chosen forms other than the first are independent on the sum-zero hyperplane and extend to coordinates there with uniformly bounded inverse Jacobian, by finiteness. The total of these levels is at least the displayed sum.

Since $`c(d_{j-b})`$ is nonincreasing in $`b`$, partial summation in (3) gives

```math
\sum_{b=1}^{j-s_0} n_b c(d_{j-b})
  \ge 1.96\sum_{s=s_0}^{j-1}c(d_s)-O_C(1).
```

Combining with the volume and prefactor in (6) gives the saving $`1.96 c(d)-d>1.05`$ per level for every $`1\le d\le h-1`$. There are $`O_h((1+j)^h)`$ possible nested sequences, since they change at most $`h`$ times, in a finite collection of spaces. This proves (5), absorbing the polynomial and using the trivial bound for bounded $`j`$.

## 4. Completing the estimate

Choose a nonnegative Schwartz function $`\varphi`$ of integral one, with smooth real even Fourier transform supported on $`[-1,1]`$ and strictly positive minimum of $`\varphi`$ on $`[-1,1]`$. One can square the inverse transform of an even nonnegative smooth bump near zero and normalize. Then

```math
W(F)\ll\|L\varphi(L\,\cdot\,)*\rho\|_\infty.
```

Decompose the multiplier $`\widehat\varphi(t/L)`$ by inserting a smooth cutoff $`\chi(t/e^J)`$ equal to one on its support, with $`0\le\chi\le1`$ even, equal to one on $`[-1,1]`$ and supported on $`[-2,2]`$. Telescope from $`\chi(t)`$ in the scales $`e^j`$. The first term is bounded, and the rest have the form of §3. Since $`g_j`$ is supported in frequency in $`[-4e^j,4e^j]`$,

```math
\|g_j\|_\infty^h\ll e^j\int|g_j|^h
```

by convolution with a smooth Fourier cutoff at that scale and Hölder.
Consequently the conditional $`L^h`$ norm of the supremum of each term is $`O_C(e^{-.03 j/h})`$ by (5), summable over $`j`$. This proves Lemma 1, even with power $`h`$ in place of the square.
