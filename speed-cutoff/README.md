# A subexponential speed bound for a first Lonely Runner obstruction

**AI-assisted preprint for independent review, 17 December 2026.** Count the observer in $`N`$. If the conjecture holds at smaller sizes, then every failure or equality case with $`N`$ runners has, after division by the common factor, largest speed at most

```math
\exp\!\big(O((N\log N)^{2/3})\big).
```

There is also a bound for lists of arbitrarily high speeds. Whenever strict success occurs, it occupies at least $`\exp(-O((N\log N)^{2/3}))`$ of the time circle under the same smaller-case assumption. The proof uses the [polynomial majority theorem](../polynomial-height/) at a single fixed tolerance.

The conclusion is asymptotic. We give no numerical value for the absolute constants. The exponent describes the **speed cutoff**. Enumerating all lists through that cutoff is still expensive. The proof does not establish the Lonely Runner Conjecture.

## 1. The results

Let $`V`$ be a set of $`n`$ distinct positive integers. Use

```math
M(V)=\max_{t\in\mathbb R/\mathbb Z}\min_{v\in V}\|vt\|,\qquad
D_r(V)=\{t:\|vt\|>r\text{ for every }v\in V\},\qquad
R(V)=\frac{\max V}{\gcd V}.
```

Here $`\|\cdot\|`$ denotes distance to the nearest integer. Measure on the circle has total mass one. Call a list primitive if its gcd is one. All three quantities $`M,|D_r|,R`$ are unchanged on dividing out the gcd. The ordinary conjecture asks for $`M(V)\ge1/(n+1)`$.

**Theorem 1.** Put $`L_N=(N\log N)^{2/3}`$. There are absolute $`C,N_0`$ such that for every integer $`N\ge N_0`$ and every $`V`$ of size $`N-1`$, at least one of the following holds.

1. $`|D_{1/N}(V)|\ge \exp(-C L_N)`$.
2. $`R(V)\le\exp(C L_N)`$ and $`M(V)\le 1/N`$.
3. There is a primitive set $`W`$ of exactly $`N-2`$ speeds with $`\max W\le\exp(C L_N)`$ and

```math
M(W)<1/N+3/(4N^2)<1/(N-1).
```

The first two alternatives are mutually exclusive. When the first fails, one can satisfy either 2 or 3 with a bounded list containing a common rescaling of more than $`0.51N`$ members of $`V`$ whose normalized maximum is polynomial in $`N`$.

**Consequences.** Assume the ordinary conjecture for $`N-2`$ positive speeds, or just exclude the bounded exceptions in item 3. Then every primitive list of $`N-1`$ speeds with $`M\le1/N`$ is within the speed cutoff. The measure bound holds whenever $`M>1/N`$. For the same $`N`$ one also has

```math
M(V)=1/N\quad\text{or}\quad |M(V)-1/N|\ge \exp(-O(L_N)).
```

Indeed each of $`n`$ test bands loses measure $`2(M-1/N)`$ as the radius decreases from $`M`$ to $`1/N`$ in the strict success case. The union covered everything at $`M`$. Below the threshold use rationality of the maximum with denominator at most $`2R(V)`$, proved in §2. For any $`n\le N-2`$, the smaller-case assumption gives

```math
|D_{1/N+1/(2N^2)}(V)|\ge\exp(-O(L_N)).
```

The proof of this last statement also works if only the bounded exceptions in item 3 are excluded.

