# [THM_SIX_RAYS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [six directions]. In THM_ODD_TRIPLES Step 1 take up to six forms instead of three, and let all the primes be at least five. Thus the pair determinants are units and almost everywhere on primitive inputs one row is one or the sum is at least two. Write $`S,m`$ for sum and maximum of the unrestricted Haar means. Then

```math
m\le1-10^{-6}\quad\Longrightarrow\quad S\ge 6/5.
```

Under this hypothesis if $`R=S-6/5\le10^{-14}`$, five occurs, all six forms occur, and summed $`L^1`$ distance to one of the following 25 models is at most $`4R`$. Take a point in the plane modulo five, and select its single symbol on each form. The six lines through that point cover the plane and attain equality. Some restriction on $`m`$ is needed even for proper masks. On products of the primes five through $`P`$, use two axes with the masks all except zero and the set of units. The sum tends to one by divergence of the reciprocal prime sum.

For any actual almost-cover at $`C\le5/2`$ and almost every real and primitive 2- and 3-adic input, this applies to the fused ray activations over all remaining places, simultaneously in all strict frame cells of THM_ALL_RAYS Steps 8–9. Indeed absolute pair determinants are positive integers below $`2C\le5`$, so reduction modulo five already bounds the number of primitive rays by six. Use Fubini in the disjunction there.

Step 2 [averaging]. Allow coefficients in the product ring. All arguments use only local unit determinants. Extend to six forms by choosing unused directions at each prime and padding by zero masks. As in THM_ODD_TRIPLES Step 2 use $`11/12`$ quantiles to reduce to finite products. We prove the bounds there for $`m<1-10^{-7}`$ and the inverse with $`R<2\cdot10^{-14}`$. This suffices by convergence and finiteness of the models, each of whose rows has mass $`1/5`$.

Average places in descending order of prime, digits from highest to lowest, fixing primitive lower inputs. At each digit the six incoming means are unary in the six distinct linear directions (absorb fixed carries). The input pair is uniform on the entire digit plane. The incoming alternative is required away from the origin at first digits, everywhere at higher digits. Put

```math
E_p=10^{-6}/p^2,\quad T=1.250001,\quad D(X)=\sum X_i+\min_i X_i/4.
```

Call a symbol heavy at value $`\ge1-E_p`$. Above five propagate the alternative of sum at least $`T`$ or a heavy entry. At higher digits of five propagate $`D\ge5/4`$ or a heavy entry. These follow initially from the hypothesis and can be passed in this order since $`E_p`$ increases.

Step 3 [large entries]. At every stage with current prime $`p`$, if $`S<1.251`$ and $`m>1/2`$, then $`m>1-E_p`$. Indeed for $`t=1-m`$, $`W=S-m`$ we have $`t\le\Pr(\rho\le W)`$ as in THM_FOUR_RAYS Step 3, using the original masks. That argument conditions on one output and uses each other output individually. With $`U`$ of its Step 4 the upper bound including all primes from five is $`(4U(W)+U(5W/4))/5`$. At $`W=0.751`$ it is below $`1/8`$, hence $`W<0.376`$, where it is below $`10^{-10}`$. At $`p>100`$ instead finish by $`3(0.376)^{(p-1)/2}<E_p`$ as in that step. Also any heavy symbol of deficit $`\delta`$ on a tested point costs at least $`10\delta`$ in the other five entries by $`\delta\le3W^2`$ applied with that row. The oracle six_ray_prices checks these estimates.

Step 4 [spread above five]. Suppose $`p\ge7,S<T,m\le1/2`$. Increase every heavy entry to one. Denote their counts by $`b_i`$, total by $`B`$, maximum by $`a`$, and the new sum of means by $`s\le T+6E_p`$. For $`B=0`$ average on an affine line avoiding zero on which all six forms are bijective, impossible. The argument of THM_FOUR_RAYS Step 5, integrating over the event that the row of count $`a`$ is light, gives

```math
.499(a-(T-1)(B-a))\le (p-a)(s-T)+T/p\le1.251/p
```

when the parenthesis is positive. In particular $`(5a-B)/4\le1.251/(.499p)+10^{-6}B`$. For $`p=7`$ this gives $`5a\le B+1`$, hence $`a=1`$ and $`4\le B\le6`$. For $`11\le p\le10^4`$ it gives $`5a\le B`$, using $`B<1.251p`$. For larger $`p`$ it gives $`B\ge5`$ and $`a\le cB`$ with $`c=.2001`$.

Step 5 [mixed moment]. Let $`p\ge11`$, $`H`$ count heavy hits at a point and $`L`$ sum the light values there. For $`\lambda=11/30`$,

