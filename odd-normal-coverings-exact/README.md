# Exact normal coverings for large odd multiples of fifteen

**Preprint for independent review, 16 December 2026.** This AI-assisted result extends the [computational preprint](../odd-normal-coverings/). We use its definitions, proofs and checked certificates. The step from asymptotic density to exact cardinality uses a separate stability argument. We give no explicit threshold for “sufficiently large”. The argument has no Lean verification at present.

**Theorem.** For all sufficiently large odd $`n`$ with $`15\mid n`$,

```math
                           \gamma(A_n)=4n/15+2.
```

In every minimum normal cover by maximal subgroups, the intransitive members are precisely the subset stabilizers at sizes prime to fifteen, one per complementary pair up to conjugacy. The two transitive members stabilize block systems. For each of the primes $`r=3,5`$ one uses block size $`r`$ or $`n/r`$, with the choices independent. Conversely every indicated choice gives a minimum cover.

Here $`\gamma(G)`$ is the least number of proper subgroups whose conjugates cover $`G`$. The count matches [Eberhard and Mellon, Proposition 2.4](https://arxiv.org/pdf/2410.06999#page=5) in an entire infinite family. We first establish a stability theorem for their additive problem.

## 1. Stability in odd order

Let $`S`$ be the union of the multiples of three and of five in $`G_n=\mathbb Z/n\mathbb Z`$.

**Lemma 1.** If $`15\mid n`$ is odd, $`|X|/n\to 7/15`$ and the primitive solution density $`D_n(X)\to0`$, then $`|X\triangle S|/n\to0`$.

**Proof.** Work on a subsequence on which every fixed prime eventually always divides or never divides the order. Pass to a further subsequence on which all the densities on each fixed squarefree divisor of the first kind converge. These choices are possible by diagonal selection. Use the limiting profiles, which are coherent under averaging.

Every such profile at a modulus divisible by three satisfies (1) of the preprint. Indeed fix the desired modulus and take any large integer $`R`$ exceeding its prime factors. Work first at the product of all eventual prime factors up to $`R`$. Section 5 of the preprint gives an admissible profile by changing each entry by at most $`200(m^2D_n(X)+1/R)`$ for this fixed product $`m`$ and all sufficiently large $`n`$ in the subsequence. Descend to the desired modulus by Lemma 3 there. First take the limit along the sequence and then let $`R`$ tend to infinity. The admissibility inequalities are closed.

By equality at modulus three and strictness in the rank lemma above five, the limiting profiles modulo $`3D`$, with $`D`$ any squarefree product of eventual prime factors at least seven, depend only on the residue modulo three. As in Section 4 of the preprint, write the three occupied proportions as $`a,b,b`$, with $`a+2b=7/5`$, $`a,b\ge1/5`$, $`3b\le7/5`$. Every primitive triple of type $`0+1=1`$ or $`0+2=2`$ at this modulus is tight.

For $`R\to\infty`$ let $`D`$ be the product of all eventual primes from seven through $`R`$. Choose any such tight triple and look at its lifts modulo five in the limiting profiles modulo $`15D`$. Pass to a convergent subsequence of the fifteen entries. These three arrays of five occupied proportions satisfy the child inequalities with at most the jointly zero label triple omitted. Their means still give a tight parent. In these arrays each required child triple has either a zero entry or a sum of occupied proportions strictly smaller than $`7/5`$.

To see the last claim, the original probability of any solution conditional on the pair of lifted classes is at most $`(15D)^2D_n(X)+1/R`$. This uses all prime divisors up to $`R`$ for each fixed $`R`$ on a tail of the sequence. The proof of Lemma 4 of the preprint gives a lower bound for the same probability, when the occupied proportions are $`\alpha\ge\beta\ge\gamma`$ with $`\beta\ge1/200`$, of

```math
 \frac1{200}\min(\gamma,\alpha+\beta+\gamma-4/3-3/200).
```

If the three limiting entries were positive and had sum at least $`7/5`$, the lower bound would stay positive since $`7/5>4/3+3/200`$ and the limiting second entry would be at least $`1/5`$. This contradicts first taking the upper limit over the orders for each fixed $`R`$ and then sending $`R`$ to infinity.

Consequently every tight child has one empty and two full entries. As in Section 4 of the preprint, any intermediate vacancy could be decreased slightly, contradicting the tight parent and Lemma 3 there. Thus all fifteen entries are binary in every such subsequential limit.

Apply this to the parent pair $`(0,0),(1,1)`$ in coordinates modulo three and $`D`$. Its second and third classes agree. The proof of the equality case in Section 4 now gives $`a=1,b=1/5`$. In particular the option $`(5a,5b)=(3,2)`$ fails because the two occupied labels in the repeated class force three absences in the first. This argument includes $`D=1`$.

For any $`r\bmod D`$ and $`i=1,2`$ use the pair $`(0,1),(i,r)`$. The first class is full and the two others each have one occupied label in every subsequential limit as $`R`$ grows. They must both use label zero modulo five. The conclusion is uniform in $`r`$, since a sequence of exceptions by any fixed margin could have been chosen before passing to a convergent subsequence. Averaging these conclusions to modulus fifteen gives exactly the indicator of $`S`$ there, by coherence. Convergence on this fixed modulus implies the claimed symmetric difference estimate. Every subsequence admits such a further subsequence, which proves the lemma. $`\square`$

## 2. Removing every outlier

Consider any sequence of these orders tending to infinity. The upper bound gives $`\gamma(A_n)\le4n/15+2`$. Use the covering by maximal subgroups and the sets $`K,X`$ in Section 6 of the preprint. At least one subgroup is transitive since an $`n`$-cycle belongs to $`A_n`$. Hence $`|K|\le8n/15+2`$ and $`|X|\ge7n/15-3`$. The same section gives $`D_n(X)=o(1)`$. Theorem 2 of the preprint and Lemma 1 here show that

```math
 d=|X\setminus S|/n=o(1),\qquad h=|S\setminus X|/n\le d+3/n.
```

Fix an outlier $`x\in X\setminus S`$. By negation take $`0<x\le n/2`$. Write

```math
 g=\gcd(x,n),\qquad l=(n-x)/g,\qquad
 W(x)=\prod_{p\mid g}(1-1/p).
```

Here $`l>1`$ because $`n-x>n/2`$ and $`g`$ is a proper divisor. Both $`g,l`$ are prime to fifteen. Count positive $`y<n-x`$ satisfying

```math
 3\mid y,\quad 5\mid n-x-y,\quad\gcd(y,g)=1,\quad l\nmid y.
```

Without the last condition the count is $`(n-x)W(x)/15+O(\tau(n))`$ by inclusion-exclusion in a single progression modulo fifteen. If $`l`$ shares a prime with $`g`$ then the last condition is automatic. Otherwise its exclusions have the same main term divided by $`l`$, with the same error bound, by imposing the extra congruence modulo $`l`$. This leaves at least $`nW(x)/60-O(\tau(n))`$ choices.

Each gives a primitive partition $`x+y+z=n`$ with $`y,z\in S`$. At most $`2hn`$ choices have one of $`y,z`$ missing from $`X`$. For every remaining choice a permutation of that cycle type needs a transitive member.

* [Lemma 3.1 of Eberhard and Mellon](https://arxiv.org/pdf/2410.06999#page=7) in the case singling out $`x`$ would require $`l\mid y`$, already excluded. Singling out $`y`$ requires $`(n-y)/\gcd(n-y,n)\mid x`$. Thus $`n-y`$ is a product of a divisor of $`n`$ and a divisor of $`x`$, giving at most $`\tau(n)\tau(x)`$ choices. Singling out $`z`$ gives the same bound.
* [Their Lemma 3.2](https://arxiv.org/pdf/2410.06999#page=8) gives only $`O((\log n)^2)`$ further possibilities, as in Section 6 of the preprint.

Using the elementary divisor estimate $`\tau(m)\ll_\epsilon m^\epsilon`$, we conclude uniformly for all outliers, including their negatives, that

```math
                 W(x)\ll h+n^{-1+o(1)}. \tag{1}
```

On the entire cyclic group the inverse second moment is bounded absolutely, since

```math
 \frac1n\sum_{x\bmod n}W(x)^{-2}
  =\prod_{p\mid n}\left(1+\frac{(1-1/p)^{-2}-1}{p}\right)
  \le \prod_p (1+O(p^{-2}))<\infty .
```

By (1) we have $`d\ll (h+n^{-1+o(1)})^2\ll d^2+n^{-2+o(1)}`$. Since $`d=o(1)`$, we may absorb the quadratic term. Integrality forces $`nd=0`$ eventually. Thus $`X\subseteq S`$. At most two nonzero elements of $`S`$ are missing.

## 3. Two forced block systems

Fix $`r=3`$ or $`5`$, and put $`m=n/r`$. We construct a cycle type forcing an imprimitive subgroup with block size $`r`$ or $`n/r`$.

Choose $`b`$ from $`15/r,30/r,45/r`$ so that $`rb\in X`$. There are three choices and at most two forbidden sizes. Choose $`20<d<n^{1/10}`$ coprime to $`30n`$ so that both $`r(d-b)`$ and $`r(m-d)`$ belong to $`X`$. Indeed both lengths are positive multiples of $`r`$ and at most four values of $`d`$ cause forbidden sizes. Before these exclusions inclusion-exclusion gives

```math
 n^{1/10}\frac{\varphi(30n)}{30n}+O(\tau(30n))=n^{1/10+o(1)}
```

choices, using $`30n/\varphi(30n)\le\tau(30n)`$.

A permutation of type

```math
                  (r(d-b),\ rb,\ r(m-d))
```

is even and needs a transitive member. The common gcd of the lengths is $`r`$ since $`\gcd(d,b)=1`$. The power with exponent $`r(m-d)`$ is supported on at most $`rd`$ letters and moves the points of the second cycle. In fact $`15/r`$ divides $`b`$ and $`m`$ but does not divide $`d`$. By [Babai's lower bound on minimal degree, as stated in Maróti, Theorem 3.1](https://link.springer.com/article/10.1007/s00013-023-01905-7), a primitive group not containing $`A_n`$ has minimal degree greater than $`(\sqrt n-1)/2`$. Since $`rd=o(\sqrt n)`$, this transitive member must be imprimitive.

Suppose a conjugate of this member preserves a system of blocks of size $`B`$, with $`1<B<n`$, and contains the permutation. Each orbit on blocks accounts for one or more entire cycles on points, each of length divisible by the orbit length. This is the argument in [Eberhard and Mellon, Lemma 3.1](https://arxiv.org/pdf/2410.06999#page=7), used here without a coprimality hypothesis.

* With one block orbit, $`n/B`$ divides all three lengths, so $`B=n/r`$.
* With three block orbits, $`B`$ divides all three lengths, so $`B=r`$.
* With two block orbits, one accounts for a length $`c`$ on its own. Then $`B\mid c,n`$ and $`(n-c)/B`$ divides the other two lengths. In particular $`(n-c)/\gcd(c,n)`$ divides them. If the largest length is singled out, this requires $`d\mid rb`$, impossible since $`d>1`$ is prime to $`30`$ and all prime factors of $`rb`$ divide 30. For a small length $`c=ra`$ the quotient $`(m-a)/\gcd(a,m)`$ is larger than the other small length for large $`n`$, again impossible.

The alternatives for $`r=3`$ and $`r=5`$ are disjoint for $`n>15`$. Thus two different transitive members are required. By maximality they are full block-system stabilizers in $`A_n`$. The sizes outside $`S`$ already require at least $`4n/15`$ intransitive members, one per complementary pair. This proves the count and the necessity of the asserted subgroup types.

## 4. Sufficiency and credit

If all cycles have lengths divisible by $`r`$, either of the two indicated block sizes works. In a cycle of length $`rj`$ group points by position modulo $`j`$ to make blocks of size $`r`$ inside the cycle. Alternatively group points by position modulo $`r`$ across all cycles to make $`r`$ common blocks. Block systems of the chosen size are conjugate under $`A_n`$, since we can change the parity of a conjugator by a transposition inside a block. The corresponding parity adjustment works for subset stabilizers.

Otherwise either a cycle has length prime to fifteen, or a length divisible by three alone and a length divisible by five alone have sum prime to fifteen. In either case the corresponding union of cycles gives a proper nonempty invariant subset of a covered size. This proves sufficiency. $`\square`$

OpenAI Codex and collaborating AI agents generated the argument and exposition under human direction. We rely on [Eberhard and Mellon's reduction through cycle types](https://doi.org/10.1112/blms.70154), the upper bound of [Bubboloni, Praeger and Spiga](https://arxiv.org/abs/1310.2911), the minimal degree theorem cited above, and the [rank inequalities and arithmetic argument of the first preprint](../odd-normal-coverings/). The [integer check](../odd-normal-coverings/check.py) verifies the finite inequalities used there. The new stability and classification arguments in this note are written proofs for independent review.
