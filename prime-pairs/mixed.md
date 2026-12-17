# A common bound for cofactors across different heights

[Main results and proof index](README.md)

Use the [one-prime theorem](../high-primes/main.md), [iteration](../prime-cells/iteration.md), [prime exclusion](../prime-cells/prime.md), and [full-exponent prediction](zero.md). All uses of specification below are on a further large family, possibly on a subsequence. There are no raw-hit assumptions.

**Theorem.** Outside negligible weight at $`\mu>5/2+\delta`$, for every fixed $`x,y,p`$ with $`p=p_c`$ there exist two positive integers $`T_a,T_b`$ depending only on $`x,y,p`$ such that

```math
pT_a,\ pT_b\le N^{1+o(1)},\qquad
  \frac{s_a}{(s_a,T_a)},\ \frac{s_b}{(s_b,T_b)}\le N^{o(1)}.
```

Thus up to subpower factors all the cofactors in either role at these settings divide a common integer of size at most $`N^{1+o(1)}/p`$. In particular the statement permits the relation height and the opposite cofactor exponent to vary among the completions, including $`[s_c]=0`$. The other permutations hold simultaneously. The two common integers can be different.

## 1. Tuples and projections

We prove the claim for the role $`b`$. At a setting $`x,y,p`$ take any fixed number $`k`$ of completions with order and repetitions, writing $`z_i`$ for their third labels and

```math
|b_i|=q_i t_i,\quad |c_i|=p s_i,\quad q_i=p_{b,i}.
```

Use the tuple weight

```math
p^{k-1}\prod_i w_i.
```

Any marginal on a nonempty set of coordinates is bounded by a subpower times the corresponding shorter tuple weight, by $`\sum w_i\le N^{o(1)}/p`$ at each setting. This also holds after arbitrary restrictions, so every large tuple family projects to a large family in any nonempty subset of coordinates. A subpower normalization of marginal weights is understood when using results with exact individual weight hypotheses.

On any large tuple family, in limiting notation, we claim

```math
T=\operatorname{lcm}_{i=1}^k t_i,\qquad
\pi=[p],\qquad \pi+[T]\le1.\tag{1}
```

Retain limiting bands with $`[t_i]=v_i`$, $`[s_i]=g_i`$, $`[q_i]=\nu_i`$, $`\alpha_i=\pi+g_i=\nu_i+v_i`$. Signs are fixed separately by role and index. We can omit any coordinates with $`v_i=0`$ by projection, since they do not change $`[T]`$. If none remain, (1) is immediate. Thus assume all $`v_i>0`$. Each $`t_i`$ is specified by $`x,y,p`$ by [the one-anchor proposition](zero.md) applied to marginal $`i`$. Fix one choice for every index after successive large restrictions. Swapping the non-anchor roles also specifies $`s_i`$ by $`x,z_i,q_i`$.

For the tuple take $`G`$ the gcd of its triple gcds, writing $`X=x/G,\ Y=y/G,\ Z_i=z_i/G`$. The gcd of $`x,y`$ divided by $`G`$ is subpower, since this holds for every triple gcd and $`k`$ is fixed. Hence the original comparisons to $`G`$ hold at each triple too. Write $`M`$ for the largest label in the tuple. In each triple two speeds are comparable within subpowers, so $`M/\max(x,y)=N^{o(1)}`$ and $`[M/G]=\mu`$ is common. If $`x`$ is slow compared with $`M`$ then $`y,z_i`$ are all fast. We can take the same dyadic speed bands within each role throughout, and $`G`$ has only subpower many choices given $`x`$.

## 2. Relating two heights

For any distinct $`i,j`$ we prove that on a further large restriction

```math
t_j/(t_i,t_j)\ \text{is specified by } x,z_i,q_i.\tag{2}
```

