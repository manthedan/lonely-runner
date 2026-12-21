# Configurations with short dependencies on larger subsets

[Main results and proof index](README.md)

[The original counting estimate](../tangent-rank/circuits.md) extends from $`r+1`$ to $`r+l`$ positions, with the loss $`T`$ per recovered label replaced by $`T^l`$. The vectors are allowed to depend on the whole tuple.

## 1. The estimate

Fix $`1\le r<k`$, $`l=k-r`$, $`C>0`$ and $`0<l\delta<\alpha`$. Suppose nonzero integers $`h`$ of magnitude at most $`N^C`$ have nonnegative weights of total at most $`N^{\alpha+o(1)}`$ and each atom is at most $`N^{o(1)}`$. Let $`T=N^\delta`$. For a sufficiently large fixed $`K`$, ordered $`K`$-tuples of these labels satisfying the following conditions have total product weight at most $`N^{K\alpha-\eta}`$ for some $`\eta>0`$.

* There exist rational row vectors $`v_1,\ldots,v_K`$ of length $`r`$, every $`r`$ independent, with each coordinate of numerator and denominator at most $`N^C`$ in absolute value, and a column vector $`b`$ with $`v_i b=h_i`$.
* For every $`k`$-subset of positions there is some nonzero integral dependence among their $`v_i`$ with coefficients bounded by $`T`$ in absolute value. Zero coefficients are allowed.

By a rational change of coordinates make the first $`r`$ vectors the coordinate basis, so $`b=(h_1,\ldots,h_r)^{\mathsf t}`$. All heights remain polynomially bounded with exponents depending only on $`C,r`$ by Cramer's rule. Write the other vectors as

```math
v_i=a_i/q_i,\qquad a_i\in\mathbb Z^r,\quad q_i\in\mathbb Z_{>0},\quad
(a_{i1},\ldots,a_{ir},q_i)=1.
```

Once $`a_i`$ is given, the nonzero integer $`a_i b=q_i h_i`$ gives $`q_i,h_i`$ up to subpower many choices by divisibility.

## 2. Choosing the position to remove

Fix any set $`I`$ of $`k`$ further positions, and choose coefficients $`c_i`$ of a dependence there. Write $`G`$ for the gcd of all $`r`$-row determinants of $`(a_j)_{j\in I}`$ and let $`\mathcal P`$ consist of the primes dividing $`G`$ together with primes dividing at least two denominators $`q_j`$, $`j\in I`$. For each $`j`$ let $`q_j'`$ be the part of $`q_j`$ supported outside $`\mathcal P`$. Then $`q_j'\mid c_j`$. Indeed multiplying $`\sum_j c_j a_j/q_j=0`$ by $`\prod_j q_j`$ shows that $`q_j'`$ divides each $`c_j a_{j\nu}`$ since $`q_j'`$ is coprime to the other denominators, and primitivity gives the assertion.

Write

```math
c_j/q_j=z_j m_j
```

where $`m_j`$ is the signed part of $`c_j/q'_j`$ supported outside $`\mathcal P`$, and $`z_j`$ is positive rational with numerator and denominator supported on $`\mathcal P`$. For $`c_j=0`$ take $`m_j=0`$, $`z_j=1`$. Thus

```math
0\le |m_j|\le T,\qquad
\sum_{j\in I} z_j m_j a_j=0.
```

Choose a position $`i`$ maximizing $`|m_i|`$, and multiply the dependence by $`-1`$ if needed to make $`m_i>0`$.

## 3. Recovering the removed vector

We claim that, given all other vectors, there are at most $`T^l N^{o(1)}`$ possibilities for $`a_i`$. Put $`G_0`$ equal to the gcd of all $`r`$-row determinants of $`(a_j)_{j\in I\setminus\{i\}}`$, nonzero by independence. Then $`\mathcal P`$ is supported on the known integer

```math
G_0\prod_{j\ne i}q_j.
```

Consequently all $`z_j`$ can be listed at subpower cost. Indeed a polynomially bounded integer has $`O(\log N/\log\log N)`$ distinct prime divisors by comparison with a factorial. The polynomially bounded positive integers supported on these primes are products of total exponent $`O(\log N)`$, giving $`N^{o(1)}`$ choices by weak compositions.

Write $`m_i=d e`$ where $`d`$ is supported on the primes of $`G_0`$ and $`(e,G_0)=1`$. There are subpower many choices of $`d`$ and at most $`T/d`$ choices of $`e`$. Reduction modulo this fixed $`m_i`$ gives

```math
\sum_{j\ne i} z_j m_j a_j\equiv0\pmod{m_i}.
```

All the $`z_j`$ are units here. Modulo $`e`$ the known rows have full rank $`r`$ at each prime, hence there are exactly $`e^{k-1-r}=e^{l-1}`$ possible residue tuples for the $`m_j`$, $`j\ne i`$. Modulo $`d`$, every prime involved is outside $`\mathcal P`$. Including the removed row would therefore give rank $`r`$ at that prime since it does not divide $`G`$. Removing one row lowers rank by at most one. Thus there are at most $`d^{k-1-(r-1)}=d^l`$ possibilities modulo $`d`$. For both estimates, at each prime use a nonzero minor of the required size, invert it at the entire prime power and then combine by the Chinese remainder theorem. The estimates include modulus one.

Since $`|m_j|\le m_i`$, each residue tuple lifts in at most $`3^{k-1}`$ ways. With the lifted values fixed, the dependence determines $`a_i`$ uniquely. For each fixed $`d`$ this costs at most

```math
O_k((T/d)\,(T/d)^{l-1}d^l)=O_k(T^l).
```

This proves the claim.

## 4. Repetition

Keep the first $`r`$ positions, and while at least $`k`$ others remain choose such a set $`I`$ and remove its selected position. Reverse this description, specifying the position choices at bounded cost since $`K`$ is fixed. First specify the first $`r`$ labels and all the remaining at most $`k-1`$ unreduced vectors and labels. This costs $`N^{O_{C,r,k,\alpha}(1)}`$ in total weight, with an exponent independent of $`K`$. Each reconstructed position then costs at most $`T^l N^{o(1)}`$ by Section 3, divisibility for the denominator and the atom bound. Since $`l\delta<\alpha`$, a sufficiently large fixed $`K`$ gives the asserted saving.

When $`l=1`$, one may dispense with the height assumption on the $`v_i`$, because their coordinates in the initial basis are bounded rational ratios of the coefficients of the dependencies using the initial $`r`$ positions and one more.
