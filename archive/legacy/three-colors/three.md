# Three colors in rank two and reductions in rank three

[Main results and proof index](README.md)

Let $`C_3=\mathbb Z/3\mathbb Z`$. In the geometric statements $`\Gamma`$ is a rank-$`r`$ lattice, $`\chi:\Gamma\to C_3`$ is onto, and $`\Lambda=\ker\chi`$. The color of a site $`x\in\Gamma`$ is $`\chi(x)`$. For box statements take finitely many nonzero lattice columns $`v_i`$ with positive capacities $`\lambda_i`$. The mass of a subspace is the sum of the capacities of the columns it contains.

We use [saturation of differences](saturation.md) and [interior moments](../lattice-trace/moments.md). Under the caps $`\sum_{v_i\in U}\lambda_i\le\dim U`$ for all proper linear subspaces, total capacity above $`r+d`$ makes evaluation on the sites of every translate of the open box injective on rational polynomials of degree at most $`d`$. We use degrees zero, one and two.

## 1. Two surviving colors in a planar zonoid

**Lemma.** If $`r=2`$ and the sites of a closed zonoid or its relative interior miss one color, the sites of each other color are collinear. Consequently a nonzero polynomial of degree at most two vanishes on the sites.

Write $`A,B`$ for the two color sets. Equal parity in $`\Gamma/2\Gamma`$ across the two sets is impossible because the midpoint would have the missing color. Suppose $`A`$ spans affinely. By [saturation](saturation.md) applied after translating its own lattice coset, the differences of $`A`$ generate $`\Lambda`$. Reduction modulo two identifies $`\Lambda/2\Lambda`$ with $`\Gamma/2\Gamma`$ since the index is three. Thus $`A`$ occupies at least three parity classes. The other set $`B`$ is nonempty by saturation in $`\Gamma`$. It occupies just one parity class, so is a singleton $`b`$. Indeed the integral sites along a segment between two such points alternate between two parity classes, and the step must have color zero or three successive sites would give all three colors.

