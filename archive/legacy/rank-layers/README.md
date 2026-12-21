# A single progression of bounded total rank

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The [progression shape theorem](../rank-cutoff/README.md) finds many speeds on a bounded number of translates of a few shapes. Here we bound the number of additional directions needed for the translations in one substantial class. We use two displacements to bound the weight of exceptional triples, then apply a weighted matrix argument to their linear relations.

## 1. Result

For a set $`V`$ of distinct positive integer speeds, use

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for every }v\in V),
  \qquad H(v,w)=\max(v,w)/\gcd(v,w),
```

with uniform time modulo one and distance to the nearest integer.

**Theorem.** Fix $`\mu>b=2.702762943\ldots`$ from the [four-omission estimate](../four-omissions/README.md#1-weighted-triples). There are $`\epsilon>0`$, $`C<\infty`$ and $`N_0`$ such that if $`N\ge N_0`$, $`|V|\le N`$ and $`p_N(V)<\epsilon`$, at least one of the following holds.

1. At least $`\epsilon N^2`$ ordered pairs from $`V`$ have height at most $`N^{\mu-\epsilon}`$. For some positive integer $`g`$,

```math
|V\cap g[1,N^{\mu-\epsilon}]|
  \ge N\exp(-C\log N/\log\log N).
```

Here $`g[1,X]`$ is the set of $`gj`$ with $`j`$ integral and $`1\le j\le X`$.
2. More than $`N/25`$ speeds belong to **one symmetric proper generalized arithmetic progression** of rank at most **49** and volume at most $`CN`$. Thus there are integers $`a_i`$ and positive integers $`L_i`$ for $`1\le i\le u\le49`$ such that all sums in

```math
\left\{\sum_{i=1}^u a_i n_i:
n_i\in\mathbb Z,\ |n_i|\le L_i\right\}
```

are distinct and $`\prod_i(2L_i+1)\le CN`$.

The rank includes the directions used for all the offsets of the selected layers. Some of the lengths can stay bounded. The [exceptional triple estimate](cap.md) uses the group counts from the progression shape theorem. There is no speed height restriction in the statement.

## 2. A weighted design matrix estimate

We use the matrix scaling and Gram matrix method for design matrices, as in [Dvir, Saraf and Wigderson, §§2–3](https://arxiv.org/pdf/1211.0330#page=7). We include the weighted argument.

Take finitely many vertices with positive masses $`\mu_i`$ and vectors $`v_i`$ in a real vector space. Let $`e`$ range over a finite family of triples of distinct vertices with weights $`w_e>0`$. Suppose every such triple has a relation

```math
\sum_{i\in e} c_{ei} v_i=0,\qquad
c_{ei}\ne0\quad(i\in e),
```

and there is a $`K>0`$ such that

```math
\sum_{e\supset\{i,j\}} w_e\le K\mu_i\mu_j
  \qquad (i\ne j). \tag{1}
```

**Lemma.** For vertex sets $`A`$ let $`M(A)=\sum_{i\in A}\mu_i`$ and $`P(A)=\sum_{e\subseteq A}w_e`$. Assume that some triple has positive weight. Choose a smallest nonempty $`A`$ maximizing $`s=P(A)/M(A)`$. Write $`M=M(A)`$ and $`P=P(A)`$. Then

```math
M\ge\frac{6s}{K},\qquad
\dim\operatorname{span}\{v_i:i\in A\}\le \frac{2KM}{3s}. \tag{2}
```

Indeed $`3P\le KM^2/2`$ by summing (1) over all unordered pairs in $`A`$. Work from now on with the triples inside $`A`$. Form the matrix $`C=(c_{ei})`$ with zero entries off the triples. We can scale its rows and columns by positive factors to get $`B`$ satisfying

```math
\sum_i B_{ei}^2=w_e,\qquad
\sum_e B_{ei}^2=s\mu_i. \tag{3}
```

To see this, minimize over $`x\in\mathbb R^A`$ the function

```math
F(x)=\sum_e w_e\log\!\left(\sum_i c_{ei}^2 e^{x_i}\right)
  -s\sum_i \mu_i x_i.
