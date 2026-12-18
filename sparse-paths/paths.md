# A sparse family forced by the paths

[Main results and proof index](README.md)

Use the parameters of [finite resolution](finite.md), with

```math
N\ge P^{4+\xi},\qquad P^{\kappa/8}\le H\le P,\quad
H/P\le h\le H,\qquad 1\le Q\le H,\qquad Y=Nh,\quad M=H/Q.
```

Write $`B_Q(\theta)=H^{-1}\sum_{m\asymp M}c_m F(m\theta)`$ as in [Short paths](../energy-height/nonrational.md), here called *Paths*. The minor set for this role is the complement of the arcs

```math
\theta=c/q+u/(NH^2),\qquad (c,q)=1,\qquad
q\le H^2\max(1,h)P^\epsilon,\quad q|u|\le H^3P^\epsilon. \tag{1}
```

On them $`u'=hu/(QH)=YM(\theta-c/q)`$, taking the centered lift. These arcs are disjoint. We prove

```math
NH^2\int_{\mathrm{minor}}|B_Q|^3\,d\theta\ll\mu H^{-\gamma}. \tag{2}
```

On the arcs in (1) with $`q>P^{2+\epsilon}`$ the same estimate holds for the full sum when $`c_m`$ comes from the smooth test of [finite resolution](finite.md). Here $`\gamma>0`$ is fixed. As in Paths the notation $`\lesssim`$ allows losses $`H^{o(1)}`$.

The proof first locates rational approximations to the angles. On a second application we work only with terms having prescribed dyadic $`(m,q)`$. This restriction bounds the number of different starting denominators that can be paired to one endpoint.

## 1. Keeping a positive share of the level

Use the smaller family within (1) specified by

```math
q\max(1,|u'|)\le h H^2P^\epsilon/Q^3. \tag{1a}
```

Indeed (1a) implies (1) since $`|u'|=h|u|/(QH)`$. We treat the complement of (1a) first, then the part of (1a) with $`q>P^{2+\epsilon}`$. Suppose one of these regions contributes at least $`\mu H^{-o(1)}`$ to the normalized cubic along a sequence. By Paths §1 choose a dyadic level $`|B_Q|\asymp\delta`$ contributing this much. The global square bound there gives

```math
1/M\lesssim\delta\lesssim\mu/Q.
```

For the complement of (1a) take all the multipliers. For the region with $`q>P^{2+\epsilon}`$ each point already has the data (1). Fix dyadic ranges for $`q`$ and $`\max(1,|u'|)\asymp U_*`$ and a dyadic range $`G\le(m,q)<2G`$ so that on a subset still contributing at least $`\mu H^{-o(1)}`$ to the original cubic we have

```math
\left|\frac1H\sum_{\substack{m\asymp M\\G\le(m,q)<2G}}
c_m F(m\theta)\right|\gtrsim\delta. \tag{3}
```

Indeed there are only logarithmically many ranges in each parameter and the triangle inequality gives the choice at each point. We keep $`\delta`$ from the full sum throughout.

Partition the circle into intervals of lengths comparable to $`1/(YM)`$, at most $`1/(10YM)`$. Select intervals with comparable measure of the chosen subset, retaining at least a subpower fraction of this measure. Here and below the number of intervals needed is polynomial in $`H`$. To see this, choose one point of the subset per interval meeting it. After separation in boundedly many colors, squared sampling of the trigonometric polynomial $`B_Q`$ of degree $`O(YM)`$ gives

```math
\#\text{intervals}\ \ll YM\delta^{-2}\int|B_Q|^2
  \lesssim \delta^{-2}\mu h M^2/H^2.
```

The relative measures inside the intervals can therefore be cut off below a sufficiently small fixed power of $`H^{-1}`$ and then grouped dyadically. In fact their sum is at least a subpower multiple of

```math
K_0=\frac{\mu h}{QH\delta^3},
```

which is bounded below by a fixed negative power. Choose a separated color, with one angle per interval as above. In the second region a selected interval can meet only one of the rational arcs in (1a), since for two allowed denominators

```math
qq'/(YM)\le hH^3 P^{2\epsilon}/(NQ^5)\le P^{2\epsilon-\xi}
```

and the same upper bound holds with either of the two offsets in place of $`1/(YM)`$.

Bin the values of $`F`$ at spacing $`1/Y`$ as in Paths §1. For each angle there is a dyadic level $`\lambda\ge H^{-4}`$ of bin maxima, in one separated color, giving at least $`H\delta/\lambda`$ incidences up to subpower factors. Only use the chosen multipliers, by (3) in the second region. Fix the level and color on a subpower fraction of the angles. Thin the incidences arbitrarily so each angle has the same positive degree. We write $`K`$ for the number of angles now, $`L`$ for the number of right bins, $`I`$ for the number of incidences, $`D_1=I/K`$, $`D_2=I/L`$. Thus $`K\gtrsim K_0`$ and by Paths (4)–(5)

