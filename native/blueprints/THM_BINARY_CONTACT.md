# [THM_BINARY_CONTACT](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [binary divisor profile]. Let $`V_n\subset[1,5n/2]`$, $`|V_n|\le n+o(n)`$, $`p_n(V_n)=o(1)`$, with weak profile $`f(x,r)`$ for position and profinite mark. Suppose for a.e. $`x`$, every $`j\ge0`$ and odd positive $`d`$,

```math
\mathbb E[f(x,r)\mid \nu_2(r)=j,\ d\mid r]
  =\mathbb E[f(x,r)\mid \nu_2(r)=j]=F_j(x). \tag{1}
```

Here all unconditioned laws are Haar. Then $`|V_n\triangle m[1,n]|=o(n)`$ for some $`m\in\{1,2\}`$ along this weak limit. In particular the result covers every profile factoring through the full $`2`$-adic mark, without a conductor bound.

Step 2 [uses THM_TWO_SIDED_NEAR_UNIT_SAT]. Suppose Case 1. Put $`R=F_0`$, $`S=\sum_{j\ge1}2^{-j}F_j`$. Then $`\int(R+S)\le2`$. Given any fixed valuation at 2, (1) gives the same average under every absolutely continuous odd-place distribution invariant under multiplication by units, independently of the uniform 2-component of that valuation. Indeed on finite quotients use inclusion-exclusion on divisibility classes and then approximate the density in $`L^1`$. Thus $`R=1`$ on a two-sided neighborhood of 2 by near-unit saturation. The set of odd near-units has positive measure since excluding primes up to $`P`$ leaves expected reciprocal loss at most $`\sum_{p>P}p^{-2}`$. Extend the functions by zero off the height interval.

Step 3 [midpoint return, uses THM_ALL_RAYS Steps 8–9]. We prove for $`I\subset(5/4,2)`$ an interval

```math
\int_I R+\int_0^{|I|/2} S\ \ge |I|/2. \tag{2}
```

For $`u,v\in I`$ take $`q=(u+v)/2`$, $`h=(u-v)/2`$. Use shear zero. Only $`u,v,q,|h|`$ can hit, since $`2q-|h|>5/2`$. Given primitive marks $`(a,b)`$ of $`(u,h)`$ the rows have marks $`a,a-2b,a-b,\pm b`$ respectively. Thus for almost every such input with $`f(u,a)<1`$, the sum of the three remaining probabilities is at least one by the four-ray alternative. The coordinates $`(q,h)`$ and $`(u,h)`$ are related by a unimodular map.

Step 4 [two odd classes]. Fix a large integer $`P`$ and keep the odd components of $`a`$ at primes below $`P`$ fixed at $`\alpha`$ sampled uniformly among units there. Put $`A=\prod_{3\le p<P,\ p\ {\mathrm{prime}}}p`$. Let $`a_2`$ be uniform in the class $`c=1`$ or $`3\bmod4`$ and the remaining components Haar, all independent. Write

```math
R_c^\alpha(x)=\mathbb E_a f(x,a),\qquad
R^\alpha=(R_1^\alpha+R_3^\alpha)/2.
```

Take $`b`$ independently, uniform in $`2 A^\ell\widehat{\mathbb Z}`$ with $`\ell\ge1`$. The probability of failure of primitivity, before restricting $`a`$ by any omission, is at most $`1/(P-1)`$. At every fixed $`a`$ as above, averaging the three terms of Step 3 over $`b`$ gives $`R_c^\alpha(v)`$ and $`R^\alpha(q)`$ up to independently vanishing translation errors, and exactly $`S(|h|)`$ by Step 2. Indeed the 2-components of $`a-2b,a-b`$ are uniform in $`c`$ and in the odd marks respectively. The high odd components are Haar since 2 is a unit there. The low odd components are uniform in the $`\ell`$-digit neighborhood of $`\alpha`$ at each prime. Their averages tend to the stated functions in $`L^1`$ of real positions and $`\alpha`$ by cylinder approximation. These averages are independent of the remaining components of $`a`$.

