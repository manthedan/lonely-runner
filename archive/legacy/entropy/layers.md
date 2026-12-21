# Progression layers have finite entropy on the required projections

[Main results and proof index](README.md)

We begin the proof of [Theorem B](README.md#3-the-progression-case). Take a subsequence giving a prescribed return process limit. Further subsequences keep that limit.

## 1. Layers with compact speed ratios

The tight family can be partitioned, up to arbitrarily small limiting density, into countably many positive-density pieces each in one fixed-complexity progression. Indeed take the successive approximating unions at errors decreasing to zero and assign each speed to the first progression containing it. For the return process also split speeds into countably many fixed bands of $`v/B_N`$ bounded above and away from zero. Take limits of every fixed piece's density on a common extraction. On each compact speed region, finitely many bands suffice and a finite prefix of the progressions omits arbitrarily little density. Pieces of zero limiting density there can be ignored.

Each positive-density piece has a presentation as in [Bases §1](../progressions/bases.md#1-presentations). We work separately on each such piece, without merging bases. Write $`A_N`$ for a shrinking basis of its horizontal lattice of covolume $`1/N`$, of dimension $`d`$. The indices are integer columns $`(j,k)`$ with $`|A_N j|,|k|=O(1)`$, and

```math
v=a_N A_N j+b_N^T k,\qquad a_N A_N\in\mathbb Z^{1\times d},\quad b_N\in\mathbb Z^r.
```

There is no nonzero bounded relation, in the sense that a nontrivial solution with $`v=0`$ must have $`|A_N j|+|k|`$ tending to infinity. We have $`|a_N|+|b_N|=O(B_N)`$ by [the coefficient bounds for a compact speed range](../principal-sparse/bands.md#3-lattice-presentations-and-sizes-of-coefficients). Split into the finitely many fixed layers $`k`$ and retain those with positive limiting density. For each take limits

```math
a_N/B_N\to\lambda_0,\qquad b_N^T k/B_N\to\kappa_0.
```

We reserve $`\lambda`$ for the finite coordinate ratio. A zero layer in horizontal dimension one has negligible density by (A), since its labels lie in multiples of a fixed step up to $`O(N)`$ times the step. All of these reductions can be made for countably many pieces by diagonal selection.

## 2. Normalizing the speeds at one prime

Use any fixed prime $`p`$. For a layer let $`m_N`$ be the minimum $`p`$-valuation of the entries in the integral row $`(a_N A_N,b_N^T k)`$, with zero entries assigned infinite valuation. This minimum is finite since the selected speeds are positive. Pass to $`p`$-adic limits

```math
p^{-m_N}(a_N A_N,b_N^T k)\to (r_*,g_*)\in\mathbb Z_p^{d+1}.
```

At least one entry is a unit. Include $`u_N=p^{-m_N}v\in\mathbb Z_p`$ in the speed label. The limit $`u`$ is nonzero at every root almost surely. Indeed if the row component has a unit entry, the fraction of the bounded-window horizontal indices per $`N`$ satisfying

```math
p^{-m_N}(a_N A_N j+b_N^T k)\equiv0\pmod {p^l}
```

is $`O(p^{-l})+o_l(1)`$ for fixed $`l`$. This follows by the Riemann sums on the finitely many residue classes of the shrinking horizontal lattice, of mesh tending to zero also on each fixed sublattice. If only the final entry is a unit, there are no such indices for $`l\ge1`$. The same bounds apply to arbitrary selected subsets, in units of $`N`$. Use the root intensity domination on compact time and finite-coordinate windows and then $`l\to\infty`$.

At the common time of any finite collection of roots their ratios $`a_p/u_N`$ agree. In the solenoid construction [Cluster pairs §1](../cluster-pairs/process.md#1-roots-and-clusters), a finite root at center $`z\in\mathbb Q`$ has finite coordinate $`a=v(\beta-z)`$, so the ratio is $`p^{m_N}(\beta_p-z)`$. This passes to the limit by [grouped convergence](../cluster-pairs/process.md#2-finite-tests-and-convergence) and $`u\ne0`$. At finite $`N`$ translation of $`\beta_p`$ by $`p^{-m_N}b`$ preserves the law of the raw process and changes $`a_p`$ to $`a_p+b u_N`$. The induced mark transformation is continuous and invertible, taking compact windows into compact windows uniformly for the indicated speed labels. Thus the finite shear invariance also passes to the limit.

## 3. Coding by the uncolored lattice

Take also the uncolored lattice and all its congruence data in the limit for this layer, using uniform $`T`$ on $`[0,N!)`$. This gives the same finite-window return laws by [Support §1](../sparse-prediction/support.md#1-parts-and-processes). At finite $`N`$ the extended matrix is

```math
M_N(T)=
  \begin{pmatrix}
A_N&0&0\\
NT a_N A_N&N&NT b_N^T\\
0&0&I_r
\end{pmatrix}.
```

In this representation the finite coordinate at a center $`z`$ is the diagonal rational $`-vz`$. A cluster root is ordinary exactly when this coordinate is integral. In the limit use a real frame $`M`$ and a congruence frame $`\gamma`$ as in [the observations of Bases §1](../progressions/bases.md#observations). Thus an integer coefficient column $`q`$ in this frame has original coordinates $`\gamma q`$ at all finite primes. The time-one transformation of these data is unipotent on each real congruence level by [the local flow](../principal-sparse/flow.md#4-proof-of-the-conditional-haar-law) with parameter $`-1`$. Its entropy is zero by [the elementary covering argument](../sparse-prediction/history.md#2-entropy-of-the-lattice-observations). Independence between different layers' observations is unnecessary.

We claim that in one unit of real time all **ordinary** roots of this layer can be encoded by a binary string of integrable length given these zero entropy observations. For $`q`$ an integer column with layer $`k`$, write

```math
Mq=(y,z_0,k),\qquad \gamma q=(j_f,n_f,k).
```

At ordinary roots the possible speed, time and marks are

```math
x=\lambda_0 y+\kappa_0,\qquad s=z_0/x,\qquad
u=r_* (j_f)_p+g_*,\qquad a=n_f.
```

Keep only a bounded region of $`y`$, the prescribed compact positive range of $`x`$ and $`0\le s<1`$. Omit the zero column. This gives a finite list of possible entries. Its length has finite expectation. Indeed it is bounded by a full count in a fixed bounded window of the linear lattice or one offset layer, with the Haar mean given by the ordinary lattice mean formula or uniform translation, as in [Incidence §1](../progressions/incidence.md#1-conditional-counts). Only the marginal uncolored law for this one piece is used.

To check that the list suffices even for arbitrary index selections, use convergent local frames $`M_N(T)\gamma_N\to M`$ with $`\gamma_N`$ integral in the extended group and with congruences converging to $`\gamma`$. These can be used in a coupling of the real and finite observations with the root configurations, as in [the countable support argument](../sparse-prediction/support.md#3-a-countable-support-visible-from-the-lattice). For a finite ordinary root, its original coefficient column is $`(j,-vz,k)`$. Its coordinates $`q`$ in the converging frame are integral and bounded by the compact position and time bounds. Thus on a convergent sample there are finitely many possibilities there. Passing to the limit gives the displayed formulas, including the finite-coordinate formula for $`u`$. Every root in the open-and-closed finite window $`\widehat{\mathbb Z}`$ is obtained this way. Time endpoints have zero intensity. A fixed column gives at most one occurrence before passage to the limit by distinctness of the speeds and the choice of one representation per speed. Hence the limiting multiset is a submultiset of the candidate list. If candidates coincide, one can use a fixed ordering and fill the required multiplicities first. A finite-valued tag on a speed needs only a fixed finite alphabet in place of the binary one.

Let $`K`$ be the length of the candidate list. Its entropy is finite since $`\mathbb E K<\infty`$, for instance by comparison with a geometric distribution. The entropy of the selected word is at most $`H(K)+\mathbb E K\log b`$ for the fixed alphabet size $`b`$. Use the same coding on each time-one translate. The ordinary process is a factor of the lattice observations joined with the sequence of words. Entropy subadditivity and the one-symbol bound show its time-one entropy is finite. This verifies the finiteness required in [Theorem A](README.md#2-the-entropy-theorem), since the projection there is contained in the ordinary one when $`u\in\mathbb Z_p`$.
