# The small heights

[Main results and proof index](README.md)

Use [the setup](setup.md). We treat $`H<L^\sigma`$ with both original winner restrictions and their auxiliary comparisons. The bounds on ratios, denominators and errors below concern the first and second labels in the **chosen** order.

## 1. A large residual ratio

Suppose $`L^\mu\le\delta\ll L^4`$. We may drop the horizontal restriction $`J_0\mid b'j`$ for an upper estimate by replacing $`F`$ by $`\phi`$ in the physical test and using (4) of the setup. This only increases the contribution on each slice before any Fourier truncation. Retain $`D_{\mathrm{old}}\le L^{o(1)}`$ and dominate the other masks by an upper bound as follows.

When $`\delta\ge X^{\lambda/10}`$ the crude $`X^{o(1)}`$ bound in [the mask calculation](beta-mask.md) suffices, being $`L^{o(1)}`$ by (2) of the setup. When $`\delta<X^{\lambda/10}`$ we have

```math
c\ll H\delta\ll X^{\lambda/8}.
```

The same $`c`$ is used on the original lattice. The extra divisibility terms on $`i`$ in that calculation are negligible, by the following argument, also valid for $`\delta<L^\mu`$. Use original parameters $`D_{\mathrm{old}},u_{\mathrm{old}},s_{\mathrm{old}}`$, with $`u_{\mathrm{old}}=a_1 n_1`$, $`s_{\mathrm{old}}=c n_1`$. Every extra index $`l`$ gives $`t=l/(l,c)\mid n_1`$ and $`t\gg X^{3\lambda/8}`$, since $`l`$ is prime to $`A\beta`$ and hence to $`C`$. For a fixed ratio and $`D_{\mathrm{old}}`$, [the two congruences](../slope-radial/low.md#1-a-positive-majorant) require

```math
c(b/\gamma)j\equiv a_1\beta W\bmod C/D_{\mathrm{old}}.
```

On a nonempty term $`(c,C)\le D_{\mathrm{old}}\beta`$. Indeed write $`s_{\mathrm{old}}=\beta_* j'`$ with $`j'`$ a unit modulo $`(C/D_{\mathrm{old}})/\beta_*`$ as in [the character dependence calculation](../slope-radial/phases.md#2-character-dependence-on-w), here in original parameters. Taking gcd with $`C`$ and using $`\beta_*\mid\beta`$ proves the bound. Thus there is at most one possible $`Bj`$ in the fixed central support. The difference of two of them would lie in the congruence kernel of modulus
$`C/(D_{\mathrm{old}}(c,C/D_{\mathrm{old}}))`$ and its shortest length tends to infinity by the local estimate.

Write $`x=m/D_{\mathrm{old}}`$ and $`k=(\beta W,(b/\gamma)j,C/D_{\mathrm{old}})`$. The two congruences force $`k\mid n_1`$ with $`k\le\beta`$ and $`(k,t)=1`$, since $`(\beta W,C)=\beta`$ and $`(t,C)=1`$. At each such repetition the number of eligible numerator pairs is at most $`k\gamma/\delta`$, by the coset count preceding [the positive majorant (3)](../slope-radial/low.md#1-a-positive-majorant). The nonzero repetition count is $`O(U/(D_{\mathrm{old}}qHkt))`$. After normalization by $`qN/v`$ this costs $`O(1/(D_{\mathrm{old}}\delta Ht))`$. Use $`O(H^2\delta)`$ ratios, at most $`X^{o(1)}`$ divisors and extra indices, and the same bound on their coefficients. Thus all extra terms cost at most $`O(H X^{-3\lambda/8+o(1)})`$ per partner per dyadic height, sufficient after summation. This leaves the bounded positive weight in the range $`\delta<X^{\lambda/10}`$.

We can now use [the large residual denominator proof](../slope-radial/high.md#3-a-large-residual-denominator) on the original lattice. Here are details about its bounds with the modified orientation and shape. We use the raw lifts, no mask expansion, a single $`D_{\mathrm{old}}`$ at a time and an upper factor $`L^{o(1)}`$. The period $`C/D_{\mathrm{old}}`$ can be completed since $`A/(C/D_{\mathrm{old}})=D_{\mathrm{old}}\delta/\beta\gg1`$. The orthogonality relation after clearing four denominators is exact. Indeed its vector has length

```math
O\big((H\delta)^4 X^\rho L^{o(1)}\big)
  \ll X^{4(\sigma+\lambda)+\rho+o(1)},
```

strictly below the lower bound for nonzero elements of $`B^{-\top}\mathbb Z^d`$. In the column count the first side is $`\gg\delta`$ by (2) of the setup, so even after truncating the three relation minima, each $`O(H^2\delta)`$, the product on that side is $`\gg D_t/H^6`$, with $`D_t`$ the primitive height of the tuple. The scalar tuple estimate there applies since $`H\delta\ll L^{4+\sigma}`$. Consequently for each $`G`$ the normalized fourth moment over the possible $`W`$ is

```math
O(H^7\delta^{-2} L^{o(1)}).
```

All piece counts, the number of $`\beta`$ at a single anchor and the number of $`D_{\mathrm{old}}`$ cost $`L^{o(1)}`$. Sum the moments over $`\delta`$ and use Hölder with the actual partner count at most $`N`$. The fourth root of $`H^7L^{-\mu+o(1)}`$ is summable over these heights with vanishing total.

## 2. The positive range and bounded parameters

Suppose now $`\delta<L^\mu`$. The extra divisibility terms still have the preceding negligible bound, using $`\sigma+\mu<\lambda/8`$. Thus on each physical slice the positive contribution is bounded by a constant times the one with all masks dropped apart from $`D_{\mathrm{old}}`$, and we may again drop $`J_0\mid b'j`$ by the ratio identity. Use [the positive estimate for small ratios](../slope-radial/low.md), throughout with original subscript parameters. It applies without reference to $`L_w`$ since $`\delta<L^\mu`$ and $`\beta\le L^{o(1)}`$. In fact [its (3)](../slope-radial/low.md#1-a-positive-majorant) uses only the divisors of $`C`$ and the bound on $`\beta`$, and the summed fourth moment there uses the numbers $`z=\beta W=w\delta/\gamma`$, distinct at fixed $`\delta`$. The passage to exact relations now uses the same shape margin as in §1 above. The long sides used for the multiplicity bound still have length $`\gg L`$ and generate all indices, since that bound is taken on the original lattice.

It follows from [the summation of ratios](../slope-radial/low.md#3-summing-the-ratios) that we can restrict $`H,\delta`$ to fixed ranges at arbitrarily small cost except in the last case

```math
\delta < H^{1/1000},\qquad
\prod_{j=2}^d T_j < H^{1/1000}. \tag{1}
```

Here the $`T_j`$ are reciprocal successive minima at $`v`$. For fixed $`H,\delta`$ use [the bounded-parameter proof](../slope-radial/low.md#4-bounded-parameters), again with the horizontal restriction dropped for the positive estimate.
For each fixed ratio $`u_{\mathrm{old}}`$ is determined at the given numerator pair and $`D_{\mathrm{old}}`$, and there is at most one horizontal point in the fixed support. Hence the excess weights on this finite range cost $`O(1/P)+o(1)`$ with constant depending on the ranges, by the total excess bounds of the two comparisons. The actual winning contribution vanishes by the same progression coincidence argument, since $`c b j-a_1\delta w`$ shares the first center if nonzero. This explains why the prime cutoff $`P`$ can be chosen after the finite height and denominator cutoffs.

## 3. The transverse sum

It remains to apply [the transverse argument](../slope-radial/transverse.md) in (1). In this part retain the sign and the restriction $`J_0\mid b'j`$. We can replace the full truncated mask by the bounded auxiliary mask with large primes erased, at negligible cost even with the absolute test, by the extra-index count of §1. Indeed the same argument there applies on each of the fixed translated supports, since uniqueness used only their bounded diameter. The remaining weight is bounded by two and independent of the horizontal numerator $`a_1`$ at fixed $`m,n`$. For the large correction denominator and the exceptional divisor sets of [the transverse argument §2](../slope-radial/transverse.md#2-large-s-and-exceptional-divisor-sets) we need only the positive bound, so can drop the horizontal restriction.

Use the notation of [its signed sum](../slope-radial/transverse.md#3-a-signed-sum-in-the-numerator), with $`r/s`$ there the rational correction in lowest terms and $`y',a',s'`$ as defined there. Thus

```math
b'j=a' y',\qquad (a',s'c)=1,\qquad
s'c y'=s z'-r C,\qquad
g_v z'\equiv \beta W\bmod C.
```

Since $`J_0\mid\beta`$, $`J_0\mid C`$ and $`(g_v,C)=1`$, we have $`J_0\mid z'`$. Hence $`J_0/(J_0,y')`$ divides $`s'c`$. The extra condition $`J_0\mid a' y'`$ is therefore equivalent to $`J_0\mid y'`$, independent of $`a'`$. The original maximal interval bound, both the numerator multiplicity and the transverse rotation mean square, applies without any loss. In the rotation separation estimate the kernel dual lower bound is now $`\gg X^{2+\epsilon}`$, which still dominates the transverse term $`O(X^2)`$ there. The bound on the inverse separation changes from $`O(NK/X^{4+\epsilon})`$ to $`O(NK/X^{2+\epsilon})`$ in the notation of that proof. This still suffices since the geometric sums have lengths $`O(H)`$ with $`H\ll X^\sigma`$.

Thus [the completion of that argument](../slope-radial/transverse.md#5-completion) gives the same summable $`O(H^{-1/4})`$ per dyadic range. These heights tend uniformly to infinity since $`\prod_{j=2}^d T_j\to\infty`$. This finishes the small-height comparison.
