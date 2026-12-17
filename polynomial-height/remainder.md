# Choosing pivots and controlling the remaining speeds

[Main results and proof index](README.md)

We prove Theorem 2 by contradiction. In this part we control everything outside a maximal rational presentation. References to numbered §§1–9 and equations (4)–(25) in that range refer to the [rational comparison](denominators.md).

## A maximal presentation

For $`a\ge1`$ integral and a vector $`g`$ of at most $`a`$ pivots taken from $`V`$ write

```math
S_a(g)=\{b\cdot g/d:\ b\in\mathbb Z^{\#g},|b|_\infty\le N^a,
1\le d\le N^a,d\in\mathbb Z\}.
```

Let $`\alpha_a(N)=\max_g |S_a(g)\cap V|/N`$.

Failure of the full assertion of Theorem 2, including Fourier agreement, at a fixed $`\eta`$ gives a sequence with $`p_N(V)\to0`$, $`N\to\infty`$, and no desired presentation with rank and exponent at most $`C_N\to\infty`$. Take integer parameters $`a`$ and diagonalize the maxima $`\alpha_a`$ over at most $`a`$ speed pivots and exponent $`a`$. Write $`\alpha`$ for the supremum of their limits.

At outer stage $`s`$ choose $`a\ge s`$ with limiting $`\alpha_a\ge\alpha-1/s`$. Plan all possible stopping ranks in advance, starting at rank at most $`a`$ and exponent $`A=a`$.

1. At a current candidate $`(r,A)`$, choose the denominator parameters to make the stage errors small. The inner sieve parameter may be substantially larger than $`s`$. Include all its possible threshold choices, the modulus bounds and precisions in (23), the base cubes and their approximating Fourier degrees. Use a fixed mask tolerance tending to zero with $`s`$. These are fixed bounds at this node by [§8](transfer.md), including its order of choices. In particular the real-parameter cutoffs that will tend to infinity can tend there arbitrarily slowly.
2. If $`D\le N^d`$ at this node, require pivot independence through at least $`N^{A+d+4}`$ for the candidate core, through $`N^{2A+3}`$ for the same-direction test in [the conditioning argument](conditioning.md), and through all other polynomial cutoffs needed at this node. If a relation of the resulting height $`N^b`$ exists, solve for a pivot with nonzero coefficient. The new numerator coordinates are differences $`h_i a_k-h_k a_i`$ and the new denominator is $`|h_i|M_v`$ before reduction, up to correcting the numerator sign. Exponent $`A+b+2`$ suffices. Plan the next node at dimension $`r-1`$ with that larger exponent. A nonempty represented list cannot reach dimension zero. This is finite recursion, with no assumption of a uniform bound as $`s\to\infty`$.
3. Choose one large fixed enlargement parameter $`B_s`$ dominating every stopping choice. Include the coefficient bounds after clearing up to two external denominators and the cylinder denominator, plus $`A+2`$ for the cross-pair test. Include the height bounds below for separated triples and the larger pair cutoff there. Allow at least $`s+2`$ extra pivots. Since every final pivot is an original pivot, any relation on final pivots is tested by allowing zero coefficients on the eliminated ones.
4. Take an index of the contradiction sequence sufficiently far out for $`C_N`$ and all finite bounds in this stage, and for both maxima $`\alpha_a,\alpha_{B_s}`$ to be within $`1/s`$ of their limits. Choose a maximizing original presentation and call its captured rows $`R`$. For any enlargement within the stage bounds that retains $`R`$, the number of new rows is at most $`3N/s`$. Here representations may use a different denominator for each speed. Adjoining pivots and padding old coefficients with zeros preserves the old captured rows even if their earlier representation is used.

