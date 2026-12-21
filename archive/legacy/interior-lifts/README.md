# Two comparable intermediate steps and an arbitrary third list

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove a product upper bound for marked encounters on two grids of near-linear length whose steps are comparable on a power scale. A third list has arbitrary shape subject to size and gcd conditions. All bounds on steps and labels are applied after division by an arbitrary common factor.

## 1. Product upper bound

For each of three ordered positions take a list of at most $`N`$ distinct positive integer speeds $`w`$. A hit at uniform time $`t\bmod1`$ uses

```math
N(w t-n)\in I_w
```

for an integer $`n`$ and an arbitrary interval $`I_w\subseteq[-C_0,C_0]`$, with $`C_0`$ fixed. Its center is $`n/w`$, using the common real lift of time. A mark $`p_w((w,n))`$ takes values in $`[0,1]`$ and is nonincreasing in the divisibility order of the gcd. The intervals and marks may differ by role. For a sublist $`U`$ in one role write

```math
\mu(U)=\frac1N\sum_{w\in U}|I_w|\,
\mathbb E_{n\bmod w}p_w((w,n)).
```

A score on an ordered triple of hits is nonnegative, bounded by the product of the marks and zero unless the centers are distinct. For any pair of positions and any two labels in them require the sum of scores over labels in the remaining position to be bounded pointwise by a fixed constant. The scores may depend on other hits. Assume uniform integrability of the total score when using unrestricted common factors.

**Theorem.** Fix $`0<\delta<.1`$. Consider $`N^{o(1)}`$ pairwise disjoint products of three sublists $`U_1\times U_2\times U_3`$. For each product suppose there are positive integers $`G,b,c`$ and a real $`H`$ satisfying

```math
\begin{gathered}
N^\delta\le H\le N^{1-\delta},\qquad b,c=H N^{o(1)},\qquad (b,c)=N^{o(1)},\\
U_1=G Z,\qquad z\le NH N^{o(1)},\qquad
(z,bc)=N^{o(1)}\quad(z\in Z),\\
U_2\subseteq G b[1,N^{1+o(1)}],\qquad
U_3\subseteq G c[1,N^{1+o(1)}].
\end{gathered} \tag{1}
```

Here all subpower bounds are uniform, and the data may vary across products. There is no upper bound on $`G`$.

The expected total score on these products is

```math
\le\sum_{U_1\times U_2\times U_3}
\mu(U_1)\mu(U_2)\mu(U_3)+o(1).
```

If all $`G=1`$ the uniform integrability hypothesis can be dropped.

