# Comparing the conditional third moment

[Main results and proof index](README.md)

Use the [weighted counts](weights.md). Put

```math
G=\mathbb E[(X)_3-\tfrac12 1_{\{X+T=2\}}\mid Z]-m^3.
```

To bound this quantity we single out the line with the highest conditional probability. The conditioning also fixes the total weights $`H,L`$. A linear expression in $`H,L`$ and the quantities $`Q_H,Q_L,Q_{HL},D`$ then integrates directly using the weighted formulas.

## 1. Price vectors

The file [prices.txt](prices.txt) contains lines

```math
i,\quad j,\quad k,\quad 10^5(a,b,c,e,f,g,h).
```

Choose a line covering the fixed parameters

```math
i/40\le d\le(i+1)/40,\qquad j/128\le u\le k/128.
```

These rectangles cover $`[0,1/4]\times[0,1]`$. In every line $`e,f<0`$, $`g,h\ge0`$ and $`4ef>g^2`$. We will prove

```math
G\ge a+bH+cL+e Q_H+f Q_L+g Q_{HL}+h D. \tag{4}
```

Here is how (4) finishes the proof. Set $`d_+=(i+1)/40`$. On taking expectations and using (3) of [the thinning calculation](weights.md#2-thinning) we get

```math
\begin{aligned}
  \mathbb E(X)_3-m^3
  &\ge a+bu+cv+eu^2+fv^2+guv+h(\tau-R)/2+1/64\\
  &> \Delta\big(3+3d_+^2+3(1+d_+)\Delta+\Delta^2\big)+3/2000.
\end{aligned}
```

The first line uses $`\Pr(X+T=2)\ge1/32`$. The second is checked at the vertices of the polygon

```math
j/128\le u\le k/128,\qquad \max(5/9+i/40,u)\le\tau\le1.
```

This suffices by concavity of the difference in $`(u,\tau)`$ with $`v=\tau-u`$ and $`\Delta=1-\tau`$. Indeed $`4ef>g^2`$ gives the quadratic part and the subtracted polynomial in $`\Delta`$ is convex there. The result contradicts [the sparse upper bound](README.md#3-proof).

## 2. Large conditional mean

First suppose $`s\ge S=3/2+i/40`$. The inequality $`x(x-2)(x-3)\ge0`$ for nonnegative integers and the conditional sparse moments give

```math
G\ge -m(1+d^2)-1/2.
```

Since $`s\ge3/2`$, (3) gives $`D\le s-3/5`$. Thus (4) follows from the following quadratic comparison on $`H,L\ge0`$, $`H+L\ge S`$,

```math
\begin{aligned}
  a+bH+cL+e(H^2-H)_++f(L^2-RL)_++gHL+h(H+L-3/5)\\
  \le -(1+d_+)(1+d_+^2)-1/2.
\end{aligned} \tag{5}
```

The check splits the region at $`H=1`$ and $`L=R`$. Outside the piece $`H\ge1,L\ge R`$ the left side is affine in at least one argument, so it suffices to check boundaries. On that last piece use the boundaries and the stationary point if it belongs to the piece. The quadratic part there is negative definite. Details are in [the first check](checks.md#1-integer-and-quadratic-comparisons).

## 3. The highest probability

It remains to prove (4) for $`s<S`$. Use the variables

```math
p=p_1,\quad B=B_1,\quad Y=T-B,\quad r=\sum_{i>1}p_i,\quad
A=\sum_{i>1}p_i^2,\quad C=\sum_{i>1}p_i^3.
```

The order on the probabilities gives

```math
0\le p\le1,\quad 0\le r\le3/2-p,\quad
0\le A\le r\min(p,r),\qquad C\le A\min(p,r). \tag{6}
```

Indeed $`p+r=s-d<3/2`$. In particular at most one probability exceeds $`R=3/4`$. Thus, writing $`z=r+d`$,

```math
\begin{aligned}
  H&=p(4p-3)_+,& L&=p+z-H,\\
  Q_H&=0,& Q_{HL}&=Hz,\\
  q&=z^2+2pz-A,& Q_L&=q-2Hz,\qquad D\le q/2.
\end{aligned}
```

The last bound uses the first upper bound in (3). Consequently it suffices to show

```math
G\ge a+bH+cL+f(q-2Hz)+gHz+hq/2. \tag{7}
```

For integers $`x,y\ge0`$ and $`b_0\in\{0,1\}`$ define the vector

```math
\begin{aligned}
  V(x,y,b_0)=\big(&1,x,(x)_2,y,xy,(x)_2y,(y)_2,x(y)_2,(y)_3,\\
  &b_0,b_0x,b_0(x)_2,b_0y,b_0xy,b_0(y)_2\big).
\end{aligned}
```

Each line of [rows.txt](rows.txt) gives 15 numerators and a common positive denominator for a row vector $`w`$. In each row the ninth entry is nonpositive. The integer check proves whenever $`n=x+y+b_0\ge1`$ that

```math
(x)_3-\tfrac12 1_{\{n=2\}}\ge w\cdot V(x,y,b_0).
\tag{8}
```

For $`(x,y,b_0)=(X,Y,B)`$ its conditional vector of expectations given $`Z`$ is

```math
\begin{aligned}
  V_*=\big(&1,m,m^2,r,mr,m^2r,r^2-A,m(r^2-A),r^3-3rA+2C,\\
  &p,pm,pm^2,pr,pmr,p(r^2-A)\big).
\end{aligned}
```

The sixth entry uses the difference of the two identities (1), and the twelfth uses the second of (1). The other entries use just the conditional moments in [the line law](../line-probabilities/README.md#2-the-law). All these moments are finite conditionally almost surely by increasing sums, since $`\sum_i p_i`$ is finite almost surely. No unconditional third moment of $`T`$ is required.

Replace $`C`$ by $`A\min(p,r)`$ to obtain $`\widehat V_*`$. The sign of the ninth entry gives

```math
G\ge \max_w w\cdot\widehat V_*-m^3.
```

The [local polynomial check](checks.md#2-local-polynomial-comparisons) proves that this last expression dominates the right side of (7) throughout (6), for every price vector in the appropriate $`d`$ range. It checks both endpoints of the range of $`A`$ with the same convex combination of at most two integer rows. This gives (7) by linear interpolation, proving (4).
