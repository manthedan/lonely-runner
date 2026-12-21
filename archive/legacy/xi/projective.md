# Completion events, hyperplanes and rigid components

[Main results and proof index](README.md)

Use [the marked-score theorem](marked.md) with arbitrary speeds in three lists $`A,B,C`$ of $`O(N)`$ speeds, and fixed radius $`K/N`$. Assume at least one list has additive energy $`o(N^3)`$ unless stated otherwise.

## 1. Any hyperplane

Consider any nonnegative measurable periodic scores on triples of hits at three distinct centers with a uniform pointwise bound on the sum of the completions at each fixed pair of labels. Associate to every such triple its primitive normal vector up to sign

```math
a\cdot x=a\cdot n=0.
```

It is unique since the speed row and numerator row are independent, and every coordinate is nonzero. The total expectation of the scores supported on

```math
a_1 z_1+a_2 z_2+a_3 z_3=0
```

is $`o(1)`$ for any fixed nonzero triple of real numbers $`z_1,z_2,z_3`$, even varying with $`N`$. Indeed apply the theorem using the indicated role constants as marks. On each triple with speed and mark rows independent the equation fixes the normal up to sign before the time is chosen. In the proportional case at most $`O(N)`$ triples of labels are possible by the nonzero condition, each costing $`O(1/N^2)`$ at distinct centers. Thus the assertion is uniform over projective lines in coefficient space. It includes one zero mark.

More generally take arbitrary marks $`z_v`$ in a rational vector space, possibly depending on the role. Then all triples whose normals annihilate the mark row cost $`o(1)`$ after excluding triples where the marked columns $`(v,z_v)`$ are proportional. This assertion needs no advance assignment of the primitive relation as long as the score support enforces the additional equation.

## 2. A completion need not have bounded multiplicity

Write $`u_v=(v,z_v)`$ and take a fixed $`T>0`$. At uniform time count ordered pairs $`a\in A,b\in B`$ of hits at distinct centers with nonparallel $`u_a,u_b`$, admitting a label $`c\in C`$ and

```math
u_c=\lambda u_a+\mu u_b,\qquad
0<|\lambda|,|\mu|\le T,\qquad \lambda n_a+\mu n_b\in\mathbb Z. \tag{1}
```

Scalars are rational. Within each anchor list restrict to the least label at the same center in its own $`u`$-direction, or count all if each direction contains boundedly many labels. The expected number of these pairs is $`o(1)`$ without any bound on the number of completions at the pair or on the marks.

Use radius $`R/N`$ for $`R=K\max(1,2T)`$. The indicated $`c`$ hits at this radius by linearity. On every counted pair, the two points $`(u_a,n_a),(u_b,n_b)`$ span a plane containing $`(u_c,n_c)`$, projecting isomorphically onto the $`(v,n_v)`$ coordinates and also onto its image in the $`u`$ coordinates. Hence different $`u`$-directions in this plane yield different centers. Real centers at these hits cannot differ by a nonzero integer for large $`N`$.

Let $`U`$ count the directions of all active labels at radius $`R/N`$ in this plane in the union $`V`$ of the three lists. In each role and each direction count just the least label in the plane, allowing all when multiplicity is bounded. Let $`B_0`$ bound the resulting multiplicities. Original anchors qualify, since a smaller label in that plane and direction would be a smaller parallel hit at their center and original radius. For the completing role the least label in that direction can replace $`c`$, without needing (1) for this replacement.

For fixed $`U_0`$ the expected count of our pairs with $`U\le U_0`$ is negligible by scoring $`1/(B_0 U_0)`$ on all qualifying triples from $`A,B,C`$ on such planes with three different directions. Any pair in the score determines the plane, so each pair bound holds. The scores are periodic as changes of lift shear the last coordinate by a linear form. Each counted pair contributes at least $`1/(B_0 U_0)`$ and §1 applies.

