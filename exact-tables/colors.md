# The joint distribution of colors

[Main results](README.md) · [Color assertion](transfer.md#3-one-color-on-each-primitive-form)

Let $`c_N(j)`$ be colors in a fixed finite alphabet $`\mathcal A`$ for $`1\le j\le CN`$. At any stage we may pass to a subsequence, using diagonal subsequences for countably many requirements. Our systems now have nonproportional primitive rows $`u_1,\ldots,u_s`$ in $`d`$ variables. Here a primitive row has relatively prime entries. We will give a common probability representation, with some extra coordinates to facilitate the [fiber argument](fibers.md).

## 1. Structured parts

For each color $`a`$ use the splitting

```math
1_{\{c_N(j)=a\}}=g_{a,N}(j)+r_{a,N}(j),\qquad 0\le g_{a,N}\le1.
```

We use the following properties of the [box approximation and cancellation argument](../ray-colors/colors.md#2-approximation-on-the-box), with a single integer coordinate of scale $`N`$ and the [real interval projection](../colored-factors/one.md#1-splitting-a-horizontal-test).

1. In the norm with squared mass $`N^{-1}\sum_{1\le j\le CN}|f(j)|^2`$, each $`g_{a,N}`$ is approximable to any fixed accuracy by a sequence of bounded-complexity polynomial nilsequences. The complexity may depend on the accuracy. Each $`r_{a,N}`$ has inner product tending to zero against every such sequence.
2. In every color-word test on our reduced systems we may replace all the bits by the corresponding $`g_{a,N}`$, with error $`o(1)`$ in the normalized count.

Here nilsequences use Lipschitz output functions on compact rational nilmanifolds with connected simply connected covering groups and polynomial coordinates of bounded degree, allowing arbitrary real coefficients. Complexity bounds the choice of rational data to a finite list, the degree, and the output norm and Lipschitz constant.

For precision, in the box proof one minimizes the limiting squared error over increasing complexity bounds. The parallelogram identity and closure under midpoints make successive near-minimizers Cauchy in the limiting norm. Passing slowly up the bounds gives $`g_{a,N}`$. A nonvanishing correlation of the residual with a bounded-complexity test would improve a fixed sufficiently good approximation by adding a small fixed multiple of the test, taking real parts and clipping to $`[0,1]`$. This proves the orthogonality. One can use the interval $`[1,CN]`$ throughout.

For property 2 first cut off the prime sieve at fixed height, by the tail estimate in [the reduction](transfer.md#1-statement). Then approximate the real domain and weight by sums of box tests with arbitrarily small error. For each box the sum is over a row of $`d`$ integer variables with fixed congruences, just the scalar case of [cancellation on a line](../ray-colors/colors.md#3-cancellation-on-a-line). In detail, split congruences into restrictions on individual variables and embed the box and all forms without wrapping in a prime cyclic group of order comparable to $`N`$. A coordinate cutoff proportional to the distinguished form carrying the residual is absorbed into that residual. Such a restricted residual has all fixed Gowers norms of order at least two tending to zero by [Manners's inverse theorem](https://arxiv.org/abs/1811.00718) and the [cyclic comparison](../nil/inputs.md#2-cyclic-groups). Indeed orthogonality persists with a fixed interval and residue restriction by continuous approximation on the scaled interval and periodic tests. Repeated Cauchy–Schwarz removes each other factor along a direction killing its form and giving one on the distinguished form. These directions exist by nonproportionality for large primes. For an empty list of other forms use the mean. Thus every term containing a residual tends to zero.

## 2. Common scalar sequences

Collect countably many fixed-accuracy approximants, with errors tending to zero for each color. After extraction, for each approximant the group and lattice are fixed and the output functions converge uniformly by compactness. Apply [the collection of nilmanifold marks, §§2–4](../nil-marks/reduction.md#2-independent-scalar-coefficients) with univariate scale $`1/N`$. We use only the algebraic reduction there. Apply it successively, keeping the independent scalar sequences already chosen when adding a new approximant. They can be used with new coefficient vectors in the new Lie algebra. Earlier representations stay unchanged. The result is a finite or countable list of scalars $`\alpha_{i,N}`$ with degrees $`b_i\ge1`$, satisfying for each degree $`b`$

```math
N^b\left\|\sum_{b_i=b}m_i\alpha_{i,N}\right\|\longrightarrow\infty
\tag{1}
```

for every nonzero finitely supported integral vector on the indicated indices. Here $`\|\cdot\|`$ denotes distance to the nearest integer.

In the group of any given approximant, the polynomial argument has the form

```math
e_N(j/N)\exp\left(\sum_i \alpha_{i,N}j^{b_i}Y_i\right)c_N^*(j).
\tag{2}
```

Only finitely many fixed rational vectors $`Y_i`$ occur. The slow term $`e_N`$ converges uniformly on $`[0,C]`$ in group coordinates. The rightmost term, read modulo the lattice, has a fixed period and fixed rational representatives on residue classes after extraction. The reduction expands the polynomial logarithm along the lower central series. Within each degree a failure of (1) expresses one new scalar polynomial as a fixed rational combination of others plus a bounded polynomial in $`j/N`$ and a rational polynomial of bounded denominator. The latter pieces go on the left and the right, respectively, correcting at subsequent central levels. The right cosets depend on a fixed residue by the rational polynomial group law. We keep the **single exponential** in (2).

## 3. A common space

At level $`n`$ take the free nilpotent Lie algebra of class at most $`n`$ on the first $`n`$ generators $`E_i`$, using all available generators if fewer. Use the rational structure given by brackets of the generators, and the connected simply connected group $`F_n`$ in exponential coordinates. There are maps from higher to lower levels by killing new generators and truncating bracket length. Assign $`E_i`$ weight $`b_i`$, adding weights in brackets. Thus for every real $`a`$ we have the endomorphism $`\delta_a`$ induced by $`E_i\mapsto a^{b_i}E_i`$. For $`a=0`$ this gives the trivial map.

Let $`L_n`$ be the integral span of the bracket words, including generators. It is a full additive lattice since the list is finite and rational in any rational basis. Use

```math
\Lambda_n=\exp(M_n L_n),\qquad X_n=F_n/\Lambda_n
```

for sufficiently divisible positive integers $`M_n`$, each divisible by the preceding one. The Baker–Campbell–Hausdorff formula makes this a subgroup by clearing its finitely many denominators. The ordered coordinates described in [the fiber argument](fibers.md#1-the-joint-group) show that the quotient is compact. The projections are compatible and integer dilations preserve the lattices.

In (2) the map $`E_i\mapsto Y_i`$, extended by zeros, induces a homomorphism from $`F_n`$ for all sufficiently large $`n`$, by freeness and the class bound. For every rational representative $`c`$ on the right we may require the image of $`\Lambda_n`$ to lie in $`c\Gamma c^{-1}`$ for the lattice $`\Gamma`$ of that approximant. Indeed in ordered lattice coordinates the conjugated images are rational polynomials on $`M_n L_n`$ with zero constant term, hence integral for sufficiently divisible $`M_n`$. Impose these finitely many requirements as each approximant enters at a sufficiently high level. Projections preserve earlier conditions.

It follows that each approximant, up to a uniform $`o(1)`$ error, is a continuous function of $`j/N`$, $`j`$ modulo a fixed integer, and

```math
P_{n,N}(j)\Lambda_n,\qquad
P_{n,N}(z)=\exp\left(\sum_{i\le n}\alpha_{i,N} z^{b_i}E_i\right). \tag{3}
```

We take compatible limits $`X_\infty=\varprojlim X_n`$ with Haar probabilities at all levels. The one-slot space will be

```math
[0,C]\times\widehat{\mathbb Z}\times X_\infty
\tag{4}
```

with Lebesgue measure times the two probability laws. Here $`\widehat{\mathbb Z}`$ records consistent residues modulo all positive integers, uniform at each modulus.

## 4. The joint law on the forms

For integral forms $`u_j`$ let $`H_n\subseteq F_n^s`$ be the connected subgroup with Lie algebra generated by

```math
W_{i,I}=\big([X^I]u_j(X)^{b_i}\, E_i\big)_{j=1}^s,\qquad |I|=b_i,\quad i\le n.
```

Write $`Y_n=H_n/(H_n\cap\Lambda_n^s)`$. This is a compact nilmanifold sitting inside $`X_n^s`$. For the one-form system $`u_1(y)=y`$ it is $`X_n`$. The construction and projections are detailed [here](fibers.md#1-the-joint-group). The tuple $`(P_{n,N}(u_j(y)))_j`$ belongs to $`H_n`$ for every real $`y`$, by expansion of its logarithm.

For fixed $`n`$, the values of this tuple on integer $`y`$ tend to Haar measure on $`Y_n`$ independently of the real position $`y/N`$ and every fixed residue of $`y`$. More precisely this holds over each fixed open box of positive volume in scaled coordinates and on each prescribed residue class therein.

Here is the proof. Use the single-parameter [quantitative Leibman theorem of Green and Tao, Theorem 2.9](https://arxiv.org/pdf/0709.3562#page=13) on lines in the box. The filtration by weight at least $`k`$ is rational and respects brackets. Along each line our polynomial sequence is adapted to this filtration. Indeed the logarithmic coordinate in weight $`k`$ has degree at most $`k`$, and this bound persists in ordered coordinates by the weight rule in the group law. Use the polynomial-coordinate criterion of Lemma 6.7 there.

Fix an equidistribution tolerance sufficiently small for the rationality bound of the fixed basis. The possible nonzero horizontal characters in the obstruction at this tolerance form a finite set. For such a character write $`\chi`$ also for the real linear functional on the Lie algebra, integral on logarithms of lattice elements and zero on brackets. Its values on the $`W_{i,I}`$ are rational since some positive integer multiple of each exponentiates into the lattice. They cannot all vanish since these vectors generate the Lie algebra. Take the largest degree $`b`$ where some value is nonzero. Choose one nonzero integer direction $`v`$ so that for each character at least one of

```math
\sum_{|I|=b}\chi(W_{i,I})v^I,\qquad b_i=b,
```

is nonzero. This avoids the zeros of finitely many nonzero polynomials. Take the direction divisible by the fixed residue modulus as well.

On any line $`y_0+kv`$ the top coefficient in $`k`$ of the character phase is a fixed nonzero rational linear combination of the $`\alpha_{i,N}`$ of degree $`b`$, independent of the starting point. A bounded smoothness norm from Theorem 2.9 on a segment of length at least $`\tau N`$, for fixed $`\tau>0`$, forces that coefficient times $`b!`$ to have distance $`O_\tau(N^{-b})`$ from an integer. Clearing denominators contradicts (1), uniformly over all such segments.

Partition the allowed box points into maximal segments in this direction. Each starting point lies within a fixed width of a face, so the short segments have total count $`O_v(\tau N^d)`$ for large $`N`$. Take $`\tau`$ small after fixing the direction and then let the tolerance tend to zero. This proves the claim, extending from Lipschitz to continuous tests by uniform approximation. Approximating the real domain by boxes gives the same joint law there, including any fixed continuous weight.

## 5. Limiting probabilities

The continuous finite-level functions furnished by §3 for approximants to one $`g_{a,N}`$ are Cauchy in $`L^2`$ of (4). Indeed the norm of a difference is the limit of the discrete norm by §4 for the one-form system, and the discrete norms are bounded in the limit by the sum of the approximation errors. Call the resulting function $`g_a`$. These functions are nonnegative and sum to one almost everywhere. To see the sum assertion, integrate against any continuous finite-level test. Its discrete realization is uniformly approximable by bounded-complexity nilsequences, using (3), periodic functions and Lipschitz approximation, with $`j/N`$ tested in a torus chart. Orthogonality of the residuals gives the same limiting inner products for the structured parts and the bits. The bits sum to one, and the finite-level tests are dense.

Use the product of

* Lebesgue measure on the scaled domain, with vector $`x`$,
* uniform measure on $`\widehat{\mathbb Z}^d`$, with vector $`r`$,
* the compatible probabilities on $`Y_\infty=\varprojlim Y_n`$, with coordinates $`(\xi_1,\ldots,\xi_s)`$.

Write the one-slot data as $`Z_j=(u_j(x),u_j(r),\xi_j)`$. The limiting count of a word $`(a_1,\ldots,a_s)`$ is the integral of

```math
\prod_{j=1}^s g_{a_j}(Z_j) \tag{5}
```

with the real weight and arithmetic restrictions of the test. This includes the optional sieve on $`r`$.

Indeed use §1, replace the structured parts by fixed approximants and use §4, first for a finite prime cutoff. In the discrete tests any given value of $`u_j`$ occurs for $`O(N^{d-1})`$ inputs, by solving for a variable with nonzero coefficient. This controls the replacement errors by the one-variable norm. In the limiting integral every one-slot measure before sieving is dominated by a fixed multiple of (4). The real projection has bounded density, the residue map is onto by primitivity, and each group coordinate projects onto $`X_n`$ with Haar distribution by [the fiber lemma](fibers.md). Thus the limiting replacements have vanishing errors as well. Sending the finite prime cutoff to infinity gives (5).
