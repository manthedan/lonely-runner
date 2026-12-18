# Counting attainable marks in finite vector spaces

[Main results and proof index](README.md)

## 1. Statement and lower ranks

Fix a positive integer $`q`$, $`1\le m\le q`$ and $`1\le r\le3`$. For every $`\epsilon>0`$ and all sufficiently large primes $`p`$, take a list of more than

```math
(r+m-1+\epsilon)p
```

terms $`(x_i,c_i)\in\mathbb F_p^r\oplus C_q`$. Then either some nonempty vector zero has mark zero or the nonempty vector zeros attain at least $`m`$ different marks. A vector zero is a subset of positions with vector sum zero, and its mark is the sum of the marks on those positions.

The leading constant is sharp. On a field basis take $`p-1`$ copies of each of the first $`r-1`$ vectors with mark zero, and $`mp-1`$ copies of the last with mark one. The attainable marks on nonempty vector zeros are precisely $`jp\bmod q`$ for $`1\le j<m`$, all distinct and nonzero for $`p>q`$.

For $`r=1,2`$ and any prime $`p`$ it suffices to have

```math
(r-1)(p-1)+mp
```

positions. To see this, recall the ordinary bound that more than $`d(p-1)`$ vectors have a nonempty zero sum in $`\mathbb F_p^d`$. The indicator of zero coordinate sums $`u_j`$ is $`\prod_{j=1}^d(1-u_j^{p-1})`$ on the Boolean cube of subsets. Its alternating sum vanishes since every monomial omits a variable. Thus the empty subset cannot be the only zero.

In rank one take $`m`$ disjoint nonempty vector zeros, spending at most $`p`$ positions each. In rank two any $`3p-2`$ positions give a nonempty vector zero of size $`p`$ or $`2p`$ by adjoining a coordinate one. In the latter case, some $`2p-1`$ of those positions contain a nonempty vector zero, and that zero or its complement in the $`2p`$ has size at most $`p`$. Thus starting with $`(m+1)p-1`$ positions in rank two, successively take $`m-1`$ disjoint vector zeros of size at most $`p`$ and one further vector zero from at least $`2p-1`$ positions. In either rank the $`m`$ nonempty prefixes of the resulting sequence of marks give distinct nonzero marks or some nonempty subsum vanishes.

## 2. Consequences of a failure in rank three

We use induction on $`m`$ at every fixed cyclic order simultaneously. The case $`m=1`$ follows from ordinary Boolean degree. Take a counterexample sequence in rank three at $`m\ge2`$, with primes tending to infinity and lengths $`N_p/p\to L>m+2`$. We may truncate so $`N_p\le(q+4)p`$. Assume $`p>q`$. Normalize the marks of nonempty vector zeros by multiplying their sums by $`p^{-1}\bmod q`$. Pass to a subsequence with fixed normalized set $`A\subset C_q`$. By induction $`|A|=m-1`$ and $`0\notin A`$.

* The set $`A`$ is aperiodic. A nontrivial period subgroup would give fewer than $`m-1`$ marks and no zero upon passing to its cyclic quotient, contrary to induction at the smaller of $`m-1`$ and the quotient order.
* Every nonempty vector zero has length above $`(1+\eta)p`$ for some fixed $`\eta>0`$ and all sufficiently large $`p`$. Otherwise on removing it the remaining list would still have length with a fixed surplus at $`m-1`$, taking $`\eta<(L-m-2)/2`$. Thus the remaining normalized set is $`A`$. Adding back the removed set shows $`A`$ invariant under its nonzero mark, impossible. In particular every line through zero contains fewer than $`p`$ vectors.
* On any plane through zero, fewer than $`(1+\min(m,b))p`$ terms have marks in a given subgroup of order $`b`$. Otherwise Section 1 in rank two at $`\min(m,b)`$ would give $`m`$ marks or all $`b`$ marks, including zero in the latter case. In particular every plane contains fewer than $`(m+1)p`$ terms.

**Rounding.** For a fixed integral matrix $`B`$, $`s\in\mathbb R^n`$ and $`z\in\mathbb Z^n`$ with $`Bs=Bz`$, one can choose

