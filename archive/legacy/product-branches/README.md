# Projective digits at products of primes

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A point of this argument is to save against counting pairs in a narrow strip. The integer points of the strip are tested on one projective direction at each of several primes. A typical use takes a row of angles after multiplication by a product of primes. Passing back to an earlier angle imposes one such digit per prime. Different choices of primes can use different digits, and we do not assume independence of any choices made by the points.

We first bound the number of successful branches. We then arrange the scales of the primes so that a family of simultaneous bounds at **all** subsets contradicts a short list of inequalities. The application in view has angular multiplier scale $`N^{3/8+o(1)}`$. Neither statement is a result on almost covers by itself.

## 1. Branches and points

Take $`N\to\infty`$. Write $`\lesssim,\gtrsim,\asymp_*`$ up to $`N^{o(1)}`$ factors, uniformly in the choices under discussion. Write $`[A]`$ for $`\lim\log_N A`$ after taking subsequences as necessary. Use a fixed finite set $`C`$ of positions with pairwise disjoint pools of primes, one per position. All primes of position $`i`$ have size $`\asymp_*N^{d_i}`$. Assume

```math
d_i>0,\qquad u_S=\sum_{i\in S}d_i,\qquad u_C\le .001.
```

A branch on $`S\subseteq C`$ specifies a prime $`p_i`$ of each position $`i\in S`$ and one direction in $`\mathbb P^1(\mathbb F_{p_i})`$. A point matches if its primitive direction agrees at all the specified primes.

Fix numbers $`\theta_S`$ nondecreasing under inclusion, with

```math
\theta_\emptyset=0,\qquad
0\le\theta_S<u_S\quad(\emptyset\ne S\subseteq C).
\tag{1}
```

Here are the data at a subset $`S`$. Let $`T\gtrsim N^{.62}`$. Take a collection of distinct nonzero integer points $`x\in\mathbb Z^2`$ of polynomial height satisfying

```math
\|Lx\|_2\le1,\qquad 1/|\det L|\le N^{1.003},
  \qquad \gcd(x_1,x_2)\asymp_*G,\qquad 1\le G\le N^{.4}
\tag{2}
```

for some invertible real matrix $`L`$. Use any collection of $`R_S`$ distinct branches on $`S`$. For every $`I\subseteq S`$, the restriction of any branch to $`I`$ matches $`\asymp_* T N^{\theta_{S\setminus I}}`$ points. The case $`I=\emptyset`$ bounds the population.

In particular, a branch may consist of the requirements $`n+j_i v=0\bmod p_i`$ at points $`(v,n)`$ with $`v`$ coprime to all the primes. The data at different subsets $`S`$ may use different points, $`L,T,G`$ and branches, with the same numbers in (1).

**Theorem 1.** With data at $`S`$ and $`\rho_S=[R_S]`$, one has

```math
\rho_S\le1.90\theta_S.
\tag{3}
```

If $`\theta_S\le .1\min_{i\in S} d_i`$, one has $`\rho_S\le\theta_S`$.

The assertion concerns nonempty branch collections. On the empty set one can just take the unique empty branch. The direct estimate by pairs is $`\rho_S\le2\theta_S`$.

## 2. Simultaneous bounds

The next result uses data at each subset and an additional parameter $`a`$ measuring the initial excess of the number of points. Set

```math
a_S=a+\theta_S-u_S,\qquad E_S=2\theta_S-\rho_S.
```

Let $`\delta_0\in(0,1)`$. Choose $`k`$ and positive bounded open intervals $`I_1,\ldots,I_k`$ with the following property.

**Theorem 2.** For some such choice depending only on $`\delta_0`$, take any $`\bar d_i\in I_i`$ and any common multiplier $`\omega>0`$ such that $`d_i=\omega\bar d_i`$ give

```math
U=\sum_{i=1}^k d_i\le.001.
```

Take any nonempty $`C\subseteq\{1,\ldots,k\}`$. With the data above at every subset of $`C`$, the following conditions are incompatible.

```math
\begin{gathered}
a\ge\delta_0 U,\qquad a_C\le0,\qquad
\rho_S>u_S-a \quad(\emptyset\ne S\subseteq C),\\
a_S\ge 2E_S\quad (a_S>0),\\
\rho_C\ge u_C-a+\theta_S+E_S\quad(a_S>0).
\end{gathered}
\tag{4}
```

One can require the interval closures to be disjoint. Their widths need only be positive.

In a typical row count, the first lower bound for $`\rho_S`$ comes from bounding the number of projected angles. For example, suppose one has numbers $`\lambda_S`$ with $`\lambda_S\le u_S`$, $`u_S-\lambda_S`$ nondecreasing under inclusion, and a number $`s>0`$ satisfying

```math
\lambda_S+\rho_S\ge2u_S-a+s,\qquad
\lambda_S-\rho_S\le u_S+s-3\theta_S\quad(a_S>0\text{ for the second inequality}).
\tag{5}
```

These imply all the bounds in (4) except the first two. Subtraction gives $`2E_S\le a_S`$, and for the last bound use $`u_C-\lambda_C\ge u_S-\lambda_S\ge\theta_S+E_S-s`$. The $`\lambda_S`$ and $`\rho_S`$ in this example correspond to forward and reverse degrees. In applications to (4) one can allow subpower changes in counts throughout, since all quantities in that display are limiting exponents.

## 3. Proof guide

* [A projective moment calculation](moments.md) uses the [planar estimate at squarefree moduli](../rough-planes/README.md#1-results) on primitive lattice points and separates the multiplicity of a direction.
* [Counting branches](count.md) proves Theorem 1. A single prime requires a separate bound for small positive growth.
* [Freezing coordinates](freeze.md) rules out $`a>.96u_C`$ in Theorem 2. When the remaining coordinates span a small total exponent we use the last condition in (4). For a large remaining exponent, many products with disjoint prime factors would have to match at each point.
* [Choosing the intervals](intervals.md) finishes Theorem 2.
* [Exact checks](checks.md) tests the finite counting steps.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
