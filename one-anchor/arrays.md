# Resampling the three prime assignments

[Main results and proof index](README.md)

We complete the proof of [Theorem 1](anchor.md). Suppose the counterexample of maximal limiting height exists. Keep all specifications and colors from the reduction to three primes. Work after passage to dyadic bands as needed, keeping notation $`u_i=v_i`$, $`u_1+u_2+u_3=\alpha`$, with $`\alpha>9/10`$. Write $`L=2\alpha+1-\mu<\alpha/2`$. Given any distinct $`i,j,k`$, the two assignments are

```math
Q_i=f_i(x,y,P_j,P_k),\qquad P_i=g_i(x,z,Q_j,Q_k).
```

The functions are taken single valued by restriction. The primes $`P_i`$ divide $`|c|`$ and the primes $`Q_i`$ divide $`|b|`$. None of the three primes on either side is specified by just one of the two indicated prime arguments together with the speed pair, on any large restriction.

## 1. Entropies and large restrictions

For a discrete variable $`B`$ with probabilities $`p_b`$, take the normalized Shannon entropy $`H_N(B)=-\sum_{p_b>0}p_b\log_N p_b`$. Write $`H`$ for its limiting value on a subsequence, using $`H(B\mid A)=H(A,B)-H(A)`$ for conditional entropy and $`I(B;C\mid A)=H(B\mid A)-H(B\mid A,C)`$ for conditional mutual information. We use only the chain rule, the support bound and the decrease of conditional entropy under conditioning. All variables here take only polynomially many values so further limits can be taken for any fixed finite collection. Equivalently one can use entropy before taking limits, with errors $`o(1)`$ for subpower lists.

First arrange stability under later large restrictions for all subvectors of

```math
(x,y,z,P_1,P_2,P_3,Q_1,Q_2,Q_3).
```

Normalize the original weight to probability. For each subvector $`A`$, restrict the original marginal probability of the occurring value to a dyadic band $`N^{-d_A+o(1)}`$, simultaneously for the finitely many subvectors, keeping probability $`N^{-o(1)}`$. Values with probability below $`N^{-C}`$ may be discarded for sufficiently large fixed $`C`$ by the polynomial support. For any later probability measure supported on this restriction and dominated by $`N^{o(1)}`$ times the original one, all such entropy limits are $`d_A`$. Indeed each value has probability at most $`N^{-d_A+o(1)}`$ and the support has size at most $`N^{d_A+o(1)}`$. Moreover at each value of $`A`$, the possible $`B`$ number at most $`N^{d_{A,B}-d_A+o(1)}`$, by summing the original probabilities of all retained $`(A,B)`$ there. In particular $`H(B\mid A)=0`$ gives a uniform specification. This arrangement also applies to every single-edge marginal of the tuples below.

The opposite caps give

```math
H(x,y,P_1,P_2,P_3)=H(x,z,Q_1,Q_2,Q_3)=2+\alpha.
```

For example a given setting on the left costs at most $`N^{-\alpha+o(1)}`$ in the original weights by the divisor $`P_1P_2P_3`$. These entropies equal the sums of all individual size bounds. Thus the variables within either displayed group are independent at the level of limiting exponents. In particular functions of disjoint sets of prime arguments are independent in this sense given the corresponding speed pair. We can also condition on any arguments shared by the functions. For example, with $`D=(x,y,P_i)`$, functions $`F(D,P_j)`$ and $`G(D,P_k)`$ satisfy $`I(F;G\mid D)\le I(P_j;P_k\mid D)=0`$ by the conditional chain rule and nonnegativity of mutual information.

For distinct indices use

```math
r_{ij}=H(P_i\mid x,z,Q_j),\qquad s_{ij}=H(Q_i\mid x,y,P_j).
```

Both numbers are strictly positive by the single-prime exclusions and the stability arrangement. Because $`P_i`$ uses only $`Q_j,Q_k`$ given $`x,z`$, we have $`r_{ij}\le u_k`$, and likewise $`s_{ij}\le u_k`$. The limits remain fixed in all arguments below, including when further subsequences of a tuple family are used. The aim is to show $`u_i=\alpha/3`$ for all three indices, then $`r_{ij}=s_{ij}=\alpha/3`$ for every $`i\ne j`$. This will allow recovery of a missing prime in the last count.

## 2. Repeated samples at a fixed pair of primes

