# Averaging a shifted sampling test

[Main results and proof index](README.md)

Use the variables in [the finite array](README.md#3-a-finite-array-of-selection-counts).

## 1. Positions and residue classes

For a diagonal row take a bin $`1\le a<L`$ and a rational $`t\in[0,1/2]`$. Use all positions

```math
\mathcal A=\{(m,n)\in\mathbb Z^2:m\ge1,\ am<B,\ |mt-n|<(a+1)/L\}.
```

Only the two integers $`\lfloor mt\rfloor,\lfloor mt\rfloor+1`$ need checking for each $`m`$. Require every $`g=\gcd(m,n)`$ to be in $`\{1,2,3,4,6\}`$, at most six distinct primitive directions $`(m/g,n/g)`$, and some nonzero row modulo five having nonzero dot product with every one of these primitive directions.

At each of $`p=2,3`$ choose one projective direction $`h_p\in\{0,\ldots,p\}`$, representing $`(1,h_p)`$ if $`h_p<p`$ and $`(0,1)`$ otherwise. Take a pair of residues $`(r,h)`$ modulo 72 uniformly subject to being nonzero and on the chosen direction modulo each of two and three. For each position put

```math
c_{m,n,d}=\Pr(\gcd(mr+nh,72)=d).
```

The diagonal row asserts

```math
\sum_{(m,n)\in\mathcal A}\sum_{d\mid72}c_{m,n,d}Y_{a,m,d}
  \ge1. \tag{1}
```

## 2. A probability law on pairs

Fix $`P\ge5`$ and $`Q=72\prod_{5\le p\le P}p`$. Extend the law of $`(r,h)`$ to residues modulo $`Q`$ by the following independent choices at the remaining primes. Each primitive direction from $`\mathcal A`$ rules out just one projective direction for a row modulo $`p`$ to have nonzero dot product with it. Assign probability $`1/p`$ to each distinct ruled-out direction. For $`p=5`$ the extra requirement leaves at most five ruled-out directions. For $`p\ge7`$ at most six are ruled out. Thus in every case assign the remaining mass to an unused direction. Within each direction take a uniform nonzero pair. In particular $`\gcd(r,h,Q)=1`$.

For each position individually, lift the second coordinate to a uniform $`u`$ modulo $`mQ`$ above $`h`$. Then

```math
mr+nu\bmod mQ
```

has probability $`c_{m,n,d}`$ to be in class $`d`$ modulo 72, and is uniform within this class modulo $`mQ`$.

To verify this, one may lift the first coordinate uniformly as well, since $`mr\bmod mQ`$ does not change. The two lifts are conditionally independent given the original pair modulo $`Q`$. Work separately at each prime dividing $`mQ`$.

* For $`5\le p\le P`$ the value is zero modulo $`p`$ with probability $`1/p`$, since $`p\nmid g`$. Otherwise it is uniform on nonzero residues. At least one coefficient is a unit, so the higher digits are uniform. For $`p>P`$ there is no initial constraint, and the same uniformity holds.
* For $`p=2,3`$ first divide the linear form by $`g`$. Modulo $`p`$ the result is either always zero or uniform on nonzero residues. Its higher digits are uniform since at least one divided coefficient is a unit. Restoring $`g`$, the result is either uniform on multiples of $`p^{v_p(g)+1}`$ or uniform at valuation exactly $`v_p(g)`$. Since $`v_p(g)<v_p(72)`$, both are mixtures of uniform distributions within our gcd classes at that prime.

This proves the assertion by the Chinese remainder theorem. It concerns the marginal of each position, and no independence between positions is needed.

## 3. Applying sampling

Use the law on $`(r,h)`$ modulo $`Q`$, then take $`u`$ uniformly among $`1\le u\le U`$ congruent to $`h\bmod Q`$. Send $`N`$ to infinity first, then $`U`$ and finally $`P`$. Write $`I=(a/L,(a+1)/L)`$. For each fixed $`u`$ the [sampling theorem](../rough-grid/transfer.md#1-the-test) at shift $`-u`$ and height four applies to all but $`o(N)`$ indices $`j<N`$ coprime to $`u`$. Indeed one can choose its primorial cutoff tending to infinity sufficiently slowly. In particular, for such good $`j`$ with $`j/N\in I`$,

```math
\sum_{(m,n)\in\mathcal A} 1_{A_N}(mj+nu)\ge1.
```

The shift sign accounts for the use of $`|mt-n|`$. Both strict bounds defining $`\mathcal A`$ follow from the open bin. Sum on $`j\equiv r\bmod Q`$ in this bin and multiply by $`LQ/N`$.

For fixed $`P,U`$ the normalized count on the right tends to one before excluding noncoprime pairs and exceptions. The latter among coprime pairs cost $`o(1)`$ since the range of $`u`$ is fixed. The noncoprime pairs cost at most

```math
\sum_{\substack{p>P\\p\mid u}}\frac1p+o(1).
```

Indeed only primes above $`P`$ can divide both coordinates. Averaging over $`u`$ in its progression and taking $`U\to\infty`$, the upper limit of this loss is at most $`\sum_{p>P}p^{-2}`$. Counting each prime gives probability at most $`1/p+O(Q/U)`$ for $`p\mid u`$, with total additional cost $`O(Q\log U/U)`$.

For a position on the left, the normalized sum over the full bin in the specified residue class is

```math
\frac{LQ}{N}\#\{w\in A_N:w/N\in mI,\ w\equiv mr+nu\bmod mQ\}
  +o(1).
```

Here the bounded shift changes at most a bounded number of labels at each endpoint for fixed $`U`$. This expression before the error is bounded uniformly in $`N,U`$ for fixed data. As $`U\to\infty`$ the lift $`u\bmod mQ`$ tends to the uniform lift in §2. Replacing its law by that lift thus costs a quantity tending to zero uniformly in $`N`$. Under the ideal law each $`w`$ of class $`d`$ has probability $`c_{m,n,d}/(mQ\pi_d)`$ to meet the congruence. Hence the corresponding limit of the averaged expression is $`\sum_d c_{m,n,d}Y_{a,m,d}`$ by the array definitions. This calculation only needs convergence of the class totals and does not assume convergence in the individual finer residue classes.

We obtain (1) with right side $`1-\sum_{p>P}p^{-2}`$. Letting $`P`$ tend to infinity proves (1).
