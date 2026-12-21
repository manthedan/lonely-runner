# Pulling a character back through a residue projection

[Main results](README.md) · [Marked laws](setting.md) · [Local decoding](decoding.md)

Fix the dimension $`r`$ of $`C`$. Fix also a nonzero rational row in the chosen basis of the [phase of $`C`$](setting.md#2-lattice-phases). In the projection to $`j\bmod p`$, take this same row in the **new** chosen basis and write it as a rational functional $`a`$ on $`U`$ using the original coordinates. Its pullback to the original phase is the character with row

```math
b=a/p.
```

It can acquire a constant phase factor if the hidden origins are changed. The rows used here depend only on the marked components and $`p,j`$.

**Lemma.** For every $`\epsilon>0`$ there is an integer $`M\ge1`$ such that

```math
M p b\in\mathbb Z^r,\qquad M b\notin\mathbb Z^r \tag{3}
```

with probability at least $`1-\epsilon`$ in the following limiting sense. Average over the component, over uniform $`j\bmod p`$, and over $`p\le P`$ with weights proportional to $`1/p`$. The lower limit of the success probability is at least $`1-\epsilon`$ as $`P\to\infty`$.

## 1. The two windows

Use the affine partition at large primes from [prime linearity](../prime-channels/README.md#1-result). In the original basis and some measurable choice of origin, with $`f(y)dy`$-probability tending to one in the averages of the lemma, the finite vector has integral $`p`$ entry and the label satisfies

```math
F(y)\bmod p=\pi_p(L_p(y_p\bmod p)),
```

for a nonzero linear form $`L_p`$ and a permutation $`\pi_p`$. Indeed the exceptional primes in that result have finite reciprocal sum, and there are only finitely many further failures at a typical point. Apply bounded convergence to the normalized prime averages. In another fixed representative the statement remains valid, allowing affine translates of the test. We can use the hidden origins in the original ergodic extension. We will only need that on the residue $`j`$ the condition is one affine hyperplane of index $`p`$.


Choose linear coordinates on the real quotient measurably from each marked component. Up to arbitrarily small failure probability, in the original component the following bounds hold with a fixed sufficiently large $`B`$.

* $`f`$ as a density in these product coordinates is at most $`B`$ relative to real Lebesgue and ordinary finite Haar of $`K^r`$-volume one.
* At least $`1-\eta`$ of its mass is in a translate of

```math
[-B,B]^{r-1}\times(B!)^{-1}K^r,
```

where $`\eta>0`$ can be taken arbitrarily small first. Take $`B`$ integral.

These bounds follow from the hidden density bound, the finite positive change of volume in a given basis and exhaustion of the space. The real and finite positions are denoted $`y_\infty,y_f`$.

In the projected component take another sufficiently large integer $`A`$. Except with arbitrarily small probability uniformly in $`p,j`$, the prescribed character satisfies

```math
\begin{gathered}
|a u|\le A,\qquad
|(a-(a u)L)(y'_\infty-t'_\infty)|\le A,\qquad
A!a(y'_f-t'_f)\in K
\end{gathered} \tag{4}
```

for all positions in some set of projected probability at least $`9/10`$ and one center $`t'`$. Here $`a-(a u)L`$ acts on the real quotient since it kills $`u`$. These are intrinsic bounds in the new basis for the prescribed row. The row, drift and linear maps are fixed within each new component, and the assertions with increasing $`A`$ exhaust full mass by compactness in probability. The projected component law is unchanged.


Transport (4) back by $`y'=y/p`$. Put $`\xi=b u`$ and $`t=p t'`$. By first taking $`\eta`$ small, then taking $`B,A`$ large, we have the following event with lower limiting probability at least $`1-\epsilon/2`$. On the conditional law $`F\equiv j`$, at least half the mass belongs to the original box, satisfies the affine test at $`p`$, and satisfies

```math
|\xi|\le A/p,\qquad |(b-\xi L)(y_\infty-t_\infty)|\le A,\qquad
A!b(y_f-t_f)\in K. \tag{5}
```

Indeed the average over $`j`$ of the conditional failure probabilities for the original box and the affine test gives their original failure probabilities, so use Markov's inequality. The affine test may be declared to fail at all $`p\le B!`$. The set on which all tests hold then has original mass at least $`1/(2p)`$, since the residue has mass $`1/p`$.

## 2. Bounding the denominator

Write $`M_0=(B!)^{-1}K^r`$ for the finite part of the original box. The affine test cuts its translate to a coset of an index-$`p`$ subgroup $`M_1\le M_0`$ containing $`p M_0`$, since $`p>B!`$. The final condition in (5) restricts this further to a coset of

```math
M_2=M_1\cap\{v:A!b v\in K\}.
```

Hence the mass is at most

```math
\frac{B(2B)^{r-1}|M_0|}{p[M_1:M_2]}.
```

Thus $`[M_1:M_2]`$ is bounded by a fixed integer $`J`$. Since $`J!p K^r\subseteq M_2`$, we get $`A!J!p b\in\mathbb Z^r`$ by rationality. Take $`M=A!J!`$.


The real condition bounds the norm of $`b-\xi L`$ in the original quotient coordinates by another fixed constant. Indeed if the largest absolute coordinate of this row is $`R>0`$, the real volume in the box is at most $`(2B)^{r-2}2A/R`$, by slicing. The finite volume is at most $`|M_0|/p`$, so the original mass lower bound gives the claim. With failure probability less than $`\epsilon/4`$ we can bound the norm of the original real coordinate quotient map and the norm of $`L`$ by a deterministic constant. Hence $`b`$ itself is in a fixed bounded set on the remaining event by (5).

In this bounded set only finitely many nonzero rows have $`M b`$ integral. In almost every original component, all of these rows have $`b u\ne0`$ by rational independence. Thus the probability that any of them has $`|\xi|\le A/p`$ tends to zero, also in the stated averages. This proves the lemma.

In particular for large $`p`$ the pulled back character in (3) is nontrivial on the $`p`$-coordinate of $`K^r`$ and is trivial on every coordinate indexed by a different prime not dividing $`M`$. This follows from (1) of [the phase description](setting.md#2-lattice-phases) and the fact that for $`p\nmid M`$, the denominator of $`b`$ has precisely one factor $`p`$.
