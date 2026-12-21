# [THM_TERNARY_CARRY](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [all odd primes]. In THM_FOUR_RAYS Step 1 allow every odd prime, including three. For four unary masks satisfying the same primitive disjunction and having Haar means of sum $`S`$ and maximum $`m`$,

```math
S\ge4/3\quad\text{or}\quad S+m\ge2. \tag{1}
```

In particular $`R=S+2m-2\ge0`$. If $`R\le10^{-12}`$, three must occur and the sum of $`L^1`$ distances to one of the following nine masks is at most $`3R`$. Modulo three take a point and on each form select its single symbol there. These four lines through that point cover the plane and attain equality. This includes midpoint frames with forms $`q,h,q-h,q+h`$ in THM_ALL_RAYS, conditioning only on primitive inputs at two, the real pair and any determinant primes outside the retained product.

Step 2 [entering the ternary levels]. As in THM_FOUR_RAYS Step 2 prove the result for finite products with $`R<2\cdot10^{-12}`$. Without three that theorem suffices. Otherwise fix a primitive input at three to its full precision. Integrate all other primes. Write

```math
D(X)=\sum_i X_i+\tfrac12\min_i X_i,\qquad \epsilon=10^{-4}.
```

For the four conditional row means we have $`D(X)\ge1.5`$ or a heavy entry $`X_i\ge1-\epsilon`$. Indeed if the sum is below $`1.5`$, the maximum is above $`2/3`$ by THM_FOUR_RAYS. Its deficit $`t<1/3`$ must satisfy $`t\le\Pr(\rho\le0.5+t)`$ by that theorem's Step 3. This implies $`t<\epsilon`$ by THM_ODD_TRIPLES Step 5. Extend that check from $`0.32`$ through $`1/3`$ by verifying $`\Pr(\rho\le0.5+b)\le\sum w\min(1,21((0.5+b)/r)^{90})<a`$ for successive $`a,b`$ in $`(320,327,328,330,334)/1000`$ with its notation. At any higher-digit averaging stage with the first ternary digits still fixed and primitive, a heavy entry's deficit $`\delta`$ costs at least $`10\delta`$ in the other entries by the same argument $`t\le3W^2`$ using the original masks.

Step 3 [unpunctured digit test]. Average the higher ternary digits from highest down. At one step the incoming values are four unary functions on $`\mathbb F_3`$, on the four different directions, with fixed carries absorbed into the unary values. Assume $`D\ge1.5`$ or a heavy symbol at each point. We prove the same alternative for the means. Write $`F_i`$ for the row totals, $`F=\sum_iF_i`$, $`b=\min_i F_i`$, $`M=\max_i F_i`$. With three heavy symbols on one row the mean there is heavy. Otherwise we need $`F+b/2\ge4.5`$.

Let $`K`$ count the heavy symbols. At zero use averaging and concavity of $`D`$. Five or more pay outright. With four, a point off the heavy lines pays at least $`4/3`$ in remaining symbols, so suppose they cover. Then each row has one heavy symbol and the four lines are concurrent. Indeed a doubled direction leaves one parallel line with at most two points covered by the others, and four distinct directions cover at most seven points unless concurrent. Each heavy symbol has a point with no other heavy line, even after discarding the origin. Write $`V`$ for the total over nonheavy symbols. Each heavy deficit is at most $`V/10`$, so $`F+b/2\ge4.5+0.55V`$. With three heavy symbols there are at least two uncovered points, sharing just one symbol. Their residual total counted once is at least $`8/3-1`$, enough.

Step 4 [two or one]. For two lines of different directions the four uncovered points have each symbol at most twice. Summing $`D`$ gives $`F+b/2\ge2(1-\epsilon)+3`$. For two parallel lines write $`u<1-\epsilon`$ for the remaining symbol on that row. Its line sees every symbol of the other three rows. When the first row has minimum total the result is immediate since $`b\ge2(1-\epsilon)`$. Otherwise summing $`D`$ there gives $`F+b/2\ge2(1-\epsilon)+4.5-2u`$.

