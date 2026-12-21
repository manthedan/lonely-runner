# A finite estimate for simultaneous divisibility conditions

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

When a list of speeds almost covers the time circle, one can impose many divisibility conditions at once. Earlier [simultaneous restriction results](../tight-divisor/README.md) use a fixed positive allowance for exceptions and permit a slowly growing loss in the divisor. Here we give an explicit finite inequality for the **exact** multiples. Its error is small when each individual prime power is absent from few speeds. The proof also works on tori of arbitrary dimension and gives a bound for common denominators of rational rows.

## 1. The estimate for speeds

Let $`N\ge6`$ and let $`V`$ be a list of at most $`N`$ positive integer speeds. With time uniform modulo one put

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V).
```

For a positive integer $`Q`$ write $`V_0=\{v\in V:Q\mid v\}`$ and $`s=p_N(V_0)`$. Define

```math
b=\frac{|V\setminus V_0|}{N},\qquad
\delta=\max_{p\mid Q}\frac{\#\{v\in V:p^{\nu_p(Q)}\nmid v\}}{N}
```

where the maximum runs over primes and is zero for $`Q=1`$.

**Theorem 1.** For every such list and divisor,

```math
\boxed{\displaystyle
  p_N(V)\ \ge\ s\,2^{-4b/s}-8(\log 2)\, b\delta.} \tag{1}
```

Use zero for the first term when $`s=0`$. All logarithms are natural. There is no restriction on the numbers of prime factors or the sizes of the speeds. If $`p_N(V)\to0`$ and $`\delta\to0`$, the exact multiples of $`Q`$ therefore still almost cover, with the original $`N`$.

In fact for each nonmultiple $`v`$ one may use the smallest individual exception fraction among prime powers of $`Q`$ which fail on $`v`$. In the error term replace $`b\delta`$ by the sum of these fractions divided by $`N`$. The [more precise statement](#2-weighted-intervals-and-finite-torus-quotients) below allows weights and arbitrary prime orders. The exponential base can be improved when the failed prime powers are large.

As a direct finite consequence choose $`0<\eta<1`$. If

```math
p_N(V)+8(\log 2)\,b\delta < \eta\,2^{-4b/\eta},
```

then the exact multiples miss less than $`\eta`$ in measure. This follows by monotonicity in $`s`$.

## 2. Weighted intervals and finite torus quotients

Let $`t`$ be Haar uniform on $`\mathbb T^d=\mathbb R^d/\mathbb Z^d`$, $`d\ge1`$. Use a finite family of nonzero integral rows $`v`$. The rows may be indexed with repetitions. At each row require avoidance of the hit

```math
A_v=\{N(vt-n)\in I_v\text{ for some }n\in\mathbb Z\}
```

where $`I_v`$ is an interval of positive length $`\ell_v`$ contained in $`[-R_v,R_v]`$ with $`R_v\le N/6`$. Null intervals can be omitted. Fix a finite subgroup $`K`$ of $`\mathbb T^d`$ and write

```math
q_v=|\{v z\bmod1:z\in K\}|.
```

Use $`V_0`$ for the rows with $`q_v=1`$, and $`V_1`$ for the others. Let $`P_v=\Pr(A_v\mid t\bmod K)`$ be the conditional hit probability on a translate of $`K`$.

Order the distinct primes of $`|K|`$ as $`p_1,\ldots,p_k`$. For $`v\in V_1`$ let $`o(v)`$ be the **first** index $`j`$ with $`p_j\mid q_v`$. Put

```math
\begin{gathered}
G_j=\{v\in V_1:o(v)=j\},\qquad
D_v=p_{o(v)}^{\nu_{p_{o(v)}}(q_v)},\\
\rho_v=\frac{\lceil D_v\ell_v/N\rceil}{D_v},\qquad
c_v=\frac{-\log(1-\rho_v)}{\rho_v}.
\end{gathered}
```

Since $`\ell_v/N\le1/3`$ and $`D_v\ge2`$, we have $`\rho_v\le1/2`$ and $`1\le c_v\le 2\log 2`$. Set

```math
\mathcal E=\frac4{N^2}
\sum_{j=1}^k\left(
  \sum_{\{v,w\}\subset G_j} R_v R_w
  +\sum_{v\in G_j}\sum_{\substack{o(w)<j\\p_j\mid q_w}}
c_w R_v R_w\right). \tag{2}
```

The first sum is over unordered pairs of distinct indices.

**Theorem 2.** For every test $`0\le f\le1`$ measurable on the quotient by $`K`$,

```math
\mathbb E\left[f\prod_{v\in V_1}\mathbf1_{A_v^c}\right]
\ \ge\ \mathbb E\left[f\exp\left(-\sum_{v\in V_1}c_v P_v\right)\right]
  -\mathcal E. \tag{3}
```

Thus, writing $`s`$ for the probability of avoiding $`V_0`$ and $`p`$ for that of avoiding the entire family, one has

```math
p\ge s\exp\left(-\frac{\sum_{v\in V_1} c_v\ell_v}{Ns}\right)
  -\mathcal E \tag{4}
```

with the same convention at zero. Use (3) with $`f`$ the indicator of avoiding $`V_0`$, apply Jensen on this event and use $`\mathbb E P_v=\ell_v/N`$. The latter follows from uniformity of the individual phase.

For Theorem 1 take $`d=1`$, $`I_v=[-1,1]`$, and $`K`$ the subgroup of order $`Q`$. Then $`q_v=Q/\gcd(Q,v)`$. At any index $`j`$ each row of $`G_j`$ has at most $`\delta N`$ partners in the two sums together, counting an internal unordered pair just once. This gives (1). For the refinement simply order primes by increasing number of exceptions.

## 3. Projected centers

We prove (3). For a subgroup $`H\subseteq K`$ write $`q(v,H)`$ for the order of the image of $`H`$ under $`v`$, with the same meaning as $`q_v`$ for $`K`$. The variable $`t\bmod H`$ is parametrized by $`x=M t\bmod1`$ for a nonsingular integral matrix $`M`$ with kernel $`H`$ on the torus. Indeed the inverse image of $`H`$ in $`\mathbb R^d`$ is a full lattice containing $`\mathbb Z^d`$, and $`M`$ is the inverse of a basis matrix of that lattice. Then $`x`$ is uniform and one can write $`t=M^{-1}(x+z)`$ modulo one, with $`z`$ uniform in $`\mathbb Z^d/M\mathbb Z^d`$.

For a row $`v`$ let $`q=q(v,H)`$ and $`w=q v M^{-1}`$. This is an integral row since $`q`$ is the least positive integer clearing $`v M^{-1}`$. In particular the gcd of the entries of $`w`$ and $`q`$ is one. Conditional on $`x`$ the event $`A_v`$ is given by

```math
N(w x-m)\in q I_v,\qquad w z\equiv-m\pmod q. \tag{5}
```

Take all integers $`m`$ satisfying the interval condition, using any fixed lift of $`x`$. The congruence events are disjoint since $`q\ell_v/N<q`$, and each has probability $`1/q`$. Multiple such integers at one row are permitted.

Call two entries $`(w,m)`$ and $`(w',m')`$ of (5) at the same $`x`$ coincident if these extended rows are proportional over $`\mathbb Q`$. This is unchanged under changing the lift of $`x`$. At a prime dividing both moduli, the two corresponding prime power conditions are nested for coincident entries. Indeed the rational factor of proportionality has numerator and denominator prime to $`p`$ by primitivity at $`p`$. Thus the congruence at the higher power implies the other. The primary components of the finite group of lifts are independent, and the probability of the component condition at $`p^a\Vert q`$ is $`p^{-a}`$.

For any two rows $`v,v'`$ the expected sum of $`1/(q q')`$ over **noncoincident** pairs of entries in (5) is at most

```math
\frac{4 R_v R_{v'}}{N^2}. \tag{6}
```

Here both rows are projected with the same $`H`$ and $`M`$. If $`w,w'`$ are independent then $`w x,w'x`$ are independent uniform phases, so averaging the two counts separately gives this bound. Otherwise write $`w=a u,\ w'=b u`$ with $`u`$ primitive integral and $`a,b`$ signed nonzero integers. Then $`u x`$ is uniform modulo one. Enlarge the two error windows to the centered ones and let $`F(z)`$ be the length of the intersection of intervals of radii

```math
q R_v/(N|a|),\qquad q' R_{v'}/(N|b|)
```

with their centers separated by $`z`$. Put $`g=\gcd(a,b)`$. For each value $`b m-a m'=g k`$ there are $`g`$ classes of solutions modulo translation by $`(a,b)`$. Integrating the counts over one period and summing over the translates unfolds each to the real line. The expected count of pairs with $`k\ne0`$ is therefore at most

```math
g\sum_{k\ne0} F\left(\frac{gk}{|ab|}\right)
  \le |ab|\int_{\mathbb R}F(z)\,dz
  =\frac{4 q q' R_v R_{v'}}{N^2}.
```

The inequality uses evenness and monotonicity on the positive half-line. Dividing by $`q q'`$ proves (6), also for projected intervals longer than a period.

## 4. Exposing one prime at a time

Let $`H_j`$ be the sum of the primary components of $`K`$ at $`p_1,\ldots,p_j`$, and $`H_0=\{0\}`$. Start with $`t\bmod H_k`$. In decreasing order of $`j`$ reveal $`t\bmod H_{j-1}`$ given $`t\bmod H_j`$. At step $`j`$, the conditioning variable is a translate of $`H_j`$ and the new information is its $`p_j`$ component. Rows of $`G_j`$ become decided. For $`v\in G_j`$, $`q(v,H_j)=D_v`$, and by counting the integers $`m`$ in (5) its conditional probability is at most $`\rho_v`$ almost surely. If the interval length is an integer in the projected coordinates, two endpoints can both be integers only on a null set.

Write $`P_v^{(j)}=\Pr(A_v\mid t\bmod H_j)`$ and use the potential

```math
F_j=f\,\mathbf1_{\{\text{no hit with }o(v)>j\}}\,
\exp\left(-\sum_{o(v)\le j}c_v P_v^{(j)}\right). \tag{7}
```

All sums and conditions in (7) concern $`V_1`$. At a fixed step condition on $`t\bmod H_j`$ and use (5) on this quotient throughout the step. Put

```math
C=\sum_{v\in G_j} c_v P_v^{(j)},\qquad
S=\sum_{o(w)<j}c_w P_w^{(j)},\qquad
S'=\sum_{o(w)<j}c_w P_w^{(j-1)}.
```

Use $`\mathbb E_j`$ for expectation over the new information and $`B`$ for the union of the events decided at the step. We have $`\mathbb E_j S'=S`$. Write $`r=\Pr_j(B)`$.

For each coincident class of entries at rows of $`G_j`$ choose one of its largest congruence sets. It contains the others by nesting. Write $`r_v`$ for the sum of the masses of the chosen sets at row $`v`$. They are disjoint within a row, so $`r_v\le P_v^{(j)}`$. Since $`-\log(1-u)/u`$ is increasing for $`0<u<1`$,

```math
e^{-C}\le\prod_{v\in G_j}(1-P_v^{(j)})
  \le\prod_{v\in G_j}(1-r_v)
  \le 1-r+\sum_{\{v,w\}\subset G_j} r_v r_w. \tag{8}
```

For the last inequality use the second-order union bound for independent events of probabilities $`r_v`$ and $`r\le\sum_v r_v`$. Each product in the last sum is bounded by the noncoincident sum in (6) for that pair before averaging over the quotient.

For a row $`w`$ with $`o(w)<j`$ the new information leaves its probability unchanged if $`p_j\nmid q_w`$. Otherwise consider one of its entries in (5), of probability $`u=1/q(w,H_j)`$. Its mass on $`B`$ is at least $`u`$ times the mass of the chosen set coincident with it, if there is one. Indeed nesting gives this inequality on the present prime and all components at other primes are independent. Thus $`u r`$ exceeds its mass on $`B`$ by at most $`u`$ times the sum of the masses of all **noncoincident** chosen sets. Summing over the entries of $`w`$ bounds

```math
P_w^{(j)} r-\mathbb E_j[\mathbf1_B P_w^{(j-1)}] \tag{9}
```

by the noncoincident products before averaging, summed over $`v\in G_j`$ against $`w`$.

Apply the tangent inequality for the exponential at $`S`$. We obtain

```math
\begin{aligned}
  \mathbb E_j[\mathbf1_{B^c} e^{-S'}]
  &\ge e^{-S}\left(1-r-\mathbb E_j[\mathbf1_{B^c}(S'-S)]\right)\\
  &=e^{-S}\left(1-r-\sum_{o(w)<j}c_w
    (P_w^{(j)}r-\mathbb E_j[\mathbf1_B P_w^{(j-1)}])\right).
\end{aligned}
```

Insert (8) and the bounds on (9). The main term is $`e^{-C-S}`$. All errors are bounded by nonnegative sums of noncoincident products. Multiply by the common prefactor in (7), at most one, and integrate, using (6) on each error. This gives $`\mathbb E F_{j-1}\ge\mathbb E F_j`$ minus exactly the $`j`$th allowance of (2). Summing from $`k`$ to one proves (3). No conditional lower bound for the probability of surviving an individual step is needed.

## 5. A common denominator

Fix $`N\ge6`$. Suppose that $`b_i\in\mathbb Q^d`$ are nonzero rows, at most $`N`$ of them, with individual denominators $`d_i\le D`$. For their avoidance probability use the integral rows $`M b_i`$ on the torus, where $`M`$ is any common multiple of the denominators. The probability is independent of $`M`$ by invariance under integer dilation. Use all intervals $`[-1,1]`$ and write $`p`$ for the resulting miss.

**Corollary.** For every $`0<\theta<1`$ there is an integer $`L\le D^{1/\theta}`$ such that the list of integral rows $`L b_i`$ on the indices $`d_i\mid L`$ has miss $`s`$ satisfying

```math
s\,2^{-4/s}\le p+8(\log2)\theta. \tag{10}
```

In fact $`D^{1/\theta}`$ may be replaced by $`\exp(\sum_i\log(d_i)/(\theta N))`$.

For each prime $`p_0\mid M`$ take $`e_{p_0}`$ maximal with $`p_0^{e_{p_0}}`$ dividing at least $`\theta N`$ of the denominators, or zero if no positive exponent qualifies. Put $`L=\prod_{p_0\mid M}p_0^{e_{p_0}}`$. Then $`L\mid M`$ and

```math
\theta N\log L\le\sum_i\log d_i\le N\log D.
```

Apply Theorem 2 to $`M b_i`$ with $`K`$ the kernel of scalar multiplication by $`M/L`$ on the torus. Then $`q_i=d_i/\gcd(d_i,L)`$. At each prime fewer than $`\theta N`$ indices have that prime in $`q_i`$. Thus the proof of (1) gives (10), and rescaling the retained list by $`L/M`$ does not change the miss.

For instance if $`D=N^{o(1)}`$ and $`p\to0`$, a list with a single denominator $`L=N^{o(1)}`$ still almost covers. Take $`\theta=\sqrt{\log(eD)/\log N}`$ for large $`N`$. This conclusion holds even when the original least common multiple exceeds every fixed power of $`N`$.

In dimension one the same argument applies directly to value denominators $`d_v=g/\gcd(v,g)`$ at any positive integer $`g`$ by taking $`b_v=v/g`$ and $`M=g`$. It gives an almost-covering sublist of multiples of $`g/L`$ with subpower $`L`$ whenever every $`d_v`$ is subpower and the original list almost covers.

## 6. Finite checks

Run `python3 -IB check_digits.py` in this directory with Python 3.10 or later. The [arithmetic checks](check_digits.py) use exact integers and fractions. They enumerate lifts on 1,470 scalar cells and 432 examples in dimensions two and three, including 835 nested coincidences and 4,261 lists with multiple active residues at a row. They test (8) and (9) on the finite lift laws and verify 2,082 integrated charges using the full scalar partitions.

For a further test of (4), the script replaces the future-row coefficients in (2) by the upper bound $`7/5`$ and leaves the exponent in (4) unchanged. Raising to common integral powers gives 126 nontrivial exact rational comparisons. The other 66 cases already follow from the error allowance. The general argument uses (6) and the conditional tangent inequality of §4.
