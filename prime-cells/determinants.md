# A divisor forced on a pair of completions

[Main results and proof index](README.md)

Use Proposition 1 of [the iteration](iteration.md), with its hypotheses and limiting conventions. This argument does not need displacement estimates.

**Proposition 2.** Whenever $`g=\gamma_c>0`$, we have

```math
\boxed{\quad \gamma_a+2\gamma_b\le L+\gamma_c,\qquad
  2\gamma_a+\gamma_b\le L+\gamma_c.\quad} \tag{1}
```

The other permutations hold under the corresponding hypotheses. In particular if all three cofactor exponents are positive then

```math
2\max_i\gamma_i+\operatorname{median}_i\gamma_i-\min_i\gamma_i\le L.
```

Indeed take the smallest cofactor in the role $`c`$ and the largest in the role $`b`$. This gives $`\gamma_i\le L/2`$ for all three. If one cofactor exponent vanishes we still have $`\max_i\gamma_i\le 1-\alpha`$ by [cofactor comparison](iteration.md).

## 1. Pairing with an auxiliary prime

We prove the first inequality of (1). Write $`u=\gamma_a`$, $`v=\gamma_b`$, $`\pi=\alpha-g`$, $`\nu=\alpha-v`$, and

```math
\beta=\nu+g=\alpha+g-v\le1
```

using the earlier bound $`|g-v|\le1-\alpha`$. Suppose $`u+2v>L+g`$, or equivalently $`u+g>2\beta+1-\mu`$. Choose $`0<\ell<g`$ such that

```math
2\beta+1-\mu<\tau=u+\ell<2\beta-1-g. \tag{2}
```

Indeed $`\mu>2+g`$ and

```math
2\beta-1-g-u\ge 2\alpha-1-(1-\alpha)-2L
  =(1-\alpha)+2(\mu-5/2)>0.
```

In particular $`\tau<\beta`$.

By Proposition 1 of the iteration, fix $`A=s_a,B=s_b`$ at each $`x,y,p=p_c`$ on a further large family. Fix $`G`$ there as well, and use common signs and common dyadic speed bands in the three roles. For an edge $`i`$ write the equation as

```math
A r_i X+B q_i Y+p s_i Z_i=0,
```

where $`|r_i|=p_{a,i}`$, $`|q_i|=p_{b,i}`$, $`s_i=s_{c,i}`$, and $`X,Y,Z_i`$ are the labels divided by $`G`$. As in the iteration pair edges at these settings in order, with product weight $`p w_1 w_2`$. The pairing has large total, and the sum of the weights of pairs with any given first edge is at most a subpower times $`w_1`$.

Put

```math
k=(r_1q_2-r_2q_1)/p.
```

This is integral by the equation since $`p`$ is prime to $`AX`$. We claim the pairs with $`k\ne0`$ having a prime divisor $`d`$ of $`k`$ in $`[N^\ell,2N^\ell]`$ still have large total weight, and we can require $`(d,z_1 z_2)=1`$.

Average over primes using the original pairing weights, before deleting exceptional gcds between the two edges. For each candidate prime $`d`$, discard edges where $`d\mid z_i`$. Since the labels have polynomial height, each edge excludes only boundedly many candidates. Summing the discarded weights over $`d`$ thus gives at most a constant times the original total edge weight. All but boundedly many primes retain at least half the weight, and the interval has $`N^{\ell-o(1)}`$ primes by the prime number theorem. The primes $`|q_i|`$ and $`p`$ are larger than $`d`$ since $`\ell<g<1/2`$. Thus $`d\mid r_1q_2-r_2q_1`$ implies $`d\mid k`$. In each group $`x,y,p`$, use Cauchy on the $`d`$ residues $`r_i/q_i\bmod d`$ to pair edges with the same residue, and then use Cauchy over groups with measure $`1/p`$ as in the iteration. This yields at least $`N^{2-\ell-o(1)}`$ weight for each retained $`d`$.

If $`k=0`$ then $`r_1=r_2`$ and $`q_1=q_2`$ by primality, coprimality and the fixed signs. Thus $`s_1 z_1=s_2 z_2`$. Given the first edge this gives subpower many $`s_2`$, each costing $`p\sum w_2\le N^{-g+o(1)}`$ by the opposite cap at $`x,y`$ with $`p s_2\mid c_2`$. Since $`\ell<g`$, these pairs are negligible in each prime count. Each nonzero $`k`$ is counted at most subpower many times by the divisor bound. We can therefore keep a single eligible $`d`$ per selected pair, retaining large total weight.

