# Sharing the missing residues across primes

**AI-assisted computational preprint for independent review, 16 December 2026.** This extends the [large-prime result](../large-primes/) by allowing one factor of seven together with all larger prime powers. The proof uses two short lists of rational data. The tables are checked by integer arithmetic. This work has no Lean verification.

## 1. Statement

**Theorem.** Let $`m`$ be prime to $`30`$, with $`49\nmid m`$. For every family of sets $`E_k\subset\mathbb Z/m`$ of cardinalities $`1\le k\le m`$, there are [feasible](../README.md) probability laws $`w_k`$ at $`E_k`$, invariant under all units, with

```math
\sum_k w_k(x)=1\qquad(x\in\mathbb Z/m).
```

For every $`\delta>0`$ the laws simultaneously satisfy

```math
\min_k w_k\left\{x:1-\prod_{p\mid(x,m)}(1-1/p)<\delta\right\}
  \ge\kappa_\delta>0
```

with $`\kappa_\delta`$ independent of the family and the modulus.

**Application.** Under the assumptions of [Theorem B](../application.md) at height $`7N/3`$, one may allow the limiting density to use all data except that at five it sees only divisibility by five, and at seven it sees only the residue modulo seven. In particular it can use all digits at all larger primes jointly. One still obtains stability and hence the eventual $`1/N`$ bound for $`N-1`$ speeds. The two restrictions on the limiting density remain.

The main change is in Section 3. We assign different subintervals of the missing fraction to different primes. A fixed choice of coefficients for their integrals can waste most of the information available near a threshold.

## 2. Local laws

Use normalized counting measure $`\mu`$ on a cyclic group of prime power order $`p^j`$ and write $`\mu_0`$ for the uniform law on the multiples of $`p`$. We use only units in the allowed set of sums at this prime. Adding other sums afterwards preserves feasibility. Each local test has parameters $`r,\lambda`$ and means the following.

> If the fraction missing **among the units** is strictly below $`r`$, the law $`(1-\lambda)\mu+\lambda\mu_0`$ is feasible.

At $`p=7`$ we have $`j=1`$. Use the rows

```math
\begin{array}{c|cc}
  k & r & \lambda\\\hline
  2 & 1/3 & (7\cdot7/25-1)/6\\
  3 & 1/2 & (7\cdot7/31-1)/6.
\end{array}
```

These give mass $`7/25`$ or $`7/31`$ respectively at zero. It suffices to check the $`6`$ sets of five units and the $`15`$ sets of four units, respectively. [The line checker](../order35/lines.cpp) with second modulus one tests the table conditions directly. It uses all fourteen bins and the specified enlargements. Its candidate table is verified by checking each lower and terminal bound, monotonicity of the slack under shrinking either input, and the two inequalities to maximal children at each state. The slack is the potential minus the loss.

### Primes from eleven up

For a prime $`p\ge11`$ use the largest base $`P\le p`$ from this list,

```math
11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,131,263.
```

A row $`P,h,k,t`$ in [weights.txt](weights.txt) gives

```math
n=Ph,\qquad r=\frac{k-h}{n-h},\qquad \lambda=\frac{t}{n+t}.
```

Indeed if fewer than fraction $`r`$ of the units are missing then $`F`$, the complement of the allowed units, has $`n\mu(F)<k`$ since $`p\ge P`$. For $`P\ge67`$ we use the formulas of [the large-prime paper, Section 3](../large-primes/), with $`D_*=0`$. For $`P<67`$ we have $`p=P`$. We use the two-digit test $`D_*`$ in that section and the following two improvements. The unmodified notation and proof of the transport from integer tables to potentials are as in that paper.

* In the case $`a+b\le n+k`$ with $`a,b>0`$ increase the lower bound $`d`$ for difference mass in grid units to at least

```math
h\left(\left\lfloor\frac{a-1}h\right\rfloor+
  \left\lfloor\frac{b-1}h\right\rfloor\right)-k.
```

This follows from the bound $`|D|\ge\min(p^j,(R+S)p^{j-1}-|F|)`$ proved in Section 2 there. Indeed $`n\mu(A)>a-1`$ and $`n\mu(B)>b-1`$, and the bound used here is at most $`n`$.

* In the case $`b\le k`$ set $`u=(a-L)_+`$, where $`b_0=(b-1)_+`$ and

```math
L=\min\left(k,\max\left(k+\lceil h/p\rceil-b_0,\
  h\left(\left\lfloor\frac{k-1}{h}\right\rfloor-
  \left\lfloor\frac{b_0}{h}\right\rfloor\right)\right)\right).
```

