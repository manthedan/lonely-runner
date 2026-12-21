# An explicit uncovered fraction above the usual radius

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

[Weighted third moments](triples.md) · [Finite checks](check_radius.py)

Use uniform time $`t`$ on the circle and write

```math
p_{N,r}(V)=\Pr(\|vt\|>r/N\text{ for every }v\in V).
```

Let $`0<r\le 1359/1250=1.0872`$. Let $`P\to\infty`$ with
$`P^{3-\Delta}\le N\le P^4`$, and let $`V\subset[1,NP]`$ consist of at most $`N`$ distinct positive integers.

**Theorem.** For some absolute $`\Delta>0`$, if $`E(V)\le N^3P^{-\kappa}`$ for any fixed $`\kappa>0`$, then

```math
\liminf p_{N,1}(V)>.0309,\qquad
  \liminf p_{N,1359/1250}(V)>.000028.
```

In particular both bounds hold under $`E(V)\le N^{3-\kappa}`$ and normalized height $`\max V/\gcd V\le N^{4/3+\xi}`$ for a fixed absolute $`\xi>0`$. Divide by the common factor and take $`P=N^{1/(3-\Delta)}`$.

A stronger formula uses the actual retained length. Keep the slowest speed at each rational center $`m/v`$ modulo one. This retains the widest interval there and preserves the uncovered set. Let $`M`$ be the sum of retained lengths at radius $`r/N`$. Define

```math
\begin{aligned}
  s&=9/25,\qquad b=(M-s)_+,\\
  Q(b)&=b^3-7b^2+20b-20+4s(b-2)^2+2(b+1)s^2+2s^3/27.
\end{aligned}
```

The bound we prove is

```math
p_{N,r}(V)\ge -Q(b)/24 - 10^{-7} -o(1). \tag{1}
```

At $`N\ge P^{3-o(1)}`$, still with $`N\le P^4`$, the constant error $`10^{-7}`$ may be omitted. The derivative of $`Q`$ is everywhere positive by its negative discriminant. Since $`M\le 2r`$, substituting $`b=2r-s`$ at the two stated radii gives the theorem.

## 1. The integer inequality

