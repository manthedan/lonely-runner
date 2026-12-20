# Identifying a map from the component

[Results](README.md) · [A local test](local.md) · [Applications](proof.md)

## 1. A line modulo a random prime

Use the distribution of $`q`$ in [the two-prime experiment](local.md#3-sampling-two-primes) **without** the divisibility weight. Here we work with the ordinary component law $`\lambda`$ and independent $`q`$. For one coset suppress the coset index and put

```math
\Gamma=\{v\in U:v_\ell\in K_\ell
\text{ at all finite }\ell\},
  \qquad \Gamma^+=\Gamma(D_q\omega).
```

Use [the lattice and dual norms](../prime-turns/transport.md#1-intrinsic-lattices).

Except with vanishing probability we have

```math
q\Gamma\subset\Gamma^+\subset\Gamma,\qquad
[\Gamma^+:q\Gamma]=q,\qquad K_\infty^+=qK_\infty. \tag{8}
```

Indeed apply [the forward change](../prime-turns/transport.md#2-a-forward-change) with a single prime to $`D_q X`$, conditioning on residue zero to recover $`X`$. This enlarged process has the ordinary law independently of $`q`$. For this conclusion zero is equivalent to a uniform residue, by translating the enlarged process in $`K`$. The shorter initial range of blocks omitted here has vanishing sampling probability. This proves (8), with the finite index all at $`q`$. Write

```math
T_q=\Gamma^+/q\Gamma
\ \subseteq\ \Gamma/q\Gamma
  \simeq K_q/qK_q
```

for the resulting line.

For any measurable choice of a proper rational subspace $`V`$ of $`U`$ from the component, the probability of (8) with $`T_q`$ contained in the reduction of $`V\cap\Gamma`$ tends to zero. Choose a nonzero $`d\in\Gamma^*`$ annihilating $`V`$ measurably. We can bound $`\|d\|_*`$ by fixed $`B`$ except on arbitrarily small probability. Under the stated containment $`d/q`$ would then be integral on $`\Gamma^+`$ with norm at most $`B`$ in that component and $`|du|/q\le B/q`$. The enlarged component has the ordinary law, in which only finitely many dual rows have this bounded norm and no nonzero rational row kills the drift by [rational independence](../prime-hidden/tubes.md#3-splitting-into-rational-cosets). This proves the claim.

## 2. Passing to almost every component

We can choose a deterministic subsequence $`J\to\infty`$ such that the following hold.

1. For almost every pair datum on the event of Theorem 1, the probability over $`q`$ that its map satisfies (5) tends to one.
2. At almost every ordinary component, (8) holds for both cosets with probability tending to one and the conclusion on proper subspaces holds for every such subspace.
3. At almost every ordinary component, for each fixed positive integer $`d`$, we have with probability tending to one for both cosets

```math
K_{i,q}(D_d\omega)=K_{i,q}(\omega),\qquad
K_{i,q}^+(D_d\omega)=K_{i,q}^+(\omega). \tag{9}
```

Use the common rational identification in (9). The first equality holds for all sufficiently large $`q`$ at a typical component since both families are eventually integral modules in any given rational coordinates. The second has the same failure probability averaged over $`\lambda`$ at fixed $`q`$ by applying the first to $`D_q\omega`$ and using commutation.

Thus the errors all tend to zero in integral by (7), §1 and the preceding observation. For the subspaces use all items in a countable enumeration in measurable rational bases, and for the pair datum take all integer gap windows. Choosing summable errors for successively longer finite lists gives the stated subsequence.

At an ordinary component take the set of all rational isomorphisms from $`U_1`$ to $`U_2`$ satisfying (5) with probability tending to one along this subsequence. This is a measurable countable set in bases as above. It is invariant under $`D_d`$ by (9), simultaneously for all fixed integers $`d>0`$. It is closed under nonzero rational scalar multiples, since a fixed scalar is a unit for all sufficiently large primes. By the first property and absolute continuity of the component marginal, it contains the designated map of almost every pair on the event in question.

## 3. Uniqueness up to scalar

We claim this set contains at most one projective class. Fix a typical component as above. Suppose two members $`M,N`$ exist, and put $`A=N^{-1}M`$. At probability tending to one $`A`$ preserves both $`K_{1,q}`$ and $`K^+_{1,q}`$ by (5). Thus $`A`$ fixes $`T_q`$ in the sense of preserving a line. In an integral basis of $`\Gamma_1`$ the matrix is rational, hence integral and invertible modulo all large primes.

Write $`f`$ for its minimal polynomial, and factor $`f`$ into powers of distinct irreducible rational polynomials $`g`$. Outside finitely many primes the eigenvalue on $`T_q`$ must be a root of one of the $`g`$ modulo $`q`$. Thus the line is in the reduction of $`\ker g(A)`$ for one of these factors. Indeed $`g(A)`$ acts by zero on the line, and kernels reduce correctly at large primes by the rank minors and a fixed rational basis of each kernel.

If these kernels were all proper, the second property of §2 would exclude this. Hence some $`g(A)=0`$, so $`f=g`$ is irreducible. If its degree is greater than one, [the prime obstruction for number fields](../prime-directions/pairs.md#3-rational-obstructions) gives a positive proportion of primes in every sufficiently large dyadic interval with no degree-one prime over them in $`\mathbb Q[X]/(f)`$. These primes have no root of $`f`$ modulo $`q`$ apart from finitely many exceptions. Indeed clear denominators of the generator by a fixed scaling and exclude primes dividing that scaling and the index of the order generated by the resulting algebraic integer. A root would give a residue homomorphism of the order to $`\mathbb F_q`$ and hence one of the full ring of integers. This contradicts the probability tending to one for the eigenline. Thus $`f`$ is linear and $`A`$ is scalar.
