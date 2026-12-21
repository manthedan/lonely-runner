# Primitive cubes at even orders and the remaining lower limit for alternating groups

**AI-assisted preprint for independent review, 17 December 2026.** For a finite noncyclic group $`G`$, let $`\gamma(G)`$ be the smallest number of proper subgroups whose conjugates cover $`G`$. We obtain

```math
\boxed{\displaystyle\liminf_{\substack{n\to\infty\\ n\ \mathrm{even}}}\frac{\gamma(A_n)}n=\frac16.}
```

The additive theorem is as follows. Let $`A\subseteq\{1,\ldots,n-1\}`$ be symmetric, meaning $`A=n-A`$. Count ordered triples of positive integers $`x,y,z`$ with $`\gcd(x,y,z,n)=1`$ such that

```math
x,\ y,\ z,\ x+y,\ x+z,\ y+z,\ x+y+z\in A.
```

These are the primitive cubes. The sums are in the integers and repetitions are allowed.

**Theorem.** Along any sequence of even orders $`n\to\infty`$, if $`A`$ contains $`o(n^3)`$ primitive cubes then $`|A|\le(2/3+o(1))n`$.

Together with [the odd-order bound](../../../odd-cubes/), this proves the sharp uniform asymptotic constant proposed in [Eberhard and Mellon, Remark 5.8](https://arxiv.org/pdf/2410.06999#page=15) for both parities. For every multiple of three take the nonmultiples of three, using the repeated residue among the four partial sums starting at zero. [Problem 1.3](https://arxiv.org/pdf/2410.06999#page=3) also asks for the maximum at each order. The theorem leaves that finer question open.

**Group application.** Apply the [count for types with four cycles](../../../odd-cubes/#7-the-group-application) with $`G=A_n`$ and $`n`$ even. The permutations counted there are even. See [all eight parity limits](limits.md) for the other cases of Kourovka Problem 20.17. The symmetric complement of the orbit sizes of the intransitive maximal subgroups in a minimum normal covering supports only $`o(n^3)`$ primitive cubes. The theorem gives $`\gamma(A_n)\ge n/6-o(n)`$. For the upper bound take the products of the first primes starting at two. [Eberhard and Mellon, Proposition 2.5](https://arxiv.org/pdf/2410.06999#page=6) gives $`\gamma(A_n)\le n/6+\varphi(n)/2+\omega(n)`$ for $`6\mid n`$, and the last two terms are $`o(n)`$ on this sequence. This proves the displayed lower limit.

**Idea.** We first constrain the odd entries of $`A`$ using only odd totals. We bound their density in short intervals and prescribed classes. Then we apply that bound inside the links of individual odd totals. A key point is that only primes shared with $`n`$ affect the primitivity test. A prime that is not shared may cause a loss in a reflected interval, but we can leave it out of the primitivity test. The resulting estimates exclude many more odd totals. At multiples of six, cubes with a repeated step turn this exclusion into a contradiction by an integral over the possible midpoints.

## 1. Links with a positive excess

Suppose to the contrary that $`|A|\ge(2/3+\epsilon)n`$ for fixed $`\epsilon>0`$ along an even sequence with $`o(n^3)`$ primitive cubes. Call a position missing from $`A`$ a hole. Set

```math
P(t)=|A\cap[1,t]|-2t/3,\qquad
\lambda=\epsilon/100,\qquad \eta=\lambda\epsilon/10.
```

For any integer $`t`$ from 1 to $`n-1`$, $`P(t)+P(n-t)\ge\epsilon n`$ by symmetry. On any interval of at most $`\eta n`$ positions we can choose either $`m=t`$ throughout or $`m=n-t`$ throughout so that $`P(m)\ge\epsilon n/3`$. Indeed use the better side at one point and the bounded increments of $`P`$. Such $`m`$ satisfy $`m\ge\epsilon n`$. The direction is chosen for the whole interval, independently of any residue classes.

For every $`m\in A`$ with $`m\ge\epsilon n`$ define

```math
Y_m=\{1\le v<m:v,m-v\in A\}.
```

This is symmetric in $`\mathbb Z/m`$. Test a solution $`v+w=z`$ in this link by requiring that no prime dividing $`\gcd(n,m)`$ divide both inputs. The number passing is twice the number of primitive cubes with total $`m`$. For $`v+w<m`$ take generators $`v,w,m-v-w`$, and for $`v+w>m`$ negate both inputs in the cyclic group. Zero is absent from the link. Thus, apart from $`o(n)`$ exceptional totals, the links have $`o(m^2)`$ tested triples uniformly, by Markov's inequality. Call the remaining totals good.

Apply [uniform removal of primitive triples](../coprime-finite-primes/primitive-removal.md) with loss $`\lambda/6`$ per input set. Intersect the three retained sets and their negatives. We get symmetric $`Y'_m\subseteq Y_m`$ with at most $`\lambda m`$ deletions and no triples tested at just the common primes through a fixed cutoff. Fix $`L\ge10000`$ at least that cutoff and at least $`1/\lambda`$. It can be taken arbitrarily large before sending $`n`$ to infinity. Enlarging the list of prime tests reduces the solutions passing them. Put

```math
M=\prod_{3\le p\le L}p^5
```

with all prime sums and products indexed by primes.

### The finite profile of an odd total

Consider a good occupied odd $`m`$ with $`P(m)\ge\epsilon n/3`$ and with no $`p^5\mid m`$ for $`3\le p\le L`$. Put $`g=\gcd(m,M)`$. Every prime of $`m/g`$ exceeds $`L`$. Take any collection $`\mathcal T`$ of primes dividing $`g`$ containing every prime of $`\gcd(g,n)`$. We call a residue a unit for $`\mathcal T`$ if it is divisible by none of them. This convention includes all residues if $`\mathcal T`$ is empty.

Let $`S`$ be the set of occupied residues of $`Y'_m`$ modulo $`g`$. Within $`[1,m-1]`$ in class $`i\bmod g`$, let $`h_i,e_i,w_i`$ count respectively the holes of $`A`$, the deletions from $`Y_m`$ and the retained elements. Normalize each count by dividing by $`m/g`$. Define

```math
f_i=(1-h_i-h_{-i}-e_i-\lambda)_+.
```

This symmetric profile satisfies

```math
0\le f_i\le w_i,\qquad
\mathbb E f>1/3+8\lambda,\qquad
f_i+f_j+f_{i+j}\le1 \tag{1}
```

where the last inequality is required when $`i,j,i+j\in S`$ and no prime in $`\mathcal T`$ divides both $`i`$ and $`j`$. Averages on groups are uniform.

Indeed the row and its reflection give $`w_i\ge1-h_i-h_{-i}-e_i-O(g/m)`$ by the union bound, with $`g`$ bounded at fixed $`L`$. Also $`\mathbb E h\le1/3-\epsilon/3`$ and $`\mathbb E e\le\lambda`$. For the last assertion the three occupied row subsets of $`\mathbb Z/(m/g)`$ have no solution of the sum equation after absorbing the carry. If a profile value vanishes, fixing any point in that occupied row shows that the other two densities sum to at most one. Otherwise the sumset has proper stabilizer. Its index exceeds $`L`$, so Kneser's theorem bounds the sum of the three densities by $`1+1/L`$. The subtractions in the profile definition cover this correction and the endpoint errors.

### Consequences of the odd-order argument

The case $`g=1`$ is impossible by (1). For $`\kappa=8\lambda`$ put

```math
D=\{u\text{ a unit for }\mathcal T:
\mathbb E_i(f_i+f_{i+u}-1)_+\le\kappa\}.
```

Then $`D`$ contains the part of $`S`$ that is a unit for $`\mathcal T`$, and $`D`$ is symmetric and ordinary sum-free. This is the first part of [the odd-order profile lemma](../../../odd-cubes/#1-a-finite-profile-lemma). Its proof uses only that if a difference is a unit, its two endpoints have no common tested prime. The doubling map is a permutation because $`g`$ is odd. These facts still hold for the indicated $`\mathcal T`$. When $`\mathcal T`$ is empty, all residues are units for these tests.

We use two more conclusions of that lemma and its ordinary quotient argument.

* When $`\mathcal T`$ consists of **all** primes of $`g`$ and $`\sum_{p\mid g}1/p\le1/6`$, then $`|S|\le g/2`$.
* A sum-free set has density at most $`2/5`$ for odd $`g`$, and at most $`4/11`$ if $`g`$ has no prime below seven. Indeed projection modulo the stabilizer of the sumset of a nonempty sum-free set with itself gives a sum-free image with at most $`\lfloor(d+1)/3\rfloor`$ points in a quotient of order $`d>1`$, by Kneser's theorem.

## 2. Conditional density bounds for odd positions

We first prove a bound on a short interval of the chosen direction in §1. Fix an odd $`b`$ coprime to three. Restrict the totals $`m`$ to any ordinary unit class modulo $`b`$ and to odd positions. Denote this progression by $`C`$. On such intervals of length at least a fixed positive multiple of $`n`$, the relative density of $`A`$ among these positions is at most

```math
B_b+o(1),\qquad B_b=
\begin{cases}
  .65&5\nmid b,\\
  .56&5\mid b.
\end{cases} \tag{2}
```

On every such short interval $`I`$, including those of sublinear length, the bound is $`|A\cap C\cap I|\le B_b|C\cap I|+o(n)`$ uniformly in the endpoints for fixed $`b`$. Thus even if $`b\nmid n`$, (2) holds in the chosen coordinate $`m`$, which may be the reflection. We will need only finitely many $`b`$ once $`L`$ is fixed. The proof of (2) can use its own auxiliary cutoff larger than $`L`$, in particular larger than the primes of $`b`$.

### Comparison of two nearby links

In the proof of (2) take $`\mathcal T`$ to consist of all primes of $`g`$ in §1. Call an odd occupied good total eligible if it avoids three and five, is free of fifth powers of the primes through the cutoff, and satisfies $`\sum_{p\mid g}1/p\le1/6`$. Consider only eligible totals in the prescribed class and the selected interval. Fix one such total $`m`$ with divisor $`g`$. Let $`V`$ consist of the unit residues modulo $`g`$ of totals in this collection. Then

```math
V\cap(-V)\subseteq D. \tag{3}
```

Indeed, take a total $`m'`$ giving $`r\in V`$. Its corresponding divisor $`g'`$ is coprime to $`g`$. At least half the classes modulo $`g'`$ are absent from $`Y'_{m'}`$ by §1. Among $`1\le v<m'`$ with $`v\equiv i\bmod g`$, the Chinese remainder theorem gives at least $`m'/(2g)-O(gg')`$ positions where $`v`$ or $`m'-v`$ is a hole or $`v`$ belongs to $`Y_{m'}\setminus Y'_{m'}`$. Let $`C_i`$ count these deletions in class $`i`$ modulo $`g`$. Replacing the interval of hole counts by $`[1,m-1]`$ costs at most $`2|m-m'|/g+O(1)`$ positions. With $`h_i`$ defined at $`m`$ this yields

```math
h_i+h_{r-i}\ge 1/2-3\eta/\epsilon-gC_i/m-o(1).
```

If $`-r\in V`$ as well, apply the same comparison for the corresponding total at $`-i`$. When $`f_i`$ and $`f_{i-r}`$ are both positive, the two inequalities bound $`f_i+f_{i-r}-1`$ from above. Otherwise the positive part vanishes. Taking averages and using both deletion bounds gives

```math
\mathbb E_i(f_i+f_{i-r}-1)_+
  \le 6\eta/\epsilon+2\lambda(1+\eta/\epsilon)+o(1)<8\lambda.
```

This proves (3). Writing $`\delta=1-\varphi(g)/g`$ and $`v=|V|/g`$, we have

```math
\delta\le1/6,\qquad 2v\le1-\delta+4/11. \tag{4}
```

### Counting

Choose a maximal family of eligible totals in the collection having pairwise coprime divisors $`g_1,\ldots,g_k`$. Each $`g_j>1`$. For each $`j`$, every eligible total in the collection either shares a prime with $`g_j`$ or projects to the set $`V_j`$ in (3). By maximality it shares a prime with at least one. Conditional on the prescribed unit class modulo $`b`$, odd parity and avoidance of three and five, the uniform residue tests on the $`g_j`$ are independent. Indeed all $`g_j`$ are coprime also to $`30b`$. Thus the conditional proportion accounted for by eligible totals is at most

```math
\prod_{j=1}^k(\delta_j+v_j)-\prod_{j=1}^k v_j
  \le (101/132)^k-(79/132)^k<.234. \tag{5}
```

The difference is increasing in each $`v_j`$. After replacing each by its upper bound in (4), increasing $`\delta_j`$ to $`1/6`$ increases the first product and decreases the second. Comparing consecutive terms shows the maximum occurs at $`k=3`$, when the value is $`24421/104544`$. Empty products give zero difference for $`k=0`$.

On the other hand the proportion passing the arithmetic eligibility conditions among these positions is at least $`.899`$ by [the reciprocal-sum bound](../../../odd-cubes/#2-a-family-of-eligible-classes). Prescribing a unit class modulo $`b`$ can only improve this probability, since it removes independent divisibility events. All but $`o(n)`$ occupied totals are good. The proportion of holes among positions avoiding three and five is therefore at least $`.899-.234=.665`$, up to the error in the count. The proportion avoiding three and five among the proposed odd positions is $`8/15`$ if $`5\nmid b`$, and $`2/3`$ if $`5\mid b`$. These facts give (2), since $`1-.665\cdot8/15<.65`$ and $`1-.665\cdot2/3<.56`$. All residue moduli are bounded independently of $`n`$. Errors from counting complete and incomplete periods in the interval are bounded in terms of these moduli.

## 3. Using only the shared prime tests

We now use (2) on the entries of a link. Let $`m`$ be a good odd occupied total, $`3\nmid m`$, with $`P(m)\ge\epsilon n/3`$ and with no fifth power as in §1. Use $`g=\gcd(m,M)`$ as before. We will prove that

```math
r=\sum_{\substack{p\mid g\\p\ge7}}1/p
>
\begin{cases}
  1/5&5\nmid g,\\
  1/25&5\mid g.
\end{cases} \tag{6}
```

In this section $`\mathcal T`$ is exactly the primes common to $`g`$ and $`n`$. Let $`U`$ be the units for $`\mathcal T`$ in $`\mathbb Z/g`$, and define

```math
q=\sum_{\substack{p\in\mathcal T\\p\ge7}}1/p,\qquad
a=\sum_{\substack{p\mid g\\p\notin\mathcal T}}1/p,\qquad
\sigma=\frac{|\{i\in U:f_i>0\}|}{g}.
```

Thus $`a=r-q`$ except when five divides $`g`$ but not $`n`$, when $`a=r-q+1/5`$. By §1 the support in $`U`$ is ordinary sum-free. Hence $`\sigma\le s`$, where $`s=4/11`$ if $`5\nmid g`$ and $`s=2/5`$ otherwise.

### Upper half of the profile

Write $`B=B_g`$ from (2), and normalize sums by the full order $`g`$. Put

```math
F_0=\frac1g\sum_{i\in U}\min(f_i,1/2),\qquad
F_1=\frac1g\sum_{i\in U}(f_i-1/2)_+.
```

We claim

```math
F_0\le s/2,\qquad F_1\le(B-1/2)s+(1-B)a+o(1). \tag{7}
```

The first bound is immediate. For the second, let $`b_i`$ count odd elements of $`A`$ below $`m`$ in class $`i\bmod g`$, divided by $`m/(2g)`$. Since $`m`$ is odd, even entries of the link in class $`i`$ reflect to odd entries in class $`-i`$. Thus $`f_i\le w_i\le(b_i+b_{-i})/2`$.

Partition $`[1,m-1]`$ into a bounded number of intervals of length at most $`\eta n`$. On each use the same direction for all classes in (2), now applied to these odd positions with modulus $`b=g`$. For $`i\in U`$, the tested primes divide neither $`i`$ nor $`n-i`$. Only an untested prime of $`g`$ can prevent using (2) in the chosen direction. In either direction the fraction of all $`g`$ classes in $`U`$ where this occurs is at most $`a`$ by a union bound. This uses the permutation $`i\mapsto n-i`$ for the reflected direction. Let $`\theta_i`$ be the length fraction of the intervals on which the chosen class fails to be a unit. Then

```math
b_i\le B+(1-B)\theta_i+o(1),\qquad
g^{-1}\sum_{i\in U}\theta_i\le a.
```

The errors are uniform because there are only finitely many possible $`g`$ and intervals per partition, with $`m\ge\epsilon n`$. Apply this estimate to $`i`$ and $`-i`$, subtract $`1/2`$ where $`f_i>1/2`$, and sum. As $`B\ge1/2`$, this proves (7).

### The nonunit contribution

Let $`p_0`$ be the least prime of $`g`$. For $`0<t<1/2`$ set

```math
w(t)=g^{-1}|\{i\in U:f_i>t\}|.
```

For each $`p\in\mathcal T`$, the level set has relative density at least $`p w(t)/(p-1)`$ inside some nonzero class modulo $`p`$. The differences of these points avoid $`\{i\in p(\mathbb Z/g): f_i>1-2t\}`$ by (1), using symmetry and the unit property of the two endpoints. By Kneser's theorem this last set has relative density within the subgroup at most

```math
1+1/p_0-2p w(t)/(p-1). \tag{8}
```

Indeed a proper stabilizer of the difference set has index at least $`p_0`$. If $`w(t)=0`$ or the difference set is full, the estimate follows directly since $`w(t)\le2/5`$ and $`p\ge5`$.

Integrate (8) with $`2\,dt`$, and sum over the tested primes, using the union bound for the nonnegative profile outside $`U`$. We obtain

```math
\mathbb E f\le
  (1+1/p_0)\sum_{p\in\mathcal T}1/p+
  \left(1-4\sum_{p\in\mathcal T}1/(p-1)\right)F_0+F_1. \tag{9}
```

### Three bounds

First suppose $`5\notin\mathcal T`$. In the ranges contradicting (6), $`\sum_{p\in\mathcal T}1/(p-1)\le7q/6\le7/30<1/4`$. Use (7) in (9), with $`\sum_{p\in\mathcal T}1/(p-1)\ge q`$. This gives

```math
\mathbb E f\le Bs+(1+1/p_0-2s)q+(1-B)a+o(1).
```

If $`5\nmid g`$ and $`r\le1/5`$, the right side is at most

```math
.65(4/11)+(8/7-8/11)r+o(1)<1/3,
```

since $`8/7-8/11>.35`$ and $`a=r-q`$. If $`5\mid g`$, $`5\notin\mathcal T`$ and $`r\le1/25`$, it is at most

```math
.56(2/5)+.44(1/5+r)+o(1)<1/3
```

since $`6/5-4/5\le.44`$.

Finally if $`5\in\mathcal T`$, the coefficient of $`F_0`$ in (9) is nonpositive. For $`r\le1/25`$ this gives

```math
\mathbb E f\le(6/5)(1/5+q)+.06(2/5)+.44(r-q)+o(1)<1/3.
```

All three conclusions contradict (1). This proves (6).

## 4. Reciprocal sums

Here are the elementary numerical estimates used in the two cases below. Independently select each prime $`7\le p\le L`$ with probability $`1/p`$, corresponding to divisibility of a uniform residue. Let $`Z`$ be the sum of their selected reciprocals and $`R`$ the product of $`1-1/p`$ over those selected. Then

```math
\Pr(Z\le1/5)>.95,\qquad \Pr(Z\le1/25)>.48,\qquad \mathbb E(1/R)<1.058. \tag{10}
```

The [checker](check.py) uses only rational arithmetic. We give the bounds to make the calculation reproducible.

Condition on the $`64`$ choices through 23. The sum $`Y`$ from 29 on has mean less than $`t=.00852`$ by summing $`1/p^2`$ through $`10000`$ and adding $`1/10000`$. For threshold $`c`$ subtract the selected sum through 23 to obtain $`h`$. Bound $`\Pr(Y>h)`$ by the minimum of one and

```math
\frac{t^j}{h(h-1/29)\cdots(h-(j-1)/29)}
  \quad(1\le j\le5,\ h>(j-1)/29).
```

Indeed the sum of products over ordered $`j`$-tuples of distinct selected primes has mean at most $`t^j`$ and on this event exceeds the denominator, by successively excluding used indices. Averaging gives the first two bounds. For the third use

```math
\mathbb E(1/R)\le\frac{10000}{9999}
\prod_{7\le p\le10000}\left(1+\frac1{p(p-1)}\right)
```

by the telescoping upper bound $`\prod_{j>10000}(1-1/(j-1)^2)^{-1}`$ for the tail.

## 5. Even orders prime to three

Suppose $`3\nmid n`$. Form $`M'`$ using the odd prime divisors $`p\mid n`$ up to $`L`$, each to the power $`\min(5,\nu_p(n))`$. Use odd steps $`x`$ which avoid five when $`5\mid n`$, have no $`p^5\mid\gcd(x,M')`$, and satisfy $`\sum_{p\mid\gcd(x,M')}1/p\le1/5`$. This set of steps is symmetric under $`x\mapsto n-x`$. Its density modulo $`2M'`$ is at least

```math
\tfrac12\cdot\tfrac45\left(.95-\sum_{j\ge7}j^{-5}\right)>1/3 \tag{11}
```

by (10), since skipping prime tests can only increase the probability.

By the hole budget and symmetry we can choose the first such step $`x\le n/2`$ in $`A`$ with $`m=n-x`$ good. Apart from $`o(n)`$ exceptional points, all earlier positions of the indicated classes are holes. Put $`g=\gcd(x,M')`$. We use [the matching argument, Lemma 3 at the first marking](../../../odd-cubes/#4-the-profile-at-each-marking), explaining the hypotheses since we now work with even $`n`$. That lemma applies to the same link $`Y_m`$, since $`m-v\in A`$ is equivalent to $`v+x\in A`$. The cleaned link has no additive triples tested at the primes of $`g`$.

For clarity, let $`a_i`$ be the relative density of the selected classes above $`i\bmod g`$, $`H_i`$ the number of holes in this class in $`[1,n-1]`$, and $`C_i`$ the number of deletions from the link in the class. All are symmetric in $`i`$. For $`l\mid m/g`$ with $`l\le1/\lambda`$,

```math
\gcd(n,gl)=\gcd(2M',gl)=g.
```

Indeed $`m`$ is odd, and the common valuations of $`m,n`$ at primes through $`L`$ are exactly those in $`g`$, by the fifth-power exclusion. Hence each class modulo $`gl`$ above $`i`$ contains at least $`xa_i/(gl)-o(n)`$ holes below $`x`$.

Pass to a subsequence to stabilize all bounded data, including which refinements $`gl`$ occur for $`l\le1/\lambda`$ and which lifts are occupied there by the cleaned link. Take limits of

```math
h_i=(gH_i-xa_i)/m,\qquad e_i=gC_i/m,\qquad f_i=(1-2h_i-2e_i-\lambda)_+.
```

The mean of $`h`$ is at most $`1/3-\epsilon`$ by (11), so $`\mathbb E f>1/3+8\lambda`$. The cited lemma gives $`f_i\le w_i`$ and the triple inequalities of (1), using all primes of $`g`$. Its cycle matching uses just the refined lower bound and the gcd identity above. The case $`g=1`$ is impossible. For every unit $`i`$ both $`i`$ and $`n-i`$ are units modulo $`g`$, since $`g\mid n`$. Thus (7) holds with $`B=.65`$ and $`a=0`$ by the very same count of odd entries and their reflections. Equations (8)–(9) and the first bound after (9) for $`5\nmid g`$ now contradict $`\mathbb E f>1/3`$. This settles $`3\nmid n`$.

## 6. Multiples of six

Suppose $`6\mid n`$ and write $`N=n/2`$. Normalize the following counts by $`N`$.

* Let $`s`$ count the occupied odd nonmultiples of three.
* Let $`d`$ count the holes among odd multiples of three.
* Let $`r`$ count the holes among even nonmultiples of three and $`c`$ the holes among even multiples of three.

These symbols are local to this section. We have

```math
s\ge r+d+c+2\epsilon,\qquad W=r+d+2c.
```

### Midpoints of repeated-step cubes

Only $`o(n^2)`$ pairs $`x,z`$ give primitive cubes on $`x,x,z`$. To see this, put $`D_z=\{x:(x,x,z)\text{ gives such a cube}\}`$. If $`u,v,w\in D_z`$ and $`u+v=2w`$, there is a primitive cube on $`u,v,z`$. All sums are supplied by the three repeated-step cubes, and already $`\gcd(u,z,n)=1`$. Hence the sum over $`z`$ of these progression counts is $`o(n^3)`$. For all but $`o(n)`$ values of $`z`$ the counts are uniformly $`o(n^2)`$. Apply [triple removal](../coprime-finite-primes/primitive-removal.md) with no prime tests to $`D_z,D_z,2D_z`$ modulo $`2n+1`$. There is no wrap, and the diagonal triples $`x+x=2x`$ alone would require at least $`|D_z|`$ total deletions. Thus $`|D_z|=o(n)`$ for those $`z`$, proving the claim.

Consequently for all but $`o(n)`$ occupied odd $`y\le N`$ with $`3\nmid y`$, only $`o(n)`$ such pairs have $`x+z=y`$, uniformly. Set

```math
\rho_y=\prod_{p\mid\gcd(n,y)}(1-1/p).
```

Test every odd multiple of three $`0<x<y`$ coprime to $`\gcd(n,y)`$. There are $`y\rho_y/6+O(\tau(n))`$ choices by inclusion-exclusion, where $`\tau(n)\le2\sqrt n`$ counts divisors. Besides $`y`$, a cube on $`x,x,y-x`$ requires

```math
x,\qquad 2x,\qquad y-x,\qquad y+x.
```

Missing $`x`$ costs at most $`dN/2`$ by symmetry. Missing $`2x`$ costs at most $`cN`$ by injectivity. All positions $`y-x,y+x`$ are distinct in the same nonzero class modulo three among the even positions, so missing ones cost at most $`rN/2`$ by symmetry. It follows that

```math
\frac yN \rho_y\le3W+o(1). \tag{12}
```

### The integral bound

In a short interval of the $`y`$ variable choose $`m=y`$ or $`m=n-y`$ uniformly for that interval, as in §1. Since $`6\mid n`$, the odd nonmultiples of three are taken to odd nonmultiples of three. For the chosen $`m`$ put

```math
R_*(m)=\prod_{\substack{5\le p\le L\\p\mid m}}(1-1/p).
```

Under uniform sampling of these candidate positions the residue data through $`L`$ have the law in (10), independently of divisibility by five, and $`R_*=(4/5)^{\mathbf1_{5\mid m}}R`$. Let $`E`$ be the event that a fifth power of a prime from 5 through $`L`$ divides $`m`$, or that the sum $`Z`$ in (10) exceeds $`1/5`$ if $`5\nmid m`$ and $`1/25`$ if $`5\mid m`$. By (6) every occupied candidate satisfies $`E`$ outside $`o(n)`$ exceptions.

For $`t\ge0`$ let $`\Phi(t)=\Pr(E,\ tR_*\le1)`$ in this uniform residue law. Then

```math
\int_0^\infty\Phi(t)\,dt=\mathbb E(\mathbf1_E/R_*)<.24. \tag{13}
```

Indeed the unrestricted mean is less than $`(21/20)1.058`$ by (10). The two events with $`Z`$ below or equal to its indicated threshold contribute at least $`(4/5).95+(1/4).48`$ together, using $`1/R\ge1`$. On those events $`1/R_*\le (5/4)/(1-1/25)<4/3`$ when $`5\mid m`$, and $`1/R_*\le1/(1-1/5)`$ otherwise. Adding back the fifth-power exceptions costs at most $`(4/3)\sum_{j\ge5}j^{-5}<.001`$. These estimates give (13).

Fix $`\xi>0`$, and choose $`L`$ so large that outside at most $`\xi n`$ positions $`y\le N`$ we have $`\sum_{p>L,p\mid y}1/p\le\xi`$. Indeed the total of these sums is at most $`N\sum_{j>L}j^{-2}`$. All primes dividing both $`n`$ and $`y`$ divide either choice of $`m`$. Hence $`R_*(m)\le\rho_y+\xi`$ outside these exceptions, and (12) gives

```math
\frac{y}{3N(W+\xi)} R_*(m)\le1
```

for large $`n`$.

Partition $`[0,N]`$ into a fixed number of sufficiently short intervals for the choice of direction. On each interval count the candidates passing $`E`$ and this last test with $`y`$ replaced by the left endpoint in the prefactor. With $`u`$ the left endpoint divided by $`N`$, the relative proportion among the candidates is $`\Phi(u/(3(W+\xi)))`$ up to incomplete periods bounded in terms of $`L`$. There are $`sN/2`$ occupied candidates in this half by symmetry, and the candidate positions have density $`1/3`$. Since $`\Phi`$ is nonincreasing and bounded by one, the upper sum with normalized mesh $`h`$ differs from the integral by at most $`h`$. Thus

```math
s/2\le 2\xi+o(1)+h/3+
  \frac13\int_0^1\Phi\!\left(\frac{u}{3(W+\xi)}\right)du
  \le 2\xi+o(1)+h/3+.24(W+\xi).
```

But $`W\le 2(r+d+c)\le2(s-2\epsilon)`$. Choosing $`\xi,h`$ sufficiently small in terms of $`\epsilon`$ and then $`n`$ large yields a contradiction. This completes the proof. $`\square`$

## Verification

The argument uses the written proofs of [uniform triple removal](../coprime-finite-primes/primitive-removal.md) and [the odd-order lemmas](../../../odd-cubes/). The [checker](check.py) verifies the arithmetic thresholds, including (5), (6), (10) and (13). Run `python3 -IB check.py` here.
