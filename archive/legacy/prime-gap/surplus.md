# An excess of earlier prime factors

[Main results and proof index](README.md)

Continue with [the paired measure](transfer.md). All primes denoted by $`q`$ in §§1–2 belong to $`\mathcal Q`$.

## 1. Producing new coincidences

At a state call $`q`$ available for $`i`$ if

```math
q\nmid S x y z_i a_i b_i c_i.
```

Uniformly the unavailable primes have reciprocal sum $`o(1)`$. The product has polynomial size since the normal is given by a primitive cross product using a lift in $`[0,1)`$, and the smallest test prime exceeds any fixed power of $`\log N`$. Let $`M_{ij}`$ count primes available for both indices at which

```math
a_i/b_i=a_j/b_j\pmod q.
```

If $`F_q`$ denotes $`F`$ restricted to extensions for which $`q`$ is available, Cauchy over at most $`q`$ residues gives

```math
\sum_{i,j}\frac{w_i w_j}{p_i p_j} M_{ij}
  \ge\sum_q\frac{F_q^2}q
  \ge (h-o(1)) F^2. \tag{14}
```

Use $`F^2-F_q^2\le2F(F-F_q)`$ and sum the unavailable prime estimate against the individual weights.

Remove $`M_{ij}<h/2`$ in (14) at cost at most $`hF^2/2`$ per state. Also remove pairs violating (11). Indeed for one rational slope write $`a_i=k a_0,\ b_i=k b_0`$ with primitive $`(a_0,b_0)`$. Since $`(k,c_i)=1`$, each $`p_i`$ for that slope divides the fixed nonzero integer $`a_0 x+b_0 y`$ of polynomial size. The weight sum on one slope is therefore $`O(H^6(\log N)/A)`$ by (9). Even after multiplying by $`\#\mathcal Q\le\exp(H^{200000})`$ and the bound for $`F`$, the cost is $`o(H^{-10})`$ per state.

Sum over pairs and integrate. By (10) and (13), on the transferred outputs with $`M_{ij}\ge h/2`$ and (11) we obtain

```math
\int\sum_{\mathrm{outputs}} w_i w_j M_{ij}\,dt'
  \gg h H^{-4}. \tag{15}
```

## 2. The inherited primes

Every selected input for $`i`$ had at least $`h-L^{9/10}`$ common primes in $`\mathcal Q`$ by (5). Each divides $`S`$ since all primes of $`U`$ are larger, and divides none of $`x,y,z_i,c_i`$ by the deletions in [Inputs §2](inputs.md#2-the-earlier-primes). Moreover at most $`h+L^{9/10}`$ primes of $`\mathcal Q`$ divide $`S`$. The same statements hold for $`j`$, with the **same** $`S`$. Thus at least $`h-3L^{9/10}`$ primes divide $`J'`$ and are coprime to $`c_i c_j z_i z_j`$.

By (12) these primes divide the output displacement $`D_{z_i z_j}`$. Every prime counted in $`M_{ij}`$ also divides this displacement, and none of those primes divides $`S`$. Consequently

```math
\omega(D_{z_i z_j})\ge h-3 L^{9/10}+M_{ij}
  \ge 7h/5 \tag{16}
```

for sufficiently large $`N`$ on every output in (15).

## 3. Charging the output

Let $`Z(t')`$ count distinct centers of hits from the whole list at radius $`T/N`$. Let $`M(t')`$ be the maximum of $`\omega(D)`$ over displacements of two hits at distinct centers. Write $`B_1(t')`$ for the analogous maximum of the number of distinct prime factors of $`D`$ of any size. Use zero for the maxima of empty families.

At any output time, for fixed labels $`x,y`$ the numerators fix $`J',l'`$ up to the change of lift and fix $`v`$. The three primes $`p_i,p_j,r`$ divide $`J'`$. Specifying them gives $`S,l_0`$, hence the whole state. Bound the sum of products $`w_i w_j`$ for each such choice by $`O(H^{12})`$ using (9). The preserved rank gives at most $`K`$ choices of each label at its assigned center. Using (16) as well, the integrand of (15) is at most

```math
O\left(H^{12} Z^2 B_1^3 M\,{\mathbf{1}}_{M\ge 7h/5}\right).
```

For any fixed positive integer $`k`$ we have

```math
\int B_1^k\ll_k H^k,\qquad
\Pr(M\ge 7h/5)\ll \exp(-h/20).
```

Indeed for the first estimate expand the power on each pair, grouping repeated primes, and bound the maximum by a sum. The pair count from [Inputs §1](inputs.md#1-projection-to-a-pair) gives the reciprocal of the product of distinct primes times $`O(1/N^2)`$, and all displacements have polynomial size. The reciprocal sum over the primes is $`O(H)`$. For the second use the same estimate on a pair with nonzero displacement $`D`$, expanding

```math
(7/5)^{\omega(D)}
  =\prod_{q\in\mathcal Q}
(1+(2/5){\mathbf{1}}_{q\mid D}).
```

The integrated sum over pairs is $`O(\exp(2h/5))`$. Apply Markov, using $`(7/5)\log(7/5)-2/5>1/20`$.

Finally, $`\int Z^{5/2}\ll1`$ by the [distinct-center estimate](../distinct-tails/README.md#1-the-bound). Using $`M\le B_1`$ and Hölder with exponents $`5/4,10,10`$, the left hand side of (15) is

```math
\ll H^{16}\exp(-h/200)
  =o(H^{-4}).
```

This contradicts (15), proving Theorem 1.