For one heavy line let $`A<2(1-\epsilon)`$ be the sum of the remaining symbols in its row and $`B`$ the sum in the other rows. On the six uncovered points these sums appear with multiplicities three and two. If the minimum row is one of the others, $`3A+2B+b\ge9`$ so $`F+b/2\ge5.5-\epsilon-A/2`$. Otherwise $`4.5A+2B\ge9`$ and $`F+b/2\ge6-1.5\epsilon-0.75A`$. This proves the induction. In particular when

```math
M/3\le0.6,\qquad (F+b/2)/3<1.501 \tag{2}
```

only zero heavy symbols or four concurrent ones can occur. Indeed any doubled direction violates the first bound, and with one heavy line $`A\le1.8-(1-\epsilon)`$.

Step 5 [primitive first digit]. Keep the same notation but discard the origin. We now want $`F\ge4`$ or $`F+M\ge6`$. Three heavy symbols in a row, with total deficit $`U`$, see the other rows of combined total at least $`20U/3`$, since each symbol is incident with at least two primitive points on which partner symbols are distinct. This gives $`F+M\ge6`$.

If there are exactly two on some row, let the remaining symbol be $`u`$. Its other rows' total $`B`$ satisfies

```math
B\ge2\min(1-\epsilon,\,6(1.5-u)/7)
```

by two incident primitive points, using that the smallest partner value is at most a third of their sum. Hence $`F+M\ge4-4\epsilon+2u+B\ge6`$ if $`u\ge3\epsilon`$. Otherwise suppose $`F<4`$. Then $`B<2+2\epsilon`$, so $`u`$ occurs at zero (only two partners), and each of the two points has one heavy partner, the only two in those rows. Let $`V`$ be the total of their remaining symbols. The two heavy deficits on the initial row sum to at most $`2V/10`$ by choosing points avoiding both heavy partners. The partners' deficits sum to at most $`(2u+V)/10`$ by testing at $`u`$. Thus $`F\ge4+0.8u+0.7V`$, impossible.

Step 6 [single directions]. Hence take at most one heavy symbol per row. At four, an uncovered primitive point forces $`F>4`$, else the lines are concurrent and $`F\ge4+0.6V`$ by Step 3. At three there is an uncovered point so $`F>4.3`$. At two, take three uncovered primitive corners of the remaining two-by-two rectangle. Their three pairs use three different directions, so the unused row has its three symbols distinct. Charge the half-minimum there. Summing $`D`$ uses each nonheavy symbol at most twice in weight, giving $`F\ge2(1-\epsilon)+2.25`$.

For one heavy line use $`A,B`$ from Step 4. If the heavy symbol is at zero then $`3A+7B/3\ge9`$ by summing on the other two lines, so $`F>4.2`$. Otherwise write $`A=u+v`$ with $`v`$ the value at zero. The five uncovered primitive points give $`3u+2v+7B/3\ge7.5`$. Thus for $`A\ge1.2`$,

```math
F+M\ge2-2\epsilon+2A+3(7.5-3A)/7>6.
```

For $`A<1.2`$ and $`u\ge2v+\epsilon`$, the two primitive points at $`v`$ give $`3v+B\ge3`$, hence $`F\ge4`$. Otherwise $`3u+2v\le(8A+\epsilon)/3`$, giving $`F>4.04`$.

Step 7 [the zero symbol]. With no heavy symbol at the first digit, each primitive point $`P`$ has a unique zero label $`j(P)`$. Write

```math
Z(P)=\sum_i X_i(P)+\tfrac12 X_{j(P)}(P)-1.5\ge0.
```

Every zero label occurs twice and every nonzero label three times. Thus $`\sum Z(P)=3(F-4)`$, proving (1).

