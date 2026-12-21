# Modular lifting with one list parametrized by a box

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Consider small rational representatives for the ratios of two lists of residues modulo an integer $`M`$. When one list comes from a progression, we can apply the [bounded-rank lifting theorem](../marker-lifts/README.md#1-statement) at every exponent strictly above two. We obtain the requisite ranks by cutting the progression into short digits, interpolating in each digit and bounding the common divisors introduced by interpolation. We also give an obstruction using divisibility on just one side of the graph.

## 1. The statements

Fix $`\xi>0`$. Use at most $`N`$ distinct units $`y_i`$ modulo $`M`$ and at most $`N`$ distinct units $`z_j`$ modulo $`M`$, where $`M\ge N^{2+\xi}`$. Assume on $`N^{2-o(1)}`$ edges that

```math
y_iB_{ij}\equiv z_jC_{ij}\pmod M,\qquad
|B_{ij}|,|C_{ij}|\le N^{1+o(1)},\qquad (B_{ij}C_{ij},M)=1.
\tag{1}
```

Take the nonzero integers in each pair in lowest terms, with $`C_{ij}>0`$.

Suppose the $`z_j`$ belong to the image of an integer box of volume at most $`N^{1+o(1)}`$ and bounded dimension under

```math
z(x)=F(x)/G(x)\pmod M, \tag{2}
```

where $`F,G`$ are polynomials over $`\mathbb Z/M\mathbb Z`$ of bounded degree. Only evaluations at which $`G`$ is a unit are used. Volume is the number of integer points. All bounds on dimension and degree are fixed. This includes every generalized arithmetic progression of bounded rank and the indicated volume, even with collisions.

**Theorem 1.** There exist lists of polynomial-height rational units $`Y_i,Z_j`$ at $`M`$ on subsets of the two lists, and one unit $`h`$ modulo $`M`$, such that

```math
Y_i\equiv y_i/h,\qquad Z_j\equiv z_j/h\pmod M,\qquad
B_{ij}/C_{ij}=Z_j/Y_i
```

on $`N^{2-o(1)}`$ original edges. A rational unit has both reduced numerator and denominator prime to $`M`$. Polynomial height means that their absolute values are at most $`N^{O(1)}`$.

**Theorem 2.** Suppose $`G=1`$. Then some column $`j`$ and some integer $`n\ge N^\eta`$ satisfy

```math
\#\{i:(i,j)\text{ is an edge},\ n\mid B_{ij}\}
  \ge N^{1-o(1)}
\tag{3}
```

for a fixed $`\eta>0`$, after passing to a subsequence if necessary. In particular (1) is impossible under the uniform upper bound $`N^{1+o(1)}/n`$ for the left hand side. The same obstruction holds if that upper bound is imposed on the original numerators before reducing each fraction.

The polynomial hypothesis in Theorem 2 matters. With $`M`$ prime larger than $`N^{2+\xi}`$, the lists $`y_i=i^{-1}`$ and $`z_j=j^{-1}`$ modulo $`M`$ for $`1\le i,j\le N`$ have $`B_{ij}/C_{ij}=i/j`$ on every pair. For each $`j`$ the divisibility count in (3) is at most $`N/n`$.

## 2. The argument

* [Interpolation on a dense subset](digits.md) produces bounded-degree rational functions of the column digits on $`N^{2-o(1)}`$ edges. Their coefficients can depend on the row.
* [Integral evaluations](divisors.md) show that on a further such family the primitive numerator and denominator matrices have bounded-rank rational completions. This proves Theorem 1 by the cited lifting theorem.
* [A polynomial inverse](inverse.md) proves Theorem 2. If (3) fails, the lift forces a constant numerator on a dense part of one row. The reciprocal denominators would then agree with a polynomial on that part modulo $`M`$. We rule this out including for prime powers.

## 3. Finite checks

Run on Python 3.9 or later with assertions enabled.

```sh
python3 -IB check_digits.py
```

[The checks](check_digits.py) test 1,917 digit determinants, including 648 for which the next power of the modulus does not divide. They compare 924 monomial minors before and after translation. Among 202,050 normalized polynomial candidates at prime powers they check 382 inverse pairs, with 253 nontrivial equalities in the divisibility bound. These are illustrations of steps in the proofs.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