```

Adding a common constant leaves it unchanged. Normalize $`\min_i x_i=0`$. For every nonempty proper $`U\subset A`$,

```math
P-P(A\setminus U)-sM(U)>0
```

by maximality and the choice of the smallest $`A`$. Let $`\eta`$ be the least of these finitely many positive differences. Hence

```math
F(x)\ge\sum_e w_e\max_{i\in e}x_i-s\sum_i\mu_i x_i-O_C(1)
  \ge\eta\max_i x_i-O_C(1),
```

where the constants can depend on the finite weighted matrix. The last inequality integrates the differences for $`U=\{i:x_i>t\}`$ over $`0<t<\max x_i`$. A minimum therefore exists and is also a global minimum without the normalization. Scale column $`i`$ by $`e^{x_i/2}`$ and normalize every row to length $`\sqrt{w_e}`$. The vanishing derivatives give the column identities in (3).

Let $`G`$ be the Gram matrix after normalizing the columns of $`B`$ to length one. For $`i\ne j`$, Cauchy–Schwarz and (1) imply

```math
|G_{ij}|^2
  \le\frac{K}{s^2}
\sum_e\frac{B_{ei}^2 B_{ej}^2}{w_e}.
```

Every row has exactly three nonzero entries. Their fourth powers sum to at least $`w_e^2/3`$. Hence

```math
\sum_{i\ne j}|G_{ij}|^2\le\frac{2KP}{3s^2}.
```

The left side is the squared Frobenius norm of $`G-I`$, at least the nullity of $`G`$. This nullity equals the nullity of $`C`$ since all row and column scalings are invertible. The matrix whose rows are coordinates of the $`v_i`$ is killed on the left by $`C`$, so its rank is at most that nullity. This gives (2).

## 3. Triples at one time

Suppose that the theorem fails. Take counterexamples with $`\epsilon=1/\nu`$, $`C=\nu`$ and increasing $`N`$ along arbitrarily large integers $`\nu`$. Follow the [reduction and decomposition into classes](../rank-cutoff/README.md#2-reduction-and-progression-classes). That section uses failure of the first alternative only. In particular we may take sublists and divide by a common factor, retaining the parameter $`N`$. We will undo these operations at the end.

Use its limiting setup with twice the total structural size divided by $`N`$ tending to $`r`$, with $`5/9<r<1`$. The input we need is the [exceptional weight estimate](cap.md#2-the-exceptional-weight) before selecting any class. We spell out how it applies.

Take the finite structural approximations used in the [capped cubic estimate](../rank-cutoff/counts.md#3-a-capped-cubic). Each has finitely many classes with fixed finite mergers in each class. Use a uniform time with the sparse list present and with fresh elections in each list. The winners are the least speeds at their rational centers, and the hits obey $`|N(vt-n)|\le1`$ for integer $`n`$. In the limiting law with $`T`$ total hits give each ordered triple of distinct hits the weight

```math
\min(1,c/(T-2))\qquad(T\ge3). \tag{4}
```

We take $`c=19/3`$. Count triples within a single class of horizontal dimension $`d\le127`$. In a merged presentation of that class write

```math
v=aBj+h^T k,\qquad
y=(Bj,N(vt-n),k),\qquad
j\in\mathbb Z^d,\ k\in\mathbb Z^l.
```

The matrices $`B`$ have determinant $`1/N`$ and shrinking bases, $`aB,h`$ are integral, the represented labels use bounded $`(Bj,k)`$, and there is eventually no nonzero relation in any fixed bounded window. At $`d=1`$ every layer $`k`$ in use is nonzero.

A triple is exceptional if the three extended columns $`y`$ are dependent or the rank of the three layers $`k`$ is below $`3-d`$. By the input, with $`r_L`$ and $`r_H`$ twice the limiting raw proportions in classes of horizontal dimensions $`\le127`$ and $`\ge128`$ respectively, the lower limit of the total expected weight (4) of these exceptional triples exceeds

```math
\alpha r - e r_H^2\ge \alpha r_L,
  \qquad \alpha=73/144,\quad e=607/100000.