To justify the second change, assume both input sets are nonempty as in the original transport. Put $`J=A\setminus(U/2)`$, where $`U`$ is the doubled projection without enlargement. It suffices to prove $`n\mu(J)\le L`$. Indeed the child avoiding $`U`$ then has first-coordinate mass at most $`n-n\mu(A)+L`$ in grid units. Opposite rounding gives child count at most $`n-a+L`$. The claim is immediate for $`J`$ empty. Otherwise $`J+B\subset F`$ so $`n\mu(J)<k`$ by fixing one element of $`B`$. We also have

```math
\min\left(\mu(J)+\mu(B)-1/p^2,\
  \frac{\lceil p\mu(J)\rceil+\lceil p\mu(B)\rceil-1}{p}\right)
  \le \mu(F). \tag{1}
```

In the first alternative use $`n\mu(B)>b_0`$. In the second, the ceiling for $`B`$ is at least $`1+\lfloor b_0/h\rfloor`$ and $`p\mu(F)<k/h`$. This proves the claim.

For (1) we may pull back to a larger prime power so $`j\ge2`$. Set $`H=p^{j-1}`$, $`l=H/p`$, and write $`|J|=r_0H+u_0`$, $`|B|=s_0H+v_0`$ with $`1\le u_0,v_0\le H`$. Then $`r_0+s_0<p`$ since the sumset is proper. By the unrestricted coefficient test in the large-prime paper, any $`i<|J|,i'<|B|`$ nonnegative adding without a carry in base $`p`$ give $`|F|\ge i+i'+1`$. Indeed the binomial coefficient is nonzero by the Frobenius factorization. Take $`i'=|B|-1`$. When

```math
\lfloor(u_0-1)/l\rfloor+\lfloor(v_0-1)/l\rfloor<p
```

take $`i=r_0H+l\lfloor(u_0-1)/l\rfloor`$, obtaining at least $`|J|+|B|-l`$. Otherwise $`u_0+v_0\ge H+2`$ and $`i=(r_0+1)H-v_0`$ works by complementary digits, giving at least $`(r_0+s_0+1)H`$. These are exactly the two alternatives in (1).

With these bounds [verify.cpp](verify.cpp) checks the integer inequalities (3) of the large-prime paper on every state, including both child orders. This proves the local tests.

## 3. Dividing the missing fractions

In this section $`p,\ell`$ in products and sums are prime. Group the primes from seven up by their bases, with seven forming its own group. For each group with base $`P`$ define its demand

```math
W_P=\sum_{p\ \mathrm{in\ group}\ P}\frac1{(p-1)^2}
\prod_{7\le\ell<p}\frac{\ell}{\ell-1}.
```

Index the local tests in Section 2 by $`i=(P,k)`$. We will use nonnegative step functions $`a_i(u)`$ on $`(0,1]`$ supported on $`u\le r_i`$ with

```math
\sum_i a_i(u)\le1,\qquad
\sum_{i=(P,k)}\lambda_i\int_0^1 a_i(u)\,du\ \ge W_P
  \quad\text{for each }P. \tag{2}
```

Here and below the second sum in (2) holds $`P`$ fixed and sums over all the listed $`k`$. Section 4 gives the data and verifies (2).

We prove the theorem, assuming (2). The case $`m=1`$ is immediate. Use the same offers as in [Section 4 of the large-prime paper](../large-primes/). For clarity let $`\mathcal P`$ be the set of prime divisors of $`m`$, and $`T(e)\subseteq\mathcal P`$ those dividing $`e`$. Write $`\nu_T`$ for uniform measure on residues avoiding every prime of $`T`$. For any real price function $`f`$ put

```math
A_T=\mathbb E_{\nu_T}f,\qquad
\delta_p(T)=A_T-A_{T\cup\{p\}}\quad(p\notin T).
```

For every $`e\in E`$ offer $`\nu_{T(e)}`$. For a prime $`p\in\mathcal P`$ fix the denominator coordinate away from $`p`$, with divisors $`T`$ there. If the remaining slice of $`E`$ passes test $`i`$ at $`p`$, offer the local law there and independently the uniform law avoiding $`T`$ elsewhere. This offer has price

```math
A_T+(p-1)\lambda_i\delta_p(T).
```

The proof of feasibility by averaging potentials over the fixed-sum pairs away from $`p`$ also applies to the bin-dependent tests at seven. In an enlarged bin the full doubled projection in the slice is a subset of the full doubled projection of the original input. The child order and bin are the same in every slice. This is the only extra feature needed here.

Write $`h(E)`$ for the best offer price. At level $`z`$ take the largest of the $`E_k`$ with $`h(E_k)\le z`$, or the empty set if necessary, calling it $`E`$. Let $`u_T`$ be its missing fraction on $`\{e:T(e)=T\}`$. For $`T`$ distributed as $`T(e)`$ for uniform $`e`$ we have

```math
\frac1m\#\{k:h(E_k)>z\}\ \ge\ 1-|E|/m=\mathbb E u_T.
```

