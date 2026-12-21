# Small height with one coefficient specified and one opposite divisor bound

[Main results and proof index](README.md)

We prove the lemma used in [the iteration](iteration.md), §3. All sizes have polynomial bounds. As there, use $`[u]`$ for a limiting logarithmic exponent and call a family large if its weight is $`N^{2-o(1)}`$. We may pass to subsequences and further large families. The labels range over at most $`N`$ distinct positive integers.

Suppose a large family has labels $`x,z_1,z_2`$ and $`G`$ dividing all three. Write $`X=x/G`$, $`Z_i=z_i/G`$ and suppose

```math
kX+s_1 Z_1-s_2 Z_2=0,\qquad 0<|k|\le N^{g+o(1)},\quad s_i=N^{g+o(1)},\qquad 0<g<1/2.
```

For some $`M`$ on the triples, $`[M/G]=\mu>5/2`$, all three labels are at most $`M N^{o(1)}`$ and $`[z_1/M]=[z_2/M]`$. If the last exponent is negative require $`x=M N^{o(1)}`$. Suppose

```math
(X,Z_i),\ (s_2,Z_1),\ (s_2,s_1)=N^{o(1)}.
```

The value $`s_1`$ is specified by $`x,z_1`$. At each fixed $`x,z_1`$ and positive integer $`d`$ the total weight with $`d\mid s_2`$ is at most $`N^{o(1)}/d`$. Parallel edges are allowed.

**Lemma.** No such large family exists.

## 1. Reducing the modulus

Fix $`s_1`$ per $`x,z_1`$ after a large restriction. Put $`t=[M/z_1]\ge0`$, and take $`q=(Z_1,Z_2,|k|)`$, $`e=[q]`$. We have $`|k|\le N^{g-t+o(1)}`$ by the equation if $`t>0`$, and by hypothesis otherwise. In particular $`t+e\le g`$. Set

```math
m=Z_1/q,\qquad U=Z_2/q,\qquad k'=k/q.
```

Put $`J=(Z_1,Z_2)`$. Since $`J\mid kX`$ and $`q=(J,|k|)`$, we have $`(m,U)=J/q\mid X`$. Thus $`(m,U)=N^{o(1)}`$ by $`(Z_1,X)=N^{o(1)}`$. Reducing $`k'X+s_1m=s_2 U`$ modulo $`m`$ gives $`(m,k')=N^{o(1)}`$ by $`(m,s_2),(m,U)=N^{o(1)}`$. Also $`(k',s_2)\mid s_1m`$ is subpower. We have

```math
[m]=\mu-t-e,\quad X\le m N^{t+e+o(1)},\quad U\le m N^{o(1)},\quad
|k'|\le N^{g-t-e+o(1)}.
```

Use components $`z_1,G,q`$, with vertices $`x`$ on one side and $`z_2`$ on the other. Both $`G,q`$ divide $`z_1`$, so there are only $`N^{2+o(1)}`$ vertices in all. In each component the relation is $`k' X\equiv s_2 U\pmod m`$, with all four factors having subpower gcd with $`m`$. There is at most $`N^{-g+o(1)}`$ aggregate weight between two vertices. Indeed the congruence and $`(X,m)=N^{o(1)}`$ make the cross determinant of two choices of $`k',s_2`$ divisible by $`m`$ up to subpower losses. Its magnitude is $`\le N^{2g-t-e+o(1)}`$, smaller than that modulus. So the ratio is fixed, giving only subpower many choices of $`s_2`$ by $`(k',s_2)=N^{o(1)}`$. Use the opposite cap for each.

## 2. Frequent factors on both sides of an edge

Split

```math
k'=Q_x L_{z_2} r,\qquad s_2=T_{z_2} s,
```

with divisors depending only on copies of the indicated vertices. At a vertex $`z_2`$ there is no cap, so we choose frequent divisors of **both** coefficients there. We measure frequencies before the splitting.

Take $`\epsilon\to0`$ slowly and thresholds

```math
0<\sigma_1<\cdots<\sigma_{j_0+1}=\epsilon^2,\qquad
\sigma_{j+1}=100\sigma_j,\qquad j_0=\lceil 10/\epsilon\rceil.
```

Choose the decay slowly enough that the starting exponent losses, the count of thresholds, divisor counts and logarithmic losses are $`N^{o(\sigma_1)}`$ as factors. At each vertex write $`M_v`$ for its original incident weight. Discard vertices with $`M_v<N^{-\sigma_1}`$ at cost $`N^{2-\sigma_1+o(\sigma_1)}`$. For an edge at each remaining end and each threshold select a divisor $`Q\mid k'`$ at $`x`$, and a pair $`L^*\mid k',\ T\mid s_2`$ at $`z_2`$. Maximize $`Q`$ and $`L^*T`$ respectively subject to their multiples, simultaneously in the pair case, having original weight at least $`M_v N^{-\sigma_j}`$ at the respective end. Each vertex has at most $`N^{\sigma_j+o(\sigma_1)}`$ eligible choices by summing over divisors.

Both maxima are nondecreasing with $`j`$, each bounded by $`N^{2+o(1)}`$. A common step has growth at most $`N^\epsilon`$ for both along this edge. Choose one such step on at least $`1/j_0`$ of the weight, and use the earlier threshold $`\sigma=\sigma_j`$. Shorten $`L^*`$ to $`L=L^*/(L^*,Q)`$. Make vertex copies recording $`Q`$ at $`x`$ and **all three** of $`L^*,L,T`$ at $`z_2`$. Keeping $`L^*`$ lets us use the original threshold for that divisor at this copy. Since $`L\mid L^*`$, the divisor bound gives at most $`N^{\sigma+o(\sigma_1)}`$ copies per vertex. We have $`QL=\operatorname{lcm}(Q,L^*)\mid k'`$, so the residual $`|r|`$ divides both $`|k'|/Q`$ and $`|k'|/L^*`$.

