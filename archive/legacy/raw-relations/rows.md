# The three multiplicities

[Main results and proof index](README.md)

Use the hypotheses (1), records (2) and dyadic ranges inside the chosen list. We may always pass to subsequences. We take limiting exponents of sizes and counts after further restrictions with the same count exponent. A failure by a fixed positive exponent gap can be tested after such restrictions, since there are only subpower many dyadic bands. We use the subpower divisor bound on nonzero integers of polynomial size.

## 1. Maximal excess

For any family of records of height $`[H]=h\in[0,1]`$ write its count as

```math
N^{2+h+e+o(1)}.
```

Call $`e`$ its excess. At each triple the primitive equation of height at most $`N^{1+o(1)}`$ is unique up to sign. Indeed the cross product of two independent coefficient vectors would be a nonzero integral multiple of the primitive label vector, of size at least $`N^{\mu-o(1)}`$ by (1).

If (3) fails, some family has $`e>0`$. Indeed pass to a subsequence on which the failure has fixed positive margin in exponent, then take a dyadic band of the actual height. We maximize $`e`$ among all families, including further subsequences with the same lists, then minimize $`h`$ subject to this maximal excess.

The extrema exist by a diagonal choice. The heights and count exponents are bounded. For a sequence of families approaching the supremum, take a sufficiently late term from each to make exponent losses and errors tend to zero, and take a subsequence for the limiting height. Repeat for the infimum at the achieved excess. These extrema apply also to new families built using the same labels on subsequences. In particular every family at a fixed strictly smaller limiting exponent than $`h`$ has strictly smaller excess.

The extremal height $`h`$ is positive. For height exponent zero there are only subpower many coefficient choices and two labels determine the third. An extremal family can be taken primitive. Indeed use a dyadic range with limiting exponent $`g`$ of the gcd of $`a,b,c`$. Dividing by the gcd costs at most $`N^{g+o(1)}`$ in count, leaving at least the same excess at height $`h-g`$, so $`g=0`$. Fix signs and take one relation per triple.

## 2. Rows of completions

Write $`h_a=[a]`$, and similarly $`h_b,h_c`$. A row in position $`c`$ fixes $`x,y,c`$ and varies $`z`$. Use the analogous rows for the other two positions. We may take a further family of the same count exponent where every nonempty row in a given position has the same limiting size exponent $`r_i`$ for that position $`i=a,b,c`$, with

```math
r_i\ge h+e-h_i. \tag{5}
```

In fact, consider the original row degrees in all three positions and sort the records by their three dyadic bands, retaining a family of the full count exponent. For each position every retained record lies in a row with original degree $`N^{r_i+o(1)}`$. There are at most $`N^{2+h+e-r_i+o(1)}`$ such rows, and at most $`N^{2+h_i+o(1)}`$ rows in the given position, giving (5).

For each fixed $`\tau>0`$, successively remove nonempty rows of current degree below $`N^{r_i-\tau}`$. Counting each removed row just once costs at most $`N^{2+h+e-\tau+o(1)}`$ records. Take $`\tau\to0`$ sufficiently slowly. This proves the assertion.

## 3. A projection

The argument here works when $`e`$ is the maximal excess and the records under consideration are primitive, even if $`e=0`$ and even without minimality of $`h`$. Suppose $`r_c>0`$. Take ordered pairs of distinct completions at each row $`x,y,c`$,

```math
a_j x+b_j y+c z_j=0,\qquad j=1,2.
```

There are $`N^{2+h+e+r_c+o(1)}`$ pairs. Eliminating $`y`$ gives

```math
A' x+J b_2 z_1-J b_1 z_2=0,\qquad
A'=\frac{J(a_1 b_2-a_2 b_1)}{c},\qquad J=(x,y). \tag{6}
```

Here $`A'`$ is integral because both $`x`$ and $`y`$ times the numerator determinant are divisible by $`c`$. All three labels are distinct. Also $`A'\ne0`$ since $`z_1,z_2`$ are in ratio of height at least $`N^{\mu-o(1)}`$ by (1), and $`b_1,b_2`$ have exponent at most one. In fact

```math
[J b_i]=h_b,\qquad
|A'|\le N^{h_b+o(1)}
```

by the equation and the common label exponents.

Given the record (6), there are subpower choices for $`J`$ by (1), so $`b_1`$ is known up to subpower choices. At fixed $`x,z_1,b_1`$ there are at most $`N^{r_b+o(1)}`$ possible first records. The second is then fixed by its label triple. Thus (6) has multiplicity at most $`N^{r_b+o(1)}`$.

Comparing with the maximal excess bound gives

```math
2+h+e+r_c-r_b\le2+h_b+e,\qquad
r_b\ge r_c+h-h_b.
```

This applies with any two different positions in place of $`b,c`$. In particular if one multiplicity exponent is positive, they are all positive. Interchanging the two positions then proves

```math
h_a=h_b=h_c=h,\qquad r_a=r_b=r_c=:r. \tag{7}
```

For each such pairing, any subfamily of pairs of the full count exponent leads to records (6) of the original height exponent and excess, even before making them primitive.

In the proof of Theorem 1 we have $`e>0`$, so every multiplicity exponent is positive by (5) and all these conclusions hold.
