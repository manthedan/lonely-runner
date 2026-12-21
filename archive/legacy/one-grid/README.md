# Two lists against one grid at an intermediate height

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give a product upper bound for a three-position estimate in the lonely runner problem. One list is on a grid of near-linear length. The second list has no large concentration in a single residue class modulo the grid step. The remaining list can have arbitrary shape, subject to size, height and gcd conditions.

## 1. The estimate

Use the marked score setting of [the two-grid theorem](../two-grids/README.md#1-the-estimate). Thus each of three positions has at most $`N`$ distinct positive integer labels $`v\le N^C`$ for fixed $`C`$. At uniform time $`t`$ modulo one, a hit at label $`v`$ uses

```math
N(v t-n)\in I_v
```

for an integer $`n`$ and a fixed interval $`I_v\subset[-R,R]`$ with $`R`$ bounded. Use a mark $`p_v((v,n))\in[0,1]`$ nonincreasing in the divisibility order. The intervals and marks can depend on the position. The center is $`n/v`$ on the common real lift. Put

```math
m_v=\frac{|I_v|}{N}\mathbb E_{n\bmod v}p_v((v,n)),
  \qquad m(A)=\sum_{v\in A}m_v.
```

Scores on ordered triples of hits are nonnegative, measurable, periodic, bounded by the product of the marks, and zero unless the centers are distinct. At any time and any fixed pair of labels in two positions the sum of scores over all labels in the remaining position has a fixed bound. Assume the total score is uniformly integrable. Large triples have

```math
\frac{\max(v_i,v_j)}{(v_i,v_j)}>N^{1+\delta}
  \quad\text{at each pair}
```

for a fixed $`\delta>0`$.

**Theorem.** Fix $`\epsilon>0`$. Consider $`N^{o(1)}`$ pairwise disjoint products of sublists $`U_1\times U_2\times U_3`$ in these positions. For each product allow a permutation of positions and positive integers $`G,b`$ such that, in the indicated order,

```math
\begin{gathered}
U_1=G X,\qquad U_2=G Y,\qquad U_3=G b Z,\qquad
N^\epsilon\le b\le N^{5/14-\epsilon},\\
x=b N^{1+o(1)}\quad(x\in X),\qquad
y\le b N^{1+o(1)}\quad(y\in Y),\qquad
z\le N^{1+o(1)}\quad(z\in Z),\\
(x,b),(y,b)\le N^{o(1)},\qquad
\max_{a\bmod b}\#\{x\in X:x\equiv a\bmod b\}
  \le N^{1-\epsilon}.
\end{gathered} \tag{1}
```

All subpower bounds are uniform. Then the expected total score on large triples in these products is at most

```math
\sum_{U_1\times U_2\times U_3}
m(U_1)m(U_2)m(U_3)+o(1). \tag{2}
```

There is no assumption of additive sparsity. All conclusions apply to the large-pair tests of [Grid blocks](../grid-blocks/scores.md#1-lists-and-measures) whenever the labels meet (1), since the winning marks are nonincreasing and the cutoffs bound the total score. Lists of $`O(N)`$ labels can be split into boundedly many parts retaining all marks, with the same parameter $`N`$.

Here are the proof inputs.

1. [Projected sampling](projected.md#1-proposition) bounds the aggregate of two multiplier sums over the lifts of a small set of grid angles. [Rows](rows.md) and [Directions](directions.md) use repeated multiples on the circle to force rational approximations. [Rational sampling](rational.md) and [Blocks](blocks.md) exclude concentrated approximations by character and real frequency estimates.
2. [The tensor proposition](tensor.md#1-statement) uses this sampling bound for the scalar residual. On the scalar arcs [the arithmetic estimate](central.md) projects one sum onto a smaller modulus before using character cancellation.
3. The score reduction below imposes a divisor restriction on one multiplier using the numerator of the grid position. Its exact form after changing the labels is (7) of the tensor chapter.

## 2. Two preliminary cuts

We first prove the result with the extra assumption that for a fixed $`\epsilon_0>0`$

```math
|X\cap a[1,N^{1+\epsilon_0}]|\le N^{1-\epsilon_0}
  \qquad(a\in\mathbb N). \tag{3}
```

This suffices. Within each $`X`$ greedily extract parts on grids violating (3) until the remainder satisfies it. At most $`N^{\epsilon_0}`$ parts are extracted. Use the result under (3) on all remaining products. Let $`\epsilon_0`$ decrease sufficiently slowly to zero that the summed upper error still tends to zero. This diagonal choice is possible by using successively smaller fixed exponents and sufficiently large thresholds for $`N`$ at each exponent. The extracted products now have subpower cardinality as a family and have two positions on grids of length $`N^{1+o(1)}`$. Apply [the two-grid theorem](../two-grids/README.md#1-the-estimate) to them. The products of single means add exactly, proving the reduction.

Take $`D=N^{o(1)}`$ tending to infinity so fast that the number of products, initial subpower losses, $`\log N`$, all divisor counts of labels and polynomially bounded parameters here and the integer $`D_N`$ of [the outside comparisons](../two-grids/README.md#2-separable-products) are $`D^{o(1)}`$. We also take as $`D^{o(1)}`$ the small-prime product in [the projection to bounded heights](../triangle-lifts/hits.md#1-preparations-and-a-pair-bound). Take $`H=b`$ in each product.

At two fixed labels $`v_i,v_j`$ with distinct hit centers put

```math
L=\frac{\max(v_i,v_j)}{N(v_i,v_j)},\qquad
D_{ij}=\frac{|v_i n_j-v_j n_i|}{(v_i,v_j)}.
```

The [pair estimate](../triangle-lifts/hits.md#1-preparations-and-a-pair-bound) gives $`1\le D_{ij}\le2R L`$ and probability $`O_R(1/(N^2 L))`$ per displacement $`D_{ij}`$. Thus the probability of the pair with distinct centers is $`O_R(N^{-2})`$. By the pair cap, omitting $`o(N^2)`$ pairs or $`o(N)`$ labels across the products costs $`o(1)`$.

Omit $`z<N/D`$. We can also omit pairs with $`(x,b z)>D^2`$ or $`(y,b z)>D^2`$. Indeed at each fixed $`x`$ the first event forces $`z`$ to be divisible by a divisor of $`x`$ larger than $`D^{2-o(1)}`$ by (1). Count the multiples, sum over the divisors and then over $`x`$ and the products. The other event is the same.

## 3. Large gcds in the first pair

We bound the part with $`d=(x,y)>D^2`$ by its own products of means. For a divisor $`d`$ put $`X_d=\{x\in X:d\mid x\}`$, and similarly for $`Y_d`$. We can restrict to

```math
|X_d|,|Y_d|\ge N D^{-1/30}.
```

The omitted pairs cost $`o(1)`$ by §2, since $`\sum_d |X_d|,\sum_d |Y_d|\le N D^{o(1)}`$. There are at most $`D^{1/30+o(1)}`$ remaining choices including all products. At each such $`d`$ also omit $`z`$ with $`(d,b z)>D`$. Indeed $`(d,b)\le D^{o(1)}`$ by (1), so at most $`N D^{-1+o(1)}`$ of them occur per choice.

Apply the [outside comparison](../two-grids/README.md#2-separable-products) with the third label outside, $`Q=G d`$. Then $`Q/(Q,G b z)\ge D`$. For precision, use the inside pair statistic there restricted to the **exact** gcd $`(x,y)=d`$ as well as the large-pair requirement. This restriction, depending only on labels, preserves periodicity after modifying the inside masks as in that proof. The pointwise clipping argument at a fixed cutoff $`K`$ is unchanged. For the clipped pair mean, (4) there still applies to each participating pair. The error from the pair comparison after summing over a choice of $`d`$ is $`O(N^{-\delta+o(1)})`$. The projection error from (5) there is $`O_{K,R}(D^{-1/10})`$. Both sum to $`o(1)`$ since the number of choices is at most $`D^{1/30+o(1)}`$. The projection itself only needs subpower losses relative to $`D`$ for the divisor count and $`D_N`$, as imposed in §2.

Because the sets of triples after imposing the exact gcd are disjoint, replacing the modified means by the original ones costs $`o(1)`$ in total by (3) there and expansion one role at a time. As there, the times omitted at the fixed cutoff cost arbitrarily little by uniform integrability as $`K\to\infty`$. This proves the desired upper bound on this part, using $`\sum m_{Gx}m_{Gy}m_{Gb z}`$ over triples with $`(x,y)>D^2`$. It remains to obtain the corresponding bound on $`(x,y)\le D^2`$.

## 4. The reduced numerators

Use the preparations and [projection of marked hits](../triangle-lifts/hits.md#3-projection-to-bounded-heights) on the remaining part. We describe the restrictions needed in this application. Write the three original labels as

```math
G x,\ G y,\ G b z,\qquad
(x,y),(x,b z),(y,b z)\le D^2.
```

At all three pairs the parameter $`L`$ in §2 satisfies $`L\ge H D^{-3-o(1)}`$, since each pair includes the first or the third position. Thus the pair cap and the fixed-displacement estimate permit us to require

```math
D_{ij}\ge H D^{-10} \tag{4}
```

at a total loss $`o(1)`$. No prime weighting of the displacements is needed here.

At the third position discard all hits with $`(n_3,G b z)>D`$. The probability of any such hit is $`o(1)`$ by the first moment and divisor bound. Indeed at a fixed label $`v`$ these numerators have fraction $`\le\tau(v)/D`$ of all residues, with $`\tau`$ the divisor count. Hence the cost is negligible by uniform integrability.

As in [the preparation](../triangle-lifts/hits.md#1-preparations-and-a-pair-bound), remove the first $`k_p=\lceil 2\log\log N/\log p\rceil`$ powers of each prime $`p\le(\log N)^{1-1/\sqrt{\log\log N}}`$ from $`G`$, or all available powers if fewer, leaving $`G_0`$. Put $`h=G/G_0\le D^{o(1)}`$. Omit hits where any such $`p^{k_p}`$ divides both the numerator and the original label. This costs $`o(1)`$ by that preparation and uniform integrability.

Write the projected labels as

```math
\mathbf v=(h x,h y,h b z),\qquad
g=(v_1,v_2,v_3)\le D^{2+o(1)}.
```

If the uniform time satisfies $`G_0 t=t'+j`$ on the chosen real lift, use the projected time $`t'`$ and projected numerators $`r_i=n_i-v_i j`$. The cited projection gives the upper bound by the product of projected marks, times a uniform $`1+o(1)`$. It uses just the small-prime exclusions and the polynomial size of the nonzero determinants, which follows here from the support of the intervals and size of the projected speeds. Each projected mark is nonincreasing in divisibility of $`(v_i,r_i)`$ and has mean over numerators equal to the original mark mean. No factor from prime weighting is present.

On this upper bound we can keep the following conditions. Put

```math
\mathbf A^0=(\mathbf v/g)\times \mathbf r,\qquad
b_0=\frac{h b}{(h b,g)}.
```

We have $`b_0\mid v_3/g`$, and

```math
|A_i^0|\ge H D^{-10}\quad(1\le i\le3),\qquad
(A_1^0,v_3/g),\ (A_2^0,b_0)\le T \tag{5}
```

for any sufficiently fast growing subpower $`T`$ with $`D=T^{o(1)}`$.

Indeed the left bounds follow by (4) since each $`|A_i^0|`$ is the opposite displacement multiplied by a positive integer. For the gcd bounds, $`(r_3,v_3)\le(n_3,G b z)\le D`$ and $`(v_i,v_3)\le D^{2+o(1)}`$ for $`i=1,2`$. For instance,

```math
(A_1^0,v_3/g)\le (v_2/g,v_3/g)(r_3,v_3/g).
```

Keep the gcd conditions of (5) exactly. Choose $`B=N^{o(1)}`$ sufficiently large with $`D=B^{o(1)}`$. Replace the lower bounds by the product of three smooth factors $`\xi(A_i^0/H)`$ in $`[0,1]`$, equal to one when $`|A_i^0|\ge H B^{-500}`$ and zero for $`|A_i^0|\le H B^{-500}/2`$. Here $`\xi`$ has derivatives of fixed order $`j`$ bounded by $`O_j(B^{500j})`$. This replacement preserves the upper bound by (4). We choose $`T`$ after $`B`$ and the smooth approximations below.

## 5. Exact changes in the multiplier tests

Use the [divisor expansion for marked hits](../triangle-lifts/hits.md#4-divisor-expansion). Use the truncated Möbius squares for the projected marks and the nonnegative smooth majorants $`\chi_{i,v_i}`$ of the interval indicators there. Their derivative and support bounds and single-mean errors hold with this $`B`$. For arbitrary marks in $`[0,1]`$, first use independent thresholding of each role with one uniform threshold per role as in the cited calculation. All estimates are uniform in those thresholds.

Expand the three squares with their signed coefficients $`c_{i,v_i}(b_i)`$ at divisors $`b_i\mid v_i`$, $`b_i\le B^{24}`$. We have $`\sum_{b_i}|c_{i,v_i}(b_i)|\le B^4`$ at each label. Set

```math
v_i'=v_i/b_i,\qquad
g'=(v_1',v_2',v_3'),\qquad
w_i'=v_i'/g',\qquad r_i=b_i r_i',\qquad
\mathbf m=\mathbf w'\times\mathbf r'.
```

Thus $`g'\mid g`$. Write $`L_0=g/g'`$. At each permutation $`(i,j,k)`$,

```math
L_0 A_i^0=b_j b_k m_i.
```

This retains the smooth displacement factors as $`\xi(b_j b_k m_i/(L_0 H))`$. Also $`L_0 (v_3/g)=b_3 w_3'`$. Consequently the two gcd conditions of (5) become **exactly**

```math
(b_2 m_1,w_3')\le T L_0/b_3,\qquad
(b_1 b_3 m_2,L_0 b_0)\le T L_0. \tag{6}
```

These substitutions avoid any termwise enlargements after the signed expansion.

Fix $`b_i`$, $`g,g'`$ and the three smooth tests. To keep the label restrictions exact, also fix the three gcds in the display at the start of §4, using at most $`D^6`$ choices. Impose all individual divisibilities. For an exact pair gcd $`d`$, the two labels after dividing by $`d`$ must be coprime. For each prime independently assign opposite uniformly random bits to the two positions. At a quotient divisible by that prime multiply its weight by twice its bit. Averaging enforces the coprimality exactly and each realization is supported on coprime pairs.

Use independent tests for the three pairs. These gcds determine $`g`$ by the factor $`h`$. For the exact $`g'`$ use the independent even-parity triple of bits at each prime as in the cited divisor expansion, applied to $`\mathbf w'`$. This enforces primitivity, also on the support of each realization. The weights cost at most fixed powers of the divisor bounds, and only primes up to the polynomial label bounds are needed.

In a fixed realization the positive labels $`w_i'`$ have the following properties. In the third position use the step

```math
b'=\frac{h b}{(h b,b_3 g')}.
```

Then $`b'\mid w_3'`$ and $`b'\mid L_0 b_0`$. Indeed $`h b\mid g b_0=g'L_0 b_0`$, so $`L_0 b_0`$ is divisible by the numerator of $`h b/g'`$ in lowest terms. This numerator is a multiple of $`b'`$. Thus (6) is of the form (7) of [the tensor proposition](tensor.md#5-stable-changes-in-the-gcd-cutoffs) with step $`b'`$, once $`B=T^{o(1)}`$.

We have $`b'\asymp_* H`$ in the notation of that proposition. The first and third labels are $`N H`$ up to subpower factors, the second at most $`N H`$ up to these factors. Pair gcds are subpower by the pair restrictions before individual divisions. In particular every label in the first two roles is almost coprime to $`b'`$ in the sense required there.

A given residue of $`w_1'`$ modulo $`b'`$ determines $`h x`$ modulo $`b'`$, hence $`x`$ modulo $`b'/(b',h)`$ if there is any solution. The latter modulus divides $`b`$ with subpower quotient since $`b'\mid h b`$ and $`b'\asymp_* b`$. This proves the first restriction in (1) of the tensor proposition with $`\epsilon/2`$. For the second, if $`w_1'\in a[1,N^{1+\epsilon_0/2}]`$ then

```math
x\in\frac{b_1g'a}{(h,b_1g'a)}
[1,N^{1+\epsilon_0/2}]
```

by integrality. Thus (3) applies with the reduced exponent as well. Since $`H=b`$, the limiting exponents $`\log_H N`$ range in a compact subinterval of $`(14/5,\infty)`$ by (1) here. All tensor hypotheses are therefore satisfied after passage to convergent exponents on subsequences.

## 6. Integration and errors

Use [the geometric calculation for marked hits](../triangle-lifts/hits.md#5-geometry-and-errors) with the changes in §5. We give the details for the additional tests. Once $`g't'`$ is taken as the uniform time variable, numerator classes modulo $`\mathbb Z\mathbf w'`$ are in bijection with the integral triples $`\mathbf m`$ perpendicular to $`\mathbf w'`$ by primitivity. The conditions just obtained and the distinct-center test are invariant in each class. Set

```math
\mathbf x=\mathbf w'/(NH),\qquad
\mathbf y=\mathbf m/H.
```

On unfolding time, before the two indicators (6) and the smooth displacement factors, the integral is $`K(\mathbf x,\mathbf y)/(N^2 H)`$ with

```math
K(\mathbf x,\mathbf y)=\int_{\mathbb R}
\prod_{i=1}^3\chi_{i,v_i}\!\left(
  b_i\left(\frac{\mathbf x\times\mathbf y}{|\mathbf x|^2}
  +s\mathbf x\right)_i
\right)\,ds.
```

The two coordinates $`x_1,x_3`$ are at least $`B^{-25}`$ for all large $`N`$, while $`|\mathbf x|\le B^{o(1)}`$, since $`b_i\le B^{24}`$ and $`D=B^{o(1)}`$. On $`\mathbf y\perp\mathbf x`$, the support of $`K`$ has $`|\mathbf y|\le B^{o(1)}`$ and $`|s|\le B^{26}`$ by orthogonality and the fixed test support. Multiply $`K`$ by

```math
\prod_i \xi(b_j b_k y_i/L_0),\qquad
\{i,j,k\}=\{1,2,3\}.
```

The resulting support has $`|y_i|\ge B^{-550}`$ in every coordinate. In particular the nonzero conditions on $`m_i`$ hold automatically. We can smoothly extend this expression by cutoffs supported where

```math
B^{-26}\le|\mathbf x|\le B,\qquad
B^{-600}\le |y_i|\le B \quad(1\le i\le3).
```

The cutoffs can equal one on the required support. Derivatives at each fixed order are bounded by a fixed power of $`B`$ by direct differentiation, using the lower bound for $`|\mathbf x|`$ on the extension and the bounded range of $`s`$ on its support.

Approximate this smooth expression uniformly to $`O(B^{-1000})`$ by a sum of tensor products over all six coordinates, using a smooth partition of unity on a sufficiently fine mesh $`B^{-C_1}`$ for fixed $`C_1`$. There are at most a fixed power of $`B`$ terms with derivative and weight bounds at every fixed order also polynomial in $`B`$. Use a mesh fine enough that the multiplier variables of all terms remain in
$`B^{-601}\le |y_i|\le 2B`$.

Choose $`T=N^{o(1)}`$ as in the tensor chapter, with $`B=T^{o(1)}`$ and the choice simultaneous in all these data. Apply the tensor proposition with (6) both to the partition and to a smooth tensor majorant of one on the indicated multiplier support. The latter can use support $`B^{-602}\le |y_i|\le 3B`$ and norm one. For this majorization use absolute weights, including the signed square coefficients, and retain (6) on the discrete side. The normalized continuous cost of the majorant is at most $`O(B^{25+2+12})`$ per product after averaging the bits. Indeed each plane section has area $`O(B^2)`$, $`1/|\mathbf x|\le B^{25}`$, each triple of labels and divisors determines its gcd choices, and the product of the three absolute coefficient sums costs at most $`B^{12}`$. There are at most $`N^3`$ triples. The tensor errors $`O(T^{-1/20})`$ are negligible even after all summations since all choices, bounds and losses except the number of bits are polynomial in $`B`$. For the bits we take expectations, with the same bound for every realization. This controls the discrete and continuous approximation errors by $`o(B^{-2})`$ per product.

The continuous main term has no gcd conditions (6). Remove the factors $`\xi`$ there. Indeed the part where any one of them differs from one is in a strip $`|y_i|\le B^{-500}L_0/(b_j b_k)\le B^{-499}`$. The length of the projection of any coordinate unit vector onto $`\mathbf x^\perp`$ is at least $`B^{-26}`$ by the bounds on $`x_1,x_3,|\mathbf x|`$. Thus the strip area in the support is $`O(B^{-499+26+1})`$ by slicing the plane. This absorbs the $`O(B^{26})`$ bound for the integral defining $`K`$, the factor $`1/|\mathbf x|`$ and the absolute coefficient sums as above.

The [Jacobian calculation](../triangle-lifts/hits.md#5-geometry-and-errors) now gives

```math
\frac1{|\mathbf x|}\int_{\mathbf x^\perp}
K(\mathbf x,\mathbf y)\,d\mathcal H^2(\mathbf y)
  =\prod_{i=1}^3\left(\frac1{b_i}
  \int\chi_{i,v_i}\right).
```

At fixed labels and for each divisor choice the bits average to the prescribed gcd conditions on the labels. After summing $`g'`$ the remaining restrictions on them are independent of the divisors. Hence summing the coefficients with their factors $`1/b_i`$ gives the products of the projected mark means up to $`O(B^{-7})`$ errors per position by (2) of [the divisor expansion](../triangle-lifts/hits.md#4-divisor-expansion). The smooth interval excesses are $`O(B^{-4})`$ per position. This proves the desired bound on the remaining part of §3 since projection preserves the single means.

Restoring the uniform factor $`1+o(1)`$ from §4 and adding the part of §3 is harmless by disjointness and boundedness of the total products of single means. The errors $`o(B^{-2})`$ also sum to $`o(1)`$. This proves (2).

## 7. Checks

Run the finite arithmetic and exponent checks here with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checks supplement the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
