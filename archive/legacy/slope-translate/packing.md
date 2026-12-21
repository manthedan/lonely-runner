# Counting squares in the short-dependence argument

[Main results and proof index](README.md)

## 1. A strengthened estimate

We use the setup of [the packing argument for general labels](../branches/packing.md#1-the-estimate). Fix $`1\le r<k`$, put $`l=k-r`$, and fix $`C>0`$ and

```math
0<\delta<\frac{2\alpha}{l+1}.
```

Let $`T=N^\delta`$. Consider any set of at most $`N^{\alpha+o(1)}`$ positive **squares** through $`N^C`$. For a sufficiently large fixed $`K`$ and some $`\epsilon>0`$, at most $`N^{K\alpha-\epsilon}`$ ordered $`K`$-tuples $`(h_i)`$ from this set satisfy the following conditions.

* There are rational rows $`v_i`$ of length $`r`$, any $`r`$ independent, and a column $`b`$ with $`v_i b=h_i`$. The numerator and denominator of every row entry have absolute values at most $`N^C`$.
* For every $`k`$-subset of positions the corresponding rows admit a nonzero integral dependence with coefficients of absolute value at most $`T`$.

All the rows may depend on the entire tuple. The same estimate, decreasing $`\epsilon`$ if necessary, holds when each square is supplied by at most $`N^{o(1)}`$ distinct labels and we count the underlying labels.

## 2. Preparing one position

As in the cited proof take the first $`r`$ rows to be the coordinate basis by an invertible rational change of variables. The entry heights remain polynomial with an exponent bounded in terms of $`r,C`$, and $`b`$ has the first $`r`$ square values as its entries. Write $`v_j=a_j/q_j`$, with $`q_j>0`$ integral and the integral entries of $`a_j`$ jointly coprime to $`q_j`$.

Choose a $`k`$-tuple of further rows and a dependence with coefficients $`c_j`$. Let $`\mathcal P`$ be the primes dividing the gcd of all its $`r`$-row determinants in the rows $`a_j`$, together with the primes dividing at least two of its denominators. Write $`q'_j`$ for the part of $`q_j`$ supported outside $`\mathcal P`$. Then $`q'_j\mid c_j`$ by clearing the denominators and using primitivity. For nonzero $`c_j`$ write

```math
c_j/q_j=z_j m_j
```

where $`m_j`$ is the signed part of $`c_j/q'_j`$ supported outside $`\mathcal P`$, and $`z_j`$ is positive rational supported on $`\mathcal P`$. Use $`m_j=0,z_j=1`$ at a zero coefficient. Choose $`i`$ maximizing $`|m_i|`$, with sign adjusted so $`m_i>0`$. We have

```math
q'_i m_i\le T,\qquad
z_i m_i a_i=-\sum_{j\ne i}z_j m_j a_j,\qquad
|m_j|\le m_i. \tag{1}
```

We bound the number of possible **square values** $`h_i`$ with $`b`$ and the other $`k-1`$ rows fixed. Let $`G_0`$ be the gcd of the determinants on the other rows $`a_j`$, nonzero since $`k-1\ge r`$. The primes of $`\mathcal P`$ divide the known nonzero integer $`G_0\prod_{j\ne i}q_j`$. So all the $`z_j`$ and $`q_i/q'_i`$ can be listed at subpower cost. This uses the [elementary count for polynomially bounded integers supported on a prescribed polynomial-size integer](../branches/packing.md#3-recovering-the-removed-vector).

## 3. Summing two candidates

Fix this data together with $`m_i=d e`$ and $`q'_i`$, where $`d`$ is supported on the primes of $`G_0`$ and $`(e,G_0)=1`$. The number of possible values of $`d`$ is $`N^{o(1)}`$. Take two candidate rows $`a_i,\widetilde a_i`$ in this class. Equation (1) holds for their sum with the $`m_j`$ on the right replaced by integers in $`[-2m_i,2m_i]`$. Reducing this equation modulo $`m_i`$ bounds the possible sums by

```math
O_k(d^l e^{l-1}).
```

Indeed the $`z_j`$ are units. At every prime of $`e`$ the fixed rows have full rank $`r`$. At every prime of $`d`$ they have rank at least $`r-1`$, since the prime lies outside $`\mathcal P`$ and with the candidate row included the rank is $`r`$. Invert an appropriate minor at each prime power. Thus the residue tuples for the $`k-1`$ integers have at most the indicated count, and each lifts in boundedly many ways. Each lift determines the row sum.

The sum $`h_i+\widetilde h_i`$ is determined by the row sum since $`q_i`$ is fixed. Every possible sum has at most $`N^{o(1)}`$ ordered representations by two positive squares, by the divisor bound for sums of two squares. For instance factor the sum in the Gaussian integers and count possible divisors that are the Gaussian integer with the two chosen square roots as coordinates. Therefore this class supplies at most

```math
N^{o(1)}d^{l/2}e^{(l-1)/2}
```

possible square values. For each $`d`$ the total is at most

```math
N^{o(1)}d^{l/2}\sum_{e\le T/d}e^{(l-1)/2}\frac T{d e}
  \le N^{o(1)}T^{(l+1)/2}.
```

Here $`q'_i\le T/(de)`$, and the harmonic sum at $`l=1`$ is included. The same bound thus holds without fixing the data.

## 4. Recovering a block of values

We need only the values recovered in §3. Color the ordered-by-index $`k`$-subsets after the first $`r`$ positions by the rank of $`i`$ selected in §2. For any sufficiently large fixed $`L`$ choose $`K`$ by finite Ramsey so a homogeneous block of length $`k-1+L`$ always exists. In it fix $`k-1`$ positions leaving $`L`$ alternatives in the gap for the selected position. Specify their reference rows, meaning the $`k-1`$ fixed rows, and $`b`$. Their cost is at most $`N^{O_{r,k,C}(1)}`$ with the exponent independent of $`L,K`$. Now §3 bounds every one of the $`L`$ square values at the same fixed references. All choices of positions cost a constant and each unexamined value costs at most $`N^{\alpha+o(1)}`$. The gain per one of the $`L`$ positions is $`\alpha-\delta(l+1)/2>0`$ in the exponent. Taking $`L`$ sufficiently large proves §1.
