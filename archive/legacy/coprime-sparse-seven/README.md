# A character from sparse rows at one factor seven

**AI-assisted preprint for independent review, 17 December 2026.**
This addresses the symmetric case of [Eberhard and Mellon, Problem 1.2 and Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13) at cyclic orders divisible by seven exactly once. We give an exact bound and a stability theorem under the same hypothesis on the number of large rows. The number and multiplicities of the remaining primes are unrestricted. The proof uses finite checks in integer arithmetic. It has no proof-assistant verification.

## 1. Results

Write $`n=7h`$, $`7\nmid h`$, and use the Chinese remainder coordinates

```math
G=\mathbf Z/n=\mathbf Z/7\times H,\qquad H=\mathbf Z/h.
```

For $`A=-A\subseteq G`$ write

```math
B_t=\{j\in\mathbf Z/7:(j,t)\in A\},\qquad
d_i=\Pr_{t\in H}(|B_t|\ge i).
```

An additive triple $`x,y,x+y`$ is **primitive** if $`\gcd(x,y,n)=1`$. Equal summands are allowed. We call $`A`$ **coprime-sum-free** if it has no such triple. Use $`\mu`$ for normalized counting measure.

**Theorem 1.** Suppose every prime divisor of $`n`$ is one modulo three. If $`A`$ is symmetric and coprime-sum-free and $`d_6<1/13`$, then

```math
|A|\le(n-1)/3.
```

This is sharp, as shown by the open middle third of $`\mathbf Z/n`$. Consequently a symmetric counterexample to the ordinary bound at such an order must have

```math
d_7\ge 1/9,\qquad d_1\le22/39.
```

In such a counterexample some Fourier coefficient of $`1_A`$ is below $`-.14`$, and all characters with a coefficient that negative factor through $`H`$. We normalize Fourier coefficients by dividing by the order of the group.

**Theorem 2.** Suppose $`n=7h\to\infty`$, $`\gcd(h,42)=1`$, and each fixed prime two modulo three is eventually absent. Let $`A=-A`$ satisfy $`\mu A\ge1/3-o(1)`$ and have $`o(n^2)`$ primitive triples. If $`\limsup d_6\le1/13`$, there are surjective homomorphisms $`\pi:G\to\mathbf Z/m`$, $`7\mid m`$, $`m\to\infty`$, such that

```math
\mu(A\mathbin\triangle\pi^{-1}(I_m))=o(1),\qquad
I_m=\{a\bmod m:m/3<a<2m/3\}.
```

In particular $`\mu A\to1/3`$ and all but $`o(h)`$ rows have two or three entries. Indeed $`\pi`$ maps the subgroup of order seven onto that of order seven, and seven equally spaced points on the circle have two or three in the open middle third.

With the other hypotheses of Theorem 2 unchanged, the alternative on any subsequence with $`d_6\ge1/13`$ requires $`d_7\ge1/9-o(1)`$, $`d_1\le22/39+o(1)`$. This case remains open. In fact it occurs for near-optimal examples such as taking the open middle third of $`H`$ and pulling back to $`G`$.

