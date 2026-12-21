# From small three-term equations to integer coordinates

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

When the opposite coefficient in a three-term relation divides a well-distributed integer at each pair, equations of slowly growing height can carry very little weight. We prove this by representing many of the original integers in one rational coordinate system. The main constraint is that each coefficient can be estimated using its own speed alone.

## 1. Weighted triples

Let $`T\to\infty`$ and $`N\ge\exp(T^{1000})`$. In each of three positions use at most $`N`$ distinct positive integers. Give ordered triples nonnegative weights $`w`$, one primitive relation per positive-weight triple,

```math
a x+b y+c z=0,\qquad abc\ne0,\qquad
e^{\sqrt T}\le h=\max(|a|,|b|,|c|)\le e^T,\qquad w\le1/h.
```

Assume each pair in such a triple has reduced height $`\max(x,y)/\gcd(x,y)>N^{1+1/100}`$, and similarly in the other positions. Any fixed positive margin works for sufficiently large $`T`$.

At each fixed ordered pair require an opposite weight bound. For example at $`x,y`$ take any $`R=R_{xy}\ge\exp(T^4)`$ and nonnegative weights $`w_d(x,y,z)`$ with

```math
w(x,y,z)=\sum_{1\le d\le R} w_d(x,y,z),\qquad
w_d=0\ \text{unless } |c|\mid d,\qquad
\sum_z w_d(x,y,z)\le1/R. \tag{1}
```

There can be different decompositions at the three pairs. In particular

```math
\sum_{z:m\mid c}w(x,y,z)\le1/m\qquad(m\ge1). \tag{2}
```

**Claim.** The total weight is at most $`N^2/(\log T)^2`$ for sufficiently large $`T`$.

The bound sums over consecutive shells $`T_j=2^{2^j}`$, since $`\sqrt{T_{j+1}}=T_j`$. Thus for a common set of assumptions (1), lower cutoff tending to infinity and upper cutoff $`\log h\le(\log N)^{1/1000}`$, the total weight is $`o(N^2)`$ provided $`R\ge\exp((\log h)^8)`$ on each participating triple. If the upper limit $`T_*=(\log N)^{1/1000}`$ falls inside a shell, take a final, possibly overlapping shell with parameter $`T_*`$. Then $`N\ge\exp(T_*^{1000})`$ and $`R\ge\exp(T_*^4)`$ on every pair used in this shell. A fixed common cap factor costs just that factor.

## 2. Proof

* [Window estimate](window.md). The chance that a typical displacement has a divisor with logarithm in a specified short interval has a power saving.
* [Lifting a positive part](lifting.md). A single fixed equation gives an initial set in a progression of several dimensions. An argument with slopes enlarges it using polynomially many new coordinates in $`T`$. All three roles admit a common rational representation on a large part of the weight.
* [Denominators](denominators.md). Most of each coefficient must divide its own coordinate denominator. Rare large primes of that denominator must in turn occur in the coefficient. This determines its logarithm up to a small error from one speed alone, so (1) and the window estimate give a contradiction.

## 3. Scope

For central hits the displacement $`d=|x n_y-y n_x|/\gcd(x,y)`$ is divisible by $`|c|/u_z`$, where $`u_z=\gcd(x,y)/\gcd(x,y,z)`$. Thus (1) is available after scaling for triples of retained hits at distinct centers when all three pair gcds agree. For a mixed score with one discarded hit the other pair may also have a higher completion load. For applications with unequal pair gcds see [three retained hits](../rescaled-triples/README.md) and [one discarded hit](../mixed-triples/README.md). They use additional information about the numerators.

## 4. Finite checks

The [script](check_windows.py) checks the Bonferroni bounds with integer rounding and the complete and partial residue block estimates for determinants. Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_windows.py
```