For comparison, [Malikiosis, Santos and Schymura, Theorem A](https://arxiv.org/pdf/2411.06903#page=3) give an explicit criterion using a sum of gcds, which in particular bounds the largest primitive speed of a first counterexample by $`\binom N2^{N-2}`$. [Giri and Kravitz, §7](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/structure-of-lonely-runner-spectra/6C8CF8635B7AD8470B1A0104914BA041) also discuss finiteness of tight instances under the preceding case. The bounds here use the common start and concern ordinary integer speeds.

**Proof strategy.** A majority of normalized polynomial height can still carry a huge common divisor. We first show how either to control this divisor or to reduce to a shorter list. At small primes one shorter list supplies separation at many valuation levels. At intermediate primes we change the distribution of the first digits, then avoid events depending on a few primes and estimate the remaining events on conditional grids. For real sizes we average small translations over an interval of scales. Each reduction preserves a quantified fraction of the success measure. This lets us iterate even when the speeds remaining on the shorter list have no known upper bound.

## 2. A descent with a specified majority

Fix $`0<\gamma<1/2`$, assume $`N`$ sufficiently large in terms of $`\gamma`$, and put

```math
r_n=\frac1N+\frac{\mathbf1_{n\le N-2}}{2N^2}+\frac{N-1-n}{4N^3},
  \qquad P(V)=|D_{r_n}(V)|.
```

For $`1\le n\le N-1`$ one has $`1/N\le r_n<1/N+3/(4N^2)`$, and $`r_{n'}-r_n\ge1/(4N^3)`$ for $`n'<n`$. Take a specified $`U\subseteq V`$ with $`j=|U|\ge(1/2+\gamma)N`$ and write $`H=R(U)`$. After normalizing $`V`$ put $`G=\gcd U`$.

**Descent lemma.** Choose any $`X`$ with

```math
\max(X_0(\gamma),n-j)\le X\le N,\qquad F=(X\log X)^{1/3}.
```

For suitable constants $`A_\gamma,B_\gamma`$ at least one of the following conclusions holds.

**Height.** Both bounds

```math
\log G\le A_\gamma F^2,\qquad
\log(\max V/\max U)\le A_\gamma\sqrt X\log N \tag{1}
```

hold for the primitive list.

**Reduction.** For some integer $`m\ge1`$ there is a set $`W`$ of $`n'\le n-m/2`$ distinct positive integers, containing a common rescaling of $`U`$, with

```math
P(V)\ge\exp(-B_\gamma m/F) P(W). \tag{2}
```

Here and below a common rescaling uses one positive rational factor. The lemma involves no assumption on smaller instances. The parameter $`m`$ counts the speeds set aside at a step. We will sometimes add auxiliary speeds to the retained ones. We count all additions with an upper bound before deleting any duplicates.

### Iteration

Keep $`X`$ fixed and iterate (2) until (1) holds, normalizing at each stage. There are finitely many steps because the length strictly decreases. The rescaled $`U`$ still has normalized height $`H`$ and the sum of the successive values of $`m`$ is at most $`2(n-j)`$. Thus a primitive final set $`W`$ of size $`k\le n`$ satisfies

```math
\max W\le H\exp\!\big(A_\gamma(F^2+\sqrt X\log N)\big),\qquad
P(V)\ge \exp(-2B_\gamma X/F) P(W). \tag{3}
```

If $`P(W)>0`$ then, writing $`R=\max W`$,

```math
P(W)\ge 1/(4N^3R^2). \tag{4}
```

In fact the pointwise minimum of the distances is continuous and piecewise affine with nonzero integral slopes of magnitude at most $`R`$ and integral intercepts. A maximum occurs where pieces of opposite slopes meet, possibly at a peak of one speed. Both the time and value there have denominator at most $`2R`$. Since $`4N^3r_k`$ is integral, a positive excess is at least $`1/(8N^3R)`$. The function is $`R`$-Lipschitz, proving (4) on an interval about a maximum.

### Deduction of Theorem 1

Use the [majority theorem, Theorem 1](../polynomial-height/) with a fixed tolerance, say $`1/2`$. If $`|D_{1/N}(V)|`$ is at least the resulting constant $`c>0`$, then $`P(V)\ge c-O(1/N)`$ by the union bound for the change in radius. Otherwise we have a specified $`U`$ as above with $`\gamma=1/100`$ and $`H\le N^{C_0}`$ for an absolute constant $`C_0`$. Apply (3) with $`X=N`$. Positive terminal measure gives $`P(V)\ge\exp(-O(L_N))`$ by (4). Otherwise $`M(W)\le r_k`$. If $`k=N-1`$ there was no descent, and the original list after normalization satisfies item 2. If $`k\le N-2`$, pad $`W`$ to size $`N-2`$ with missing integers from $`[1,N]`$. The maximum clearance can only decrease, and the gcd remains one. This gives item 3, and also proves the stated application at all shorter lengths.

The same proof makes the dependence on the number of remaining speeds more precise. In a primitive list with $`n=N-1`$, $`M(V)\le1/N`$ and no preceding-case failure, (2) is impossible. Consequently (1) holds with $`X=\max(X_0,n-j)`$. For a divisor $`G_0`$ of at least $`(1/2+\gamma)N`$ speeds, take $`U`$ to consist of all its multiples in the list. If $`X_1`$ speeds are not divisible by $`G_0`$ and $`X_1\ge1`$, this gives

```math
\log G_0\ll_\gamma (X_1\log(2X_1))^{2/3}. \tag{5}
```

For $`X_1=0`$ the divisor is one.

We prove the descent lemma in §§3–7. Assume (2) is unavailable, with $`B_\gamma`$ chosen large enough for all the arguments below. All implicit constants can depend on $`\gamma`$. Throughout, $`X_0`$ can be increased in terms of $`\gamma`$ alone.

## 3. Shorter lists and grids

In each step we set aside $`1\le m\le n-j`$ speeds. In particular

```math
m\le X,\qquad m<(1/2-\gamma)N,\qquad 2mr_n\le1-3\gamma/2
```

for sufficiently large $`N`$. We need a list $`W`$ preserving a rescaling of $`U`$, with at most $`m/2`$ additions to the $`n-m`$ retained speeds, possibly after division of the latter by a common integer.

Two randomizations of $`x\in[0,1)`$ will be useful. We can translate $`x`$ by a shift independent of $`x`$. We can also use $`(x+J)/q`$ with $`J`$ uniform modulo $`q`$. Both give uniform time when $`x`$ is uniform. Thus (2) follows if for every $`x\in D_{r_{n'}}(W)`$ the probability of avoiding the closed bands of $`V`$ at radius $`r_n`$ is at least $`\exp(-B_\gamma m/F)`$, under one such randomization fixed for the list. When $`m\ge F`$ any fixed positive lower bound depending on $`\gamma`$ suffices. We will also use modified laws at a fixed $`x`$, always comparing back to the original law. If $`D_{r_{n'}}(W)`$ is empty, (2) holds automatically.

To separate a set of $`s`$ positive integer labels, add the labels themselves and the sums and positive absolute differences of all unordered pairs of distinct labels. This costs at most $`s^2`$ tests. At every such $`x`$ the distances to the nearest integer of the label phases are separated from zero and from each other by more than $`r_{n'}`$. Indeed by choosing the signs of the centered phases their difference in distance is the distance for one of the pair tests. For several sets we can impose this separately within each, adding their squared costs.

### Divisors of the majority

For $`1<q\mid G`$ define

```math
B_v=q/\gcd(q,v),\qquad a_v=B_v v/q,\qquad m=\#\{v:B_v>1\}.
```

Here $`m\ge1`$ by primitivity, and the retained speeds in $`W`$ are $`v/q`$ for $`B_v=1`$, except when using unscaled translations in §4. All these retained speeds pass the test after lifting. Each other speed, called an outsider at $`q`$, gives phase $`a_v(x+J)/B_v`$, with $`\gcd(a_v,B_v)=1`$.

In the uniform law the coordinates of $`J`$ at the different prime powers of $`q`$ are independent. For a set of primes, conditional on all other coordinates, each phase lies on a uniform translated grid whose order is the product of the corresponding prime powers of $`B_v`$. Fixing also the first digit modulo each of those primes reduces every positive exponent in this product by one. These assertions follow by taking the image of the subgroup of allowed differences of $`J`$. A uniform grid of order $`h`$ hits a closed arc of length $`2r_n`$ with probability at most $`2r_n+1/h`$.

Fix a constant $`C>1`$ so large that

```math
m(2r_n+1/(CX))\le1-\gamma.
```

At every $`q`$ there must be an outsider with $`B_v\le CX`$. Otherwise take the retained speeds alone and lift. For $`m\ge F`$ success has probability at least $`\gamma`$, and for $`m<F`$ the total hit probability is $`O_\gamma(m/X)`$, so success has probability at least $`\exp(-O_\gamma(m/X))`$ on choosing $`X_0`$ large. Both give (2). Hence we can always divide $`q`$ by some $`1<B_v\le CX`$. This reduces $`m`$ by at least one and costs $`O_\gamma(\log X)`$ in $`\log q`$. We call this the elementary move.

## 4. The small primes

Write $`\nu_p`$ for the valuation at a prime $`p`$. For $`p\mid G`$ with $`p\le\sqrt F`$ put $`e=\nu_p(G)`$ and

```math
T=10X/\gamma,\qquad b=\lceil\log_p T\rceil,\qquad
L=\lceil10b/\gamma\rceil.
```

Consider $`q=p^a`$ with $`L\le a\le e`$, and $`m\ge F`$. We claim that

```math
d=\#\{v:a-L-b\le\nu_p(v)<a\}>c_\gamma\sqrt m/b \tag{6}
```

for some small $`c_\gamma>0`$.

Otherwise retain the **unscaled** multiples of $`q`$. Separate the labels $`p^k v`$ for $`0\le k\le b`$ and all $`d`$ speeds in this window as a single set. The cost is at most $`(b+1)^2 d^2\le m/2`$. For $`x`$ passing these tests choose $`r`$ uniformly among the $`L`$ integers $`a-L<r\le a`$ and translate by $`J/p^r`$ with $`J`$ uniform among the units modulo $`p^r`$.

All multiples of $`p^r`$ pass, since they were retained or included among the labels. For every other speed put $`h=p^{r-\nu_p(v)}`$. Its increment is uniform on fractions of exact denominator $`h`$. A closed arc of length $`2r_n`$ contains at most $`2hr_n+1`$ points of the full grid and at least $`2hr_n/p-1`$ of the subgrid of order $`h/p`$. Subtracting and dividing by $`h-h/p`$ gives a hit probability at most $`2r_n+4/h`$.

At each $`r`$ the sum for $`h>T`$ is at most $`2mr_n+4X/T<1-\gamma`$. Those with $`N/4\le h\le T`$ belong to the window and cost $`O(d/N)`$, which is at most $`\gamma/4`$ for large $`N`$. Consider the remaining $`h`$, with $`1<h<N/4`$ and $`h\le T`$. They also come from the window. A hit requires $`\|hvx\|\le hr_n<1/2`$. It specifies a single residue for $`J`$ modulo $`h`$, by reducing the nearest integer to $`hvx`$ plus $`(v/p^{\nu_p(v)})J`$ modulo $`h`$. Hence it costs at most $`2/h`$.

For **fixed** $`h`$ the labels $`hv`$ are distinct across all the pairs of levels and speeds under consideration. Their valuation at $`p`$ is $`r`$, and at given $`r,h`$ the label determines $`v`$. They belong to the separated set. Thus at most $`h`$ such labels have distances at most $`h r_n`$. Their summed probability over all levels at this $`h`$ is at most two. There are at most $`b`$ possible $`h`$, so after averaging the levels this last contribution is at most $`2b/L\le\gamma/5`$. We obtain a success probability at least $`\gamma/2`$, contradicting the assumed failure of (2). This proves (6).

Descend from $`a=e`$ by disjoint blocks of $`L+b`$ levels. In a full block with $`m\ge F`$ the decline in $`m`$ is exactly $`d`$, so the decline in $`\sqrt m`$ is at least $`d/(2\sqrt m)\gg_\gamma1/b`$. Each block, including any partial last block, costs $`O_\gamma(\log X)`$. When $`m<F`$ use the elementary move to finish. This gives

```math
e\log p\ll_\gamma \sqrt X\,(\log X)^2/\log p+F\log X.
```

We use $`\pi(y)\ll y/\log y`$ and $`\sum_{p\le y}1/\log p\ll y/(\log y)^2`$ for $`y\ge3`$. For the first estimate, primes between $`k`$ and $`2k`$ divide $`\binom{2k}{k}\le4^k`$, and one sums dyadically, treating primes below $`\sqrt y`$ trivially. The second follows by the same split. Summing the cost over $`p\le\sqrt F`$ gives $`O_\gamma(\sqrt{XF}+F^{3/2})=O_\gamma(F^2)`$.

## 5. Simultaneous lifting

We now consider divisors $`q`$ supported on primes above $`\sqrt F`$. Call a denominator small if $`1<B_v\le CX`$, and large if $`B_v>CX`$. Each small denominator has at most six prime factors counted with multiplicity. In any large one we can choose at most seven full prime powers whose product reaches $`CX`$. Indeed $`(\sqrt F)^7>CX`$ for large $`X_0`$.

### Conditioning on small events

Use any product law on the prime-power coordinates. Each small bad event depends on at most six coordinates. Suppose at most $`s`$ events involve each coordinate, and every event has probability at most $`z/2`$, where $`0<z<1/2`$ and $`\exp(12sz)<2`$. Avoiding any subset has positive probability, and after doing so each remaining event has probability at most $`z`$.

For the induction, positivity of $`k`$ avoidances follows by imposing them successively with the bound for fewer avoidances. To bound a remaining event, first impose the avoidances whose events use none of its coordinates. They are jointly independent of the event in question. There are at most $`6s`$ other avoidances. If there are any, each can increase the bound by at most $`(1-z)^{-1}`$ by the induction hypothesis. The total factor is at most $`\exp(12sz)`$ since $`\log(1-z)\ge-2z`$. This proves the induction, including the case of no shared coordinates. In particular, for any set of at most seven primes, after imposing all avoidances disjoint from that set we can impose the rest at a cost factor of at most $`\exp(14sz)`$ in an upper probability bound.

### A band of primes

Take $`\sqrt F\le P\le F`$ and primes in $`(P,2P]`$, cutting off at $`F`$ if necessary. The number of primes is at most

```math
R=D P/\log X
```

for an absolute $`D`$ by the prime count in §4. Increase $`X_0`$ so $`R\ge1`$. In this section $`R`$ is a bound on the prime count. Start $`q`$ at the part of $`G`$ supported on these primes. As long as $`q>1`$, recompute $`m`$ and the $`B_v`$ at the current divisor. Once $`m<RF`$, use elementary moves for the rest of this band.

For $`m\ge RF`$ set $`L=25(3C+1)`$ and choose $`0<\tau<1/10`$ small enough that

```math
e^{28L\tau}<2,\qquad (1-\gamma)e^{28L\tau}<1-\gamma/2.
```

Use

```math
s=\begin{cases}
  \tau P,&m< RP^2,\\
  \tau\min(P^2,\sqrt{m/R}),&m\ge RP^2.
\end{cases}
```

In the second case call a large denominator exceptional if $`B_v/\operatorname{rad}(B_v)<CX`$, where the radical is the product of the distinct prime factors.

At least one of the following moves is possible.

1. Some prime $`p\mid q`$ divides at least $`s`$ small denominators, counted by speeds. Divide $`q`$ by $`p`$.
2. In the second case there are at least $`Rs`$ exceptional speeds. For every $`p\mid q`$, remove $`\min(\nu_p(q),1+\lceil\log_p(CX)\rceil)`$ powers of $`p`$ from $`q`$. This absorbs every exceptional speed, since each of its positive denominator exponents decreases to zero.

To prove this, assume neither move is possible. Use the retained multiples divided by $`q`$ as in §3. For $`m<RP^2`$ add no tests and use uniform $`J`$. For $`m\ge RP^2`$, form at each prime the set

```math
A_p=\{a_v,2a_v:B_v=p\}.
```

Separate these sets individually. The cost is at most $`\sum_p|A_p|^2\le4Rs^2\le m/2`$.

### Preserving first digits

In the second case fix $`x`$ passing all tests. Each $`B_v=p`$ speed capable of a hit has a unique integer $`k_v`$ with $`|a_v x-k_v|\le p r_n`$, and forbids just the digit $`a_v J\equiv-k_v\bmod p`$. We use $`p\le F`$ and $`X\le N`$, so $`p r_n<1/2`$. Retain one representative of each forbidden digit, say $`b`$ of them. Their numerators are distinct. By separation at most $`p/2+1`$ distances can lie in $`(pr_n/2,pr_n]`$. Each of the others supplies a label $`2a_v`$ whose distance is at most $`pr_n`$. These additional labels are distinct, and none equals a retained first label $`a_w`$. Indeed equality would force $`2k_v=k_w`$ and hence the same forbidden digit. Thus

```math
2b-p/2-1\le pr_n/r_{n'}\le p,\qquad b\le 3p/4+1/2.
```

Choose independently a uniform allowed first digit at each prime. There are at least $`p/5`$ choices. Leave all higher digits uniform and independent.

### Estimating the surviving fraction

In either case use the conditioning argument with $`z=2L\tau/s`$, below $`1/2`$ since $`s\ge\tau P`$. With uniform $`J`$ a small event has probability at most $`(3C+1)/P`$, by the grid bound $`2r_n+1/B_v\le(3C+1)/B_v`$. Under the modified law every remaining small denominator has $`l\ge2`$ factors counted with multiplicity. Restricting the first digits costs at most five per distinct prime, so each probability is at most

```math
(3C+1)(5/P)^l\le L/P^2.
```

Both bounds are at most $`z/2`$ in their respective cases. Every prime touches fewer than $`s`$ such events. We can therefore condition on avoiding them all.

For a large nonexceptional denominator, in the modified law first subtract one from each positive exponent. In the uniform law use the original exponents and regard all large denominators as nonexceptional. Choose at most seven of the resulting nontrivial prime powers with product at least $`CX`$. Impose first the small avoidances disjoint from the chosen primes. Fix all outside coordinates and, in the modified law, the chosen first digits. The remaining grid gives probability at most $`2r_n+1/(CX)`$ for this hit at each such configuration. Average, then impose the other avoidances at cost at most $`e^{28L\tau}`$. The sum over at most $`m`$ speeds is below $`1-\gamma/2`$.

For a large exceptional denominator instead take at most seven **full** prime powers reaching $`CX`$. After the disjoint avoidances compare the law on these coordinates to uniformity at a cost of at most $`5^7`$, and apply the same final conditioning bound. Since move 2 failed, the total cost is

```math
O_\gamma(Rs/X)\ \ll_\gamma\ \sqrt{Rm}/X\ \ll_\gamma\ 1/F.
```

The last step uses $`m\le X`$ and $`R\ll F/\log X`$. For sufficiently large $`X_0`$ this is below $`\gamma/4`$.

There are at most $`Rs`$ small events to impose after choosing the digits. Returning to the original uniform law, the probability of strict success at this $`x`$ is at least

```math
(\gamma/4)\,5^{-R}(1-z)^{Rs}\ge\exp(-O_\gamma(R)).
```

The factor $`5^{-R}`$ bounds the cost of requesting the allowed first digits, and may also be used when no restriction was needed. Since $`m\ge RF`$ this gives (2). This contradiction proves that a move is available.

## 6. Counting the cost in the logarithm

For either move divide the loss in $`\log q`$ equally among the small or exceptional speeds used to justify it. Move 1 costs $`O(\log X)`$, and move 2 costs $`O_\gamma(R\log X)`$. Thus each charge is $`O_\gamma((\log X)/s)`$. A speed receives at most seven charges in this band. After its first small charge it has at most five prime factors left in its denominator, and an exceptional charge absorbs it entirely.

Only the outsiders at entry to a range of $`m`$ can pay there. The elementary finish costs $`O_\gamma(RF\log X)`$. For $`m<RP^2`$ the other charges cost $`O_\gamma(RP\log X)`$. For $`Y\le m<2Y`$ with $`m\ge RP^2`$ they cost

```math
O_\gamma\big((Y/P^2+\sqrt{YR})\log X\big).
```

Summing dyadically in $`Y`$ gives a total per band of at most

```math
O_\gamma\big((RF+RP+X/P^2+\sqrt{XR})\log X\big).
```

Now sum over bands with $`P=\sqrt F,2\sqrt F,\ldots`$ through $`F`$. Each term is geometric. At the appropriate end its size is bounded by a constant times $`F^2`$, using $`F^3=X\log X`$ and $`R=DP/\log X`$.

For **all primes above $`F`$ together**, take uniform $`J`$ throughout and use only move 1 with $`s=\tau F`$. If no move is available, the small events meet the same conditioning estimate with $`z=2L\tau/s`$. There are at most $`m`$ of them, so their simultaneous avoidance costs at most a factor $`(1-z)^{-m}`$. After this conditioning the total large-event hit probability is at most $`e^{28L\tau}m(2r_n+1/(CX))`$. It is below $`1-\gamma/2`$, and is $`O_\gamma(m/X)`$ when $`m<F`$. Thus in both ranges the original success probability is at least $`\exp(-O_\gamma(m/F))`$, giving (2). A move must therefore be possible. Each prime used in a move is at most $`CX`$ since it divides a small denominator. With at most six charges per speed this costs $`O_\gamma(X\log X/F)=O_\gamma(F^2)`$ in total.

Together with §4 this proves the first bound in (1).

## 7. Extending the real speed range

Order the speeds as $`v_1<\cdots<v_n`$ and start at the index $`k`$ with $`v_k=\max U`$. Thus every prefix used below contains $`U`$. At $`k<n`$ put $`m=n-k`$.

If $`m<F`$, we have $`v_{k+1}\le N^7v_k`$. Otherwise retain the prefix and translate $`x`$ uniformly in $`[-N^{-4},N^{-4}]/v_k`$. Since the gap of the two radii is at least $`1/(4N^3)`$, the prefix remains good. Each later speed hits with probability $`O(1/N)`$ by counting full periods in its phase interval and at most one further period of hit length. Success then has probability at least $`\exp(-O(m/N))`$, giving (2). Hence these last steps cost $`O(F\log N)`$ in logarithmic growth.

For $`m\ge F`$ fix $`L>3`$ sufficiently large in terms of $`\gamma`$. We claim that

```math
v_k<v\le N^{L+3}v_k
```

contains more than $`\sqrt{m/2}`$ speeds. Otherwise retain the prefix and separate the speeds in this band as one set of labels. The number of additions is at most $`m/2`$. Choose $`h`$ with density $`1/((L-3)h\log N)`$ on $`[N^{-L},N^{-3}]`$, then translate $`x`$ uniformly in $`[-h,h]/(Nv_k)`$. Again the prefix remains good.

Write $`w=v/v_k`$, $`z=N\|vx\|`$ and $`u=Nr_n`$. For a later speed the hit probability at fixed $`h`$ is at most

```math
2r_n+\min(1,u/(wh)),
```

and a hit requires $`wh\ge z-u`$. Indeed the half-length in phase is $`wh/N`$, and a final incomplete period contributes hit length at most $`2r_n`$. For a band speed, $`z-u\ge1/(4N^2)`$, and the $`i`$th smallest $`z`$ is at least $`iu`$ by separation. Integrate the error term on $`wh\ge z-u`$ against $`dh/h`$. For the smallest $`z`$ the integral is at most $`1+\log(4uN^2)`$ by splitting at $`wh=u`$. For $`i\ge2`$ it is at most $`1/(i-1)`$ by integrating from $`(i-1)u`$ to infinity in $`wh`$. Divide their sum by $`(L-3)\log N`$. Speeds above the band each cost $`O(N^{-3})`$ beyond the baseline. Since $`2mr_n\le1-3\gamma/2`$, choosing $`L`$ large gives success probability at least $`\gamma/2`$, which yields (2).

Advancing past a full band reduces $`\sqrt m`$ by at least $`1/(2\sqrt2)`$. There are at most $`O(\sqrt X)`$ such steps, each costing $`O_\gamma(\log N)`$. As $`F\le\sqrt X`$, this proves the other bound in (1) and completes the proof. $`\square`$

## Finite checks

The [checker](check.py) uses exact rational arithmetic to test the unit shifts at several valuation levels, the forbidden first digits, conditional grids, the real interval bounds and the positive-measure estimate at rational maxima. These examples do not certify the asymptotic argument. Run `python3 -IB check.py` in this directory.