Fix $`d>N^\epsilon`$ and choose either $`r`$ or $`s`$. At any copy the incident weight with $`d`$ dividing the chosen residual is below $`M_v N^{-100\sigma}`$, except that at $`x`$ for $`s`$ it is bounded by $`N^{-\epsilon+o(\sigma_1)}`$. Indeed multiplying the selected divisor by $`d`$ otherwise gives excessive growth at the next threshold, and the exception uses $`d\mid s_2`$ and the assumed cap. Restrict to common dyadic bands for the three selected factors and iteratively remove copies of remaining weight below $`M_v N^{-3\sigma}`$. The sum of $`M_v`$ over original vertices is twice the original total, so these removals cost at most $`N^{2-2\sigma+o(\sigma_1)}`$. A large family remains.

Set $`u=[Q],\ v=[L],\ w=[T]`$. In particular

```math
R=g-t-e-u-v\ge0,\qquad S=g-w\ge0,\qquad
|r|\le N^{R+o(1)},\quad s\le N^{S+o(1)}.
```

## 3. Paths

From a surviving copy take paths of any fixed length $`j`$. Require both residuals at each step to have subpower gcd with all earlier residuals, by excluding a gcd larger than $`N^\epsilon`$ with their product. The preceding estimates and the divisor bound leave at least half the lower weight bound at each step, since $`M_v\ge N^{-\sigma_1}`$. Thus there are at least $`N^{jg-o(1)}`$ paths counted by successive copy choices with a designated permitted edge at each step. For clarity on parallel edges, at any prefix there are at least $`N^{g-o(1)}`$ distinct next copies by the aggregate bound of §1. Use a single permitted edge to each such copy and continue recursively. Distinct resulting paths have different copy sequences.

The congruence is now

```math
r(QX)\equiv s(TU/L)\pmod m
```

with denominators cleared. The product of departing residuals and the product of arriving residuals have subpower gcd by the exclusions and $`(k',s_2)=N^{o(1)}`$. Their size bounds have product $`N^{j(R+S)+o(1)}`$. For fixed endpoint copies, multiplying all congruences shows that the cross determinant of two such pairs of products is divisible by $`m`$ up to subpowers. Each interior numerator and denominator factor occurs on both sides and has subpower gcd with $`m`$. This also holds for endpoint factors. More explicitly one can multiply each edge relation by the denominator on its rational-coordinate side, cancel interior products at a cost of their gcd with $`m`$, then take cross determinants, losing at most the product of the two costs and the gcds of the fixed endpoint factors.

Consequently there are at most

```math
N^{o(1)}\left(1+N^{j(R+S)-\mu+t+e}\right)
```

choices of all the ordered residuals at fixed endpoints. Indeed split the denominator product into dyadic sizes $`D`$, and let $`P`$ bound the numerator product. Distinct ratios have separation at least $`m N^{-o(1)}/O(D^2)`$ within an interval of length $`O(P/D)`$. For a given ratio use the subpower gcd and the divisor bound to recover the ordered factors.

Recover each interior copy successively. At a new $`x`$-side vertex guess $`Q`$ in $`N^{u+o(1)}`$ ways, then use the congruence to determine $`X`$ up to subpower many residue classes mod $`m`$, each with at most $`N^{t+e+o(1)}`$ labels. At a new $`z_2`$-side vertex guess $`T,L`$ in $`N^{w+v+o(1)}`$ ways, then recover $`U`$ up to subpower many labels. Copies cost only subpowers. These steps use the gcd estimates of §1 after clearing the single denominator. Thus define

```math
p_x=g-t-e-u,\qquad p_z=g-w-v,\qquad A=p_x+p_z=R+S,\qquad l=\min(p_x,p_z).
```

The second parameter $`p_z`$ may be negative. The terminal copy costs $`N^{1+o(1)}`$ choices in the component. Comparing to the lower path count gives

```math
g+i A\le1+((2i+1)A-\mu+t+e)_+\quad(i\ge0),\qquad
g-l+i A\le1+(2i A-\mu+t+e)_+\quad(i\ge1).
```

For even lengths start on the side with parameter $`l`$.

Suppose $`A>0`$ and take the first length with the left side above one. Such a length exists, and only the bound at the preceding length is needed, even when $`p_z<0`$. For length $`2i`$ we have $`(i-1)A\le1-g`$ and $`\mu-t-e\le1-g+iA+l`$. For length $`2i+1`$ we have $`iA-l\le1-g`$ and $`\mu-t-e\le1-g+(i+1)A`$. Either way,

```math
\mu-t-e\le2-2g+A+l\le2+g-t-e,
```

since $`A\le2g-t-e`$ and $`l\le g`$. This contradicts $`\mu>5/2`$.

Thus $`R=S=0`$, so $`u+v=g-t-e`$ and $`w=g`$. At a surviving $`z_2`$ copy the at least $`N^{g-o(1)}`$ adjacent $`x`$ copies can be recovered from $`Q`$ and the two residuals as above, giving $`g\le u+t+e`$. Hence $`v=0`$. At a surviving $`x`$ copy the integer $`k'=QLr`$ now has only subpower many choices. But $`s_1`$ is specified by $`x,z_1`$, so $`s_2 Z_2=k X+s_1 Z_1`$ has only subpower many choices and is nonzero. Factoring specifies $`z_2`$ up to subpowers, contrary to the same minimum number of neighbors there. This proves the lemma.