This proves $`|R|/N\to\alpha`$. Put **all** outside speeds with a singleton relation at the chosen cutoff in $`Z`$. Simultaneous inclusion of all of them is possible because their pivots are the same, so $`|Z|\le3N/s`$. For $`W=V\setminus(R\cup Z)`$, the neighbors of any one vertex under the forbidden two-speed relations are simultaneously included by adjoining that single pivot. Thus the maximum degree is at most $`3N/s`$. The same argument adjoining two arbitrary speed pivots gives, even at the changing exponents $`h`$ allocated in this stage,

```math
\max_{g':\ \#g'\le2}\ |W\cap S_h(g')|=o(N). \tag{W1}
```

This is important because the height used below grows as the mask tolerance decreases. Here $`g'`$ is drawn from the whole list.

More explicitly, after the pivot eliminations $`R`$ is represented as

```math
v=a_v\cdot g/M_v,\qquad |a_v|_\infty,M_v\le N^A,
  \quad a_v\in\mathbb Z^r,\quad M_v\in\mathbb N. \tag{W2}
```

Reduce each row so that the gcd of its numerator entries and denominator is one. Singletons above are solutions $`j w=b\cdot g`$ with $`j\ne0`$. The forbidden pairs are distinct $`w,w'`$ with $`j w+j' w'=b\cdot g`$ and $`jj'\ne0`$. All tests use integer coefficients of the prescribed polynomial sizes, including those needed below for products with one or two external factors. We can perform these tests with the original pivot list, putting zero coefficients on eliminated positions.