Take $`U_0\to\infty`$ sufficiently slowly that this part is still negligible. Now score $`1/(B_0 U)`$ on qualifying triples from $`A,B,V`$ on planes with $`U>U_0`$, requiring normal height at least $`U_0^{1/5}`$. At any counted pair there is at least one possible third label in each other direction, except for those removed by this cutoff. At most $`(2U_0^{1/5}+1)^3`$ directions can be lost, since each normal determines the third vector by the relation. Each counted pair thus gives at least $`1/(2B_0)`$ eventually. The same pair bounds hold. Apply the marked-score theorem with least height tending to infinity, without sparsity. If the union repeats speeds across roles with different marks, partition it into at most three pieces with distinct speeds each before that application.

## 3. A two-parameter law

Assume integer marks of arbitrary magnitude for this paragraph. Use independent uniform $`\theta,\alpha`$ and hits $`|v\theta+z_v\alpha-n_v|\le K/N`$. Then §2 remains valid without imposing distinct ordinary centers on anchors, using parallel election at the proportionate numerators. Indeed in the proof of the marked-score theorem replace the congruence note by the following observation. At any pair in use the two errors are independent uniform modulo one. On sampling both times on $`[0,J]`$ for an integer $`J`$, the numerators modulo $`J`$ are independent uniform conditional on the errors, by applying the nonzero determinant matrix of the two marked columns to $`(\theta/J,\alpha/J)`$ modulo one. Thus each primitive congruence modulo $`m\mid J`$ costs $`4K^2/(mN^2)`$, including a choice of primitive form per prime. The vector bound holds as before and in the divisor window every prime selection is independent, so the final independent estimate in that proof applies directly. No other part of the marked theorem uses the nature of time. Planes in §2 here need only project isomorphically onto their image in the $`u`$ coordinates. Within one direction the points are still proportional including their numerators. The two-parameter scores are periodic since both changes of lift act by common linear shears.

For fixed independent columns $`u_a,u_b`$ define

```math
G_{ab}=\mathbb Z^2/\langle(a,b),(z_a,z_b)\rangle.
```

This is a finite group of order $`|\det(u_a,u_b)|`$. Define $`\Xi_{ab}`$ as the probability under its uniform law of the numerator conditions in (1), with any elections specified in §2. They are well defined since adding a generating column changes the candidate numerator by $`c`$ or $`z_c`$. The smaller parallel label with $`u_{a'}=(d/e)u_a`$, $`d/e`$ reduced and positive, would steal the center exactly when $`e\mid n_a`$. Here $`e`$ divides $`a,z_a`$ and at such a numerator the smaller label also hits. The same applies at $`b`$.

Choose $`J=|G_{ab}|`$ when averaging this pair. Its independent uniform numerator residues modulo $`J`$ induce the uniform law on $`G_{ab}`$, independently of the errors. Thus $`4K^2\Xi_{ab}/N^2`$ is exactly the probability that this pair is counted. Summing gives

```math
\sum_{a\in A,b\in B:\ \det(u_a,u_b)\ne0}\Xi_{ab}=o(N^2)
```

where the tests are as in (1). With marks one we may ask for $`0<\lambda,\mu<1`$ in (1), since we can restrict the set of eligible completions. Then $`n_b-n_a`$ is uniform modulo $`|b-a|`$, and $`\mu=(c-a)/(b-a)`$. Thus the fraction of $`m`$ modulo $`|b-a|`$ admitting $`c`$ strictly between $`a,b`$ with $`(b-a)\mid m(c-a)`$ has total $`o(N^2)`$. The physical statement for these collinear completions is already included in §2 and counts all raw anchors.

## 4. Rigid components at arbitrary speeds

