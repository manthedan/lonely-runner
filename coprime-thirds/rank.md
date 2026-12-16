# Averaging a sum equation with one exception

**Supplement for independent review, 16 December 2026.** AI-assisted proof accompanying [the main paper](README.md). The rank argument here generalizes the [odd-order lemma](../odd-normal-coverings/#2-averaging-with-one-exception) and removes the need to certify ever larger polytopes.

## 1. The rank lemma

For real $`Q\ge 2`$ and $`0\le x\le1`$ put

```math
 L_Q(x)=\min\left(Qx-1,\frac{Qx-1}{Q-1}\right).
```

This increasing concave function takes the values $`-1,0,1`$ at $`0,1/Q,1`$. Under the substitution $`x=1-t`$ it corresponds to the cost $`(1-L_Q(1-t))/2=\max(Qt/(2Q-2),1-Q(1-t)/2)`$.

**Lemma.** Let $`p\ge7`$ be an odd integer and $`2\le Q\le p`$. Suppose three nonincreasing rows $`x^A,x^B,x^C`$ in $`[0,1]`$, indexed from $`0`$ to $`p-1`$, satisfy

```math
 L_Q(x_i^A)+L_Q(x_j^B)+L_Q(x_k^C)\le1
 \quad(i+j+k\ge p). \tag{1}
```

Then $`L_Q(\bar x^A)+L_Q(\bar x^B)+L_Q(\bar x^C)\le1`$, where bars are uniform means. If $`Q<p`$, equality forces each row to be constant.

Consequently, for prime $`p`$ the same conclusion holds with three unordered rows on $`\mathbb F_p`$ when the inequality holds at $`i+j=k`$ with at most one exception. Indeed, after sorting, initial sets of sizes $`i+1,j+1,k+1`$ with $`i+j+k\ge p`$ have at least two solutions. Use any set of size at least two as target, changing signs if necessary. For the third as target, Cauchy–Davenport gives at least $`\min(k+1,i+j+k+2-p)\ge2`$ represented target elements. Monotonicity now gives (1).

## 2. Reformulation as a packing

Write $`z=L_Q(x)`$. Use $`z^+=\max(z,0)`$, $`z^-=\max(-z,0)`$ and put $`\lambda=1/(Q-1)`$. Each row satisfies

```math
 pL_Q(\bar x)=\min_{1\le w\le Q-1}
                 w\sum_i (z_i^+-\lambda z_i^-).
```

Indeed the expression inside the sum is $`(Qx_i-1)/(Q-1)`$. Reorder the three rows so their counts of strictly positive $`z`$ are $`a\ge b\ge c`$. Call the first entries, with $`z>0`$, positive, and the others nonpositive. A triple consists of one entry in each row, with index sum at least $`p`$.

Put $`T=p-1`$. We first work at the smallest $`\lambda=1/T`$ in the signed expression, keeping the entries $`z`$ fixed. We give a capacity one to positive entries and $`1/T`$ to nonpositive entries. In one row, $`C`$, both capacities may be multiplied by $`w\in[1,T]`$. A packing consists of nonnegative weights on triples such that no entry receives total weight exceeding its capacity. Each unit of weight on a triple with $`r`$ positive entries earns $`r-1`$ units of saving. It suffices to earn at least

```math
                        a+b+wc-p. \tag{2}
```

In fact, sum the inequalities (1) with those weights. On every unused positive capacity bound $`z`$ by one, and on unused nonpositive capacity bound it by zero. The resulting bound for the signed expression with row weights $`1,1,w`$ is the total positive capacity minus the savings.

To return to $`Q\le p`$, use weight $`\min(w,Q-1)`$ in the third row. The positive coefficients weakly decrease and the coefficients of the nonpositive entries weakly increase. This proves the desired inequality once the packing has been constructed.

**Equality for $`Q<p`$.** If $`c>0`$, using a smaller third weight strictly decreases the result. Otherwise, without a decrease in weight, any strictly negative entry gives a strict improvement. With $`c=0`$ a strictly negative entry in the first two rows still gives strict improvement. In every remaining case equality requires the total of the three *ordinary* row sums of $`z`$ to be at least $`p`$. For $`c=0`$ this follows by using $`w=Q-1`$ in the third row, whose entries are all nonpositive.

Here is a useful permutation fact. For any odd $`l=2m+1`$, the three lists

```math
            i,\quad j=(i+m)\bmod l,\quad k=3m-i-j
                  \qquad(0\le i<l)
```

are permutations of the ranks $`0,\ldots,l-1`$. The third lists first the even ranks in reverse and then the odd ranks in reverse. For $`l=p`$, all triples have sum $`3m\ge p+1`$. Thus the total ordinary sum is at most $`p`$. At equality every triple used has value sum one. Lowering any positive index by one preserves (1), so the corresponding entry cannot increase. This proves constancy in every row. Here and below a positive index means an index greater than zero, irrespective of its entry's sign.

## 3. Packing when all rows have long positive parts

Write $`d=a+b+c-p`$. Unless specified otherwise $`w=1`$. There is nothing to prove for $`d\le0`$. A positive entry at depth $`i`$ in a row of length $`a`$ of positives means the entry at index $`a-1-i`$. Three positive entries give a usable triple precisely when the sum of their depths is at most $`d-3`$. For a nonpositive entry at index $`c+l`$ in the third row with $`0\le l<p-c`$, the two positive entries in the other rows need depths summing to at most $`d-2+l`$. The same rule holds with any row as third.

Suppose $`c\ge d/2`$.

**Large $`d`$.** If $`d\ge6`$ is even or $`d\ge9`$ is odd put $`l=\lceil d/2\rceil`$. There are $`l`$ disjoint triples on depths $`0,\ldots,l-1`$ with each depth sum at most $`\lceil3(l-1)/2\rceil\le d-3`$. For odd $`l`$ use the permutation fact. For even $`l=2m`$, take first depth $`i`$, second depth $`(i+m)\bmod l`$ and third depth $`3m-2-i-j`$ on $`0\le i<m`$, $`3m-1-i-j`$ on $`m\le i<l`$, where $`j`$ is the second depth. This lists the even and then the odd ranks in reverse. Each triple earns two.

For $`d=7`$ take the following triples of depths with indicated multiplicities.

```math
             3(0,1,3),\qquad 2(0,2,2),\qquad
               (1,1,2),\qquad (0,1,2).
```

Give each copy weight $`1/2`$ distributed uniformly over its permutations. Depths zero through two each occur six times in the seven triples, depth three occurs three times. Thus each row uses at most one unit per depth and earns its share of the required saving seven.

**Small odd $`d`$.** For $`d=1,3,5`$ first use $`j=(d-1)/2`$ disjoint all-positive triples on depths $`0,\ldots,j-1`$. For one triple take all zero depths, and for two take $`(0,1,0),(1,0,1)`$. We need one unit of additional savings. For each row of nonpositive entries use any index from the second nonpositive entry onward, paired with depth $`j`$ in both other rows. The available total weight on the nonpositive entries is at least

```math
                    (2p-d-3)/T\ge1 .
```

Take one unit in total. The positive entries have enough capacity.

**Case $`d=2`$.** In this and the next paragraph measure weights and savings in units of $`1/T`$. We will use each nonpositive entry once to obtain $`2T`$ savings.

If $`c\ge2`$, for each nonpositive entry with offset $`l=0`$ take both positive depths zero. At each larger offset split its unit equally between depth pairs $`(0,1),(1,0)`$. The load at depth zero in the first row is at most $`(p+a)/2\le T`$ since the other positive lengths sum to at least four. Depth one has no greater load. The same argument applies to every row.

If $`c=1`$, then $`a+b=p+1`$. For each nonpositive entry of the first or second row use depth zero in the third row and depth $`l`$ in the other positive row. This uses exactly $`T`$ units at the only positive entry of the third row and at most one unit at each of the other positive entries. Now use each of the $`T`$ nonpositive entries in the third row with depths $`(0,0)`$ at offset zero and $`(1,0)`$ elsewhere, except that if $`b>1`$ take $`(0,1)`$ at offset one. These loads fit since $`a\ge4`$ and $`T\ge6`$.

**Case $`d=4`$.** Continue to count in units of $`1/T`$. Take $`T-4`$ copies of the triple of zero depths and two copies of each permutation of $`(1,0,0)`$. These $`T+2`$ units fill depth zero and use two units at depth one in each row. We need $`2p-6`$ more savings.

Of the $`2p-4`$ nonpositive entries, omit the last in the second and third rows. These rows each have a nonpositive entry because $`b<p`$. All remaining nonpositive entries receive a unit. Initially assign depth one in both other rows. In a row of positive length $`a'`$ let $`n'`$ be its total number of these assignments. Then $`n'\le p+a'-5`$ since at least one omission is in another row. The capacity remaining at depth one is $`T-2=p-3`$. If $`a'=2`$ this suffices. Otherwise move $`\max(0,n'-(p-3))`$ assignments to depth two, always choosing nonpositive offsets $`l\ge2`$. There are at least $`n'-4`$ such assignments and the number moved is at most $`a'-2\le T`$. Each row can do this separately since both depths may be two at any such offset. This gives the required packing.

## 4. Packing when the third positive part is short

Suppose $`c<d/2`$, so $`s=a+b-p>c`$. Take the last $`s`$ positive entries in each of the first two rows and pair them in reverse order. All index sums are $`p-1`$. A useful operation on a block of $`j`$ successive pairs is to cyclically permute the second indices so that $`j-1`$ pairs have sum $`p`$ and one pair has sum $`p-j`$. Thus the exceptional pair needs a third index at least $`j`$. An unmodified pair needs a third index at least one.

**Case $`c=0`$.** Put $`w=T`$. Use third indices $`1,\ldots,s`$ if $`s<p`$. If $`s=p`$ perform the operation on a block of two pairs and assign indices zero and two there, distributing all remaining indices to the other pairs. The $`s`$ pairs give the required savings.

**Case $`c\ge3`$.** Put $`w=s/c`$. We can perform the operation on a total weight $`s/c`$ of disjoint two-pair blocks by mixing the unchanged list and the one using $`\lfloor s/2\rfloor\ge s/c`$ such blocks. Assign third index zero to all pairs of sum $`p`$, and index two to all pairs of sum $`p-2`$. Use all other positive third indices equally on the unmodified pairs. Every pair receives a positive third entry. The savings are $`2s=s+wc`$.

**Case $`c=1,\ s\ge3`$.** If $`s\le p-2`$, put $`w=s-1`$ and apply the operation to the whole list. Assign index zero to $`s-1`$ pairs and use one unit of nonpositive capacity on third indices at least $`s`$. This works because

```math
                        (p-s)(s-1)\ge T
```

by checking both ends. If $`s=p-1,p`$, put $`w=s-2`$, divide the list into two blocks as equally as possible and perform the operation on each. There is enough capacity on indices at least $`\lceil s/2\rceil`$ to cover both exceptions since $`(p-\lceil s/2\rceil)(s-2)\ge 2T`$. Either way the savings equal $`s+w`$.

**Case $`c=2,\ s\ge4`$.** Set $`w=(s-1)/2`$. Perform the operation on a block of length $`w+1`$, mixing the two nearest integer lengths equally for half-integral $`w`$. Each of the indices zero and one can now be used a total weight $`w`$, on the pairs of sum $`p`$ and the unchanged pairs respectively. The remaining pair in each list can use indices at least $`1+\lceil w\rceil`$. Indeed

```math
            w(p-1-\lceil w\rceil)\ge w(p-3/2-w)\ge T
```

by checking $`w=3/2,T/2`$. The savings equal $`s+2w`$.

**The two cases $`s=c+1`$ with $`c=1,2`$.** Use $`w=T/(p-2)`$. Apply the operation to two pairs, assigning third index zero to the pair of sum $`p`$ and one unit spread over the nonpositive indices $`2,\ldots,p-1`$ to the pair of sum $`p-2`$. When $`c=2`$ use index one for the remaining pair. This saves $`s+c`$, so we need $`1/(p-2)`$ more per positive third index. Each such index has precisely this much spare capacity.

If $`a\ge s+3`$, use the unused positive first index $`a-s-1`$ with nonpositive second indices from $`b+1`$ through $`p-1`$. These pairs have sum at least $`p`$. For $`c=1`$ there are at least two possible second indices, enough since $`2/T\ge1/(p-2)`$. For $`c=2`$ use also the second index $`b`$ when the third index is one. The total available capacity is at least $`3/T\ge2/(p-2)`$, so both third entries can be supplied.

The only case left is $`p=7,a=b=5,c=2`$. Pair unused first index one with second index six for third index zero and with second index five for third index one. Use weight $`1/10`$ on each and repeat with the first and second rows exchanged. This supplies both required increments of $`1/5`$. The list is complete, proving the lemma. $`\square`$

The supplementary [Python test](check.py) realizes each packing with exact integer weights after scaling. Running `python3 -IB check.py 79` covers 941,280 choices of lengths and cuts. This finite check plays no role in the proof.
