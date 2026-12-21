# Dense short relations force a common planar progression

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take three lists of integers. If a family of triples of nearly maximal size admits relations of height at most $`N^{1+o(1)}`$, then above the quadratic threshold many of the triples lie in a single generalized arithmetic progression of rank two and size $`N^{1+o(1)}`$. The progression remains proper after expanding both side lengths by more than $`N`$. There is no multiplicity condition on the coefficients. An arbitrary-height version allows a divisor for each label. We show why divisors can be necessary and give two hypotheses under which they may be removed.

## 1. Statement

Fix $`C_0>0`$, $`\epsilon>0`$. Each list consists of at most $`N`$ distinct positive integers bounded by $`N^{C_0}`$. The three lists may overlap. For a triple $`x,y,z`$ write

```math
G=\gcd(x,y,z),\qquad D=\max(x,y,z)/G.
```

We consider triples with $`D\ge N^{2+\epsilon}`$ and a primitive integral relation

```math
Ax+By+Cz=0,\qquad ABC\ne0,\qquad h=\max(|A|,|B|,|C|)\le N^{1+o(1)}. \tag{1}
```

Such a relation is unique up to sign for large $`N`$. Indeed the cross product of two independent relations would be a nonzero integer multiple of $`(x,y,z)/G`$, impossible at these heights.

**Theorem 1.** Given a family of $`N^{3-o(1)}`$ such triples, there are integers $`a,b,I,J>0`$ such that the progression

```math
P=\{ia+jb:i,j\in\mathbb Z,\ |i|\le I,\ |j|\le J\}
```

has the following properties.

* Its size $`(2I+1)(2J+1)`$ is $`N^{1+o(1)}`$. The displayed parametrization is injective even for $`|i|\le N^{1+\epsilon/2}I`$, $`|j|\le N^{1+\epsilon/2}J`$.
* At least $`N^{3-o(1)}`$ triples of the family lie in $`P^3`$. On the triples so obtained,

```math
|A|,|B|,|C|=N^{1+o(1)},\qquad
  \frac{\gcd(x,y)}{G},\frac{\gcd(y,z)}{G},\frac{\gcd(z,x)}{G}=N^{o(1)}. \tag{2}
```

For each of the three lists $`V`$, the set $`S=V\cap P`$ has additive energy $`N^{3-o(1)}`$. Indeed $`|S|\ge N^{1-o(1)}`$ and $`|S+S|\le (4I+1)(4J+1)`$, so Cauchy–Schwarz gives this many solutions of $`s_1+s_2=s_3+s_4`$ in $`S`$.