Step 5 [uses 3–4]. Put $`\delta=(P-1)^{-1/2}`$. Multiply the conditional comparison by $`1_{\{f(u,a)<1\}}`$, average and pass to an a.e. limit in $`\ell`$. The loss before division is at most $`1/(P-1)`$. Whenever $`R_c^\alpha(u)<1-\delta`$ the omission event has probability at least $`\delta`$, so

```math
1-R_c^\alpha(v)\le R^\alpha(q)+S(|h|)+\delta. \tag{3}
```

Take the essential hull $`J`$ inside $`I`$ of the set of such $`u`$. Approach its endpoints by good $`u`$ and integrate (3) over $`v\in J`$. As in THM_MIDPOINT_RETURN Step 2 the two midpoint terms sum to $`2\int_J R^\alpha`$ and the difference terms to $`4\int_0^{|J|/2} S`$. Outside $`J`$ one has $`R_c^\alpha\ge1-\delta`$. Thus, including an empty hull,

```math
\int_I(R_c^\alpha+R^\alpha)+2\int_0^{|I|/2} S\ge (1-\delta)|I|.
```

Average over both $`c`$ and $`\alpha`$, use Step 2 and let $`P\to\infty`$ to prove (2).

Step 6 [left endpoint]. Let $`a,b>0`$ be the maximal essential widths where $`R=1`$ immediately to the left and right of 2. If $`a<1/4`$ then $`b\le a`$. Otherwise take $`y=2-a`$ and $`2a<T<\min(a+b,y-5/4)`$. Approach $`y`$ from below by good omitted odd denominators $`q`$. More precisely $`R(q)<1`$ allows an odd mark $`z`$ with $`f(q,z)<1`$ and $`\prod_{p\mid z}(1-1/p)>0`$. In the unshifted test no higher multiple of $`q`$ fits. By THM_ALL_RAYS the other terms must sum to at least one. Average the input mark on the set primitive with $`z`$, separately on each parity. Its odd-prime distribution is the Haar restriction to units at primes dividing $`z`$. This law is unchanged by negation and adding $`kz`$, so Step 2 applies. Pass to $`y`$ by continuity of translations in $`L^1`$. For input position $`0<t<y/2`$ and each starting parity $`e`$,

```math
\sum_{j\in\mathbb Z} F_{[e+j]}(|t+jy|)\ge1,
```

where $`F_{[0]}=S`$ and $`F_{[1]}=R`$ here denote the even and odd averages. Summing and integrating gives $`\int(R+S)`$ on the left. For $`e=0,\ t<T`$ the term at $`j=1`$ equals one. Thus by (2) the surplus there is at least $`\int_0^T S+\int_{y-T}^yR\ge T/2`$. This gives $`2\ge y+T/2>2`$, impossible.

Step 7 [right endpoint, uses THM_RIGHT_CONTACT]. If $`b<1/4`$, then $`a\ge b`$. Choose the diagonal free odd $`q=2n+D`$ of THM_RIGHT_CONTACT Step 8 at this first right departure. Its conditioning hypothesis follows from Step 2. Then $`D/n\to b`$, $`J_q=o(n)`$ and $`\varphi(q)/q\to1`$. Take $`L=2D`$ in that theorem's (1). Since $`R=1`$ on $`(2-b,2+b)`$, the number $`M_q(2D)`$ of missing odd reflected labels is $`o(n)`$ by weak convergence. The ternary exceptions are at most $`\max(0,b-1/6)n+o(n)`$ since $`n-D\le h`$ and $`3h\le5n/2`$. Thus

```math
\tfrac12\int_0^{2b} S\le\max(0,b-1/6).
```

For $`0<x<1/4`$, the unshifted test with denominator in $`(5/2+2x,3)`$ and input $`x`$ has only $`x,2x`$. Their sum is at least one a.e. in the real and profinite input by THM_ALL_RAYS and the fused-ray union bound. Any input mark a.s. has a positive-measure set of primitive partners. Average at valuation $`j`$ to obtain $`F_j(x)+F_{j+1}(2x)\ge1`$. Integrate on $`(0,b)`$ and sum over odd $`j\ge1`$ with weights $`2^{-j-1}`$. The distinct pairs of valuations give

```math
\tfrac12\int_0^{2b} S\ge b/3>\max(0,b-1/6).
```

This proves $`b\ge1/4`$. Step 6 gives $`a\ge1/4`$ as well.