For all sufficiently large orders in Theorem 1 the maximizers satisfying the row hypothesis are exactly the symmetric examples listed in [the middle-third paper, Section 2](../coprime-middle/#2-the-examples) with the last, quotient, example omitted. Indeed Theorem 2 implies that any sequence of such maximizers satisfies the vacancy hypothesis of [the local classification](../coprime-middle/local.md), while the quotient example has $`d_6\to1/3`$. All the other symmetric examples differ from a unit dilate of $`I_n`$ at a bounded number of points.

## 2. The proof up to the angular bound

For Theorem 1 suppose for contradiction that $`\mu A\ge1/3`$. When $`h<7500`$ there are at most three distinct prime factors of $`n`$, since $`13\cdot19\cdot31>7500`$. Then [the three-prime theorem](../coprime-three/) gives the result. In Theorem 2 first delete $`o(n)`$ points by [uniform removal](../coprime-finite-primes/primitive-removal.md), intersecting with negatives to retain symmetry. All subsequent arguments in Theorem 2 are on these sets.

Here is the order of the auxiliary proofs.

1. [The frequency dichotomy](spectrum.md) proves the assertions for $`d_6\ge1/13`$ and gives the initial bounds on row counts for $`d_6<1/13`$. In the sequential case a limiting value $`d_6=1/13`$ is impossible. We use [rank averaging](../coprime-thirds/rank.md), [its extension without exceptions](rank.md), the [theorem away from seven](../coprime-42/) and the [feasible mean theorem](../coprime-finite-primes/multipliers.md).
2. [Cycle bounds](cycles.md) force $`d_4<3\cdot10^{-7}`$ and make almost all three-point rows progressions with the same difference. The row test and the elementary moment estimate appear in [the supplement](rank.md). Dilate the $`\mathbf Z/7`$ factor to make this difference one.
3. [The construction from singleton labels](singletons.md) gives a character $`\chi:H\to\mathbf R/7\mathbf Z`$. It uses the existence of *some* nonzero label in most rows. The key steps are a six-row comparison for tetrahedra, a least-squares argument removing winding on a dense set of increments, and an extension argument. This gives inequalities on the sums of three real lifts of $`j-\chi(x)`$.
4. [The real lift estimates](lifts.md) bound individual lifts using the possible shapes of rows after trimming. Finally [the path estimates](orbits.md) treat every label of the original set, even labels removed by trimming.

In particular for all $`(j,x)\in A`$ the character

```math
\theta(j,x)=(j-\chi(x))/7\pmod 1
```

satisfies $`\|\theta(j,x)\|\ge1/4`$ provided that

```math
r(x)=\sum_{p\mid\gcd(x,h)}\frac1p
\le\begin{cases}
  .087&j=0,\\
  .110&j\ne0.
\end{cases} \tag{1}
```

Here $`p`$ always denotes a prime. The total mass of points of $`A`$ failing (1), relative to the full group, is less than $`.00471`$. Indeed, as in [the path estimates, (2)](orbits.md#1-claim), the upper bound is

```math
(.0185+2\cdot.0072+4d_4)/7<.00471.
```

We now show how this angular information yields both results. Every decimal denotes an exact rational number.


## 3. The quotient and its labels

Let $`l=\operatorname{ord}\chi`$ and $`m=7l`$. As $`l\mid h`$, the character $`\theta`$ has order $`m`$. Take $`\pi=m\theta\bmod m`$, a surjection. For any prime $`p\mid m`$, an element maps to a multiple of $`p`$ exactly when it lies in $`pG`$. Thus the label $`\pi(j,x)`$ is divisible by seven just for $`j=0`$, and at primes of $`l`$ divisibility is that of $`x`$.

We first exclude $`l=1`$. In this case (1) gives $`C<.0185`$ and $`X_1=X_{-1}<.0072`$, writing $`C=X_0`$ and $`X_j=\Pr(j\in B_x)`$ as in [the singleton proof](singletons.md). Indeed $`\theta`$ would be just $`j/7`$, and the two exceptional probabilities above apply. By total mass and symmetry we obtain $`X_2+X_3>1.15`$, so both exceed $`.15`$. The columns with labels $`2,2,-3`$ cannot have a primitive triple in $`H`$ with the third as sum of the first two. Rank averaging at thirteen therefore gives $`2X_2+X_3\le15/13`$, impossible.

Hence $`m\ge91`$. Write $`m=3k+\epsilon`$, $`\epsilon\in\{1,2\}`$. In Theorem 1 always $`\epsilon=1`$, and in Theorem 2 the same holds eventually on any subsequence with bounded $`m`$. Consider masses in units of a full fiber of $`\pi`$. Let $`D`$ denote the total vacancy on $`I_m`$, and $`L`$ the total mass outside $`I_m`$. The lower bound on $`\mu A`$ gives

```math
L-D\ge \delta_\epsilon-\xi m,\qquad
\delta_1=1/3,\qquad\delta_2=0, \tag{2}
```

where $`\xi=0`$ in Theorem 1 and $`0\le\xi=o(1)`$ in Theorem 2. This follows from $`|I_m|=k+\epsilon-1`$ and the fact that $`\epsilon=2`$ requires $`m\to\infty`$ in the sequence, so the additional term $`1/(3m)`$ can be absorbed in $`\xi`$.

We use the pair bounds of [the local theorem, Section 1](../coprime-middle/local.md#1-pairs-and-counts). Here we record the necessary details. Put

```math
r_0=\prod_{\substack{p\mid n\\p\nmid m}}p,\qquad
\eta(z)=\prod_{p\mid\gcd(z,r_0)}(1-1/p).
```

A lift of a label specifies also a residue $`z\bmod r_0`$. These two coordinates are independent. With one occupied lift fixed in a primitive triple of labels modulo $`m`$, the other two labels have vacancies summing to at least $`\eta(z)`$. Indeed translation or reflection by a point in that lift pairs their elements, a proportion $`\eta(z)`$ of the pairs primitive at all primes. On every such pair at least one element is missing. Equivalently each vacancy is at least the other mass minus $`1-\eta(z)`$.

By symmetry write $`u_b`$ for the mass at either of the outside labels $`k-b,m-k+b`$, $`0\le b\le k`$, and $`H_s`$ for the vacancy at either inside label $`k+1+s,m-k-1-s`$, $`0\le s<|I_m|`$. At a distance $`b`$ write

```math
g_b=\operatorname{rad}\gcd(3b+\epsilon,m)=\operatorname{rad}\gcd(k-b,m),
  \quad
\rho(g_b)=\prod_{p\mid g_b}(1-1/p).
```

For an occupied lift at distance $`b`$ with $`\eta=\eta(z)`$, the aforementioned pair bounds imply

```math
\begin{aligned}
  H_s+H_t&\ge\eta
  &&\text{if }s+t=b+\epsilon-2,\quad \gcd(k+1+s,g_b)=1,\\
  H_{b+c+\epsilon-1}&\ge u_c-(1-\eta)
  &&\text{if }\gcd(3c+\epsilon,g_b)=1.
\end{aligned} \tag{3}
```

These apply whenever all indices are in range. The first pair gives two inside labels whose difference is $`k-b`$, the second adds $`k-b`$ to $`k-c`$. No ordering of $`b,c`$ is required.

Suppose now that $`4b\le k-\epsilon-1`$. Use the first bound in (3) on the two inside ends up to index $`b+\epsilon-2`$, and the second on both ends at the next indices through $`2b+\epsilon-1`$, for $`0\le c\le b`$. These are disjoint positions. At failed gcd tests in the second bound use $`H_{b+c+\epsilon-1}\ge u_c-1`$. By the [counting identity (3) of the local theorem](../coprime-middle/local.md#1-pairs-and-counts) this gives

```math
D\ge 2\sum_{c=0}^b u_c-2(b+1)
  +\eta\rho(g_b)(3b+\epsilon)+\eta 1_{\{g_b=1\}}. \tag{4}
```

Indeed the number of permitted first pairs plus twice the number of permitted values of $`c`$ in the second count is $`\rho(g_b)(3b+\epsilon)+1_{\{g_b=1\}}`$.


## 4. Reaching the vacancy neighborhood

We show that

```math
D<\begin{cases}
  .05m&\text{in Theorem 1 or on a subsequence with bounded }m,\\
  .04m&\text{eventually on any subsequence with }m\to\infty.
\end{cases} \tag{5}
```

In the bounded case of Theorem 2 this and all subsequent statements apply for sufficiently large indices. Take $`\xi<.00009`$. Suppose the applicable bound fails. Since $`L\ge D+\delta_\epsilon-\xi m`$, some outside point satisfies (1). Choose one at the largest distance $`M`$ from the outside endpoints, so

```math
L\le2\sum_{c=0}^M u_c+.00471m.
```

The angular bound gives $`k-M\ge m/4`$, hence $`4M\le k-\epsilon-1`$ since $`k-\epsilon`$ is odd. Write $`g=g_M`$, $`\eta`$ for the lift parameter of the chosen point and $`\rho=\eta\rho(g)`$. From (1), by the product lower bound $`\prod(1-t_i)\ge1-\sum t_i`$,

```math
\rho\ge .890\quad(7\nmid g),\qquad
\rho\ge(6/7)\cdot.913>.7825\quad(7\mid g).
```

Now (2) and (4) give, with $`e=.0048`$,

```math
\begin{aligned}
  D&\le2(M+1)+em-\delta_\epsilon,\\
  (3M+\epsilon)\rho+\eta 1_{\{g=1\}}-2(M+1)+\delta_\epsilon&\le em.
\end{aligned} \tag{6}
```

If $`m\to\infty`$ and $`D\ge.04m`$, the first inequality gives $`M\to\infty`$ and

```math
em\le\frac{2e}{.04-e}(M+1)<.273(M+1).
```

This contradicts the second inequality whose left side grows at least as $`.3475M-O(1)`$.

In the other case, $`\epsilon=1`$ and $`D\ge.05m`$, whence

```math
.0452m\le2M+5/3,\qquad
em\le\frac{e}{.0452}(2M+5/3)<.213M+.178.
```

In particular $`M\ge2`$ as $`m\ge91`$. If $`g=1`$, the left side of the second inequality in (6) is at least $`.67M+.11`$, impossible. If $`g>1`$ and $`7\nmid g`$, we have $`M\ge3`$ since $`3\cdot2+1=7`$. Now the left side is at least $`.67M-.777`$, again impossible. If $`7\mid g`$, then $`M\equiv2\bmod7`$. For $`M\ge9`$ the lower bound $`.3475M-.885`$ suffices. We are left with $`M=2`$, so $`m<126`$ and necessarily $`m=91`$.

### The quotient of order 91

Here $`k=30`$ and

```math
2(u_0+u_1+u_2)\ge D+1/3-em\ge.0452m+1/3>4.44,
```

so each mass exceeds $`.22`$. For $`b=0,1`$ the label $`k-b`$ is coprime to $`m`$. We may choose an occupied lift at each such label with $`\eta\ge.95`$. Indeed by [the probability check](single.py), the probability that the reciprocal sum over the primes dividing $`\gcd(z,r_0)`$ exceeds $`.05`$ is less than $`.16`$. With these lifts the second bound of (3) gives

```math
H_i\ge u_i-.05\quad(i=0,1,2),\qquad H_3\ge u_2-.05.
```

Hence

```math
2(u_0+u_1+2u_2-.2)\le D\le 2(u_0+u_1+u_2)+em-1/3,
```

giving $`u_2<.252`$. But at $`M=2`$ we have $`g=7`$ and $`\eta\ge.913`$. The two bounds of (3) give

```math
H_0+H_1\ge.913,\qquad H_2\ge u_0-.087,\qquad H_3\ge u_1-.087.
```

Thus $`D\ge2(u_0+u_1+.739)`$, forcing $`u_2>.68`$. This contradiction finishes (5).


## 5. Applying the local theorem

For Theorem 1 the vacancy bound (5) contradicts $`\mu A\ge1/3`$ by [the local theorem](../coprime-middle/local.md). This proves the exact bound. The claims in the other branch are those of [the dichotomy](spectrum.md).

For Theorem 2 suppose first that $`m`$ stays bounded along a subsequence. We have $`D<.05m`$, $`\epsilon=1`$, all primes of $`m`$ one modulo three and $`L-D\ge1/3-o(1)`$. The proof of [the local theorem, Sections 1–3](../coprime-middle/local.md) excludes this. We spell out why it still applies.

* The improved vacancy allowance $`.05m`$ uses the factor one in the second line of its (3), needing only the primes of $`m`$ to be one modulo three. The remaining primes of $`n`$ are unrestricted except for coprimality to thirty, which holds eventually.
* As $`L\ge D`$, the proof there up to (9) is unchanged with $`\delta_1`$ on the right replaced by $`1/3-o(1)`$. The numerical contradictions for $`M\ge1`$ have strict margins, including at $`M=21`$ where $`.7(3M+1)>80(M+1)/39-1/3`$. If no good lift is occupied at positive distance, its Section 3 gives $`L-D\le\max(.30,.56/39+.31,2/39+.20)<1/3`$.

It follows that $`m\to\infty`$. Now (5) gives $`D<.04m`$. Call a lift good at distance $`b`$ if $`\eta(z)\rho(g_b)\ge.7`$. By [Section 2 of the local theorem](../coprime-middle/local.md), the total mass in lifts which are not good at positive distances is at most $`D/40`$. This estimate uses no lower bound on $`L-D`$. Let $`M'`$ be the largest positive distance with a good occupied lift, or zero if none. Then

```math
D-o(m)\le L\le2(M'+1)+D/40.
```

For $`M'>0`$ the argument for (7) of that theorem gives $`4M'\le k-\epsilon-1`$, using only the bound on $`D`$. Thus (4) here gives

```math
D\ge L-D/40+.1M'-2.
```

Consequently $`.1M'\le D/40+2+o(m)`$, also valid if $`M'=0`$. Together the inequalities imply $`D=o(m)`$ and then $`L=o(m)`$. This proves the stated approximation, also after restoring the deleted points. $`\square`$

## 6. Replaying the finite checks

Use Python 3.10 or later with its standard library, and a C++ compiler with 32-bit or larger signed integers. Do not disable assertions.

```bash
python3 -B rows.py
python3 -B spectrum.py
python3 -B cycles.py
python3 -B single.py
python3 -B lifts.py
c++ -std=c++20 -O2 orbits.cpp -o orbits
./orbits
```

The last check treats 27,808 combinations of grid, increment, marker and density case. The high-order grid is widened analytically to cover *all* larger character orders. The optimal scores and all comparisons use integers. Replaying the checks does not require finding any of the prices or multipliers in the supplied tables. The cited earlier theorems have their own separate checks.