The index vectors of a triple obtained in the theorem satisfy the same relation by the enlarged injectivity. They span the plane since collinear indices of size at most $`N^{1+o(1)}`$ would give $`D\le N^{1+o(1)}`$. In particular $`|C|`$ divides the absolute determinant of the first two index vectors, which is nonzero by $`ABC\ne0`$. This gives an alternative derivation of [the quadratic threshold with one opposite multiplier](../one-multiplier/README.md#1-statement) for relations with nonzero coefficients. The determinant has only subpower many divisors.

**Theorem 2.** Fix also $`\eta>0`$. There exists $`\delta>0`$ such that for all sufficiently large $`N`$, among these triples with $`h\le N^{1+\delta}`$ all but at most $`N^{3-\delta}`$ satisfy

```math
\min(|A|,|B|,|C|)\ge N^{1-\eta},\qquad
\max(\gcd(x,y),\gcd(y,z),\gcd(z,x))\le G N^\eta,
```

and each surviving triple is contained in $`P^3`$ for one of at most $`N^\eta`$ progressions as in Theorem 1, each of size at most $`N^{1+\eta}`$, with the same enlarged injectivity.

Indeed with some sufficiently small $`\delta>0`$, any subfamily larger than $`N^{3-\delta}`$ has at least $`N^{3-\eta}`$ triples satisfying all the conclusions in one such progression. Otherwise take $`\delta\downarrow0`$ and a sequence of counterexamples to contradict Theorem 1. Repeatedly remove such groups of triples. The initial size is at most $`N^3`$.

For example, if **one** of the lists has additive energy at most $`N^{3-\kappa}`$ for fixed $`\kappa>0`$, there are at most $`N^{3-\delta}`$ such triples for some $`\delta>0`$ even at height $`N^{1+\delta}`$. This also follows directly from Theorem 1 by diagonalization. The results concern dense families of triples. A shorter primitive relation can supply many multiples, so counting relations with repetition would change the hypothesis.

## 2. Unrestricted speeds and harmonic degrees

[Theorem 3](divided.md#1-statement) removes the bound $`N^{C_0}`$ on the original speeds. On a family of full exponent, each speed $`v`$ becomes a member of a common planar progression of size $`N^{1-\lambda+o(1)}`$ upon multiplication by an integer $`L_v=N^{\lambda+o(1)}`$ dividing its coefficient, for some $`0\le\lambda\le1`$. The progression remains proper upon expansion by $`N^{1-\lambda+\epsilon/2}`$. For each fixed $`\lambda>0`$ the [reciprocal example](divided.md#5-why-the-divisors-can-be-necessary) has additive energy only $`N^{3-\lambda+o(1)}`$.

If the reduced pair heights within each list exceed the largest relation height in use, Theorem 3 gives an ordinary progression as in Theorem 1. A different sufficient condition uses only a single bound on the degree at a harmonic, as in [the Fourier collision problem](../harmonic-caps/README.md).

**Corollary 4.** Allow unrestricted speeds. Suppose that among $`N^{3-o(1)}`$ triples as in (1), at each fixed $`x`$ and each prescribed $`|A|`$ there are at most $`N^{1+o(1)}`$ triples. Then the progression and additive energy conclusions of Theorem 1 still hold.

Indeed in the conclusion of Theorem 3 each first label has at most $`N^{1-\lambda+o(1)}`$ choices of the absolute coefficient, by $`L_x\mid A`$. Thus $`\lambda=0`$ in the limit. Fix each denominator on its own mode and use the [final change of lattice](divided.md#4-the-progression).

For example fix $`\epsilon,\kappa>0`$. Let one of three lists at arbitrary heights have additive energy at most $`N^{3-\kappa}`$. Then there is a $`\delta>0`$ such that among relations

```math
k x+l y+r z=0,\quad klr\ne0,\quad
\max(|k|,|l|,|r|)\le N^{1+\delta},\quad
D\ge N^{2+\epsilon},
```

any selection of distinct such tuples with at most $`N^{1+\delta}`$ per $`(x,k)`$ has at most $`N^{3-\delta}`$ members with $`\gcd(|k|,|l|,|r|)\le N^\delta`$. Otherwise take $`\delta\downarrow0`$ on a counterexample sequence. At each triple all relations are proportional by the cross product test. There are only $`N^{o(1)}`$ indicated multiples per primitive choice, and at most $`N^{1+o(1)}`$ primitive triples for fixed $`x,|A|`$ by summing the harmonic bound over the signed multiples. Corollary 4 would give additive energy $`N^{3-o(1)}`$ in each list.

## 3. Argument

1. [A second rational solution](solution.md) applies the projective construction and modular sample of the [dense quadratic theorem](../cube-charts/README.md). A second solution must exist, since rigidity would imply an impossible short relation. Its three ratios to the first solution are pairwise distinct on the retained edges.
2. [One integral lattice](lattice.md) turns the two solutions into three lists of integral points in the plane. For each triple the primitive relation after a denominator adjustment is exactly the vector of signed minors in a basis of the lattice it generates. A cyclic quotient at each pair lets us fix one lattice.
3. [Area and properness](box.md) uses a triple with many common neighbors to force large determinants, control the denominator adjustments and find a common box. This finishes the proof of Theorem 1.
4. [Arbitrary heights](unbounded.md) uses a fixed triple of anchors and extends the modular argument to rational labels. [The divided progression](divided.md) proves Theorem 3 and gives the example.

Run the [finite checks](checks.md) with Python 3.10 or later and assertions enabled.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