Take three representatives $`a_i`$ of the distinct parities of $`A`$. They are affinely independent since their reductions are. These three points together with $`b`$ exhaust all four parity classes, so their sum is divisible by two. By [the four-point lemma](saturation.md#1-a-four-point-transformation), with $`T=\mathbf1\mathbf1^{\mathsf T}/2-I`$, at least one reflection of these four points about their mean is a site. The three outputs obtained by subtracting an $`a_i`$ have the missing color. The remaining output has the color of $`b`$, so equals $`b`$. This gives $`a_1+a_2+a_3=3b`$.

In the plane, a centrally symmetric convex body containing a triangle contains at least one reflection of a vertex about the triangle centroid, also for interior inputs. To see this, write $`z_i`$ for the barycentric coordinates of the body center and let $`i`$ minimize $`z_i`$. Put $`M=\max z_i`$, $`s=1/(3M)\in(0,1]`$. The desired reflected vertex has barycentric coordinates $`\beta_i=-1/3`$ and $`\beta_j=2/3`$ elsewhere. The vector $`\beta-2s z`$ has nonnegative entries off $`i`$. Its negative part has total at most $`s`$, since $`1-2z_i\ge M`$ gives $`1/3+2s z_i\le s`$. Its entries sum to $`1-2s`$, so it equals $`u-v`$ for nonnegative $`u,v`$ of sums $`1-s,s`$, adding common mass if needed. Thus, with $`z`$ also denoting the body center as a point, the reflected vertex is

```math
\sum_j u_j a_j+\sum_j v_j(2z-a_j).
```

This is a convex combination of the three inputs and their reflections about the body center. All those points are available with the specified interior convention.

Applying this to the triangle above gives a site $`2b-a_i`$ of the missing color, a contradiction. The same argument excludes affine spanning by $`B`$. Take a rational line through each color set, choosing any rational line for an empty set and using a rational direction for a singleton. Multiplying their equations gives the polynomial.

**Translated coverage.** If $`r=2`$, all line masses are at most one and the total exceeds four, every translate of $`\sum_i(0,\lambda_i)v_i`$ contains a site of every color. Otherwise the quadratic just constructed contradicts the full moment theorem with $`d=2`$.

## 2. Supported selection in ranks one and two

**Theorem.** Suppose the columns generate $`\Gamma`$ of rank $`1\le r\le2`$ and have arbitrary marks $`c_i\in C_3`$. If $`\sum_i\lambda_i>r+2`$, there is a supported selection of mark zero. In the terminology of [integer representations on the selected support](../parity-limit/selection.md) this means real $`0\le t_i<\lambda_i`$, some positive, and integers $`n_i`$ such that

```math
\sum_i t_i v_i=\sum_i n_i v_i,\qquad
\sum_i n_i c_i=0,\qquad
t_i=0\ \Longrightarrow\ n_i=0.
```

The $`n_i`$ may be negative and the vector sum may vanish. An *ordinary* supported selection omits the mark equation. Its cost is $`\sum_i t_i`$.

**Proof.** A nontrivial nonnegative relation to zero suffices by rescaling and setting $`n_i=0`$ for all $`i`$. Otherwise the cone is pointed. In rank one let $`v`$ be the positive generator and write $`v_i=m_i v`$ with positive integers $`m_i`$. Taking $`t_i=3\lambda_i/\sum_j m_j\lambda_j`$ realizes $`3v`$ with all counts strictly interior. Three times an integral representation of $`v`$ has mark zero.

In rank two suppose there is a counterexample. Each line has weight at most three by rank one. The mass outside each line exceeds one and the mass outside zero exceeds two. Hence the open box contains a lattice site by [Gao, Geroldinger, Wang and Zeng, v5, Lemma 4.3](https://arxiv.org/pdf/2611.24775v5#page=8). This is also degree zero of the moment theorem with the strict off-subspace inequalities. Any integral relation of nonzero mark could be added in a suitable multiple to an integral representation of this site, giving mark zero on the full support. Therefore the marks induce a character $`\chi`$ on $`\Gamma`$. It must be onto, since the trivial character would already give mark zero.

Suppose some supported ordinary selection $`s`$ has cost $`\sum t_i\le1`$. Its residual capacities $`\lambda_i-t_i>0`$ have total exceeding three. Every nonempty supported ordinary selection there has the same color as $`s`$, since it cannot have color zero and adding it to $`s`$ excludes the opposite color. If a residual line has mass above one, it produces a further ordinary selection of cost at most one by realizing the positive generator of its own lattice. Indeed for residual weights $`\mu_i`$ on that line and positive integer multiples $`m_i`$ of its generator, take counts $`\mu_i/\sum_j m_j\mu_j`$. Their sum is at most one and each count is below its residual capacity. The remaining capacities have total exceeding two and admit a nonempty supported ordinary selection. For this last assertion use a line of mass above one if present, and strict covering otherwise. Any three elements of $`C_3`$ contain a nonempty zero sum by partial sums. Adding the corresponding selections respects the support condition and upper slack. This is impossible. Thus the first residual system has line masses at most one. Its interior sites span affinely by the degree-one moment theorem, contradicting [saturation](saturation.md) and the one surviving color.

Any line of weight above one in the original list would have produced the first selection of cost at most one. Thus all line masses are at most one and translated coverage proves the result. The threshold is sharp. On a basis take one vector with capacity three and mark one, and the others with capacity one and mark zero. Independence forces $`t_i=n_i`$, so only the marked count could be positive. The mark condition makes it a multiple of three, which the strict upper bound excludes.

## 3. Reductions in rank three

Let the rank be three, the total above five, all line masses at most one and all plane masses at most two. These reductions explain the role of the caps. The [quadratic obstruction](quadratic.md) will rule out every missing color under these hypotheses.

**Selections.** Suppose the columns generate $`\Gamma`$ and there is no supported selection of mark zero. As in rank two, a nontrivial nonnegative relation would give zero directly, and an integral relation of nonzero mark would allow correction at an open site. Thus the cone is pointed and the marks descend to an onto character. No supported ordinary selection costs at most one. Otherwise the residual capacities obey the caps and have total above four. Their interior sites span affinely by degree one and all have the first selection's color, contradicting saturation.

**Shifts in a translate.** Fix a translate of the open box missing one color. If

```math
w=\sum_i t_i v_i\in\Gamma,\qquad |t_i|\le\lambda_i,\qquad \sum_i |t_i|\le1,
```

then $`\chi(w)=0`$. Reduce the capacities to $`\lambda_i-|t_i|`$ and omit exhausted columns. Starting with the original translating vector, add $`\sum_i\max(0,-t_i)v_i`$ for one residual box and $`\sum_i\max(0,t_i)v_i`$ for the other. They differ by $`w`$ and both lie in the closed original translate. The residual total exceeds four and the caps still hold, so the remaining columns span. Thus both residual open images are open in the ambient space and lie in the interior of the original closed translate. This includes the case of exhausted columns. If $`\chi(w)\ne0`$, sites of the first copy avoid two distinct colors. This contradicts the [two-color conclusion](saturation.md#3-corollaries-and-boundary-variants).

**Parity classes.** Write $`S`$ for the sites in such a translate missing a color. Degree two gives injective evaluation, so $`|S|\ge10`$. At least one color set $`A`$ must span affinely, since a union of two planes has a quadratic equation. By saturation in a coset of $`\Lambda`$ its four or more parities span $`\Gamma/2\Gamma`$ affinely. The other color set $`B`$ is nonempty and occupies disjoint parities as in Section 1. For $`a_1,a_2,a_3\in A`$ and $`b\in B`$ with matching parity $`a_1+a_2+a_3\equiv b\bmod 2\Gamma`$, the four-point lemma forces

```math
(a_1+a_2+a_3-b)/2\in B.
```

The next argument uses this rule in [both colors](quadratic.md#1-parities-and-two-transformations).
