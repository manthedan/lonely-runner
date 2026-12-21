# A fourth test using only units

[Main results and proof index](README.md)

**Proposition.** With the notation of [the main note](README.md), if fewer than $`10/21`$ of the units are missing from $`E`$, then $`w_{2/11}`$ is feasible. The test permits an arbitrary missing set on $`7G`$.

## 1. Four directions

We use the following three four-element subsets of the nonzero residues modulo seven.

```math
A=\{1,2,3,4\},\qquad B=\{2,3,4,5\},\qquad C=\{1,2,3,5\}.
```

Every four-element subset is a scalar multiple of one of these three. Indeed the complementary pair among the six units has ratio, up to inversion, in exactly one of the classes of $`2`$, $`-1`$, $`3`$. The complements of $`A,B,C`$ respectively have ratios in these three classes in some order.

We show that for some $`L\in\{A,B,C\}`$, some unit $`h`$ modulo $`7n`$ and some $`a\in\mathbb Z/n`$,

```math
7a+\ell h\in E\qquad(\ell\in L).
```

For $`n=1`$ at most two of the units are missing so this follows directly. For $`n\ge7`$ write $`h_j`$ as in the main note. We have

```math
\sum_{j=1}^6 h_j<20n/7.
```

Choose the four classes of least $`h_j`$ for now. Their sum is less than $`40n/21`$. Write $`d_j=\lfloor 7h_j/n\rfloor`$ for each unit class. The total of the six $`d_j`$ is at most 19.

* If the four chosen digits sum to at most 11, retain this choice.
* Otherwise the four digits must all be three. Indeed their maximum is at most three since two omitted digits are at least that large and a maximum of at least four would require a total at least 20. The other two digits must be three and either three or four. If all are three, replace the four classes by a scalar multiple of $`C`$ with sum of the $`h_j`$ less than $`40n/21`$, possible by averaging over nonzero scalars. If one is four, choose a multiple of $`C`$ avoiding that position. The two omitted classes then have sum at least $`n`$, so the four selected classes have sum less than $`13n/7<40n/21`$.

Write the resulting set as $`\beta L`$ with $`1\le\beta\le6`$. Take $`h=\beta+7b`$. A failure for all $`a,b`$ implies by [the cyclotomic argument](README.md#2-covering-with-seven-directions) that

```math
\prod_{\ell\in L}(X+\ell Y)^{h_{\beta\ell}}\in(X^n,Y^n)
  \quad\text{over }\mathbb F_7,
```

since the forbidden $`a+\ell b`$ are the missing points in class $`\beta\ell`$ after subtracting $`\beta\ell`$ and dividing by seven. Class indices are read modulo seven.

Here is the precise descent. At a power $`q\ge7`$ of seven, let the four exponents have sum $`s\le2q-3`$. If membership holds at $`q`$, then it holds at $`q/7`$ with each exponent divided by seven and rounded down. To see this, while any exponent is prime to seven choose a different slope to send to zero by a shear of $`X`$. This preserves the ideal by Frobenius. In the derivative argument of the main note there are now just three remaining slopes. The derivative polynomial has degree at most $`s-q+2<q`$. As there, this allows removal of one copy of the prime-to-seven factor. Undo the shear after each removal. Once every exponent is divisible by seven, apply Frobenius in reverse.

At each stage $`q\ge49`$ the exponents $`\lfloor qh_{\beta\ell}/n\rfloor`$ have sum less than $`40q/21\le2q-3`$, so the descent reaches seven. At seven a sum at most 11 would allow descent to one with all exponents zero, impossible. Here none of the four digits is seven since that would force all three largest digits to be seven. In the remaining case $`L=C`$ and all four digits are three. The coefficient of $`X^6Y^6`$ in the product is $`3\bmod7`$, again impossible. This proves the assertion about the four sums.

## 2. Weights and checks

Use [the same transfer as for six sums](README.md#4-local-certificates), with $`q=7a+eh`$ and the following parameters. Only the indicated offsets are used to force projections in an ordinary bin.

| Set | $`e`$ | Offsets | $`v_0`$ | $`v_*`$ | Certificate |
| --- | --- | --- | --- | --- | --- |
| $`A`$ | 2 | $`-1,0,1,2`$ | 65 | 47 | [A](foura.gz) |
| $`B`$ | 3 | $`-1,0,1,2`$ | 4 | 3 | [B](fourb.gz) |
| $`C`$ | 3 | $`-2,-1,0,2`$ | 728686509681 | 500000000000 | [C](fourc.gz) |

The [integer check](check_four.py) verifies the three orbit types, the indicated coefficient, every transfer inequality, and $`v_0/(v_0+6v_*)\ge2/11`$ in each case. Mixing with $`w_{1/7}`$ proves the proposition.

```sh
python3 -IB check_four.py
```
