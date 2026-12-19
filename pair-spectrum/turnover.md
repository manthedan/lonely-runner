# Displacing shortened intervals

[Main results and proof index](README.md)

Use $`U=U_N`$ with at most $`N`$ distinct positive integer speeds, at uniform time modulo one. Assume almost coverage and

```math
\#\{(x,y)\in U^2:H(x,y)\le LN\}=o_L(N^2)
  \quad\text{for every fixed }L. \tag{1}
```

Here $`H(x,y)=\max(x,y)/\gcd(x,y)`$. Keep the interval of the least speed at each rational center. For each $`v`$ let $`\omega_v`$ be the fraction retained among its $`v`$ centers. A winning numerator is retained precisely when no divisor $`v/\gcd(v,w)`$ with $`w<v`$ in $`U`$ divides it.

## 1. Two choices of displacement

Take

```math
s=d=\frac7{20},\quad F(\tau)=\sum_{v\in U}\min(v\tau,2/N),
  \qquad F(\tau)=s,\qquad r_v=(1-Nv\tau/2)_+.
```

There is such a $`\tau\in[0,2/N]`$ eventually by continuity and the raw mean $`2|U|/N\ge1-o(1)`$. The common intervals at two times separated by $`\tau`$, measured from their midpoint, have phase half-width $`r_v/N`$. At a given center the retained common interval covers all discarded common intervals. Write $`Y`$ for the count of winning hits of these widths and put

```math
h=\mathbb E Y=\frac2N\sum_{v\in U}r_v\omega_v,\qquad
K=\frac2N\sum_{v\in U}r_v=\frac{2|U|}N-s\le2-s.
```

Then $`h\ge 1-s-o(1)`$ since the loss in winning length is at most the raw loss $`s`$. Also

```math
\Pr(Y=0)\le s^2/2+o(1). \tag{2}
```

Indeed apply the [last departure mesh](../positive-grid/basic.md#2-a-bound-on-the-probability-of-no-common-interval). That argument uses only almost coverage, (1) and the displacement at raw loss $`s`$. The event of no common raw interval equals the event here. For a mesh of $`J`$ equal increments of $`F`$ the bound after the small displacement smoothing is $`s^2(J+1)/(2J)`$ in upper limit, and $`J`$ is arbitrary.

Now displace the shortened intervals themselves. Their lengths are $`\ell_v=2r_v/(Nv)`$. Choose $`u_0\in(0,2/N)`$ with

```math
\sum_{v\in U} \omega_v v\min(u_0,\ell_v)=d
```

by $`h>d`$. Take $`u`$ uniform on $`[u_0,(1+\theta)u_0]`$ independently of time, with $`0<\theta<1`$. Let $`A,B,C`$ count individual retained shortened intervals covering respectively both times $`t,t+u`$, just $`t`$, just $`t+u`$. Count the real translates of all the intervals, so $`A+B,A+C`$ both have the law of $`Y`$. Write $`(n)_2=n(n-1)`$.

The first and second falling factorial moments of $`A,B,C`$, including the mixed products, agree with those of independent Poisson variables of means

```math
(h-d,d,d) \tag{3}
```

up to errors $`O(\theta)+o_\theta(1)`$. The assertion for first moments follows by the choice of $`u_0`$ and concavity. For the second moments use the [two-time pair calculation](../short-relations/moments.md#1-two-nearby-times) with the following details to account for arbitrarily small $`r_v`$.

For a pair $`x,y`$ let $`a\ge b`$ be the two **original** lengths $`2/(Nx),2/(Ny)`$. Only nonzero center differences occur for a pair in these moments, by the single election and disjoint alternatives for one interval.

* At $`a\ge u_0`$ the shortened overlap kernels are still supported in $`[-3a,3a]`$, with sup norm and variation $`O(b)`$. Thus the [marked pair estimate (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) has the same error after summation.
* At $`a<u_0`$ both intersections defining $`A`$ are empty and the two differences on each label use its whole shortened interval. For two identical types the preceding support and variation bounds apply. For the opposite types average the displacement first. The kernel for one orientation is supported in $`[0,3u_0]`$, with sup norm and variation $`O(ab/(\theta u_0))`$ since the original overlap integral before averaging is at most $`ab`$. In the prefix bound (7) of the marked estimate take $`3u_0\operatorname{lcm}(x,y)`$, greater than $`H(x,y)/N`$ since $`a`$ is the original larger length. Partial summation gives the same error as there, including the trivial $`O_\theta(N^{-2})`$ per exceptional pair and diagonal.

In both cases the main term is formed with the actual shortened lengths of the tested pieces and the original retention fractions. The cited calculation therefore gives the pair assertion after averaging the products of the conditional means and replacing them by the products from (3).

## 2. A surplus above the raw cube

Put $`T(n)=(n)_2\min(8,(n-2)_+)`$. We prove

```math
\mathbb E T(Y)\ \ge\
K^3+\max\{0.247,\ 0.01344+8\cdot0.0138 h^2,\
0.128+8\cdot0.00685 h^2\}-o(1). \tag{4}
```

In particular a score giving $`\min(1,8/(Y-2))`$ to each ordered triple of distinct winning hits when $`Y\ge3`$ suffices. It has pointwise cap eight on the sum over completions of any pair.

For nonnegative integers $`a,b,c`$ put $`j=a+b`$, $`k=a+c`$ and

```math
L=\left(1,a,\frac{b+c}{2},(a)_2,\frac{(b)_2+(c)_2}{2},
bc,\frac{a(b+c)}2,\frac{1_{j=0}+1_{k=0}}2\right).
```

Then

```math
\begin{aligned}
  \tfrac12(T(j)+T(k))&\ge V\cdot L,\\
  V&=(22,-22,-16,7,3,-6,16,-28)\\
  &\quad\text{or}\quad (52,-52,-44,19,15,-8,38,-60)/3.
\end{aligned} \tag{5}
```

For $`0\le a,b,c\le10`$ this is the [finite check](check_turnover.py). With indices starting at zero the increase of the slack upon incrementing $`b\ge10`$ is

```math
8(a+b)-V_2/2-V_4 b-V_5 c-V_6 a/2\ge0.
```

The same holds for $`c`$ by symmetry. For $`a\ge10`$ its increment is

```math
8(2a+b+c)-V_1-2V_3 a-V_6(b+c)/2\ge0.
```

Apply (5) at $`A,B,C`$, then take expectations using (2) and (3) and let $`\theta`$ tend to zero after $`N\to\infty`$. This bounds $`\mathbb E T(Y)-K^3`$ from below by

```math
V\cdot(1,h-d,d,(h-d)^2,d^2,d^2,(h-d)d,s^2/2)
  -(2-s)^3-o(1).
```

For $`h\le291/200`$ use the first row and above this value the second. For each proposed lower bound in (4) the difference is convex, positive at the split, with negative derivative there for the first row and positive for the second. The same finite check verifies these rational inequalities.

We may clip the scores to times with at most $`B`$ full winning hits for any sufficiently large fixed $`B`$, at cost tending to zero as $`B\to\infty`$. Indeed the uncut score sum is at most eight times the square of that full count, whose squares are uniformly integrable by [the distinct-center estimate](../ratio-root/unequal.md#1-statement).
