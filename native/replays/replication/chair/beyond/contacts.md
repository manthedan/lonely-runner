# One incoming bound for every menu

Part two of [the unbounded-speed result](blueprint.md). Assumes [X and Y](../switch/even.md) for the cell description and the binary optimization. Uses the main idea of [Z6](../switch/menu.md), but no reliance on the separate sign calculation there. The numerical inequalities below are proved by [the exact certificate](certificate.md).

## B1. A fixed finite menu, with a uniform penalty

Use $`q_i=N-2i`$, $`1\le i\le m=o(N),\ m\to\infty`$, and assign one $`t_i q_i`$ per i in Q units for any $`2\le t_i\le T`$ with T fixed. For sufficiently large N these are distinct and admissible. In units of P of A1, the price is at least $`P(V_*)-o_T(1)`$. For each fixed $`\delta>0`$, disagreement with the predicted assignment at $`\ge\delta m`$ positions costs at least $`c(\delta)-o_T(1)`$ more, with $`c(\delta)>0`$ independent of T.

Each single-site comparison below uses m times the units of P. We may pay errors $`e_{i,T}\ge0`$ independent of assignments with $`\sum_i e_{i,T}=o_T(m)`$. We use a bounded number of passes. Errors remain negligible for subsets chosen after seeing the entire list.

## B2. Contacts

By [X2–3](../switch/blueprint.md), at target l and $`F\in[2l,N)`$ coprime to $`q_l`$ we require $`1/t_l<z<2l/F`$ and no hit by another row. The weight in mP is $`N/(m q_l)\,dz`$. Changing a multiplier at l from a to $`b>a`$ has unblocked own cost

```math
y_l W_l(\log(b/a)+1/b-1/a)+O(e_{l,T}) \tag{5}
```

by A4 (3). Another hit, from source i at multiplier t, requires

```math
i<l,\quad 1\le s<t/2,\qquad F=t(l-i)/s>2l,\qquad
(2s-1)/t\le z\le(2s+1)/t. \tag{6}
```

Indeed the integer j in X3 is even since F is odd. Only the same site permits $`j=0`$. The congruence becomes equality, and $`jF=2t(l-i)`$ gives the strict inequality on s. The last two endpoints for z have errors $`O_T(m/N)`$ by the exact test $`|t q_i z-2sN|\le q_l`$. Up to the stated errors (6) is also sufficient given the target interval and coprimality. There are $`O_T(m)`$ own cells and interactions per site. Thus endpoint errors and replacing $`N/q_l`$ by 1 are harmless in each comparison. Changing $`o(m)`$ bounded assignments costs $`o_T(1)`$ in P.

## B3. A bound on all incoming contacts, even with adaptive choices

Fix the target l and an interval $`0\le A<B\le1`$. On the target's cells, all other assigned rows together remove at most

```math
y_l W_l H(A,B)+O(e_{l,T}),\quad
H(A,B)=\frac12\sum_{g\ge1}\frac1g
\min\{B-A,2B/(2g-1)\}\left(1-\frac{2g A}{2g+1}\right) \tag{7}
```

in mP from $`A<z<B`$. The key is to count each earlier source only at its **one actual multiplier**. Let g be the largest divisor of $`l-i`$ supported on the primes of $`q_l`$. It divides s by $`sF=t(l-i)`$ since F is a unit. Thus $`g\le T`$. For this i the eligible s give disjoint interiors of z intervals, even though their F may differ. Their total width in the slice is at most $`B-A`$. If $`kg`$ is the last eligible s then $`t\ge(2kg-1)/B`$, so it is also at most $`2k/t\le 2B/(2g-1)`$. Moreover

```math
i/l<1-2s/t\le1-2gA/(2g+1)
```

by $`F>2l`$ and $`A\le(2s+1)/t`$. For a given g it suffices to count $`l-i=g h,\ (h,q_l)=1`$ in this index interval, dropping the restriction on g's prime support. The resulting upper density is $`W_l/(2g)`$, by the fixed-cutoff argument of A4 (3) with the variables l,h. Summing over $`g\le T`$ and extending the nonnegative series proves (7). Summing separately over *potential* t would give a spurious multiplicity.

## B4. First pass and the high indices

If $`t>2`$ is even then switching to $`t/2`$ preserves all its hits on base cells, because j is even in X3. For repeated division retain 2 when t is a power of two, otherwise the odd part. Call the result d. The own saving on $`1/t<z<1/d`$, even after incoming contacts, is at least $`0.19 y_i W_i-O(e_{i,T})`$. For $`d=2`$ use only $`1/4<z<1/2`$ and (7) there. For $`d\ge3`$ use $`1/(2d)<z<1/d`$, own coefficient $`\ge\log 2-1/6`$, and the upper bound $`H(0,1/3)`$. Each change is made once.

