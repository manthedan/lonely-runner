# A common grid from three moduli of coefficient size

[Main results and proof index](README.md)

Let $`0<\alpha\le1`$, $`H=N^\alpha`$, and let $`Q_1,Q_2,Q_3`$ be positive integers of size $`H N^{o(1)}`$, with pairwise gcds $`N^{o(1)}`$. Take three lists $`\mathcal L_i`$ of at most $`N^{1+o(1)}`$ distinct positive integers each, all of polynomial height. An edge is a triple of list entries $`(n_1,n_2,n_3)`$, one from each respective list, carrying a chosen integer relation

```math
Q_1 a_1 n_1+Q_2 a_2 n_2+Q_3 a_3 n_3=0,\qquad
0<|a_i|\le H N^{o(1)}. \tag{1}
```

All subpower estimates below are uniform. Require

```math
(a_i n_i,Q_j)=N^{o(1)}\qquad (i\ne j).
```

**Theorem.** Suppose there are at least $`N^{2+\alpha-o(1)}`$ edges. Then there exists a positive integer $`d`$ such that at least $`N^{2+\alpha-o(1)}`$ edges satisfy, in all three slots,

```math
d\mid n_i,\qquad n_i/d\le N^{1+o(1)}. \tag{2}
```

In particular all three lists have $`N^{1-o(1)}`$ entries in this common grid.

This result requires no weight or cap on opposite divisibility, no primitivity and no hypothesis on the gcds between different entries. We first give the proof for coprime moduli.

## 1. One list at a time

Call a family large if it has at least $`N^{2+\alpha-o(1)}`$ edges. At a fixed pair of entries the number of edges is at most $`H N^{o(1)}`$.
Indeed for fixed $`n_1,n_2`$ choose $`a_1`$. Then $`a_2`$ lies in one residue class modulo $`Q_3/(Q_3,n_2)`$ from (1), leaving subpower choices. The remaining product is determined and nonzero, giving subpower choices for $`n_3`$ by factoring. Hence each one entry costs at most $`N^{1+\alpha+o(1)}`$ edges. Deleting all first entries with less than $`N^{1+\alpha-o(1)}`$ edges with a slow cutoff preserves largeness.

Apply [the residue triangle argument](cells.md) on this reduced family. By its §6 there are $`N^{1+\alpha-o(1)}`$ pairs $`(n_1,a_1)`$ with

```math
a_1 n_1=F(a_1 n_1\bmod Q_2)+G(a_1 n_1\bmod Q_3)+Q_2 Q_3 u,
  \qquad u\in U,
```

where $`F,G`$ are integer functions, and $`U`$ is symmetric with $`|U+U|\le (N/H)N^{o(1)}`$. Fix the sign of $`a_1`$, and by the count restrict $`|a_1|`$ to size $`H N^{o(1)}`$, retaining this number of pairs.

Fix also

```math
g=(a_1 n_1,Q_2 Q_3),\qquad
g_n=(n_1,Q_2 Q_3),\qquad g_h=g/g_n
```

at subpower cost. Put

```math
n=n_1/g_n,\quad h=|a_1|/g_h,\quad M=\operatorname{sgn}(a_1) g,\qquad
q=Q_2/(Q_2,g),\quad r=Q_3/(Q_3,g).
```

Then $`(nh,qr)=1`$. By composing the functions with multiplication by $`M`$ back to the original moduli and replacing $`U`$ by $`gU`$, we have exactly the representation in [compression](compress.md). For $`0<\alpha<1`$, use [that proof](compress.md) when $`\alpha>1/3`$ and [shorter multipliers](small.md) when $`\alpha<1/2`$, followed in either case by [the interval argument](wide.md). For $`\alpha=1`$ simply fix $`u`$ by its subpower number of possibilities and absorb the correction into $`F`$, then use [the exact residue theorem](paths.md).

In every case we obtain $`N^{1-o(1)}`$ first labels $`n_1`$ in a grid $`d_1[1,N^{1+o(1)}]`$, restoring the factor $`g_n`$. Since each of these entries was retained after the low-degree deletion, restricting to them preserves largeness of the edge family. Repeat on this family at the second role, then at the third. We now have a large family with

```math
n_i=d_i m_i,\qquad m_i\le N^{1+o(1)}.
```

## 2. Comparing the three grids

For any $`i\ne j`$ we have $`(Q_i,d_j)=N^{o(1)}`$. We can also impose $`(d_i,m_j)=N^{o(1)}`$ after a negligible loss. In fact for fixed $`\eta>0`$ there are at most $`N^{1-\eta+o(1)}`$ integers $`m_j`$ in range sharing a divisor above $`N^\eta`$ with $`d_i`$, by the divisor bound, and the one-entry estimate applies. Send $`\eta`$ slowly to zero.

We claim $`d_1/(d_1,d_2)=N^{o(1)}`$. Otherwise on a subsequence this ratio is at least $`N^\nu`$ for some $`\nu>0`$. Fix $`m_2,m_3`$ and consider the lattice