```math
(1-\lambda H)L\ge T(1-H)+TH(H-1)/6
```

except possibly at zero where we may subtract $`T`$. For $`H=0`$ this is the incoming bound, otherwise check the six integers using $`0\le L\le6-H`$. With $`z=B/p`$, pairwise independence gives

```math
\mathbb EH=z,\quad \mathbb EH(H-1)\ge (1-c)z^2,\quad
\mathbb E HL\ge(1-c)z(s-z).
```

Consequently

```math
0\le (T-1-\lambda T(1-c))z+(\lambda-T/6)(1-c)z^2+1.251/p^2
  \le -.1166z+.12667z^2+1.251/p^2. \tag{1}
```

Thus $`z>.8`$ by convexity and substitution of $`5/p`$ and $`.8`$ at $`p\ge11`$.

Step 6 [paired indices]. Proper symbol sets covering the punctured plane by these six directions have total size $`\ge2p-4`$. Indeed as in THM_FOUR_RAYS Step 6, below this count the product of the selected line equations vanishes also at zero, contradicting LEM_PRIME_PENCILS (1). In the decreasing lists of light values indexed from zero, any choice of indices summing to $`d=2p-5-B`$ thus has total value $`\ge T`$, by deleting all heavy symbols and the earlier indices. Here $`d\ge0`$. Write $`d=3(h-1)+r`$, $`0\le r<3`$. In each of three pairs of rows take a uniform index and its reversal in length $`h`$, increasing length by one for a uniformly chosen $`r`$ pairs. These lengths fit since $`h+1\le(2p+1-B)/3\le p-a`$. Every index probability is at most $`1/K`$, where

```math
K=\frac{3h(h+1)}{3(h+1)-r}\ge (2p-2-B)/3-1/6.
```

Hence $`ps\ge B+TK`$. At $`p\ge23`$, $`B+TK-Tp\ge(1-T/3)B-Tp/3-5T/6>.1`$, impossible. For $`p=11,13,17,19`$ the oracle six_ray_prices checks each $`5\le B\le1.251p`$ against (1) and $`B+TK\le Tp+6pE_p`$, with none surviving.

Step 7 [finite overlaps]. Let $`N`$ consist of the tested points off all heavy lines. If each has light sum at least $`u`$, for any integer $`1\le d\le p`$ and summed light values $`V`$,

```math
dV\ge u|N|-\sum_L (|L\cap N|-d)_+, \tag{2}
```

summing over the $`6p`$ symbol lines. At seven discard the origin even on a higher digit. Normalize the unused two directions to axes, leaving $`x+jy`$ for $`1\le j\le6`$. By simultaneous dilation normalize the first nonzero heavy symbol to one if present. In all 42,436 masks of Step 4, some $`d`$ gives a right side with $`u=5/4`$ exceeding $`d(7\cdot5/4-B)`$ by at least $`115/20`$. This contradicts $`V\le7(T+6E_7)-B`$, completing the induction above five.

At five use all six directions. There $`D\ge5/4`$ implies sum at least $`6/5`$. Under $`m\le1/2`$ we have at most two heavy symbols per row. For $`B=3,4,5`$ enumerate all 4,000, 25,875, 123,750 masks respectively with these counts. With $`u=6/5`$ some $`d`$ gives the right side of (2) exceeding $`d(6-B)`$ by at least $`12/20`$ on the punctured plane, and $`d(6.25-B)`$ by at least $`11/20`$ on the full plane. Both enumerations use six_ray_masks.

Step 8 [five]. Put $`F_i=5\mu_i`$ for the row totals, $`F=\sum F_i`$, $`b=\min F_i`$. By Step 3 take $`S<1.251,m\le1/2`$, and use actual values throughout. We want $`F+b/4\ge6.25`$ on a full digit and $`F\ge6`$ on a punctured digit. Step 7 proves the respective bounds with margin at least $`.1`$ when $`3\le B\le5`$, even allowing $`6E_5`$ loss on heavy entries. At $`B\ge7`$ the result is immediate. With one or two heavy lines all parallel write $`A`$ for the light total on their row, $`V'`$ for all other rows. Count on uncovered points, bounding the minimum by a fifth of the partner sum. Then

```math
5A+1.05(5-B)V'\ge 1.25(5(5-B)-1),\qquad A\le2.5-B(1-E_5),
```

so $`F>6.3`$. For two nonparallel heavy lines at least fifteen points remain. Each light symbol occurs on at most four of them, so $`F\ge2(1-E_5)+15(1.2)/4`$.