Only now impose the gcd deletions on the selected pairs. As in §2 of the iteration we can require

```math
(q_1,q_2),\ (s_1,s_2),\ (s_1,Z_2),\ (s_2,Z_1)=N^{o(1)}.
```

For the first gcd, if $`q_2=q_1`$ carried large weight, choose at each setting a first edge maximizing the second-edge weight with this equality. The marginal bound then specifies $`|q_2|`$ by $`x,y,p`$ on a large family, contradicting Proposition 1. For the other gcds use the opposite caps. Each fixed positive exponent cutoff can be dealt with on the whole selected family. There is no need to bound the exceptions separately at each $`d`$.

## 2. The new triples

Elimination gives

```math
A k X+ q_2 s_1 Z_1-q_1 s_2 Z_2=0.
```

Write $`B_1=q_2 s_1`$, $`B_2=q_1 s_2`$, $`C=A k`$ and $`D=A d`$. Thus $`[B_i]=\beta`$, $`D\mid C`$, $`[D]=\tau`$, and $`[C]\le\beta`$ by the inequality $`|k|\le2\max |r_i q_j|/p`$. If $`t=[M/z_i]>0`$ then $`x`$ is fast and the equation improves this to $`[C]\le\beta-t`$. Both $`z_i`$ have the same speed exponent since the original triples were in common dyadic bands. In the other case use $`t=0`$.

The gcds

```math
(B_1,B_2),\ (B_i,X),\ (B_2,Z_1),\ (B_1,Z_2),\ (D,Z_i),\ (X,Z_i)
```

are all subpower. These use the original gcd deletions, those in §1 and the restriction $`d\nmid z_1 z_2`$. The coefficient opposite $`x,z_1`$ is $`B_2`$ and conversely. At every $`x,z_1`$ and for every fixed positive integer $`n`$ we have the opposite cap

```math
\sum_{\text{pairs with }n\mid B_2} p w_1 w_2\le N^{o(1)}/n. \tag{3}
```

Indeed for each splitting $`n=n_1 n_2`$ with $`n_1\mid q_1`$ and $`n_2\mid s_2`$ use the old cap at $`x,z_1`$ for $`n_1\mid b_1`$ and at $`x,y`$ for $`p n_2\mid c_2`$. The analogous cap holds at $`x,z_2`$. At any fixed $`x,G,z_1,z_2`$, the aggregate weight is at most $`N^{-\beta+o(1)}`$ by the height check in §1 of the iteration, since $`2\beta<\mu`$. No cap is assumed at $`z_1,z_2`$.

## 3. A two-edge count with a single cap

We show that on a further large family, the prime $`|q_1|`$ is specified by $`z_1,z_2,G,D`$. Write $`Q=(Z_1,Z_2,|C|)`$, $`e=[Q]`$ and use

```math
m=Z_1/Q,\quad U=Z_2/Q,\quad C'=C/Q,\quad D'=D/(D,Q).
```

As in [the small-height lemma](small.md), put $`J=(Z_1,Z_2)`$. We have $`J\mid CX`$ and $`Q=(J,|C|)`$, so $`(m,U)=J/Q\mid X`$ and hence $`(m,U)=N^{o(1)}`$ by $`(X,Z_1)=N^{o(1)}`$. The congruence $`B_2 U\equiv C' X\pmod m`$ gives $`(C',m)=N^{o(1)}`$ from $`(X,m),(B_2,m),(U,m)=N^{o(1)}`$. We also have $`(B_2,C')=N^{o(1)}`$ since their gcd divides $`B_1 m`$. As $`D\mid C`$, cancelling $`(D,Q)`$ gives $`D'\mid C'`$, and $`(D,Q)\le(D,Z_1)=N^{o(1)}`$ gives $`[D']=\tau`$. This allows common factors of $`D`$ and $`Q`$.

Call $`z_1,z_2,G,Q,D`$ the middle data. There are at most $`N^{2+\tau+o(1)}`$ settings and both $`G,Q`$ divide $`z_1`$. Choose $`F\mid |B_2|`$ and $`T\mid |C'/D'|`$ specified by the middle data with $`[FT]=f+j`$ maximal on a further large family, where $`f=[F]`$, $`j=[T]`$. Use the diagonal convention of §2 of the iteration and take $`F,T`$ single valued. At each setting let $`M_*`$ be the aggregate remaining weight. Pair its triples in order with the product of their weights divided by $`M_*`$. Each marginal equals the old weight, so the total stays large. We may first restrict to $`M_*\ge N^{-\tau-o(1)}`$ by the bound on the number of settings, choosing the vanishing exponent loss slowly.