```math
u\in pz+q\ker_{\mathbb Z} B,\qquad
\|u-ps\|_\infty=O_{B,q}(1).
```

Indeed round the coefficients of $`p(s-z)`$ in $`q`$ times a fixed integral basis of the real kernel. Thus $`Bu=pBz`$ and the mark of $`u`$ is $`p`$ times the mark of $`z`$.

## 3. Finite projections with a set of allowed marks

For fixed $`0<\delta<\min((L-m-2)/4,1/8)`$ and all sufficiently large primes on this sequence we have the following reduction.

Discard at most $`\delta p`$ positions. Partition the others into classes of sizes $`N_i\ge\tau p`$ with constant marks $`c_i`$. There are a surjective field projection $`F:\mathbb F_p^3\to\mathbb F_p^k`$ and columns $`a_i\in\mathbb Z^k`$ generating $`\mathbb Z^k`$ such that $`Fx=a_i\bmod p`$ throughout class $`i`$. The positive constant $`\tau`$ is uniform and the marked integer lists range over a finite set depending on $`q,\delta`$.

Write $`B=(a_i)`$ and $`J`$ for the subgroup of marks of integral relations, $`h=|J|`$. Marks modulo $`J`$ induce a character

```math
\chi:\mathbb Z^k\to C_q/J,\qquad \chi(a_i)=c_i+J,\qquad
d=|\operatorname{im}\chi|.
```

Each integer point $`y`$ has integral representations by these columns, with marks ranging over its entire coset $`\chi(y)`$, by adding relations.

The reduction gives either $`k=3`$, or $`k\in\{1,2\}`$ and **every integer point** $`y`$ of the contracted box

```math
Z_\delta=\sum_i[\delta N_i/p,(1-\delta)N_i/p]a_i
```

has $`\chi(y)\subseteq A`$. Here and below a quotient color denotes its full coset in $`C_q`$ when used as a set.

