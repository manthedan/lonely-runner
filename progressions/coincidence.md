# A sparse set rarely shares centers with the rows of a bounded-volume progression

[Main results and proof index](README.md)

No height assumption or power lower bound on the growing side lengths is needed.

Say $`W_N`$ is progression-sparse if $`|W_N|\le N`$ and its intersection with every generalized progression of fixed rank and volume $`O(N)`$ has $`o(N)`$ elements, uniformly for any fixed rank and volume bound. At the rational centers $`n/w`$ of $`W_N`$ retain at most one label per center, with no other condition. Let $`A_p(t)`$ count the retained intervals of radius $`1/(pNw)`$. For a generalized progression $`P`$ as above let $`B_{p,K}(P)`$ denote the event

```math
\exists x\in P\setminus\{0\},\qquad \|x t\|\le K/(pN).
```

**Lemma.** For fixed $`p\ge1,K>0`$, uniformly for $`P`$ of rank at most $`d`$ and volume at most $`C N`$,

```math
\limsup_{N\to\infty}\mathbb E A_p\mathbf1_{B_{p,K}(P)}
  \le 4 K C/p^2. \tag{1}
```

The contribution from coincidences of rational centers is $`o(1)`$ for each fixed $`p,K`$. The distinct-center contribution in (1) follows by summing the elementary overlap bound $`4K/(p^2N^2)`$ per label pair. Indeed for two labels $`v,w`$ (using absolute values) the displacements of the full grids have spacing $`1/\operatorname{lcm}(v,w)`$ with multiplicity $`\gcd(v,w)`$. The overlap at a nonzero signed displacement is bounded using the convolution of the two interval indicators on the line, summed over integer translates. This convolution is even and decreasing for positive arguments. Omitting displacement zero and comparing each side of the mesh sum to the integral gives at most $`vw`$ times the product of the interval lengths, as claimed. The remainder of the proof concerns coincidences.

## 1. A divisor window

The natural density of integers having a divisor in $`[X,X^{1+\xi}]`$ obeys

```math
\lim_{\xi\downarrow0}\limsup_{X\to\infty}
\Pr(\exists d\mid n:\ X\le d\le X^{1+\xi})=0. \tag{2}
```

Here probabilities concern uniform integers in natural density, equivalently independent geometric prime valuations. The following elementary proof is included to avoid a sharp divisor theorem.

Fix small $`\xi>0`$ first and take $`X\to\infty`$. The expected log of the part of $`n`$ supported on primes $`\le X^b`$ is $`O(b\log X)`$ for each fixed $`b>0`$, by $`\sum_{p\le Y}\log(p)/(p-1)\ll\log Y`$. Thus except on a set of upper density $`O(\xi^{1/10})`$, any divisor in the proposed window needs a prime $`\ge X^{\xi^{1/10}}`$, and its part supported on primes $`\le X^\xi`$ has log at most $`\xi^{9/10}\log X`$. Indeed apply Markov separately at $`b=\xi^{1/10}`$ and $`b=\xi`$. Repeated prime factors above $`X^\xi`$ and up to $`X^{1+\xi}`$ cost $`o_X(1)`$. The number of distinct primes of $`n`$ in

```math
I=(X^\xi,X^{1+\xi}]
```

has mean $`\log(1/\xi)+O(1)`$ by the prime reciprocal sum and variance at most its mean. Outside a further negligible set as $`\xi\downarrow0`$ it is at most $`J=\lceil1.05\log(1/\xi)\rceil`$.

For each candidate large prime $`p\ge X^{\xi^{1/10}}`$ in $`I`$, a subset of the other observed primes must have sum of normalized logarithms $`b'`$ with

```math
1-\xi^{9/10}\le b'+\log p/\log X\le1+\xi.
```

Charge the event by $`1/p`$ times the probability of this subset condition on the other primes with their number at most $`J`$, by independence. Sum these charges using one common experiment of observing the primes in $`I`$. A realization with more than $`J+1`$ primes contributes nothing. Otherwise there are at most $`2^{J+1}`$ candidate subsets, allowing all subsets for an upper bound. For each subset the sum of $`1/p`$ in the allowed log window is $`O(\xi^{8/10})+o_X(1)`$ uniformly by Mertens' estimate and the lower limit $`\xi^{1/10}`$ on normalized log. The product tends to zero since $`1.05\log 2<0.8`$. This proves (2). In particular fixed-ratio divisor windows have vanishing density at large scale.

