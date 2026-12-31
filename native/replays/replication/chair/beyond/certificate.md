# Exact bounds for the last thirteen multipliers

This is the proof specification for [bounds.py](bounds.py), which uses integers and fractions throughout. It supplies the inequalities in [B](contacts.md). [Output](bounds.txt). A finite interval certificate covers all real positions, including the limit at zero. It is independent of any empirical race search.

## C1. Inbound and numerical bounds

The code sums (7) through $`g=100`$ and adds $`B/100`$, since the tail is bounded by $`B\sum_{g>100}g^{-2}`$. In order, the bounds for $`(A,B)=(1/3,1/2),(1/5,1/3),(1/7,1/3),(0,1/2),(0,1/3),(1/4,1/2)`$ are strictly less than $`172,148,194,446,298,243`$ thousandths. Function costs checks each use of the incoming charges against (5) separately. To enclose $`\log z`$ for $`z\ge1`$, remove a power of two, then on $`1\le w\le2`$ put $`r=(w-1)/(w+1)`$. Sum $`2\sum_{j=1,3,\ldots,19}r^j/j`$, with error between 0 and $`2r^{21}/(21(1-r^2))`$. All displayed terminating decimals stand for rationals.

## C2. A finite list suffices

For an odd $`t\ge5`$, use B5's notation $`s/t=u/v,\ a=2u/v,\ L=(2s-1)/t,\ U=(2s+1)/t`$. On the high indices the test is $`b_t<29/300`$. On low indices, after division of main terms by $`W_i`$, the price against which we test the outgoing loss is

```math
p_t y+\gamma_c G(y),\qquad 0\le y\le1/3.
```

This is concave since $`G''(y)=-2/(3y(1-y)^2)`$ inside. Its minimum is at least $`1/18`$ by the endpoint values, even at $`p_5=0.22`$. Thus an outgoing estimate of $`1/19`$ suffices for either test with room for the required $`1/2000`$ low-index penalty.

For both tests a crude bound from the whole width of every row is

```math
\sum_s\frac1{ut}
  \le\frac1t\sum_{v\mid t,\ v>1}(1+\log(v/2))
  \le\frac{2(1+\log(t/2))}{\sqrt t}.
```

Indeed for each v the available u are distinct and below $`v/2`$, and divisors pair. The last bound is decreasing and strictly below $`1/19`$ from $`2^{18}`$ on. Below that value function screen adds $`1+0.7\lfloor\log_2 v\rfloor`$ for each nontrivial divisor v, an upper bound since $`\log 2<0.7`$. This leaves 136 odd t, the last 1155. For all 136 it checks $`b_t<29/300`$ directly. For the low test put $`w_A=(U-\max(L,A))_+`$. A second upper bound on the loss ignoring the cap $`z<a x/(x-y)`$ and the lower restriction on x is

```math
\sum_s (2w_{1/2}+w_{1/3})/(6u).
```

Only $`5,7,9,11,13,15,21,25,27,33,35,39,45`$ remain at or above $`1/19`$.

## C3. Integrate a row exactly

Intersect $`(L,U)`$ first with $`(1/2,1)`$ using $`R=1`$, then separately with $`(1/3,1/2)`$ using $`R=1/3`$. For a nonempty result $`(b,c)`$ its relevant area in the x,z plane is

```math
I(y)=\int_b^c\left(\min\{R,yz/(z-a)\}-y/(1-a)\right)_+\,dz
```

where the minimum is R for $`z\le a`$. This is B5 by solving for x. At zero take $`R(\min(c,a)-b)_+`$, and for $`y\ge R(1-a)`$ take zero. Otherwise $`k=aR/(R-y)`$ separates the two upper bounds. The part up to k is $`(\min(c,k)-b)_+(R-y/(1-a))`$. If $`d=\max(k,b)<c`$, the rest is

```math
ay\left(\log((c-a)/(d-a))-(c-d)/(1-a)\right).
```

This is the function area, taking the upper endpoint of the logarithm enclosure.

## C4. No mesh assumption

On an entire closed subinterval $`[l,h]\subseteq[0,1/3]`$, the lower bound on the cost plus credit uses just the endpoints by concavity. For the outgoing area use

```math
M=\min\{R(c-b),I(h)+(c-b)(h-l)/(1-a)\}.
```

Indeed the upper x limit in C3 is nondecreasing in y. Moving the lower limit can lose at most the correction shown. In the two additional ranges of B7 use the smaller of M and

```math
\rho M+(1-\rho)(c-b)\,4h/3,
  \qquad \rho=0\ (c_i=0),\quad 1/3\ (c_i=1).
```

The second term bounds only $`x\le3y`$. Each area receives its B5 density coefficient, including the optional factor at 3. Function upper subtracts the lower endpoint bound on the cost plus credit from the sum of the upper bounds on the losses.

Function split starts with the whole interval for each of the two types at each of the thirteen t. It accepts only subintervals whose upper bound on the difference is at most $`-1/2000`$, bisecting all others. The 155 accepted subintervals form full covers by construction, maximum depth 10. The strict fail condition at depth 16 was never needed. This proves B8's inequalities. These checks certify the analytic inequalities given B's reductions. They cannot check the reductions themselves.