Use the unmarked central score assumptions of [the marked-score theorem](marked.md#1-statement) before imposing marks or high pair conditions. Thus one relation is chosen per positive triple. Assume the total expected score is bounded below by a positive constant. Suppose either the least coefficient height tends to infinity or that one list is sparse. After passing to a subsequence and discarding at most any fixed $`\varepsilon>0`$ in expected score, one obtains a bounded number of disjoint blocks of labels, each of size $`\gg_\varepsilon N`$, containing all surviving triples internally. Each block satisfies the following assertions.

1. The relation matrix, with one row of coefficients per surviving triple padded by zeros, has one-dimensional kernel over $`\mathbb Q`$, the speed line.
2. This persists under any further deletion costing at most $`\gamma/N`$ expected score at each vertex for some fixed $`\gamma>0`$.
3. All reduced speed ratios have numerator and denominator at most $`\exp(O_\varepsilon((\log N)^5))`$. Even after the deletions the matrix has nullity one modulo every prime larger than this bound, enlarging the implicit constant if needed.

Use the three labelled copies as distinct vertices or merge equal speeds as desired. To prove these assertions, take each list of size at most $`N`$, replacing $`N`$ by a fixed integer multiple of itself and rescaling $`K`$ if necessary. Write $`w=N^2\int W`$. After discarding $`h>N^2`$ we still have total weight at least $`\delta N^2`$ for some $`\delta>0`$, with loss $`o(N^2)`$.

Absorb the fixed ordering multiplicities and pair bounds into a constant $`M\ge1`$ bounding the sum of incident weight at any two distinct labels. Choose $`0<\tau<\min(\varepsilon/10,\delta/6)`$ and repeatedly discard any label of current degree less than $`\tau N`$. Total weight lost is at most $`3\tau N^2`$. All remaining labels have degree at least $`\tau N`$.

Set $`\kappa=\tau/(100M)`$. Among all further subsequences choose one admitting the largest number of disjoint blocks covering the remaining labels, with every block of size at least $`\kappa N`$ and total crossing weight $`o(N^2)`$. This maximum exists since at least one block is possible by the degree lower bound and there are at most $`3/\kappa`$ blocks. Remove the crossing triples and the $`o(N)`$ labels with original incident crossing weight exceeding $`\tau N/4`$. The pair bound makes the extra loss $`o(N^2)`$ and ensures minimum degree at least $`\tau N/2`$ in each block. In particular their remaining sizes are at least $`\tau N/(2M)`$.

On every block any bipartition with both sides of size at least $`\kappa N`$ has crossing weight at least $`\xi N^2`$ for some fixed $`\xi>0`$ and all sufficiently large $`N`$. Otherwise take a further subsequence and refine the partition at such a cut of crossing weight $`o(N^2)`$, assigning previously omitted labels in it to either side. This contradicts maximality. Take $`\gamma<\min(\tau/4,\xi/2)`$. Even after the allowed extra deletions, minimum degree is at least $`\tau N/4`$ and the same cuts have weight at least $`\xi N^2/2`$.

Suppose the first assertion fails infinitely often, allowing the extra deletions of the second. Pass to a subsequence and choose a failing block and a nonscalar rational kernel vector $`t`$ at each $`N`$. Partition the block's vertices by $`t_v/v`$. A triple touching two classes must touch three classes by the two equations for the speed and $`t`$ vectors with nonzero coefficients. These crossing triples have three pairwise independent columns $`(v,t_v)`$, so the marked-score theorem makes their total weight $`o(N^2)`$. This is uniform over such choices by the same sequential argument.

The expansion property forces one class to have complement of size less than $`\kappa N`$. Otherwise either an entire class gives a balanced cut or we can accumulate small classes until their union first reaches $`\kappa N`$ and has size below $`2\kappa N`$. The complement of the large class is nonempty since $`t`$ is nonscalar. A label there has degree at most $`M\kappa N`$, since no triple using that label can have both other labels in the large class. This contradicts the degree bound, ruling out this failure.

This proves the first two assertions.

For the third, divide the weights by $`C N^2`$ for a large fixed $`C`$ and use vertex masses $`1/N`$ in [the anchor lemma](sample.md), with $`H=N^2`$. Its linear representation now has dimension one, with numerator and denominator logarithms $`O_\varepsilon((\log N)^5)`$, proving the ratio bound. In the proof all divisions before the final minor are by products of original coefficients. The minor has size at most $`\exp(O_\varepsilon((\log N)^5))`$. At larger primes all divisions are valid and the same elimination gives nullity at most one, hence exactly one since the rank cannot increase on reduction. The speed vector divided by the block gcd spans this kernel. In particular the total expected score supported on triples having even one pair of height above $`\exp((\log N)^6)`$ tends to zero, by applying the argument just to such triples.