Use the actual marginal weight on this pair, keeping the tuple gcd $`G`$ as a label on each projected pair. There are at most subpower many choices of this label given $`x`$. Upper bounds for the canonical pair weights thus apply with at most subpower losses, and any large restriction of the marginal lifts to a large family of tuples. Write $`F=(t_i,t_j)`$, $`f=[F]`$. The case $`q_i=q_j`$ is negligible unless $`g_i=g_j=0`$. Indeed if $`g_j>0`$, at each $`x,y,p`$ choose the most productive $`q_i`$ for the event $`q_i=q_j`$. Since the marginal is bounded by $`N^{o(1)}p w_i w_j`$, largeness would specify $`q_j`$ by $`x,y,p`$ on a large family, contradicting [prime exclusion](../prime-cells/prime.md). The same applies if $`g_i>0`$.

First take $`q_i\ne q_j`$. Fix signs so $`c_i,c_j`$ are positive and eliminate $`Y`$ from the two equations. The new relation is

```math
\frac{a_i(b_j/F)-a_j(b_i/F)}{p}X
  +(b_j/F)s_i Z_i-(b_i/F)s_j Z_j=0.
```

The first coefficient is integral since $`(p,X)=1`$, and has size at most $`N^{\beta+o(1)}`$ where

```math
\beta=\alpha_i+\alpha_j-\pi-f.
```

The other two coefficients have exponent $`\beta`$ and contain the respective primes $`q_j,q_i`$. They have subpower gcd. Indeed $`b_i/F,b_j/F`$ are coprime since the primes are distinct and exceed all small cofactors. We also have $`(b_i,s_i),(b_j,s_j)=N^{o(1)}`$ by the original gcd deletions and $`(s_i,s_j)=N^{o(1)}`$ after negligible loss by the caps at $`x,y`$ with $`p d\mid c_j`$ for divisors $`d\mid s_i`$. The same caps give $`(s_i,Z_j),(s_j,Z_i)=N^{o(1)}`$ by the two orders. These and the original deletions give the remaining gcds of [iteration §1](../prime-cells/iteration.md).

At $`x,z_i`$ the opposite divisor bound for $`(b_i/F)s_j`$ follows by summing over splittings of the divisor between $`b_i`$ and $`s_j`$, using the original bounds at $`x,z_i`$ and $`x,y`$ with the latter multiplied by $`p`$. The reversed cap holds as well. Since $`\beta<3/2<\mu-1`$, the height check gives $`\beta\le1`$. We now have the two-cap graph of [full-exponent prediction](zero.md), with parallel edges allowed. The cofactor of the left coefficient after removing $`q_j`$ is specified by $`x,z_i,q_i`$. It equals $`s_i t_j/F`$ in absolute value, proving (2) by the divisor bound.

If $`q_i=q_j`$ and $`g_i=g_j=0`$, then $`\alpha_i=\alpha_j=\pi`$ and $`v_i=v_j`$. Divide the same elimination by the additional common factor $`q_i`$, that is, use $`q_i F`$ in place of $`F`$ in both the numerator and the other coefficients of the equation. The resulting two coefficients have exponent $`h=v_i-f<1/2`$, and the first is integral of size at most $`N^{h+o(1)}`$. All the preceding cap and gcd checks hold with the primes removed. If $`h=0`$ we already have (2). Otherwise apply [the weighted path observation](zero.md) at $`d=1`$ with this height. Both residual exponents are at most $`h<1/2`$, so the residual sum is zero. Thus the whole coefficient $`s_i t_j/F`$ is specified by $`x,z_i`$, again giving (2).

The argument works for each ordered pair on the family left after the preceding restrictions. In particular, for each $`i`$,

```math
T/t_i=\operatorname{lcm}_{j\ne i}\big(t_j/(t_i,t_j)\big)
  \quad\text{is specified by }x,z_i,q_i.\tag{3}
```

The empty lcm is one.

## 3. A common cell and its incident values