Use residuals $`R=B_2/F`$, $`S=C'/(D'T)`$. Among paired triples $`(i,j')`$ the gcds $`(R_i,R_{j'})`$ and $`(S_i,S_{j'})`$ can be assumed subpower after a negligible loss. Indeed, otherwise choose at each setting one first triple maximizing the second-triple weight sharing a fixed-width large gcd with the indicated residual. Since the normalized pairing averages over first triples at each setting, this specifies a positive-exponent divisor of the second residual by the middle data on a large family, contradicting maximality. Within either triple $`(R,S)`$ is subpower too. Dropping the normalization $`1/M_*`$ now gives a lower bound $`N^{2-\tau-o(1)}`$ for the sum of the unnormalized products.

Fix $`z_1,G,Q`$ and the two endpoint labels $`x_i,x_{j'}`$. There are at most $`N^{3+o(1)}`$ choices. Multiply $`F R_i U\equiv D'T S_i X_i\pmod m`$ by $`R_{j'}`$, do the same with the two indices interchanged and subtract. Cancelling $`D'T`$ gives

```math
R_i S_{j'} X_{j'}\equiv R_{j'} S_i X_i\pmod m
```

up to dividing the modulus by $`(D'T,m)=N^{o(1)}`$, since $`D'T\mid C'`$. The residual products $`R_i S_{j'}`$ and $`R_{j'} S_i`$ have subpower gcd by the within-triple and across-triple bounds, and each has magnitude at most $`N^{2\beta-t-e-\tau-f-j+o(1)}`$. In comparing two solutions, use the common reduced modulus, losing at most the product of the two subpower losses. The fixed endpoint factors $`X_i,X_{j'}`$ have subpower gcd with $`m`$. Thus the cross determinant of the two residual ratios is divisible by $`m`$ up to subpowers.

For the spacing count split into ratios of absolute value at most one and their reciprocals, so the slopes have bounded range even with only upper size bounds on the products. Using $`[m]=\mu-t-e`$ as in §3 of the small-height lemma gives at most

```math
N^{(4\beta-2\tau-2f-2j-\mu-t-e)_++o(1)}
```

choices for the ordered residuals, including their factorizations.

For each choice the first triple costs at most $`N^{-\beta+f+o(1)}`$ by (3) with $`|R_i|\mid B_2`$. Each first triple fixes $`z_2`$ and the middle data. The second costs at most $`N^{-\beta+o(1)}`$ by the aggregate bound of §2, with no further summation over middle settings. Comparing to the lower bound yields

```math
2\beta-\tau\le 1+f+(4\beta-2\tau-2f-2j-\mu-t-e)_+.
```

If the positive part has strictly positive argument, rearranging gives $`\tau\le 2\beta+1-\mu-f-2j-t-e`$, impossible by (2). Hence

```math
f\ge2\beta-1-\tau>g.
```

As $`|B_2|=|q_1|s_2`$ with $`[s_2]=g`$, the factor $`F`$ must contain the prime $`|q_1|`$. The middle data thus specify it. Dropping $`Q`$ from the data costs only subpowers since $`Q\mid z_1`$. Repeat with $`z_1,z_2`$ swapped on the surviving large family to specify $`|q_2|`$ as well.

## 4. Contradiction

Fix $`z_1,z_2,G,D`$ and the specified prime choices, in at most $`N^{2+\tau+o(1)}`$ ways. Now

```math
q_2 s_1 Z_1\equiv q_1 s_2 Z_2\pmod D.
```

The scalar coefficients $`q_2 Z_1,q_1 Z_2`$ of $`s_1,s_2`$ are coprime to $`D`$ up to subpowers. For example $`(q_2,D)`$ is subpower by the original gcd deletion for $`q_2,A`$, and $`|q_2|>d`$. As $`(s_1,s_2)=N^{o(1)}`$, the same spacing argument gives at most $`N^{(2g-\tau)_++o(1)}`$ possibilities for $`s_1,s_2`$. For each choice $`X`$ divides the nonzero integer $`q_1 s_2 Z_2-q_2 s_1 Z_1`$, so only subpower many $`x`$ occur. The aggregate bound of §2 now gives at most

```math
N^{2+\max(\tau,2g)-\beta+o(1)}
```

weight. This is negligible since $`\tau<\beta`$ and $`g<1/2<\nu=\beta-g`$. This contradiction proves the first inequality of (1), and swapping $`x,y`$ gives the other.
