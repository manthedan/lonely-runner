# Growth and the number of triangles

[Main theorem](README.md) · [Rank argument](rank.md) · [Transport](transport.md)

## 1. A minor-closed class

Fix $`0<a<1`$. Consider all finite matroids for which there exists a random subset $`Y`$ of the ground set satisfying

```math
\Pr(S\subseteq Y)=a^{r(S)}
```

for every subset $`S`$. The limiting matroids in the [rank argument](rank.md) belong to this class almost surely. It is minor-closed. For a restriction, intersect $`Y`$ with the smaller ground set. For contraction by $`U`$, condition on $`U\subseteq Y`$ and remove $`U`$, giving exponent $`r(S\cup U)-r(U)`$. A simple rank-two member has size at most $`1+1/a`$, by applying [the Bessel bound (8)](rank.md#2-the-rank-and-its-moments) to a basis.

Suppose $`1/a`$ is not a power of a prime. For any prime power $`q`$, a projective geometry $`\mathrm{PG}(k-1,q)`$ in the class would have

```math
\Pr(Y=\varnothing)=\sum_{S}(-1)^{|S|}a^{r(S)}
  =\prod_{j=0}^{k-1}(1-q^j a).
\tag{9}
```

For the polynomial identity, specialize to $`a=q^{-s}`$ with any integer $`s\ge k`$. Use the projective points killed by a uniform $`s`$ by $`k`$ matrix over the field with $`q`$ elements. The matrix kills the span of $`S`$ with the specified probability, and kills no point precisely when its columns are independent. These infinitely many evaluations suffice. Taking the first $`k`$ with $`q^{k-1}a>1`$ makes (9) negative, since there is no earlier zero factor.

We use the growth rate theorem of Geelen, Kabell, Kung and Whittle in the form of [Geelen and Nelson, Theorem 1.1](https://arxiv.org/pdf/1410.7676#page=2). The class excludes a rank-two uniform matroid and does not contain all matroids representable over any fixed finite field. The only remaining alternatives have at most quadratic growth. Every simple member with $`n`$ points and rank $`r`$ therefore satisfies

```math
n\le C_a r^2.
\tag{10}
```

## 2. Mergers under contraction

We show that the number of ordered triangles, meaning ordered triples of different points of rank two, is

```math
O_a\big(n^{3/2}\log(2n)\big)
\tag{11}
```

for a nonempty simple member. First assume every point is in at least $`d>0`$ unordered triangles. Through each point $`y`$ we may choose at least $`c_a d`$ pairs $`x,z`$ completing such triangles, all these pairs disjoint. Indeed, the other points on the line of $`x,y`$ are bounded in number by the rank-two estimate, so greedily choosing one pair excludes only boundedly many.

Start with the empty flat $`F`$. Pick any $`y`$ outside the flat and replace $`F`$ by the closure of $`F\cup\{y\}`$ until the whole matroid is spanned. There are $`r`$ steps. At each stage partition the original points into $`F`$ and the nonloop parallel classes after contracting $`F`$. Two points outside $`F`$ are together if their addition to $`F`$ increases rank by just one. The partition only coarsens. In particular the whole current class of $`y`$ enters the flat.

If that class has size at least $`c_a d/2`$, charge the step to those newly absorbed points. There are at most $`2n/(c_a d)`$ such steps. Otherwise at most $`c_a d/2`$ of our disjoint pairs meet the class. Each remaining pair consists of points in different nonloop classes. Indeed, if one point were in $`F`$, the other would be parallel to $`y`$ modulo $`F`$, since any two of the three span the third. If both were parallel to each other outside $`F`$, both would be parallel to $`y`$ by the same fact.

Each remaining pair now merges into one class, possibly the flat. Write $`s_F(x)`$ for the current size of the class of $`x`$. For a merging pair of initial class sizes $`b,c`$, the increase in the sum of the logarithms of their class sizes is at least $`\log((b+c)^2/(bc))\ge\log4`$. The pairs are disjoint and all increases are nonnegative. Thus each such step raises $`\sum_x\log s_F(x)`$ by at least $`(c_a d/2)\log4`$. The sum never exceeds $`n\log n`$. Together,

```math
r\ll_a n\log(2n)/d.
```

Combining with (10) gives $`d\ll_a\sqrt n\log(2n)`$. Apply this minimum-degree bound in every successive restriction, deleting a point of minimum triangle degree each time. Summing proves (11).

At radius $`TR`$, for fixed $`R>0`$ and $`T\ge1`$, any limit has second moment of the count at most $`(2TR)^2+2TR`$ by the rank argument. Since $`n^{3/2}\log(2n)\ll n^{7/4}`$, the expected ordered triangle count in that limit is

```math
O_{a,R}(T^{7/4}).
\tag{12}
```

Only a strict power saving over $`T^2`$ will matter.
