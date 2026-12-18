# Incidence and sumset estimates

[Main results and proof index](README.md)

We recall the versions of the standard estimates used in this article. The arguments also explain why the subpower losses are sufficient.

## 1. Lines and points

For $`m`$ distinct points and $`n`$ distinct lines in the real plane, the Szemerédi–Trotter bound on incidences is

```math
O(m^{2/3}n^{2/3}+m+n).
```

For the crossing proof, join consecutive points along each line. The resulting simple straight-line graph has $`e`$ edges with at most $`n^2`$ crossing pairs, and at least the incidence count minus $`n`$ edges. Every crossing pair has four distinct endpoints. A planar simple graph has at most three times as many edges as vertices by Euler's formula. Keep each point independently with probability $`p`$, take the induced graph, and delete at most one edge per remaining crossing pair. Taking expectations gives

```math
p^2 e\le 3pm+p^4n^2.
```

If $`e>6m>0`$, take $`p=6m/e`$ to get the estimate. Otherwise the estimate is immediate.

## 2. Small sumsets

For nonempty finite sets in an abelian group we use Ruzsa's triangle inequality

```math
|A-C|\le |A-B|\, |B-C|/|B|.
```

Indeed choose one witness $`a-c`$ for each difference. The pairs $`(a-b,b-c)`$ for these witnesses and all $`b\in B`$ are distinct.

If $`|A+B|\le K|A|`$, the Plünnecke–Ruzsa inequality gives

```math
|m B-n B|\le K^{m+n}|A| \qquad(m,n\ge0),
```

where $`mB`$ is the $`m`$-fold sumset with $`0B=\{0\}`$. For the minimizing-subset proof due to Petridis, choose nonempty $`X\subseteq A`$ minimizing $`r=|X+B|/|X|`$. For any finite $`C`$ we have

```math
|X+B+C|\le r|X+C|.
```

Indeed add the translates by $`c\in C`$ one at a time. If $`Y\subseteq X`$ consists of those $`x`$ for which $`x+c`$ has already been counted, then all of $`Y+B+c`$ has already been counted on the left. The increment on the left is at most $`|X+B|-|Y+B|\le r(|X|-|Y|)`$ by minimality. Hence $`|X+kB|\le K^k|X|`$ for every nonnegative integer $`k`$. Use the triangle inequality with middle set $`-X`$.

## 3. Additive energy

Let $`A`$ be a set of at most $`N^{1+o(1)}`$ elements of an abelian group, and suppose at least $`N^{3-o(1)}`$ ordered quadruples in $`A^4`$ satisfy $`a+b=c+d`$. Then some $`A'\subseteq A`$ has $`N^{1-o(1)}`$ elements and $`|A'+A'|\le N^{1+o(1)}`$. This is the polynomial Balog–Szemerédi–Gowers theorem in the form needed in [the exact residue argument](paths.md#6-keeping-small-sumsets).

In fact keep sums with at least $`N^{1-o(1)}`$ representations, choosing the cutoff sufficiently slowly so that these sums still account for $`N^{3-o(1)}`$ quadruples. Their number is at most $`N^{1+o(1)}`$ and the pairs yielding them form at least $`N^{2-o(1)}`$ edges between two copies of $`A`$. Apply the [three-edge path argument](cells.md#6-two-residue-functions-with-one-common-error-set), with $`N`$ replacing the size parameter $`T`$ there. It gives sets $`A',A''`$ on the two sides, each of size $`N^{1-o(1)}`$, with $`|A'+A''|\le N^{1+o(1)}`$. Apply §2 with $`A''`$ as the base and $`A'`$ as the added set, $`m=2,n=0`$.

## 4. Entropy

For clarity, in [the residue argument](cells.md) the normalized entropy of a finite random variable $`X`$ of law $`(p_x)`$ is

```math
\operatorname H(X)=-\sum_{p_x>0}p_x\log_N p_x.
```

Conditional entropy is the average of the entropies of the conditional laws. Factoring each joint probability gives the chain rule

```math
\operatorname H(X,Y\mid Z)=\operatorname H(X\mid Z)
  +\operatorname H(Y\mid X,Z).
```

By concavity of $`-p\log_N p`$, conditioning can only decrease entropy on average and uniform probabilities maximize it on a fixed support. The conditional mutual information

```math
I(X;Y\mid Z)
  =\operatorname H(X\mid Z)-\operatorname H(X\mid Y,Z)
```

is therefore nonnegative. The chain rule gives symmetry in $`X,Y`$ and

```math
I(X;Y,W\mid Z)=I(X;Y\mid Z)+I(X;W\mid Y,Z).
```

These formulas apply without $`Z`$ by taking it constant. If $`D`$ is determined by $`X,Z`$, adjoining it to $`X`$ leaves $`I(X;Y\mid Z)`$ unchanged. In particular if $`D`$ is also determined by $`Y,Z`$, this mutual information is at least $`\operatorname H(D\mid Z)`$. More generally

```math
\operatorname H(D\mid Z)\le I(X;Y\mid Z)
  +\operatorname H(D\mid X,Z)+\operatorname H(D\mid Y,Z)
```

by adjoining $`D`$ to both $`X`$ and $`Y`$ and using the chain rule. Interchanging the two variables in $`I`$ and expanding from the definition proves the stated upper bound on the increase.

## 5. Integers of polynomial height

An integer $`m`$ with $`1\le m\le N^C`$ has $`N^{o(1)}`$ positive divisors uniformly for fixed $`C`$. For fixed $`\epsilon>0`$, each prime $`p`$ above $`2^{1/\epsilon}`$ contributes a factor $`a+1\le p^{\epsilon a}`$ for $`p^a\Vert m`$. The finitely many smaller primes contribute at most a power of $`\log(2N)`$, so the claim follows on decreasing $`\epsilon`$.

For [the examples](examples.md) we need three primes between $`m`$ and $`2m`$ for all large integers $`m`$. Here is the elementary binomial argument. Write $`\vartheta(t)=\sum_{p\le t}\log p`$ over primes, now with natural logarithms. All primes in $`(\lceil n/2\rceil,n]`$ divide $`\binom{n}{\lfloor n/2\rfloor}`$. Iteration gives

```math
\vartheta(n)\le (2 n+O(\log n))\log 2.
```

The exponent of $`p`$ in $`\binom{2m}m`$ is

```math
\sum_{j\ge1}\bigl(\lfloor 2m/p^j\rfloor-2\lfloor m/p^j\rfloor\bigr)
```

by counting multiples in the factorials. Each summand is at most one. Primes up to $`\sqrt{2m}`$ contribute at most $`\sqrt{2m}\log(2m)`$ to the logarithm. Larger primes occur at most once, and for $`2m/3<p\le m`$ none occur for large $`m`$. Thus

```math
\begin{aligned}
  2m\log 2-\log(2m+1)
  &\le\log\binom{2m}m\\
  &\le o(m)+\vartheta(2m/3)+\vartheta(2m)-\vartheta(m).
\end{aligned}
```

This gives $`\vartheta(2m)-\vartheta(m)\gg m`$, as required.
