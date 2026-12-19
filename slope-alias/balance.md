# Averaging the three losses in the alias count

[Main results and proof index](README.md)

We verify [the final exponent comparison](shape.md#4-exponent-comparison) with

```math
c=1/(2d),\qquad \theta=c-\epsilon/2.
```

## 1. The individual bounds

Use (8)–(10) of the shape argument including the new ordering $`b_1\le b_2\le b_3\le b_4`$. Write $`B_0`$ as $`B`$ in this comparison only, $`n=1-y`$, and

```math
q_i=n-b_i,\quad D_i=(e-q_i)_+,\qquad
e=1+\theta-4y-a-B.
```

Here $`0\le b_i\le B`$ for $`i\le3`$ and $`0\le D_i\le(c-3y-a)_+`$. Recall

```math
\begin{gathered}
\sum_{i=1}^3 b_i\le 2B,\qquad
E=2B+\alpha_4-\tfrac43\sum_{i=1}^3 b_i
  \ge b_4-\tfrac13\sum_{i=1}^3 b_i\ge0,\\
E+q_4\ge n-\tfrac23B\ge
  \tfrac{1-2c}3+\tfrac53 y+\tfrac23(a+e).
\end{gathered} \tag{1}
```

The first line uses $`\sum_{i=1}^4 b_i\le2B+\alpha_4`$ and $`\alpha_4\le b_4`$. The second uses the first line.

Let $`F_i`$ be $`e+3u-n+4b_i`$ less the maximum of the two expressions in [the count (2)](free.md), before the common allowance $`5d\rho+3\tau`$. The calculation there and $`u\ge\max(a,n-a)`$ give the following bounds according to which rank provides the maximum.

* In rank one,

```math
F_i\ge \min\{2u-n+4b_i+q_4,\ n/2\}-(d-1)D_i. \tag{2}
```

* In higher rank,

```math
F_i\ge
\begin{cases}
  q_i-(d-1)D_i=e-dD_i,&D_i>0,\\
  \max(e,2q_i-(d-1)e)\ge 2q_i/d,&D_i=0.
\end{cases} \tag{3}
```

Indeed the first-moment option leaves $`e+a+2\min(a,b_i)-dD_i`$, and for $`D_i=0`$ the alternative improves it by at least $`(2q_i-a-de)_+`$.

It suffices to prove

```math
3y+E+\tfrac13\sum_{i=1}^3 F_i\ge c. \tag{4}
```

Indeed the remaining exponent before the common allowance is then at least $`c-\theta=\epsilon/2`$.

## 2. When some $`D_i`$ is positive

In this case $`D_3>0`$ by the ordering. Also $`3y+a<c\le1/4`$, so $`2u-n\ge n-2a\ge1/2`$. Thus (2) always gives $`F_i\ge n/2-(d-1)D_i\ge c`$, using $`D_i\le c-3y`$.

Count by $`r`$ the positions with $`D_i>0`$ and $`b_i\ge n/2`$. At such a position either bound gives $`F_i\ge e-dD_i`$. Every other position has $`F_i\ge0`$. If $`r=0`$, all $`q_i>n/2`$ for $`i\le3`$. Then (3) gives $`F_i\ge c`$ when $`D_i>0`$, and $`F_i\ge n/d\ge c`$ otherwise. This proves (4) for that case.

Suppose $`r>0`$ and put $`\delta_0=D_3\le c`$. By (1),

```math
E\ge b_3-2B/3=B/3-\theta+3y+a+\delta_0.
```

For $`r=1,2`$ the left side of (4) is therefore at least

```math
B/3-\theta+6y+a+\delta_0 + r(e-d\delta_0)/3
  +\tfrac13\sum_{i\le3-r}F_i. \tag{5}
```

For $`r=1`$, (5) is at least

```math
\tfrac13-\tfrac{2c}3+(1-d/3)\delta_0
  +(F_1+F_2)/3.
```

When $`d\ge3`$ this is at least $`1/3-(d-1)c/3\ge c`$. When $`d=2`$, we need only $`F_1+F_2\ge1/4`$. If either bound (2) applies or either $`D_i`$ for $`i=1,2`$ is positive, that position gives $`F_i\ge c=1/4`$. Otherwise $`F_1+F_2\ge q_1+q_2`$. By (1),

```math
q_1+q_2\ge 2n-2B+b_3\ge 2+y-B-c\ge1-2c.
```

For $`r=2`$, use $`B=1+\theta-4y-a-e`$ and $`e\ge\delta_0`$ in (5) to get at least

```math
\tfrac13-\tfrac{2c}3+(4-2d)\delta_0/3+F_1/3
\ \ge\ \tfrac13-(2d-2)c/3+F_1/3.
```

Here $`b_1\le 2B-b_2-b_3\le2c-6y`$, so $`q_1\ge1/2`$. This gives $`F_1\ge c`$ by either (2) or (3), proving (4).

The case $`r=3`$ is impossible. It requires $`B\ge3n/4`$ by $`\sum_i b_i\le 2B`$, whereas summing the three positive $`D_i`$ and using the same inequality gives $`B<3\theta-9y`$.

## 3. When $`D_1=D_2=D_3=0`$

Now every $`F_i\ge0`$. In rank one we have $`3y+E+F_i\ge c`$ since $`2u\ge n`$ and (1) gives

```math
E+4b_i+q_4\ge(b_4-b_i)/3+4b_i+q_4\ge n/3.
```

For higher rank and $`d\ge4`$, (1) and (3) give

```math
E+F_i\ge 2(E+q_4)/d\ge 2(1-2c)/(3d)\ge c.
```

For $`d=3`$ they give

```math
E+F_i\ge E+q_4-e/2\ge(1-2c)/3\ge c,
```

by averaging the two alternatives inside the maximum in (3). This proves (4) for $`d\ge3`$.

Finally take $`d=2`$. If all three positions use (3), then

```math
\tfrac13\sum_i F_i\ge 2(n-2B/3)-e
  \ge 1/3+e/3\ge c.
```

Here the first inequality uses $`\sum_i b_i\le2B`$, and the second uses $`B=1+\theta-4y-a-e`$ and $`\theta\le1/4`$.

Otherwise some position uses (2). We may assume $`3y+E<c`$ and $`3y+E+F_i<c`$ for some position using (3), since otherwise (4) already holds. Then

```math
c> 3y+E+2q_4-e
\ \ge\ 1/3+19y/3+4a/3+e/3-E
```

by (1). Thus $`E>1/12+19y/3+4a/3`$, implying $`a<1/8`$. At the position using (2) we now have $`2u-n\ge n-2a\ge n/2`$, so $`F_i\ge n/2`$ there. Nonnegativity of the other two differences gives

```math
3y+E+\tfrac13\sum_iF_i\ge3y+E+n/6>1/4.
```

This proves (4) in all dimensions.

For comparison, the exponent ranges at $`a=y=B=b_4=0`$, $`u=1`$, $`e=1+\theta`$ give the third branch of the rank-one estimate in the shape argument with difference $`1/2-(d-1)\theta`$ in every slot. Thus $`\theta=1/(2d)`$ exhausts the gain in these particular inequalities.