Put $`\lambda=[T]`$. At $`x,G`$ define a cell $`W`$ by the residue of $`T Y/p`$ modulo $`X`$ and the half-open real bin of width $`N^{\lambda-\pi}X`$ containing $`T Y/p`$. Bins begin at integer multiples of this width. The denominator $`p`$ is a unit modulo $`X`$.

For each $`i`$, $`G,W`$ are specified by $`x,z_i,q_i`$. Indeed the equation gives, with an appropriate fixed sign,

```math
T Y/p\equiv\pm (T/t_i)s_i Z_i/q_i\pmod X,\qquad
  \left|T Y/p\mp (T/t_i)s_i Z_i/q_i\right|
  \le N^{\lambda-\pi+o(1)}X.
```

The right side of the congruence is specified by (3) and the specification of $`s_i`$, with $`q_i`$ a unit modulo $`X`$. The real error permits only subpower many bins.

Let $`U=(x,G,W)`$. We show that the total number of occupied $`U`$ can be reduced to at most

```math
N^{2+\pi-\lambda+o(1)}\tag{4}
```

and that, with respect to the weight at any such $`U`$, each $`T`$ costs a fraction at most $`N^{-\lambda+o(1)}`$.

To see this, use the index order $`1,\ldots,k`$ and put

```math
D_i=(t_i,\operatorname{lcm}_{j<i}t_j),\qquad \delta_i=[D_i].
```

Then $`\sum_i(v_i-\delta_i)=\lambda`$. At fixed $`x,z_i,q_i`$ the possible earlier $`t_j`$ vectors number at most $`N^{\delta_i+o(1)}`$. Indeed the quotients $`t_j/(t_i,t_j)`$ are specified by (2). Guess $`D_i`$ in $`N^{\delta_i+o(1)}`$ ways and all the gcds $`(t_i,t_j)`$ among its divisors.

Measure the following fractions on the present tuple family before further deletions. Conditional on $`U,t_1,\ldots,t_{i-1}`$ the fraction of weight on any $`t_i`$ can be assumed at most

```math
N^{-v_i+\delta_i+o(1)}.
```

For any fixed positive excess exponent $`\epsilon`$ the larger fractions would list at most $`N^{v_i-\delta_i-\epsilon}`$ values at this setting. Thus given $`x,z_i,q_i`$ and using the preceding bounds, they allow at most $`N^{v_i-\epsilon+o(1)}`$ values of $`t_i`$. There are $`N^{2+\nu_i+o(1)}`$ choices of $`x,z_i,q_i`$, and each listed value costs at most $`N^{-\nu_i-v_i+o(1)}`$ by the original opposite cap for $`q_i t_i\mid b_i`$ and the marginal bound. This excludes only negligible weight. Send $`\epsilon`$ to zero slowly and do this for all $`i`$.

Multiplying the original conditional fractions proves the required bound for each vector given $`U`$. Each $`T`$ yields only subpower many such vectors by factorization, so it has the same bound. Retain only $`U`$ keeping at least half of their original weight during the deletions. Then each such $`U`$ has at least $`N^{\lambda-o(1)}`$ incident $`T`$ values. But $`x,y,p`$ determine $`T`$, and $`G`$ has subpower choices, determining $`U`$ as well. Thus there are at most $`N^{2+\pi+o(1)}`$ incidence settings in total, proving (4).

## 4. Two incidents at a common cell

At each $`U`$ of weight $`M_U`$, pair tuples there with product weight divided by $`M_U`$. We may first discard $`M_U<N^{\lambda-\pi-o(1)}`$ at negligible cost by (4). For the two members use primes $`p,p'`$ and cofactors $`T,T'`$. We may assume $`(T,T')=N^{o(1)}`$ after negligible deletions by the fraction bound in §3. For a fixed first member, a divisor of $`T`$ above $`N^\epsilon`$ has at most $`N^{\lambda-\epsilon+o(1)}`$ possible multiples of size $`N^{\lambda+o(1)}`$.

