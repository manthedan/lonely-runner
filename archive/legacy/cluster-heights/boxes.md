# Passage to a common progression

[Main results and proof index](README.md)

We verify the rest of [Theorem 1](README.md#1-the-result) using [Cluster Planes](../cluster-planes/README.md#1-the-characterization). We detail how all scale restrictions after individual concentration hold here.

## 1. Fixed pieces

Assume (1). As in [Concentration §1](../cluster-planes/concentration.md#1-fixed-pieces-with-large-counts), the probability of the count threshold in one role on a sublist of size $`\rho N`$ after its own deletion is at most $`\lesssim\rho^2\sigma_i`$. In particular $`\sigma_i\gtrsim\sigma`$ and hence $`\sigma_i\asymp_*\sigma`$ for every role.

For any fixed $`\lambda>0`$ remove pieces of at least $`N^{1-\lambda}`$ labels successively from each role so long as they lie in a centered progression of rank at most two and volume at most $`N^{1+\lambda}`$. By [Proposition 2](samples.md), the remainder in each role satisfies

```math
\Pr\{ T_{\mathrm{rem}}\ge N^{-\delta}N/L_i\}
  \le N^{-\delta}\sigma_i
```

for some fixed $`\delta>0`$. Otherwise letting $`\delta\downarrow0`$ on a violating subsequence yields a further such piece.

To bound the deletion errors fix one role and suppress the index. For any fixed $`0<\tau<1/20`$, a center carrying at least $`N^{1-\tau}/L`$ hits has reduced denominator $`q\le h L N^\tau`$ by counting multiples, and $`t`$ lies within $`2/(Y M)`$ of the center. There are at most $`\lesssim L N^\tau`$ possible denominators by summing the divisor counts of all labels. For two denominators $`q,r`$ the measure of overlap of the arcs about distinct centers is

```math
\ll q r/(Y M)^2.
```

Indeed their nonzero differences lie on the grid of denominator $`\operatorname{lcm}(q,r)`$ with multiplicity at most $`\gcd(q,r)`$ per grid point. Distinct centers contributing at one time are distinct even modulo one in the same real lift. Summing proves that a second center of this size occurs on measure at most

```math
\lesssim \left(\frac{h L^2 N^{2\tau}}{Y M}\right)^2
  =\frac{L}{N A^2}\frac{L N^{4\tau}}N,
```

negligible against the retained measure.

Outside these exceptional sets, changing the deletion from the full role's most frequent center to a piece's own most frequent center costs at most this second-center count per piece, including the remainder. Let $`\lambda\downarrow0`$ slowly so that the exceptional bounds on the remainders and their thresholds are negligible. As in Concentration §1, the errors still sum to a negligible loss over the subpower many pieces. We retain (1) on one fixed piece per role with its own deletion.

## 2. A common enlarged box

Apply [Concentration §§2–4](../cluster-planes/concentration.md#2-normalizing-a-piece) on the pieces. Normalization uses only the label interval and the sizes of the pieces. For each role and time, hits at two or more centers supply spanning images for the plane calculation there. With the respective side lengths $`I_i,J_i`$, we have

```math
\frac{M_i N}{I_i J_i L_i}\asymp_* A_i,
```

growing by a fixed power. Thus the triangulation, determinant test and enlargement there all apply, giving proper progressions $`P_i^+`$ of sizes $`n_i\asymp_*N A_i^2`$ on polynomially bounded labels. At each retained time (9) there holds for multipliers $`1\le q_i\lesssim L_i`$.

Apply [Common §1](../cluster-planes/common.md#1-the-level-and-multiplier-length). The term from zero differences is $`\lesssim\sigma^2`$, negligible since $`\sigma\le N^{-5/8}`$. The nonzero term uses only polynomial bounds and gives $`n_i\asymp_*n_j`$ for all roles. Hence $`A_i\asymp_* A`$ and $`L_i\asymp_* M/A`$. In [Common §2](../cluster-planes/common.md#2-the-ratios-of-denominators) the paired peak test uses multipliers up to $`\lesssim M/A\lesssim N^{3/8}`$, eventually at most $`(\max_i n_i)^{.4}`$. It applies whenever $`M/A`$ has positive exponent, and the required ratios are immediate otherwise.

The lifting and change of basis in [Common §3 onward](../cluster-planes/common.md#3-lifting-to-the-plane) now use only the subpower ratios, polynomial bounds, $`A`$ growing by a power and the previously verified plane calculation. They give (2), (3) and the required properness. Finally $`J\lesssim\sqrt N`$ is negligible against $`N/L_i\ge N^{5/8}`$ in the deletion of the axis there. This proves necessity.

## 3. Converse

Use [Building simultaneous hits](../cluster-planes/converse.md). Its prime denominator scale $`Q\asymp_* M/A`$ may be enlarged by the required subpower since $`Q/I\lesssim N^{-1/8}`$. Thus the large sieve error there is negligible. The properness scale is a power, and the steps and nonzero determinant used in the branch construction are polynomially bounded. At each successful branch the count before deletion is $`\gtrsim N/Q`$ against at most $`2J`$ hits per center among the constructed hits, so a deletion is harmless. The plane calculation above applies to (3) in each role and makes the contributions disjoint at distinct prime denominators. The measure lower bound there is therefore $`\gtrsim Q^3/(N M^2)\asymp_*\sigma`$, as required.
