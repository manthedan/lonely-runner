# Alignment and geometry at the relative scale

[Main statements](README.md)

Throughout, $`\log N/\log H\to\infty`$. The subpower bounds here refer to $`H`$. We use $`H`$ instead of the parameter $`P`$ in the main statements. When $`H`$ is between two fixed positive powers of $`P`$, all fixed exponents may be reduced by constants depending on those powers. We write $`A\lesssim B`$ for $`A\le B H^{o(1)}`$.

## 1. Alignment

Use [spectral rows, alignment §§1–3](../spectral-rows/alignment.md) with

```math
H^\tau\le L\le H^C,\qquad
1\le B\le H^C,\qquad N\le Y_2\le Y_1\le NH^C
```

for fixed $`0<\tau<C`$. Use $`H^{\pm o(1)}`$ for every multiplicity, amplitude or spacing loss, $`NH^{\pm o(1)}`$ for the target volume or count, and a lower bound $`H^\zeta`$ on the reduced height in the alignment theorem, with $`\zeta>0`$ fixed. Thus its hypotheses still use $`|\Theta|\gtrsim Y_1B^2/(NL)`$ and separation $`\gtrsim1/(Y_1LB)`$. The conclusion holds with this convention.

Indeed [the row estimate](peaks.md#2-two-versions-of-the-row-estimate) gives the same dichotomy, including projection onto the two-dimensional lattice when the rank-one alternative fails. In that case the two resulting axes satisfy

```math
M_1M_2=N H^{o(1)},\quad M_i|u_i|\lesssim Y_2,
  \quad |q s u_i-z_i|\lesssim 1/(L M_i)
```

for the retained angles and some common $`q\lesssim1`$. The proof of the last estimate uses only the orthogonality of the old integral covector on the short relations and the basis bounds for the two projected vectors. A zero determinant for half the retained rows would give the rank-one conclusion as there by counting occupied bins at the stated scales.

The later selection of first and second families in alignment §2 uses no powers of $`N`$ other than the factor $`1/N`$ in the displayed cardinalities and the length of the labels. The two divisor bounds in that proof require special care. First $`g=(u_1,u_2)\le H^{O(1)}`$ because the translated box contains $`\gtrsim N`$ distinct labels in an interval of length $`O(NH^C)`$, all congruent modulo $`g`$. Second the determinant used in alignment §3 satisfies

```math
0< |J_1u_2-J_2u_1|
  \lesssim RY_2/(L M_1 M_2) \le H^{O(1)}
```

since $`|J_i-nsqu_i|\lesssim R/(L M_i)`$ and the main terms cancel. This gives subpower many choices of the divisor $`r`$ there. Also $`R\lesssim B`$ implies $`R^2=o(N)`$, so
$`\prod_i(1+R/(LM_i))\lesssim1+R/L`$. Counting inverse branches as there gives at most $`B^2 H^{o(1)}(1/R+1/L)`$ angles in the selected first interval. This is incompatible with $`\gtrsim B^2`$ angles when $`R\ge H^\zeta`$.

## 2. Occupied boxes

Use an ordinary list at exponent $`\kappa`$ to base $`H`$, in $`(Nh/2,Nh]`$ with $`1\le h\le H^C`$. A rank-two box of volume $`\lesssim N`$ is occupied when it contains $`\gtrsim N`$ labels. Put $`Y=Nh`$. For an occupied box

```math
M_1 M_2=NH^{o(1)},\qquad U=\max_i|u_i|M_i=YH^{o(1)},\qquad
1\le g=(u_1,u_2)<hH^{-\kappa}. \tag{1}
```

This is [geometry §1](../near-linear-grid/geometry.md#1-boxes-grids-and-maps). Indeed choose one representation per label. Each axis with length at least a fixed positive power of $`H`$ has a fiber with at least $`M_i H^{-o(1)}`$ indices, hence $`|u_i|M_i\lesssim Y`$. We may take every remaining axis to have subpower length by passing to subsequences. There is at most one such axis by the volume lower bound. It occurs with a nonzero index at some label by grid exclusion on the other step, proving the bound on that axis too. Zero steps are impossible by the same exclusion. The gcd bound follows by using the grid of step $`g`$.

The shortest nonzero integral relation of the steps has length at least $`H^{\kappa-o(1)}`$ in $`\|\cdot\|_M`$, as in that section. The division lemma of [geometry §4](../near-linear-grid/geometry.md#4-dividing-out-a-common-factor) holds with all subpower losses taken to base $`H`$. In detail if $`\gtrsim N`$ of these labels are divisible by $`k`$, the scaled lattice of representations with that congruence has two independent vectors of bounded length, since a single line through the origin would give a forbidden grid of length $`\lesssim N`$. The reduced basis there gives integral steps for the divided list and changes the volume by the index $`|\det T|`$ up to constants. Thus $`|\det T|\lesssim1`$ by counting labels, and the scaled box is compatible at subpower distortion with this new integral box. Scaling both assigned boxes by the same scalar preserves their compatibility test. Further rescaling either one by a rational number of subpower reduced height changes distortion by only subpower factors.

## 3. Simultaneous witnesses

Take finitely many occupied boxes as in §2 and write $`Y=\max_j Y_j`$. Use $`B,L`$ as in §1 and angles $`\Theta`$ separated by $`\gtrsim 1/(YLB)`$ with $`|\Theta|\gtrsim YB^2/(NL)`$. Suppose for every box at each angle $`\theta`$ there is an integer $`b_j=BH^{o(1)}`$, $`b_j>0`$, with

```math
|b_j\theta u_{j,i}-z_{j,i}|\lesssim 1/(L M_{j,i})\quad(i=1,2),\qquad
z_{j,1}u_{j,2}-z_{j,2}u_{j,1}\ne0\tag{2}
```

for an integer vector $`z_j`$. We call (2) an angular witness at that angle.

**Conclusion.** All these boxes are pairwise compatible at subpower distortion.

Here are the changes in [geometry §§2–3](../near-linear-grid/geometry.md#2-angular-hypothesis-and-alignment). As there, for a box of maximal height, the nonzero determinant has size $`\lesssim Y/(NL)`$. Thus there are $`\lesssim Y/(NL)`$ arcs of length $`1/(YL)`$ for $`b_1\theta`$, using multiples of the gcd of the steps and the classes of solutions to the determinant. The inverse-branch count in §1 applies with the second angular witness already given. Both divisor bounds hold by (1) and the same determinant cancellation. It follows that on at least half the angles all $`b_j/b_1`$ have subpower reduced height. Their least common multiple $`d`$ is therefore $`BH^{o(1)}`$. For the common witnesses at $`d\theta`$, each arc of length $`1/(YL)`$ contains at most $`B^2 H^{o(1)}`$ images counting choices of $`d`$, inverse branches and spacing. Pack $`\gtrsim Y/(NL)`$ such points.

Concatenate the axes as in geometry §3. Its Parseval estimate now bounds the common progression $`P_A`$ at a suitable dilation $`A=LH^{-o(1)}`$ by $`NA^2 H^{o(1)}`$. Since $`|P_1|\gtrsim N`$, the product of the truncated relation lengths is at most $`AH^{o(1)}`$. Each relation basis vector with orthogonalized length at most $`A`$ is orthogonal to the scaled integer vectors of the common witnesses, by integrality. Thus exactly one length exceeds $`A`$, since with none all determinants vanish, and with two the product is too large. The remaining lengths are $`\lesssim1`$. In the projection along the corresponding short relations, vectors in the unit ball lift to radius $`T\lesssim1`$ by rounding, with different projections giving different labels as $`T=o(A)`$. The count is bounded by $`|P_T|\lesssim |P_1|\lesssim N`$, using the progression growth formula of [row §5](../spectral-rows/README.md#5-growth-through-the-multiplier-scale) at $`T`$ and at $`A`$. The rank-two projected lattice thus has covolume at least $`N^{-1}H^{-o(1)}`$. The two projected vectors in each box are independent by (2), with determinant $`\le1/(M_1M_2)\lesssim1/N`$. The indices and hence the rational matrix denominators are subpower. Cramer's rule gives both distortion bounds as in geometry §3. This proves the conclusion.

An angular set of measure $`\gtrsim B/(NL^2)`$ suffices by packing.
