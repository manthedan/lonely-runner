# Why the normalized height matters

[Main results and proof index](README.md)

We show that one cannot simply drop the polynomial upper bound on $`D`$ even with all three estimates (4). For every fixed $`0<\alpha\le1`$ there are three lists of at most $`N`$ positive integers each, with all speeds comparable to each other, and a large family of triples on them such that

* on each triple the three pair gcds are one and $`D`$ grows faster than any fixed power of $`N`$,
* the three absolute coefficients are each products of two primes of exponent $`\alpha/2`$,
* the relation is primitive and the weight is $`1/h`$ on each triple,
* all three opposite divisor estimates hold.

The family has $`N^{2+\alpha-o(1)}`$ distinct settings $`x,y,|c|`$, so one cannot even replace $`[D]=\mu`$ in [Theorem 1](README.md#1-statements) by a lower bound $`D\ge N^\mu`$ with no upper bound, for example at $`\mu=5/2`$ and $`\alpha<1`$. This example concerns the exponent-scale assertions. It does not give an almost cover.

## 1. Three collections of products

Put $`H=N^\alpha`$ and $`S=\lfloor N/H\rfloor`$. Partition the primes in $`[\sqrt H/3,\sqrt H/2]`$ into three sets of sizes as equal as possible. For each set take the collection of all products of two different primes in the set. Denote the resulting collections by $`I,J,K`$. Each has size $`N^{\alpha-o(1)}`$ by the prime number theorem. Every product lies in $`[H/9,H/4]`$.

Let $`L`$ be the product of all the primes in the three sets, so $`L`$ grows faster than every fixed power of $`N`$. Choose residues for $`A,B`$ modulo $`L`$ so that $`(A,B)`$ reduces

* to $`(0,1)`$ on the primes for $`I`$,
* to $`(1,0)`$ on those for $`J`$,
* to $`(1,-1)`$ on those for $`K`$.

Take positive representatives at most $`L`$ and add independent uniform multiples $`L t`$ with $`L^3\le t<2L^3`$ integral to each. Use

```math
A_i=A+iL,\qquad B_j=B+jL,\qquad C_k=A+B+kL.
```

We can fix the choices so that $`\gg S^2`$ pairs $`1\le i,j\le S`$ have $`\gcd(A_i,B_j)=1`$. Indeed any common divisor exceeding one is coprime to $`L`$. For each pair the probability of a common divisor exceeding one is at most

```math
\sum_{d=2}^{3 L^4}(1/d+L^{-3})^2
  \le \zeta(2)-1+o(1)<1.
```

Here each eligible divisibility test on the random lift is one residue modulo $`d`$. The claim follows by averaging.

## 2. Speeds and coefficients

Use the lists

```math
\begin{array}{lll}
  x=A_i/u, & 1\le i\le S,  & u\in I,\\
  y=B_j/v, & 1\le j\le S,  & v\in J,\\
  z=C_k/w, & 2\le k\le 2S, & w\in K.
\end{array}
```

These are integers by the residue choices. Each list has size at most $`N`$, since each product collection has at most $`H/4`$ elements and $`2S\le 2N/H`$. Within each list the labels are distinct. Indeed all ratios between the numerators in one list differ from one by $`O(S/L^3)`$, whereas distinct denominators have ratio differing from one by at least $`1/H`$.

Use the selected coprime pairs $`i,j`$ with $`k=i+j`$, and all triples $`u,v,w`$. The relation

```math
u x+v y-w z=0
```

has pairwise coprime coefficients, and the three speeds are also pairwise coprime since $`C_k=A_i+B_j`$. They are comparable with $`L^4/H`$ and hence all different on the triple.

Each pair of labels determines the missing index among $`i,j,k`$, hence each permitted value of the opposite coefficient has at most one completion. Its weight is at most the reciprocal of that coefficient's absolute value. The three estimates (4) follow by the harmonic bound. The number of triples is of order $`S^2|I||J||K|=N^{2+\alpha-o(1)}`$, and the weight is of order $`1/H`$ per triple. This proves all assertions.
