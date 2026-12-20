# Testing concentration by a shorter amplification

[Main results and proof index](README.md)

## 1. Correcting three arc centers

Let a family of equations (8) have labels in three roles, and in each role $`i`$ suppose

```math
tv=n_v+\alpha_i+e_v,\qquad
n_v\in\mathbb Z,\qquad |e_v|\le X^{-1}.
```

Use separate copies for all three roles of (8), even when the original lists coincide. Use one choice per label in each such role, and a representative $`t\in[0,1)`$. Here take $`Y=X^{1/50}`$ in (8), and require at least one starting pair $`x,y`$ from (2) with $`Y^{1-o(1)}`$ distinct opposite values $`|c|`$ among these equations. There are rationals $`r_i`$ with a common positive denominator $`T_0`$ such that

```math
\begin{aligned}
  T_0&\le Y^3 N^{o(1)},&
  |r_i-\alpha_i|&\le Y^3 X^{-1}N^{o(1)},\\
  f_v&=n_v+r_i,&
  af_x+bf_y+cf_z&=0
\end{aligned} \tag{10}
```

on every equation in the family.

First, suppose an integer assignment $`g_v`$ of polynomial size satisfies the same equations. Eliminating $`a`$ gives

```math
c\mid b(xg_y-yg_x).
```

At every pair with the stated number of distinct values $`|c|`$, we have

```math
xg_y=yg_x. \tag{11}
```

Otherwise $`|c|/(b,c)`$ is a divisor of a fixed nonzero polynomial integer. Since $`(b,c)\le N^{o(1)}`$ this allows only $`N^{o(1)}`$ values.

The coefficient rows must span dimension three. Otherwise a nonzero integer vector orthogonal to all rows has height at most $`Y^2 N^{o(1)}`$, by a cross product or a two-entry relation on a single row. Assign its three entries constantly to the respective roles. By (11) applied at one such pair and the height in (2), the first two entries vanish. A row then forces the third to vanish as well.

Each row $`(a,b,c)`$ applied to $`(\alpha_i)`$ differs from the integer $`-(a n_x+b n_y+c n_z)`$ by at most $`Y X^{-1}N^{o(1)}`$. Select three independent rows. Solve their equations with these integer right sides for $`(r_i)`$. Cramer's rule gives the denominator bound in (10), and the cofactors bounded by $`Y^2 N^{o(1)}`$ give the error there. All remaining rows applied to $`(r_i)`$ now differ from their respective right sides by at most $`Y^4 X^{-1} N^{o(1)}<1/T_0`$. Thus the equations hold exactly.

## 2. Counting angles

We prove (5) for any of the sets in [the cover](sets.md#1-a-cover-in-each-role). Suppose an angle $`t`$ gives the asserted concentration on a subset of size at least $`N/l`$ with $`l=N^{o(1)}`$. By [propagation](sets.md#2-propagation-through-the-core) there is a large restriction on which every role is represented. Use [amplification](amplification.md#2-statement-of-amplification) with $`Y=X^{1/50}`$. Take one equation for each of the guaranteed choices of $`|c|`$ at each starting pair. All labels are represented because they participate on that restriction.

Assign labels to individual arcs of length $`1/X`$ in each role, with subpower many choices of arc per role. Choose a triple of arcs keeping at least $`N^2 Y N^{-o(1)}`$ equations. Since there were at most $`Y N^{o(1)}`$ per starting pair, we have $`N^{2-o(1)}`$ distinct pairs still with $`Y^{1-o(1)}`$ different $`|c|`$ each, after reducing the threshold sufficiently slowly.

Use (10) and (11) with $`g_v=T_0 f_v`$. This is an integer assignment of polynomial size by (10) and $`f_v=t v+O(Y^3 X^{-1} N^{o(1)})`$. Thus at every one of these pairs there is a fraction

```math
r=f_x/x=f_y/y,\qquad
\operatorname{den}(r)\mid T_0(x,y),\qquad
|t-r|\le\frac{Y^3 N^{o(1)}}{X\max(x,y)}. \tag{12}
```

For a fixed pair allow every positive integer $`T_0\le Y^3 N^{o(1)}`$. The total measure in (12) is at most

```math
\ll \sum_{T_0\le Y^3 N^{o(1)}} T_0(x,y)
  \frac{Y^3 N^{o(1)}}{X\max(x,y)}
  \le N^{-1-\delta}X^{-1} Y^9 N^{o(1)}
```

by (2). This estimate allows $`T_0`$ to depend on the angle and the pair.

The subpower losses and the number of pairs in (12) can be taken uniformly over the angles with the given concentration. Indeed with any fixed positive exponent tolerance, if the assertion failed along a subsequence at chosen angles, apply the construction to that sequence. Its further subsequence with vanishing losses contradicts failure. Decrease the tolerance sufficiently slowly. Thus we may sum the last measure bound over $`O(N^2)`$ pairs and divide by $`N^{2-o(1)}`$, proving (5) since $`Y^9=X^{9/50}`$.

Finally, if a progression of length $`D=N^{1+o(1)}`$ and nonzero step $`q`$ captured $`N^{1-o(1)}`$ elements of one set, the angles with $`\|qt\|\le 1/(2DX)`$ would give the stated concentration. Their measure $`1/(DX)`$ contradicts (5) for the allowed $`\beta`$. This applies to arbitrary translates.

## 3. Sumsets at every positive power

We prove the growth assertion (5a). Take any $`U\subset A`$ with $`|U|=N^{1-o(1)}`$, and let $`m=\lfloor N^\eta\rfloor`$. Use (5) with $`X=N^\beta`$ for any $`0<\beta<\min(\delta/3,1/4,\eta/3)`$. If at angle $`t`$ no arc of length $`1/X`$ contains at least half of the images from $`U`$, then

```math
1-|F_U(t)|^2
  =\mathbb E_{v,w\in U}(1-\cos(2\pi t(v-w)))\gg X^{-2},
```

by taking the arc about $`tw`$ for each $`w`$ and using the uniform product law. Consequently

```math
\int |F_U(t)|^{2m}\,dt
  \le N^{-1-\delta}X^{-4/5}+\exp(-c_0 m/X^2)
  < N^{-1-\delta}
```

for some absolute $`c_0>0`$ and all large $`N`$.

The integral is the probability that two independent sums of $`m`$ uniform elements from $`U`$ are equal. Cauchy bounds it below by $`1/|mU|`$, proving (5a). If the progression assertion failed on some subsequence, take $`U`$ the intersection with such a progression of rank $`r`$ and size of intersection $`N^{1-o(1)}`$. Its $`m`$-fold sumset has size at most $`m^r N^{1+\delta/2}`$. Taking $`\eta<\delta/(2r+2)`$ gives a contradiction.