Step 8 [near equality]. Assume $`R<2\cdot10^{-12}`$. Then $`F+2M=6+3R`$, and (1) forces $`F\ge4`$, so $`F\le4+2R`$ and every $`F_i`$ lies between $`1-4.5R`$ and $`1+1.5R`$. This excludes repeated heavy symbols. At one heavy symbol, $`A\le1.5R+\epsilon`$, so either bound on $`B`$ in Step 6 gives $`F>4.2`$. Step 6 excludes two and three, and the case of four gives $`0.6V\le2R`$, so the distance to a concurrent model is at most $`1.4V/3<3R`$ for $`R>0`$ and zero at equality.

Suppose then there are no heavy symbols. We have $`0\le Z(P)\le 9R`$. Put $`z_i=X_i(1)-X_i(2)`$ in unary notation. For one $`P`$ of each antipodal pair subtract $`Z(-P)`$ from $`Z(P)`$. The four differences equal $`Hz`$ where the rows of $`H`$ are the four signed symbol vectors with $`0,1,2`$ read as $`0,1,-1`$. Then $`H^\top H=3I`$ by independence on the full plane, pairing opposite points. Thus $`|z_i|\le9R`$, and all nonzero-symbol values are below $`0.5+6R`$ (at equality, at most $`0.5`$). Zero-symbol values exceed the minimum at any incident primitive point by at most $`18R`$, so every coordinate is below $`0.501`$ there.

Step 9 [carry obstruction]. At a digit, call the eight primitive choices of the first digit, or all nine choices of any higher digit over one fixed prefix, siblings. Suppose each sibling's current means satisfy (2) and another digit remains. Then no sibling can exhibit a concurrent pencil on the next digit. Otherwise every sibling does, since two siblings agree on one form modulo the current precision. Its heavy extension symbol occurs among next-digit values for both, so Step 4 rules out the empty choice.

This would select a unique higher lift for each current symbol. Normalize three forms to $`x,y,x+y`$ over the whole ternary ring. Subtract fixed lower representatives $`x_0,y_0,x_0+y_0`$ and divide by the common power of three fixing those lower digits. Then the selected lifts $`X_i\equiv i,Y_j\equiv j,W_k\equiv k\bmod3`$ in $`\mathbb Z/9`$ must satisfy

```math
X_i+Y_j=W_{i+j\bmod3}
```

for every $`(i,j)\ne(0,0)`$, by concurrence at that sibling. But $`W_{j+2}-W_{j+1}=X_2-X_1`$ is a fixed unit for all three $`j`$ modulo three in the subscripts. Summation gives a contradiction modulo nine.

Step 10 [stopping]. Start at any first-digit primitive point and fix $`j=j(P)`$. Reveal higher digit pairs independently and uniformly as in THM_FOUR_RAYS Step 13. Track the four conditional row means and $`Z=\sum_i X_i+X_j/2-1.5`$. Stop if $`Z\ge10^{-5}`$ or the largest row exceeds $`0.53`$. At every nonstopped node the outgoing symbols contain none heavy. Initially Step 9 applies by Step 8. Inductively after such a node every child has $`Z'\ge0`$, $`Z'\le9Z`$ by averaging. Each child row mean is at most its parent plus $`2Z`$, by conditioning $`Z'`$ on its symbol and using pairwise independence. Thus the whole sibling group satisfies (2), so Step 9 applies again. At exhaustion of ternary digits THM_FOUR_RAYS forces stopping since a largest mean at most $`0.53`$ requires sum at least $`1.6`$.

Now $`0\le Z_{\mathrm{stop}}\le3`$ with mean at most $`9R`$. By orthogonality of row increments the expected sum of squared row changes is at most the variance of $`Z_{\mathrm{stop}}`$ (its weights are at least one). Hence stopping has probability at most $`9R/10^{-5}+27R/(0.029)^2<1`$, impossible. The oracles ternary_frame_marks, ternary_digit_split and ternary_digit_prices test the incidences, all 19,683 choices modulo nine and the quantitative bounds.
