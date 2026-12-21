# Covering inequalities for strips on products of groups

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

In a square grid over a finite abelian group, choose several directions and an arbitrary set of intercepts in each direction. How large a fraction of the grid must remain uncovered? We give a bound in terms of the densities in the individual directions. It approaches the bound for a connected group as the least prime divisor tends to infinity. The error is independent of the exponents in the group order, and is sharp for infinitely many prime powers for each number of directions.

The proof works with fractional weights before passing to products. It uses a rank comparison on a formal group and a descent for binary polynomials in positive characteristic. The result extends [the prime-plane estimate](../line-blocking/finite.md).

## 1. Results

Let $`G`$ be a compact abelian group, with all probabilities and means taken under Haar probability. Write $`\mathcal P(G)`$ for the primes $`p`$ such that $`G`$ has a continuous character of order $`p`$. For a finite group these are the prime divisors of the order. Let

```math
L_i(x,y)=m_i x+n_i y,\qquad 1\le i\le k,
```

be integral forms, nonzero and pairwise nonproportional over $`\mathbb Q`$ and modulo each $`p\in\mathcal P(G)`$.

For $`w_i\in[0,1]`$ put

```math
s=\sum_i w_i,\qquad w_*=\max_i w_i,\qquad b_*=\max(s/2,w_*),
  \qquad \Phi(w)=(1-b_*)_+(1-s+b_*)_+.
```

Here $`k\ge1`$ and $`t_+=\max(t,0)`$. In particular $`\Phi(w)=(1-s/2)_+^2`$ when no one mean exceeds half the sum.

**Theorem.** Let $`x,y`$ be independent uniform elements of $`G`$. For measurable functions $`f_i:G\to[0,1]`$ of means $`w_i`$, we have

```math
\mathbb E\,\Phi\left((f_i(L_i(x,y)))_{i=1}^k\right)
\ \ge\ \Phi(w)-\frac{(k-2)_+^2}{4}
\sum_{p\in\mathcal P(G)}\frac1{p^2}. \tag{1}
```

When $`w_*\ge s/2`$ one may omit the error entirely.

In particular, for measurable sets $`A_i\subset G`$ of measures $`w_i`$, the same lower bound holds for

```math
\Pr\big(L_i(x,y)\notin A_i\text{ for all }i\big).
```

Indeed $`\Phi`$ of a vector of indicator values is one exactly when all those indicators vanish, and zero otherwise. On a connected compact abelian group $`\mathcal P(G)`$ is empty. A full cover up to a null set then requires at least one full-measure strip or total density at least two.

## 2. Sharp examples

Let $`G`$ be a nontrivial finite abelian $`p`$-group and $`k\ge3`$. If all $`w_i<1`$ and the strips cover, then

```math
s\ \ge\ 2-\frac{k-2}{p}. \tag{2}
```

Indeed the dominant case $`w_*\ge s/2`$ would give a positive lower bound by (1) without the error. In the other case use (1) with just one prime.

For each prime $`p`$ with $`k-2\mid p-1`$, choose the multiplicative subgroup $`T\subset\mathbb F_p^\times`$ of size $`k-2`$. Such primes exist, for instance by Dirichlet's theorem. Use a surjective homomorphism $`G\to\mathbb F_p`$ and take the pullbacks of

```math
x\notin T,\qquad y\notin T,\qquad
y-tx=0\quad(t\in T).
```

All strips are proper and the directions satisfy the hypotheses. If $`x,y\in T`$, then $`y/x\in T`$, so the strips cover the square. Their density sum is $`2(1-|T|/p)+|T|/p`$, giving equality in (2). Their largest density is at most half their sum, so they also give equality in (1). In particular the example works for cyclic groups of every order $`p^a`$ with $`a\ge1`$.

## 3. Proof and checks

1. [The comparison of ranks](elliptic.md) treats a cyclic group of prime-power order via an elliptic curve. [The formal group argument](formal.md) gives a construction for every finite abelian $`p`$-group, including the cyclic case, without using elliptic curves. In both cases the points of the group reduce to zero together. A comparison between ranks before and after reduction bounds the weighted average from below.
2. [The rank estimate](rank.md) starts from a low-degree polynomial relation and forms a Wronskian. When it vanishes we descend one power of $`p`$, retaining the information about unequal multiplicities.
3. [The weighted inequality](products.md) combines the two results for one prime and passes to products. In particular the error stays summable over all primes. Approximation on finite-dimensional images gives the compact case.
4. [An application to grid hits](grid.md) estimates the effect of omitting congruence information at every prime larger than a fixed cutoff. It retains all levels at the smaller primes.

Run the finite diagnostics from this directory with Python 3.10 or later.

```sh
python3 -IB check_formal.py
python3 -IB check_local.py
python3 -IB check_products.py
```

[The formal series tests](check_formal.py) compute six examples by Lagrange inversion, verifying integrality and the generic and special leading terms of multiplication by $`p`$. [The local tests](check_local.py) verify 1,615 products with nonlinear terms and 1,152 grid comparisons including repeated reductions of forms. [The product tests](check_products.py) verify 6,565 homogeneous ranks, 320 weighted examples over finite abelian groups including 120 noncyclic rank comparisons, and 74 sharp examples. The checks illustrate the proofs at small orders.
