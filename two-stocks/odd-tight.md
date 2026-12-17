# Two odd stocks and the compact residual model

[Main results and proof index](README.md)

Continue with a hypothetical sequence as in [Theorem K](odd-free.md). Switch to **positive coordinate notation** on the residual list $`E`$ of $`2p+o(p)`$ indexed positions. We write

```math
x_i=a_i A+b_i B+h_i C,
```

so the stock correction counts are $`[-a]_p,[-b]_p`$. By K we may scale $`h`$ to have tight integer labels. Use the [conditional phase lemma](../parity-planes/conditional-phases.md) with the two low half-rows and the mark as before. Take the gcd of the occupied height labels to be one by dividing in the field. Use a fixed even multiple $`M`$ of the common denominators for all count prescriptions, enlarging it as necessary.

The mass of nonzero heights exceeds one by [Theorem D](../parity-planes/plane.md), applied to the plane through both stocks. Neither low gradient can be proportional to $`h`$, since then all but $`o(p)`$ residual terms together with the other stock would lie in a plane through zero. In particular the total range of $`\sum_i h_i\theta_i`$ has length above one. Some integer $`N`$ is an interior value, already on a finite set of types with $`0<\theta_i<\lambda_i`$. We may include any prescribed finite witnesses for the gradients and for gcd one, assigning tiny fractions to new types and compensating on a nonzero-height interior slot. On such a slice the lemma gives exact field height zero with any count residues $`n_i`$ satisfying

```math
\sum_i h_i n_i\equiv pN\pmod M.
```

It allows arbitrary free phases independently of the real fractions.

## 1. The residual projected rank is three

Suppose the two low gradients are proportional modulo the height gradient. All gradient coordinates in the rational and free variables are rational numbers. Thus the dependence holds with fixed rational coefficients. Recenter the low rows by multiples of $`h`$, equivalently changing $`C`$. By the exact relation property of the [phase tools](../parity-planes/phases.md), on the occupied types we can write

```math
a_i=u f_i,\qquad b_i=v f_i
```

for nonzero relatively prime fixed integers $`u,v`$ and a common scalar row $`f`$.

### A free phase

If $`f`$ has a free part, its phase on every interior height slice is unrestricted. The half-coordinate test in K requires a cut in either correction to be paired with one in the other. Comparing at $`1/\max(|u|,|v|)`$ gives $`|u|=|v|`$.

If the signs agree, approach the common cut zero from both sides while keeping the real fractions fixed. The normalized total lengths tend to $`k`$ and $`k+2`$, where $`k=\sum_i\theta_i`$ is the exterior count fraction. The [length interval](../parity-planes/tools.md) forces $`k=1`$ on every such slice. Varying the fractions shows that the count gradient is proportional to $`h`$, so all occupied heights are the same, hence all $`1`$ or all $`-1`$ by the gcd choice. The exterior mark must be odd because the two correction counts agree. Transferring one count residue from any type to any other preserves the height congruence, so the marks of all occupied types agree. Since the total residual count on the tests is odd, they are all odd. This contradicts the [upper gap for the number of odd terms](../parity-planes/README.md).

If the signs differ, every interior test has even exterior mark since the two correction counts add to $`p`$. Varying count residues in the kernel of $`h`$ modulo $`M`$ proves

```math
c_i\equiv\eta h_i\pmod2,\qquad \eta\in\{0,1\}.
```

Indeed the kernel projects onto the kernel modulo two. A parity vector whose height is even can be adjusted by an even multiple of a Bézout vector for $`h`$ to make its height zero modulo $`M`$. The mark row therefore annihilates the parity kernel. Use a fixed odd-height witness on all enlarged type lists to fix $`\eta`$.

An odd interior integer $`N`$ would force $`\eta=0`$, contradicting the [lower odd-count gap](../parity-planes/README.md). In the remaining case the positive and negative heights have respective weighted absolute sums at most one, since the attainable open interval contains neither $`1`$ nor $`-1`$. By diagonal truncation and deletion of $`o(p)`$ more positions, retain $`2p-o(p)`$ residual terms with positive and negative height magnitudes separately totaling strictly below $`p`$. Any projected zero on them has literal integer height zero, hence even mark. Thus their projections are ordinarily zero-sum-free in the plane spanned by $`C`$ and $`uA+vB`$. By [ordinary flag stability](../parity-planes/README.md) in rank two its first row gives a near-full projected stock, distinct from $`A,B`$ since $`uv\ne0`$. This contradicts [Theorem H](../parity-planes/three.md).

### A rational common row

Suppose now $`f`$ is rational. The columns $`(h_i,f_i)`$ span a plane and have mass strictly below one on every line through zero, by the residual line bound of K. Indeed a rational line here maps to a field line on any fixed finite sublist of its terms for all sufficiently large primes. A zero column or a nontrivial finite nonnegative relation is impossible, since a rational relation can be cleared to produce a bounded-length projected zero. For the passage to rational coefficients in any such relation, restrict to its positive support and use density of rational points in the kernel of a rational matrix.

Apply the [rank-two open selection lemma](../parity-planes/pointed.md), including the [infinite first moment argument in J, §4](../parity-planes/mixed-pair.md) when needed. Some finite list of types with interior fractions and spanning the plane satisfies

