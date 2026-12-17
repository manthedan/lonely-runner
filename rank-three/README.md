# A uniform large-cofactor theorem for the rank-three Davenport problem

**AI-assisted preprint for independent review, 17 December 2026.** Write $`C_a=\mathbb Z/a\mathbb Z`$. The Davenport constant $`D(G)`$ is the least length that forces a nonempty zero-sum subsequence in every tuple over $`G`$. Repetitions are allowed.

**Theorem.** There is an effective absolute constant $`Q`$ such that for every prime $`p`$ and every integer $`q\ge Q`$,

```math
D(C_p\oplus C_p\oplus C_{pq})=pq+2p-2.
```

The same threshold works for every $`p`$, including when $`p`$ divides $`q`$. We give an [explicit but extremely large cutoff](constants.md). We leave the general rank-three conjecture and the remaining small-cofactor range open here.

For context, the rank-three problem asks whether $`D(C_a\oplus C_b\oplus C_c)=a+b+c-2`$ for $`1<a\mid b\mid c`$. See [Pop, Rad and Ţurcaş](https://arxiv.org/pdf/2611.20197#page=1) for the use of signed incidence identities and results for mixed prime powers, and [Gao, Geroldinger, Wang and Zeng, Theorem 1.2](https://arxiv.org/pdf/2611.24775#page=2) for large equal invariant factors in fixed rank. The [fixed-summand preprint](../davenport/) treats a different limit in which the two smaller factors are held fixed. We make no priority claim.

### Proof in brief

Project to $`\mathbb F_p^3`$ and pack disjoint projected zero sums of length $`p`$. Their residues in the kernel $`C_q`$ give a common scale. It makes the short projected zero sums have small positive integer weights. Inside a subspace with many disjoint bases we obtain honest integer labels. At most $`90p`$ exceptional terms remain. On the quotient their weights are modular and the dimension is at most two. A weighted cancellation identity then kills every coefficient of a polynomial whose value at $`-1`$ is one.

The main proof below uses these three chapters.

1. [Linear labels and lifting one digit](labels.md) gives the Boolean conventions and two polynomial obstructions to a nontrivial lift modulo $`p^2`$.
2. [Lifting bounded modular discrepancies](lifting.md) constructs a small rational solution to the required linear equations. Short cycles in a finite graph keep the bound uniform in $`p`$.
3. [Weighted cancellation in a line and a plane](cancel.md) combines both inputs. The result also gives a [rational version](cancel.md#4-a-rational-consequence-with-no-size-restriction) for arbitrary lengths without a height bound.

A [separate criterion](small.md) handles some tuples for $`1<q<p`$. The [main finite tests](check.py) and [criterion tests](criterion.py) check algebraic identities and small instances. They are independent of the proof.

### The outside theorem

By [Alon and Dubiner, Theorem 1.1](https://www.tau.ac.il/~nogaa/PDFS/centroid.pdf#page=2), for an effective absolute integer $`A`$ any tuple of at least $`Ap`$ elements of $`H=\mathbb F_p^3`$ contains a zero sum on exactly $`p`$ positions. We may take $`A=2^{40}`$ by the corrected recurrence in [Edel, Elsholtz, Geroldinger, Kubertin and Rackham, Remarks 3.7(1)](https://www.math.tugraz.at/~elsholtz/WWW/papers/papers21edel-elsholtz-etal-dez06.pdf#page=12). All implicit constants below are absolute and effective, allowing dependence on this $`A`$. Take $`q`$ sufficiently large in terms of them.

## 1. A subspace with many additive bases

Taking $`p-1,p-1,pq-1`$ copies respectively of the standard basis vectors supplies a zero-sum-free tuple of length $`pq+2p-3`$. Suppose there is one of length

```math
r=pq+2p-2
```

in $`C_p^2\oplus C_e`$, $`e=pq`$. Project it onto $`H`$ by reducing the last coordinate modulo $`p`$. Write $`y_i`$ for the projected terms and $`c_i\in C_e`$ for the last coordinates. For sets $`I`$ of positions use $`y(I),c(I)`$ for sums. A zero set means $`y(I)=0`$. The residues $`c(I)`$ of such sets are multiples of $`p`$ and are nonzero for every nonempty zero set.

Find a subspace $`W\le H`$ such that at most $`90p`$ terms are outside it and for every proper subspace of $`W`$ at least $`30p`$ of the terms in $`W`$ lie outside that subspace. Start with $`H`$ and restrict to a proper subspace violating the latter condition as long as possible. There are at most three restrictions. The zero subspace cannot be reached, since $`q`$ terms projecting to zero alone force a zero sum by partial sums in $`C_q`$. Write $`k=\dim W\in\{1,2,3\}`$, and let $`h`$ be the number of positions in $`W`$.

There are three disjoint sets $`R_1,R_2,R_3`$ among these positions, each of size at most $`9p`$ and with subset sums covering $`W`$. For each set greedily choose $`k(p-1)`$ disjoint bases. The total number of positions needed is $`3k^2(p-1)<30p`$, so spanning persists. In the group algebra over $`\mathbb F_p`$ the products of $`[y]-1`$ obtained by choosing one term from each of the first $`j`$ bases have degree-$`j`$ parts spanning all homogeneous forms of degree $`j`$ in the truncated polynomial algebra

```math
\mathbb F_p[X_1,\dots,X_k]/(X_1^p,\dots,X_k^p),\qquad [e_i]=1+X_i.
```

Indeed the linear parts from each basis span all linear forms. Lower parts vanish. This works for every $`0\le j\le k(p-1)`$, so the products span the whole group algebra by successive degrees. They are supported on the subset sums, proving coverage.

## 2. A common scale for all short zero sets

A block is a zero set of length $`p`$. Every disjoint collection of blocks gives a zero-sum-free sequence of their residues $`c(I)/p`$ in $`C_q`$ and hence has length at most $`q-1`$. By Alon–Dubiner every collection can be extended greedily to a collection of length at least $`q-A`$. If positions in a fixed set of size at most $`Bp`$ are excluded, the analogous lower bound is $`q-A-B`$, where we fix $`B=2A+200`$.

We record the elementary concentration estimate. In a zero-sum-free sequence of length $`b\ge q-m`$ in $`C_q`$ with $`q>10m`$, all but at most $`2m`$ terms are one generator. Indeed, in any ordering the $`b+1`$ partial sums including zero are distinct. For a matching of unequal pairs, place each pair consecutively. Swapping a single pair changes its intermediate partial sum to a point outside the original list, since the other partial sums stay fixed. All the resulting new points are distinct by swapping the pairs simultaneously. There are thus at most $`q-b-1<m`$ pairs. In a maximal matching all unmatched terms agree. Their multiplicity exceeds $`q/2`$, so their value generates.

Greedily pack blocks inside $`W`$ until fewer than $`Ap`$ positions in $`W`$ remain, and extend to a packing of the entire tuple. This gives $`q-O(1)`$ blocks inside $`W`$, all but $`O(1)`$ having a common generator $`u\in C_q`$ as their residue divided by $`p`$. Multiply the labels $`c_i`$ by an integer inverse of $`u`$ modulo $`q`$, keeping the projected labels $`y_i`$ fixed. On zero sets this maintains the equivalence between vanishing of $`c(I)`$ and a zero sum in the original group. Call the resulting labels $`c_i`$ again. The fixed packing in $`W`$ now has $`q-O(1)`$ blocks with $`c(I)=p`$.

We claim that for **every** nonempty zero set $`I`$ of size at most $`Bp`$,

```math
c(I)=p s_I\quad\text{in }C_e,\qquad 1\le s_I\le 3(A+B). \tag{1}
```

To see this, reserve $`m_0=10(A+B)`$ of the fixed blocks with $`c=p`$. Choose $`m_0`$ fresh disjoint blocks avoiding both $`I`$ and the reserved blocks, possible by the bound on $`q`$ and Alon–Dubiner. Extend the reserved and fresh blocks together to a full packing of size at least $`q-A`$. The reserved blocks may meet $`I`$. The majority residue of this packing divided by $`p`$ is one because the reserved blocks alone outnumber the allowed exceptions. Hence at least $`m_0-2A`$ fresh blocks have residue $`p`$. Next extend the fresh blocks alone avoiding $`I`$ to a packing of size at least $`q-A-B`$. Its majority must again be one since $`m_0-2A>2(A+B)`$. There are at least $`q-3(A+B)`$ unit blocks disjoint from $`I`$. A residue $`s_I\in\{1,\ldots,q-1\}`$ larger than $`3(A+B)`$ could be completed to zero with $`q-s_I`$ of them. This proves (1). Put $`s_\varnothing=0`$.

## 3. Integer labels on the subspace

On each $`R_j`$ choose a subset $`U_j(w)`$ of sum $`w`$ for each $`w\in W`$, taking the empty set at zero. Put $`F_j(w)=c(U_j(w))`$ and $`F=F_1`$. In the circle $`\mathbb R/e\mathbb Z`$, write $`O(p)`$ for an error of circle distance at most a fixed constant times $`p`$. By (1), $`F_i(w)+F_j(-w)=O(p)`$ for distinct $`i,j`$. Comparing two choices against the third shows all three functions agree up to $`O(p)`$. Completing a triple of sums $`w,w',-w-w'`$ then gives

```math
F(w)+F(w')-F(w+w')=O(p).
```

There exists a homomorphism $`\chi:W\to C_e`$ with $`F(w)=\chi(w)+O(p)`$. Indeed let $`D(u,v)`$ be the small real representative of $`F(u)+F(v)-F(u+v)`$. The identity

```math
D(u,v)+D(u+v,w)=D(u,v+w)+D(v,w)
```

holds over the reals since it holds modulo $`e`$ and the four terms are $`O(p)`$ with $`e/p=q`$ sufficiently large. Averaging over $`w`$ gives $`D(u,v)=a(u)+a(v)-a(u+v)`$ for $`a(u)=\mathbb E_w D(u,w)`$. Thus $`F-a`$ is a homomorphism into the circle. Its values are killed by $`p`$, hence lie in $`C_e`$ because $`p\mid e`$.

For each inside position choose the small integer representative $`x_i`$ of $`c_i-\chi(y_i)`$ modulo $`e`$. We claim

```math
|x(U)|\ll p\qquad (U\text{ inside},\ |U|\le (B-9)p). \tag{2}
```

For a set avoiding $`R_j`$ complete with $`U_j(-y(U))`$ and apply (1), giving the bound modulo $`e`$. Any other set splits into its part on $`R_1`$ and the rest, the first avoiding $`R_2`$, so the modular bound holds in general. In particular every individual $`x_i`$ is $`O(p)`$. The bound modulo $`e`$ applies to every prefix of $`U`$. Starting from zero, the real partial sums cannot cross the gaps between the intervals of radius $`O(p)`$ about $`e\mathbb Z`$, because the step sizes are $`O(p)`$ and $`q`$ is sufficiently large. This proves (2) over the integers.

Fix a linear complement to $`W`$ and write $`y_i=(w_i,v_i)`$ with $`w_i\in W`$, $`v_i\in\mathbb F_p^{3-k}`$. The outside positions are precisely those with $`v_i\ne0`$. For each outside subset $`J`$ with $`v(J)=0`$, choose $`U\subseteq R_1`$ of sum $`-w(J)`$ and define

```math
f_J=p s_{U\cup J}-x(U).
```

These are integers of absolute value $`O(p)`$ by (1)–(2), with

```math
f_J\equiv c(J)-\chi(w(J))\pmod e. \tag{3}
```

For every inside $`U'`$ of sum $`-w(J)`$ with $`|U'|\le Ap`$, we also have

```math
x(U')+f_J=p s_{U'\cup J}. \tag{4}
```

Indeed this holds modulo $`e`$ by (3), and both sides are $`O(p)`$ since $`A+90\le B`$ and $`A\le B-9`$. In particular $`f_\varnothing=0`$.

## 4. No wrapping for long zero sets

For any zero set $`I=U\cup J`$, with $`U`$ inside and $`J`$ outside, define the lifted weight

```math
L(I)=x(U)+f_J.
```

It is congruent to $`c(I)`$ modulo $`e`$. We prove that

```math
p\le L(I)\le p(q-1)\qquad (I\ne\varnothing). \tag{5}
```

In a block packing of the inside positions with fewer than $`Ap`$ inside terms left, the number of blocks is $`q-O(1)`$. Each block $`D`$ has $`x(D)=p s_D`$ by (4), with $`1\le s_D\ll1`$. For the fixed inside packing from §2 all but $`O(1)`$ of these weights $`s_D`$ are one. The total of all inside $`x_i`$, divided by $`p`$, is therefore $`q+O(1)`$, using (2) for the remainder. This total is independent of the packing. Hence **every** inside packing with fewer than $`Ap`$ terms left has $`\sum_D s_D=q+O(1)`$, so $`\sum_D(s_D-1)=O(1)`$. Every partial packing extends to one of these by Alon–Dubiner. Thus it too has bounded total excess over one per block.

Pack $`U`$ until its remainder $`U'`$ has fewer than $`Ap`$ positions. By (4),

```math
L(I)/p=\sum_{D\text{ packed in }U}s_D+s_{U'\cup J}.
```

The right side is positive for $`I\ne\varnothing`$ and is at most $`q+O(1)`$. If it is $`q+t`$ for $`t\ge0`$, then $`t=O(1)`$ and there are $`q-O(1)`$ unit blocks in this packing by the bounded excess. Removing $`t`$ such blocks leaves a nonempty zero set with $`c`$-sum zero modulo $`e`$, impossible. This proves (5).

## 5. The alternating sum

Over $`\mathbb F_p`$ set

```math
P(z)=\sum_{y(I)=0}(-1)^{|I|}(1+z)^{L(I)}.
```

By (5) this is a polynomial of degree at most $`e-p`$, with $`P(-1)=1`$. For $`w\in W`$ put

```math
F_l(w)=\sum_{U\text{ inside}:\ y(U)=-w}(-1)^{|U|}\binom{x(U)}l.
```

This function is represented by a polynomial of degree at most $`l+k(p-1)-h`$ in the coordinates of $`w`$, with negative degree meaning zero. Indeed the indicator of $`y(U)=-w`$ is the product of $`k`$ factors of degree $`p-1`$ in $`w`$ and the Boolean positions. By [the Boolean calculation](labels.md), the binomial is a Boolean polynomial of degree at most $`l`$ by taking the coefficient of $`z^l`$ in the product of the individual binomial series. Alternating over all $`h`$ inside positions requires all their Boolean variables in the monomial, leaving the asserted degree.

For $`0\le j\le e-p`$, the coefficient $`[z^j]P`$ is a sum over $`0\le l\le j`$ of terms

```math
\sum_{J\text{ outside}:\ v(J)=0}(-1)^{|J|} F_l(w(J))\binom{f_J}{j-l}.
```

The outside tuple has $`n=r-h\le90p`$ nonzero labels $`v_i`$ in dimension $`3-k\le2`$. Its weights obey (3) and $`|f_J|\ll p`$. The [weighted cancellation proposition](cancel.md) applies with the outside labels $`c_i-\chi(w_i)`$ since $`q=e/p`$ is sufficiently large. Indeed the degree budget of each summand is at most

```math
j-l+l+k(p-1)-h\le e-p+k(p-1)-h=n-(3-k)(p-1)-1.
```

Thus all coefficients vanish, contradicting $`P(-1)=1`$. This proves the theorem. $`\square`$
