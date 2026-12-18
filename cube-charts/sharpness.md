# Sharpness at the quadratic scale

[Main results and proof index](README.md)

The exponent two in [the dense theorem](README.md#1-the-result) cannot be lowered, even in the weighted version. For any fixed integer $`M\ge1`$ we can take **one list of primes** in $`[MN^2,2MN^2)`$ and achieve total weight $`\gg_M N^2`$. Both the labels and the three coefficients on each edge will be pairwise coprime within their respective triples.

Let $`U`$ be all primes in this interval. By the prime number theorem $`|U|\gg_M N^2/\log N`$. Take a uniform random $`N`$-element subset $`V`$ of $`U`$ and put $`L=4\lceil\sqrt M\rceil`$. With probability tending to one, for **all** distinct $`y,z\in U`$ and integers $`1\le n\le LN`$, at most $`m=\lceil(\log N)^3\rceil`$ elements $`x\in V`$ admit

```math
nx=By+Cz,\qquad |B|,|C|\le LN
```

with $`B,C`$ integers.

Indeed fix $`y,z,n`$. For a fixed $`C`$, the restriction on $`x`$ puts $`B`$ in an interval of length at most $`n`$. Also $`By\equiv-Cz\bmod n`$ and $`y>n`$ is prime for all sufficiently large $`N`$. This gives at most two choices of $`B`$ per $`C`$, hence at most $`2(2LN+1)`$ candidates for $`x`$. A given $`m`$-element subset of $`U`$ survives sampling with probability at most $`(N/|U|)^m`$. The probability of at least $`m`$ candidates in $`V`$ is therefore bounded by

```math
\binom{2(2LN+1)}{m}(N/|U|)^m
  \le (K_M\log N/m)^m
```

for a constant $`K_M`$. This beats any polynomial loss. A union bound over $`y,z,n`$ proves the assertion.

Keep a list satisfying this property, and all ordered triples of distinct labels. The sums $`a x+b y+c z`$ with $`a,b,c\in[0,LN]\cap\mathbb Z`$ lie between zero and $`6MLN^3`$. Since $`L^2>6M`$, there are more triples of coefficients than possible values. Subtract two giving the same value and divide by the gcd of the resulting coefficients. This gives a primitive relation of height at most $`LN`$. No coefficient vanishes, since the labels are distinct primes larger than $`LN`$. The gcd of any two coefficients must divide the third label by primitivity. Thus this gcd is one. The property of the list supplies the three opposite multiplicity bounds, regardless of which relation is chosen.

We may discard triples with any absolute coefficient below $`N/(\log N)^5`$ at cost $`o(N^3)`$ by the same multiplicities. Thus $`MN^2\le D<2MN^2`$, and assigning weight $`1/(LN)`$ to each remaining triple gives all the [weighted hypotheses](../three-omissions/README.md#1-weighted-triples). Indeed this weight is at most the reciprocal of the height, and at a fixed pair the weight with opposite coefficient divisible by any $`j\ge1`$ is at most

```math
\frac{m}{LN}\left\lfloor\frac{LN}{j}\right\rfloor.
```

The total weight is $`(1-o(1))N^2/L`$. This example makes no assertion about almost coverage.
