# A uniform positive proportion on a single near-linear grid

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give a uniform version of [the single-grid theorem](../single-grid/README.md). The proportion forced onto one integral grid stays bounded below as its length exponent decreases to one.

## 1. Statement and consequences

Let V be a nonempty set of at most N distinct positive integers. For uniform time modulo one put

```math
M(V)=\max V/\gcd V,\qquad
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for every }v\in V).
```

For a positive integer g, $`g[1,L]`$ consists of the positive multiples $`gj`$ with $`j\le L`$.

**Theorem.** There is an absolute constant $`c>0`$ such that for every $`\kappa>0`$ there exist $`\xi>0`$ and $`N_0`$ with

```math
N\ge N_0,\quad M(V)\le N^{4/3+\xi},\quad p_N(V)<c
  \quad\Longrightarrow\quad |V\cap g[1,N^{1+\kappa}]|\ge cN
  \quad\text{for some }g.
```

We can take $`c<1/2`$ throughout. The exponent gain $`\xi`$ and the starting point $`N_0`$ may depend on $`\kappa`$. No additive energy assumption on V is required.

In particular whenever $`M(V)\le N^{4/3+o(1)}`$ and $`p_N(V)\to0`$, one can choose steps g and a sequence $`\kappa_N\downarrow0`$ giving the conclusion for **all sufficiently large N** along the sequence. Use the result at $`\kappa=1/j`$ for j tending to infinity sufficiently slowly.

The same conclusion holds on every sublist after removal of at most $`cN/8`$ labels, provided initially $`p_N(V)<c/2`$. One can also insist that each counted label wins at least a fraction $`c/8`$ of its original centers when electing the smallest speed at each rational center. Indeed, first remove the prescribed labels, then all remaining labels with winning fraction below $`c/8`$ in the **original** election. Their combined removal increases avoidance by at most $`c/2`$, since an original hit implies an original winning hit at its own center and each label has total raw length $`2/N`$. The remaining list has reduced maximum at most $`M(V)`$ and is nonempty. Apply the theorem to this list.

The result leaves open a length bound by a fixed multiple of N and the Lonely Runner Conjecture.

## 2. A finite triple estimate

Use exactly the data in [the uniform triple estimates](../uniform-grid/README.md#2-a-finite-version-of-the-triple-estimates), making the following change. In place of grid exclusion at $`\kappa`$ on W and on any selection S require

```math
\sup_g|D\cap g[1,N^{1+\kappa}]|\le N/J
  \qquad (D=W\text{ or }S). \tag{1}
```

As before this condition does not apply to the full observed box P or the complement $`P\setminus S`$. The size, interval and cap bounds use a fixed integer $`C\ge2`$. The sparse list W has additive energy at most $`N^3/J`$. In the mixed case the presentation has lengths $`L_i\ge J`$, product between $`N/C`$ and $`CN`$, and the stated nonrelation condition through the J-fold box. The tested labels and scaled coefficients are bounded by $`N^{4/3+\xi}`$.

**Proposition.** For each $`\varepsilon>0`$ some integer J depending only on $`C,\varepsilon`$ suffices so that for each $`0<\kappa<.01`$ some $`\xi>0,N_0`$ give all three estimates there for $`N\ge N_0`$, namely

```math
\begin{aligned}
  \mathbb E F_k(X_q)&\le w^3/q^3+\varepsilon,\\
  \mathbb E F_k(X_1)&\le w^3-6(m-1)_+(w-m)+\varepsilon,\\
  \mathbb E Z&\le m_1m_2m_3+\varepsilon.
\end{aligned} \tag{2}
```

Here $`X_q`$ counts winners at radius $`1/(qN)`$, $`F_k(x)=(x)_2\min((x-2)_+,k)`$, $`w=2|W|/N`$ and $`m=\mathbb E X_1`$. The second inequality uses $`|W|\le N`$, $`k\ge8`$ and election inside W. The sum Z uses the given pair-capped scores at distinct centers on two winning positions and one raw observed position of single means $`m_1,m_2,m_3`$.

To prove the proposition we use [successive limits and decompositions](arrays.md). We need the [Poisson law at a varying scale](poisson.md) and [estimates for an axis and the shifted rows of a plane](planes.md). The [product argument](products.md) proves all three inequalities. There is no need for uniformity in the power savings of the exterior estimates.

## 3. Deduction of the theorem

If it fails choose for each sufficiently large integer n a $`0<\kappa_n<.01`$ at which it fails for $`c=1/n`$ however small $`\xi`$ and large $`N_0`$ are taken. Use §2 at $`\kappa_n/2`$ for all integer $`C\le n`$ and tolerances $`1/i`$, $`i\le n`$. Choose a counterexample with $`N\ge n`$, $`0<\xi\le1/n`$, satisfying all corresponding lower bounds on N and with $`\xi`$ at most half every corresponding upper exponent. Take N large enough to absorb a factor n in each height margin and require $`(\log\log N)^{-1/2}\le\kappa_n/2`$. Dividing through by the common gcd preserves avoidance and the counterexample by scaling back. We have

```math
\max V\le N^{4/3+o(1)},\qquad p_N(V)\to0,\qquad
  \sup_g|V\cap g[1,N^{1+\kappa_n}]|<N/n.
```

Every fixed finite union of fixed positive integral dilates of sublists satisfies (1) at $`\kappa_n/2`$ eventually for every fixed J, since $`dv\in g[1,L]`$ implies $`v\in(g/(g,d))[1,L]`$. These lists satisfy the marked pair formula with fixed numerator restrictions and have reduced pair heights divided by N tending to infinity in measure by [the linear-scale bound](poisson.md#1-scales-and-linear-pairs). They have negligible intersection with every grid of length $`O(N)`$, uniformly over its step.

For every sparse sublist as in [the proof with grid exclusion](../uniform-grid/README.md#3-deduction-of-the-theorem), the fixed energy tests now hold eventually, also for such finite unions by the Fourier triangle inequality. Every fixed presentation window and its selections can be used exactly as there. In particular the J-fold nonrelation and length tests hold for every fixed J eventually, the slab bound gives the required coefficient estimates after absorbing fixed factors, and each selected structural list satisfies (1). Thus (2) gives all three limiting bounds, by fixing the tolerance before taking $`n\to\infty`$. Its J depends only on C and the tolerance.

We have therefore supplied [all inputs in the single-grid argument](../single-grid/README.md#2-conditional-moments-without-a-positive-grid). To be explicit, the centered bounds give uniform integrability of the sparse factorial pairs and the required conditional prime inputs at narrower radii, using the marked pair formula and the mixed estimate on a bounding window. The selection and its complement give the mixed identities by comparison with the full window. These same facts hold for every fixed dilation used in the coefficient and line arguments. For [the covering contradiction](../single-grid/README.md#3-the-covering-contradiction), the minimal prefix inherits the linear-scale pair bound and the same input estimates. The conditional moment, displacement and return-pair arguments there now apply unchanged, completing the contradiction.

## 4. Finite checks

Run the [checker](check.py) using Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The exact checks cover 1,104,096 denominator changes, 767,000 prime sampling tests, 22,628 lifts of a full layer and 58,025 simultaneous deletions. These are finite checks of the stated identities and inequalities. The proof also uses the [earlier certificates](../near-linear-grid/README.md#4-finite-checks).