Fix $`i`$ and put $`d=P_jP_k`$. At each $`x,y,d`$ take a fixed number $`K`$ of ordered edges with repetitions, with weights $`d^{K-1}\prod_l w_l`$. Their total is large by Hölder since $`\sum 1/d\le N^{2+o(1)}`$ over the settings. Each nonempty marginal is dominated by a subpower times the corresponding shorter tuple weight by $`d\sum w_l\le N^{o(1)}`$. The colors recover the ordered pair $`P_j,P_k`$ from $`d`$. The slots are independent conditional on the setting before any further restrictions. We use only marginal bounds after restricting.

Apply the two alternatives in [the projection argument, §4](anchor.md) to every ordered pair of samples with increasing indices. Use the **actual** marginal weights of the current tuples. Each such marginal has large total and is dominated as above, so the projected graphs have the requisite two caps after any of these restrictions. A further large restriction of a marginal lifts to one of the full tuples. This permits keeping all these specifications simultaneously. The color of each pair of indices records the chosen alternative on the whole retained family. For any fixed $`n`$ we may choose $`K`$ sufficiently large by the finite two-color Ramsey theorem to obtain $`n`$ samples with a common color for all increasing pairs. Indeed for the elementary bound one may repeatedly choose one vertex and retain at least half of its remaining neighbors in one color, doing this $`2n`$ times with $`K`$ sufficiently large and then choosing $`n`$ of the selected vertices with the same color retained. Keep those samples in increasing order and pass to their actual marginal.

Write $`U_l=P_{i,l}`$, $`V_l=Q_{j,l}`$ for $`1\le l\le n`$. If the common color is different indices put $`D_l=(x,z_l,Q_{k,l})`$. If it is same indices put $`D_l=(x,z_l,Q_{j,l})`$. For either choice, for every $`l<m`$ the pair specifications give

```math
H(V_m\mid D_l,U_m)=0 .\tag{1}
```

Also $`U_{\ne l}`$ has full entropy $`(n-1)u_i`$ given the entire $`l`$-th edge. Indeed each omitted coordinate with its $`U_m`$ prescribed costs at most $`N^{-u_i+o(1)}`$ in the weights $`d w_m`$ by the cap on $`d U_m\mid c_m`$. To see that this remains true in entropy after restriction, fix the $`l`$-th edge and take the most productive retained vector of the other $`U`$'s there. The total weight so selected is at most $`N^{-(n-1)u_i+o(1)}`$ times the initial total by the tuple bound. For the retained normalized law let $`E_l`$ record the speed and coefficient data of edge $`l`$ with its prime assignments, merging parallel copies with identical data. Write $`P_*(E_l)`$ for the largest conditional probability of a vector of the other $`U`$'s. Since the retained total is large, the bound gives $`\mathbb E P_*(E_l)\le N^{-(n-1)u_i+o(1)}`$. Thus

```math
H_N(U_{\ne l}\mid E_l)\ge\mathbb E[-\log_N P_*(E_l)]
  \ge-\log_N\mathbb E P_*(E_l)\ge(n-1)u_i-o(1).
```

The support bound gives the reverse inequality up to $`o(1)`$. Consequently adding $`U_{\ne l}`$ to any conditioning on the $`l`$-th edge data changes entropies of other data from that edge by zero in the limit.

There is an index $`l`$ with

```math
H(V_l\mid U_1,\ldots,U_n,V_{l+1},\ldots,V_n)\le 4/n .\tag{2}
```

Indeed the sum over $`l`$ is $`H(V_1,\ldots,V_n\mid U_1,\ldots,U_n)`$ by the reverse chain rule. All $`V`$'s are determined by the $`U`$'s and the common $`x,y,P_k`$, of entropy at most $`2+u_k<4`$.

### Different indices

Here (1) and (2) give

```math
H(Q_{j,l}\mid x,z_l,Q_{k,l},P_{i,l})
  = H(V_l\mid D_l,U_1,\ldots,U_n)\le4/n.
```

The equality uses the full conditional entropy just proved. Since $`Q_{j,l}`$ has full exponent $`u_j`$ given $`D_l`$, and $`P_{i,l}`$ is a function of $`D_l,Q_{j,l}`$, this gives

```math
r_{ik}\ge u_j-4/n.
```

Interchanging $`j,k`$ in the same tuple family gives $`r_{ij}\ge u_k-4/n`$ as well.

### Same indices

Now $`V_l`$ is among the entries of $`D_l`$. Set $`T_l=(U_{\ne l},V_{l+1},\ldots,V_n)`$. By (1), this is specified by $`D_l,U_{\ne l}`$. We obtain