```

Indeed $`r_L+r_H=r<1`$ and $`e<\alpha`$. Only this one-time statement is needed. Fix one finite approximation for which this strict inequality holds. No identification of the merged presentations at different stages is needed. Some class in this approximation has limiting size $`mN+o(N)`$ and expected exceptional weight $`P_*`$ satisfying

```math
0<m\le r/2<1/2,\qquad
P_*>2\alpha m, \tag{5}
```

since the sum of the normalized class sizes is at most $`r_L/2`$. Zero limiting size gives zero weight by the pair bound below.

### Returning to the finite lists

At finite $`N`$ in this approximation use (4) with the actual total count. The lower limit of the expected weight of the indicated triples in this class is at least $`P_*`$. Indeed in compact ordinary frame charts the finitely many column indices determine the two rank tests exactly. The ordinary extended frame is invertible and preserves the layer projection. We can retain the winner bits on these columns by joint extraction along with the integer counts. The bounding boxes can be chosen with null boundaries, and the error endpoints also have zero intensity. Restrict to bounded total counts and compact charts with null boundaries, where the test is bounded and passes to the joint law. Exhaust and use nonnegativity. This argument uses the very same fresh elections and centered tests as in the finite approximation of the input.

For any two distinct speeds in this class the probability of two wins is at most $`4/N^2`$. Indeed their centers must be distinct. Divide out the pair gcd by a uniform change of time and write the resulting coprime speeds as $`u,v`$. The distinct-center intersection is bounded by

```math
\sum_{n\in\mathbb Z\setminus\{0\}} H_0(n/(uv)),
```

where $`H_0(s)`$ is the overlap length of intervals of radii $`1/(Nu)`$ and $`1/(Nv)`$ with separation $`s`$. This follows by listing center differences modulo one, each once, and summing real lifts. The function is even and nonincreasing on the positive half-line, hence the sum is at most $`uv\int H_0=4/N^2`$. This is the [distinct-center bound](../pair-incidence/positions.md#1-uniform-integrability). The argument uses uniform time at the integer speeds themselves without any displacement or change to the error windows.

Keep only triples giving a relation with all three coefficients nonzero on the vectors

```math
v_i^*=(j_i,k_i).
```

A dependent triple of $`y_i`$ always qualifies. Indeed two distinct winning columns cannot be proportional, since this would make their original indices proportional including the numerator and give equal centers. Thus the relation uses all three columns. It survives projection off the vertical coordinate and application of $`B^{-1}`$ on the horizontal ones.

The layer exception always gives rank at most two on the $`v_i^*`$ since the dimension is at most $`d`$ plus the layer rank. At $`d=2`$ this exception has all layers zero. At $`d=1`$ the layers are collinear and nonzero. In both cases the projected pairs in the bounding windows are independent except for $`o(N^2)`$ pairs of labels. In fact for each fixed choice of layers the empirical measures of the two full grids of horizontal positions $`Bj_i`$ with mass $`1/N`$ per index converge jointly to product Lebesgue measure on the boxes, by shrinking mesh and determinant $`1/N`$. The condition that the projected pair be dependent is closed and null there, by the two-dimensional determinant at $`d=2`$, and by the nonzero fixed layers at $`d=1`$. Each ordered pair of winners has total weight of completions at most $`c`$ under (4). By the distinct-center probability bound, discarding triples with a bad projected pair in any of the three positions loses $`o(1)`$ in expectation. Thus the kept triples still have total expected weight exceeding $`2\alpha m`$ by a fixed margin for all sufficiently large $`N`$.

### Forming the matrix

Use one vertex for each label of this class with vector $`v_i^*`$ and mass $`1/N`$. For an unordered triple $`e`$ let $`w_e`$ be the sum of its expected kept weights over all six orders. Omit zero weights. Each edge has the required relation on the three fixed vectors. For every pair of different vertices

```math
\sum_{e\supset\{i,j\}}w_e\le
  6\cdot c\cdot\frac4{N^2}.
