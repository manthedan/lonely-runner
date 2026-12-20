# Sharpness of the raw threshold

[Main results and proof index](README.md)

For every $`0<\alpha<1/2`$ and $`\beta>\alpha`$, there are three lists as in [Theorem 1](README.md#1-the-result) with $`\gg N^2 H`$ primitive records (1). The exponent range here concerns this example alone.

Take $`L=\lfloor\sqrt N\rfloor`$, $`H=N^\alpha`$ and $`S=N^{1/2+\beta}`$. For coprime integers $`a,b\in[S,2S]`$ use three copies of the list

```math
a j+b k,\qquad 1\le j,k\le L.
```

The map is injective since every nonzero relation between $`a,b`$ uses a coordinate of size at least $`S`$.

Choose $`A,B,C\in[H,1.1H]`$ integral with $`(B,C)=1`$, and a coprime first pair $`j_1,k_1\in[L/5,L/4]`$. There are $`\gg H^3 L^2`$ choices by the union bound over prime divisors and $`\sum_{n\ge2}n^{-2}<1`$. Choose $`j_2,k_2`$ in that same interval so both entries of

```math
(j_3,k_3)=
  \frac{A(j_1,k_1)+B(j_2,k_2)}{C}
```

are integral. There are $`\gg (L/H)^2`$ choices since each congruence gives one residue modulo $`C`$ and $`L/H\to\infty`$. Require $`\Delta=j_1 k_2-k_1 j_2\ne0`$, excluding at most one value of $`k_2`$ per $`j_2`$. Both third entries lie in $`[1,L]`$ for large $`N`$. This gives $`\gg N^2 H`$ different records with primitive normal $`(A,B,-C)`$ and all labels comparable to $`N^{1+\beta}`$.

Finally draw the coprime pair $`a,b`$ uniformly. For the three labels $`x,y,z`$, the common gcd $`G`$ divides $`\Delta`$ by taking linear combinations of $`x,y`$ giving $`a\Delta,b\Delta`$. For each $`d\mid|\Delta|`$ the probability that $`d\mid x`$ is $`O(1/d+1/S)`$. Indeed before conditioning on coprimality, the congruence requires $`b`$ divisible by $`(j_1,d)`$ since $`(j_1,k_1)=1`$, and fixes $`a`$ modulo $`d/(j_1,d)`$. Count the pairs satisfying these two requirements and use the positive probability of coprimality.

As $`0<|\Delta|\le N`$ there are only $`N^{o(1)}`$ divisors to consider. Thus with a suitably slow $`\epsilon\downarrow0`$ the proportion of records with $`G>N^\epsilon`$ tends to zero in expectation. Freeze a choice of $`a,b`$ with at least half the records remaining. All those records have the required reduced height.