```math
D_1\gtrsim H\delta/\lambda,\qquad
D_1 D_2\gtrsim (K/K_0)(M/\delta)\max(1,\mu H^\kappa\lambda^2).
```

In every subsequent selection of angles it suffices to keep $`K H^{-o(1)}`$ of them. Their intervals will still carry at least $`\mu H^{-o(1)}`$ in the original normalized cubic on the chosen subset, including condition (3) when imposed.

## 2. Endpoint counts

Retain the notation of Paths §§1–3 for the graph and paths. In particular we use the following limiting exponents to base $`H`$ after taking subsequences,

```math
\begin{gathered}
\delta=H^{-p+o(1)},\quad \lambda=H^{-a+o(1)},\quad Q=H^{z+o(1)},\quad
\mu=H^{-y+o(1)},\quad H/h=H^{\rho+o(1)},\quad K=H^{k+o(1)},\\
k_0=3p-y-z-\rho,\qquad k\ge\max(0,k_0),\quad
\sigma=(\kappa-y-2a)_+,\quad y+z\le p\le1-z,\quad a\ge y.
\end{gathered}
```

In Paths the value of $`k`$ could be taken equal to $`\max(0,k_0)`$. The lower bound suffices here. All exponents are bounded.

Perform the two divisor choices, splitting into copies and the two prunings of Paths §2. In its notation $`D_A=D_1`$ up to bounded factors by construction, and $`D_B\gtrsim D_2`$. After choosing the dyadic denominator and pruning the steps there are still $`K H^{-o(1)}`$ distinct starting angles. Indeed before step pruning the directed edge count is at least $`I D_B H^{-3\tau-o(1)}`$. The deletions cost $`O(I D_B H^{-7\tau+o(1)})`$. The largest outdegree per copy is $`O(D_A D_B)`$, and the number of copies per angle is subpower after the slow limiting choice of tolerances there.

Write $`b=b_*`$ for the exponent of the left divisor size $`B`$ and $`w`$ for that of $`RD`$ as in Paths (8), so

```math
0\le b\le p-a-z,\qquad 0\le w\le1-z-b. \tag{4}
```

Here $`D`$ denotes the translation denominator scale inside a step. At each surviving starting copy the number of paths of any fixed length $`j`$ satisfying the coprimality conditions is at least $`(D_1D_2)^j H^{-o(1)}`$. In the second region write $`q_0`$ for the starting angle's denominator in (1). Include $`q_0`$ as an extra factor of the previous product $`Z_i`$ in the first coprimality condition at every step. It has polynomial size and the same frequency proof applies. In particular the first integer coordinate of the path triple in Paths (9), denoted here by $`A`$, satisfies

```math
(A,q_0)\lesssim1, \tag{5}
```

since $`A=\prod_i d_i x_i`$ with $`d_i\mid c_i`$.

For $`X=(RD)^j`$ and $`Z=YM/B`$ the integer triples $`(A,V,n)`$ for a fixed terminal copy have

```math
A,V\asymp_j X,\quad |A s_0-V s_j-n|\ll_j X/Z,\quad
(A,V,n)\lesssim1,\qquad s_i=b_i\theta_i\bmod1.
```

We use lengths with $`jw\le2`$ and $`2jw+z+b\le5`$. We have

```math
Z\ge H^{5+\xi-z-b-o(1)},\qquad Z\ge H^{6+\xi-\rho-z-b-o(1)}
```

by $`h\ge H/P`$ and $`N\ge P^{4+\xi}`$. In particular $`X^2/Z=o(1)`$.

The recovery argument of Paths §3, from factoring the two positive coordinates through the count of inverse branches, needs only $`X/Z=o(1)`$ and gives at most a subpower multiple of $`B^{2j-2}(C/D)^j`$ paths per triple and terminal. As $`M=BCR`$, summing distinct triple counts over terminals gives at least $`H^{L_j-o(1)}`$ at each starting copy, where

```math
L_j=2b+j(p-b+\sigma+k-k_0+w). \tag{6}
```

## 3. The rank and the length

Set $`S=L_j-k`$. We can choose $`j`$ such that

```math
S>0,\qquad S>3jw-6+\rho+z+b-\xi,\qquad
b+2jw-S\le3-\rho-4z-y. \tag{7}
```

Indeed for $`w>0`$ take the lengths of Paths §4.

* If $`2w>p`$ use $`j=2`$.
* If $`2w\le p`$ and $`3w>b`$ use $`j=3`$.
* Otherwise use the least $`j\ge4`$ with $`jw>b`$.

If $`w=0`$, take $`j\ge4`$ large, using $`p-b+\sigma>0`$ by (4) and $`a\ge y`$. All lengths satisfy $`jw\le2`$ and $`2jw+z+b\le5`$, using $`w\le1-z-b`$. Put $`E_j=(3-j)(p-b)+b`$. Then

