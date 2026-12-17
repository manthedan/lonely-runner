# Sparse marks and mixed cyclic orders

[Results and proof index](README.md)

Fix integers $`d,q\ge2`$. For a prime $`p\nmid q`$ write

```math
G=\mathbb F_p^d\oplus C_q\simeq C_p^{d-1}\oplus C_{pq},\qquad
N=(q+d-1)p-d+1.
```

The mark of a term $`(x,c)`$ is $`c`$.

**Theorem.** There exist $`\varepsilon(d,q)>0`$ and $`p_0(d,q)`$ such that for every prime $`p>p_0(d,q)`$, a tuple of $`N`$ terms in $`G`$ with at most $`(q+\varepsilon(d,q))p`$ nonzero marks contains a nonempty zero sum.

The proof groups positions into blocks with mark sum zero. A single partition works for all ordered bases, which lets us recover structure in the original tuple after learning a basis for its block sums. We use two inputs from [Gao, Geroldinger, Wang and Zeng, arXiv:2611.24775v5](https://arxiv.org/pdf/2611.24775v5), the slice functional in Lemma 5.3 and the stability theorem in Theorem 5.9.

## 1. Cancellation along a flag

**Lemma.** Let $`H=\bigoplus_{j=1}^d C_{n_j}`$, in any order, where the prime $`p`$ divides every $`n_j`$. Choose a generator $`b_j`$ of each summand and let

```math
R_j=b_j+\langle b_1,\ldots,b_{j-1}\rangle.
```

Suppose a tuple of $`1+\sum_j(n_j-1)`$ terms contains disjoint sets of $`n_j-1-d_j`$ positions in $`R_j`$, called stocks, for integers

```math
0\le d_j\le n_j-1,\qquad D=\sum_j d_j<p.
```

Then the tuple has a nonempty zero sum. Equivalently, for this test cap the number of terms in row $`j`$ at $`n_j-1`$ before computing its deficit.

**Proof.** We adapt the [equal-order proof of Gao et al., Theorem 5.1](https://arxiv.org/pdf/2611.24775v5#page=20). In row $`j`$ set $`L=n_j-1`$. For any $`0\le k\le L`$, the slice consists of all Boolean selections of exactly $`k`$ of $`L`$ indexed slots. On restrictions to this slice of multilinear polynomials of degree at most $`D`$, [their Lemma 5.3](https://arxiv.org/pdf/2611.24775v5#page=19) supplies a linear functional over $`\mathbb F_p`$ satisfying

```math
M_k\left(\prod_{i\in I}X_i\right)=
  \frac{\binom{k}{t}}{\binom{L}{t}},\qquad t=|I|\le D.
```

Here the parameters in that lemma are $`n=n_j`$, $`Q=p`$, $`D<p`$. The denominator is a unit since $`L\equiv-1\pmod p`$ and $`t<p`$. The functional is defined on the restricted functions even when the size of the slice vanishes modulo $`p`$.

Pad stock $`j`$ with $`d_j`$ artificial terms $`b_j`$, giving $`L`$ slots. Let $`A_j`$ be their artificial indices and $`y_i`$ the components of slot $`i`$ in the earlier summands. Given a state $`z`$ in the first $`j`$ summands, a correction of its last coordinate must take $`k=[-z_j]_{n_j}`$ slots, where brackets denote least nonnegative residues. Starting with $`P_0=1`$, define

```math
P_j(z)=M_k\left(
  \prod_{i\in A_j}(1-X_i)\,
P_{j-1}\Big(z_{<j}+\sum_i X_i y_i\Big)
\right).
```

Inductively $`P_j`$ is represented by a polynomial of degree at most $`D_j=\sum_{i\le j}d_i`$ in the reductions of the coordinates of $`z`$ modulo $`p`$. Reduction is additive since $`p\mid n_i`$ for each $`i`$. Before applying $`M_k`$, Boolean reduction gives total degree at most $`D_j`$ in $`z_{<j}`$ and the slot indicators. Each degree-$`t`$ monomial in those indicators is replaced by a polynomial of degree at most $`t`$ in $`z_j\bmod p`$, since $`k\equiv-z_j\pmod p`$ and $`t!`$ is invertible.

At zero every correction is empty, and $`P_j(0)=1`$. If $`P_j(z)\ne0`$, some choice of $`k`$ slots avoids all artificial indices and leaves the lower polynomial nonzero. Indeed, otherwise the function on the slice would vanish identically. Induction gives a correction of $`z`$ by genuine positions from these stocks.

There are $`D+1`$ terms outside the chosen stocks. If there were no nonempty zero sum, evaluating $`P_d`$ on their subset sums would give one at the empty set and zero elsewhere. This has Boolean degree $`D+1`$, since the alternating sum over the cube kills every monomial missing any variable. The degree bound $`D`$ gives a contradiction. $`\square`$

### Why the cap matters

In $`\mathbb F_2^5\oplus C_3`$, give every term mark one and use the binary masks

```math
1,2,4,8,16,7,11,19,29,30
```

for the projections, with $`e_1`$ the low bit. Each nonempty selection of the last five has a unique completion to a projected zero using the first five. Its length is the number selected plus the number of ones in their bitwise exclusive or. The 31 lengths are $`4,5,8`$ with multiplicities $`10,16,5`$, respectively. None is divisible by three.

Use generators $`(e_1+e_i,0)`$ for $`2\le i\le5`$, then $`(e_1,1)`$, giving orders $`2,2,2,2,6`$. The last row consists of all odd-weight masks with mark one. It contains eight positions. Allowing a negative last deficit would give $`(1,1,1,1,-3)`$ with total $`1<2`$ at the critical length ten, even though the tuple is zero-sum-free. The capped total is four. The [finite check](check_flags.py) includes this count.

## 2. Packing by marks

If the theorem fails, choose successively larger primes and tolerances tending to zero. We obtain zero-sum-free tuples of length $`N`$ with $`m\le qp+o(p)`$ nonzero marks. Write $`m_a`$ for the count of mark $`a`$.

For any disjoint collection of nonempty blocks whose individual mark sums are zero, their projected sums form a zero-sum-free tuple. Thus there are at most $`d(p-1)`$ blocks by the [classical prime-power formula](https://arxiv.org/pdf/2611.20197#page=1). Taking each unmarked position separately and grouping each nonzero mark into blocks of its order gives at least

```math
N-m+\sum_{a\ne0}\frac{m_a}{\operatorname{ord}(a)}-O_q(1)
\ \ge\ N-(1-1/q)m-O_q(1)
```

blocks. This implies $`m\ge qp-O_q(1)`$, so $`m=qp+o(p)`$. Each occurrence of a nonzero mark of order less than $`q`$ adds a fixed positive amount above the rate $`1/q`$. There are only $`o(p)`$ such occurrences.

Pass to a subsequence where every $`m_a/p`$ has a limit. If two distinct generators $`a,b`$ have positive limiting frequencies, write $`b=ra`$ with $`2\le r\le q-1`$. A block of $`q-r`$ copies of $`a`$ and one of $`b`$ has mark sum zero and length at most $`q-1`$. Use linearly many such blocks first, then group remaining equal marks as before. Each short block adds at least $`1/q`$ above the baseline rate, contradicting the upper bound. Thus one generator $`a`$ occurs $`qp+o(p)`$ times. Discard other nonzero marks and fewer than $`q`$ copies of $`a`$ to make the retained population divisible by $`q`$. Keep all unmarked positions.

## 3. One partition for every basis

Let $`M=qp+o(p)`$ be the retained marked population, with empirical probability measure $`\mu`$ on the projections. Partition a uniformly random permutation of its indices into $`M/q`$ blocks of size $`q`$. For some such partition, simultaneously for every ordinary row $`R=e_j+\langle e_1,\ldots,e_{j-1}\rangle`$ of every ordered basis of $`\mathbb F_p^d`$, the fraction of block sums in $`R`$ equals

```math
\mu^{*q}(R)+o(1),
```

where the convolution is the law of a sum of $`q`$ independent draws from $`\mu`$.

For a fixed row, the expectation of the fraction differs from this probability by at most $`\binom q2/M`$, by conditioning independent draws of indices on distinctness. Expose the permutation one entry at a time. For the **count** of block sums in the row, the martingale of conditional expectations has increments bounded by two. A transposition couples any two choices of the next entry and changes at most two blocks. The probability of a count error above $`M^{2/3}`$ is at most $`2\exp(-M^{1/3}/8)`$ by the Azuma bound. Indeed the conditional exponential moment of a centered increment in $`[-2,2]`$ is at most $`\cosh(2\lambda)\le\exp(2\lambda^2)`$ by convexity. Iterate this bound and take $`\lambda=M^{-1/3}/4`$ on each tail. A union bound over at most $`dp^{d^2}`$ rows proves the simultaneous assertion.

Fix a successful partition. Its $`p+o(p)`$ marked block sums and the $`(d-1)p+o(p)`$ unmarked singletons form a zero-sum-free tuple in $`\mathbb F_p^d`$. Its length divided by $`p`$ tends to $`d`$. By [Gao et al., Theorem 5.9](https://arxiv.org/pdf/2611.24775v5#page=27), on a subsequence there are ordered bases with $`p+o(p)`$ indexed positions in each row $`S_j=e_j+\langle e_1,\ldots,e_{j-1}\rangle`$. These rows are disjoint, so only $`o(p)`$ positions lie outside them. The basis can depend on the partition. The simultaneous approximation gives

```math
\mu^{*q}\Big(\bigcup_j S_j\Big)=1-o(1).
```

## 4. Recovering the individual terms

Suppose a probability measure $`\nu`$ on $`\mathbb F_p`$ satisfies $`\nu^{*q}(\{0,1\})=1-o(1)`$. After passage to a subsequence, it concentrates at either $`0`$ or $`1/q`$.

Indeed, conditioning on all draws except the last bounds this probability by twice the largest atom. That atom has mass at least $`(1-o(1))/2`$. Since $`q`$ is fixed, the event that the first $`q-1`$ draws all equal this atom has probability bounded below by a positive constant. Conditional on this event, the last draw must be in a particular two-point set with probability $`1-o(1)`$. Pass to limits of the two masses. Any value of positive limiting mass must have its $`q`$-fold sum in $`\{0,1\}`$ eventually, so it is $`0`$ or $`1/q`$. Both cannot persist, as $`q-1`$ zeros and one $`1/q`$ give a forbidden sum for $`p>q`$.

Apply this observation to the top coordinate of $`\mu`$. If it concentrates at zero, the block law assigns only $`o(1)`$ probability to the top row. The next coordinate therefore also satisfies the two-point hypothesis. Descend in this way. Concentration at zero in every coordinate is impossible since the origin lies in none of the rows. For some $`j`$, all but $`o(p)`$ retained marked terms have coordinate $`1/q`$ at $`j`$ and zero above it. All but $`o(p)`$ of the actual marked blocks therefore sum into $`S_j`$. They already supply $`p+o(p)`$ positions there, so each other row has $`p+o(p)`$ unmarked terms.

In $`G`$ use the ordered generators $`(e_i,0)`$ for $`i\ne j`$ and $`(e_j/q,a)`$ for $`i=j`$. Their orders are $`p`$ and $`pq`$ respectively. The latter spans $`\mathbb F_p e_j\oplus C_q`$ by coprimality, so these are direct summands. The marked terms just found belong to the mixed row at $`j`$. Every unmarked term counted in another ordinary row lies in the corresponding mixed row, including rows above $`j`$ since the earlier span then contains the entire $`j`$th projected coordinate.

In the original tuple we thus have $`qp+o(p)`$ available positions in row $`j`$ and $`p+o(p)`$ in each other row. Capping the stocks at the respective orders minus one gives total deficit $`o(p)<p`$. The lemma in §1 contradicts zero-sum-freeness and proves the theorem.
