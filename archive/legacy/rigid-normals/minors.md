# Determinants and a bounded witness

[Results](README.md) · [Propagation](propagation.md)

## 1. The equations on the starting variables

Use the family $`\mathcal E`$ from [the growth argument](propagation.md#3-a-large-family-using-the-expressions). Substituting the expressions into its equations gives rows on $`r=O(1)`$ starting variables. Choose a basis of their row space from among these rows. Take a rational basis of the null space, of polynomial height by Cramer's rule. For each expressed variable $`Y_v`$ let $`V_v`$ be the vector of its values on this basis, computed from its expression. We have

```math
V_v=A_v/d_v,\qquad A_v\in\mathbb Z^s,\quad d_v>0,\quad
\max(\|A_v\|_\infty,d_v)\le N^{O(1)}
```

with $`s\le r`$, by the bounds on the expressions. There is one common linear functional taking every $`V_v`$ to its speed $`v`$, since the speeds solve every equation. In particular each $`V_v`$ is nonzero.

The list of rows used for all the expressions together and for the chosen row basis contains $`O(N)`$ records. Ignore these records as targets. They have total weight $`O(N)`$ by (2), and we may still use their equations.

At a remaining target the three $`V_v`$ have rank at most two by the target equation. If they have rank one, then they are proportional to their speeds by the common functional. Use the records for the three expressions at the target, the records for the row basis and those for the expressions at the basis records. This bounded set implies (3). Indeed any solution of these equations gives a starting vector annihilated by the row basis, and the three expressions evaluate on it in the required proportions. The bounded size is eventually permitted along the sequence, and none of these records is the target. This contradicts our choice of targets.

Thus on the remaining family, still of weight $`N^{2-o(1)}`$, the three vectors at each record have rank two. Every two are independent since the three coefficients are nonzero.

## 2. Divisors at a pair

Fix a pair $`y,z`$ and take a nonzero two by two minor $`M_{yz}`$ of $`A_y,A_z`$. It depends only on the pair. The vector relation

```math
a V_x+b V_y+c V_z=0
```

implies

```math
a\mid d_x d_z M_{yz} b,\qquad a\mid d_x d_y M_{yz} c.
```

These follow by taking determinants against $`A_z`$ and $`A_y`$, respectively, on the two chosen coordinates and clearing denominators. As $`\gcd(a,b,c)=1`$ this gives

```math
f_x\mid d_x D_{yz},\qquad D_{yz}=d_y d_z |M_{yz}|.
\tag{5}
```

Here $`D_{yz}`$ is polynomially bounded. Identical statements hold for the other roles.

Fix $`0<\lambda<\sigma/3`$. Erase records with $`\gcd(f_x,D_{yz})\ge N^\lambda`$. At the fixed pair the erased weight is at most $`N^{-\lambda+o(1)}`$ by (2) and the divisor bound for $`D_{yz}`$. Do this in every position. We still retain weight $`N^{2-o(1)}`$. For every retained record, (5) now gives

```math
f_v\in\{m q: 1\le m<N^\lambda,\ q\mid d_v\}
  \qquad(v=x,y,z).
```

These lists depend only on the individual vertex and have size $`\le N^{\lambda+o(1)}`$.

## 3. Returning to the first pair of complementary labels

Fix $`y,z`$ once more. We have $`u_y\mid z/(y,z)`$ and $`u_z\mid y/(y,z)`$ since the three $`u_i`$ are pairwise coprime. Both integers on the right are at most $`N^B`$ by (1). Thus there are at most $`N^{2\lambda+o(1)}`$ possible signed pairs $`b,c`$ by the two lists. Each gives one slope. By (4) this leaves weight at most

```math
N^{2\lambda-\sigma+o(1)}
```

at the fixed pair. Summing over $`O(N^2)`$ pairs contradicts the retained weight. This proves the single-certificate conclusion with some $`R,\epsilon>0`$.

## 4. Many disjoint certificates

Take $`\delta=\epsilon/6`$. Call a positive-weight target exceptional if it has fewer than $`N^\delta`$ mutually disjoint certificates of size at most $`R`$ each. Here require disjoint records and disjoint auxiliary vertices outside the three target vertices. For each exceptional target take a maximal such collection. Its union uses at most $`R N^\delta`$ records and $`3R N^\delta`$ auxiliary vertices.

Retain vertices and records by independent coins of probability $`p=(10R N^\delta)^{-1}`$, keeping an equation only when it and all three of its vertices survive. For each exceptional target, the probability that it survives while all its chosen records and all their auxiliary vertices fail their coins is at least $`p^4/2`$ by a union bound conditional on its four successes. Then no certificate of size at most $`R`$ survives for it, by maximality.

Every realization of the surviving family satisfies (1) and (2). Taking expectations in the single-certificate bound shows that the original exceptional weight is at most $`2p^{-4}N^{2-\epsilon}\le N^{2-\delta}`$ for all sufficiently large $`N`$. This proves Theorem 1 with disjoint auxiliary vertices as well.