Consider unordered triples in $`W`$, with one primitive relation up to sign per selected triple, height $`H\le N`$ and no zero coefficient. Allow each triple a weight at most $`1/H`$ with total weight at most one through each fixed pair of speeds. The maximum total weight in such a family is $`o(N^2)`$. Indeed if a family on $`W`$ had mass at least $`\delta N^2`$ along a subsequence for fixed $`\delta>0`$, summing its three pair loads would give $`|W|\ge\sqrt{6\delta}\,N`$. Orient the triples in increasing order of speed and apply [the weighted inverse theorem](../short-span/#1-an-inverse-theorem-for-weighted-relations) at $`n=|W|`$ and density $`\delta`$. The resulting additional rank and exponent are fixed, and the additional number of captured rows is bounded below by a positive fraction of $`N`$. This contradicts $`3N/s`$ at sufficiently large $`s`$. The argument requires no rate for the $`o(N^2)`$ total weight.

Every sublist of $`R`$ with $`M_v\mid D`$ for one $`D\le N^d`$ is a candidate for Theorem 2. For such a core, $`b_v=D a_v/M_v`$ is integral, with norm at most $`N^{A+d}`$. A relation $`\sum k_v v=0`$ with $`\sum |k_v|\le N^3`$ gives an integral relation on the final pivots of norm at most $`N^{A+d+3}`$. Independence forces its vector to vanish, and the converse follows by evaluating at the pivots. Thus each candidate fits the full failed conclusion except possibly for its avoidance. Its avoidance is at least $`\eta`$, even if some rational rows have been discarded. This is exactly the core hypothesis of (25) in the denominator paper.

To avoid a degenerate case we can use the [runner corollary of the weighted inverse theorem](../short-span/#a-consequence-for-runners) to see $`\alpha>0`$. It uses the [short-relations theorem](../short-relations/). Alternatively, if $`\alpha=0`$, take $`W=V`$ with $`R,Z`$ empty. Then (W1) and the small total weight conclusion hold by the same argument, and the conditioning proof applies directly with the event of probability one and zero rational count. This second route needs only the inverse theorem itself.

## Approximating one masked hit

Write $`H(v,w)=\max(v,w)/\gcd(v,w)`$ for the reduced height of a pair.

For $`v\in W`$, use the intervals $`\|vt\|\le1/N`$ at centers $`j/v`$, taking $`j\bmod v`$. Retain a center if no $`u<v`$ in $`W`$ shares it with $`H(u,v)\le N`$. This decision is a mask $`m(j)`$ on $`\mathbb Z/v`$, testing nondivisibility by a list of divisors of $`v`$ at most $`N`$. The union is unchanged since a slowest hitting speed survives. Write $`I_v`$ for the retained hit indicator.

For every $`\epsilon>0`$ there is $`b=b(\epsilon)`$ such that for all sufficiently large $`N`$, uniformly in $`v`$, there are trigonometric polynomials $`P_v,E_v`$ with

```math
0\le P_v-I_v\le E_v,\qquad \int E_v\le\epsilon/N, \tag{W3}
```

and all frequencies rational multiples of $`v`$ of numerator and denominator at most $`N^b`$. The exponent is independent of the size and factorization of $`v`$.

**Construction.** First work on the finite group of numerators $`j`$. At primes $`p\le P`$ for a fixed large $`P`$, record the exact valuation up to the highest power used in a test. For $`p>P`$ pretend all positive valuations are one. The resulting mask dominates the original one and the error is bounded by $`\sum_{p>P,\ p^2\mid v,\ p^2\le N}\mathbf1_{p^2\mid j}`$ of mean at most $`1/(P-1)`$.

For the remaining primes used in the binary tests take bands

```math
N^{2^{-i-1}}<p\le N^{2^{-i}},\qquad i=0,1,\ldots.
```

For every band the mean number $`\mu_i`$ of active primes ($`p\mid j`$) is at most four. Indeed $`\sum_{p\le x}\log p/p\le 2\log x`$ follows from summing $`\lfloor x/p\rfloor\log p`$ in $`\log(\lfloor x\rfloor!)`$. Activity indicators are independent by the Chinese remainder theorem.

In band $`i`$ let $`m_i=2(L+i)`$ with $`L`$ a large fixed integer. For each pattern of at most $`m_i`$ active primes, impose those positives and upper bound inactivity of the remaining primes by the even inclusion-exclusion sum through $`m_i`$. This is nonnegative. Use one more symbol for larger patterns, with weight $`\binom{Z_i}{m_i+1}`$ where $`Z_i`$ is the active count. The total weight $`T_i`$ of this alphabet is at least one pointwise and has mean at most

```math
1+(e^4+1)4^{m_i+1}/(m_i+1)!.
```

Indeed the error on a prescribed pattern is at most the next factorial moment on the remaining primes times the positive prescription. The sum of the probabilities of these positive prescriptions is at most $`e^4`$. The extra symbol alone has mean at most $`4^{m_i+1}/(m_i+1)!`$.

Multiply weights across bands and include the exact small-prime records. Accept every word containing the extra symbol and otherwise evaluate the simplified mask. The accepted weight $`W_*`$ is a majorant since the actual word has weight at least one. Its excess is bounded by

```math
E=\prod T_i-1+\text{weight of words containing an extra symbol}
  +\sum_{p>P,\ p^2\mid v,\ p^2\le N}\mathbf1_{p^2\mid j}.
```

Independence and the summable bounds above give $`\mathbb E E`$ arbitrarily small for fixed sufficiently large $`P,L`$. Each expanded term has period a divisor of $`v`$ at most

```math
N^{P+2+\sum_i(2m_i+1)2^{-i}}=N^{O_{P,L}(1)}.
```

Also the suprema of $`W_*,E`$ are bounded by a fixed power of $`N`$. For example in band $`i`$ there are at most $`N^{2^{-i}}`$ available primes, and the number of choices of positives and inclusion-exclusion indices is at most $`(2N^{2^{-i}})^{2m_i+2}`$ for a nonempty band. In such a band $`N^{2^{-i}}\ge2`$.

To pass to the circle, enlarge and shrink the intervals at each center by $`N^{-3}/v`$ at each end. Convolve the resulting weighted windows with the Fejér kernel of order $`\lceil v N^D\rceil`$. Its mass beyond $`N^{-3}/v`$ is $`O(N^{3-D})`$. Choose $`D`$ sufficiently large for the tail times the supremum bounds to be less than $`N^{-3}`$. An upper bound uses the enlarged $`W_*`$ windows plus $`N^{-3}`$. A lower bound uses the shrunken $`W_*`$ windows minus the enlarged $`E`$ windows minus $`2N^{-3}`$. Indeed inside the convolution radius the corresponding pointwise bounds hold, and outside it the constants pay for the tails. Their integral difference is at most $`(2/N+2N^{-3})\mathbb E E+O(N^{-3})(1+\mathbb E W_*)`$. Each period $`d`$ on the numerator grid produces only multiples of $`v/d`$ and the convolution cuts off the numerator at $`O(dN^D)`$. This proves (W3).

## Moments outside the rational presentation

Let $`X=\sum_{v\in W} I_v`$, $`\mu_v=\mathbb E I_v`$ and $`m_N=\sum_v\mu_v\le2|W|/N`$. All integrals here use the actual uniform time. For distinct $`v,w`$ we have

```math
\int I_v I_w\le6/N^2.
```

The nonzero center differences at spacing $`1/\operatorname{lcm}(v,w)`$ with multiplicity $`\gcd(v,w)`$ give at most $`4/N^2`$ by bounding the sum of the even decreasing overlap kernel on each half-axis by its integral divided by the spacing. Identical centers have been eliminated if $`H(v,w)\le N`$. Otherwise they cost at most $`2/(N H(v,w))`$.

Fix $`0<\epsilon\le1`$ and take $`b`$ from (W3). For a tuple of $`k=2`$ or $`3`$ speeds with no nonzero integral relation of height $`\le N^h`$, allowing zero coefficients, where $`h>3b+2`$, the joint integral differs from the product of means by $`O(\epsilon N^{-k})`$. Indeed products of the upper polynomials have factored means, as do products with one factor replaced by the error polynomial. Only the individual zero frequencies can contribute since clearing at most three denominators would give a relation of height $`\le N^{3b}`$. Telescope using positivity and (W3). The implied constant is absolute.

We also use a raw majorant for $`\|vt\|\le1/N`$, without any mask. Enlarge the radius to $`2/N`$, convolve in phase $`vt`$ with the Fejér kernel of order $`N`$ and divide by the kernel mass in $`[-1/N,1/N]`$. This mass is bounded below by an absolute positive constant by integration on $`[-1/(2N),1/(2N)]`$. The resulting polynomial is nonnegative of degree at most $`N`$ in the phase, with all Fourier coefficients bounded by its mean $`O(1/N)`$.

Start with the graph of forbidden pairs from the first section, which has maximum degree $`o(N)`$. Choose $`h`$ above also larger than ten. Adjoin every pair of height at most $`N^{2h+2}`$. This costs $`o(N^2)`$ edges by (W1), applied to one pivot at the larger exponent. A triple using no edge has at most one primitive relation up to sign of height $`\le N^h`$. Two independent relations would eliminate a variable leaving a nontrivial pair relation of height at most $`2N^{2h}`$. Every such primitive relation has all coefficients nonzero.

Offer each such triple with $`H\le N`$ weight $`1/H`$, cutting the offer down only as required by the three pair capacities of one. Add all saturated pairs to the graph. There are $`o(N^2)`$ of these since each accepted weight contributes three times to the pair loads. All triples left that were offered weight got it in full. Thus away from the final graph

```math
\sum_{H\le N}1/H=o(N^2).
```

Call a tuple separated if the indices are distinct and it contains no edge. All graph pairs together cost $`o(1)`$ in the integral by the pair bound above. On separated pairs the integrated products agree in sum with the products of means up to $`O(\epsilon)`$ by (W3) and the frequency comparison.

For a separated triple with a relation of height $`H\le N^h`$ the raw majorants give

```math
\int I_u I_v I_w \ll N^{-3}(1+N/H).
```

Indeed only integer multiples of that primitive relation can contribute. There are at most $`1+2N/H`$ of them in the frequency box. The sum for $`H\le N`$ is $`o(1)`$ by the weight bound. For $`N<H\le N^h`$ the sum is again $`o(1)`$ by (W1), since fixing two speeds leaves only $`o(N)`$ choices for the third. On all other separated triples use the masked frequency comparison.

Let $`I_3(X)`$ count ordered separated triples of active speeds and write $`(b)_k=b(b-1)\cdots(b-k+1)`$. Taking $`\epsilon`$ to zero slowly gives

```math
\mathbb EX=m_N,\qquad\mathbb E(X)_2=m_N^2+o(1),\qquad
\mathbb E I_3(X)\le m_N^3+o(1). \tag{W4}
```

For products of means the omitted graph and repeats are negligible since $`\mu_v\le2/N`$. We have no corresponding claim for unseparated third moments.

## External weights for the comparison

The [rational analysis](denominators.md) uses the lift $`t\in[0,DM)`$, with $`M`$ divisible by all required moduli. Keep $`X`$ and the individual $`I_v`$ on this same time variable, computed before the additional randomization within a base cube. Fix one or two separated external indices, say $`w_1,\ldots,w_{s'}`$. Weight uniform time by $`N^{s'}\prod_i I_{w_i}`$. We verify the precise hypothesis in [§8, (23)](transfer.md), with reference mass $`a_*=N^{s'}\prod_i\mu_{w_i}`$.

Take a common lift $`t\in[0,DM)`$, $`M`$ divisible by every required $`q`$ and residual denominator. The length can be enormous. For a base cube in $`x=\{g t/D\}`$ and a residue of $`y=\lfloor g t/D\rfloor\bmod q`$, the cylinder is a torus box in $`g t/(Dq)`$ of volume $`b`$. Its sides and volume are inverse-polynomial at each fixed stage. Convolve the enlarged and shrunken boxes with a product Fejér kernel and add or subtract the tail bound as a constant. This yields pointwise upper and lower polynomials of integrals $`b(1+O(N^{-K'}))`$ at any desired fixed precision. For the lower estimate this construction avoids multiplying signed one-dimensional minorants.

For an external polynomial product any nonconstant cancellation would require

```math
\sum_{i=1}^{s'} w_i b_i/d_i + k\cdot g/(Dq)=0,\qquad s'=1,2.
```

Clearing $`Dq\prod d_i`$ gives exactly a forbidden singleton or pair relation if an external frequency is nonzero. When all external frequencies are zero, pivot independence forces $`k=0`$. The integral on the lift is exact since the frequencies times $`DM`$ are integral. All product means therefore factor against either box polynomial. Positivity of the external product permits the signed box minorant. For the true box this gives the specified precision times the product of means, including when that product is zero.

Use the upper measure with density $`N^{s'}\prod P_{w_i}`$ and the at most two error measures of densities $`N^{s'}E_{w_i}\prod_{j\ne i}P_{w_j}`$. They sandwich the desired nonnegative measure because $`0\le P_{w_i}-I_{w_i}\le E_{w_i}`$. Their masses are $`a_*+O(\epsilon)`$ and $`O(\epsilon)`$, respectively, where $`a_*=N^{s'}\prod_i\mu_{w_i}=O(1)`$. Spreading each cube mass uniformly gives (23) for these polynomial measures before sandwiching. The test on $`W`$ remains on the original time variable during the extra sampling of the base cube. Equalizing the cube masses in the underlying probability law changes each estimate by a multiplicative factor $`1+O(N^{-K'})`$ at arbitrarily prescribed precision. The much weaker error $`O(\epsilon)`$ on the original indicator alone would not justify the signed sieve. We need the full precision for the polynomials before using the error bounds.

Uniformity over all separated tuples is enough. Divide the weighted estimates by $`N^{s'}`$ and sum over at most $`N^{s'}`$ tuples, so the uniform errors still tend to zero. Repetitions and graph pairs in products of the means cost $`o(1)`$, and at degree two the corresponding active edges cost $`o(1)`$ by the common-grid estimates. At degree three only separated sums are used. There is no requirement that three external factors be independent of the base.
