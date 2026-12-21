# A rearrangement inequality for words in finite 2-groups

**AI-assisted preprint for independent review, 17 December 2026.** We determine the smallest number of ordered solutions to $`xy=z`$ in a set of any prescribed size in any finite group of order a power of two. The group need not be abelian. In the cyclic case this gives the ordering suggested by [Samotij and Sudakov, §7](https://arxiv.org/pdf/1507.03764#page=18) and proves [Long and Wagner, Conjecture 1.7](https://arxiv.org/pdf/1810.01225#page=4). We allow repeated entries throughout.

For example, let $`a`$ be the size of the set in a group of order $`N=2^n`$. Put $`b=N-a`$ and let $`H(b)`$ be the least power of two at least $`b`$, taking $`H(0)=1`$. For $`b>0`$ the minimum number of Schur triples is

```math
\boxed{\displaystyle
  \frac{a^3+b^3}{N}-\frac{b^3+(H(b)-b)^3}{H(b)}.}
```

For $`b=0`$ the count is $`N^2`$. For every $`a`$, a minimizer is obtained by choosing a chain of subgroups of successive indices two and taking the differences starting with the largest layer, in arbitrary order within each layer. Take the identity last. In $`\mathbb Z/2^n`$ this means odds first, then two modulo four, then four modulo eight, and so on.

**Results.** We prove a comparison for systems of arbitrary group words in §1. It gives an attainable majorization bound for the entire distribution of products in §2. For a single set, §3 gives both extrema for every odd number of factors and any choice of inverse signs. Section 4 gives all equality cases, including a simpler subgroup description from five factors onward.

**Related work.** [Samotij and Sudakov, Theorem 1.5](https://arxiv.org/pdf/1507.03764#page=4) settle Schur triples in elementary abelian 2-groups. [Long and Wagner, Theorem 1.8](https://arxiv.org/pdf/1810.01225#page=4) prove the cyclic result for $`a=N/2+1`$. [Huczynska, Rakhmonov and Yip, Theorems 1.3, 1.5 and 1.6](https://arxiv.org/pdf/2609.07855#page=2) prove majorization and odd tuple results on the binary vector space. We use their direction compression there. A central involution lets us compare an arbitrary 2-group to that space. Equality in the comparison controls how products lift through successive central quotients. For two sets the result also gives a group-independent description of [the Pollard minimum](../pollard/) at powers of two.

## 1. General words

Let $`G`$ have order $`N=2^n`$ and let $`V=\mathbb F_2^n`$, writing vectors as binary integers in increasing order. Let $`I_s`$ be the first $`s`$ vectors, beginning with zero. For a word $`w`$ in $`d`$ variables and their inverses, let $`\overline w`$ be its evaluation on $`V`$. This is a linear form whose coefficients are the parities of the occurrence counts of the variables. No constants other than the identity are needed.

**Theorem 1.** For any finite list of such words $`w_j`$ and subsets $`A_j\subseteq G`$,

```math
\#\{x\in G^d:w_j(x)\in A_j\ \text{for every }j\}
\ \le\
\#\{u\in V^d:\overline w_j(u)\in I_{|A_j|}\ \text{for every }j\}. \tag{1}
```

The same holds for sums of products of nonnegative functions of the words, with the values of each function sorted decreasingly on $`V`$. This follows by expansion into indicators of superlevel sets.

**Splitting one central bit.** Choose a central element $`z`$ of order two, put $`Q=G/\langle z\rangle`$ and pick a section $`s:Q\to G`$ with $`s(1)=1`$. Represent $`s(t)z^e`$ by $`(t,e)`$ with $`e\in\mathbb F_2`$. Replace $`G`$ by $`Q\times\mathbb F_2`$ with its direct product law. In each $`A_j`$, replace every singleton fiber over $`t`$ by $`\{(t,0)\}`$. Leave full and empty fibers unchanged.

Fix $`t_1,\ldots,t_d\in Q`$. In $`G`$ a word on the lifts evaluates to

```math
s(w_j(t))z^{c_j(t)+\overline w_j(e)}
```

for a bit $`c_j(t)`$, by centrality. Empty fibers kill this experiment on both sides and full fibers impose no constraint. The singleton fibers give an affine linear system on the $`d`$ bits. In the direct product with the replacement sets it is the corresponding homogeneous system. A consistent affine system has the same number of solutions as its homogeneous system, and an inconsistent one has none. Thus the count cannot decrease, separately at every quotient tuple.

Every nontrivial finite 2-group has such a central element, by the class equation and Cauchy's theorem. Repeat the operation in the remaining quotient factor, keeping the bits already split off. After $`n`$ steps we are in $`V`$.

**Sorting.** In $`V`$ use the direction compression of [Huczynska, Rakhmonov and Yip, §3](https://arxiv.org/pdf/2609.07855#page=6). Choose any nonzero $`z`$ and the section of $`V/\langle z\rangle`$ with zero in the leading bit of $`z`$, meaning the highest place with a one. This section is linear. Thus the same operation just puts every singleton of a pair $`\{u,u+z\}`$ at its smaller member. The proof above still applies to the whole word system. If some set omits $`u`$ and contains $`v>u`$, take $`z=v+u`$. The sum of the binary integers over the sets decreases strictly. Termination gives simultaneous initial segments, proving (1). $`\square`$

Equality in (1) need not be attainable in every group. For instance, with $`G=\mathbb Z/4`$, a singleton target for the word $`x^2`$ admits at most two solutions, compared with four in the binary space. To test equality in (1) follow any such sequence of operations. Equality holds precisely when each encountered affine system with no empty target fiber is consistent. Below we specialize this criterion to single-set products.

## 2. An attainable maximum for representation counts

For $`k\ge1`$ sets $`A_i\subseteq G`$, let $`r(g)`$ count tuples with $`x_i\in A_i`$ and $`x_1\cdots x_k=g`$. Let $`R`$ count sums on $`V`$ with $`x_i\in I_{|A_i|}`$.

**Theorem 2.** The vector $`R`$ majorizes $`r`$. For any prescribed sizes and any $`G`$ of order $`2^n`$, some choice of the sets realizes the entire vector $`R`$ up to permutation. In this theorem the sets may be chosen independently even when their sizes agree.

For the bound take any $`s`$ output values and use (1) with the $`k`$ individual variables and their product. It bounds the sum of the counts at those values by $`\sum_{u\in I_s}R(u)`$. This gives the majorization, since total counts agree. In particular $`R`$ is nonincreasing in binary order, by using the bound in $`V`$ itself on its $`s`$ largest values.

For attainability use induction on $`n`$ with the trivial group as base. Fix an index-two subgroup $`K`$ of $`G`$. For each size above $`N/2`$, write $`A_i=G\setminus B_i`$ and require $`B_i`$ to lie in $`G\setminus K`$. For all other sizes let $`A_i=B_i\subseteq K`$. Expand the product of the indicators in the count. Any term containing an unrestricted variable is constant in $`g`$, determined by the sizes, since the other variables determine the unrestricted one. Thus

```math
r(g)=c+(-1)^j r_B(g), \tag{2}
```

where $`j`$ counts sizes above half and $`r_B`$ counts products from the $`B_i`$.

The latter count is supported in one coset. Choose fixed representatives $`s_i`$ of the required cosets and write $`B_i=s_i C_i`$, $`C_i\subseteq K`$. Pulling the representatives to the left in the product conjugates each variable of $`K`$ by the product of the representatives to its right. These are fixed bijections of $`K`$. Hence we can prescribe the $`k`$ sets after conjugation arbitrarily at the smaller sizes, realizing the inductive vector on this coset.

The same expansion for the binary initial segments has exactly the same constant. In the top half the complement of an initial segment is a final segment, which on the low bits is the translate of an initial segment by the all-ones vector. All smaller sets are initial segments of the bottom half. Their residual representation vector therefore agrees up to permutation with the one just constructed. Equation (2) finishes the induction. $`\square`$

For example every capped sum $`\sum_g\min(t,r(g))`$ is simultaneously minimized by these sets. Indeed the excess $`\sum_g(r(g)-t)_+`$ is the largest sum over an output subset after subtracting $`t`$ per selected output.

## 3. Exact single-set extrema

Fix odd $`k\ge3`$ and arbitrary signs $`\sigma_i\in\{1,-1\}`$. For a subset $`A`$ write

```math
T(A)=\#\{(x_1,\ldots,x_k)\in A^k:x_1^{\sigma_1}\cdots x_k^{\sigma_k}=1\},\qquad
F(a)=\frac{a^k+(H(a)-a)^k}{H(a)}\quad(a>0)
```

with $`F(0)=0`$ and $`H`$ as in the introduction.

**Theorem 3.** Among the $`a`$-element subsets of $`G`$, the maximum and minimum are respectively

```math
F(a),\qquad
  \frac{a^k+(N-a)^k}{N}-F(N-a).
```

The same nested family of subsets works simultaneously for all the odd lengths and all the signs, one ordering for maxima and its reverse for minima.

Indeed for any $`A\subseteq G`$ we have

```math
T(A)+T(G\setminus A)=\frac{|A|^k+(N-|A|)^k}{N}. \tag{3}
```

Expand the complement count as in (2). Every term except the one using $`A`$ in every position equals its total number of tuples divided by $`N`$, with its expansion sign. That last term has negative sign because $`k`$ is odd. This proves (3).

Take $`a>0`$. By (1) with a target singleton at the identity, $`T(A)`$ is bounded by the count on $`I_a`$ in the binary vector space. That set lies inside a subgroup of order $`H(a)`$ and contains the subgroup of half that order if $`H(a)>1`$. Its complement inside the larger subgroup has count zero since an odd product in the nontrivial coset cannot be the identity. So (3) in that subgroup gives the upper bound $`F(a)`$, also immediate for $`a=1`$.

The same construction works in $`G`$ along a fixed chain of subgroups of orders $`1,2,4,\ldots,N`$. Such a chain exists by taking a central subgroup of order two and lifting a chain in the quotient. List the identity first, then each new layer in arbitrary order. Every prefix realizes the maximum by (3) inside the first subgroup containing it. Applying (3) in $`G`$ gives the minimum for each suffix. This proves the theorem. $`\square`$

In particular, the signs $`(1,1,-1)`$ give the Schur triple formula. At $`a=N/2+1`$ it gives $`3N/2`$ for $`N\ge4`$.

## 4. Equality

We give the details for maxima. By (3) the minima are precisely the complements of maximizers. Assume $`a>0`$ and put $`h=H(a)`$.

### Five or more factors

**Theorem 4.** For odd $`k\ge5`$, a set $`A`$ maximizes $`T`$ if and only if it lies in a subgroup $`L`$ of order $`h`$ and $`T(L\setminus A)=0`$.

Sufficiency follows from (3) within $`L`$, as does the second condition once containment is known for a maximizer. We prove containment by reversing the elementary operations in §1. Every step is an equality since the initial segment is reached from a maximizer. It suffices to show that containment after one step implies containment before it. This includes the sorting steps, by identifying the vector space with the direct product through the linear section.

Let $`z`$ be the central involution used in the step, $`\pi:G\to Q`$ the quotient, and $`A'\subseteq Q\times\mathbb F_2`$ the resulting set. Suppose $`A'\subseteq L'`$ for a subgroup of size $`h`$. If $`L'`$ contains the vertical subgroup $`\{1\}\times\mathbb F_2`$, the preimage in $`G`$ of its projection to $`Q`$ is a subgroup of size $`h`$ containing $`A`$.

Otherwise $`L'`$ projects injectively to a subgroup $`L_0\le Q`$ of size $`h`$. Every occupied fiber is a singleton, so $`A'=X\times\{0\}`$ for $`X=\pi(A)`$ of size $`a>h/2`$ in $`L_0`$. Write $`f:X\to G`$ for the unique lifts to $`A`$. Set $`X_i=X^{\sigma_i}`$ and $`f_i(x^{\sigma_i})=f(x)^{\sigma_i}`$. Equality means that

```math
t_i\in X_i,\quad t_1\cdots t_k=1
  \quad\Longrightarrow\quad f_1(t_1)\cdots f_k(t_k)=1. \tag{4}
```

Indeed the compressed tuple always works and the original lifts are unique.

Any two successive sets $`X_i,X_{i+1}`$ multiply onto $`L_0`$ by their sizes. For $`j=2,3`$ let $`P_j(g)`$ be the product of lifts of a representation of $`g`$ using the first $`j`$ sets in order. This is defined for all $`g\in L_0`$ and independent of the representation. There are at least two remaining factors, so complete any two representations to the identity by the same remaining tuple and apply (4).

For $`s,t\in X_3`$ we have

```math
P_2(g) f_3(s)=P_3(gs)=P_2(gst^{-1}) f_3(t).
```

Every element of $`L_0`$ has the form $`st^{-1}`$. Taking first $`g=1`$ and then arbitrary $`g`$ shows that $`\phi(g)=P_2(1)^{-1}P_2(g)`$ is a homomorphism with $`\pi\phi(g)=g`$. In fact $`P_2(gu)=P_2(g)\phi(u)`$ for every $`u`$. Also $`f_3(s)f_3(t)^{-1}=\phi(st^{-1})`$, so $`f_3(s)=\phi(s)c`$ for a single $`c\in\{1,z\}`$. Inverting if needed, $`f(x)=\phi(x)c`$ on $`X`$. Now (4) on any tuple with product one gives $`c^k=1`$, hence $`c=1`$ since $`k`$ is odd. The image of $`\phi`$ is the desired subgroup. $`\square`$

### Three factors

With three factors the preceding containment can fail. In $`\mathbb Z/8`$, the set $`\{0,1,-1\}`$ has seven Schur triples, attaining $`F(3)`$, and it generates the whole group.

Here is a recursive criterion for all maximizers at length three. Split the remaining quotient factor exactly $`n`$ times, even if it becomes elementary abelian earlier, keeping the previously split bits unchanged. Do not perform any sorting steps. Fix any such sequence, splitting off one bit at a time. Let $`A_*`$ denote the final subset of $`V`$.

1. At each step inspect all quotient triples $`t_1,t_2,t_3`$ with signed product one for which the three fibers are singletons. Require the signed product of the three unique lifts in the current set to be one.
2. The linear span $`W`$ of $`A_*`$ must have size $`h`$, and $`W\setminus A_*`$ must be sum-free.

These two conditions are necessary and sufficient. In the first test a full fiber always lets one solve the lift equation once the other two lifts are fixed, and empty fibers contribute nothing. Thus the test says exactly that the count was preserved throughout. The second test is the elementary abelian equality statement of [Huczynska, Rakhmonov and Yip, Theorem 1.6](https://arxiv.org/pdf/2609.07855#page=4), since $`A_*`$ occupies more than half of any subgroup of size $`h`$ containing it. This is the only use here of an external equality theorem. One may instead continue the first test through all sorting steps, omitting the second test entirely.

### Reading the span from the original set

The splitting sequence amounts to a chain $`1=G_0<G_1<\cdots<G_n=G`$, each $`G_i/G_{i-1}`$ central of order two in $`G/G_{i-1}`$. The set $`A_*`$ is closed under changing any one bit from one to zero. Indeed when two fibers are combined, the old bit sets in the two new layers are their union and intersection, preserving this property.

Consequently its span is the coordinate space on its active bits. Bit $`i`$ is active precisely when

```math
(A^{-1}A)\cap (G_i\setminus G_{i-1})\ne\varnothing.
```

At step $`i`$ this says that some coset of $`G_i`$ has both child cosets occupied. Their sets of earlier bits then both contain the zero vector, so the intersection is nonempty. Later steps preserve the occurrence of that bit by taking unions. Thus a necessary equality condition for three factors is exactly $`\log_2 h`$ active levels in every such chain. In the cyclic case they are the distinct 2-adic valuations of nonzero differences.

## Verification

The proofs above are written arguments. Run `python3 -IB check.py` here to test the finite formulas, including nonabelian examples.
