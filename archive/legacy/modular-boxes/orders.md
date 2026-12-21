# Congruences at arbitrary additive orders

[Main results and proof index](README.md)

Let $`g\ge1`$ and $`W`$ be a set of at most $`N`$ integers. Put

```math
d_v=g/\gcd(g,v),\qquad
r_v=\#\{w\in W:w\equiv v\pmod g\}.
```

Thus $`d_v`$ is the additive order of $`v`$ modulo $`g`$ and $`r_v`$ is the number of labels at its residue.

## 1. Removing nonunit factors

Assume $`g\le N^C`$ for a fixed $`C`$, and suppose $`N^{2-o(1)}`$ ordered pairs $`(v,w)`$ in $`W^2`$ satisfy

```math
av\equiv bw\pmod g,\qquad 0<|a|,|b|\le KN \tag{1}
```

for fixed $`K>0`$, with

```math
d_v>N^{3+\xi} r_v,\qquad d_w>N^{3+\xi}r_w \tag{2}
```

for some fixed $`\xi>0`$. Exact product equalities may also count. We will prove the box conclusion of Theorem 3.

Choose witnesses in (1). The common residue $`av\equiv bw`$ has some additive order $`M`$. Write

```math
D=d_v,\qquad D'=d_w,\qquad
e=\gcd(D,a),\qquad f=\gcd(D',b).
```

Then $`D=Me`$ and $`D'=Mf`$. There are $`N^{o(1)}`$ possible triples $`(D,D',M)`$ since they are divisors of $`g`$. Fix a triple supporting $`N^{2-o(1)}`$ ordered pairs. Use $`D`$ for the order on the left and $`D'`$ on the right. In particular $`e,f\le KN`$ and $`M>N^{2+\xi}/K`$.

Set

```math
x=\frac{v}{g/D},\qquad z=\frac{w}{g/D'}.
```

These are integers coprime to $`D,D'`$ respectively. Dividing the congruence by $`g/M`$ gives

```math
(a/e)x\equiv(b/f)z\pmod M.
```

Both coefficients are units modulo $`M`$ by the definitions of $`e,f`$. Thus $`x/z`$ has a lift of numerator at most $`P=KN/f`$ in absolute value and denominator at most $`Q=KN/e`$.

On the left, coincidence of the $`x`$ modulo $`M`$ is equivalent to coincidence of the $`v`$ modulo $`g/e`$. Such a class is made of at most $`e`$ classes modulo $`g`$. By (2) its number of participating labels is at most

```math
eD N^{-3-\xi}=e^2 M N^{-3-\xi}.
```

The corresponding bound on the right is $`f^2 M N^{-3-\xi}`$. With $`L`$ the larger of the actual maximum multiplicities on the two sides, this gives

```math
\frac{(P Q)^2 L}{N M}
  \le K^4 N^{-\xi}\frac{\max(e^2,f^2)}{e^2 f^2}
  \le K^4 N^{-\xi}.
```

Consequently [the two-list descent](lifts.md#3-descent-with-two-lists) applies with margin $`\xi/2`$ and $`N^\rho=L`$. Its proof is uniform for $`\rho\in[0,1]`$, using only the bound on the left of this last display.

If the left list gives the box, it contains $`N^{1-o(1)}`$ labels with a common order $`D=Me`$ and

```math
\frac{v}{g/D}\bmod M\in Q_M(h;A,B),\qquad
eAB\le N^{1+o(1)}. \tag{3}
```

For the right list use $`D',f`$ in place of $`D,e`$. Every selected label satisfies (2) for its own residue. The factor $`e`$ in (3) accounts for passing from the full order $`D`$ to the modulus $`M`$.

## 2. Application to almost covers

Take the setting of Theorem 3 with $`W=V\setminus g\mathbb Z`$. Now $`g`$ and the original speeds can be arbitrarily large. Use [polynomial normalization](../fixed-height/README.md) to obtain a sublist consisting of multiples of a positive integer $`q`$ whose quotients form a set $`V'`$ in $`[1,N^C]`$ for fixed $`C`$, still almost covering. Its short progressions contain $`o(N)`$ labels, since multiplying one such progression by $`q`$ gives another of the same length. Hence $`|V'|\ge(3/4-o(1))N`$ by [the retained mass bound](../scale-mass/README.md).

Put $`l=\gcd(g,q)`$ and $`g'=g/l`$. For $`v=qv'`$ we have

```math
g\mid v\iff g'\mid v',\qquad
  \frac{g}{\gcd(g,v)}=\frac{g'}{\gcd(g',v')}.
```

The normalized outside set $`W'=V'\setminus g'\mathbb Z`$ has at most $`|W|`$ labels. Thus $`V'`$ contains some multiple of $`g'`$ for large $`N`$, implying $`g'\le N^C`$. The normalized multiples still leave a positive measure uncovered, uniformly bounded away from zero. Indeed multiplication of all speeds by $`q`$ preserves avoidance measure, and these multiples lift into the original set of multiples.

By [the short congruence alternative](../near-half/modular.md) there is a fixed $`K\ge1`$ such that at least $`N^2/K`$ ordered pairs of outside labels in $`W'`$ satisfy (1) with modulus $`g'`$ for all sufficiently large $`N`$. If at least $`N/(4K)`$ original outside labels have $`d_v\le N^{3+\xi}r_v`$, the first conclusion holds. Otherwise discard from $`W'`$ all labels coming from such original labels. This loses fewer than $`N^2/(2K)`$ ordered pairs. The remaining pairs satisfy both inequalities in (2) for $`g'`$, since additive order is preserved and residue multiplicities can only decrease on the normalized sublist.

Section 1 supplies the box (3) for $`g'`$. On returning to the original list the parameters $`D,e,M,A,B`$ are unchanged. Indeed

```math
\frac{v}{g/D}=\frac{q}{l}\cdot\frac{v'}{g'/D},
```

and $`q/l`$ is a unit modulo $`g'`$, hence modulo $`M`$. It simply multiplies the scale of the box. This proves Theorem 3, including (2) for the selected original labels.

## 3. A large prime

Suppose $`g`$ is prime, $`g>N^{3+\xi}`$ for fixed $`\xi>0`$ and each outside residue has multiplicity $`N^{o(1)}`$ or less. Every outside label is a unit, and the coefficient cap $`KN`$ is below $`g`$ for large $`N`$. Thus any $`(\delta-o(1))N^2`$ pairs in (1) give a single box of area at most $`N^{1+o(1)}`$ containing at least $`(\Lambda(\delta)-o(1))N`$ outside labels, by Theorem 2 directly.

In the setting of Theorem 3 these pairs exist for some fixed $`\delta>0`$ and $`K`$ by [the congruence alternative](../near-half/modular.md) on the original speeds. This version needs no polynomial normalization. With arbitrary multiplicities and $`g>N^{4+\xi}`$, Theorem 1 still gives $`N^{1-o(1)}`$ outside labels in one box modulo $`g`$.
