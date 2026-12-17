# Lonely runners near arbitrary dilates of consecutive speeds

**Preprint for independent review, 16 December 2026.** This paper uses $`n`$ for the total number of runners, called $`N`$ in the [bounded-height application](README.md). Section 9 allows a positive proportion of unrestricted exceptions to a translated progression. The [small tests](check_dense.py) cover finite examples. The proof is written mathematics.

## Statement

Write $`n\ge2`$ for the number of runners including the observer at rest. For a positive integer $`g`$ let $`P_g(n)=g\{1,\ldots,n-1\}`$. For a set $`V`$ of $`n-1`$ distinct positive integers write

```math
L(V)=\max_{t\in\mathbb R/\mathbb Z}\min_{v\in V}\|vt\|,\qquad r=|V\setminus P_g(n)|.
```

Here $`\|x\|`$ is the distance to the nearest integer.

**Theorem.** There is an absolute constant $`\alpha>0`$ such that, uniformly for every positive integer $`g`$, if $`r\le\alpha n`$ then $`L(V)\ge 1/n`$. Keep $`r\le\alpha n`$ throughout the theorem. If even one member of $`V`$ is not divisible by $`g`$ then $`L(V)>1/n`$. More precisely, if $`L(V)\le1/n`$, the replacements are exactly

```math
gq\longmapsto gk_q q,\qquad k_q\ge2,\qquad 2k_q(n-q)<n,
```

one for each missing $`gq`$. In that case $`1/(gn)`$ is a lonely time. No upper bound on $`g`$ or the replacement speeds is imposed.