For example, uniform integrability holds when two positions count only the first label at each center in speed order, by the pair cap and [the uniform square theorem](../cluster-pairs/README.md#1-the-theorems) on enclosing centered intervals. This example is optional. The proof of the stated theorem uses only the hypotheses above.

The proof extends [the linear-step theorem](../rectangle-transfer/README.md#1-product-upper-bound). The central new ingredient is [an inverse theorem for product rectangles at shorter side moduli](inverse.md#1-inverse-theorem). It detects a large grid on the first list when the count is nearly maximal. In the [tensor calculation](tensor.md#1-proposition), the fourth trace of a conditional matrix and Hölder interpolation preserve the exact powers of $`H/N`$ needed for that inverse theorem.

## 2. Reduction to a first list without a large grid

We first prove the result with the extra restriction

```math
\#\{z\in Z:z\in a[1,N^{1+\epsilon}]\}
  \le N^{1-\epsilon}\quad\text{for all integers }a\ge1, \tag{2}
```

where $`\epsilon>0`$ is fixed. We may prove this simultaneously over all products, with (2) imposed separately in each product.

This suffices for the full theorem by [three-grid mixing below the linear scale](../triangle-lifts/README.md#1-product-upper-bound). Indeed in each first list repeatedly extract all remaining labels on a grid violating (2). The process removes at most $`N^\epsilon`$ parts per product and each extracted step is at most $`H N^{\epsilon+o(1)}`$ by $`z\le NH N^{o(1)}`$ and the extracted cardinality. The gcd of that step with $`bc`$ is subpower by (1).

For each fixed $`\epsilon`$ apply the result with (2) to all the remaining products, which still use the original marks and scores. We may let $`\epsilon`$ decrease sufficiently slowly to zero while maintaining a summed $`o(1)`$ error there. To see this take successive fixed exponents tending to zero and thresholds beyond which the respective errors are at most $`1/j`$ at the $`j`$th choice.

Now the extracted parts give subpower many disjoint products on three grids satisfying the cited theorem, with grid lengths at most $`N^{1+o(1)}`$, at least two steps of size $`H N^{o(1)}`$ and all pair gcds subpower. Their products of means and those on the remainders add to the desired upper bound.

## 3. The prime window

For the proof with (2), use the reduction of [Hits §§1–5](../triangle-lifts/hits.md#1-preparations-and-a-pair-bound), with position one always the first list of (1). We give its adjustments here, including the scale of the prime window.

Apply the inner index truncation and dyadic splitting only at positions two and three. Write the two inner indices there as $`u,v`$. After truncation these are within subpower factors of $`N`$. Retain every $`z`$ in the first list, allowing arbitrarily small values. Remove the common factor $`G_0`$ and exclude the same small prime powers as in [Hits §1](../triangle-lifts/hits.md#1-preparations-and-a-pair-bound). This leaves labels

```math
z'=h z,\qquad b' u,\qquad c' v,\qquad
h=G/G_0=N^{o(1)},\quad b'=h b,\quad c'=h c.
```

The small prime exclusion on the original lists costs $`o(1)`$ by uniform integrability and is unnecessary for $`G=1`$. The pair gcd cut in that section applies directly to positions two and three. At either remaining pair we may also require subpower gcds. Indeed $`(z',b'),(z',c')=N^{o(1)}`$. Thus for fixed $`z'`$ a sufficiently large divisor common to $`z'`$ and $`b' u`$ restricts $`u`$ to multiples of a sufficiently large divisor, and likewise in the third position. Explicitly with the parameter $`T`$ of that cut also dominating the two new gcds, a divisor above $`T^{20}`$ requires $`u`$ or $`v`$ to be a multiple of an integer above $`T^{19}`$. The divisor count and pair cap give negligible total cost.

Take the common subpower bound $`B\to\infty`$ of [Hits §4](../triangle-lifts/hits.md#4-divisor-expansion) also dominating the factors and losses just described, $`\log N`$, $`\max_{n\le N^{10}}\tau(n)`$ and $`\max z'/(NH)`$. We may increase it freely within subpowers.

Choose $`D_*=N^{o(1)}`$ tending to infinity so fast that $`B=D_*^{o(1)}`$. For any large fixed $`A>1`$ use the window

```math
D_*\le\pi\le D_*^A
```

omitting primes dividing $`b' c'`$ of any product. There are at most $`B^{O(1)}`$ omitted primes, so their reciprocal mass tends to zero. The remaining mass $`L=\sum_\pi1/\pi`$ tends to $`\log A`$ by the prime harmonic sum. Use

```math
\Omega(d)=\frac1L\sum_{\pi\mid d}1
```

with only the retained primes.

As in [Hits §2](../triangle-lifts/hits.md#2-prime-weighting-on-one-opposite-pair), weight by $`\Omega`$ of the nonzero normalized displacement at positions two and three. Indeed for original labels $`w_2,w_3`$ in use,

```math
R=\frac{\max(w_2,w_3)}{N(w_2,w_3)}\ge H N^{-o(1)}.
```

Here we used the pair gcd cut and the size of the two labels after common division. Thus $`D_*^{2A}/R=o(1)`$, sufficient for the prime variance estimate. The global cap at this pair applies before projecting to separate time variables. The positive deficit in the score totals at most $`O(1/\sqrt L)+o(1)`$, with the constant independent of $`A`$.

## 4. Projection and comparison

[The projection](../triangle-lifts/hits.md#3-projection-to-bounded-heights) applies without change. The divided labels are polynomially bounded, and monotonicity of the marks controls the common lifts at every prime. The projected single masses equal the original ones. Use the same replacement of $`\Omega`$ by the weight on the first component of the primitive cross product.

In [the divisor expansion](../triangle-lifts/hits.md#4-divisor-expansion) use the same squares, smoothing and independent parity choices enforcing both primitive conditions. Fix the divisors and common factors there. The first label in the tensor equation is now a fixed rational multiple of $`z`$ with numerator and denominator bounded by fixed powers of $`B`$. This modified first list satisfies (2) with $`\epsilon/2`$. Indeed if the multiple is $`\alpha/\beta`$ and the modified labels lie on $`a[1,N^{1+\epsilon/2}]`$, the original labels lie on

```math
\frac{\beta a}{\gcd(\alpha,\beta a)}
[1,N^{1+\epsilon/2}]
```

by integrality. The order of their maximum, the two other grid lengths and steps, and the required gcd upper bounds all persist up to fixed powers of $`B`$. In particular the new first labels share with each new step only divisors of size $`B^{O(1)}`$. The retained prime weight is unchanged through these divisions.

Use [the tensor proposition](tensor.md#1-proposition) with $`\epsilon/2`$ on each dyadic band $`[D,2D]`$ of the window with weights $`1/L`$ on the selected primes. All losses are $`D^{o(1)}`$, as required there. Its continuum coefficient summed over bands is exactly one. Each error saves a fixed power of $`D`$ by subsequence contradiction using $`D_*/2\le D\le D_*^A`$. Hence these savings absorb all sums costing fixed powers of $`B`$, including the dyadic bands.

For clarity on [the integration and approximation](../triangle-lifts/hits.md#5-geometry-and-errors), use $`H`$ from (1) there. In the notation of that proof the normalized speed vector is $`\mathbf x=\mathbf w'/(NH)`$ and its size lies between $`B^{-O(1)}`$ and $`B^{O(1)}`$.

The lower bound follows from either of the last two positions after divisions and requires no lower bound on $`z`$. Thus the kernel there is supported in boxes of side $`B^{O(1)}`$ and has first derivatives bounded by $`B^{O(1)}`$ after smooth extension, by differentiation on $`|\mathbf x|\ge B^{-O(1)}`$. This support is allowed by the tensor proposition. The number of choices of divisors, smoothing profiles and common factors is polynomial in $`B`$ and the weight losses are also polynomial in $`B`$ at every fixed derivative order.

Before the tensor partition, bound the total discrete mass on that support with absolute weights by a smooth tensor majorant of one on the boxes and the same nonnegative prime weight. By the tensor proposition it costs at most $`B^{O(1)}`$, since the area of each planar section is $`B^{O(1)}`$, $`|\mathbf x|^{-1}\le B^{O(1)}`$ and the absolute sums of mask coefficients cost only fixed powers of $`B`$. Choose the mesh $`B^{-C}`$ with $`C`$ sufficiently large after these fixed bounds, so the approximation errors in the discrete and continuous expressions total $`o(B^{-2})`$ per product before summing products. The number of pieces and all fixed derivative bounds remain polynomial in $`B`$ and are absorbed by the tensor power savings.

Now the same Jacobian identity and summation of the mask coefficients give the products of means to within $`O(B^{-2})`$ per product. The additional uniform factor $`1+o(1)`$ from projection is harmless by disjointness of the products and boundedness of all full single masses. Sum, take the upper limit in $`N`$, then let $`A\to\infty`$ to remove the deficit from §3. This proves the theorem.

## 5. Checks

The standalone arithmetic tests in `check.py` check the auxiliary-prime restriction on pairs, the type collision identity, the common step in four-cycles and the extraction of differences by additive energy. Run `python3 -IB check.py` here. The [linear-scale tests](../rectangle-transfer/check.py) cover the common arithmetic identities of the tensor calculation. These checks supplement the asymptotic proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