```math
\begin{aligned}
  r_{ij}
  &=H(U_l\mid D_l,U_{\ne l})\\
  &\le H(U_l\mid V_l,T_l)\\
  &=H(U_l\mid T_l)+H(V_l\mid U_l,T_l)-H(V_l\mid T_l)\\
  &\le u_i+4/n-s_{jk}.
\end{aligned}
```

In the last line we used (2) and $`H(V_l\mid T_l)\ge H(V_l\mid x,y,P_k,U_{\ne l})=s_{jk}`$. Indeed $`T_l`$ is specified by $`x,y,P_k,U_{\ne l}`$ and adding the other $`U`$'s costs no entropy of data from edge $`l`$. The roles of $`j,k`$ can be interchanged.

At least one color occurs for arbitrarily large $`n`$. Since the single-edge entropies stay fixed, we have for each $`i`$ at least one of the two alternatives

```math
\begin{array}{ll}
  \text{D}:& r_{ik}=u_j,\quad r_{ij}=u_k,\\
  \text{S}:& u_j=u_k,\quad r_{ij}+s_{jk}\le u_i,\quad r_{ik}+s_{kj}\le u_i.
\end{array}\tag{3}
```

Sampling at the other end gives the same alternatives with $`r,s`$ interchanged. The extraction uses only fixed $`n,K`$ at any one time.

## 3. Equalizing the exponents

Take $`i`$ with smallest $`u_i`$. If some $`u_j>u_i`$, alternative D at $`i`$ is impossible because $`r_{ik}\le u_i`$. Hence S holds there and $`u_j=u_k>u_i`$. The reversed alternatives at $`j`$ must use D since its other exponents differ. Thus $`s_{jk}=u_i`$, contrary to $`r_{ij}+s_{jk}\le u_i`$ with $`r_{ij}>0`$. Consequently

```math
u_1=u_2=u_3=u=\alpha/3>3/10.
```

## 4. A conditional lower bound in the equal case

We claim that $`s_{ij}>u/2`$ for every $`i\ne j`$, and likewise $`r_{ij}>u/2`$. Suppose $`s=s_{ij}\le u/2`$. At each $`x,y,P_j,Q_i`$ of remaining mass $`M_*>0`$, take all ordered pairs with weights $`w_1w_2/M_*`$. The two edges have the same $`G`$ by the earlier choice at $`x,y`$. The total is large with unchanged marginals. The number of settings is at most $`N^{2+u+s+o(1)}`$ by §1. Discard settings of mass below $`N^{-u-s-\eta}`$ with $`\eta\to0`$ slowly enough that the loss $`N^{2-\eta+o(\eta)}`$ is negligible compared to the retained total. In particular unnormalized product weight is at least $`N^{2-u-s-o(1)}`$ on any further large restriction of the normalized pairs.

Write $`b_l=Q_i R_l,\ c_l=P_j S_l`$ with fixed signs as before. We may require $`(R_1,R_2)`$ and $`(S_1,S_2)`$ subpower after a negligible deletion. Indeed none of the four remaining prime roles $`Q_j,Q_k,P_i,P_k`$ has entropy zero conditional on $`x,y,P_j,Q_i`$.

* Since $`Q_i`$ uses only $`P_j,P_k`$ given $`x,y`$, the independent input $`P_i`$ stays of full entropy $`u`$. The remaining input $`P_k`$ has entropy $`u-s`$ by the chain rule.
* $`Q_k`$ depends on $`P_i,P_j`$ and so has unchanged entropy $`s_{kj}>0`$ when $`Q_i`$, a function of $`P_j,P_k`$, is added to the conditioning $`x,y,P_j`$.
* For $`Q_j`$ condition further on $`P_k`$. This already supplies $`Q_i`$. Its remaining entropy is $`H(Q_j\mid x,y,P_j,P_k)=s_{jk}>0`$ since $`Q_j`$ uses $`P_i,P_k`$ and $`P_j`$ is independent of those inputs given $`x,y`$.

For the deletion argument, if a positive-exponent prime in one of these roles on the second edge were specified by the first on a large pair restriction, at each setting choose a first edge whose list covers maximum second-edge weight. The normalized pairing averages that weight over the first edges. The resulting lists would therefore specify the prime by the setting on a large restriction of original edges, impossible by stability and the positive entropy above. The disjoint color classes and subpower remainders now give both gcd claims.

Elimination gives

```math
\frac{a_1R_2-a_2R_1}{P_j}X+R_2S_1 Z_1-R_1S_2 Z_2=0
```

