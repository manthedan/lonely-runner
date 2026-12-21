# A sharp upper bound on the mass of a short grid

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Consider at most $`N`$ distinct positive integer speeds $`V_N`$, with no height bound. Write $`p_N(V_N)`$ for the probability over uniform time $`t`$ modulo one that $`\|vt\|>1/N`$ for every speed $`v`$, where the norm is distance to the nearest integer. Write $`g[L]`$ for the first $`\lfloor L\rfloor`$ positive multiples of $`g`$.

**Theorem.** If $`p_N(V_N)\to0`$, then for every fixed positive integer $`k`$,

```math
\sup_{g\in\mathbb N}|V_N\cap g[kN/2]|
\ \le\ k\big(|V_N|-N/2\big)+o(N). \tag{1}
```

For $`k=1`$ and $`k=2`$ equality up to $`o(N)`$ holds for $`V_N=[1,N-1]\cap\mathbb Z`$. The pigeonhole principle applied to $`0,t,\ldots,(N-1)t`$ ensures coverage. For instance (1) says that if $`|V_N|\le0.54N`$ then any progression of the first $`N`$ multiples of an integer contains at most $`(0.08+o(1))N`$ speeds.

We first separate the rational ratios to a chosen step, using the [first moment outside the observed grids](../grid-remainder/moment.md). A specially chosen lattice basis makes the contributions of these ratios explicit. The [tail bound](tails.md) ensures that a bias on finitely many prime coordinates may be increased to arbitrarily many, even though the rational ratios have no common denominator bound.

## 1. Keeping every fixed denominator

Fix arbitrary steps $`g=g_N`$ and pass to a subsequence on which $`|V_N|/N\to\rho`$. Write

```math
v/g=j/a,\qquad (j,a)=1.
```

For every positive integer $`a`$ take a simultaneous subsequential limit of the measures

```math
\frac1N\sum_{j:\,v=gj/a\in V_N,\ (j,a)=1}
\delta_{(j/N,j)}
\ \longrightarrow\ F_a(U,J)\,dU\,dJ
```

on compact windows, with $`dJ`$ Haar probability on $`\widehat{\mathbb Z}`$. Each $`0\le F_a\le1`$ vanishes off $`U>0`$ and $`(J,a)=1`$ up to null sets by the corresponding unweighted count. Write $`\rho_a=\int F_a`$, $`\rho_\infty=\rho-\sum_a\rho_a\ge0`$. The target count divided by $`N`$ converges to

```math
M=\int_{0<U<k/2}F_1(U,J)\,dU\,dJ.
```

Use the grid observation at $`g t`$ with all principal levels, with $`t`$ uniform modulo $`N!`$. The underlying lattice is obtained from $`(j,n)\in\mathbb Z^2`$ by

```math
(j,n)\longmapsto (j/N,N(gjt+n)).
```

A hit at denominator $`a`$ requires the horizontal index to be selected, the vertical entry to belong to $`[-a,a]`$, and the original vertical index to be divisible by $`a`$. Write $`Z`$ for the limiting ordinary observation, with Haar law. For a lattice column write $`(U,W)`$ for its real coordinates and $`(J,R)`$ for the original residues in $`\widehat{\mathbb Z}^2`$.

For almost every $`Z`$ we have

```math
1\le 2\rho_\infty
  +\sum_{a\ge1}\ \sum_{\substack{(U,W)\in Z,\ U>0\\
|W|\le a,\ a\mid R}}
F_a(U,J). \tag{2}
```