The proof of this theorem is self-contained. After the matching, division by $`g`$ gives an integer list. At this stage one can apply [Alvarez's classification](https://github.com/Gusanidas/lonely-runner-classification/tree/05bdb432f9f07084948ce632e833b5ee309d1049) with $`\alpha`$ further restricted to at most $`1/256`$. The classification gives equality precisely when for every hole $`q`$ and every integer $`F`$ in $`[n-q,k_q(n-q))`$ one has $`\gcd(F,q)>1`$.

**Background.** Alvarez's classification treats $`g=1`$ with unrestricted insertions. It supplies the idea of using intervals following unit fractions at a missing denominator, indexed by inverse residues. [Dumitru and Nacu, Theorem 1.3](https://hexagonmath.org/pdf/2612.01658v1#page=2) treat $`g=1,2`$ and speeds at most $`7n/3`$. Their Theorem 1.2 is a stability result used at the end of this note. Here the extra problem is that after dividing through by $`g`$, the insertions can be arbitrary **rational** numbers. The main tools below are the separation of zero residues from all other residues, a count over the missing denominators, and a sieve excluding all small multipliers at once.

## 1. Setting up a contradiction

If the theorem fails there is a sequence with $`1\le r=o(n)`$, $`n\to\infty`$, $`L(V)\le 1/n`$, and the asserted matching fails. It suffices to rule out such a sequence. The case $`r=0`$ satisfies the conclusion directly. Use template units, dividing every speed by $`g`$. A missing $`q\in[1,n-1]`$ is called a hole. An insertion has value $`w=a/b`$ in lowest terms, $`b\mid g`$. If $`b=1`$ it is an integer at least $`n`$. Write $`s`$ for the number of insertions with $`b>1`$.

For a hole put $`d=n-q`$. If a multiple $`kq`$ with $`k\ge2`$ and $`kd<n/2`$ is among the insertions, call the hole paired, take the least such $`k`$, and put $`Y=kd`$. Otherwise put $`Y=\max(n/2,2d)`$. In either case $`2d\le Y\le2n`$ and $`C=2d/Y\le1`$. Distinct paired holes use distinct insertions since $`kq\in(kn-n/2,kn)`$ identifies $`k`$ and hence $`q`$.

Use the integers

```math
d\le F<n,\qquad F\le 3Y/4,\qquad (F,q)=1.
```

Choose $`0\le p<q`$ with $`pF\equiv -1\pmod q`$, allowing $`p=0`$ for $`q=1`$. All the residues $`p`$ are distinct since $`[d,n)`$ has length $`q`$. For each $`F`$ take the interval

```math
C/2<x<2C/3,
```

and consider all $`g`$ lifts

```math
U=p+jq,\quad 0\le j<g,\qquad t=\frac1g\left(\frac Uq+\frac{x}{qn}\right).
```

In particular $`xF<d`$.

Every retained template speed $`m<n`$ is strictly good. If $`q\nmid m`$, take $`1\le h<q`$ with $`mp\equiv-h\pmod q`$. Then $`m\equiv hF\pmod q`$, and $`hF\ge d`$ forces $`m\le hF`$ since $`m<n=q+d`$. Consequently $`h-mx/n>hq/n\ge q/n`$, and $`q-h+mx/n\ge1>q/n`$. If $`q\mid m`$, necessarily $`m\ge2q`$ and $`q<n/2`$, so $`Y=2d`$ and $`1/2<x<1`$. Now $`1/n<mx/(qn)<1-1/n`$ (use $`m\le n-1`$ and $`x<1`$).

## 2. A bound for nonzero residues

An insertion $`a/b`$ can obstruct a test only if for some integer $`e`$

```math
aU\equiv -e\pmod{bq},\qquad |wx-ne/b|\le q.
```

The cost of the terms with $`e\ne0`$, summed over all tested residues and lifts in $`0<x<C`$ and divided by $`g`$, is at most

```math
6qC/n.\tag{1}
```

Indeed $`h=(a,bq)=(a,q)`$ divides $`e`$, so there are at most $`2b(q+wC)/(nh)`$ nonzero choices. For each choice at most $`hg/b`$ values of $`U`$ in $`[0,gq)`$ solve the congruence, and the length blocked for each is at most $`\min(C,2q/w)`$. Multiply and use $`(q+wC)\min(C,2q/w)\le3qC`$. This estimate also works for any other family of distinct $`p`$ and any positive $`C`$.

## 3. Zero residues and the uniformity in the dilation

The term $`e=0`$ requires $`q\mid a`$ since $`U`$ is a unit modulo $`q`$. Write $`a=lq`$. It also requires $`b\mid U`$ and $`lx\le b`$. For $`b=1`$ this cannot happen because the choice of $`Y`$ ensures $`ld\ge Y`$ for every integer insertion $`lq`$, and $`x>d/Y`$. For $`b>1`$ count the insertion as active at this hole when

```math
q\mid a,\qquad l=a/q,\qquad ld<bY.
```

Any zero obstruction is active. Put $`H(q)=\sum_{\mathrm{active}}1/b`$. Crucially,

```math
\sum_{q\text{ a hole}}H(q)\le 2s.\tag{2}
```

For fixed $`a/b`$, the condition implies $`0<ln-a=ld<2bn`$, allowing at most $`2b`$ values of $`l`$, each determining $`q`$.

For each fixed $`p`$, a fraction at least $`e^{-2H(q)}`$ of the $`g`$ lifts avoid every active divisibility condition $`b\mid U`$. In fact prime powers dividing $`g`$ at primes dividing $`q`$ cannot divide $`U`$. At all other primes dividing $`g`$, the truncated valuations of $`U`$ are independent for uniform $`j`$ by the Chinese remainder theorem. The events $`b\nmid U`$ are decreasing in those valuations, so their intersection has probability at least the product of their probabilities. This elementary positive association follows by induction on the number of coordinates, conditioning on one coordinate and using $`\mathbb E(f(Z)-f(Z'))(h(Z)-h(Z'))\ge0`$ for decreasing $`f,h`$ and independent identically distributed $`Z,Z'`$. Each probability is at least $`1-1/b\ge\exp(-2/b)`$.

Write $`M_q`$ for the number of tested integers $`F`$. If a fraction $`P`$ of lifts is guaranteed to avoid the active conditions for every $`p`$, the absence of strictly lonely times gives, by (1),

```math
P M_q\le 36r q/n.\tag{3}
```

This also applies with other lower bounds for $`P`$.

## 4. Elementary estimates

Let $`f(q)=q/\varphi(q)`$, with $`f(1)=1`$. By inclusion-exclusion the number of integers coprime to $`q`$ in a half-open interval of length $`T`$ is $`T/f(q)+O(2^{\omega(q)})`$, where $`\omega`$ counts distinct primes. The latter error is $`O_\epsilon(n^\epsilon)`$ for $`q\le n`$, by bounding $`2\le p^\epsilon`$ for all but finitely many primes. Also $`f(q)\le 1+\log_2 n`$ by bounding the $`i`$th smallest prime factor below by $`i+1`$ and telescoping.

For every subinterval $`I\subset[1,n]`$,

```math
\sum_{q\in I\cap\mathbb Z} f(q)^2\ll |I|+n^{1/2}.\tag{4}
```

Expand $`f(q)^2=\sum_{m\mid q}c(m)`$ with $`c`$ multiplicative, supported on squarefree integers and $`c(p)=(1-1/p)^{-2}-1\ll1/p`$. Counting multiples bounds the sum by $`\sum_{m\le n}c(m)(|I|/m+1)`$. The Euler product for $`\sum_m c(m)/\sqrt m`$ converges, proving (4).

For an unpaired hole, if $`q\le n/3`$, every $`F\in[d,n)`$ coprime to $`q`$ qualifies, so $`M_q=\varphi(q)`$. Otherwise $`[d,3Y/4)`$ has length at least $`n/8`$ and lies below $`n`$, so, uniformly for large $`n`$,

```math
M_q\gg q/f(q)\quad\text{for every unpaired hole}.\tag{5}
```

For a paired hole the same interval has length at least $`kd/4`$ and lies below $`n`$. Thus

```math
M_q\ge kd/(4f(q))-O(n^{1/4}).\tag{6}
```

## 5. The sparse range

Suppose $`r\le n/(1+\log n)^6`$. For each $`p`$ avoid all primes at most $`n`$ dividing $`g`$ in $`U`$. The fraction of lifts doing so is at least $`\prod_{\ell\le n,\,\ell\text{ prime}}(1-1/\ell)\gg(1+\log n)^{-3}`$. To see this, take $`y=1+1/\log n`$. For primes $`\ell\le n`$ we have $`1/\ell\le e/\ell^y`$ and $`\sum_{\ell\le n}1/\ell^y\le\log(\sum_{j\ge1} j^{-y})\le\log(1+\log n)`$ by expanding the finite Euler product and an integral comparison. Now use $`-\log(1-1/\ell)=1/\ell+O(1/\ell^2)`$ and $`e<3`$. Primes dividing $`q`$ are automatically avoided. Every remaining active denominator is larger than $`n`$, so excluding its divisibility costs at most $`1/n`$ per insertion. We may therefore take $`P\gg1/(1+\log n)^3`$ in (3). By (5) and the bound on $`f`$, an unpaired hole would force $`r\gg n/(1+\log n)^4`$, impossible. All holes are paired, and the matching follows since the counts agree.

## 6. Most insertions have small integer multipliers

It remains to consider $`r>n/(1+\log n)^6`$, still with $`r=o(n)`$. For a fixed $`B>0`$ there are at most $`2r/B`$ holes with $`H(q)>B`$ by (2). For an unpaired hole with $`H(q)\le B`$, equations (3) and (5) imply $`f(q)\gg_B n/r`$. By (4) there are at most $`O_B(r^2/n)=o_B(r)`$ such holes. Letting $`B`$ grow after taking the limit shows that only $`o(r)`$ holes are unpaired. Thus $`s=o(r)`$ by injectivity of the pairing. Applying (2) again, all but $`o(r)`$ holes are paired and have $`H(q)\le1`$. Call these good.

For a good hole, (3) and (6) imply

```math
kd\le A r f(q)\tag{7}
```

for an absolute $`A`$, since $`n^{1/4}=o(r)`$. For every fixed $`K\ge2`$, the number of good holes with $`f(q)>K`$ is $`O(r/K)+o(r)`$, with the implied constant independent of $`K`$. Indeed split the values into $`2^jK<f(q)\le 2^{j+1}K`$. By (7) the possible $`q`$ lie in an interval of length $`\le A r 2^{j+1}K`$ ending at $`n`$. Apply (4), divide by $`(2^jK)^2`$ and sum.

Similarly, if $`k>K`$ then $`d\le A r f(q)/K`$ by (7). Split into $`2^j\le f(q)<2^{j+1}`$ and use (4) on intervals of length $`A r 2^{j+1}/K`$. The sum is $`O(r/K)+O(\sqrt n)`$. By injectivity, all but $`O(r/K)+o(r)`$ insertions are the choices paired to good holes, with

```math
w=k'(n-d'),\qquad k',d'\in\mathbb Z,\qquad 2\le k'\le K,\qquad d'\ge1,\qquad k'd'\le AKr.\tag{8}
```

## 7. A final inverse-residue sieve

Choose a good hole $`q=n-d`$ with $`d\ge r/2`$ and $`f(q)\le B_0`$ for an absolute constant $`B_0`$. Such a choice is possible by the tail bound on $`f`$ above, taking $`B_0`$ large and observing that fewer than $`r/2`$ holes have $`d<r/2`$. Thus $`d\ll r`$ and $`q>3n/4`$. Fix a large integer $`K`$ independently of $`n`$. Use instead

```math
d<F<5d/4,\quad (F,q\prod_{p\le K}p)=1,\qquad 2/3<x<3/4,
```

where the product is over primes. As before $`pF\equiv -1\pmod q`$ determines distinct residues, and $`xF<d`$ keeps all retained speeds strictly good. By inclusion-exclusion the number of choices is

```math
\gg r\prod_{p\le K}(1-1/p) - O_K(n^{1/4})\gg r/\sqrt K
```

for sufficiently large $`n`$ depending on $`K`$, with absolute implied constants in the lower bounds. The last product estimate follows even by including all odd integers $`m\ge3`$ up to $`K`$ alongside 2, since $`\sum_{3\le m\le K,\,m\text{ odd}}1/m=(\log K)/2+O(1)`$ and $`\sum_{m\ge3}1/m^2<\infty`$.

No insertion in (8) can obstruct any of these tests. If it did there would be an integer $`e`$ satisfying

```math
w\equiv eF\pmod q,\qquad |wx-ne|\le q.
```

For fixed $`K`$, $`w/n=k'+o(1)`$ uniformly, so $`1\le e\le K+1`$. The congruence becomes

```math
k'(d-d')\equiv eF\pmod q.
```

Both sides are $`O_K(r)=o(n)`$ and $`q\sim n`$, so equality holds. Since $`F>d`$ and $`d'>0`$, it forces $`0<e<k'`$, contradicting $`k'\mid eF`$ and $`(k',F)=1`$.

For each residue the fraction at least $`e^{-2}`$ of lifts from section 3 still avoids all zero obstructions since $`x>1/2\ge d/Y`$. Consequently the exceptional insertions outside (8) must cover normalized length $`\gg r/\sqrt K`$. By (1) with $`C=1`$ their combined cost is $`O(r/K)+o_K(r)`$. Taking $`K`$ sufficiently large and then $`n`$ sufficiently large yields a contradiction.

This proves the matching theorem. Finally $`k_q q=k_q n-k_q(n-q)`$ is never a multiple of $`n`$, giving the claimed time. If some member of $`V`$ is not divisible by $`g`$ matching is impossible, which proves strictness in that case.

## 8. Consequence for the bounded-speed stability theorem

**Related result.** [Fei Peng, *Reflections and lonely runners*, Theorem 1.1](https://arxiv.org/pdf/2612.20846#page=1), dated 13 December 2026, proves the clearance bound for all sufficiently large numbers $`m`$ of moving speeds up to $`(2+\epsilon)m`$ for an absolute $`\epsilon>0`$. In our notation $`m=n-1`$. His proof uses reflections in moduli just above twice the number of moving speeds. The argument here also allows arbitrary dilations and a positive fraction of unrestricted exceptions. Section 9 treats translations.

Combining this with the stability theorem [Dumitru and Nacu, Theorem 1.2](https://hexagonmath.org/pdf/2612.01658v1#page=2) gives a wider class.

**Corollary.** There are absolute $`\eta>0`$ and $`n_0`$ such that for $`n\ge n_0`$, if at most $`\eta n`$ speeds lie outside

```math
g\{1,\ldots,\lfloor(2+\eta)n\rfloor\}
```

for some positive integer $`g`$, then $`L(V)\ge1/n`$. The exceptions are unrestricted. If $`L(V)\le1/n`$ then the matching conclusion holds relative to $`P_g(n)`$ or $`P_{2g}(n)`$. In particular the inequality is strict if there is a nonmultiple of $`g`$.

Otherwise take $`\eta\to0`$ and $`n\to\infty`$ along failures with $`L(V)\le1/n`$. Distinctness leaves only $`o(n)`$ members outside $`g\{1,\ldots,2n\}`$. Replace these by unused elements inside that set to form $`V'`$. The measure of strictly lonely times for $`V`$ is zero. Each replacement changes that measure by at most $`2/n`$ in either direction, by the measure of the forbidden arc for the old or new speed. Thus the strict measure for $`V'`$ tends to zero. Dividing all members of $`V'`$ by $`g`$ preserves this measure by uniformity of multiplication by $`g`$ on the circle. Stability gives $`o(n)`$ replacements from $`P_1(n)`$ or $`P_2(n)`$ for $`V'/g`$. It follows that $`V`$ is $`o(n)`$ replacements from $`P_g(n)`$ or $`P_{2g}(n)`$, contradicting the theorem above.

## 9. Translation of the progression

The bounded-height corollary also holds for **arbitrary translated arithmetic progressions**. A separate elementary argument rules out translations far from the origin, and also rules out offsets not divisible by the step.

**Lemma.** Fix $`C\ge1`$. Let $`h\ge0`$ and $`g\ge1`$ be integers which may vary with $`n`$, and let $`W`$ consist of all positive terms $`h+gk`$ with $`0\le k\le Cn`$, $`k`$ integral. If the measure of times simultaneously satisfying $`\|wt\|>1/n`$ for every $`w\in W`$ tends to zero, then $`g\mid h`$ eventually and $`h/g=o(n)`$.

**Proof.** Put $`m=h/g=A/B`$ in lowest terms, with $`B\mid g`$, and set $`H=100(C+1)`$. We give a positive lower bound for the strict measure on each subsequence contradicting the conclusion. Choose a positive constant $`a<1/32`$ and use fractions $`p/q`$ with $`an\le q\le 2an`$, $`0<p<q`$, $`(p,q)=1`$. When $`B>1`$ we may also require $`B\nmid q`$. In either case there are $`\gg_a n^2`$ such fractions. Indeed at least $`an/2-O(1)`$ denominators remain, and by (4) at least a fixed fraction of those have $`f(q)`$ bounded by an absolute constant, hence $`\varphi(q)\gg an`$. Take

```math
x=p/q+z/(qn),\quad 0<z<1,\qquad t=(x+j)/g,\quad j=0,\ldots,g-1.
```

The intervals in $`x`$ are disjoint, since distinct reduced fractions have distance at least $`1/(qq')`$ and $`q'<n`$. They stay inside the unit interval. Uniform $`x`$ and uniform $`j`$ give uniform $`t`$. To get a positive lower bound it suffices that a fixed positive proportion of $`(z,j)`$ work for every fraction. Each such fraction contributes that proportion times $`1/(qn)`$ in measure. For a term $`w=h+gk`$ we have

```math
qw t\equiv m(p+jq)+(m+k)z/n\pmod1.
```

It is enough to keep the distance of this expression from the integers above $`q/n`$, as $`\|qw t\|\le q\|wt\|`$.

* If $`m>Hn`$, use $`0<z<1/(16(C+1))`$. For each $`j`$, the part $`m(p+jq)+mz/n`$ traverses an interval of length greater than 6. On at least a third of this interval its distance to an integer is at least $`1/4`$, by counting complete periods. The perturbation $`kz/n`$ is at most $`1/16`$, which suffices.
* If $`m\le Hn`$ and $`B>1`$, restrict to $`B\nmid q`$. The first term $`m(p+jq)`$ ranges uniformly over a translated grid of $`B/(B,q)\ge2`$ points. At least one quarter have distance at least $`1/8`$ from the integers, since an arc of length $`1/4`$ contains at most a quarter of the grid plus one point. Take $`0<z<1/(16(H+C))`$ so the remaining displacement is at most $`1/16`$.
* If $`m`$ is integral and $`\epsilon n\le m\le Hn`$ for a fixed $`\epsilon>0`$, take $`z_0=1/(8(H+C))`$, $`z_0<z<2z_0`$ and $`2a<\epsilon z_0`$. The expression modulo one is represented by a number between $`\epsilon z_0`$ and $`1/4`$.

These three bounds give the lemma.

**Corollary with translation.** There are absolute $`\eta>0,n_0`$ such that for $`n\ge n_0`$ a set of $`n-1`$ distinct positive integers has $`L(V)\ge1/n`$ if at most $`\eta n`$ elements fall outside

```math
\{h+gk:0\le k\le (2+\eta)n,\ k\in\mathbb Z\},\qquad h\ge0,\quad g\ge1
```

for any integer offset and step as indicated. Indeed on a sequence of failures with $`\eta\to0`$ and $`n\to\infty`$, the strict measure of the full progression with $`C=3`$ is at most $`2\eta`$, by the union bound on the exceptional speeds. By the lemma, $`g\mid h`$ and $`h/g=o(n)`$. Only $`o(n)`$ speeds are now outside $`g\{1,\ldots,2n\}`$, contradicting section 8. The same proof forces matching relative to $`P_g(n)`$ or $`P_{2g}(n)`$ for all non-strict sets in this range, after reducing $`\eta`$ and enlarging $`n_0`$ if necessary.