Indeed the cardinalities of the sets are the distinct integers from one to $`m`$. For $`z<A_T`$ we have $`u_T=1`$. For $`z\ge A_T`$, if a test $`i`$ at $`p\notin T`$ has price greater than $`z`$, every eligible slice with other coordinates fixed and divisor set $`T`$ there has missing fraction among units **at least** $`r_i`$. Hence $`u_T\ge r_i`$.

For $`p\in\mathcal P`$ set

```math
b_p=\frac1{p-1}\prod_{\ell\in\mathcal P,\ \ell<p}\frac{\ell}{\ell-1},
  \qquad c_p=\frac{b_p}{(p-1)W_{P(p)}},
```

where $`P(p)`$ is the base of the group. In each group $`\sum c_p\le1`$. For $`z\ge A_T`$ we have pointwise in $`u`$

```math
\mathbf1_{u\le u_T}\ \ge\
\sum_{\substack{p\in\mathcal P\\p<\min T}}c_p
\sum_{i=(P(p),k)}a_i(u)
\mathbf1_{z<A_T+(p-1)\lambda_i\delta_p(T)}. \tag{3}
```

Use $`\min\varnothing=\infty`$. Every positive term implies $`u\le r_i\le u_T`$ and the total weight is at most one. Integrate first over $`u`$, then over $`z`$ from $`A_T`$ to $`\max f`$. All the prospective prices are expectations under probability measures, so the indicator lengths are exactly $`(p-1)\lambda_i(\delta_p(T))_+`$. Thus by (2) each eligible prime contributes at least $`b_p(\delta_p(T))_+`$. Adding the part below $`A_T`$ and averaging gives

```math
\frac1m\sum_k h(E_k)\ \ge\ \mathbb E A_T+
  \sum_{p\in\mathcal P} b_p
\mathbb E\big[\mathbf1_{p<\min T}(\delta_p(T))_+\big]
\ \ge\ A_\varnothing.
```

For the last inequality omit positive parts and use independence, since $`b_p\Pr(p<\min T)=1/p`$. The terms then telescope from the unconditional mean to $`\mathbb E A_T`$ as in the large-prime paper. Separation of compact convex sets gives the required balancing, averaging the potentials with the same coefficients.

All $`\lambda_i<1/2`$ so every offer dominates half of some $`\nu_T`$. For any $`\delta>0`$ choose $`R`$ with $`\sum_{p>R}p^{-2}<\delta/2`$. Under $`\nu_T`$, independently of avoiding all primes of $`\mathcal P`$ up to $`R`$, the expected loss from the larger primes is below $`\delta/2`$. Markov's inequality gives the uniform choice $`\kappa_\delta=\tfrac14\prod_{7\le p\le R}(1-1/p)`$, which survives taking mixtures.

## 4. Exact verification

Each of the 127 lines $`P,k,l,r,s`$ of [shares.txt](shares.txt) contributes $`s/10^6`$ to $`a_{(P,k)}`$ on $`(l,r]`$. [The checker](check.py) bounds the total by sweeping all endpoints. It checks the supports and computes each integral by rational arithmetic.

To bound $`W_P`$ above take $`M=10^6`$ and sieve below $`2M`$. Starting with product one, at each prime $`p\ge7`$ add the running product divided by $`(p-1)^2`$ to the appropriate group, then multiply the product by $`p/(p-1)`$. Round each summand and product up to a multiple of $`10^{-20}`$. As in Section 5 of the large-prime paper, for $`p=2j+1`$, $`j\ge M`$, the remaining product before $`p`$ is bounded by $`\sqrt{j/(M-1)}`$. Dividing by $`4j^2`$ and summing over all integers $`j\ge M`$ costs at most $`1/(2(M-1))`$ times the product at the sieve cutoff. Add this to the last group. The maximum of demand divided by the left side of the second inequality in (2) is at most $`0.994267170`$.

Run `python3 -IB check.py` in this directory with `c++` available. It verifies 21 laws over the field of seven elements, 66 rounded tables for the other groups, and (2). The allocation was found by linear programming. Its verification is independent of the solver. An optional second check of the rounded tables, using binomial convolution in base $`p`$ and downward iteration from the upper bounds, is `python3 -IB reverse.py` with NumPy installed.

## 5. Application

Use [Section 6 of the large-prime paper](../large-primes/) with the following changes. Sample the four disjoint sets only at five. The tuple with five unassigned has probability $`1/5`$. Use moduli $`7m_j`$, where $`m_j`$ is $`j!`$ with all powers of two, three, five and seven removed. The conditional means converge in $`L^1`$ since the density at seven uses only its first digit. At seven the two chosen residues already guarantee primitivity. Higher digits can be lifted uniformly and have no effect on the density. Omitted primes in the conditional loss estimate still have total expected loss $`o(1)`$. The new theorem therefore gives the same four mass inequalities, and in the tuple with five unassigned it gives a uniform strict saving if stability fails. This proves the application by the same two limits and the [replacement theorem](../replacement.md).