At six, one uncovered point forces $`F\ge6(1-E_5)+1.2`$. Otherwise the lines are concurrent, one per direction. A doubled direction leaves a parallel line missing the origin with at most four points covered. For distinct directions six_ray_masks checks all $`5^6`$ choices and finds just the 25 pencils. Each heavy symbol has a primitive point without another heavy line, so its deficit is at most $`V/10`$ by Step 3. Hence

```math
F\ge6+.4V,\qquad F+b/4\ge6.25+.375V. \tag{3}
```

Step 9 [no heavy lines]. On a full digit use concavity of $`D`$. On a punctured digit at each nonzero point $`P`$ there is one zero symbol, in row $`j=j(P)`$. Put

```math
Z(P)=\sum_i X_i(P)+X_j(P)/4-1.25\ge0.
```

Every zero symbol occurs four times and every nonzero symbol five times, hence $`\sum Z(P)=5(F-6)`$. This finishes the bounds. For later use, on a **full** digit with $`m\le.49`$ and $`D(\mu)\le1.25001`$, Steps 7–8 leave only zero heavy lines or a concurrent pencil.

Step 10 [near equality]. Assume $`S=1.2+R,\ 0\le R<2\cdot10^{-14},\ m<1-10^{-7}`$. By Steps 2–7, five must occur. At its first digit we have $`m\le1/2`$. Steps 7–9 leave the concurrent case, with distance at most $`1.6V/5\le4R`$ by (3), or no heavy symbols. In the latter case each $`Z(P)`$ is between zero and $`25R`$. Write $`z_i=X_i(0)`$ in unary notation, $`z_*=\sum z_i`$. For a nonzero symbol $`t`$, average on its line of five primitive points. Every other row is zero once there, giving

```math
X_i(t)=\mu_i+1.25-S-(z_*-z_i)/20+e_t,\qquad 0\le e_t\le5R.
```

Summing over the four nonzero symbols and substituting gives

```math
|X_i(t)-(.25+1.25z_i-.25z_*)|\le30R.
```

At each point the zero-symbol value exceeds the minimum by at most $`4Z(P)`$. Choose distinct rows maximizing and minimizing $`z_i`$, and a point with zero in the maximizing one. Thus

```math
4\max z_i\le1+5\min z_i-z_*+520R\le1-\max z_i+520R.
```

All zero values are below $`.201`$, all other values below $`.452`$.

Step 11 [carry]. Call all choices of the current digit pair with a fixed lower pair siblings, omitting the origin at the first digit. Suppose another digit remains and every sibling has $`m\le.49,D\le1.25001`$. By Step 9 none can have a concurrent pencil at its next digit. Indeed if one did, every sibling would since any two agree on one form through the current precision and the heavy lift of that symbol remains heavy for both.

As in THM_TERNARY_CARRY Step 9 normalize three forms to $`x,y,x+y`$ over the full five-power ring. Subtract the fixed lower input representatives and their sum respectively, then divide by their common place value. The unique heavy lifts $`U_i,V_j,W_k`$ of the three rows reduce to $`i,j,k`$ modulo five. Concurrence at all siblings requires $`U_i+V_j=W_{i+j}`$ modulo 25 for every $`(i,j)\ne(0,0)`$ with subscripts modulo five. Thus $`W_{j+2}-W_{j+1}=U_2-U_1`$ is a fixed unit, impossible by summing over $`j`$.

Step 12 [stopping]. Start at any first-digit primitive point of Step 10 with no heavy symbols. Fix its row $`j`$ and track $`Z=\sum X_i+X_j/4-1.25`$ through independent uniform higher digit pairs. Stop at $`Z\ge10^{-7}`$ or maximum entry above $`.47`$. At every nonstopped node all outgoing symbols are light by Step 11. Initially Step 10 ensures the sibling bounds. Inductively the child values satisfy $`0\le Z'\le25Z`$ by the incoming alternative and averaging. Every row decreases by at most $`Z`$ since conditioning $`Z'`$ on its individual symbol gives $`Z`$ plus the row increment times a coefficient at least one by pairwise independence. Hence every increase is at most $`4Z`$ by averaging the five symbols. Thus the sibling bounds hold again. Exhaustion of five-digits forces stopping by the threshold $`T`$ above five, or by the original hypothesis if there are no other factors.

The stopped $`Z`$ is nonnegative, bounded by six, with mean at most $`25R`$. By pairwise orthogonality of digit increments the expected sum of squared changes of the six means is at most its variance, hence at most $`150R`$. But the stopping probability is therefore bounded by $`25R/10^{-7}+150R/(.018)^2<1`$, impossible. This proves the inverse. The oracle six_ray_prices checks all 3,125 third-row lifts and the stopping constants.
