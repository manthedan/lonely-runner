# Three nearby times and a larger capped surplus

[Main results and proof index](README.md)

Suppose $`V=V_N`$ has at most $`N`$ distinct positive integer speeds, $`p_N(V)\to0`$ at radius $`1/N`$, and for each fixed $`L`$ there are $`o_L(N^2)`$ ordered pairs with $`H(v,w)\le LN`$. Here $`p_N`$ denotes uncovered probability and $`H`$ the larger speed divided by the pair gcd. These are the hypotheses of [the two-displacement estimate](../short-relations/moments.md). In particular they hold for polynomially bounded low-energy almost covers as in [the raw extraction](../triple-heights/central.md).

At each rational center retain the interval of its least speed. At uniform time $`t`$ write $`X`$ for the number of retained hits and $`Y`$ for the number discarded. Put $`M=\mathbb E X`$, $`W=\mathbb E(X+Y)=2|V|/N`$ and $`T(n)=n(n-1)\min((n-2)_+,8)`$.

**Proposition.** We have

```math
\mathbb E T(X)\ge
  6M^2-18M+20+\frac{13}{124}-o(1).
```

In particular the expected capped score on ordered triples of hits at three different centers satisfies

```math
\boxed{\displaystyle
  \mathbb E\big[T(X)+3Y(X-1)\min((X-2)_+,2)\big]
  \ge W^3+\frac{13}{124}-o(1).} \tag{1}
```

The score functions are the original ones in [the triple-height proof](../triple-heights/central.md). We improve the absolute constant by counting intervals at three equally spaced times.

## 1. Six types of hits

Let $`\ell_v=2/(Nv)`$ and let $`\alpha_v`$ be the fraction of centers of $`v`$ retained. The turnover

```math
S(u)=\sum_{v\in V}v\alpha_v\min(\ell_v,u)
```

increases continuously from zero to $`M\ge1-o(1)`$. Put $`r=19/62`$ and choose $`h`$ with $`S(2h)=r`$. Since $`S(2/N)=M>r`$ for large $`N`$, we have $`2h<2/N`$. Write $`s=S(h)`$, so $`r/2\le s\le r`$ by concavity. Average over $`u`$ uniform on $`[h,(1+\theta)h]`$, independently of $`t`$, with $`0<\theta<1`$ fixed.

The three times $`t,t+u,t+2u`$ are within $`4/N`$ of each other for large $`N`$, and each interval is of length at most $`2/N`$. An interval containing the first and last therefore contains the middle. Classify the retained intervals that hit at least once into the following six counts.

| Count | Times hit | Conditional mean up to $`O(\theta)`$ |
|---|---|---:|
| $`A`$ | all three | $`M-r`$ |
| $`B`$ | first and middle only | $`r-s`$ |
| $`C`$ | middle and last only | $`r-s`$ |
| $`D`$ | first only | $`s`$ |
| $`E`$ | middle only | $`2s-r`$ |
| $`F`$ | last only | $`s`$ |

Write $`m=(M-r,r-s,r-s,s,2s-r,s)`$. The means conditional on $`u`$ use exactly $`S(u),S(2u)`$ in place of $`s,r`$. For instance the expected number hitting all three equals $`M-S(2u)`$ and the expected number hitting two specified adjacent times is $`M-S(u)`$. This gives the table, since each turnover increases by at most a factor $`1+\theta`$ on its averaging interval.

