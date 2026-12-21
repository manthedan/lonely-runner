# Sum-free sets above one third

This note proves the structural input to the [weighted theorem](README.md). Throughout, a sum-free set is disjoint from its sum with itself. In particular zero is absent. Write $`C_m=\mathbb Z/m\mathbb Z`$. When $`m=3c-1`$, let

```math
I_m=\{c,\ldots,2c-1\}\subset C_m.
```

When $`h\equiv1\bmod3`$, let $`J_h`$ consist of the residues strictly between $`h/3`$ and $`2h/3`$, so $`|J_h|=(h-1)/3`$. This includes $`J_1=\varnothing`$. Both are the residues in the half-open middle third in their respective groups.

## 1. The covering interval

**Lemma 1.** If $`A`$ is sum-free in a finite abelian group $`L`$ and $`|A|>|L|/3`$, then there is a surjection $`\pi:L\to C_m`$ for $`m=3c-1`$ such that

```math
A\subseteq \pi^{-1}(I_m),\qquad
|A|=(c-\delta)|\ker\pi|,\qquad 0\le\delta<1/3. \tag{1}
```

In particular each indicated coset is more than two-thirds full. The order $`m`$ is unique.

We use Kneser's addition theorem and [Kemperman's structure theorem in the form of Lev, Theorem C](https://arxiv.org/pdf/math/0508179#page=6). Here the stabilizer of a set is the group of translations preserving it. Kneser's theorem gives $`|X+Y|\ge |X+H|+|Y+H|-|H|`$ for nonempty finite sets with $`H`$ the stabilizer of their sum.

**Proof.** Factor out the stabilizer $`K`$ of $`A+A`$ and let $`S`$ be the image of $`A`$. The sum $`S+S`$ is aperiodic and disjoint from $`S`$ because $`A+A`$ was a union of $`K`$-cosets. Write $`m=|L/K|`$ and $`c=|S|`$. Then $`m\ge3c-1`$ by Kneser, while $`c>m/3`$. Thus $`m=3c-1`$ and $`S+S`$ is the complement of $`S`$.

The difference set $`S-S`$ is disjoint from $`S\cup(-S)`$. Let its period group have order $`h`$. If $`S`$ meets $`b`$ cosets of this group, Kneser gives $`|S-S|\ge(2b-1)h`$. Disjointness from $`S`$ therefore gives $`m\ge(3b-1)h`$ and $`bh-c\le(h-1)/3`$. Thus in every occupied coset more than half the elements are in $`S`$. Adding any two occupied cosets produces a full coset in $`S+S`$, so $`h=1`$. Now $`|S-S|\ge2c-1`$, forcing $`S=-S`$ and equality in this bound.

For $`c=1`$ the assertion is immediate. Otherwise apply Kemperman's theorem to $`(S,-S)`$. If the pair is not elementary, the theorem supplies a nonzero proper subgroup such that each set consists of full cosets and one exceptional occupied coset, and the sum of the two exceptional cosets has a unique representation in the quotient. Each exceptional coset is genuinely partial, since $`S`$ is aperiodic. They are opposite, so their sum in the quotient is zero. This has at least two representations, since $`S`$ cannot lie in one coset of a proper subgroup by $`|S-S|=2c-1>m/2`$.

Of the four elementary types, type I needs a singleton, and types III and IV need a subgroup of order $`2c-1`$ or $`2c`$. Neither order is possible. Thus $`S`$ is an arithmetic progression with step of order at least $`2c-1>m/2`$. The quotient is cyclic. In the coordinate that makes the step one, $`S`$ starts at some $`u`$ and the complementary interval $`S+S`$ starts at $`2u`$, so $`2u=u+c\bmod m`$. This gives (1).

Finally suppose there is a second such quotient of order $`b`$. If $`\ker\pi`$ has nontrivial image of size $`d`$ there, then each of its cosets has at most the fraction $`\lceil d(b+1)/(3b)\rceil/d\le2/3`$ in the inverse image of $`I_b`$. This contradicts (1). Thus the second map factors through $`C_m`$. The image of $`I_m`$ has size $`\min(c,b)`$, which exceeds $`(b+1)/3`$ if $`b<m`$. This proves uniqueness.

## 2. Restriction and individual rows

If we restrict (1) to $`dL`$ for squarefree $`d`$ with all prime factors congruent to two modulo three, the image has order $`m'=m/\gcd(m,d)`$. In the induced cyclic coordinate the interval becomes $`I_{m'}`$ if $`m'\equiv2\bmod3`$, and $`J_{m'}`$ otherwise. This follows by identifying the subgroup of order $`m'`$ with multiples of $`m/m'`$. In particular if the restriction still has density above one third, its order in Lemma 1 is $`m'`$.

We will also use a bound on translated rows. Suppose $`H\le L`$, $`A`$ is sum-free in $`L`$ and $`A\cap H`$ satisfies (1) in $`H`$, with kernel $`K`$. In any $`H`$-coset identify the $`K`$-cosets, called labels, with $`C_m`$ by choosing an origin. Let $`f(j)`$ be the relative density in label $`j`$.

**Lemma 2.** Every row has $`\sum_j f(j)\le c`$, so its relative density is at most $`c/m`$.

Indeed, if two occupied labels differ by a member of $`I_m`$, each has density at most $`\delta`$. Translating one point from either label against the dense difference label in $`H`$ proves this, since $`I_m=-I_m`$. Call labels with $`f>\delta`$ heavy. If there are none, the sum is at most $`m\delta<c`$. Otherwise the heavy labels have pairwise circular distances at most $`c-1`$, and occupy an arc of diameter $`b\le c-1`$. To see this, take one of them at zero and use representatives in $`[-c+1,c-1]`$. The two extremes have ordinary distance at most $`c-1`$ since $`3(c-1)<m`$. All occupied labels must be within distance $`c-1`$ of both extremes. This allows at most $`2(c-1-b)`$ labels beyond their arc, all light. The sum is at most $`b+1+2(c-1-b)\delta\le c`$.
