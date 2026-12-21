# A cubic bound for occupied lines in progression classes

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In the limiting lattice model for structural hits, let $`T`$ count occupied lines and put $`t=\mathbb E T`$. We prove $`\mathbb E(T)_3\le t^3+3t^2`$ under a layer condition. It holds in particular when a centered progression of rank at most two and volume $`O(N)`$ never contains a positive proportion of the labels. The estimate also applies with different weights at the three positions as specified below.

The new ingredient is a [real pair inequality](#2-the-real-pair-inequality) in four dimensions. We group triples in a common plane and use squared cotangents to bound their number by an integral over pairs. The application uses the position and marking formulas of [Occupied lines and probability weights](../projective-tail/lines.md), including their finite-to-countable argument, and the conditional line framework of [Line probabilities](../line-probabilities/README.md).

## 1. Weighted result

Use the structural setting of [Projective tail §1](../projective-tail/README.md#1-hypotheses). The factors have pairwise noncomparable bases and bounded horizontal windows. Exclude both exceptional types in [Occupied lines §1](../projective-tail/lines.md#1-occupied-lines). Thus each factor has either horizontal dimension at least three, or horizontal dimension two with all its contributing layers nonzero. For the common scaled error interval $`[-1,1]`$ take one winning representative on each occupied line in the integral frame of its factor, as there.

Consider the [progression classes and mergers](../rank-cutoff/README.md#2-reduction-and-progression-classes) of a speed list. The hypothesis holds if every centered symmetric integer progression of rank at most two and volume $`O(N)`$ contains $`o(N)`$ labels. Here a progression with bounds $`M_j`$ and steps $`u_j`$ consists of all sums $`\sum_j n_j u_j`$ with integer $`|n_j|\le M_j`$, and the volume is $`\prod_j(2M_j+1)`$. Indeed a fixed layer in horizontal dimension one lies in a translate of an arithmetic progression of length $`O(N)`$, and adding the translation as a step gives a centered progression of rank two and volume $`O(N)`$. A zero layer in horizontal dimension two lies directly in such a progression in a reduced basis. These layers have zero limiting density and can be omitted at each fixed merger.

Write $`B_i`$ for the occupation indicator of line $`i`$, $`p_i`$ for its conditional probability given the observations used in [Line probabilities](../line-probabilities/README.md#2-the-law), and

```math
t_f=\mathbb E\sum_i B_i f(p_i)=\mathbb E\sum_i p_i f(p_i).
```

Let $`f,g,h`$ be nonnegative bounded Borel functions on $`[0,1]`$. Put

```math
\begin{aligned}
  \mathcal M(f,g,h)
  &=\mathbb E\sum_{i,j,k\ {\mathrm{distinct}}}
    B_i B_j B_k f(p_i)g(p_j)h(p_k),\\
  \mathcal D(f,g,h)&=\mathcal M(f,g,h)-t_f t_g t_h.
\end{aligned}
```

The sum is ordered. In the finite setting $`\mathcal D`$ counts precisely the triples on a common plane in one factor, with these weights, by the independent product formula. In particular it is symmetric and nonnegative. This nonnegativity persists for the usual countable structural law in §4.

**Theorem.** In the finite and countable settings,

```math
0\le\mathcal D(f,f,f)\le3 t_f\,t_{f^2}. \tag{1}
```

In particular if one retains each occupied line independently with probability $`f(p_i)\in[0,1]`$, the number $`T_f`$ retained has

```math
\mathbb E(T_f)_3\le t_f^3+3 t_f t_{f^2}
  \le t_f^3+3 t_f^2.
```

Here $`(x)_3=x(x-1)(x-2)`$. For no thinning this gives $`\mathbb E(T)_3\le t^3+3t^2`$. No assumption on the sparse list is used. For a sharper upper bound in (1) one can use three times the sum over factors of their separate products in the finite setting.

For several thinnings $`f_i`$, put $`D_{ijk}=\mathcal D(f_i,f_j,f_k)`$. In particular we have the following homogeneous mixed comparison **for all** nonnegative real $`u_i`$ over any finite index set.

```math
\sum_{i,j,k}u_i u_j u_k D_{ijk}
\ \le\ 3\left(\sum_i u_i t_{f_i}\right)
  \left(\sum_{j,k}u_j u_k t_{f_j f_k}\right). \tag{2}
```

This is (1) applied to $`\sum u_i f_i`$. There is no need for that sum to be bounded by one. The mixed expectations are of triples on distinct lines, allowing any choice of coloring or independent randomization of each line that realizes the specified probabilities.

## 2. The real pair inequality

Take a random finite list of points $`(x_i,z_i)\in\mathbb R^2\times\mathbb R^2`$ with nonnegative bounded weights $`a_i`$. For $`j=1,2`$ put

```math
\rho_j=\mathbb E\sum_i a_i^j\delta_{(x_i,z_i)}.
```

Assume bounded compactly supported densities $`g_j`$ for these measures and the pair bound

```math
\mathbb E\sum_{i\ne k} a_i a_k^2\,
\delta_{(x_i,z_i)}\otimes\delta_{(x_k,z_k)}
\ \le\ \rho_1\otimes\rho_2. \tag{3}
```

Zero-weight points may be omitted. Form groups of at least two points so that no unordered pair occurs in two groups and all members of a group have $`z_i=L x_i`$ for one real two-by-two matrix $`L`$. Groups may depend measurably on further data.

**Lemma.** The expected sum of $`a_i a_j a_k`$ over all ordered triples of distinct points within the groups is at most $`3\|\rho_1\|\,\|\rho_2\|`$, using total masses.

Almost surely each pair with positive weights has $`\det(x_i,x_k)\ne0`$, by (3). Thus it determines its matrix $`L`$ uniquely. In the product measure on the right change the two second coordinates $`(z,z')`$ to $`L`$ by $`z=Lx,\ z'=Ly`$. Each of the two rows contributes a Jacobian factor $`|\det(x,y)|`$. Hence the measure becomes

```math
\det(x,y)^2\,d\mu_{1,L}(x)\,d\mu_{2,L}(y)\,dL,
  \qquad d\mu_{j,L}(x)=g_j(x,Lx)\,dx. \tag{4}
```

Use the matrix

```math
Q_L=\int xx^\top\,d\mu_{1,L}(x).
```

If $`\mu_{1,L}`$ is nonzero then $`Q_L`$ is positive definite by absolute continuity. Matrices with $`\mu_{1,L}=0`$ cost nothing in (4) and almost surely carry no pair in (3).

For each pair use its determined $`L`$, write $`Q=Q_L`$, and put

```math
c_{ik}=\frac{\sqrt{\det Q}\ x_i^\top Q^{-1}x_k}
{\det(x_i,x_k)}.
```

This is the cotangent of the oriented angle from $`Q^{-1/2}x_i`$ to $`Q^{-1/2}x_k`$. Set the pair cost to zero in the null cases. This is measurable in the pair, by the defining integrals of the entries of $`Q_L`$.

At each $`L`$, multiplying (4) by $`c_{ik}^2`$ leaves its total mass over $`(x,y)`$ unchanged. In fact at fixed $`y`$ we have

```math
\int(\det Q)(x^\top Q^{-1}y)^2\,d\mu_{1,L}(x)
  =(\det Q)y^\top Q^{-1}y
  =\int\det(x,y)^2\,d\mu_{1,L}(x).
```

The second equality follows by the two-dimensional adjugate formula. Consequently (3) gives

```math
\mathbb E\sum_{i\ne k}a_i a_k^2 c_{ik}^2
  \le \|\rho_1\|\,\|\rho_2\|. \tag{5}
```

The choice of $`Q`$ uses just the first measure. This allows a second power of the weight in the other slot.

All points of one group use the same angular transformation. In a fixed group,

```math
\begin{aligned}
  \sum_i a_i\left(\sum_{j\ne i}a_j c_{ij}\right)^2
  &=\sum_{i\ne j}a_i a_j^2 c_{ij}^2
    -\frac13\sum_{i,j,k\ {\mathrm{distinct}}}a_i a_j a_k.
\end{aligned} \tag{6}
```

Indeed for each unordered triple the identity

```math
c_{ij}c_{ik}+c_{ji}c_{jk}+c_{ki}c_{kj}=-1
```

follows from the cotangent addition formula. The cross terms in the square contribute this identity twice per unordered triple. The left side of (6) is nonnegative. Summing over groups costs each pair at most once in (5), proving the lemma.

## 3. Projection of occupied columns

Use first a fixed finite set of factors and a finite merger in each. For all nonnegative bounded continuous weights on the conditional probabilities, the following inputs are the formulas of [Occupied lines §§1–2](../projective-tail/lines.md#1-occupied-lines) and [the weighted column argument](../line-probabilities/finite.md#2-applying-a-weight-to-a-winning-column).

* Within a factor the ordered distinct occupied-line pairs, with separate weights $`f,g`$ at their winning representatives, have real position intensity equal to the product of their weighted single intensities. One may include separate restrictions to fixed layers, horizontal positions, and error coordinates in these single tests. This follows by the same finite multiple approximations to the winning and weighting tests, including rectangle tests at each candidate. Bounded domination by independent pairs on the raw bounding windows justifies the limit.
* The mean weighted number of independent ordered triples across the factors, with separate weights $`f,g,h`$, is $`t_f t_g t_h`$. Independence here means linear independence of the columns in each participating integral frame. The [three-column formula](../three-marks/moments.md#3-arbitrary-index-tests) applies because no three columns use an exceptional block. In particular in horizontal dimension two, three contributing columns in a single factor use layers of rank at least one. Use the same separate finite approximations with domination by the integrable independent raw triples.
* The single intensity at any fixed layer is dominated by a constant times horizontal Lebesgue measure times vertical Lebesgue measure on a bounded box. The unweighted raw box has this intensity by the single-column formula. The winner restriction and bounded weights preserve the domination.

Use one factor, with extended columns written $`(b,z,k)`$ for horizontal point $`b`$, vertical error $`z`$, and a layer $`k`$ in the fixed finite set. Make the following projection to $`\mathbb R^2\times\mathbb R^2`$.

* If the horizontal dimension is at least three use $`x=(b_1,b_2)`$ and second coordinate $`(b_3,z)`$. The weighted single intensities thus have bounded densities of compact support.
* If the horizontal dimension is two, take a real linear functional $`\ell`$ on the layer space nonzero on every contributing layer. Give each occupied line its own independent uniform number $`r`$ in $`[1,2]`$, independent of the entire original realization. Use $`x=r(b_1,b_2)`$ and second coordinate $`r(\ell(k),z)`$. At a fixed layer the absolute Jacobian of the map from $`(b_1,b_2,z,r)`$ is $`r^3|\ell(k)|`$. Thus these weighted intensities also have bounded densities of compact support. Independent randomization preserves the product pair formula. The separate scaling of points preserves every linear dependence on a common plane.

In each factor take $`a_i=f(p_i)`$ on its occupied lines. The product pair formula above gives (3) with equality for the projected points, using the two weights $`f,f^2`$. For each rational plane spanned by a pair, group all occupied lines it contains. Each pair belongs to exactly one such group. A real linear projection of the plane has dimension at most two. After the optional individual scalings all projected points in that group are still in the same linear space. Their first two coordinates are independent for every pair almost surely by (3), so the space is the graph of one linear map $`L`$ as required in §2.

A dependent triple must be in one factor since distinct representatives within a factor are pairwise independent as columns. The groups count exactly the dependent triples, each once. The lemma thus bounds their expected weighted count by $`3\sum_j t_{f,j}t_{f^2,j}`$, where $`j`$ runs over factors. Adding the product for independent triples proves (1) for the finite system.

## 4. Exhaustion and signs of the mixed comparison

Use [the original exhaustion](../line-probabilities/limit.md) by increasing finite segments with fresh elections in each factor. Assume every fixed merger meets the stated layer condition after dropping layers of zero limiting density. The finite counts $`T_j`$ in the original common limiting law increase almost surely to $`T`$ and have means tending to $`t`$. Thus (1) for the constant function one and monotone convergence give

```math
\mathbb E(T)_3\le t^3+3t^2.
```

In particular $`T^3`$ is integrable. The finite-stage cubes are uniformly integrable since they are dominated by this cube in the common law. This is an assertion about successive finite **limiting laws**, with no claim of convergence of third moments from the original speed lists.

At each stage sort by decreasing probabilities as in [the sorting argument](../line-probabilities/limit.md#2-sorting-the-probabilities) and take the indicated weak limit. The event that any line off the first $`K`$ sorted slots is occupied has vanishing upper limit as $`K\to\infty`$. For continuous bounded weights, all triple expectations converge under this extraction. Indeed restrict first to the first $`K`$ slots, where the functions are bounded continuous on the recorded coordinates. The omitted sum is bounded by a constant times $`T_j^3`$ on the tail event, so its expectation vanishes uniformly in upper limit. The same argument handles the final law. The single weighted means converge too. Thus (1), (2) and nonnegativity of $`\mathcal D(f,g,h)`$ all pass to the sorted law. In particular the nonnegativity for mixed weights does not require a common factor indexing across the stages.

For bounded nonnegative Borel weights approximate by uniformly bounded nonnegative continuous functions converging almost everywhere for the finite measure $`\rho(A)=\mathbb E\sum_i B_i\mathbf1_{p_i\in A}`$. This gives convergence almost surely at all occupied slots. Use dominated convergence with $`1+T^3`$ in either the finite or the countable law. This proves the theorem.

## 5. Consequences for conditional profiles

Write $`U_f=\sum_i B_i f(p_i)`$ and $`L_f=\sum_i p_i f(p_i)`$. The pair formula and (1) give

```math
\mathbb E[(U_f-t_f)^3]
  =\mathcal D(f,f,f)+t_{f^3}
  \le3t_f t_{f^2}+t_{f^3}.
```

For the conditional law put $`Z=(p_i)_i`$ and $`\iota(p)=p`$. Independence of every three indicators given the probabilities yields

```math
\mathbb E[(L_f-t_f)^3]
  =\mathcal D(f,f,f)+t_{\iota^2 f^3}
  \le3t_f t_{f^2}+t_{\iota^2 f^3}.
```

Indeed in the expansion of $`L_f^3`$ the distinct-index term is $`\mathcal M(f,f,f)`$, the two-index terms give $`3t_f t_{\iota f^2}`$ by the weighted pair formula, and the single-index term gives $`t_{\iota^2 f^3}`$. The repeated-index term of $`L_f^2`$ is $`t_{\iota f^2}`$. All these expectations exist since $`L_f=\mathbb E[U_f\mid Z]`$ and $`U_f`$ has finite third moment.

## 6. Finite checks

Run [check_angular.py](check_angular.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_angular.py
```

The script uses exact rational arithmetic for 28,095 cotangent triples, 900 weighted group squares, 3,023 adjugate identities and 512 pairs of Jacobians. It tests the mixed and conditional comparisons in a finite probability model. Each of its three classes has a random number of slots $`n`$ with $`\mathbb E n=\mathbb E(n)_2=1`$ and $`\mathbb E(n)_3=4`$. Within one class the coordinates come from a random quadratic over the field with seven elements and are independent in groups of three. These checks illustrate the algebra without asserting a speed realization of the finite model.