```math
S=jw-E_j+y+z+\rho+j\sigma+(j-1)(k-k_0).
```

This is positive by the length choices. The last two bounds of (7) follow from

```math
E_j+b+jw\le3-3z,\qquad jw\le2.
```

For $`j=2`$ the first left side is $`p+b+2w`$, for $`j=3`$ it is $`2b+3w`$, and for $`j\ge4`$ it is at most $`2b+1-z`$ since $`jw\le b+w\le1-z`$.

A terminal of real rank three gives $`O_j(X^3/Z)`$ distinct triples. In fact the containing parallelepiped in the three coordinates has that volume up to constants. If three independent lattice points lie inside, translates of a fundamental parallelepiped of their span over the integers, based at points from a single coset, have disjoint interiors and lie inside a bounded dilation. Sum the resulting volume bound over the cosets, whose number is the absolute determinant of the three points. This proves the assertion without requiring the parallelepiped to contain a primitive basis. By (7) the total across these terminals is negligible compared with (6).

The remaining triples have rank at most two at each terminal. For fixed slope $`A/V`$, the triples are proportional by $`X^2/Z=o(1)`$ and integer cross multiplication, so each slope has subpower multiplicity by the gcd restriction. Since there are only $`H^{k+o(1)}`$ terminal copies, at each start we can retain $`H^{L_j-o(1)}`$ distinct triples counted with their terminals for which the number $`J`$ of distinct slopes at the terminal is at least $`H^{S-o(1)}`$. To justify the threshold one can discard terminals with fewer than half the average number of remaining triples per terminal. In particular these terminals all have rank two. When $`w=0`$ the lower bound for $`J`$ is already impossible.

## 4. The two rational endpoints

At one retained terminal set $`e_1=A s_0-Vs_j-n`$. The points $`(A/V,e_1/V)`$ lie on one line in a rectangle of side lengths $`O_j(1)`$ and $`O_j(1/Z)`$. Ordering on the line after rescaling gives two distinct slopes with differences in the two coordinates $`O_j(1/J)`$ and $`O_j(1/(JZ))`$, respectively. Equivalently their determinant $`\Delta=AV'-A'V`$ and the errors satisfy

```math
0<|\Delta|\ll_j X^2/J,\qquad
|V'e_1-Ve_1'|+|A'e_1-Ae_1'|\ll_j X^2/(JZ).
```

For the second term in the sum use also $`|e_1|/V\ll_j1/Z`$. Solve both equations with errors set to zero. This gives rational replacements of $`s_0,s_j`$ with common denominator $`|\Delta|`$, satisfying all the equations of the terminal exactly by rank two. Dividing by the respective $`b_i`$ with the original branches gives rational points $`c_i/q_i`$ on the circle, in lowest terms, for $`i=0,j`$. They obey

```math
q_i\max(1,YM\|\theta_i-c_i/q_i\|)
  \ll_j BX^2/J\le H^{3-\rho-4z-y+o(1)} \tag{8}
```

by (7). Both satisfy (1a) eventually. This contradicts the choice of region in the first case, proving (2) and the same bound outside (1a).

In the second region (8) must recover the original approximations at both ends by disjointness. In particular $`q_i`$ denotes the original denominator there. The exact relation implies

```math
q_0\mid A b_0 q_j.
```

By (5) and the multiplier restriction,

```math
(A b_0,q_0)\le (A,q_0)(b_0,q_0)\lesssim G.
```

Here $`b_0`$ divides an incident multiplier at the starting copy. Consequently each terminal copy can be used with at most $`G H^{o(1)}`$ different values of $`q_0`$. Indeed $`q_0`$ is a divisor of $`q_j`$ times an integer $`\lesssim G`$, and $`q_j`$ has subpower divisor count.

Let $`\mathcal Q`$ consist of the starting denominators of the surviving copies in §2. For one starting copy for each $`q_0\in\mathcal Q`$, equation (8) bounds the number of slopes at any retained terminal by $`O_j(BX^2/(q_0 U_*))`$. Hence this start uses at least $`H^{L_j-o(1)}q_0 U_* /(BX^2)`$ terminal copies. Summing and applying the preceding multiplicity bound gives

```math
\sum_{q\in\mathcal Q}\frac{q U_*}{G}
  \lesssim H^{k-L_j+b+2jw}\le H^{3-\rho-4z-y}
  \lesssim h H^2.
```

The subset represented by these starting intervals still contributes at least $`\mu H^{-o(1)}`$ to the normalized cubic of the restricted sum (3), by §1. Every point of that subset uses the same denominator as its representative in the interval. The bound just obtained qualifies the family for [finite resolution, §5](finite.md#5-a-multiplier-restriction-on-high-denominators). The resulting power saving contradicts this contribution. This completes the proof.
