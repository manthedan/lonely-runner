# Certificate for the full terminal interval

This page explains [bounds_full.py](bounds_full.py) in full. It verifies the inequality in [D7](blueprint.md) over every real $`0\le y\le1`$ for every odd integer $`d\ge3`$. Its only import from a neighboring script is the rational logarithm enclosure in [C1](../beyond/certificate.md) and an explicit check that raises on failure. [Recorded results](bounds.txt).

## F1. Charge three kinds of loss

Use D5's notation. Let $`\alpha=1/2`$ when $`v`$ has a prime factor among 3,5,7, let $`\alpha=1/3`$ when v avoids these but has a prime factor through 113, and let $`\alpha=0`$ otherwise. Integrate each term only on the row's band $`L<z<U`$. Below, ignore empty intervals. An upper bound per row j is $`1/u`$ times

```math
\underbrace{ b_v\int_{1/2}^1 (C(z)-D)\,dz}_{\text{baseline on singles}}
  +\underbrace{\int_{\alpha}^{1/2} C(z)\,dz}_{\text{lower reserves}}
  +\underbrace{\int_{1/2}^{1-\alpha}D\,dz}_{\text{upper reserves on pairs}}.
```

Indeed the lower reserve is allowed on both kinds of cells. Above half the baseline applies only to singles, with a reserve only on pairs. The same attacking index cannot be an endpoint of any of these hits. At the endpoint of its own interval its only test is the central one already imposed in D4. We overcount losses by allowing the largest possible reserve regardless of what the attacked sites chose.

## F2. Two screens

Since $`b_v\ge1`$, on the upper half the single and pair terms together are bounded by $`b_v`$ per unit z before division by u. The lower half has density at most 1 and vanishes below $`\alpha`$. Function coarse uses this bound, i.e.

```math
\sum_j u^{-1}\Big(b_v(U-\max(L,1/2))_+
  +(\min(1/2,U)-\max(\alpha,L))_+\Big).
```

Since $`b_v\le35/16`$, a further upper bound on this expression is

```math
\frac{35}{8d}\sum_{v\mid d,\ v>1}(1+\log v)
  \le \frac{35}{4\sqrt d}(1+\log d).
```

For each v the positive integers u are distinct below v. The last bound is decreasing and below $`3/10`$ for $`d\ge2^{18}`$, whereas $`A_d>0.301`$ from d equal to 51 onwards. Below the cutoff, function screen replaces $`\log v`$ in the sum by 0.7 times the bit length of v. It retains all d below 51 and those with the rounded upper bound at least 0.3. This leaves 119 cases, the largest d equal to 945. The test against $`A_d-0.001`$ by coarse leaves just $`3,5,7,9,11`$.

## F3. All real positions

To bound the integral of C over $`[b,c]`$ put $`k=a/(1-y)`$. The area up to k is $`(1-y)(\min(c,k)-b)_+`$. If $`f=\max(b,k)<c`$, add $`ay\log((c-a)/(f-a))`$. Use zero at $`y=1`$ and $`(\min(c,a)-b)_+`$ at $`y=0`$. These are the formulas in length.

On a closed interval $`[\ell,r]`$ for y, bound this area at r plus $`(r-\ell)(c-b)`$ since only the cap $`1-y`$ can decrease as y increases. For the upper-half expression D has a nonpositive coefficient after combining terms. Its lower bound is $`\min(1-r,a\ell/(1-a))`$. If $`\ell\ge1-a`$, the single width vanishes identically and the pair width is bounded by $`1-\ell`$. This is the computation in upper. For the gain (10), $`B_d>0`$ by integration, so take $`A_d+B_d\ell`$ using the lower bounds on the logarithms.

Function certify starts with the full closed interval and bisects each piece until the upper bound on loss minus gain is $`\le-1/1000`$. Depth 15 would raise an explicit error. All 61 leaves pass, with maximum depth 8. This is a finite proof of the stated inequalities conditional on the geometric reduction. Neither floating-point sampling nor an unproved regularity hypothesis is involved.
