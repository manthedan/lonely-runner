# Applying the determinant to one edge

[Main results and proof index](README.md)

## 1. A uniform divisor bound

Use a [band](README.md#2-organizing-the-proof) of weight at least $`N^2 B_0^{-2}`$, with $`B_0=\log S`$. We use the [admissibility cut](../slope-path/arithmetic.md#2-weighted-triples). Call a positive integer at most $`H`$ admissible if its part on primes through $`\exp((\log S)^2)`$ is at most $`\exp(\sqrt S)`$. Require each $`C_x,C_y,C_z`$ to be admissible. The cost is $`o(N^2 B_0^{-100})`$ by the same reciprocal sum, using the opposite divisor bound. Every divisor of an admissible number is admissible.

For every nonzero integer of absolute value at most $`\exp(2 L^3)`$ there are at most $`H^{o(1)}`$ admissible divisors, uniformly. Indeed the number of possible prime factors is $`O(L^3)=O(S^{6000})`$, and we are choosing at most $`S/(\log S)^2`$ with repetition above the cutoff, with at most $`\exp(\sqrt S)`$ possibilities for the rest.

## 2. The range of larger coefficients

Assume $`h>G^2`$ as in [the first range](README.md#2-organizing-the-proof). We have

```math
C_z\gg h/G>\sqrt h\ge H^{1/4}.
```

Some pair $`x,y`$ supports weight at least $`1/(2 B_0^2)`$. At that pair retain a dyadic band $`h\asymp h_*`$ and a dyadic band $`T/2<C_z\le T`$ carrying at least $`L^{-4}`$ weight together, since all parameters have polynomial size. At any one integer $`C_z`$ the weight is at most $`2/T`$ by the opposite divisor bound.

Apply [the weighted lemma](sieve.md#1-either-a-height-bound-or-one-common-integer) after normalizing this weight to one, with the row of $`z`$ at each occurrence. Take

```math
W=x/G,\qquad y_{\mathrm{lemma}}=y/G,\qquad
c_i=C_z,\qquad U_i=\operatorname{sgn}(c)\,u_z,\qquad
A_i=b,\qquad f_{\mathrm{lemma}}=f/G.
```

Indeed $`c_i U_i f_{\mathrm{lemma}}(j_z)=c z/G`$ is integral by the original relation. We can use $`B=6`$ in the lemma and $`P\ll h_*, Q=G`$. Its first alternative contradicts (2) of the main argument. The second gives $`C_z\mid D b`$ on weight at least $`L^{-5}`$ before normalization. Since $`(b,c)\mid x`$ by primitivity, we obtain $`C_z\mid D x`$. By §1 at most $`H^{o(1)}`$ values occur there, so the weight is at most $`H^{-1/4+o(1)}`$, a contradiction.
