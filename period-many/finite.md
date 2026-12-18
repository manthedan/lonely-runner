# A fixed number of separated groups

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, with $`C`$ fixed. A hit means $`\|vt\|\le1/N`$ at uniform $`t\in\mathbb T`$, and $`p_N(V)`$ is the probability of no hit. Suppose $`p_N(V)\to0`$ and all but $`o(N)`$ speeds partition into at most $`k`$ lists $`W_i`$, with $`k`$ fixed. Let $`B_i=\max W_i`$. Suppose there are rationals $`r_i`$ with denominators $`s_i`$ such that

```math
\max_{v\in W_i}\operatorname{den}(v r_i)\le N^{o(1)},\qquad
\operatorname{lcm}(s_i,s_j)\ge N^{1-o(1)}\min(B_i,B_j)
  \quad(i\ne j). \tag{1}
```

Then

```math
\min_i p_N(W_i)\to0. \tag{2}
```

Every $`s_i`$ is polynomially bounded since it divides $`v\operatorname{den}(vr_i)`$ on any speed in the group. One may allow $`\sum_{i,v\in W_i}\log\operatorname{den}(vr_i)=o(N\log N)`$ in place of the uniform bound, by deleting $`o(N)`$ speeds first.

The proof combines mixed moments of degree three with a conditional cubic inequality.

## 1. Moments

Within each list $`W_i`$ retain just the longest interval at every center. Let $`C_i`$ count these intervals, $`Y_i=\mathbf1_{C_i>0}`$ and $`E_i=C_i-Y_i`$. Use limiting notation

```math
m_i=\int C_i,\qquad e_i=\int E_i,\qquad u_i=2|W_i|/N.
```

All identities and inequalities between moments below are in a subsequential limit. The proof will show boundedness of every integral used, so we may take joint limits. In particular

```math
m_i\le u_i,\qquad
\sum_i u_i\le2,\qquad
e_i\le u_i^2/2. \tag{3}
```

