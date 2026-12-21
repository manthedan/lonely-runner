# Two determinants on one structural progression

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We sharpen [the progression bound for conditional sparse pairs](../slope-digits/README.md#1-statement). In dimension two the upper exponent for a possible discrepancy decreases to $`113/50`$, and in dimension three to $`7/3`$. The argument first places a large set of rational ratios on a curve of bounded degree. Concentrating on one residue of that curve gives a second determinant enough divisibility to force a rational function of small degree.

## 1. Statement

Use [the integral reduction](../slope-standard/README.md#1-statement) for at most $`N`$ distinct positive integer speeds of additive energy $`o(N^3)`$. The question is whether in a joint limit the expected number of ordered pairs of winning hits at distinct centers, given the ordinary lattice observations, is the product of the two single means. Intervals may vary by label and the election of least speed at a center may take place in a containing list.

If this conditional formula fails, take the single linear factor, sublist, scale $`M`$ and common divisor $`G`$ given by that reduction. The dimension $`d`$ of the horizontal lattice is at least two, its determinant is $`1/N`$ and the reduced speeds on the sublist are comparable to $`M/G`$. Pass to limiting exponents

```math
M/G=N^{\mu+o(1)},\qquad \lambda_1=N^{-\sigma+o(1)},
```

where $`\lambda_1`$ is the shortest nonzero horizontal length.

**Theorem.** Such a failure requires

```math
\mu\le \max\left(\frac{113}{50},
  \frac{25-12\sigma}{9},\,3-2\sigma\right).
\tag{1}
```

In particular $`\mu\le113/50`$ for $`d=2`$ and $`\mu\le7/3`$ for $`d=3`$, since $`\sigma\ge1/d`$. This leaves an intermediate range of exponents open.

By [the earlier bound](../slope-digits/README.md#1-statement), in a counterexample to (1) we could assume

```math
\frac{113}{50}<\mu\le\frac{17}7,\qquad
\sigma>\max\left(\frac{3-\mu}{2},\frac{25-9\mu}{12}\right).
\tag{2}
```

## 2. The coefficient problem

We recall the reduction used in [the earlier proof §§2–4](../slope-digits/README.md#2-the-coefficient-problem). Two sparse roles have $`O(N)`$ distinct labels each of size $`N^{\mu+o(1)}`$. The third role consists of the structural labels of a fixed horizontal window. For each fixed positive integer $`k`$, its sums of $`k`$ labels are covered by at most $`N^{1-\sigma+o(1)}`$ progressions of lengths at most $`N^{\sigma+o(1)}`$ and the same positive polynomial-size step $`s`$, by [the shortest-vector construction](../slope-digits/step.md#4-lattice-windows). This uses the same step for all $`k`$.

It suffices to rule out the positive coefficient exponent problem from that proof, with $`(v,w),(v,s),(w,s)\le N^{o(1)}`$ on the retained sparse pairs. We give the parameter changes explicitly. The one-witness reduction and the two individual charges there require only $`\mu>2`$ for the short nonzero levels to cost $`o(1)`$. For central terms with bounded shortest relation height the sparse energy argument is unchanged. In the [subpower-height argument](../slope-digits/README.md#4-central-scores) all pair heights are at least $`N^{\mu-o(1)}`$, and the compensating real scale still gives $`m_*\ge\mu-o(1)`$ in the notation there. The second path comparison ends with $`2g+0.001+o(1)<m_*-0.1`$ since $`g=1+o(1)`$ and $`\mu>113/50`$. This leaves just the positive coefficient exponents $`0<\alpha\le1`$ as asserted. The passage back to the conditional formula is identical, using the same fixed completion cap and the same successive limits.

Use [repeated sums and the first part of the progression proof](../slope-digits/step.md#2-a-short-interval-in-a-progression) through its (4). This step uses $`\mu>2`$ so that two sums with the same structural label give the same rational coordinates. With $`k=\lfloor1/\alpha\rfloor`$ and $`\beta=k\alpha`$ we get

```math
1\ge\beta\ge\frac{k(\mu-1)}{k+1}\ge\frac{\mu-1}2.
```

For each of $`N^{2-o(1)}`$ sparse pairs $`v,w`$ there are at least $`N^{\beta-o(1)}`$ distinct structural sums $`z`$, with primitive integer relations

```math
av+bw=cz,\quad |a|,|b|\le N^{\beta+o(1)},\quad
c=N^{\beta+o(1)},\quad (c,w)\le N^{o(1)}. \tag{3}
```

All the $`c`$ at a pair are distinct. In particular $`(a,c)\mid w`$ by primitivity, so $`(a,c)\le N^{o(1)}`$.

## 3. Choosing an interval and two degrees

Write $`\eta=1-\beta`$ and choose

```math
D=\begin{cases}
  2 & \beta\le0.82,\\
  3 & 0.82<\beta\le0.89,\\
  4 & 0.89<\beta.
\end{cases}
```

There exists an exponent $`t`$ satisfying

```math
\begin{split}
&\eta<t<\min(\sigma,1/2),\\
&3(\mu-2\beta)^2>2\mu t+t^2,\\
&\left(2+\frac1D\right)\beta+Dt
  <\mu+(2D+1)(t-\eta).
\end{split} \tag{4}
```

Indeed take $`t`$ slightly above the maximum of $`\eta`$ and

```math
U=\frac{(2+1/D)\beta+(2D+1)\eta-\mu}{D+1}.
```

For $`D=2`$ we have $`U\le (25-9\mu)/12`$ by $`\beta\ge(\mu-1)/2`$. For $`D=3,4`$ the bound $`U<0.23`$ follows at the left endpoints with $`\mu=113/50`$, and $`\sigma>(3-\mu)/2\ge2/7`$. All these lower requirements are below $`1/2`$.

For the middle inequality in (4) it suffices to check $`\mu=113/50`$, since at fixed $`0\le t\le1/2`$ the difference of the two sides increases with $`\mu`$ in our range and $`U`$ decreases. At this value $`U\ge\eta`$ for $`D=2,3`$. Substituting $`t=U`$ gives a convex quadratic in $`\beta`$. On $`[0.63,0.82]`$ for $`D=2`$ and $`[0.82,0.89]`$ for $`D=3`$ it is decreasing, with minima greater than $`0.060`$ and $`0.006`$ respectively. On $`[0.89,1]`$ for $`D=4`$ it is increasing, with minimum greater than $`0.007`$. On that last interval $`t=\eta`$ also gives a positive difference, since wherever $`\eta>U`$ we have $`\eta<0.01`$. This proves (4).

Take $`t_1`$ strictly between $`\max(t,(3-\mu)/2)`$ and $`\min(\sigma,1/2)`$. Subdivide $`[t,t_1]`$ by a fixed mesh of gaps at most $`1/200`$. As in the [progression proof](../slope-digits/step.md#2-a-short-interval-in-a-progression), at each pair there is a nested family of intervals of positions in one progression. At every mesh exponent $`u`$ the interval has length at most $`\lceil N^u\rceil`$ and contains at least $`N^{u-\eta-o(1)}`$ chosen relations (3). Indeed start at $`t_1`$ by averaging over the $`N^{1-t_1+o(1)}`$ available intervals, and then subdivide successively downwards. Write $`z=z_0+sx`$, with integer $`x`$ measured from the start of the smallest interval, and $`y=a/c`$.

On that smallest interval the [two determinant estimates](curve.md) give

```math
y=P(x)/Q(x),\quad
\deg P\le D,\qquad 1\le\deg Q<D \tag{5}
```

on at least $`N^{t-\eta-o(1)}`$ entries, with coprime integral polynomials of polynomial height.

## 4. Returning to a fixed step

Use [the extending interpolation argument](../slope-digits/step.md#3-extending-the-interpolation), starting from (5). As there, set $`R=((z_0+sx)Q-vP)/w`$ and clear the coefficients jointly. The actual degree $`d_0=\max(\deg P,\deg R)`$ satisfies $`2\le d_0\le D`$. At every enlargement from $`u`$ to $`u'`$ the upper exponent for the integer divisible by $`w/(v,w)`$ is bounded by

```math
2\beta+d_0(\eta+u'-u)
  \le 2+(D-2)\eta+D/200 <113/50.
```

For $`D=3`$ use $`\eta<0.18`$, and for $`D=4`$ use $`\eta<0.11`$. Thus the identity extends up to the interval for $`t_1`$. Negative values of $`x`$ in the larger intervals do not affect any interpolation bound, which uses differences.

The same leading-coefficient comparison gives nonzero integers $`U',V',L'`$ for every pair with

```math
U'v+V'w=L's,\qquad |U'|,|V'|\le N^{A+o(1)},\quad |L'|\le N^{C+o(1)},
  \qquad A=2-\beta-2t_1,\quad C=A+t_1.
```

We have $`0<A<C<1`$ as $`t_1<1/2`$ and $`t_1>\eta`$. Also $`2A+2C-\mu<1`$ by $`6t_1>9-3\mu\ge7-4\beta-\mu`$. This contradicts the [fixed-step graph bound](../slope-digits/step.md#1-a-fixed-integer-right-hand-side) and proves (1).

## 5. Finite checks

Run [the arithmetic checks](check_patch.py) on Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_patch.py
```

The checks give the exact minima of the three quadratics in §3 at the displayed value of $`U`$. They test 360 mixed determinants, including 160 attaining the stated power of the reduced modulus exactly, and 240 determinants on regular residue classes of two curves. The latter all attain the additional prime order in the proof. The checks illustrate the finite identities. The argument above gives the asymptotic bounds.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