```

Indeed on any outcome where the pair wins, for one ordering of its positions in a triple the sum over the third winners is at most $`c`$. A label can supply only one hit at the given time. This proves (1) with $`K=24c`$.

The total weight divided by the total vertex mass is greater than $`2\alpha`$ by a fixed margin, since the latter mass tends to $`m`$. The lemma yields a set $`A_N`$ with

```math
\frac{|A_N|}{N}\ge\frac{s}{4c}>\frac{\alpha}{2c},\qquad
\dim\operatorname{span}\{v_i^*:i\in A_N\}
  \le\frac{16cM}{s}<\frac{4c}{\alpha}, \tag{6}
```

using $`M\le m+o(1)<1/2`$ and $`s>2\alpha`$. The margin remains fixed in the size bound.

## 4. The layer directions

After a further subsequence the set of layers of $`A_N`$ is fixed, since there are finitely many in this presentation. Write $`L`$ for their rational span and $`l'`$ for its dimension. The span in (6) has dimension **exactly** $`d+l'`$ for large $`N`$. Indeed its projection to the layer coordinates has dimension $`l'`$. If the kernel of that projection has dimension below $`d`$, then on each layer the physical horizontal coordinates $`Bj_i`$ lie on a proper affine hyperplane. In the fixed bounding window any such hyperplane contains $`o(N)`$ grid points uniformly. Translate a shrinking fundamental cell of volume $`1/N`$ to each point. Their union lies in a neighborhood of the hyperplane of thickness tending to zero inside a bounded box. This contradicts the size in (6). Thus

```math
d+l'<4c/\alpha. \tag{7}
```

Choose a basis of $`L\cap\mathbb Z^l`$. Each of the layers in use has bounded integral coordinates in this fixed basis. The corresponding $`l'`$ additional speed generators are obtained by applying $`h^T`$ to the basis vectors. Choose fixed positive side lengths large enough to include the coordinates of every selected layer.

For the horizontal directions use a reduced basis with columns $`b_i`$ as in the [shape construction](../rank-cutoff/README.md#3-forcing-successive-shapes). It has $`|b_i|\to0`$ and $`\prod_i |b_i|\asymp1/N`$, so all bounded horizontal positions have integral coordinates $`O(1/|b_i|)`$ by Cramer's rule. Use the generators $`a b_i`$ with positive integer side lengths of order $`1/|b_i|`$ containing these coordinates. The volume of the combined box is $`O(N)`$. Every difference of two box indices has bounded horizontal position and bounded layer vector. Hence equal sums imply zero horizontal and layer difference for all large $`N`$, by the absence of bounded relations. The progression is proper.

With $`c=19/3`$, $`\alpha=73/144`$, the size in (6) exceeds $`N/25`$ in the original units and the rank in (7) is at most $`49`$. Multiplying all generators by the earlier common divisor preserves every bound and restores the selected original speeds. This contradicts the counterexamples.

The same proof gives a proportion greater than $`\alpha/(2c)`$ and total rank strictly below $`4c/\alpha`$ for any parameters supplying the same strict exceptional weight inequality above. The bounding constant in the volume may depend on the parameters.

## 5. Checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_cap.py
python3 -IB check_design.py
```

The [cap checks](check_cap.py) verify the endpoint comparisons and the arithmetic of the two displacements. The [matrix and count checks](check_design.py) test 120 weighted designs on 20,040 nonempty vertex subsets and centered counts on 8,888 intervals with constant sets of winners. Both check the final size and rank thresholds. These computations illustrate the proof.
