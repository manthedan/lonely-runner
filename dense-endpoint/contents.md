# Integer representatives of a rational matrix

[Main results and proof index](README.md)

All parameter bounds are fixed as $`N\to\infty`$. Call a bipartite graph on at most $`N`$ rows and $`N`$ columns dense if it has $`N^{2-o(1)}`$ edges. We can pass to subsequences.

## 1. A common-divisor theorem

For fixed $`d\ge1`$ let the row points $`t_i\in\mathbb Z^{d+1}`$ have first coordinate nonzero and height at most $`N^C`$. Suppose that for every fixed degree $`E`$ there is $`\nu(E)>0`$ such that no nonzero homogeneous polynomial over $`\mathbb Q`$ of degree at most $`E`$ vanishes on more than $`N^{1-\nu(E)}`$ rows. At each column $`j`$ take two relatively prime nonzero homogeneous polynomials $`P_j,Q_j`$ in these coordinates, of possibly different degrees at most $`C`$, with integer coefficients of size at most $`N^C`$. Suppose $`P_j(t_i)Q_j(t_i)\ne0`$ at the edges of a dense graph, and set

```math
g_{ij}=\gcd(P_j(t_i),Q_j(t_i)).
```

**Claim.** There are positive integers $`F_i,H_j\le N^{O(1)}`$ for which $`g_{ij}=F_iH_j`$ on a dense subgraph.

### Local factors

Among dense subgraphs with $`F_iH_j\mid g_{ij}`$ on every edge, maximize the limiting normalized logarithm of $`F_i H_j`$ after dyadic grouping and taking subsequences. This is possible by diagonal selection since the exponents are bounded, starting with both factors one. Work thereafter on a graph attaining this maximum, with uniform exponents. Write $`u_{ij}=g_{ij}/(F_iH_j)`$.

For each $`\eta>0`$ there is a fixed $`\delta>0`$ such that after discarding at most $`O(N^{2-\delta})`$ edges, at every vertex every fixed integer $`a>N^\eta`$ divides the residual $`u_{ij}`$ on at most $`N^{1-\delta}`$ edges there. Indeed if the sum over rows of the maximum such multiplicity were $`N^{2-o(1)}`$ on a subsequence, choose a maximizing divisor in each of these rows and multiply it into $`F_i`$, retaining only those edges. This contradicts maximality after dyadic grouping. The same holds at columns. Remove whole vertices whose maximum exceeds $`N^{1-\delta}`$ for small enough $`\delta`$ to get the assertion.

We will show that for each fixed $`\sigma>0`$ the edges with $`u_{ij}>N^\sigma`$ cannot be dense. Then $`u_{ij}=N^{o(1)}`$ on a dense subgraph by choosing a sufficiently slowly decreasing $`\sigma`$. A common value of $`u_{ij}`$ may be absorbed in the row factors by pigeonholing.

### A simultaneous auxiliary form

Assume $`d\ge1`$. For any $`K`$ columns and sufficiently large $`D=\lceil C_1\sqrt K\rceil`$ with $`C_1`$ depending only on $`d,C`$, there is a nonzero integral homogeneous form $`U`$ of degree $`D`$ and coefficient size at most $`N^{C_2D}`$, and for each chosen column a nonzero integer $`a_j`$ of magnitude at most $`N^{C_2D}`$, such that

```math
a_j U\in(P_j,Q_j)\mathbb Z[t_0,\ldots,t_d]. \tag{1}
```

The constant $`C_2`$ depends only on $`d,C`$. This uniformity matters when choosing $`K`$.

Here is an elementary elimination proof. At a column with either form constant take that constant as $`a_j`$. Otherwise use a bounded nonsingular integral linear substitution so $`P_j,Q_j`$ have nonzero constant leading coefficients as polynomials of their respective full degrees in the last coordinate. To select the last direction, the product of their leading forms is nonzero at some point of a grid of side one greater than its degree. Extend it by standard basis vectors. Their resultant in the last coordinate is a nonzero homogeneous polynomial of bounded degree in the first $`d`$ coordinates. It lies in the integral ideal of the transformed pair by the adjugate of the Sylvester matrix. Another bounded substitution in the first $`d`$ coordinates makes this resultant have constant nonzero leading coefficient in the penultimate coordinate.

For the coefficients of a variable homogeneous $`U`$, first take the remainder on division by the transformed $`P_j`$ in the last coordinate and then reduce each resulting coefficient by the resultant in the penultimate coordinate. All operations preserve homogeneity. After clearing denominators, requiring zero remainder imposes $`O_{C,d}(D^{d-2})`$ integer linear equations on the coefficients of $`U`$ for $`d\ge2`$. Indeed the final two degrees in each monomial are bounded and the remaining exponents have a fixed sum. For $`d=1`$ there is no remainder for sufficiently large $`D`$. Each equation has coefficients of magnitude $`N^{O_{C,d}(D)}`$ and its vanishing ensures, jointly with the other equations, (1) with $`a_j`$ of that same size. To check the size, the two substitutions and their inverses have bounded denominators and entries. Each division reduces one coordinate degree at least one step at a time, multiplying the denominator at most by the leading coefficient per step. At each step the size of a cofactor grows by at most a fixed power of $`N`$, including expansions into boundedly many monomials from the two fixed-degree polynomials. Returning through the inverse substitutions costs at most another fixed constant to the power $`O(D)`$.

Take $`C_1`$ large enough that over the $`K`$ columns there are at most half as many equations as the $`\binom{D+d}d`$ variables. An integral nontrivial solution of height $`N^{O_{C,d}(D)}`$ follows by the pigeonhole principle, evaluating the linear forms on integer inputs from zero through $`N^{C_3D}`$ with $`C_3`$ sufficiently large and taking a difference. Here $`N`$ tends to infinity with $`K`$ fixed. This proves (1).

### Finding a common row

Suppose the edges with $`u_{ij}>N^\sigma`$ form a dense graph. Take $`K`$ a sufficiently large constant depending on $`d,C,\sigma`$, and $`\eta=\sigma/(10K)`$. Impose the local deletions above. By the power mean there are $`N^{K+1-o(1)}`$ ordered choices of one row and $`K`$ distinct neighboring columns. We may require

```math
\gcd(u_{ij},u_{il})\le N^\eta\qquad(j\ne l)
```

for every chosen pair. For fixed row and first column, the residual has subpower many divisors, and each divisor above $`N^\eta`$ occurs on at most $`N^{1-\delta}`$ edges there. The number of tuples lost is therefore $`O_K(N^{K+1-\delta+o(1)})`$.

Choose one such tuple of $`K`$ columns with $`N^{1-o(1)}`$ common rows as above. Apply (1). For each selected column the number of these rows with $`\gcd(u_{ij},a_j)>N^\eta`$ is at most $`N^{1-\delta+o(1)}`$, by the column estimate and the divisor bound on $`a_j`$. There remains a row with $`U(t_i)\ne0`$ by the hypothesis. Each $`u_{ij}/\gcd(u_{ij},a_j)`$ divides $`U(t_i)`$ on this row. The least common multiple of these integers is at least their product divided by the product of their pairwise gcds. Hence

```math
\log_N |U(t_i)|\ge K(\sigma-\eta)-\binom K2\eta>\sigma K/2.
```

But $`\log_N |U(t_i)|\ll_{d,C}D\ll_{d,C}\sqrt K`$, a contradiction.
