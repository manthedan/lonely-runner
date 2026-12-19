# Extending the raw count

[Main results and proof index](README.md)

Use [the hypotheses and notation](README.md#1-statements). The range $`\mu>2`$ of (3) is [Theorem 1 of the raw count](../raw-relations/README.md#1-statements). We explain the changes for $`1<\mu\le2`$.

## 1. Spacing and the extremal family

Suppose (3) fails. As in [the maximal excess argument](../raw-relations/rows.md#1-maximal-excess), consider families on subsequences with

```math
[H]=h\in[0,1],\qquad
\#\text{records}=N^{2+h+e+o(1)}.
```

Maximize $`e`$, then minimize $`h`$ at the maximum. This gives $`e>2-\mu`$ by dyadic restriction. We may assume the records primitive by passing to a dyadic range of their coefficient gcd and dividing by it. Indeed each removed integer costs just its own height exponent in the count. These steps, including existence of the extrema by a diagonal choice, precede any use of uniqueness at a label triple. Also $`h>0`$ since subpower coefficients give at most $`N^{2+o(1)}`$ choices by fixing two labels.

Two primitive coefficient vectors on one triple, different up to sign, have cross product a nonzero integral multiple of the primitive label vector. In particular the absolute determinant of their last two coordinates is at least $`x/\gcd(x,y,z)=N^{\mu-o(1)}`$. So the unoriented angles of those two-coordinate vectors have separation at least $`N^{\mu-2h-o(1)}`$, since their lengths are $`O(H)`$. One such direction determines the primitive vector up to sign by (2). Counting the angles gives

```math
2+h+e\le 3+(2h-\mu)_+.
```

If $`2h\ge\mu`$, this gives $`e\le1+h-\mu\le2-\mu`$, impossible. Hence $`2h<\mu`$, the primitive vector is unique up to sign, and

```math
h\le1-e<\mu-1. \tag{6}
```

## 2. Use of the projection proof

We detail the remaining inequalities to check the height assumptions of that proof.

* The [row degrees and projection](../raw-relations/rows.md#2-rows-of-completions) use uniqueness on the original triples, the subpower gcds and $`h<\mu`$ to exclude a zero determinant. All hold here by §1. Consequently all three coefficients have exponent $`h`$, the three completion multiplicities have a common exponent $`r\ge e`$, and every full-exponent subfamily of the row pairs gives projected records with the same $`h,e`$.
* Use the [divisor lemma](../raw-relations/divisor.md) at this extremum. In its notation $`D=[\gcd(b,c)]`$, $`u=h-D>0`$. The congruence modulo $`Q=x/\gcd(b,c)`$ and its recovery of a label up to $`N^{D+o(1)}`$ choices use just (1).

For a chosen exponent $`t<u`$ in that lemma, the smaller records controlling key collisions have height exponent $`D+t<h`$. Thus the repeated-label and zero-quotient exclusions there use $`D+t<\mu`$, and the strict bound on the key second moment uses precisely this minimality of $`h`$ at excess $`e`$. After the specified factors are removed, unique records on the original triples suffice for the reversal. The new slopes that must be ruled out have exponent $`\beta\le\mu-1`$. For $`D+\beta\le1`$ the resulting records are within the range of the maximum defining $`e`$, with nonzero quotient since $`D+\beta\le1<\mu`$. For $`D+\beta>1`$ the same spacing estimate gives exponent at most

```math
3+(2\beta-\mu+D)_+\le2+D+\beta.
```

Thus all the inequalities proving the divisor lemma hold, through (9) there. For any divisor of $`|b|/\gcd(b,c)`$ of positive exponent the resulting lower bound for its exponent is

```math
>\mu-1-u\ge\mu-1-h>0.
```

Finally [force an auxiliary prime](../raw-relations/forced.md) of exponent in $`(0,\min(r,\mu-1-h))`$. The projected records are extremal and hence lose only a subpower in primitive normalization by minimality. The prime occurs in one coefficient alone. This contradicts the preceding divisor bound with a suitable orientation and proves (3).

## 3. Examples at the upper scale

The [interval construction](../raw-relations/consequences.md#1-the-scale-of-the-count) gives $`N^{3-o(1)}`$ records at $`L=N`$ for all $`\mu\ge2`$, with the same proof also at the endpoint. For $`1<\mu<2`$ take $`N`$ primes from $`[N^\mu,2N^\mu]`$, possible by the prime number theorem. At any distinct triple $`x,y,z`$ use

```math
i y+j z\bmod x,\qquad
1\le i,j\le\lfloor N/8\rfloor.
```

Cauchy–Schwarz gives $`\gg N^4/x`$ collisions, still true after dropping the repeats since $`\mu<2`$. Each difference pair occurs at most $`N^2`$ times. Thus $`\gg N^2/x`$ different pairs $`b,c`$ satisfy $`b y+c z\equiv0\bmod x`$ with $`|b|,|c|\le N/8`$. Neither coefficient nor the quotient can be zero by the size and coprimality of each label pair. Also $`|(b y+c z)/x|\le N/2`$. This gives $`\gg N^{5-\mu}`$ records, as claimed.