We modify [the cubic gap obstruction](../poisson-gaps/triple.md#1-a-cubic-obstruction) to price uncovered times and to put a cap on the cost of every pair. Write $`(n)_i=n(n-1)\cdots(n-i+1)`$ for falling factorials. For nonnegative integers $`x,y`$, put

```math
\begin{aligned}
  A(x,y)&=-10+8x+10y-(x)_2-8xy-\tfrac72(y)_2,\\
  B(x,y)&=(x)_3/27+(x)_2 y+2x(y)_2+\tfrac12(y)_3,\\
  c(n)&=\begin{cases}1&n\le122,\\120/(n-2)&n>122,\end{cases}\\
  D(x,y)&=A(x,y)+c(x+y)B(x,y).
\end{aligned}
```

Then for all nonnegative integers $`x,y,z`$,

```math
D(x,y)+D(z,y)+4xz
  \ge -12(\mathbf1_{x+y=0}+\mathbf1_{z+y=0}). \tag{2}
```

First omit the cap. With $`u=x+y+z`$ the left side becomes

```math
(y-1)(u-4)(u-5)+(6-2y)xz+\big((x)_3+(z)_3\big)/27.
```

This is nonnegative for $`1\le y\le3`$. For $`y\ge4`$ already

```math
(A+B)(x,y)=\tfrac12(y-1)(y-4)(y-5)+2(y-1)(y-4)x
  +(y-1)(x)_2+(x)_3/27
```

is nonnegative. For $`y=0`$, $`x,z\ge1`$, the expression equals

```math
(x-1)\big(12-x+x(x-2)/27\big)
  +(z-1)\big(12-z+z(z-2)/27\big)+4(x-1)(z-1),
```

nonnegative by the quadratic discriminant. With $`y=z=0`$, adding $`12`$ to the original expression and multiplying by $`27`$ gives

```math
(x-1)(x^2-29x+216),
```

nonnegative at $`x\ge1`$. With $`x=y=z=0`$ the original expression is $`-20`$.

Finally $`A\ge-10-4(n)_2`$ and $`B\ge(n)_3/27`$, $`n=x+y`$. If $`n>122`$, the capped value is thus greater than $`10`$. For any $`x,y`$ the capped value is at least $`-10`$. In fact for $`n\le122`$ this follows from the single-side formula for $`A+B`$ when $`y\ge1`$ (the minimum of the first three terms at $`y=2,3`$ is at least $`-3`$), and from the last quadratic calculation when $`y=0`$. This proves (2).

## 2. Applying a time displacement

If $`M<s`$, the union bound gives (1). Otherwise let $`\alpha_v`$ be the fraction of the centers of speed $`v`$ retained, and choose $`0<h\le2r/N`$ with

```math
S(h)=s,\qquad S(u)=\sum_v v\alpha_v\min(u,2r/(Nv)).
```

Choose $`u`$ independently of $`t`$, uniformly in $`[h,(1+\theta)h]`$ with $`0<\theta<1`$ fixed. Write $`y`$ for the number of intervals containing both $`t`$ and $`t+u`$, and $`x,z`$ for the counts covering just the first or just the second. Thus $`x+y`$ and $`z+y`$ have the original count law. Conditional on $`u`$, the means of $`x,y,z`$ are $`S(u),M-S(u),S(u)`$ and $`s\le S(u)\le(1+\theta)s`$.

By [the shifted pair estimate](../short-relations/moments.md#1-two-nearby-times) all mixed factorial moments of degree two have the corresponding products of the means $`s,b,s`$ up to $`O(\theta)+o_\theta(1)`$. The proof there uses only the marked pair estimate and scales of the individual intervals. To verify the inputs here, pairs with $`H(v,w)=\max(v,w)/(v,w)\le NP^{\kappa/8}`$ have relative size $`o(1)`$ as in [Cap §1](../prime-window/cap.md#1-winners), decreasing $`\kappa`$ below $`.01`$. On the others $`\log(H(v,w)/N)\gg_\kappa\log P`$ and the labels have $`o(\log P)`$ different prime divisors. The same good-pair proof applies after the fixed rescaling by $`r`$.

For every cubic term of $`c(x+y)B(x,y)`$, apply [the weighted bound](triples.md) at fixed $`u`$, with $`K=120`$, $`C=1`$, $`R=2`$ and $`\epsilon=10^{-7}`$. The two types are subintervals of the hit at $`t`$, specified by the speed and the gcd of the numerator with the speed. They are disjoint, with at most one active interval per center. The triples are therefore at distinct centers. For any two fixed hits there are at most $`x+y-2`$ possible completions when the pair contributes, each of weight $`c(x+y)`$. For $`c(z+y)B(z,y)`$ apply exactly the same bound at $`t+u`$ with displacement $`-u`$. This uses no cubic estimate involving both the departing and arriving intervals.

The cubic coefficients on the two sides together sum to less than eight. Thus taking expectations in (2), the upper bound for the left side is obtained by substituting $`s,b,s`$ for factorial moments multiplicatively and allowing the error $`8\epsilon+O(\theta)+o_\theta(1)`$. This substitution gives exactly $`Q(b)`$. Consequently

```math
-24p_{N,r}(V)\le Q(b)+8\epsilon+O(\theta)+o_\theta(1).
```

Let $`\theta\downarrow0`$ after taking limits in $`P`$. This implies (1), and the endpoint refinement follows by taking $`\epsilon`$ arbitrarily small.

## 3. Finite checks

Run with Python 3.10 or later and assertions enabled. The checker uses only the standard library.

```sh
python3 -IB check_radius.py
```

[The checker](check_radius.py) tests (2) on 627,874 configurations, verifies the bound for the capped tail at its first argument and compares the two radius estimates by exact fractions.
