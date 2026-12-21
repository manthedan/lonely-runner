# One bound and the unweighted count

[Main results and proof index](README.md)

Use the ordinary triple hypotheses of [the statement](README.md). We need only the cap at $`x,y`$ on $`c`$. We adapt [quotient recovery](../prime-pairs/quotient.md) and [the single-cap argument](../prime-pairs/single.md), using the anchored graph theorem twice. We give the proof to specify exactly where the lower threshold applies.

Suppose on a large family the largest prime factor of $`|c|`$ has exponent at most $`\eta=\nu^3/4096`$. Keep fixed signs and common dyadic bands of the labels. Use $`X=x/G,Y=y/G,Z=z/G`$ with $`G=\gcd(x,y,z)`$. Write $`M`$ for a common dyadic upper endpoint on the maximum, so $`[M/G]=\mu\ge2+\nu`$.

The cap on $`c`$ gives $`(c,xy)=N^{o(1)}`$ after deletions, by summing the bound over divisors of each $`xy`$ above $`N^\epsilon`$ and sending $`\epsilon`$ to zero slowly. Likewise the square deletion in [Prediction §1](prediction.md) applies. Write $`d`$ for $`|c|`$ with its part on primes of $`x`$ removed. Then $`(d,X)=1`$ and $`|c|/d`$ is subpower, so $`[d]=\alpha`$.

## 1. Recovering a quotient

At $`x,G`$ record the cell $`W`$ of the number $`Y/d`$. The cell consists of its residue modulo $`X`$, using the inverse of $`d`$, and its real bin in consecutive half-open intervals of width $`XN^{-\alpha}`$.

**Claim.** On a further large restriction $`x,G,W`$ specify $`y,d`$.

Take a divisor $`F`$ of $`d`$ specified by $`x,G,W`$ with maximal exponent on further large restrictions. Fix one $`F`$ per setting by keeping a most productive choice. Put $`r=d/F`$ and $`h'=[r]`$. If $`h'=0`$, $`d`$ is specified, hence so is $`y`$. Indeed $`Y`$ is then restricted to a residue modulo $`X`$ and a real interval of length at most $`XN^{o(1)}`$.

Suppose $`h'>0`$. In each setting $`x,G,W`$ of total weight $`m>0`$ take ordered pairs of edges with weights $`w_1 w_2/m`$. Each marginal retains exactly its original weight. No positive-exponent divisor of $`r_2`$ is specified by the first edge on any further large family of pairs. Otherwise for each setting choose a first-edge list capturing the largest total weight of second edges. These lists retain at least the weighted average captured in the pairing, so they specify such a divisor on a large family of single edges. Multiplication by $`F`$ contradicts maximality. One can take a common exponent band and choose any qualifying divisor from a list when several work. It follows in particular that $`(r_1,r_2)`$ is subpower after restriction, by listing all divisors of $`r_1`$.

Equality of the cells gives

```math
r_2Y_1\equiv r_1Y_2\pmod X,\qquad
|r_2Y_1-r_1Y_2|\le X N^{h'+o(1)}. \tag{1}
```

For the congruence divide the cross product by the unit $`F`$ modulo $`X`$. For the real bound multiply the bin width by $`d_1d_2/F`$. Take the new graph anchored at $`x`$ with endpoints $`y_1,y_2`$ and multipliers $`r_2,-r_1`$. Equation (1) supplies an integer anchor coefficient, possibly zero. Use the same $`G,M,\mu`$. The two endpoint speed exponents meet the anchored assumptions because a slow $`x`$ requires both original endpoints fast. We have $`(X,Y_i)=N^{o(1)}`$ by hypothesis and $`(r_i,XY_i)=N^{o(1)}`$ by the initial deletions.

At fixed $`x,y_1`$ the opposite multiplier in this graph has absolute value $`r_1`$, a divisor of $`c_1`$. Thus the first marginal gives the cap there. Likewise the other marginal gives the cap at $`x,y_2`$. We have a large [anchored graph](paths.md#1-the-anchored-setting) with exponent $`h'\in(0,1]`$ for its two multipliers, neither of which can have a prime larger than $`N^{\eta+o(1)}`$. This contradicts [the graph theorem](crossing.md), proving the claim.

## 2. Supplying the second bound

At fixed $`x,z,|b|`$ guess $`G\mid x`$ and $`c/d`$ from subpower lists. The original equation shows

```math
b(Y/d)\equiv-(c/d)Z\pmod X,\qquad
|b(Y/d)+(c/d)Z|\le |a|X/d.
```

Since $`(b,X)\mid cZ`$, this gcd is subpower. Thus there are only subpower many possible residues of $`Y/d`$ modulo $`X`$. The bound on the right gives only subpower many real bins since $`[b]=[d]=\alpha`$ and $`|a|\le N^{\alpha+o(1)}`$. By the claim there are only subpower many $`y`$ on this restriction.

The individual bound and the single assignment on each triple now give aggregate weight at most $`N^{-\alpha+o(1)}`$ at each $`x,z,|b|`$. Summing over $`|b|`$ divisible by $`n`$ gives the cap at $`x,z`$ on $`b`$. In particular after further negligible deletions $`(b,xz)=N^{o(1)}`$. As $`(b,c)\mid x`$ by primitivity, it too is subpower. The original triples now satisfy all anchored hypotheses with anchor $`x`$. The same [graph theorem](crossing.md) contradicts our assumption on $`c`$.

## 3. No weights assumed

For every $`x,y`$ and each distinct $`j=|c|`$ in the unweighted statement choose one witnessing completion and give it weight $`1/h`$. There is no assignment conflict. On a single triple two independent relations would have a cross product equal to a nonzero integral multiple of $`(X,Y,Z)`$. This is impossible since $`2\alpha\le 2<\mu`$. Proportional primitive relations give the same $`j`$. The cap on $`c`$ follows from

```math
\sum_{n\mid j,\ j\le N^{1+o(1)}}\frac1j
  \le N^{o(1)}/n.
```

As $`1/h=N^{-o(1)}/j`$, the reciprocal sum cannot have size $`N^{2-o(1)}`$ even along a subsequence. This proves the asserted power saving.