Now send all remaining non-doubles at $`y_i\ge1/3`$ to 2. A triple has no outgoing contact and its own saving after incoming hits is at least $`0.06 y_i W_i`$ by (5) and $`H(1/3,1/2)`$, up to errors. For odd $`t\ge5`$ the own saving is at least $`0.29 y_i W_i`$. Use $`H(1/5,1/3)+H(1/3,1/2)`$ for 5 and $`H(0,1/2)`$ against the unblocked cost at 7 for all $`t\ge7`$. B5 below bounds the outgoing loss by $`b_* W_i`$ up to errors with $`b_*<0.29/3`$ absolute.

## B5. Outgoing rows

For s in (6), reduce $`s/t=u/v`$, so $`F=v h,\ l-i=u h,\ h`$ odd. Write $`y=i/m,\ x=l/m,\ a=2u/v`$, $`L=(2s-1)/t,\ U=(2s+1)/t`$. The contact has

```math
x>y/(1-a),\quad L<z<U,\quad z<a x/(x-y).
```

Since $`(h,q_l)=1`$ iff $`(h,q_i)=1`$, and $`v`$ must be coprime to $`q_l`$, an upper density in x is $`W_i d/(2u)`$, where d is $`2/3`$ if $`3\mid v,\ c_i=1`$, and 1 otherwise. Indeed when $`3\mid v`$, u is prime to 3, and in the first case a third of h are additionally excluded. The same interval counts as A4 with h, or with h in a fixed class modulo 3, apply. Bounds integrate against the clipped widths by partial summation since the widths are monotone on their support. All coordinates here give the permitted errors uniformly for fixed T.

For $`y\ge1/3`$, ignore d and use full width $`2/t`$. Summing gives

```math
b_t=\sum_{1\le s<t/2}\frac1{ut}\left(1-\frac1{3(1-a)}\right)_+
```

as the coefficient of $`W_i`$. The certificate bounds all these by an absolute $`b_*<29/300`$.

## B6. Simultaneous projection below one third

At every remaining site with odd $`t\ge5`$ switch to 3 simultaneously. Count the old price minus the new price. First retain the old truly available portion of each extra own interval below $`1/3`$. By B3 its cost is at least $`p_t y W_i`$ up to errors, taking $`p_5=0.22,\ p_t=0.46`$ for $`t\ge7`$. Use (5) and (7) just on $`1/5<z<1/3`$ or $`1/7<z<1/3`$, respectively.

On the shared range at each target, charge each old outgoing loss in full and credit each new triple. This gives a lower bound since old overlaps can only decrease their union, while new triple contacts are disjoint, including from all unchanged triples, by X3. Doubles have no outgoing contact. Above $`1/2`$, [Y3](../switch/even.md) gives exactly the credit $`\gamma_{c_i} W_i G(y)`$ up to errors. Charge the B5 rows on $`z>1/2,\ x\le1`$, and additionally on $`1/3<z<1/2,\ x\le1/3`$. All larger targets are doubles since the preceding pass. All remaining credits can be ignored except for B7.

## B7. One cancellation at 5 and 15

For $`t=5,s=1`$ or $`t=15,s=3`$, in the additional range $`1/3<z<1/2,\ x>3y`$, the F of the old contact is $`5(l-i)`$. Unless $`3\mid n-l`$, the F of the new triple $`3(l-i)`$ is also a unit and it covers that entire additional z range, up to the endpoint errors. These are different F cells but the same weight per unit length. They are used only when the target admits the shared lower range. Each credit is used at most once. When $`3\mid n-l`$, the uncancelled charge has density zero if $`c_i=0`$, and at most $`W_i/6`$ otherwise by the residue calculation in B5. For $`x\le3y`$ the width in x is at most $`3y-5y/3=4y/3`$.

## B8. Strict gap

The [rational bounds](certificate.md) show that the outgoing losses in B6–7 minus the triple credit and the own cost are bounded above by $`-W_i/2000`$ up to errors. Thus every pass replacing a fixed positive fraction saves a fixed positive amount in P independent of T. Indeed drop a short initial segment and use the uniform mean bound on $`-\log W_i`$ from A4. Finally [Y5](../switch/even.md) gives the same assertion for binary disagreements with the threshold assignment. If initially at least $`\delta m`$ disagree then one of the three passes or the final binary comparison accounts for at least $`\delta m/4`$ sites. Summing the four lower bounds proves B1.
