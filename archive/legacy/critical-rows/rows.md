# A bound for the multiplicity at a coefficient

[Main results and proof index](README.md)

Assume the hypotheses of [Theorem 3](README.md#1-statements). Use $`A=(\mu-1)/2>3/4`$ and the [critical families](copy.md) of height exponent $`h`$.

Suppose a failure of the bound with (5). Along a subsequence and after taking $`h=[L]`$, the set of primitive records in the indicated rows must have count exponent $`2+h`$ by (3). Since the rows have at least $`N^{\epsilon+(h-A)_++o(1)}`$ completions each, the number of occupied rows $`x,y,c`$ in this family is at most

```math
N^{2+h-\epsilon-(h-A)_++o(1)}.
```

Keep one sign per triple and a full dyadic band of actual heights, still of exponent $`h`$ by (3). After [regularizing the three row degrees](../raw-relations/rows.md#2-rows-of-completions), their common exponent satisfies

```math
r\ge\epsilon+(h-A)_+.
```

Indeed the number of rows bounded above gives this lower bound at the third position and the [projection comparison](../raw-relations/rows.md#3-a-projection) gives equality of all three exponents since the excess is zero.

Choose an exponent

```math
(h-A)_+<\ell<\min(r,A).
```

This is possible by $`h\le1`$ and $`A>3/4`$. Apply [the auxiliary prime argument](../raw-relations/forced.md#1-pairing-with-an-auxiliary-prime) at rows $`x,y,c`$ with $`p\in[N^\ell,2N^\ell]`$. Its lower bound for the number of pairs needs only $`0<\ell<r`$. It gives the full pairing exponent $`2+h+r`$, requiring $`p\nmid b_1 b_2 c`$ and $`p\mid a_1 b_2-a_2 b_1`$. Hence the projection gives records

```math
a' x+J b_2 z_1-J b_1 z_2=0,\qquad
a'=J(a_1b_2-a_2b_1)/c,\qquad J=\gcd(x,y)
```

of height exponent $`h`$ with $`p\mid a'`$ and $`a'\ne0`$, in count exponent $`2+h`$.

But the two factors $`p`$ and $`a'/p`$ have size at most $`N^{\max(\ell,h-\ell)+o(1)}`$. The exponent here is strictly below $`A`$. Thus one coefficient has all prime factors below $`N^{A-\epsilon'}`$ for some fixed $`\epsilon'>0`$. This contradicts [Theorem 2 of the raw count](../raw-relations/README.md#1-statements), which allows nonprimitive records, and proves Theorem 3.