Indeed, for bounded $`a,U`$, [the one-column law](../grid-lines/pairs.md#1-horizontal-profiles) and the union bound give the corresponding terms as an upper bound for conditional hit probability in any joint limit. To see this, work on local frame charts where a compact exhaustion bounds the number of candidate columns. Fixed real boundaries are null, and the original vertical congruences are ordinary observations. These conclusions hold simultaneously in a diagonal limit over bounded integer cutoffs.

Let a common cutoff on $`a,U`$ grow so slowly that the fraction retained tends to $`\sum_a\rho_a`$. This is possible by the convergence for every fixed cutoff. For the complement $`W_N`$ use [the outside first moment](../grid-remainder/moment.md#1-setup), electing the least speed at each center within $`W_N`$. The test there holds since $`v\le CNg`$ and $`g/\gcd(g,v)\le C`$ imply $`a\le C`$ and $`j/N\le C^2`$. The elected intervals still cover the same set. Their count has bounded second moment, and in a joint limit its conditional mean given $`Z`$ is a constant at most $`2\rho_\infty`$. One may extract its mean first. Between any fixed and the growing cutoff the probability of a hit is at most twice the intervening population fraction. Thus the omitted term from these intermediate speeds tends to zero in $`L^1`$ as the fixed cutoff increases. Testing against arbitrary nonnegative bounded continuous functions of $`Z`$ proves (2) by monotone convergence and almost coverage.

## 2. A tilted basis

Choose independently

```math
x\in(k/2,k/2+\epsilon),\qquad z\in(1,1+\delta)
```

uniformly, with $`0<\epsilon,\delta<1/4`$. Take $`Y`$ uniform on $`(0,x)`$ conditionally, and use the basis

```math
p=(x,z),\qquad q=(Y,(zY-1)/x),\qquad
A=\begin{pmatrix}\xi&\upsilon\\ \lambda&\gamma\end{pmatrix}
```

where $`A`$ is the matrix of original residues in this basis. Independently take $`A`$ Haar of determinant $`-1`$ conditioned on **both** $`\xi,\lambda`$ units at every prime up to a fixed $`P`$. This law is absolutely continuous in the ordinary observation. In fact signing the second vector gives the oriented convention, real Haar measure has smooth positive density in the three basis coordinates, and the residue law before conditioning is the ordinary Haar law in this chart. A countable cover by local basis charts suffices.

The column $`d q-\ell p`$ satisfies

```math
U=dY-\ell x,\qquad xW=z U-d,\qquad
J=d\upsilon-\ell\xi,\quad R=d\gamma-\ell\lambda,\quad
J\lambda-\xi R=d. \tag{3}
```

Fix $`a`$ and a bounded window $`0<U<B`$. The relevant integers $`d`$ satisfy $`|zU-d|\le ax`$, a bounded range. When $`P\ge a`$ the case $`d=0`$ is impossible. Indeed for $`a>1`$ the congruence $`a\mid R`$ would give $`a\mid J`$, whereas for $`a=1`$ any positive multiple of $`p`$ has vertical entry above one.

For $`d\ne0`$, averaging over $`Y`$ and summing $`\ell`$ gives $`dU/x`$ with $`\ell`$ uniform over a complete set of residues modulo $`|d|`$. This follows by the substitution $`U=dY-\ell x`$ since the interval in $`\ell`$ at each $`U`$ has length $`|d|`$. In computing $`(J,R)`$ we may use an independent Haar $`\ell\in\widehat{\mathbb Z}`$ instead, by invariance of the matrix law under adding profinite multiples of its first column to its second.

At each prime up to $`P`$, $`J`$ is Haar independently of the matrix, since $`\xi`$ is a unit. When $`P\ge a`$, (3) shows that on $`(J,a)=1`$ the congruence $`a\mid R`$ has conditional probability

```math
\frac{1_{(d,a)=1}}{\varphi(a)}
```

where $`\varphi`$ is Euler's totient. Indeed $`\lambda`$ is uniform among units at these primes. At a prime $`p'>P`$ not dividing $`d`$, the vector $`(J,R)`$ is uniform primitive, so the density of $`J`$ is bounded by $`(1-(p')^{-2})^{-1}`$. When $`P`$ exceeds every possible $`|d|`$, the product of these upper bounds is $`1+O(1/P)`$.

## 3. Passing to the limit

For fixed $`\epsilon,\delta`$ the [tail bound](tails.md) shows that under the tilted law the total contribution of **any** measurable part of a layer in (2) is at most $`O_{k,\epsilon,\delta}(1)`$ times its mass, uniformly in $`P`$ and $`a`$. Thus the tail in $`a,U`$ can be discarded before taking $`P\to\infty`$. Applying Section 2 on each bounded part and then taking increasing cutoffs, (2) implies

```math
1\le 2\rho_\infty+\sum_{a\ge1}\int F_a(U,J)\,
\mathbb E_{x,z}
  \frac{\#\{d\in\mathbb Z\setminus\{0\}:
(d,a)=1,\ |zU-d|\le ax\}}
{x\varphi(a)}\,dU\,dJ. \tag{4}
```

Now let $`\epsilon,\delta\to0`$. The quotient is uniformly bounded in every parameter, since the interval of length $`2ax`$ uses at most $`k+2`$ complete blocks of $`a`$ integers or parts of blocks. In the limit, for almost every $`U`$ the interval has nonintegral endpoints and length $`ka`$, and thus contains exactly $`k\varphi(a)`$ integers coprime to $`a`$. The excluded zero occurs among these only at $`a=1`$ and $`U<k/2`$. Dominated convergence gives

```math
1\le 2\rho-2M/k.
```

Taking a maximizing step on each list and recalling the arbitrariness of subsequence proves (1).

## 4. Finite checks

The [finite tests](check_short.py) enumerate sample prime-power densities, tilted congruence classes and determinant intervals. They illustrate the arithmetic of the proof. Run with Python 3.10 or later.

```sh
python3 -IB check_short.py
```
