# Minimal height at the largest multiplicity

[Main results and proof index](README.md)

We use the hypotheses and extremal choices of [Theorem 2](README.md#3-a-consequence-for-high-row-multiplicities). All arguments allow further full restrictions and subsequences. We may apply (6) and (7) of [the preparation](prepare.md#1-restrictions).

## 1. A divisor fixed by a row

Consider any extremal family with the chosen $`r>0`$ and $`h`$. A full restriction has the same occupied-row degree exponents on regularization. Indeed the old upper bounds on the numbers and sizes of the rows give both inequalities. On further full restrictions maximize $`f=[F]`$ for a positive factor $`F\mid b`$ specified by $`x,y,c`$. This maximum exists by diagonal selection. Retain a most productive value at each row, fix signs, write $`b=F B`$, and regularize again.

Take ordered pairs of distinct completions to a row $`x,y,c`$. Use [the integral projection](../raw-relations/rows.md#3-a-projection)

```math
a' x+J b_2 z_1-J b_1 z_2=0,\qquad
a'=J(a_1 b_2-a_2 b_1)/c,\quad J=(x,y). \tag{15}
```

There are $`N^{2+h+r+o(1)}`$ pairs. On any set retaining this exponent, (15) gives $`N^{2+h+o(1)}`$ distinct records of height exponent $`h`$. Indeed $`b_1`$ is recovered from its last coefficient up to subpowers and there are only $`N^{r+o(1)}`$ choices of the first record at $`x,z_1,b_1`$, after which the second is fixed by its labels. The upper bound follows from [the raw count](../raw-relations/README.md#1-statements).

We may impose $`(B_1,B_2)\le N^{o(1)}`$ and retain the pairing exponent. Otherwise for some fixed positive cutoff the violating pairs retain this exponent. At each row choose a first record with the most such partners. The second records thus obtained total $`N^{2+h+o(1)}`$ since each row has at most $`N^{r+o(1)}`$ first records. The divisor list of $`B_1`$ specifies a positive-exponent divisor of $`B_2`$ at the row, contradicting maximality. Send the cutoff slowly to zero.

The coefficient gcd of (15) now has exponent $`f`$ and is $`F`$ times a rational number of subpower height. Indeed it divides $`J F(B_1,B_2)`$, and it is divisible by $`F/(F,c)`$ by the expression for $`a'`$. The factors $`J`$ and $`(F,c)`$ are subpower by (1) and (6) of the preparation. Dividing (15) by its gcd yields at least $`N^{2+h-f-o(1)}`$ distinct primitive records, hence a critical family by (3) of [the raw count](../raw-relations/README.md#1-statements).

## 2. The multiplicity after division

We can select a full restriction giving row degree exponent at least $`r`$ at the last position. Consider the degrees in the normalized family before selecting this restriction.

Given the first record in the pair, $`x,z_1`$ and $`b_1`$ are fixed, and $`F`$ is fixed too. Thus the last coefficient in the primitive version of (15) has subpower many possible values. The possible last labels $`z_2`$ after the projection are distinct as we vary the second record given the first one. This uses uniqueness of the original equation at its triple. For fixed $`\epsilon>0`$ each first record therefore gives at most $`N^{r-\epsilon+o(1)}`$ pairs whose image is in a last-position row of degree below $`N^{r-\epsilon}`$.

So almost all pairs have images in the other rows. Send $`\epsilon`$ to zero slowly. Their images still constitute a full restriction by the same count in §1. This keeps whole rows in the normalized family, since the condition uses their degree. Keep a common dyadic range of those degrees in each position and [regularize](../raw-relations/rows.md#2-rows-of-completions). By the row comparison at excess zero, the common degree exponent is at least $`r`$.

By maximality this exponent equals $`r`$. The height exponent is $`h-f`$, so minimality of $`h`$ gives $`f=0`$. This proves the assertion excluding a specified divisor, and by permutation it applies to all positions.

As a result we also have the following projection rule. For an extremal family, any full-exponent selection of the ordered pairs using one opposite row yields another extremal family after projection, primitive normalization and full restriction. The common gcd costs only a subpower, since any positive exponent for $`(b_1,b_2)`$ retaining the pairing exponent was excluded in §1. The argument of this section then gives degree at least $`r`$ and hence equality, allowing us to regularize as claimed.

## 3. Using the large prime

By [the smooth estimate](../raw-relations/README.md#1-statements), on a full restriction all three coefficients have largest prime factors of exponent at least $`A`$. In particular $`[s_c]\le h-A<1/4`$. Use (3) with

```math
b_R=|b|,\qquad c_L=P_c,
  \qquad b_L=c_R=1.
```

The only unassigned part is $`C=s_c`$, of exponent below $`\mu-2`$. By [Theorem 1](README.md#2-the-path-theorem) it is a product of factors specified at $`L=(x,y,1,P_c)`$ and $`R=(x,z,|b|,1)`$ on a full restriction. A positive-exponent divisor of $`c`$ specified at the latter vertex is impossible by §2. Thus $`s_c`$ is specified by $`x,y,P_c`$.

At each such setting there are now at most $`N^{r+o(1)}`$ records, by the row bound when fixing $`c`$. The total number of settings is at most $`N^{2+h-[s_c]+o(1)}`$. This proves $`[s_c]\le r`$ and completes (A).