We may also assume $`p\ne p'`$. Indeed if equality had weight $`N^{2-o(1)}`$ then selecting a most productive prime per $`U`$ would specify that prime on a large family. The normalized sum of squares of the prime weights at $`U`$ is bounded by the largest such weight. This would specify $`p`$ by $`x,z_i,q_i`$ on that family because $`U`$ is specified there. Apply [prime exclusion](../prime-cells/prime.md) at $`x,z_i`$ with $`n=q_i\mid b_i`$ and $`[q_i]<\alpha_i`$ since $`v_i>0`$. This contradicts the claimed specification.

Dropping the normalization now gives at least $`N^{2+\lambda-\pi-o(1)}`$ weight in products. Fix $`x,G,y,y'`$ in $`N^{3+o(1)}`$ ways. Since the two cells coincide,

```math
T p' Y\equiv T' p Y'\pmod X,\qquad
  \left|T p' Y-T' p Y'\right|\le N^{\lambda+\pi+o(1)}X.
```

Both products have exponent $`u=\lambda+\pi`$. Their gcd is subpower, since all prime factors of $`T,T'`$ are below the large primes. For fixed endpoints the cross determinant of two choices of these products is divisible by $`X`$ up to subpowers since $`(X,Y')=N^{o(1)}`$. Distinct slopes are separated by at least $`XN^{-2u-o(1)}`$. The range length is at most $`N^{o(1)} x/M`$, by size if $`x`$ is fast and by the real estimate if $`x`$ is slow, when both $`y,y'`$ are fast. Thus there are at most

```math
N^{(2u-\mu)_++o(1)}
```

choices of the products and their factorizations. Now $`x,y,p`$ and $`x,y',p'`$ are known, costing at most $`N^{-2\pi+o(1)}`$ weight together by the original opposite caps and marginal bounds. This gives

```math
2+\lambda-\pi\le3-2\pi+(2u-\mu)_+,\qquad
u\le1+(2u-\mu)_+.
```

Consequently $`u\le1`$ or $`u\ge\mu-1`$.

Apply this disjunction also to each initial segment of the tuple by projection. Starting at $`\pi\le1`$, each new $`t_i`$ increases the lcm exponent by at most $`v_i<1/2`$, strictly below $`\mu-2`$. Thus one cannot enter the second interval. This proves (1).

## 5. A single integer at each setting

Fix $`\epsilon>0`$. At each $`x,y,p`$ choose a positive integer $`T_b`$ with $`pT_b\le N^{1+\epsilon}`$ maximizing the weight of completions with $`s_b/(s_b,T_b)\le N^\epsilon`$. There is an admissible choice since $`p\le N^{1+o(1)}`$. Suppose the sum of the remaining weights is large. Call the uncovered weight at a setting $`m`$. We may restrict to settings with $`p m\ge N^{-o(1)}`$ since the sum of $`1/p`$ over all settings is at most $`N^{2+o(1)}`$.

At each such setting, form tuples successively starting with lcm one. While $`p`$ times the running lcm is at most $`N^{1+\epsilon}`$, choose the next completion so that its cofactor increases the lcm by a factor greater than $`N^\epsilon`$. This leaves weight at least $`m`$ by the maximality choice. After the threshold is crossed, allow any choices. Within a fixed number $`k>(1+\epsilon)/\epsilon`$ of steps it must be crossed. Such tuples have total weight at least $`\sum m(p m)^{k-1}=N^{2-o(1)}`$. But now every tuple has $`pT>N^{1+\epsilon}`$, contradicting (1) after passage to limiting bands.

Thus the uncovered weight is negligible at every fixed $`\epsilon`$, with the tuple length fixed during that argument. For $`\epsilon=1/m`$ choose increasing thresholds above which the sum of the uncovered weights over all role choices is below $`N^2/m`$. On successive ranges use the choices for this $`\epsilon`$ and remove the union of the uncovered sets. This proves the simultaneous version with losses tending to zero.