## 2. Normalizing a coincidence

Pass to a subsequence. A progression with $`o(N)`$ terms has negligible coincident cost by charging the row intervals. Split off bounded sides and order the rest, writing, with integer coefficients,

```math
x=D(a_0+a_1 j_1+\cdots+a_d j_d),\qquad 0\le j_i<L_i,
  \qquad L_1\le\cdots\le L_d,\qquad \prod_i L_i\asymp N.
```

All $`L_i\to\infty`$. Use the gcd $`D>0`$ of the coefficients so the $`a_i`$ together with $`a_0`$ are coprime. Zero steps may be dropped or give a negligible number of distinct rows. Assume $`d\ge1`$ and all steps nonzero. It suffices to consider absolute row speeds and choose a single interval from the row family at each common center, the longest one.

Let $`B=\max(|a_0|,\max_i |a_i| L_i)`$. For $`0<\delta<1/2`$, the rows with $`|x|<\delta D B`$ number $`O_d((\delta+1/L_1)N)`$. Indeed if one exists, some varying coefficient times its side length is $`\gg_d B`$, and we fix all other indices. Charge their own lengths. On the remaining rows $`|x|\asymp_{d,\delta}DB`$. We may restrict to

```math
w\asymp DB
```

with arbitrarily small loss. Indeed outside any sufficiently large fixed ratio range the smaller interval length at a common center is an arbitrarily small multiple of the larger, up to fixed $`K,\delta,d`$. Both retained families have bounded total lengths. Constants below may depend on the fixed comparisons.

At $`n/w=m/|x|`$ write $`w/|x|=r/s'`$ in lowest terms. Then $`r\mid n`$, $`s'\mid m`$ and $`r\asymp s'`$. Lift centers to $`[0,1)`$ throughout. The cost for $`r>JN`$ is $`O_C(1/J)`$ by charging each $`w`$ the fraction of its numerators divisible by some such $`r`$, a union over $`O_C(N)`$ rows. Fix $`J`$.

## 3. Splitting by denominator size

Take $`A>2`$ large, to be sent to infinity after the $`N`$ limit. Write $`F_i=\prod_{j\le i}L_j`$, $`F_0=1`$. Split into the first range $`1\le r\le F_1^A`$ and the further ranges $`F_{i-1}^A<r\le F_i^A`$ for $`2\le i\le d`$. These exhaust $`r\le JN`$ eventually.

On range $`i`$ let $`F=F_{i-1}`$ and fix the first $`i-1`$ indices as a tuple $`y`$, with $`F`$ possibilities. Put

```math
H=\gcd(a_i,\ldots,a_d),\quad h_y=a_0+\sum_{j<i} a_j y_j,
  \quad G_y=(H,h_y),\quad
a=\frac{h_y+\sum_{j\ge i}a_j j_j}{G_y}.
```

The long-coordinate linear form $`a`$ has coprime coefficients including its constant. Uniformly in $`y`$, when the long indices are uniform and $`m`$ is uniform modulo $`|x|=D G_y|a|`$ for nonzero rows, the largest common divisor of $`m,a`$ up to any fixed multiple of $`F_i^A`$ is tight. For a prime $`l`$ up to this bound, either no row is divisible by $`l`$ or one varying coefficient is a unit and the fraction of divisible rows is at most $`1/l+1/L_i`$. Thus the probability that a prime $`l>T`$ up to the bound divides both is at most

```math
\sum_{T<l\ll F_i^A}(1/l+1/L_i)/l
  \ll 1/T+O_A(\log L_i/L_i),
```

using $`F_i\le L_i^d`$. For the finitely many smaller primes each common power $`l^b`$ has probability at most $`1/l^b`$. Zero rows may simply contribute zero in these estimates. This proves the tightness.

Write $`w/(D G_y)=b/c`$ reduced and $`g=(b,|a|)`$. Then

```math
r=b/g,\qquad q=|a|/g,\qquad s'=cq,\qquad r|a|=bq.
```

Since $`q\mid m`$ and $`q\le s'\ll F_i^A`$, tightness, charged to the row centers, allows $`q\le T_0`$ at arbitrarily small loss for a fixed large $`T_0`$. In particular $`r\asymp c`$, with constants now depending on $`T_0`$.

