# Blocks and normal vectors

[Results](README.md) · [Prime products](weights.md)

## 1. The estimate for exact blocks

Use the hypotheses of [§2](README.md#2-scores-on-triples) through the uniform integrability condition, with no additional restriction yet on $`D(\mathbf v)`$. Write $`\lesssim,\gtrsim,\asymp_*`$ for comparisons up to $`N^{o(1)}`$ factors and $`[Z]`$ for a limiting exponent in base $`N`$ along subsequences.

Take a union $`\mathcal U`$ of $`N^{o(1)}`$ pairwise disjoint products. Suppose each product satisfies one of [conditions O and G](../marked-harmonics/README.md#1-the-formula) at a fixed $`\kappa>0`$, after a permutation depending on the product. These are the following conditions on the original sublists, with no size bands required yet. Ordinary means fewer than $`N^{1-\kappa}`$ labels in every grid $`g[N^{1+\kappa}]`$. A plane exclusion on specified positions means no centered rank at most two progression as in (1) there carries at least $`N^{1-\kappa}`$ labels of each specified sublist.

* **O.** All three ordinary and plane exclusion on 2 and 3.
* **G.** Positions 1 and 2 ordinary, position 3 contained in one grid $`g[N^{1+o(1)}]`$, plane exclusion on all three positions together.

All subpower comparisons in the family are uniform. Split lists into a bounded number of pieces of size at most $`N`$ when needed. Round the hit intervals outwards on a fixed mesh of width $`0<\Delta<1`$ and subdivide products by rounded intervals, keeping the scores unchanged. Put

```math
d_v=(v,D_N),\quad p'_v(n)=p_v((n,d_v)),\qquad
m'_v=\frac{|I'_v|}N\mathbb E_{n\bmod v}p'_v(n),
```

suppressing the position, with rounded interval $`I'_v`$ and the small-prime modulus $`D_N\lesssim1`$ of [Exterior Scores](../exterior-scores/divisors.md#1-basic-restrictions).

These marks majorize the original ones and $`\sum_v(m'_v-m_v)=O_R(\Delta)+o(1)`$ in each list. Implicit constants may also depend on the fixed size and cap bounds.

Use dyadic bands $`T_i/2<v_i\le T_i`$ and exact pair gcds

```math
D_i=(v_j,v_k),\qquad G=(v_1,v_2,v_3)=(D_i,D_j),\qquad
D_*=\max_i T_i/G,
```

where $`i,j,k`$ are distinct. A block specifies all these data and one subdivided product. It consists of the label triples satisfying its exact conditions. In particular it need not be Cartesian.

**Proposition 3.** Take any family of $`N^{o(1)}`$ such blocks with the two largest bands comparable up to subpowers and all $`D_i/G\lesssim1`$. If

```math
D_*\le N^{11/8+o(1)}
\tag{5}
```

uniformly, the expected score on the family is at most

```math
\sum_{\mathrm{blocks}}\sum_{\mathbf v\ \mathrm{in\ block}}\prod_i m'_{i,v_i}+o(1).
\tag{6}
```

For use on $`\mathcal U`$, [Exterior Scores, Divisors §§1–2](../exterior-scores/divisors.md) first accounts for a fastest role separated by a power, discards pairs with gcd dividing too few labels, and accounts for blocks with a power gap in some $`D_i/G`$. This leaves just the blocks of Proposition 3 except for (5). The two comparisons have the same product upper bound charged only against removed label triples, with total error $`o(1)`$. They use the original caps, the full uniform integrability hypothesis for clipping and slowly decreasing power cutoffs. These steps work at arbitrary polynomial height as in [Middle Band, Height §1](../middle-band/height.md#1-blocks-with-exact-pair-gcds). In particular eliminating the exceptional gcds costs only $`o(N^2)`$ pairs over the full lists by the divisor bound. If positive scores on $`\mathcal U`$ obey the height hypothesis of Theorem 2, then (5) holds after dropping blocks carrying no score since $`D_*/2<D(\mathbf v)\le D_*`$.

## 2. Displacements

We prove Proposition 3. Drop blocks carrying no score. Treat each of at most six positional orders separately, so that all estimates at a given opposite pair can use the original cap once, over all remaining products in this order.

Use the variables of [Exterior Scores, Normals §§1–2](../exterior-scores/normals.md#1-a-pair):

```math
\begin{aligned}
  g_0&=G/(G,D_N),& g&=G/g_0\lesssim1,&
  y_i&=v_i/g_0,& Y_i&=T_i/g_0,\\
  H&=\max_iY_i/N,& H_i&=\max_{j\ne i}Y_j/N,&
  r_i&=H_i/H,& \mathbf x&=y/(NH).
\end{aligned}
```

The scale $`H`$ without arguments is distinct from the pair-height function $`H(v,w)`$. We have

```math
N^\epsilon/2\le H\le N^{3/8+o(1)},\quad
H_i\asymp_*H,\quad 1/2\le\max_i x_i\le1.
\tag{7}
```

Indeed $`H=gD_*/N`$ and some scored triple gives (3) in each block. On the block $`(y_j,y_k)=D_i/g_0\lesssim1`$, and $`d_{v_i}\mid y_i`$. We may suppose $`Y_i\gtrsim N`$ for each $`i`$ since smaller bands with a fixed power gap permit power-fewer than $`N`$ distinct integers in the divided role. Such blocks together cost $`o(1)`$ by the pair cap and the pair estimate below. Use successively smaller fixed gaps by a diagonal choice.

At a scored triple with numerator vector $`n`$ put

```math
m=(v/G)\times n,\qquad A=g m/H,\qquad
\ell_i=\frac{v_j n_k-v_k n_j}{D_i},\qquad
B_i^*=\frac{H(v_j,v_k)}N
```

in cyclic order. Thus $`m_i=(D_i/G)\ell_i`$, and the $`\ell_i`$ are nonzero integers.

For a specified $`\ell_i`$ the pair hits have probability $`O_R(1/(N^2B_i^*))`$ by the pair calculation cited above, and $`|\ell_i|\le C_R B_i^*`$ for fixed $`C_R\ge1`$. Thus the pair cost is $`O_R(1/N^2)`$, or $`O_R(1/(d N^2))`$ if $`d\mid\ell_i`$. We have $`|A_i|\ll_R r_i`$ and may require

```math
|A_i|\ge\eta r_i\quad(1\le i\le3) \tag{8}
```

for fixed $`\eta>0`$ at total cost $`O_R(\eta)`$. Indeed failure forces $`0<|\ell_i|\le2\eta B_i^*`$, depending only on the opposite pair and time, so the cap bounds the sum over all completions on the family at once.

## 3. The common divisor of the normal

At further cost $`o(1)`$ we may require

```math
(m_1,m_2,m_3)\le N^\nu \tag{9}
```

for **any** fixed $`\nu>0`$. The argument of [Exterior Scores, Normals §3](../exterior-scores/normals.md#3-the-normal-cutoff) extends as follows.

Otherwise pass to positive limiting weight in the excluded event. The primitive vector $`a`$ underlying $`m`$, taken with first coordinate positive, has $`a\cdot v=0`$ and

```math
|a_i|\asymp_* h,\qquad h=\max_i |a_i|\ll_R H N^{-\nu}.
```

Indeed use (7) and (8), with $`\eta`$ fixed. Two independent such vectors at the same triple would have cross product of norm $`O_R(H^2)`$ a nonzero integral multiple of $`v/G`$, of norm $`\asymp_*NH`$, which is impossible.

The part with $`h=N^{o(1)}`$ costs $`o(1)`$ by [Harmonic Projections, Theorem 2](../harmonic-projections/README.md#2-hits-and-the-single-grid-question), applied to the full polynomially bounded lists with one sparse list, (3), the original caps and nonzero displacements.

Thus by diagonalization we can keep positive weight with $`h`$ above a fixed positive power. Give each record $`(v,a)`$ weight $`N^2`$ times its expected score on this event. For each fixed opposite pair and $`d\ge1`$ the weight with $`d\mid a_i`$ is $`\lesssim1/d`$: this forces

```math
d/(d,u)\mid\ell_i,\qquad u=D_i/G\lesssim1,
```

so sum the capped pair estimate over the subpower many $`u\mid D_i`$ at the pair. Restrict to dyadic $`H,h`$ with weight $`\gtrsim N^2`$. Then

```math
0<\gamma=[h]\le[H]-\nu,\qquad
\mu=[D(\mathbf v)]=1+[H]\le11/8.
```

Together with $`D_i/G\lesssim1`$, this contradicts [Marked Harmonics, Angles (4)](../marked-harmonics/angles.md#1-multiplier-estimate). This proves (9).

## 4. Separating the limiting scale

First take the family with $`H\le N^{3/8-\delta}`$ for fixed $`\delta>0`$. Here [the harmonic integral comparison of Exterior Scores](../exterior-scores/integrals.md#3-the-comparison) gives (6) plus $`O_R(\eta)`$ using the normal restriction $`(m_1,m_2,m_3)\le H^{1/10}`$. It suffices to have (9) with $`\nu<\epsilon/20`$ by (7). We recall how the hypotheses transfer.

* Both O and G give the two ordinary roles and common three-role exclusion of Exterior Scores. These pass to the divided labels $`y_i`$ after restricting to multiples of $`g_0`$, by multiplying any forbidden steps by $`g_0`$. The modified marks are valid there by $`d_v\mid y_i`$. This is the time change of [Normals §4](../exterior-scores/normals.md#4-dividing-the-speeds).
* The upper exponent enters this comparison at the divided labels $`y_i\le NH`$. The subpower size and height changes in its final comparison fit between $`3/8-\delta`$ and $`3/8`$.

  Indeed [Parallel Classes, Application §3](../parallel-classes/application.md#3-triples-and-a-single-grid) supplies [the angular estimate](../explicit-grid/README.md#2-using-the-angular-estimate) for every fixed upper exponent sufficiently close to $`3/8`$ from below. In particular for such an exponent $`\alpha`$ the condition $`2\alpha<3/4`$ has a fixed power margin.
* The exact gcd signs keep the main charge restricted to the label triples in each block and the power errors sum to $`o(1)`$. The $`O_R(\eta)`$ losses come from the full capped pair sums and the error of the real majorant per triple summed over disjoint blocks, independently of $`\delta`$.

For fixed $`\Delta,\eta`$ decrease $`\delta`$ to zero sufficiently slowly for the preceding summed bound to persist. In the remaining family,

```math
H=N^{3/8+o(1)},\qquad B_i^*=N^{3/8+o(1)}
  \quad\text{on each block}. \tag{10}
```

The second comparison follows from $`H_i\asymp_*H`$ and $`D_i/g_0\lesssim1`$. On these blocks we will instead use (9) with a smaller fixed $`\nu`$ selected after the prime intervals are chosen. No power margin in (10) below $`3/8`$ is assumed. Continue with [Prime products](weights.md).
