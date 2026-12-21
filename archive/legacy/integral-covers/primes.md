# The cost of a varying prime set

[Main results and proof index](README.md)

## 1. Grouping by the primes that occur

Retain the assumptions and notation of [the theorem](README.md#1-main-theorem), except that the bad primes now form an arbitrary finite set $`S`$ without a product bound. Require $`p\in S`$ for every $`p\mid c(P)`$, and suppose the squarefree radical $`r(P)`$ satisfies

```math
r(P)\le H^L
```

for a fixed $`L>0`$. This bound is automatic up to a fixed multiplicative constant at $`L=A+D`$, by evaluating one nonvanishing equation. A fixed multiplicative constant here or in the coefficient bound is harmless, by adjusting $`H`$ by a constant factor.

Define

```math
R(S,X)=\#\{a\le X:a\text{ positive squarefree},
\ p\mid a\Rightarrow p\in S\}.
```

Then the number of pieces in the theorem, or of distinct exceptional-set-free images in its consequence (3), is at most

```math
O_{n,D,A,L,\epsilon}
\big(H^\epsilon R(S,H^L)\big). \tag{1}
```

All other bounds remain uniform. Simply group by $`a=r(P)`$ and take $`b=a`$ in the theorem. An even smaller factor suffices if the occurring radicals are all divisors of one of a shorter list of integers of polynomial size. In particular an additional common set of prime divisors of an integer $`b_0\le H^{B_0}`$ costs only a change of constants, by using $`b=b_0 a`$ for the radical $`a`$ outside $`b_0`$.

## 2. Cardinality alone

Fix $`a>0`$ and $`C_0>0`$ and suppose $`|S|\le C_0(\log H)^a`$. Uniformly in the primes, for every $`\epsilon>0`$ one has

```math
R(S,H^L)\ll_{L,a,C_0,\epsilon}
H^{L\max(0,1-1/a)+\epsilon}. \tag{2}
```

In fact choose $`0<s<1`$ with $`s>\max(0,1-1/a)`$ as close to that threshold as desired. Even without the squarefree condition, the count is bounded by

```math
H^{Ls}\prod_{p\in S}(1-p^{-s})^{-1}
  \le H^{Ls}\exp\big(O_s(|S|^{1-s})\big).
```

The inequality uses $`p_j\ge j+1`$ for the $`j`$-th smallest prime in the set, and $`a(1-s)<1`$. This proves (2).

Use smaller exponents in (1) and (2) to obtain the covering and image bounds with exponent $`L\max(0,1-1/a)+\epsilon`$. In particular the original $`O(H^\epsilon)`$ conclusion holds for $`|S|\le C_0\log H`$. It holds along every sequence with $`|S|\le(\log H)^{1+o(1)}`$ by choosing $`a>1`$ sufficiently close to 1 for each fixed $`\epsilon`$ and applying the bound eventually. Only the starting index in the latter formulation can depend on the rate of the $`o(1)`$.

## 3. A sharp example from rational units

Take $`W=\mathbb P^1`$, $`\Delta=\{0,\infty\}`$ and $`G=XY`$. In primitive coordinates the condition means that $`X/Y`$ is a nonzero rational $`S`$-unit. Here $`r(P)\le |XY|\le H^2`$, so $`L=2`$. Every positive-dimensional piece of the covering theorem is impossible. Its smooth model would be the projective line, and deleting the two points leaves $`\mathbb G_m`$, with connected finite étale covers of every positive degree given by powers.

For $`|S|\le C_0(\log H)^a`$ the uniform count of such units of height at most $`H`$ is therefore

```math
\ll_{a,C_0,\epsilon}
H^{2\max(0,1-1/a)+\epsilon}.
```

This special case is elementary and independent of (F). Count the positive possibilities for $`|X|`$ and $`|Y|`$ separately by the unrestricted-product estimate of Section 2, then allow a sign.

The exponent cannot be reduced. For $`a\le1`$ there are always the two signs of 1. For $`a>1`$ take all primes through $`(\log H)^a`$, which satisfy the size restriction for all large $`H`$ by [the prime number theorem](https://dlmf.nist.gov/27.12). Split them into two parts as equally as possible and put

```math
j=\left\lfloor
  \frac{\log H}{a\log\log H}\right\rfloor.
```

Use products of $`j`$ distinct primes from the first part for $`X`$ and from the second for $`Y`$. These coordinates are coprime and at most $`H`$. If $`s`$ is the smaller part size then $`s\gg_a(\log H)^a/\log\log H`$, so there are at least

```math
\binom{s}{j}^{\!2}
  \ge (s/j)^{2j}
  \ge H^{2(1-1/a)-o(1)}
```

distinct ratios. Thus even on a fixed punctured line the loss for larger sets in (2) can be necessary in the geometric counting problem.
