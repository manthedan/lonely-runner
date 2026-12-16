# Progressions with a finite memory of the folds

Use the [finite question](../README.md#a-finite-question) at $`G=\mathbb Z/5^j`$, $`j\ge1`$. A row consists of a bin $`i`$ and sets $`A,B`$ on $`G`$. A compatible path follows the stated bin transitions and exclusion rules. Write $`D`$ for the differences and $`U`$ for the doubles with the stated enlargement. A step is **left** for $`i<7`$ and **right** otherwise. The **pure** steps have $`i<4`$ or $`i\ge11`$.

For a fixed sum $`q`$ and a step $`h`$, we inspect four neighboring pairs of input labels. When both members of a pair occur and its sum is allowed, it forces zeros on the next row. The point of retaining the nearby bin types is that the price assigned to a zero can depend on how the path arrived there and where it goes next.

## The path criterion

Assign weights $`v_0=z/v`$ and $`v_r=1`$ for $`r=1,2,3,4`$ to the first classes modulo five. Write $`\mu_r`$ for uniform probability in the first class $`r`$, $`M(A)=\sum_r v_r\mu_r(A)`$, and $`L=M(A)+M(B)-z/v-4`$. The normalized law puts mass $`z/(z+4v)`$ on the multiples of five.

It suffices to show that along **every finite compatible path ending at a bin 12 or 13** the sum of $`L`$ is at most $`M(D)`$ of its last row. Indeed, each bin can reach a terminal bin by the stated arrows. One verification is that within five steps backwards from the terminal bins one reaches all fourteen bins. Append empty rows to reach one of them. This shows a uniform upper bound on the sum of $`L`$ along paths ending at any fixed state. Now take $`P`$ to be the supremum of these sums and zero. A one-row path gives $`P\ge L`$. Extending a path by one row gives $`P'\ge P+L'`$ even when $`P=0`$, by the one-row bound. The assumed terminal estimate gives $`P\le M(D)`$ there. Divide by $`z/v+4`$.

## Contexts

Encode each bin by

```math
b(i)={\mathbf 1}_{i\ge7}+2{\mathbf 1}_{i<4\ \text{or}\ i\ge11}.
```

For integer parameters $`p,f\ge0`$, use as contexts all realizable sequences of these symbols from $`p`$ steps before a bin through $`f`$ steps after it. The symbol at position $`p`$ starting from zero determines the current step type. The context arcs are the shifts by one on paths of $`p+f+2`$ bins. Add also an arc from the first context to a special terminal symbol $`\ast`$ whenever the bin at position $`p+1`$ in this path is 12 or 13.

Every original finite path lifts to such a path in the contexts. Extend the bin sequence far enough in both directions, which is possible since all bins have predecessors and successors. The extra bins only provide labels. No rows or costs are assigned to them. In particular if the original path terminates in bin 12 or 13 one may use a terminal arc for its last row, and a context just before its first row. A certificate on this graph can give different prices for the same row on different paths.

## Measurements on progressions

For each $`e\in\{1,2\}`$ and each nonzero first digit $`u`$, assume the following progression is available with a separate choice of $`q,h`$:

```math
q+[-2,2]h\subseteq E,\qquad h\equiv u,\qquad q\equiv eu\pmod5.
```

These eight progressions exist whenever **each first class of $`E`$ has relative size greater than $`3/5`$**, by [the projection criterion](transversal.md) applied to representatives $`u(e+i)`$ for $`-2\le i\le2`$. In order five this assertion is immediate. No relation between the different progressions is required.

On an interval $`I`$ of $`k`$ consecutive integers containing zero, at center $`x\equiv ru\pmod5`$ use

```math
a_i={\mathbf 1}_A(x+ih),\qquad b_i={\mathbf 1}_B(q-x-ih)
  \qquad(i\in I).
```

Average an expression by

```math
\langle X\rangle=\sum_{e=1,2}\frac14\sum_{u=1}^4
\sum_{r=0}^4\int X(e,u,x)\,d\mu_{ru}(x).
```

For each context arc choose real coefficients $`\alpha_{e,r},\beta_{e,r},c_e`$ with

```math
\sum_e\alpha_{e,0}=\sum_e\beta_{e,0}=z/v,\qquad
\sum_e\sum_{r\ne0}\alpha_{e,r}=\sum_e\sum_{r\ne0}\beta_{e,r}=4,\qquad
\sum_e c_e=0.
```

Thus $`\ell=\alpha_{e,r}(a_0-1)+\beta_{e,e-r}b_0+c_e`$ has $`\langle\ell\rangle=L`$. This uses the permutation of nonzero first digits by multiplying by $`u`$, and the uniformity of $`q-x`$ within first class $`(e-r)u`$.

Mark double $`i`$ and difference $`i+j`$ for each pair with $`a_i=b_j=1`$, $`|i-j|\le2`$, $`(r+i,e-r-j)\ne(0,0)`$ modulo five. The corresponding elements $`2x+2ih`$ and $`q-2x-(i+j)h`$ are in $`U`$ and $`D`$ respectively. In a pure step also mark every double $`i`$ with $`a_i=1`$.

## Local tables and the transfer

For a context $`t`$ let $`\sigma`$ be $`1`$ at a left step and $`-1`$ at a right step. For $`\delta=-1,0,1`$ use the child center $`2x-\delta h`$ on the left or $`q-2x-\delta h`$ on the right. A marked double $`i`$ gives a zero at child site $`2\sigma i+\delta`$ in its first word on the left or second word on the right. A marked difference $`j`$ gives a zero at child site $`\sigma j+\delta`$ in the other word. Keep only targets in $`I`$.

For each $`e,r,t,\delta`$ let $`g`$ be a nonnegative increasing function of subsets of the visible slots. Evaluate it on the parent marks and sum over $`\delta`$ to obtain $`F_t`$. Evaluate the same functions at the child using all visible zeros instead of the inherited marks, again summing over the shifts, to obtain $`G_t`$. For each shift the old phase is uniquely recovered from the new one, which is $`2r-\delta`$ or $`e-2r-\delta`$. Changing centers is bijective. Consequently

```math
\langle F_t\rangle_\mathrm{parent}\le
  \langle G_t\rangle_\mathrm{child}.
```

On a terminal arc take $`F_\ast`$ to be the sum of $`d_{e,r,j}\ge0`$ over the marked differences $`j`$. Choose the $`d`$ separately on this arc with total $`z/v+4`$, of which $`z/v`$ is on $`e-2r-j=0`$ modulo five. Then $`\langle F_\ast\rangle\le M(D)`$ by the same symmetry as for $`\ell`$.

For each arc $`(o,t)`$ and each $`e`$ require a signed function $`R`$ of the phase and the first $`k-1`$ sites of the two words such that

```math
\ell+G_o+R(r,\mathrm{prefix})-R(r+1,\mathrm{suffix})
  \le F_t
```

for every phase and every pair of input words. Here the current row is the one labeled by $`t`$ (or the last row when $`t=\ast`$), and $`o`$ describes the incoming step. In particular $`G_o`$ uses the incoming orientation and $`F_t`$ the outgoing one. The last term on the left uses the last $`k-1`$ sites. The $`R`$ terms cancel upon averaging by $`x\mapsto x+h`$. Summing the averaged inequalities along any lifted terminal path, using the transfer at each intermediate step and $`G_o\ge0`$ at the start, proves the path criterion.

## An integer certificate

**Theorem.** On every power of five, if $`E`$ contains the eight progressions specified above, the law of mass $`4/15`$ on the multiples of five and $`11/15`$ on units is feasible. In particular this holds under the strict $`3/5`$ hypothesis in each class.

Take $`z=16`$, $`v=11`$, $`k=4`$, $`I=\{-1,0,1,2\}`$, $`p=3`$, $`f=1`$. The [checker](check_history.py) reconstructs all 88 contexts and 192 arcs, reads the [integer data](history.gz) and verifies all 491,520 word inequalities and every monotonicity and normalization condition. Run `python3 -IB check_history.py`. It uses only standard Python with arbitrary-precision integer operations.

The gzip file contains one integer per line, beginning with the common denominator and its product with $`z/v`$. For each $`e`$ in order there are the $`g`$ tables by phase, context and shift, then one block per arc comprising the two price arrays, the gradients by phase, the constant and the terminal prices if present. Contexts and arcs use lexicographic order. Masks use the doubles first, with increasing indices given increasing bit positions in each layer. The gradient masks likewise use the first input in their low bits. Terminal differences are ordered by their first occurrence while visiting the primitive pairs in lexicographic order at each phase.