**Pair calculation.** Up to $`O(\theta)+o_\theta(1)`$, the second falling factorial moments of these counts and their mixed second moments are the squares and pairwise products of the displayed means. Indeed use [the pair calculation for two times](../short-relations/moments.md#1-two-nearby-times) with the following modifications. The set tested at a single center is now a Boolean combination of three translates of its interval. For a pair of labels write $`a=\max(\ell_v,\ell_w)`$ and $`b=\min(\ell_v,\ell_w)`$.

* If $`a\ge h`$, the overlap kernel is supported on $`[-5a,5a]`$. Its sup norm and total variation are $`O(b)`$ since the two sets consist of a bounded number of intervals of total lengths at most their respective original lengths. The [scale-mass estimate (6)](../scale-mass/README.md) applies to each sign, with distinct centers as in the two-time argument. The integral of the overlap is the product of the two lengths.
* If $`a<h`$, each nonempty type is a single translated interval. Equal types use the original estimate. For different types their shift difference has absolute value $`j u`$, $`j=1`$ or $`2`$. Average the centered overlap over the shift interval $`[jh,(1+\theta)jh]`$. Its integral is $`ab`$, its sup norm at most $`ab/(\theta jh)`$ and its variation at most $`2ab/(\theta jh)`$ by the two endpoint translates. Its support after choosing the sign is contained in $`[0,5h]`$. Thus the same [prefix estimate (7)](../scale-mass/README.md) and partial summation as in the two-time proof apply with $`5h`$ in place of $`3h`$. Indeed $`5h`$ times the pair lcm lies between $`H(v,w)/N`$ and the lcm itself. The error from exceptional pairs remains $`o_\theta(1)`$, since the bound per pair is $`O_\theta(1/N^2)`$.

There are no same-center terms since the types are disjoint and only one interval per center was retained. This proves the pair calculation. In particular we may evaluate any fixed quadratic expression written in falling factorials by replacing these terms with products of means. We take $`N\to\infty`$ and then $`\theta\downarrow0`$.

## 2. An integer inequality

Use lower case letters for the counts and put

```math
l=a+b+d,\qquad n=a+b+c+e,\qquad p=a+c+f.
```

Write $`(x)_2=x(x-1)`$ and use the function $`J`$ with values

```math
(J(0),J(1),J(2),J(3),J(4))=(44,44,42,32,14),\qquad
J(x)=0\quad (x\ge5).
```

Define the quadratic polynomial

```math
\begin{aligned}
  Q={}&96-96a-54(b+c)-2(d+f)-56e\\
  &+31(a)_2+56a(b+c)+60ae+15\big((b)_2+(c)_2\big)\\
  &+16bc-8(bd+cf)+40(b+c)e-40(bf+cd)\\
  &-4\big((d)_2+(f)_2\big)-12(d+f)e-12df+20(e)_2.
\end{aligned}
```

For nonnegative integer inputs,

```math
4T(n)+J(l)+J(p)-2J(n)
\ \ge\ Q-96\mathbf1_{\min(l,n,p)=0}. \tag{2}
```

To see this, first suppose $`n\ge6`$ and increase any of $`a,b,c,e`$ by one. The gain on the left before the exceptional term is at least

```math
4(16n-6)-36=64n-60.
```

Indeed $`T(n+1)-T(n)=3n(n-1)`$ for $`n<10`$ and $`16n`$ from ten, while $`J`$ is decreasing with drops at most eighteen. The gain in $`Q`$ is at most $`62n-54`$ by the displayed coefficients. Thus the slack without the correction cannot decrease. If $`n>6`$, we may decrement some positive middle count while keeping each of $`l,p`$ that is positive still positive. At most one unit is protected by each singleton outer count. This also preserves any zero outer count. Hence reduction to $`n\le6`$ suffices.

If $`d>5`$ or $`f>5`$ we can reduce it to five. Increasing either from five does not change the left side and only decreases $`Q`$, with the exceptional status unchanged. This leaves $`7560`$ states. The [integer check](check_turnover.py) enumerates them with the following exact loop. For every $`a,b,c,e\in\{0,\ldots,6\}`$ of sum at most six and $`d,f\in\{0,\ldots,5\}`$, subtract $`Q`$ from the left side. Among the $`7206`$ states with all three totals positive the minimum is zero, attained thirty times. For the rest the minimum is $`-96`$. This proves (2).

## 3. Taking expectations

The three totals have the same law as $`X`$. Thus the $`J`$ terms cancel in expectation, and by the union bound the probability of a zero total is at most $`3p_N(V)=o(1)`$. From (2) and the pair calculation,

```math
\begin{aligned}
  \mathbb E T(X)&\ge6M^2-18M+20+G(M,r,s)-o(1),\\
  4G(M,r,s)&=
    7M^2-24M+16+44r-8s-10Mr+8Ms\\
  &\hspace{4em}{}-35r^2-12rs-6s^2.
\end{aligned}\tag{3}
```

The limit notation is uniform in the allowed $`s`$ and $`M`$ since they stay bounded. The right side is concave in $`s`$. For $`r=19/62`$ its endpoint values are

```math
\begin{aligned}
  G(M,r,r)&=\frac74\left(M-\frac{12+r}{7}\right)^2+\frac{13}{124},\\
  G(M,r,r/2)&=\frac74\left(M-\frac{12+3r}{7}\right)^2
    +\frac{13}{124}+\frac{171}{215264}.
\end{aligned}
```

This proves the first assertion. The [mixed calculation](../short-relations/moments.md#4-two-displacements) gives $`\mathbb E[Y(X-1)]=M(W-M)+o(1)`$, so the mixed score contributes at least $`6(M-1)(W-M)-o(1)`$. Finally

```math
6M^2-18M+20+6(M-1)(W-M)-W^3
  =(2-W)(W^2+2W+10-6M)\ge0
```

since $`M\le W\le2`$. This proves (1).