with integral first coefficient of size at most $`N^{4u+o(1)}`$ by $`(P_j,X)=1`$. Each other multiplier has exponent $`4u`$ and their gcd is subpower by the preceding deletion and the gcds within each original edge. At fixed $`x,G,z_1,z_2`$ the slope spacing argument of [iteration §1](../prime-cells/iteration.md) therefore gives at most $`N^{(8u-\mu)_++o(1)}`$ choices of the products and their factorizations. This only uses the spacing portion of the height check, without any cap on the new coefficients.

For a prescribed choice, the first edge costs at most $`N^{-2u+o(1)}`$ by the cap on $`|R_1|\mid b_1`$ at $`x,z_1`$. It fixes $`y`$, so the second edge costs at most $`N^{-3u+o(1)}`$ by the original aggregate bound at $`x,G,y,z_2`$. Comparing to the unnormalized lower bound gives

```math
2-u-s\le3-5u+(8u-\mu)_+,\qquad
s\ge\min(4u-1,\mu-1-4u)>u/2.
```

Indeed $`u>3/10`$ and $`\mu>5/2\ge1+9u/2`$ since $`u\le1/3`$. This is impossible. Interchanging $`y,z`$ proves the assertion for $`r`$.

## 5. Sharing an input and an output

The strict bounds in §4 exclude S in (3) at every index and both orientations. Thus all $`r_{ij},s_{ij}`$ equal $`u`$. Each assignment is invertible in either input with subpower lists. For instance

```math
H(P_i\mid x,y,P_k,Q_j)=u-s_{jk}=0
```

by the chain rule and $`Q_j=f_j(x,y,P_i,P_k)`$. The stability arrangement gives the list bound.

At fixed $`x,z,Q_i,P_i`$ pair two edges in order with normalized product weights as in §4. Now $`G`$ is common by the earlier choice at $`x,z`$. The setting count is at most $`N^{2+2u+o(1)}`$, so unnormalized product weight on the subsequent large family is at least $`N^{2-2u-o(1)}`$. We can require distinct values in the two edges of each of the four roles $`Q_j,Q_k,P_j,P_k`$. Indeed $`H(Q_j\mid x,z,Q_i,P_i)=u`$ since $`P_i`$ uses only $`Q_j,Q_k`$ and has full entropy given $`x,z,Q_j`$. The same holds for $`Q_k`$. Hence $`P_j`$ also retains entropy $`u`$ given $`x,z,Q_i,P_i`$, because $`P_j=g_j(x,z,Q_i,Q_k)`$ and $`Q_k`$ is recovered from $`x,z,Q_i,P_j`$ up to subpower choices. Similarly $`P_k`$ retains full entropy. The normalized-pair deletion in §4 applies.

This time write

```math
b_l=Q_i R_l,\quad c_l=P_i S_l,\quad
|R_l|=s_{b,l}Q_{j,l}Q_{k,l},\quad S_l=s_{c,l}P_{j,l}P_{k,l}.
```

Eliminating $`Z`$ gives

```math
\frac{a_1 S_2-a_2 S_1}{Q_i}X+R_1 S_2Y_1-R_2 S_1Y_2=0.
```

The first coefficient is integral since $`(Q_i,X)=1`$ and has size at most $`N^{4u+o(1)}`$. The other two are of exponent $`4u`$ with subpower gcd by the deletions and disjoint colors. At fixed $`x,G,y_1,y_2`$ we again have at most $`N^{(8u-\mu)_++o(1)}`$ choices of their factorizations by slope spacing.

The disjoint color classes let us read off from each factorization the four primes of the first edge with indices $`j,k`$. This specifies $`P_i`$ by $`x,y_1,P_{k,1},Q_{j,1}`$ as above, and $`Q_i`$ by $`x,y_1,P_{j,1},P_{k,1}`$. The subpower cofactors can be listed. Thus $`b_1,c_1`$ are known up to subpowers. Recover $`Z`$ up to subpower choices from $`c_1 Z\equiv-b_1Y_1\bmod X`$ and $`|b_1Y_1+c_1 Z|\le N^{\alpha+o(1)}X`$, using $`(c_1,X)=N^{o(1)}`$. Both original endpoint triples are now fixed. The aggregate weight bound costs at most $`N^{-3u+o(1)}`$ for each. Consequently

```math
2-2u\le3-6u+(8u-\mu)_+,\qquad
4u\le1+(8u-\mu)_+.
```

But $`1<4u\le4/3<\mu-1`$. This contradiction proves [Theorem 1](anchor.md).
