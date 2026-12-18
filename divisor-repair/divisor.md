# Repair when forced hits lie in divisibility classes

[Main results and proof index](README.md)

Use [the first forced hit statement](../remote-repair/README.md#1-statement) and its notation. We give another arithmetic condition for strict repair, allowing arbitrary prime factors, including moduli built from many small primes.

**Theorem.** Assume tightness and almost coverage. Suppose every subsequence has a further subsequence with horizontal marking limits and a sequence of positive integers $`d_j`$, $`j\ge0`$, satisfying

```math
\sum_{j\ge0}\frac{2^j}{d_j}<\infty,\qquad
x\in[2^j,2^{j+1}),\quad L(x,J,z)<\infty
  \quad\Longrightarrow\quad d_j\mid J
  \quad\text{almost everywhere for all large }j. \tag{1}
```

Then the repair conclusion holds for every $`T_N\to\infty`$. In fact one can use a bounded number of moduli per shell with the same summability over all the moduli. We prove the one-modulus version first.

We use a nonuniform change of the two profinite coordinates of a determinant-one basis. It will exclude a finite family of dangerous divisibilities jointly. The cost of imposing one of these conditions depends on the precision of congruences already retained. We choose that precision before changing the input. All logarithms in this proof are to base two unless indicated otherwise.

## 1. The moduli to retain

Write $`H_j=2^{j+1}`$ and $`a_j=H_j/d_j`$. Fix

```math
\kappa=10^{-4},\qquad C=10^6.
```

For large integral $`n`$ let $`T=2^n`$. Start with a modulus $`M`$ divisible by every integer up to $`T`$ and by $`p^{\lceil T/n^3\rceil}`$ for all primes $`p\le Cn`$. We may take $`\log M\le 8T`$ initially. Indeed the logarithm of $`\operatorname{lcm}(1,\ldots,T)`$ is at most $`2T`$ by dyadic summation, since for each $`h`$ the quotient of the least common multiples through $`2h`$ and $`h`$ divides $`\binom{2h}h`$. The extra prime powers cost $`O_C(T/n)`$ even by counting all integers up to $`Cn`$.

At the current modulus put $`e_j=\gcd(d_j,M)`$ and $`r_j=d_j/e_j`$. Call $`j`$ critical if

```math
e_j>H_j,\qquad Cn<r_j\le T^5.
```

If some prime $`p`$ satisfies

```math
\sum_{j\ {\mathrm{critical}}:\ p\mid r_j}\frac1{r_j}
  >\kappa\frac{\log p}n, \tag{2}
```

multiply $`M`$ by $`p`$ and recompute. This terminates with

```math
\log M\le 16T.
```

Indeed at each step the cost $`\log p`$ is bounded by $`n/\kappa`$ times the sum on the left of (2). Each appearing $`r_j`$ is divided by $`p`$, and no $`r_j`$ ever increases. Thus through any finite sequence of steps each index is charged at most $`2/(Cn)`$ in the sums, by geometric growth in reverse. There are at most $`\log M`$ charged indices, using the current final value of $`M`$, since each has had $`H_j<M`$ at some stage. The total increase in $`\log M`$ is therefore at most $`2\log M/(C\kappa)`$, proving both assertions.

## 2. Low cost exclusions

Use [the contradiction setup and preliminary additions](../remote-repair/proof.md#2-preliminary-additions), through exclusion of exactly horizontal vectors. We may reserve another $`\epsilon N/8`$ for the following labels and still leave more than $`\epsilon N/2`$ necessary. For each sufficiently large $`j`$ include all labels

```math
0<v<2H_j N,\qquad d_j\mid v.
```

This costs at most $`2N\sum_{j\ \mathrm{large}}a_j`$. As usual we use an increasing finite exhaustion in $`N`$ respecting the cutoff. In the limiting input law no active column with $`0<x_c<2H_j`$ can then have $`d_j\mid J_c`$, by openness.

In addition, at some increasing sequence of stages $`n\to\infty`$ we include these same labels with $`e_j`$ in place of $`d_j`$ for every index with

```math
e_j>H_j,\qquad 1<r_j\le Cn.
```

The $`e_j,r_j`$ are those at the final modulus of §1, chosen without any reference to the input law. This is affordable on a suitable sequence. Indeed there are at most $`16T`$ such indices, all with $`j\le16T`$. A prime dividing $`r_j`$ is at most $`Cn`$ and its exponent in $`d_j`$ exceeds $`\lceil T/n^3\rceil`$. Thus $`d_j\ge2^{T/n^3}`$. For $`j<T/(2n^3)`$ the sum of $`H_j/e_j`$ over the indicated indices is $`O(Cn\,2^{-T/(2n^3)})`$. For the others it is at most

```math
C n\sum_{T/(2n^3)\le j\le16T}a_j.
```

This has lower limit zero as $`n\to\infty`$. Indeed multiply it by $`1/(n\log n)`$ and sum over $`n\ge2`$. Each $`j`$ occurs only for $`n\in[\log j-4,\log j+1+3\log n]`$, so for large $`j`$ the sum of $`1/\log n`$ over these indices is bounded. The resulting series is finite by (1), whereas $`\sum_{n\ge2}1/(n\log n)`$ diverges. Take stages with total cost as small as required, using the same finite exhaustion and the same open restrictions.

## 3. Changing the profinite coordinates

At one of the chosen stages take an old frame $`B`$ and profinite row $`\alpha`$ as in [the input law](../remote-repair/proof.md#3-simultaneous-control-of-the-horizontal-data). Lift $`\alpha\bmod M`$ uniformly in the profinite rows conditioned to be primitive at every prime. Initially the different primes are independent. For a primitive column $`c`$ the new index $`J'_c=\alpha' c`$ has density at most two relative to the uniform law on $`J_c+M\widehat{\mathbb Z}`$. This follows by first omitting primitivity above the primes dividing $`M`$ and then using acceptance probability at least $`\prod_p(1-p^{-2})>1/2`$.

At each critical $`j`$ we wish to avoid the event $`E_j`$ that some **original** active primitive column with

```math
H_j/2\le x_c<2H_j
```

has $`d_j\mid J'_c`$. This depends only on the primes dividing $`r_j`$. Indeed $`e_j\mid J_c`$ is necessary, and the remaining congruences depend only on those primes. The count of possible columns is at most $`1+16H_j/e_j`$. The original slopes belong to an interval of length at most $`4/H_j`$, and their separation is at least $`e_j/(4H_j^2)`$ by [the determinant argument](../remote-repair/proof.md#5-no-column-can-supply-7-with-appreciable-probability). Thus $`\Pr(E_j)\le34/r_j`$.

Condition the lift on avoiding every $`E_j`$ for the critical indices only. For any event $`A`$ depending on a finite set $`S`$ of primes, this conditioning increases its probability by a factor at most

```math
\exp\left(\frac{200\kappa}{n}
  \sum_{p\in S\cap\mathcal P}\log p\right),
  \qquad \mathcal P=\bigcup_{j\ {\mathrm{critical}}}\{p:p\mid r_j\}. \tag{3}
```

Here $`\exp`$ is the natural exponential. We include the local lemma argument. Give $`E_j`$ the parameter $`b_j=100/r_j<1/2`$. The sum of parameters of all events sharing any prime of $`r_j`$ is at most $`100\kappa(\log r_j)/n\le500\kappa`$ by termination in (2). By induction on the size of any subset of the other critical events, the conditional probability of $`E_j`$ given their avoidance is at most $`b_j`$. In fact first impose the events sharing no prime, which do not affect its probability. Imposing avoidance of the remaining events costs at most the reciprocal product of their $`1-b_i`$ by the induction hypothesis, at most $`\exp(1000\kappa)`$, sufficient since $`34\exp(1000\kappa)<100`$. The same induction gives positive probability of avoiding every event, at least $`\prod_i(1-b_i)`$. Apply the same argument to $`A`$, using the sum of $`b_i`$ over events meeting $`S`$, to obtain (3). The lower bound for acceptance is uniform in the old data at fixed stage, so the changed row law still has bounded density at that stage.

## 4. The cost on a single horizontal index

We need absolute continuity **uniformly in the stage** for each bounded test of one index. After conditioning in §3, for every primitive $`c`$ the law of $`J'_c`$ is dominated by the uniform probability on $`J_c+M\widehat{\mathbb Z}`$ multiplied by

```math
C_0 W_n(J'_c),\qquad
W_n(J)=\exp\left(\frac{200\kappa}{n}
  \sum_{\substack{p\le T^5\\p\mid J}}\log p\right) \tag{4}
```

with a fixed constant $`C_0`$.

To prove this, partition by $`S=\{p\in\mathcal P:p\mid J'_c\}`$. On the primes in $`S`$, apply (3) to events specifying the projected coordinates there, including divisibility by these primes. Relative to the uniform coset these projections initially have density at most two in total. On each of the remaining primes of $`\mathcal P`$ the value is a unit. Given the pattern and the coordinates on $`S`$, its distribution at all the remaining primes of $`\mathcal P`$ is uniform on the unit part of the prescribed cosets independently. Indeed multiplication of the row at $`p`$ by any unit fixing the old row modulo $`M`$ preserves every congruence defining $`E_j`$ and the initial distribution. The action on the unit part of the coset is transitive using units congruent to one modulo $`p^{v_p(M)}`$. These actions are independent across primes. When applying (3) on $`S`$ we may drop the other unit requirements in the upper bound on the mass. Restoring their effect as densities costs at most

```math
\prod_{\substack{p\in\mathcal P\\p\nmid M}}
(1-1/p)^{-1}=O(1),
```

since these primes exceed $`T`$ and there are at most $`5\cdot16T`$ of them by $`r_j\le T^5`$. Primes not in $`\mathcal P`$ are unchanged and independent, costing at most another factor two. Summing the disjoint patterns gives (4).

With respect to additive Haar probability the $`L^2`$ norms of $`W_n`$ are bounded uniformly. Indeed by independence and $`0\le (\log p)/n\le5`$, the logarithm of the second moment is

```math
O\left(\frac1n\sum_{p\le T^5}
  \frac{\log p}{p}\right)=O(1).
```

The last sum is $`O(\log(T^5))`$ by counting prime factors in $`(T^5)!`$, using $`\lfloor T^5/p\rfloor\ge T^5/(2p)`$.

## 5. All high exceptions

For indices $`j`$ as in (1), let $`E_j`$ denote the event of §3 with the same definition even at noncritical indices. We claim

```math
\lim_{J\to\infty}\limsup_{n\to\infty}
\Pr\left(\bigcup_{j\ge J}E_j\right)=0 \tag{5}
```

for the conditioned lift. The same estimates apply conditionally at almost every old input.

For $`e_j>H_j`$, critical events are impossible by conditioning. The cases $`r_j\le Cn`$ were excluded by §2 for all sufficiently large $`j`$. The remaining cases $`r_j>T^5`$ have initial probability at most $`34/r_j`$ by the same count as in §3. By (3) the cost after conditioning is $`O(r_j^{-1+300\kappa/n})`$, summed over at most $`16T`$ indices and therefore negligible.

For $`e_j\le H_j`$ the issue is possible dependence on many of the changed primes. Set $`d=d_j`$, $`H=H_j`$, $`r=r_j`$. We may suppose $`d>H`$ by (1). First let $`j\le T^2`$. Pick a subset $`S`$ of the prime divisors of $`r`$ by taking one prime at a time until

```math
b=\prod_{p\in S}p^{v_p(r)}\ge d/H.
```

This is possible since $`d/r=e_j\le H`$. Conditional on **all** coordinates outside $`S`$ in the initial lift, the congruence for a candidate column already requires a prescribed primitive row to annihilate it modulo $`d/b`$. Indeed the part retained at primes of $`S`$ is fixed by the old row modulo $`M`$, and the other prime powers are now fixed as well. Hence at most $`1+16Hb/d`$ columns qualify. For each the remaining probability is at most $`2/b`$. This gives an upper bound $`34H/d`$ uniformly in the specified values outside $`S`$.

We may therefore first condition on avoiding all critical events not meeting $`S`$, retaining that same upper bound. As in (3), conditioning on the others costs at most the factor there. Apart from the last prime of $`S`$, the product used was below $`d/H`$. The last prime costs at most $`5n`$ in the logarithmic sum if it occurs in $`\mathcal P`$. It follows that

```math
\Pr(E_j)\ll (H/d)^{1-300\kappa/n}.
```

For $`d/H\le T^5`$ this is $`O(H/d)`$, and for $`d/H>T^5`$ the total over $`j\le T^2`$ tends to zero.

Finally if $`j>T^2`$ condition on the full lift modulo

```math
M^*=M\prod_{i\ {\mathrm{critical}}}r_i.
```

This determines all the critical events. We have $`\log M^*\le 16T+80Tn<T^2`$ for all sufficiently large $`n`$, so $`\gcd(d,M^*)\le H`$. Higher digits are uniform, subject only to primitivity at any remaining primes. Applying the same column count with this gcd gives probability at most $`34H/d`$. This proves (5).

## 6. The comparison

Use the [weighted input law](../remote-repair/proof.md#3-simultaneous-control-of-the-horizontal-data) with just the weight $`(1+x)^{-2}`$. It gives (5) and (6) there with this weight, since the weight has uniformly bounded sum on all the original active columns by unit-square counting. The original and smoothed one-column data are used on compact windows only.

Use stages from §2. At each stage make the profinite change of §3 above together with the [ordinary coefficient and real perturbations](../remote-repair/proof.md#4-changing-the-law) at stage $`P=n`$. Keep the coefficient and real changes independent of the profinite change given the input. The same [estimate for a first forced hit entering the strip](../remote-repair/remote.md#4-a-first-forced-hit-entering-the-strip) applies because we have bounded conditional densities at each fixed stage. Thus with probability tending to one some original active primitive column $`c`$ satisfies

```math
x'_c>0,\qquad m=L(x'_c,J'_c,Z'_c)<\infty,\qquad
|my_c|<1. \tag{6}
```

For $`x'_c`$ in shell $`j`$ we have $`H_j/2\le x_c<2H_j`$. The changed law is absolutely continuous, so (1) applies at every such column simultaneously. Hence (5) makes the probability of (6) at large positions arbitrarily small.

For bounded positions repeat [the compact comparison](../remote-repair/proof.md#5-no-column-can-supply-7-with-appreciable-probability). The old marginal bound is unchanged. In the new marginal bound the uniform coset majorant is now multiplied by $`C_0 W_n(J')`$ from (4). Since the additional factor is read entirely at the output, the same kernel integrations give the measure bound (8) there with right side $`O(W_n(J)\,d\sigma)`$. The uniform $`L^2`$ bound allows the same continuous approximation by taking the error small in $`L^2(d\sigma)`$ on compact windows. Convergence on fixed projections holds since $`M`$ is eventually divisible by every fixed modulus. This proves that the probability of (6) on bounded positions tends to zero, a contradiction.

For a fixed number at most $`b`$ of moduli per shell assume (1) with summability over them and the implication interpreted as membership in at least one of their classes. Take $`C=10^6 b`$. In §1 the bound on the number charged is now $`b\log M`$, and $`2b/(C\kappa)`$ remains unchanged. Counts of critical indices in the other estimates are multiplied by at most $`b`$, and in the sum in §2 use the total of $`H_j/d`$ over the given moduli. All remaining bounds hold with constants depending on $`b`$. This proves the stated extension.