Indeed $`E_i\le C_i(C_i-1)/2`$. Distinct retained centers from a fixed pair of speeds contribute at most $`4/N^2`$ to the ordered pair sum, by the nonzero-displacement estimate in [the two-direction calculation §4](../period-two/two.md#4-low-order-test-functions) with the original radii. There is also a uniform second moment bound on every $`C_i`$.

We need the following rule. For distinct indices $`i,j,k`$, take $`T_i,T_j`$ each equal to the count or the hit or miss indicator of its indexed list, with at least one of them an indicator. One may also take either to be constant one. Then

```math
\int T_i T_j C_k = m_k \int T_i T_j. \tag{4}
```

We allow missing factors when there are fewer than three lists. To prove this, recall [the polynomial estimate for one or two tests](pruning.md#1-a-mixed-estimate). Use only the indicated two or three groups there and take $`u=0`$, so the outside count is $`C_k`$. For polynomials $`P_i,P_j`$ satisfying (3) there,

```math
\int P_i P_j C_k=m_k\int P_i P_j+o(1). \tag{5}
```

Here $`m_k`$ may denote the varying mean before taking limits. Either polynomial may be constant one.

This extends to arbitrary bounded functions $`T_i,T_j`$ of their respective counts. By [the logarithmic moment estimate](../period-two/spectral.md#1-a-logarithmic-moment) and linear variation bound, [the approximation and replacement](pruning.md#2-replacing-the-tests) apply to any such function. Indeed a bounded function changes by at most twice its bound times the absolute change in the integer count. For $`P_i`$ given by this approximation, one has

```math
\int |P_i-T_i|^2 C_k=o(1). \tag{6}
```

For precision, the one-factor assertion of (5) passes to $`|T_i|^2`$ by ordinary $`L^2`$ approximation and $`\|C_k\|_2=O(1)`$. It holds also for $`|P_i|^2`$ by (3) there. The difference of the corresponding integrals is $`o(1)`$, and $`\int(P_i-T_i)\overline{T_i} C_k=o(1)`$ by ordinary Cauchy. This gives (6), so weighted Cauchy permits both replacements.

Finally (5) for truncated counts permits one of the bounded factors to be replaced by the full count. Indeed for fixed $`K`$, using the ordinary two-count spectral bound,

```math
\int (C_j-K)_+ C_k
  =\int C_j C_k-\int\min(C_j,K) C_k
  \le O(1/K)+o_K(1)
```

by the uniform second moment. This proves (4) as stated.

## 2. The limiting inequalities

Suppose on some subsequence all $`\int(1-Y_i)`$ stay positive in the limit. Delete lists of size $`o(N)`$ first, and take subsequences so that all remaining $`u_i>0`$ and each needed integral has a limit. Delete also every list with limiting $`m_i=0`$ at cost $`o(1)`$ in coverage. We work with the remaining lists and their raw masses.

Put $`M=\sum_i m_i`$. Since no individual group almost covers along a subsequence, [the result for a dominant group or pair](pruning.md) gives

```math
u_i\le1-\kappa,\qquad u_i+u_j\le1-\kappa
  \quad(i\ne j). \tag{7}
```

Indeed if a limiting raw mass of one or two groups exceeded $`1-\kappa`$, the complement would have at most $`(1/2+\kappa)N`$ speeds for large $`N`$. Thus every $`m_i<1`$ and every pair has $`m_i+m_j<1`$.

Write $`d=2-M`$ and $`d_i=u_i-m_i`$. In addition to (3), we have

```math
\sum_i d_i\le d,\qquad
e_i\le \frac{m_i^2}2+\frac{1+m_i}2 d_i. \tag{8}
```

## 3. No mass exceeds one half

First suppose $`m_i\le1/2`$ for every $`i`$. Write $`S_j=\sum_i m_i^j`$ and $`n=\sum_i Y_i`$. Since $`n`$ is integer, the polynomial

```math
P(n)=(1-n)(n-3)(n-4)/12
```

is nonpositive whenever $`n\ge1`$. Thus its limiting mean is nonpositive. Expanding in falling factorials $`(n)_j`$, we have

```math
P(n)=1-n+(5(n)_2-(n)_3)/12.
```

By (4),

```math
\int (n)_3\le\sum_{i\ne j}(M-m_i-m_j)\int Y_i Y_j,
  \qquad \int Y_iY_j\ge m_i m_j-m_i e_j-m_j e_i.
```

For the second inequality use $`Y_iY_j\ge C_iC_j-C_iE_j-E_iC_j`$. The coefficients left on pairs after the first inequality are nonnegative. Consequently

```math
\begin{aligned}
  12\int P(n)&\ge 12-12M+5(M^2-S_2)-(M^3-3MS_2+2S_3)+2\sum_i L_i e_i,\\
  L_i&=6-(5-M)(M-m_i)-m_i(M-m_i)-(S_2-m_i^2)\\
  &=d+d^2+(1+2d)m_i+2m_i^2-S_2.
\end{aligned}\tag{9}
```

The part independent of the $`e_i`$ in (9) equals

```math
S_2-2S_3 + d(4-3S_2-d+d^2).
```

Since $`S_2\le M/2=1-d/2`$, for the negative coefficients we have

```math
(-L_i)_+\le 1-m_i-2m_i^2,\qquad
(1+m_i)(-L_i)_+\le1.
```

Moreover the sharper bound

```math
(-L_i)_+\le 1-2m_i
```

holds. Indeed fixing $`m_i=x`$, the other masses are at most $`1/2`$ and sum to at most $`2-x`$. Concentrating their squares gives

```math
S_2\le x^2+3/4+(1/2-x)^2=1-x+2x^2.
```

This follows by repeatedly moving mass between two entries strictly inside $`[0,1/2]`$ to increase the sum of squares until one of them reaches an endpoint. At $`d=0`$ equality would require two entries of size $`1/2`$, already excluded in §2.

By (8) the possible negative contribution of the $`e_i`$ in (9) is therefore at most

```math
\sum_i m_i^2(1-2m_i)+\sum_i d_i\le S_2-2S_3+d.
```

This is strictly smaller than the available bound if $`d>0`$, since $`4-3S_2-d+d^2\ge1+d/2+d^2`$. For $`d=0`$ at least one $`i`$ has $`0<m_i<1/2`$, because two masses equal to $`1/2`$ were excluded and the total mass is two. The strict concentration bound gives $`(-L_i)_+<1-2m_i`$ at this $`i`$, so the upper estimate is again strictly smaller. This proves the contradiction in the first case.

## 4. A larger mass

Suppose the largest mass is $`m_1=1-r`$ with $`0<r<1/2`$. Write $`\lambda=\sum_{i>1}m_i=1+r-d`$ and $`a_i=m_i`$ for $`i>1`$. By (7), $`a_i\le r`$. From now on sums with indices $`i,j`$ are over these remaining groups. Write

```math
v=\sum a_i^2,\quad w=\sum a_i^3,\quad
D=r(1+r)-v,\quad J=\sum a_i^2(r-a_i).
```

Thus $`D,J\ge0`$. Let $`A=1-Y_1`$, $`p=\int A\ge r`$ and $`n=\sum_{i>1}Y_i`$.

Choose an integer $`k\ge3`$, using $`k`$ here only as a polynomial parameter. Put $`H=k(k+1)`$. Consider

```math
P=A(1-n)(n-k)(n-k-1)-(1-A)n(n-2)(n-3).
```

This is nonpositive unless $`A=1`$ and $`n=0`$, so $`\int P\le0`$ in the limit. In falling factorials,

```math
P=A\big(H(1-n)+(2k-1)(n)_2\big)
  +(1-A)\big(-2n+2(n)_2\big)-(n)_3.
```

The same cubic term occurs on both events.

For $`B=A`$ or $`1-A`$ put $`e_{i,B}=\int B E_i`$. By (4), for $`i\ne j`$,

```math
\int B Y_i = a_i\int B-e_{i,B},\qquad
\int B Y_i Y_j\ge a_i a_j\int B-a_j e_{i,B}-a_i e_{j,B}.
```

Indeed use $`Y_i Y_j\ge C_iC_j-E_i C_j-C_i E_j`$ and apply (4) with $`B`$ as the bounded factor. Also $`e_{i,A}\ge r e_i`$ by $`Y_1\le C_1`$ and (4).

As in §3 bound $`\int(n)_3`$ by $`\sum_{i\ne j}(\lambda-a_i-a_j)\int Y_iY_j`$. The resulting coefficients of $`B Y_i Y_j`$ are positive since $`\lambda\le3/2`$. On applying the preceding lower bounds for pairs, the contribution independent of excesses to the lower bound for $`\int P`$ is

```math
G(p,\lambda)=pH(1-\lambda)-2(1-p)\lambda
  +[2+(2k-3)p] (\lambda^2-v)-(\lambda^3-3\lambda v+2w).
```

The coefficient of $`e_{i,A}`$ is

```math
H-2(2k-1)(\lambda-a_i)+2((\lambda-a_i)^2-v+a_i^2),
```

while for $`e_{i,1-A}`$ replace $`H`$ by $`2`$ and $`2k-1`$ by $`2`$. Their difference $`H-2-2(2k-3)(\lambda-a_i)`$ is positive for $`k\ge3`$, since $`\lambda\le3/2`$. Hence

```math
\begin{aligned}
  \int P&\ge G(p,\lambda)+\sum_i L_i e_i,\\
  L_i&=rH+2(1-r)-2K(\lambda-a_i)
    +2((\lambda-a_i)^2-v+a_i^2),\qquad K=2+(2k-3)r.
\end{aligned}\tag{10}
```

## 5. Checking the conditional bound

Choose $`k`$ by the following rules.
* For $`r<1/3`$ take $`k=\lceil1/r\rceil`$.
* For $`1/3\le r<1/2`$ take $`k=3`$ if $`D\le3r-1`$, and $`k=4`$ otherwise.

For all these choices $`G(p,\lambda)\ge G(r,\lambda)`$. Indeed its derivative with respect to $`p`$ is at least

```math
H(1-\lambda)+2\lambda+(2k-3)\lambda(\lambda-r)
```

by $`v\le r\lambda`$. This decreases in $`\lambda\le1+r`$ since $`-H+2+(2k-3)(2+r)<0`$. At $`\lambda=1+r`$ it equals

```math
2k-1-(k^2-k+1)r>0.
```

For $`k=3`$ use $`r\le1/2`$, and for $`k\ge4`$ use $`r\le1/(k-2)`$.

With $`v,w`$ held fixed,

```math
-\partial_\lambda G(r,\lambda)
  =rH+2(1-r)-2K\lambda+3(\lambda^2-v)
  \ge rH+2(1-r)-K^2/3-3r(1+r)\ge2/3.
```

The last lower bound follows from concavity in $`r\in[0,1/2]`$ and evaluation at the two endpoints, using $`k\ge3`$.

Consequently $`G(p,\lambda)\ge G(r,1+r)+2d/3`$. Substituting $`v=r(1+r)-D`$ and $`w=rv-J`$ gives

```math
G(r,1+r)=-(kr-1)((k-1)r-1)+((2k-4)r-1)D+2J\ge2J. \tag{11}
```

Indeed for $`k=\lceil1/r\rceil\ge4`$ both terms preceding $`2J`$ are nonnegative. For $`k=3`$ their sum is $`(1-2r)(3r-1-D)`$, and for the remaining choice $`k=4`$ their sum is $`(4r-1)(D-(3r-1))`$.

The coefficients $`L_i`$ in (10) are smallest at $`\lambda=1+r`$ for fixed $`v`$, since $`2K\ge4(1+r)`$. At that endpoint we find

```math
L_i\ge r(k-1)(k-2)-[2(2k-3)r+4a_i] (r-a_i)+2D. \tag{12}
```

When $`k\ge4`$ the product being subtracted is at most $`2(2k-3)r^2`$, since it decreases with $`a_i\ge0`$. Thus $`L_i>0`$. For $`k=3`$ use $`2r\ge(2+4a_i)(r-a_i)`$ to see

```math
L_i\ge -(6r-2)(r-a_i)\ge -(r-a_i).
```

By (8), the negative part of the sum in (10) costs at most

```math
\sum_i(r-a_i)(a_i^2/2+d_i)\le J/2+d/2.
```

Combined with (11), this contradicts $`\int P\le0`$ unless $`d=J=0`$. In that case each $`a_i=r`$ since each $`a_i`$ is positive. Then $`m_1+a_i=1`$, impossible by (7). This proves (2).
