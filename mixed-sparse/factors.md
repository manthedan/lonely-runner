# Removing factors common to a column

[Main results and proof index](README.md)

Use [the fixed graph](parameters.md#2-a-graph-in-both-orientations) in either orientation and exponents to base $`X`$. We need a replacement for [the comparison with a growing list](../sparse-height/comparison.md#2-a-comparison-with-a-growing-list). The new feature is that many denominators at a column can contain a large common factor, even when only a vanishing fraction of the original edges contain it. We divide it out and use the smaller height to reduce the cost of the record.

## 1. The comparison

Consider a subgraph with at most $`X^{1-u+o(1)}`$ rows, $`X^{1-v+o(1)}`$ columns and uniform column degrees $`X^{1-u-z+o(1)}`$, with $`u,v,z\ge0`$ and $`u+v+z<.01`$. We may pass to a further subgraph with these same exponents. A full collection of incidences on $`n`$ labels has $`X^{1-v+n(1-u-z)-o(1)}`$ choices of an ordered tuple of distinct rows and one common column. Suppose the following holds on such a collection.

* The slopes are units at a common auxiliary product $`P`$ of exponent $`U`$, coprime to $`M`$ in the participating blocks.
* Given $`n-1`$ of the rows, a record determined by these rows and the column has at most $`X^{S+o(1)}`$ possibilities. Given also the missing row, its slope divided by the slope of one reference row is determined modulo $`P`$ up to a list of at most $`X^{\eta+o(1)}`$ possibilities, $`0\le\eta<.01`$.

For every fixed sufficiently small $`\epsilon>0`$ we will select the further subgraph and a number $`0\le G<.35`$ before any local tests, so that every such recovery on it gives

```math
U>4\alpha-1+u+2z+\eta+T-\mu-2G
  \quad\Longrightarrow\quad
1\le v+nz+S+\eta+G+2\epsilon. \tag{1}
```

## 2. Factoring the entries

In each column $`j`$ fix positive integers $`A_j,B_j`$ dividing all remaining numerators and denominators respectively, initially one. Write

```math
a_{ij}=A_j a'_{ij},\qquad b_{ij}=B_j b'_{ij}.
```

Keep the exponents of each factor uniform by dyadic selection and subsequences. Put $`G=[A_j B_j]`$. We arrange that for each column and every integer $`D'`$ with $`1\le |D'|\le X^3`$, the number of remaining neighbors with

```math
(D',a'_{ij}b'_{ij})>X^\epsilon \tag{2}
```

is at most $`X^{1-u-z-\epsilon'}`$ with some fixed $`\epsilon'>0`$.

If for some fixed $`\epsilon'>0`$ the bound holds in at least half of the columns on a subsequence, take these columns and stop. Otherwise let $`\epsilon'`$ decrease to zero diagonally, passing to a subsequence with $`X^{1-v-o(1)}`$ columns each admitting $`X^{1-u-z-o(1)}`$ violations for one $`D'`$ per column. In each selected column all but a subpower loss of the offending count share some particular pair of divisor conditions on the residual numerator and denominator, whose product exceeds $`X^\epsilon`$, by the ordinary divisor estimate applied to $`D'`$. Retain such a subfamily, including these new factors in $`A_j,B_j`$. This increases $`G`$ by at least $`\epsilon`$. Iterate. Since the original numerator and denominator are polynomially bounded with fixed exponents this terminates. In fact (4) of [the fixed graph](parameters.md#2-a-graph-in-both-orientations) gives

```math
[A_j]\le u+z+T,\qquad [B_j]\le .311+u+z
```

by counting the at most $`X^{1-[B_j]+o(1)}`$ possible denominators in the second estimate. Hence $`G<.35`$.

Every projective class is unchanged by using the residual slopes $`a'_{ij}/b'_{ij}`$. For estimates they still satisfy the modular and real constraints with the column key $`T_j`$ multiplied by $`B_j/A_j`$, interpreted modulo $`M`$ via units. Once $`A_j,B_j`$ are known we may always use the original key bound. For a specified residual slope and column, the row has at most $`X^{o(1)}`$ possibilities. For a specified residual slope and row the column has at most $`X^{G+o(1)}`$ possibilities, by first guessing $`A_j,B_j`$. The block is known once either endpoint is given.

## 3. Grouping by records

Given a full collection, group columns by the $`n-1`$ known rows and the record, as in [the sparse comparison](../sparse-height/comparison.md#2-a-comparison-with-a-growing-list). For some group the number $`B`$ of columns and the number $`D`$ of extensions by the missing row satisfy

```math
D\ge X^{2-v-u-nz-S-o(1)},\qquad
D\ge B X^{1-u-z-o(1)}.
```

These follow by discarding groups below a sufficiently small fraction of either average. The group count is at most $`X^{(n-1)(1-u)+S+o(1)}`$ and the sum of all column counts is at most $`X^{1-v+(n-1)(1-u-z)+o(1)}`$.

All columns in this group lie in one block. Write $`R_j`$ for the residual slope of the reference row there. Drop extensions satisfying (2) with $`D'`$ the product of the reduced numerator and denominator of $`R_j`$, at negligible cost by the second lower bound on $`D`$. Cauchy over the missing row and its normalized residue gives at least

```math
D^2 X^{-1+u-\eta-o(1)} \tag{3}
```

choices of a row $`i`$ and two columns $`j,j'`$ at which the missing slope has the same normalized residue. Thus the ratio of their residual slopes at $`i`$ equals $`R_j/R_{j'}`$ modulo $`P`$.

## 4. Spacing

Write $`p',q'`$ for the exponents of the residual numerator and denominator, so $`p'+q'=2A_0-G`$. At a fixed pair $`j,j'`$ use [the short quotient calculation](../central-unbounded/matrix.md#4-short-quotients) with threshold exponent $`1/2`$. We give details to account for the two different scales and the list.

At row $`i`$ let $`w_1,w_2`$ be the dyadic exponents of the gcd of the two residual numerators and the gcd of the two residual denominators respectively. Put $`w=w_1+w_2`$. The reduced quotient has numerator and denominator exponents $`p'+q'-w`$. It has a prescribed residue modulo $`MP`$ and lies in an interval of length $`X^{o(1)}/L`$, using the modified column keys or the height bounds at $`L=1`$. Spacing gives at most

```math
X^{o(1)}(1+X^{2(p'+q'-w)-m_0-U})
```

possibilities. Each quotient determines the four factors after gcd cancellation up to subpower choices. Guessing the two canceled gcds then bounds the number of rows by $`X^{w+o(1)}`$ per quotient.

The second term thus costs a power less than $`X^{1-u-2z-\eta}`$, by the hypothesis in (1) and

```math
4A_0-m_0\le4\alpha-\mu.
```

For the first term the original first numerator must be divisible by its surviving factor of exponent $`p'-w_1`$, and the original first denominator has at most $`X^{w_2+o(1)}`$ choices. Hence the two bounds in (4) of the fixed graph give at most

```math
X^{o(1)}\min(X^{1+T-p'+w_1},X^{.311+w_2})
```

rows per quotient. If this does not save a fixed power, we have in the limit

```math
p'-w_1\le T+u+2z+\eta<.031,\qquad
w_2\ge 1-u-2z-\eta-.311>.65.
```

This forces $`p'+q'-w<.5`$. Thus the count of nonshort quotients, summed over all pairs of columns, is negligible against (3) by the second lower bound on $`D`$.

## 5. Comparison with the reference

Every short quotient counted in (3) equals $`R_j/R_{j'}`$ exactly over the rationals. The cross difference is divisible by $`M`$ and has magnitude at most

```math
X^{p'+q'+.5+o(1)}/L
```

by the two key comparisons, or by size if $`L=1`$. Hence it vanishes since $`m_0>2.70`$.

For fixed $`i,j`$ we now know $`(a'_{ij'}/b'_{ij'})/R_{j'}`$. By the exclusion of (2), all but a factor at most $`X^\epsilon`$ of each of the numerator and denominator of $`R_{j'}`$ survives in this rational, up to interchanging them. Thus the ordinary divisor estimate gives at most $`X^{2\epsilon+o(1)}`$ choices of $`R_{j'}`$. The key bound at the fixed reference row gives at most $`X^{G+2\epsilon+o(1)}`$ choices of $`j'`$. Comparing with (3) yields

```math
D^2 X^{-1+u-\eta-o(1)}
  \le D X^{G+2\epsilon+o(1)}.
```

The first lower bound on $`D`$ proves (1).