**Construction.** We spell out the modifications of the [exchange proof](../parity-limit/transfer.md#2-finite-projections-and-contracted-lattice-tests). Start in dimension zero with classes by mark. At each stage discard classes smaller than $`\tau p`$, taking $`\tau`$ sufficiently small for the current finite set of lists to lose at most $`\delta p/12`$. There will be at most four such stages and three augmentations each losing at most $`2\delta p/12`$ further positions. All working lists therefore have more than $`(m+2)p`$ positions. The columns span over the rationals, since a fixed integral normal annihilating them would give a nonzero field row killing all working positions for sufficiently large $`p`$, contrary to the plane bound of Section 2. Express the columns in a basis of their generated lattice and transform $`F`$ by the same change, possible modulo $`p`$ by finiteness of the lists. Stop at $`k=3`$ or when all integer points of the contracted box have their cosets contained in $`A`$. At $`k=0`$ the point zero has the empty representation of mark zero, so we must advance.

Whenever we must advance there is an integer point $`Bs=Bz`$ with $`s`$ in the contracted count intervals and $`z`$ integral of mark $`a\notin A`$. Round by Section 2 to obtain counts $`u_i`$ annihilating the projected vector sum and having mark $`pa`$, with $`\min(u_i,N_i-u_i)\ge\delta\tau p/2`$. Fix an integral right inverse $`U`$ of $`B`$. In addition to swaps of two positions in the same class, use exchanges replacing one arm by a disjoint alternative arm with signed count difference

```math
q w_i,\qquad w_i=e_i-Ua_i,
```

for each nonzero $`w_i`$. The two arms use the negative and positive parts respectively. An arm may be empty. All differences preserve the projection and mark. Let $`R`$ bound the total number of endpoints of any one exchange. Reserve at most $`bp`$ endpoints for disjoint exchanges, where $`0<b\le\min(\delta/12,\delta\tau/8)`$. If subset sums of the vector differences covered $`H=\ker F`$, start with the first arms and fill outside all reserved positions to counts $`u_i`$, then switch a subset of arms to cancel the remaining sum in $`H`$. The filler is nonempty by the choice of $`b`$, giving a nonempty vector zero of normalized mark $`a\notin A`$.

At any step the available vector differences span $`H`$. Otherwise a field row $`\ell`$ nonzero on $`H`$ annihilates all of them. Swaps make $`\ell x`$ constant, say $`b'_i`$, on each remaining class. The exchanges give $`q(b'_i-b'Ua_i)=0`$, also true for $`w_i=0`$. Since $`p>q`$, the nonzero row $`\ell-b'UF`$ kills all unused positions, contradicting the plane bound.

The [subset-sum growth and Fourier argument](../parity-limit/transfer.md#2-finite-projections-and-contracted-lattice-tests) applies unchanged on $`H`$. Its inputs are precisely the uniform endpoint bound $`R`$, persistent spanning, linear-sized classes and impossibility of covering $`H`$ by disjoint exchanges within this budget. For clarity, the growth step tries to build two pools with subset sums denser than half, which would give coverage. Until size $`\rho |H|`$ for small fixed $`\rho`$, a basis of available differences gives a gain $`\gg |Y|^{1-1/\dim H}`$ at each step by comparing the sumset $`Y`$ to the translates in a digit box of size at least $`2|Y|`$. Thereafter a gain $`\ge M|Y|/p`$ at every step would suffice within budget for fixed large $`M`$. Thus we obtain a nonempty $`Y`$ of density at most half with every remaining difference $`w`$ satisfying $`|(Y+w)\setminus Y|<M |Y|/p`$. Parseval applied to the shifts $`jw`$, $`1\le j\le\lfloor p/T\rfloor`$, as in that proof, produces a row $`\ell`$ nonzero on $`H`$ such that $`|\ell w|_p\le4T`$ except with probability at most $`\zeta`$ for each remaining exchange type under uniform sampling without replacement. Here $`\zeta`$ is any sufficiently small fixed constant, $`T`$ sufficiently large in terms of it, and $`|\cdot|_p`$ denotes absolute value of the signed representative.

By the swaps, in each class we may choose $`b'_i`$ with $`|\ell x-b'_i|_p\le4T`$ except on a fraction at most $`\zeta`$. For each relation exchange, some choice satisfies this bound for all endpoints and the difference bound simultaneously, by $`(R+1)\zeta<1`$. Thus $`|q b'w_i|_p\le4T(1+R)`$ for every $`i`$. Discard the reserved endpoints and these individual exceptions, taking $`(q+4)\zeta\le\delta/12`$. The row

```math
f=q\ell-q(b'U)F
```

is independent of $`F`$ and has signed representatives bounded by $`4T(q+1+R)`$ on the remaining terms. Adjoin this row to $`F`$ and refine the classes by its signed representatives. There are only finitely many resulting lists at fixed $`q,\delta`$. This proves the reduction.

**Two exclusions.** For fixed $`\delta`$, dimension three cannot occur infinitely often. Take limits $`N_i/p\to\lambda_i>0`$ on a fixed finite list of total greater than $`m+2`$. No column is zero by the length restriction on vector zeros. The [supported count](lattice.md) gives either mark zero or at least $`m`$ marks, so some supported integer representation has mark outside $`A`$. Round by Section 2 on the positive support alone, keeping the other counts zero. The strictly positive limiting margins there make all rounded counts fit for large $`p`$. Since $`F`$ is invertible in this case, this contradicts the definition of $`A`$.

Let $`\delta\to0`$ along a diagonal sequence of sufficiently large primes with $`p`$ sufficiently large for the preceding conclusions at each step. The retained mass exceeds $`m+2+g`$ eventually, $`g=(L-m-2)/2`$. We will use, for every positive integer $`b`$,

```math
t_b=m+1-\min(m,b)\ \ge1,\qquad b\,t_b\ge m. \tag{1}
```

If $`k=1`$, the zero columns have marks in $`J`$ and lie over a field plane. Their mass is at most $`1+\min(m,h)`$, so the interval $`Z_\delta`$ has length above $`t_h`$ by Section 2. Its consecutive integer points give at least $`\min(t_h,d)`$ different $`J`$-cosets contained in $`A`$. All $`d`$ are impossible since they include zero, and $`h t_h\ge m`$ also gives a contradiction. Thus [dimension two](levels.md) is the only remaining projection.