If $`i=1`$, $`G_y=1`$ and $`c=D/(D,w)`$ depends only on $`w`$. Large $`c`$ costs arbitrarily little by the fixed-ratio case of (2), since all relevant divisors $`r`$ divide $`w`$ and must divide $`n`$. The fraction of such $`n\bmod w`$ is bounded by the natural density in (2), by periodicity. Otherwise $`w=|x|r/(cq)`$ belongs to finitely many fixed rational dilates of the original progression or its negative. Integer terms of such a dilate lie in a bounded union of progressions of volume $`O(N)`$ by partitioning the original indices by residues modulo the fixed denominator. Progression sparsity excludes this case up to $`o(N)`$ labels.

## 4. The two possibilities on later ranges

Suppose $`i\ge2`$ and put $`B_d=2d+3`$.

If $`H>F^{B_d}`$, then for all but $`o(F)`$ short tuples $`y`$ one has $`H/G_y>F^2`$. Indeed otherwise one could select $`i`$ affinely independent such tuples, since any affine hyperplane contains $`o(F)`$ grid points by the growing side lengths. The matrix of rows $`(1,y)`$ has nonzero integral determinant of magnitude $`O_d(F)`$. The product of their $`i`$ small quotients $`H/G_y`$ is at most $`F^{2i}`$ and multiplying each $`h_y`$ by it gives a multiple of $`H`$. By the adjugate, $`H`$ divides that product times the determinant times each coefficient $`a_0,\ldots,a_{i-1}`$. Their joint gcd with $`H`$ is one, contradicting its size. Charge the exceptional tuples to the row lengths.

For each good tuple, fixed $`w`$ and $`q\le T_0`$, the relation $`r|a|=bq`$ forces

```math
r(h_y/G_y)\equiv\pm bq\pmod{H/G_y}.
```

The coefficient on the left is invertible. As $`r\asymp c`$ and $`r>F^A`$, the reciprocal weight of the admissible $`r`$ for this tuple and $`q`$ is $`O(1/F^2+1/F^A)`$ by the two residue classes in a fixed-ratio interval. Sum over $`F`$ tuples and the bounded $`q`$. The resulting $`o(1)`$ bounds the fraction of $`n\bmod w`$ by the union bound over $`r\mid w`$.

In the other case $`H\le F^{B_d}`$. Put $`c_0=D/(D,w)`$. For every tuple, $`c_0\mid c`$ and $`c\le c_0 G_y\le c_0F^{B_d}`$. Therefore all relevant $`r`$ at the fixed $`w`$ lie in

```math
[c_1 c_0,C_1 c_0 F^{B_d}],\qquad c_0\gg F^{A-B_d}
```

for fixed constants, since $`r>F^A`$. For $`A>2B_d`$, eventually this lies inside $`[X,X^{1+2B_d/(A-B_d)}]`$ with $`X=c_1 c_0\to\infty`$. The constants in the comparisons may depend on $`A`$ and the tightness cutoff, which are fixed before taking $`N\to\infty`$. By (2) the upper limiting fraction of possible numerators $`n`$ tends to zero as $`A\to\infty`$.

These estimates are uniform in $`w`$. To order the limits, first fix the discarded small-row and comparison losses and $`J`$, take $`A`$ sufficiently large for the divisor density, and then choose $`T_0`$ for tightness. The fixed-ratio comparison in the first range may then be made as accurate as desired. Take $`N\to\infty`$ with these choices and finally let the requested total loss tend to zero. This proves (1).

**Application to scaled lattice windows.** If $`B`$ is a horizontal lattice of covolume $`1/N`$ with shrinking basis, its points in $`|x|\le R`$ lie in a bounded union of progressions of total volume $`O_d(R^d N)`$ for each fixed $`R>0`$ as $`N\to\infty`$. Choose independent vectors of successive-minimum lengths. Their product is $`O_d(1/N)`$ by Minkowski's second theorem, so their span over the integers has bounded index in $`B`$. By Cramer's rule the coordinate ranges in this basis are $`O_d(R/\lambda_i)`$, where the successive minima $`\lambda_i`$ all tend to zero. Split by cosets of the sublattice. The rows obtained by applying any integer-valued linear form and adding a fixed offset satisfy the same bound, uniformly in the form and offset. Thus (1) applies to every fixed bounded lattice window needed in a prime step.
