# An inverse theorem for rectangles of integer products

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take two coprime integers $`b,c`$ of size about $`N`$. Form a set of products by multiplying $`N`$ positive integers by multipliers of size at most about $`N`$. We count additive rectangles whose two increments are divisible by $`b,c`$, respectively. Near saturation of the count forces many of the starting integers onto one short grid.

## 1. Statement

The two scales satisfy $`N,D\to\infty`$ and $`D=N^{o(1)}`$. Write $`A\lesssim B`$ for $`A\le B D^{o(1)}`$, using $`\gtrsim`$ and $`\asymp_*`$ for the reverse and two-sided comparisons. This convention is stronger than allowing losses $`N^{o(1)}`$. Use the regularity assumption

```math
\max_{1\le a\le N^{10}}\tau(a)\le D^{o(1)}
\tag{1}
```

where $`\tau`$ is the divisor function. This holds for a sufficiently slowly decreasing exponent in $`D=N^{o(1)}`$ by the usual divisor bound. Take coprime positive integers $`b,c\asymp_* N`$. Let $`Z`$ be a list of distinct positive integers with

```math
|Z|\lesssim N,\qquad \max Z\lesssim N^2,\qquad
\max_{z\in Z}\gcd(z,bc)\lesssim1.
```

Put $`P=N/D`$. Form any set $`W`$ of integers $`w=f p z`$ with $`z\in Z`$, $`f,p`$ positive integers satisfying

```math
f\lesssim D,\qquad p\lesssim P,\qquad \gcd(w,bc)\lesssim1.
```

Use uniform losses throughout. There is no primality assumption on either factor.

**Theorem.** Suppose there are $`\gtrsim N^4`$ integer triples $`(t,x,y)`$ with

```math
t,\quad t+b x,\quad t+c y,\quad t+b x+c y\in W.
\tag{2}
```

Then for some positive integer $`g`$,

```math
\#\{z\in Z:g\mid z,\ z/g\le N^{1+o(1)}\}
\ \ge\ N^{1-o(1)}.
\tag{3}
```

Here the conclusion uses ordinary subpowers of $`N`$. The count in (2) is always $`\lesssim N^4`$. Indeed $`|W|\lesssim N^2`$, and any residue class modulo $`c`$ contains $`\lesssim N`$ elements of $`W`$. For each $`z`$ it restricts $`fp`$ to one residue modulo $`c/\gcd(c,z)`$, a modulus of size $`\gtrsim N`$. The same holds modulo $`b`$.

Two ingredients drive the proof.

* [Multiplicity](fibers.md) shows that a near-maximal count persists on products with few representatives per residue modulo $`bc`$. The key count uses two rectangles with a common side.
* A [four-cycle argument](cycles.md) detects a translated progression on one side. Two products sharing $`fz`$ give a rational dilation on shifted coordinates. On a four-cycle the four dilation parameters satisfy an ordinary linear equation and are proportional modulo a large integer. This forces a rational subspace of small height.

## 2. From rectangles to two sets

By [the multiplicity estimate](fibers.md), replace $`W`$ by a subset with $`\lesssim 1`$ representatives per residue modulo $`bc`$, retaining $`\gtrsim N^4`$ rectangles. Choose $`t\in W`$ belonging in the first position of $`\gtrsim N^2`$ rectangles. Put

```math
X=\{x:t+b x\in W\},\qquad Y=\{y:t+c y\in W\}.
```

These are sets of integers of magnitude $`\lesssim N^2`$, each of cardinality $`\lesssim N`$. Each residue modulo $`c`$ occurs $`\lesssim1`$ times in $`X`$, and likewise modulo $`b`$ in $`Y`$. Join $`x,y`$ when $`t+b x+c y\in W`$. Delete vertices of degree less than $`N/L`$ for a sufficiently large $`L=D^{o(1)}`$, chosen so that the total cost is at most half the initial edge count. Denote the remaining sets again by $`X,Y`$.

Assign to each edge a representation

```math
t+b x+c y=p f z.
\tag{4}
```

Each product has $`\lesssim1`$ representations by pairs $`x,y`$ since it fixes $`x\bmod c`$, then $`y`$ given $`x`$.
By [the four-cycle lemma](cycles.md#1-claim), one of $`X,Y`$ has $`N^{1-o(1)}`$ elements in a translated integer progression of length $`N^{1+o(1)}`$.

## 3. Removing the translation

Exchange sides if necessary. Keep $`x=x_0+a i`$ on the indicated progression, where $`a`$ is a positive integer and $`1\le i\le N^{1+o(1)}`$. We have $`N^{2-o(1)}`$ remaining edges by the degree pruning. Form a new graph between $`z`$ and $`y`$ using (4). For fixed $`z,y`$, the product multiplier $`m=pf\lesssim N`$ is fixed modulo $`b/\gcd(z,b)`$ by reduction modulo $`b`$. Hence there are $`\lesssim1`$ choices of $`m`$, each fixing $`x`$. Thus there are $`N^{2-o(1)}`$ edges in the new graph.

By Cauchy–Schwarz there are $`N^{2-o(1)}`$ pairs $`z,z'`$ with $`N^{1-o(1)}`$ common neighbors $`y`$. Indeed the sum of codegrees is at least the square of the number of edges divided by $`|Y|`$, and each codegree is $`\lesssim N`$. Each such pair gives $`N^{1-o(1)}`$ different integer triples

```math
m z-m'z'=b a j,\qquad
1\le m,m'\lesssim N,\quad |j|\le N^{1+o(1)}.
```

Here $`j`$ is the difference of the two progression indices. For fixed $`m,z`$ there are $`\lesssim1`$ choices of $`y`$ by the residue bound on $`X`$.

If the triples have rank one, the primitive generator has height $`N^{o(1)}`$ by counting multiples. There are only $`N^{o(1)}`$ such $`z'`$ for each $`z`$, since $`ba`$ is fixed and the second coefficient is nonzero. Otherwise the triples span a plane. The cross product of the edges of every nondegenerate lattice triangle there is a nonzero integer multiple of the primitive normal. Triangulating with the origin as in [the lattice count](../affine-amplifier/amplifier.md#3-many-representatives-force-a-small-plane), the area bound $`N^{2+o(1)}`$ shows that

```math
\frac{\max(z,z')}{\gcd(z,z')}
  \le\frac{\max(z,z',ba)}{\gcd(z,z',ba)}
  \le N^{1+o(1)}.
```

Fix $`z`$ with $`N^{1-o(1)}`$ such partners. By (1) there is a single value of $`g=\gcd(z,z')`$ retaining $`N^{1-o(1)}`$ partners. This proves (3).

## 4. Finite checks

Run [check.py](check.py) with Python 3.10 or later, leaving assertions enabled.

```sh
python3 -IB check.py
```

The checks compare mixed rectangle counts, common-side counts and type collisions by exact enumeration. They also construct four-cycles of fixed type at several composite and prime moduli, covering all possible pairs of span and projection ranks. For each family the script tests the divisibility of the maximal minors and the primitive coordinates on every nondegenerate simplex. These are finite checks of the proof ingredients.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
