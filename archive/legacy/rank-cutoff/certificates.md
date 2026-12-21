# Certificates and iteration

[Main results and proof index](README.md)

Use the [two groups](counts.md#1-two-times), and the seven certificates with all notation and normalization from [the coupled count inequalities](../coupled-mass/counts.md#1-using-a-certificate). We need stronger versions at integer points and on the continuous parameter rectangles. We give the details for the [exact check](check_rank.py), which imports the earlier polynomial, coefficient data and Bernstein interpolation routine.

## 1. Capping at integer points

Use caps $`c=9,9,9,8,9,9,8`$ in order, the same for both rows of each certificate. Then at nonnegative integers $`A,B,C,D,E,F`$ with positive endpoint totals, writing $`Z=(A,B,C,D,E,F)`$, we have

```math
2P_i(Z)+(-1)^{i+1}\big(\Psi(x,y)+\Psi(x',y')\big)
  \le \lambda_i\big(B_c(x)+B_c(x')\big). \tag{4}
```

Here $`x=A+B`$, $`x'=A+C`$, $`y=D+E`$, $`y'=D+F`$ and $`B_c`$ is the [capped cubic](counts.md#3-a-capped-cubic).

Interchange endpoints if necessary so $`C=B+r'`$ with $`r'\ge0`$. Write $`n=x'=A+B+r'`$. If $`n\le c+2`$ the original inequality applies directly. Otherwise clip just $`D,E,F`$ at 7. This leaves the table unchanged and it suffices to prove (4) on the clipped vector. Indeed [the forward difference check](../coupled-mass/counts.md#2-checking-all-integer-vectors) shows that $`2P_i`$ is nonincreasing in each of these three coordinates at values at least 7, since the original right side is independent of them.

With the last three coordinates fixed, set $`v=(A,B,r')`$, $`g(v)=2P_i(Z)`$ and $`g_0=g(0)`$. This is a polynomial of degree at most two by the mixed cubic condition. Put $`l_j=g(e_j)-g_0`$, $`Q_{jk}=g(e_j+e_k)-l_j-l_k-g_0`$, $`L_j=2l_j-Q_{jj}`$. Then

```math
2g(v)=2g_0+\sum_j L_jv_j+\sum_{j,k}Q_{jk}v_jv_k.
```

Write $`\Lambda=2\lambda_i c`$, $`h=(1,1,0)`$.

For $`x\ge18`$, both endpoint caps apply. Subtract twice the left side from twice the right. Since $`x=h\cdot v`$ and $`n=\sum_jv_j`$, the difference is bounded below by the average, with weights $`v_jv_k/n^2`$, of

```math
\big(\Lambda(1+h_jh_k)-Q_{jk}\big)n^2
  -\tfrac12\big(\Lambda(2+h_j+h_k)+L_j+L_k\big)n
  -2g_0-4\|\Psi\|_\infty.
```

The check uses $`n\ge18`$ and tests all six unordered index pairs with repetition.

For $`x<18`$ enumerate $`x`$ and $`A`$ with $`0\le A\le x`$, $`x+y>0`$, setting $`B=x-A`$. In the second table entry replace $`n`$ by 5 since $`n\ge c+3>5`$. The doubled difference now equals

```math
\Lambda(x+r')(x+r'-1)+2\lambda_i B_c(x)-2g(A,B,r')
  -2(-1)^{i+1}\big(\Psi(x,y)+\Psi(5,y')\big).
```

It is quadratic in $`r'\ge\max(0,c+3-x)`$. In both ranges every tested quadratic has nonnegative leading coefficient and nonnegative value and derivative at the lower endpoint, proving the inequality throughout.

## 2. The parameter gap

Use the two shifts specified in a certificate covering $`M,t`$. Its mean vectors $`\nu_i`$ are as in [the moment claim](counts.md#1-two-times). Put

```math
Q=\frac{P_1^\circ(\nu_1)+P_2^\circ(\nu_2)}
{\lambda_1+\lambda_2}-U,\qquad
U=(2-t)^3-6(m-1)(2-M).
```

Here $`P_i^\circ`$ replaces every falling factorial by the corresponding power. Taking expectations of (4), the moment identities give these power evaluations. The tables cancel between shifts since the endpoint laws agree, so

```math
U+Q\le \mathbb E B_c(X).
```

On the entire rectangle the [original parameter check](../coupled-mass/counts.md#3-checking-continuous-parameters) gives $`Q>0`$. For the row of [the iteration table](README.md#3-forcing-successive-shapes) corresponding to that rectangle we check

```math
Q+3(2-M)(1-t)^2>\frac c k G(t),\qquad
G(t)> e(1-t)^2,\qquad c\ge k. \tag{5}
```

The first inequality uses exactly the original tensor Bernstein comparison of separate degrees $`(2,3,3,3)`$ after the same parameter substitutions, subtracting the target before interpolation. The new terms have degrees at most $`(1,3,0,0)`$. The second uses degree three in $`t`$ alone. In each comparison every Bernstein coefficient of the difference is strictly positive. Rectangles 1 to 3 use the first row, rectangle 4 uses the second, and 5 to 7 use the third. Each group covers its full $`t`$ interval for $`3/2\le M\le2`$, including endpoints.

Combine (5) at $`r=1-t`$ with $`Q>0`$ at $`r=0`$ by linear interpolation in $`r`$. By [the capped estimate (3)](counts.md#3-a-capped-cubic),

```math
c z r_L+e r_H^2
  \ge Q+3(2-M)(1-t)r
  >\frac{c G(t)}{k(1-t)}(r_L+r_H).
```

Since $`r_H\le1-t`$, its term on the left is at most the corresponding term on the right. Thus $`r_L>0`$ and $`z>G(t)/(k(1-t))`$, proving (2) of the main text.

**Exceptional triples in the whole list.** In particular with no classes yet selected, $`t=0`$, $`c=k=9`$, and $`r=2\lim |S|/N`$. We have $`5/9<r<1`$ by the [structural mass bound](../coupled-mass/README.md#2-the-mass-bound) and sparse strictness. The [last observation of the capped proof](counts.md#3-a-capped-cubic) gives a lower limit for the expected weight of exceptional triples in classes of dimension at most 127 strictly greater than

```math
0.4898r-e r_H^2 \ \ge\ \max(0.48373\,r,0.4898r_L).
```

The weight is $`\min(1,9/(n-2))`$ at total occupancy $`n\ge3`$ including the sparse winners, in the limiting law of each fixed approximation. This statement concerns the individual finite presentations before exhausting the structural parts.

## 3. Counting the steps

On each interval $`I_j=[a_j,b_j]`$, the function

```math
f_j(t)=t+\frac{G_j(t)}{k_j(1-t)}
```

is increasing. Indeed three times the maximum absolute successive difference of the Bernstein coefficients of $`G_j`$, divided by the interval length, bounds $`|G_j'|`$ by less than $`2<k_j(1-b_j)`$. Given a current lower bound $`l\le t`$, take

```math
l' =10^{-8}\left\lfloor 10^8
\min_{j:\,l\le b_j} f_j(\max(l,a_j))\right\rfloor.
```

This bounds the next total from below regardless of the current interval, so long as the goal has not already been reached. Starting at zero the [exact replay](check_rank.py) gives $`347263/625000>5/9`$ after 18 steps.
