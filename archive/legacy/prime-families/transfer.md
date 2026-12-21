# Moving the prime to the other two windows

[Theorem](README.md) · [Rows](rows.md)

## 1. Initial cuts

Use the [statement's notation](README.md#1-statement). Write $`D=d+1`$. We use the [conditional identities](../slope-colors/affine.md#1-statement) given the ordinary and structured observations $`\mathcal Z`$ of the marker. Include all fixed residue levels, numerator tests and coefficient observations needed for [broad windows](../marked-profiles/broad.md#1-statement), passing to joint extractions. In particular the sparse pair at different centers has its product mean conditionally. We will use these conditional product means only before observing the arbitrary horizontal bits.

First, at each $`p`$ omit marker columns with $`p\mid v`$. These columns have unmarked mean $`O(1/p)`$ by the unit-coefficient assumption, hence the cost to the discrepancy is $`O(1/(pk))`$ by the conditional identities and $`m_{1,p}\ll1/k`$.

Also omit second-position labels $`w`$ divisible by $`p`$. Their discrepancy costs

```math
O(k^{-1}p^{-1/(32D^2)})+O(p^{-3}). \tag{3}
```

Indeed apply [the two-high argument](../marked-profiles/shifts.md#2-two-high-labels-and-a-unit-after-normalization) with shifts by multiples of $`m/p`$. Every hit at $`pb`$ survives these shifts with the mask at $`b`$, since its numerator changes by a multiple of $`b`$. At $`p\mid w`$ only a fraction at most $`1/p`$ of the shifts can remove a retained hit, by the same valuation test. Thus that argument applies to our separate elections. In its last step use the full bound (3) of [the broad interval estimate](../marked-profiles/broad.md#1-statement), keeping the product of means $`O(1/k)`$ on the leading error, with $`A=3`$. The factor from the shifts also costs $`O(1/(pk))`$. This gives (3).
## 2. The exact transfer

Use time modulo $`m`$. Write $`u=pt-j`$ with $`0\le u<m`$ and $`j`$ one of $`0,m,\ldots,(p-1)m`$. For the three hits at $`pb,w,v`$ with numerators $`a,n,l`$, respectively, use the new speeds $`b,w,v`$ and numerators

```math
a-jb,\quad pn-jw,\quad pl-jv.
```

The first error and mask are unchanged. The other errors are multiplied by $`p`$. The mask at $`w`$ is unchanged by $`(p,w)=1`$ and the numerator condition at $`v`$ is unchanged by $`(p,m)=1`$. Each center changes by the same map $`c\mapsto pc-j`$. Write $`n',l'`$ for the last two new numerators. The inverse condition is exactly

```math
n'\equiv w l'/v\bmod p. \tag{4}
```

Indeed $`p\nmid v`$ so $`l'`$ forces a unique $`j`$, and (4) gives integrality of the other numerator. The first numerator has no extra condition. Thus in the integral we use the new hits subject to (4) and pay a factor $`1/p`$.

For the target at time $`u`$ use the following notation.

* The hits from $`B`$ and $`V`$ in enclosing windows are denoted by $`a`$ and $`x`$ respectively, now using these letters for entire hits. Put $`a\sim p`$ for the restriction to $`I_{b,p}`$. Put $`x\sim p`$ for $`p\nmid w`$ and error in $`pI_w`$. Each enclosing interval is centered, with a fixed bound in the first count and $`O(P)`$ in the second. Write $`a\ne_* x`$ for unequal centers.
* Use one list of all columns $`i`$ in the box with error in an enclosing centered window of size $`O(P)`$. Write $`i\sim p`$ for error in $`pJ`$ with $`p\nmid v_i`$ and $`m\mid l_i`$, and $`r_i`$ for the horizontal bit.
Use the ordinary residue $`c_{pi}=l_i/v_i\bmod p`$ at $`i\sim p`$. For $`x\sim p`$ write $`u_{px}=n_x/w_x\bmod p`$ for its numerator divided by its speed. The discrepancy left after §1 equals

```math
\frac1p\,\mathbb E\sum_{i\sim p}
(r_i-\mathbb E[r_i\mid\mathcal Z])
\sum_{\substack{a\sim p,\ x\sim p\\ a\ne_* x}}
1_{\{u_{px}=c_{pi}\}}. \tag{5}
```

Indeed at each $`i`$ the conditional sparse mean before the bit is the original product of means after §1. The second position's window length increases by $`p`$ and the independent numerator condition costs $`1/p`$ since $`p\nmid w`$. The conditional identities apply at every possible residue. The target selected column count has expectation exactly $`p`$ times the original one by the same change of time with just the column.

For clarity, the transfer applies to the limiting expectations. At fixed $`p`$ the source and target tests have fixed period $`m`$ as sums. In particular, translating $`u`$ by $`m`$ adds $`m`$ to both residues in (4) and preserves their equality. In a joint extraction one may first cap the enclosing column counts on both sides in each transferred integral. The two caps are evaluated at the corresponding times under the change of variables. The products of sparse counts pass by the uniform integrability from the conditional identities, so the capped integrals pass to the joint limit. At fixed $`p`$ these caps increase to one as indicators in the limit, since all column counts are finite almost surely, also at the finitely many inverse branches. The uncapped products are integrable there by conditioning on the unmarked full column windows. This proves the equalities used in (5).
