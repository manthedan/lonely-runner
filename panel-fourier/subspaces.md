# Reduction to subspaces of bounded relative size

We give the elementary additive facts used in [the Fourier argument](fourier.md). All vector spaces are over a fixed prime field $`\mathbb F_\ell`$. For a set $`S`$ write $`E(S)`$ for the number of ordered solutions of $`x+y=z+w`$ in $`S`$.

## 1. A large subset in a small subspace

If $`|S|=n`$ and $`E(S)\ge\delta n^3`$ for some fixed $`\delta>0`$, there is a subspace of size $`O_{\delta,\ell}(n)`$ containing $`\gg_\delta n`$ points of $`S`$.

Here are details of the standard Balog–Szemerédi–Gowers and bounded-exponent arguments in this case. Put $`\alpha=\delta/2`$ and let $`P`$ consist of sums with at least $`\alpha n`$ representations in $`S+S`$. Then $`|P|\le n/\alpha`$ and the bipartite graph on two copies of $`S`$ with edge test $`x+y\in P`$ has density at least $`\alpha`$, by counting the contribution of the remaining sums to $`E(S)`$.

Call an ordered pair of left vertices poor if the number of common neighbors is below $`\beta n`$, with $`\beta=\alpha^2/1000`$. For the neighborhood $`U`$ of a random right vertex the expected number $`B`$ of poor pairs in $`U`$ is at most $`\beta n^2`$. Hence for some choice

```math
|U|-\frac{\alpha B}{2\beta n}\ge \alpha n/2.
```

Consequently $`|U|\ge\alpha n/2`$ and $`B\le 4\beta|U|^2/\alpha^2`$. Remove from $`U`$ the vertices with more than $`|U|/4`$ poor partners in $`U`$, retaining a set $`A`$ of size at least $`|U|/2`$.

For every $`x,y\in A`$ there are at least $`|U|/2`$ middle vertices $`z\in U`$ giving two nonpoor pairs. Choose common right neighbors $`b,c`$ for these two pairs. This gives at least $`(|U|/2)(\beta n)^2`$ representations

```math
x-y=(x+b)-(z+b)+(z+c)-(y+c)
```

by ordered quadruples from $`P`$, since with $`x,y`$ fixed the quadruple recovers $`b,c,z`$. Thus $`|A-A|\le K |A|`$ for a constant $`K`$ depending only on $`\delta`$.

Choose nonempty $`X\subseteq A`$ minimizing $`r=|X-A|/|X|\le K`$. Then for every finite set $`C`$ we have $`|X-A+C|\le r|X+C|`$. To see it add the elements $`c`$ of $`C`$ one at a time. If $`Y\subseteq X`$ is the part whose translate by $`c`$ was already covered in $`X+C`$, then $`Y-A+c`$ was already covered in $`X-A+C`$. Thus the increases are $`|X|-|Y|`$ on the right before weighting, and at most $`|X-A|-|Y-A|\le r(|X|-|Y|)`$ on the left. This proves the estimate. In particular $`|X-kA|\le K^k |X|`$ for positive integers $`k`$, using repeated sumsets. The injection obtained by choosing a representation for each difference and pairing it with every $`x\in X`$ gives

```math
|kA-lA|\,|X|\le |kA-X|\,|X-lA|.
```

So $`|3A-2A|\le K^5|A|`$.

Take a maximal collection of disjoint translates $`u+A`$ with $`u\in 2A-2A`$, and call the set of their shifts $`J`$. Then $`|J|\le K^5`$ and $`2A-2A\subseteq J+(A-A)`$. It follows that $`\langle J\rangle+(A-A)`$ is closed under addition and is a subspace of size at most $`\ell^{K^5}K|A|`$. Adjoining one element of $`A`$ gives the desired subspace containing $`A`$.

## 2. A countable decomposition

Suppose $`L\to\infty`$ and $`|D|=O(L)`$ in varying finite vector spaces. On a subsequence we can partition

```math
D=D_*\ \sqcup\ D_1\ \sqcup\ D_2\ \sqcup\cdots
```

with these properties.

* Each fixed $`D_i`$ has a positive limit of $`|D_i|/L`$ and is contained in a subspace $`H_i`$ of size $`O_i(L)`$.
* The total of $`|D_i|/L`$ with $`i>J`$ has upper limit tending to zero with $`J`$.
* $`E(D_*)=o(L^3)`$.

At each stage on the remaining points take the supremum of limiting proportions in a subspace of size $`O(L)`$, over further subsequences and all constant bounds. If it is zero, stop. Otherwise take such a subspace and subsequence giving more than half the supremum, and remove its intersection as one piece. The selected proportions are summable, so these suprema tend to zero if the procedure continues. On the remainder after $`J`$ stages the upper limit of energy in units of $`L^3`$ must therefore tend to zero by Section 1. Indeed any fixed positive lower bound on that energy gives both a positive lower bound on the number of remaining points in units of $`L`$ and a uniform instance of Section 1. Use a diagonal subsequence retaining only the first $`j`$ pieces at the $`j`$th chosen index, taking the errors of the individual proportions at most $`1/j^2`$ and the energy of the remainder within $`1/j`$ in the stated units of its stage upper bound. This gives all three properties. A finite extraction is interpreted in the same way.

The number of ordered solutions of $`x+y=z`$ in $`D`$ involving $`D_*`$ is $`o(L^2)`$. For example with $`x\in D_*`$, Cauchy–Schwarz bounds the number by

```math
|D|^{1/2}\big(E(D_*)E(D)\big)^{1/4},
```

by first using the sum multiplicities and then applying Cauchy–Schwarz to the two difference multiplicities. The other two positions give the same bound, changing signs if necessary.