```math
sQ_2 d_2 m_2+tQ_3 d_3 m_3\equiv0\bmod Q_1 d_1.
```

Its index is at least $`H N^{\nu-o(1)}`$ by considering the gcd of $`Q_2d_2m_2`$ with $`Q_1d_1`$ and our deletions. If the coefficient pairs in the box of radius $`H N^{o(1)}`$ span the plane, the usual lattice count with two independent vectors gives at most $`H N^{-\nu+o(1)}`$ of them.

In the line case consider a generator of the lattice on that line. For fixed $`0<\eta<\alpha/4`$, if its maximum norm exceeds $`N^\eta`$ we have at most $`H N^{-\eta+o(1)}`$ possibilities. Otherwise fix this generator $`(s,t)`$, both entries nonzero, and fix $`m_3`$. Reducing the displayed congruence modulo $`Q_1`$ forces $`m_2`$ into a class of period at least $`H N^{-\eta-o(1)}`$. Even over all these generators the number of pairs $`m_2,m_3`$ is therefore at most

```math
N^{2-\alpha+3\eta+o(1)}.
```

At each such pair the line gives at most $`H N^{o(1)}`$ choices of coefficients. A zero span or axis gives no admissible pair.

In every case fixing the labels two and three and their coefficients determines $`a_1 n_1`$ and hence gives only subpower choices for $`n_1`$. The bounds contradict largeness. This proves the claim. Permuting the roles gives $`d_i/(d_i,d_j)=N^{o(1)}`$ throughout, so $`d=\gcd(d_1,d_2,d_3)`$ has $`d_i/d=N^{o(1)}`$ as desired.

If the moduli have pairwise subpower gcds, assign each prime to a modulus of maximal valuation and retain its full power only there. Move the removed factors, each subpower, into the corresponding labels. The conditions persist with coprime moduli. If the returned divisor is $`d'`$ and the factors moved into the labels are $`b_1,b_2,b_3`$, the divisor $`d'/(d',b_1b_2b_3)`$ works on the original labels.

## 3. Consequence for the weighted reduction

Consider the [weighted triple setting](../three-omissions/README.md#1-weighted-triples). For completeness we give all the needed conditions. Take a family of ordered triples of distinct positive integers from a set of size at most $`N^{1+o(1)}`$ and polynomial height. Each triple has one relation $`\sum_i a_i x_i=0`$ with $`|a_i|=H N^{o(1)}`$ and a weight $`0\le w\le 1/\max_i|a_i|`$. Require total weight at least $`N^{2-o(1)}`$. At each fixed pair of entries, for every positive integer $`b`$, assume the summed weight over completions with $`b`$ dividing the coefficient of the third entry is at most $`N^{o(1)}/b`$.

Write $`G=\gcd(x_1,x_2,x_3)`$, $`X_i=x_i/G`$. Assume $`(X_i,X_j)=N^{o(1)}`$ at all edges for $`i\ne j`$, and $`\max_i X_i=N^{\mu+o(1)}`$. Suppose that there are at most $`N^{o(1)}`$ choices of a tuple of divisors $`Q_i\mid X_i`$ of size $`H N^{o(1)}`$ covering the family. Then

```math
\mu\le 1+\alpha. \tag{3}
```

There is no lower bound on $`\mu`$ besides what follows from the hypotheses.

Indeed, fix one divisor tuple on a family still of weight $`N^{2-o(1)}`$. Its moduli have pairwise subpower gcds by the normalized pair gcd bounds. We may impose $`(a_i,x_j)=N^{o(1)}`$ whenever $`i\ne j`$, by listing divisors of $`x_j`$ and applying the opposite cap at fixed labels in the two roles other than $`i`$. More precisely, for fixed $`\eta>0`$ the loss for gcd above $`N^\eta`$ is at most $`N^{2-\eta+o(1)}`$, and we decrease $`\eta`$ slowly. There are now at least $`N^{2+\alpha-o(1)}`$ edges by the weight cap.

One $`G`$ supplies at least $`N^{2+\alpha-o(1)}`$ edges. Indeed, if $`m_G`$ counts candidate speeds divisible by $`G`$, then $`\sum_G m_G\le N^{1+o(1)}`$ by the divisor bound. The two-entry count of §1 applied at this $`G`$ to $`n_i=X_i/Q_i`$ gives at most $`H m_G^2 N^{o(1)}`$ edges. Thus one may discard $`G`$ with $`m_G`$ below a slowly vanishing power times $`N`$ and pigeonhole the rest.

Now apply the theorem. The divisor $`d`$ in (2) must be one since $`\gcd(X_1,X_2,X_3)=1`$. Thus on the returned large family $`X_i\le N^{1+\alpha+o(1)}`$ in every role. This proves (3). In fact $`\mu=1+\alpha`$ by the number of distinct entries required at each role and $`Q_i=H N^{o(1)}`$.
