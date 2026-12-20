# Replacing a prime in the common displacement

[Main results and proof index](README.md)

Use [the notation of the theorem](README.md#1-the-bounds), and set $`\ell=\log L`$. Throughout $`1\le Q\le L^2`$ may depend on $`N`$. At a narrow time we require radius $`T/(QN)`$ at every speed. Write $`Z_Q`$ for the number of distinct centers and $`R_Q`$ for the total number of hits at this radius.

## 1. Probabilities at one pair

For a fixed ordered pair $`x,y`$ the narrow hits have

```math
0<|D_{xy}|\le 2TW/Q
```

if their centers are distinct. Each nonzero displacement costs at most $`2T/(N^2 W Q)`$ in probability. Indeed there are $`(x,y)`$ choices of solution to the numerator equation modulo common lifts, differing by multiples of $`(x/G,y/G)`$ where $`G=(x,y)`$. Each costs at most $`2T/(N Q\max(x,y))`$ by the faster label. Thus the probability of a pair at distinct centers with a given positive integer $`r`$ dividing $`D_{xy}`$ is

```math
O(1/(N^2 Q^2 r)). \tag{2}
```

The same count with $`Q=1`$ gives the small-displacement deletion in Corollary 2.

In particular the expected number of ordered pairs of individual narrow hits at distinct centers is $`O(1/Q^2)`$ and

```math
\mathbb E \sum_{x,y}\omega(|D_{xy}|)^2
  \ll \ell^2/Q^2. \tag{3}
```

Here and below this sum is over hit pairs at distinct centers. To see (3), expand the square and use (2) on the product of the distinct primes involved. The displacements have polynomial size, so their candidate primes have reciprocal sum $`O(\ell)`$ by Mertens' estimate.

## 2. A transfer for label conditions

Let $`\mathcal E_N`$ be any subset of ordered triples of labels. Suppose on a subsequence there is probability bounded below by a positive constant of original hits at distinct centers with labels in $`\mathcal E_N`$ and $`d\ge L^{f_N}`$. For any $`Q`$ as above, on the same subsequence we claim

```math
\Pr\left(
\begin{array}{c}
  \text{there are narrow hits at distinct centers}\\
  \text{with labels in }\mathcal E_N,\quad R_Q\le\ell^{40}
\end{array}
\right)\gg\frac1{Q^2\ell^{27}}. \tag{4}
```

First, except at cost $`o(1)`$, every triple in the hypothesis has some prime $`r>L^{12}`$ dividing $`d`$. Indeed if no such prime exists then the part of $`|D_{xy}|`$ on primes at most $`L^{12}`$ has logarithm at least $`f_N\ell`$. By (2) at $`Q=1`$ the expected sum of these logarithms over all pairs is

```math
O\left(\sum_{p\le L^{12}}\frac{\log p}{p-1}\right)
  =O(\ell)
```

by Mertens' estimate, summing over all powers of each prime. Use Markov. Also discard any pair whose nonzero displacement shares a prime above $`L^{12}`$ with either label. By (2) the sum of the costs is $`O(L/L^{12})`$ since any label has $`O(L)`$ prime factors. Thus each such $`r`$ is coprime to $`xyz`$.

Discard original times with more than $`K`$ hits at the original radius, for a sufficiently large fixed $`K`$, at cost $`O(1/K)`$ by the first moment. At remaining times witnessing the hypothesis choose one triple and prime $`r`$ by a fixed measurable rule. Every selected label has rank at most $`K`$ among the multiples in the list of the reduced denominator of its center, in increasing order. All smaller multiples would hit at the same center.

## 3. The map and its inverse

Since $`r\mid d`$ and $`r`$ is a unit at all three labels, there is a common $`k\bmod r`$ with

```math
r\mid n_v+k v\qquad (v=x,y,z).
```

For every prime $`s`$ in the range $`r/(2Q)<s<r/Q`$ not dividing $`xyz`$, put

```math
t'=\frac{s(t+k)}r,\qquad
n'_v=\frac{s(n_v+k v)}r. \tag{5}
```

Use compatible lifts and then reduce time modulo one. These are narrow hits, with the center differences multiplied by $`s/r`$ and all three ranks preserved. In fact $`r,s`$ are units modulo $`v`$, so $`(n'_v,v)=(n_v,v)`$. Also $`D'_{xy}=(s/r)D_{xy}`$ is divisible by $`s`$. The prime number theorem gives $`\gg r/(Q\log(r/Q))`$ choices of $`s`$, since $`r/Q>L^{10}`$ and $`O(L)`$ exclusions are harmless.

Push forward the original time measure on the selected set, dividing it equally among these choices. Its total mass stays bounded away from zero. At a narrow time $`t'`$ fix the labels $`x,y`$ of a possible first pair. For fixed $`s\mid D'_{xy}`$ and $`Q s<r<2Q s`$, the input time modulo one is unique if it exists. Indeed $`t=r(t'+b)/s\bmod1`$, where $`b\bmod s`$ is fixed by

```math
n'_x+b x\equiv0\bmod s
```

and $`s\nmid x`$. There was only one selection at that time. This includes uniqueness even if several third labels are possible at the output.

For each $`s,r`$ the density is therefore

```math
\ll\frac{r}{s}\cdot\frac{Q\log(r/Q)}r.
```

The first factor is the Jacobian. One may split into finitely many pieces according to the integer numerators, shifts and lifts, then restrict the linear maps to the selected sets. The number of possible primes $`r`$ is $`O(Q s/\log(Q s))`$. Consequently the density at the fixed output pair is $`O(Q^2\omega(|D'_{xy}|))`$.

## 4. Discarding large counts

Discard the contribution from pairs with $`\omega(|D'_{xy}|)>\ell^3`$. Its mass is $`O(1/\ell)`$ by (3) and the density bound. At each output center at most $`K`$ labels can serve as a prescribed member of the pair by rank preservation. Thus the remaining density is

```math
O_K(Q^2\ell^3 Z_Q^2).
```

By [Distinct tails, Theorem 1](../distinct-tails/README.md#1-the-bound) with exponent $`1/2`$,

```math
\mathbb E Z_Q^2 1_{\{Z_Q\ge\ell^{12}\}}
  \ll (1+\log Q)Q^{-2}\ell^{-6}.
```

Indeed the mean parameter there is $`2T|V|/(QN)\ll1/Q`$, with $`V`$ the full list. The function $`u^2(1+\log^+(1/u))`$ is increasing for $`u>0`$. This deletion costs $`o(1)`$ in pushed mass since $`\log Q\le2\ell`$.

The density is now $`O_K(Q^2\ell^{27})`$. When $`Z_Q\ge2`$ there are at least $`R_Q`$ ordered pairs of individual hits at distinct centers, since each hit has a partner. Therefore the narrow event $`Z_Q\ge2,\ R_Q>\ell^{40}`$ has probability $`O(1/(Q^2\ell^{40}))`$ by (2). Removing it costs another $`o(1)`$ in pushed mass. The remaining output times witness the event in (4), proving the claim.
