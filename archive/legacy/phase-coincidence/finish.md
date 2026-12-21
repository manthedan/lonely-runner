# Matching the sets of primes

[Results](README.md) · [Counting the rows](comparison.md#3-counting-all-source-rows)

## 1. Few partner rows

Fix two of the participating phases, numbered 1 and 2. Use a positive threshold $`c`$ for the absolute value of the normalized Fourier coefficient, a positive integer $`m`$ for a common denominator and a bound $`B`$ on the norms of the cleared rows in the respective Euclidean coordinates. We count branches in [the exchange](exchange.md#1-two-samples) at which there is a target frequency

```math
(w'_i/m)_{i\in S},\quad
w'_i\in\Gamma_i^*(X'_q)\setminus\{0\},\quad
\|w'_i\|_2\le B,\quad
|\widehat\rho_{z'}((w'_i/m)_i)|\ge c.
```

In this chapter all return sets at the target are for the cleared rows $`w'_i`$. Any bounded clearing factor changes the sets of primes by at most a bounded number.

Put $`v_i=(q/d)w'_i`$. At a fixed source datum and fixed $`v_1`$, there are at most $`c^{-2}`$ choices of the entire remaining tuple $`(v_i)_{i\ne1}`$, over all the branches. Indeed by (13) the tuple $`(v_i/m)_i`$ has coefficient of absolute value at least $`c`$ in $`\rho_z`$. The other phases have joint Haar law on their product since their index set is proper. Bessel's inequality for their characters, applied to the unit character of the first phase in $`L^2(\rho_z)`$, proves the bound.

## 2. Missing returns cost a power

Fix $`\gamma>0`$ and count the branches on which one can take such rows with

```math
|\mathcal R_{1,T}(w'_1)\setminus\mathcal R_{2,T}(w'_2)|
  \ge\gamma H \tag{24}
```

at the target. Choose $`0<\epsilon<1/10`$ so small that

```math
\epsilon<\gamma/20,\qquad
(1+4\log 2)\epsilon<(\log 2-1/2)\gamma/2.
```

Apply the [comparisons](comparison.md) with this parameter, writing $`R_i=R(v_i)`$ and $`R_{i,0}=R_0(v_i)`$ in their respective components and $`C_{i,d}`$ for the source exclusions. We count on the good sets there, off vanishing mass.

For each fixed source use (23) for the number of $`v_1`$ and §1 for all partners. For each such tuple, the prime factors of $`q`$ must lie in $`R_1\cup C_{1,d}`$ by (18), giving at most $`2^{2H+o(H)}`$ products by (15), (20). Hence the exceptional $`v_1`$ where (3) fails contribute

```math
\ll_c d\,e^{(1-2\log 2)H_0+o(H)}
e^{-6H}2^{2H+o(H)}=o(|\mathcal D|)
```

products by (11). We are counting possible products, allowing arbitrary fresh residues.

In the remaining case put

```math
D=R_{1,0}\cap(R_2\cup C_{2,d}),\qquad
k=|R_{1,0}\setminus D|.
```

By (19) and the negligible overlap there between target returns and factors of $`q`$, condition (24) gives $`|R_1\setminus R_2|\ge\gamma H-o(H)`$. By (20), $`|R_1\setminus R_{1,0}|=4\epsilon H+o(H)`$. Hence $`k\ge\gamma H/2`$ for sufficiently large $`T`$.

By (18) at both coordinates the product $`q`$ uses a subset of $`D`$ and a subset of $`(R_1\setminus R_{1,0})\cup C_{1,d}`$. After choosing the latter subset the product from $`D`$ is in a dyadic interval. The [uniform bound (3)](products.md#1-statement) therefore gives at most

```math
\begin{aligned}
  2^{4\epsilon H+o(H)}
    2^{2H_0-k+o(H)}\exp(-H_0+k/2+\epsilon H)
  &=\exp\big((2\log2-1)H_0+(1+4\log 2)\epsilon H\\
  &\hspace{30mm}-(\log2-1/2)k+o(H)\big)
\end{aligned}
```

choices of $`q`$ at the tuple. Multiplying by (23) and the partner bound, the $`H_0`$ terms cancel. The strict choice of $`\epsilon`$ leaves $`o(|\mathcal D|)`$ choices by (11).

Since $`q`$ is uniform before the cuts and the source measure on the doubled window is bounded, the measured mass exhibiting (24) tends to zero. By symmetry of the experiment this holds on the desired target measure on $`|s'|\le R`$. Interchange the two phases to obtain the symmetric difference assertion.

For the measurable choice of the theorem each coordinate must be nonzero since each proper marginal is product Haar. We may use a common factorial denominator, large norm bound and small positive coefficient threshold off an arbitrarily small fixed loss. Thus the preceding estimate and (8) prove Theorem 1.

## 3. An equivalence relation

Choose a deterministic subsequence on which (8), (10) and (1) hold almost surely simultaneously, using countable enumeration of rational rows in measurable bases, all fixed positive rational dilations, and countable exhaustion of real gap windows. For (1) only use the event of a nonzero coefficient for each tuple. The ordinary conclusions in (8) and (10) also apply in the pair experiment by absolute continuity of its component marginal. This works after arbitrary prescribed finite restrictions to the indicated phases and positive interaction masses.

The relation (2) is an equivalence relation by the triangle inequality. It is preserved by the stated transformations by (10). Multiplying a row by a nonzero rational changes at most finitely many primes. If two rows in one coordinate are equivalent, then except for finitely many primes their sum, if nonzero, returns whenever both return. Indeed one can clear all three rows by the same integer and the return is a linear equation. Since all three counts are asymptotic to $`H`$ along the subsequence, that sum is equivalent to each of them. This proves the subspace assertion. The Fourier conclusion follows from (1).