Step 8 [linear certificate]. Take $`m=28`$ and $`Z_{e,v}=m\int_{v/m}^{(v+1)/m}F_e`$ for $`0\le v<70`$, zero for later bins. Index $`e=5`$ now means the mean conditioned on $`\nu_2\ge5`$. Their weights are $`w_e=(16,8,4,2,1,1)/32`$. Thus $`Z_{0,v}=1`$ for $`49\le v<63`$, and $`0\le Z\le1`$. In each frame below, give the two basis columns independent uniform lifts of indicated residues $`a,b\bmod4`$ at 2, at least one odd. Multiply both lifts by the same independently sampled Haar $`2`$-adic unit. At all odd primes take the Haar pair conditioned primitive. For a signed coefficient pair $`(j,k)\ne(0,0)`$ its odd output has an absolutely continuous unit-invariant distribution. At 2 before the common unit rotation its output is Haar on

```math
ja+kb+4\gcd(j,k)\mathbb Z_2.
```

Here $`4\cdot2^{\nu_2(\gcd(j,k))}`$ always divides 32. The six valuation probabilities are therefore read modulo 32. The common unit rotation leaves these probabilities unchanged and makes the output uniform conditional on its exact valuation. By Step 2 this gives the six weights for averaging the row, even upon sign reversal. For every frame, the sum of all individual probabilities is at least one by THM_ALL_RAYS.

Step 9 [rows of binary_contact, $`0<t<1`$]. Enlarge lists by nonnegative terms as needed.

* Q takes $`x=(i+t)/m`$ as first input, $`K=2`$ if $`i<7`$, otherwise $`K=3`$ with $`i\le8`$. Use any good denominator in $`(5/2+Kx,K+1)`$, above $`K`$. At shear zero only $`jx,\ 1\le j\le K`$ fit, with pairs $`(j,0)`$.
* D takes $`5\le i<m,\ x=(i+t)/m`$ and the phase $`\beta`$ specified by numerator and denominator. As in THM_SCALAR_THREE Step 2, use columns $`(x,\beta/x)`$ and $`(\epsilon,(1+\epsilon\beta/x)/x)`$, then let $`\epsilon\to0`$. The list stabilizes off boundaries. No vertical term fits. Continuity of translations in $`L^1`$ gives the inequality with terms $`jx`$, counted separately for each $`(j,-n)`$ with $`1\le j\le\lfloor69/i\rfloor`$, $`|j\beta-n|<(i+1)/m`$. All $`n`$ here are in $`[0,j]`$. This uses only the sum bound, so two values of $`n`$ cause no issue.
* L takes $`q=(i+t)/m,\ h=(l+st)/m,\ 0<h<q,\ s=\pm4`$, in first-input order $`(h,q)`$. At shear zero, if $`1<q<2`$, use $`(0,1),(0,2)`$ and $`(1,k)`$ for $`-3\le k\le3`$. If $`5/2<q<3`$, use $`(j,k)`$ for $`1\le j\le2,\ -2\le k\le1`$. These include every possible row by $`|j|\le q,\ |jh+kq|\le5/2`$ modulo sign. Translate in $`h`$ through good lines and pass to the specified line by $`L^1`$ continuity since every slope is nonzero.

Step 10 [exact dual and conclusion]. Each row is integrated in $`t`$. An image with signed endpoints $`l/m,r/m`$ takes $`1/|r-l|`$ times each bin through which it passes, mapping a negative unit bin of index $`v`$ to $`-1-v`$. The last entries in binary_contact multiply the resulting inequalities. There are 19 Q, 53 D and 45+65 L with 1,139 terms, giving $`\sum c_{e,v} Z_{e,v}\ge21048039`$. Put $`d_{e,v}=c_{e,v}-10^6 w_e`$. The exact sum of $`d_{e,v}`$ on the forced bins plus the positive parts on all others is $`-489897193/70`$. Therefore

```math
\int (R+S)/2 \ge \frac{21048039+489897193/70}{28\cdot10^6}
  =\frac{1963259923}{1960000000}>1,
```

impossible. THM_CASE2_ALL_HEIGHT now gives the claimed alternative on every sublimit. The two grid profiles differ, so the same multiplier applies along the stated weak limit.