```math
\sum_i\theta_i(h_i,f_i)=\sum_i n_i(h_i,f_i),\qquad n_i\in\mathbb Z.
```

Include the support of the integer representation and any other finite witnesses, using small adjustments on two independent interior slots.

**Integer rounding.** Write $`V`$ for this two-row rational matrix. We can achieve $`Vk=pVn`$ exactly with $`k_i/p\to\theta_i`$ and $`k_i\equiv p n_i\bmod M`$. Indeed $`p(\theta-n)`$ belongs to $`\ker V`$, spanned over the reals by fixed integer vectors. Round its coordinates in a basis of such vectors multiplied by $`M`$, then add $`pn`$. The error is bounded, so strict interiority gives availability. Both low field sums and the height vanish. The resulting nonempty selection has odd mark.

Next hold the real height fixed and vary the second real sum through this point, keeping the same count residues. Use the same rounding argument for the height row alone. Relative to the exact solution, the two raw correction changes are even integers before reduction, since all count changes are multiples of $`M`$. Opposite signs would change the mark, since exactly one correction wraps. With equal signs the two limiting lengths again force $`\sum_i\theta_i=1`$. This holds at every interior solution over the same lattice point. In particular the exact rounded counts divided by $`p`$ are such a solution for large $`p`$. They have total count exactly $`p`$, contrary to the lower length bound.

This proves independence of the two low gradients modulo $`h`$. Neither low coordinate can have a free part, since then we could cross its cut on an interior $`h=N`$ slice avoiding the other cut, contrary to parity. Consequently, after choosing $`C`$ suitably, the occupied types have rational columns

```math
v_i=(a_i,b_i,h_i)
```

of fixed common denominator, integral heights of gcd one, and rank three.

## 2. The ordinary lattice of the stocks

Let $`A_0=(1,0,0)`$ and $`B_0=(0,1,0)`$ in these rational coordinates. Let $`\Gamma`$ be the lattice generated by $`A_0,B_0`$ and all $`v_i`$. The capacities are one for the two stocks and $`\lambda_i`$ for the residual types, with $`\sum_i\lambda_i=2`$. The minimum length bound again excludes every nontrivial finite nonnegative relation.

### Interior points and the mark character

A nonempty finite choice of real counts strictly between zero and capacity on its selected support, representing a point with an integer representation **on that support**, gives a projected zero by the integer rounding argument of §1. The mark equals the mark of the integer representation modulo two because $`M`$ is even and $`p`$ is odd. Consequently this mark is odd and the real total count is in $`[1,3]`$.

For a choice strictly interior on a spanning set, we can include any prescribed finite support with tiny positive fractions, compensating on three independent interior columns. Thus every finite integer representation of its site must have odd mark. There exists at least one such site. Choose an interior integer level $`N`$ as above and any $`z\in\Gamma`$ at that height, which exists by gcd one. Use finite open residual fractions at level $`N`$, with witnesses of rank three. The low sums vary independently on the slice, so both can simultaneously avoid their respective coordinates of $`z`$ modulo one. The two unique stock fractions in $`(0,1)`$ bringing the low sums into these residue classes give a point in $`z+\mathbb Z A_0+\mathbb Z B_0`$. Adding any integer relation to a representation of this point preserves odd mark. Therefore every integer relation has even mark, and the marks induce a character

```math
\chi:\Gamma\longrightarrow C_2,\qquad
\chi(A_0)=\chi(B_0)=1,\qquad \chi(v_i)=c_i.
```

### The two projected lattices

For each of the residual lists $`(h_i,a_i)`$ and $`(h_i,b_i)`$, no finite choice of open fractions on a spanning set gives a point of its projected lattice. Here the lattice is the image of $`\Gamma`$, including the corresponding stock column $`(0,1)`$. Each residual column is nonzero in both projections by the original line bound with the other stock.

For example suppose an open spanning choice in the first projection gives a lattice point. Include the support of an integer representation and witnesses of rank three, preserving the point by adjustments on two independent interior slots. Take count residues $`p`$ times the residual coefficients of that representation. The height congruence holds. The limiting low phase in the first coordinate is integral, because the contribution of the omitted stock column to the representation is an integer. This gives a cut in the first correction on an exact height slice. The two correction gradients are independent there, so we can cross that cut away from any cut of the other correction. The resulting parity change is impossible. The argument with the roles reversed proves the second restriction.

At least one projected residual list has no nontrivial finite nonnegative relation. Otherwise the two relations would yield bounded blocks of actual residual terms, one with projected sum along each stock. Clear denominators so that the block along $`A`$ sums to $`\ell A`$ for an integer $`\ell`$. A nonpositive $`\ell`$ gives a bounded-length projected zero after adjoining copies of $`A`$. Thus $`\ell>0`$. If $`s_A`$ is the stock size, take $`\lceil(p-s_A)/\ell\rceil=o(p)`$ disjoint copies of the block and enough copies of $`A`$ to sum to $`pA`$. Do the same for $`B`$ disjointly, possible even with shared residual types since all required types have positive mass. Two disjoint projected zeros are impossible. Thus at least one of the two lists satisfies the cone hypothesis of the rank-two open selection lemma. By the lemma and its infinite-moment extension, that list has a ray carrying mass at least one.

The [height interval argument](layers.md) next treats this model under finite absolute first moments.
