# Pairing two extensions

[Statement](README.md) · [Earlier agreements](earlier.md)

## 1. A probability law at a pair

Use real time $`s_x`$ and finite coordinate $`\lambda_x`$. Work with the measure obtained by summing over base pairs $`x,y`$ with $`s_y>s_x`$ and taking expectation. Set

```math
s=s_y-s_x,\qquad a=\lambda_y-\lambda_x,\qquad
r_i=(s_i-s_x)/s,\qquad b_i=\lambda_i-\lambda_x.
```

Write $`O`$ for $`a`$ and the full line through the base pair in the coordinates $`(r_i,b_i)`$, retaining the two distinguished points. We can ignore extra labels. Write $`mO`$ for the data obtained by multiplying $`a`$ and all $`b_i`$ by $`m`$, leaving $`r_i`$ fixed.

We use [the real scale result for a whole line](../ratio-root/lines.md#2-the-joint-real-and-finite-shape). The conditional law of the normalized line given $`x,s,a`$ depends only on $`a`$. Average with $`a`$ uniform on $`H`$ to get a probability law $`\nu`$ of $`O`$. Equivalently restrict to $`x\in[0,1]\times H`$, $`1\le s\le2`$, $`a\in H`$ and divide the pair measure by $`c^2`$. For each positive integer $`m`$ and nonnegative measurable test $`F`$,

```math
\frac1m\int F(mO)\,d\nu(O)
  =\int 1_{\{a\in mH\}} F(O)\,d\nu(O). \tag{1}
```

Indeed the conditional laws at $`a,ma`$ are related by this multiplication, using the rational dilation and independence of real scale. The image of Haar probability on $`H`$ is Haar probability on $`mH`$, a set of measure $`1/m`$.

Fix $`M>1`$. Call a further point of the line a candidate at $`O`$ if $`|r_i|\le M`$ and $`b_i\in H`$. The candidate set $`C(O)`$ is finite by local finiteness. We identify points across all $`mO`$ by their unique real coordinates. The full line, including points outside the candidate set, is needed for (1).

Suppose the claimed finiteness of the exceptions fails. Then for some $`M`$, under $`\nu`$ there is positive probability of a candidate with infinitely many primes at which $`a\in pH`$ and $`b_i\notin pH`$. To see this, clear the finite denominators of the two differences by a common positive integer, which does not affect infinitude. Order the bases by real time, which does not affect the exceptional primes since the bases agree there. These countably many choices of dilation and real bound cover the failure event. A bounded restriction of the base location and real gap can be used by exhaustion, and then the conditional law above applies.

## 2. Deleting one prime

We can impose $`|C(O)|\le K`$ for some fixed positive integer $`K`$ and retain positive probability. Given any lower cutoff, take a finite set $`\mathcal P`$ of primes above it and put, for $`i\in C(O)`$,

```math
I_i(O)=\{p\in\mathcal P:a\in pH,\ b_i\notin pH\},
  \qquad k_i(O)=|I_i(O)|.
```

Give $`(i,p)`$ the weight

```math
A_{i,p}(O)=\frac1{K k_i(O)}
  \quad\text{if } |C(O)|\le K,\ i\in C(O),\ p\in I_i(O),
```

and zero otherwise. Write $`A_p=\sum_i A_{i,p}`$, $`A=\sum_p A_p`$. Then $`A\le1`$, and by taking a sufficiently long finite interval of late primes we may ensure $`\int A\,d\nu\ge c_*>0`$, uniformly in the lower cutoff. This is continuity from below applied to the existence of at least one exception within that interval.

At a common state $`O`$, give $`(i,p)`$ weight $`A_{i,p}(pO)/p`$. Let

```math
F(O)=\sum_{p\in\mathcal P}\frac{A_p(pO)}p.
```

Equation (1) and the support condition imply $`\int F\,d\nu=\int A\,d\nu`$. The equality continues to hold with any common indicator unchanged under all these multiplications.

## 3. Restoring both primes

Take two choices $`(i,p),(j,q)`$ at the common state with $`p\ne q`$ and positive weights. Both are candidates at $`O'=pqO`$. At $`pO`$ the coordinate of $`i`$ is a unit at $`p`$, so at $`O`$ it has valuation $`-1`$ there. At $`qO`$ the coordinate of $`j`$ is integral at $`p`$, hence also integral there at $`O`$. This proves distinctness.

Apply (1) with $`m=pq`$. For any nonnegative measurable test $`B(O',i,j)`$ the integral of

```math
\sum_{p\ne q}\sum_{i,j}
  \frac{A_{i,p}(pO) A_{j,q}(qO)}{pq}\,B(pqO,i,j)
\tag{2}
```

equals the integral at $`O'`$ of

```math
\sum_{\substack{p\ne q\\a'\in pqH}}\sum_{i,j}
A_{i,p}(O'/q) A_{j,q}(O'/p)\, B(O',i,j).
\tag{3}
```

We now show that the sum of the weights in (3) is **at most 16** at every output. This step does not assume that the output has at most $`K`$ candidates.

Use $`I_i,k_i`$ at $`O'`$. Let $`U`$ consist of the primes $`q\in\mathcal P`$ with $`a'\in qH`$ for which at most $`K`$ candidates survive at $`O'/q`$. Both primes in a contributing term must belong to $`U`$. Put $`t=|U|`$ and suppose $`t>0`$. A candidate at $`O'`$ survives division by $`q`$ exactly when $`q\notin I_i`$. Its exceptional set at $`O'/q`$ then contains $`I_i`$ and can gain $`q`$ if $`a'\in q^2H`$. At any other prime the test is unchanged.

At most $`2K`$ candidates have $`k_i<t/2`$, since each survives more than $`t/2`$ divisions from $`U`$, and all these divisions together have at most $`Kt`$ survivals. For distinct $`p,q\in U`$ we therefore have

```math
A_p(O'/q)\le B_p,\qquad
B_p=\frac2t+\frac1K
\sum_{\substack{i\in C(O')\\0<k_i<t/2}}
  \frac{1_{\{p\in I_i\}}}{k_i}.
```

Indeed at most $`K`$ candidates with $`k_i\ge t/2`$ survive, and each has weight at most $`2/(Kt)`$. When $`k_i=0`$, a possible new exception at $`q`$ does not qualify the candidate for weight at $`p`$. Now $`\sum_{p\in U}B_p\le 4`$, so the weight in (3) is bounded by its square. This proves the assertion.
