# From translated progressions to linear ones

[Main results and proof index](README.md)

Write $`p_N(V)`$ for the probability that uniform $`t`$ on the circle has $`\|vt\|>1/N`$ for all $`v\in V`$. A list of at most $`N`$ distinct positive integers is almost covering along a sequence if $`p_N(V)\to0`$. For a positive step $`g`$ put

```math
D_g(C)=\{v\in\mathbb N:v\le CNg,\
g/\gcd(g,v)\le C\}.
```

## 1. Arithmetic progressions

**Theorem.** For each fixed $`k\ge1`$ and $`C>0`$ there are $`\delta>0`$, $`\eta>0`$ and $`C'<\infty`$ with the following property for all sufficiently large $`N`$. Let $`V`$ consist of at most $`N`$ distinct positive speeds with $`p_N(V)<\eta`$. Suppose at least $`(1/2-\delta)N`$ members lie in the union of $`k`$ arithmetic progressions

```math
\{h_i+g_i j:1\le j\le CN,\ j\in\mathbb Z\},
  \qquad 1\le i\le k,
```

with arbitrary integral translates $`h_i`$ and positive integral steps $`g_i`$. Then

```math
\max_i |V\cap D_{g_i}(C')|\ge \eta N. \tag{1}
```

Thus a positive fraction occurs on the first $`O_{k,C}(N)`$ multiples of a divisor of one of the given steps, with bounded quotient. Indeed divide the step $`g_i`$ by $`\gcd(g_i,\lfloor C'\rfloor!)`$. All speed selections inside the progressions are allowed. The positive fraction in (1) concerns the entire list $`V`$.

We first give a more general form of the argument. It uses the two-time estimate from [the shifted first moment](consequences.md#1-a-relative-sparsity-condition). The unshifted estimate alone puts the threshold at $`1/2`$. The use of two times gives the strict gain.

## 2. A finite family of presentations

Fix finitely many presentations as in [the setup](README.md#1-setup), in arbitrary horizontal dimensions and without an auxiliary weight. Use $`\mathcal R_i(B_0)`$ as in [the relative sparsity condition](consequences.md#1-a-relative-sparsity-condition), where $`B_0`$ is a fixed positive integer. Write $`\mathcal R_i^0(B_0)`$ for the same set with layer $`k=0`$ only, and put $`\mathcal R(B_0)=\bigcup_i\mathcal R_i(B_0)`$.

**Proposition.** Suppose $`V`$ almost covers and for all $`i`$ and every fixed $`B_0`$ one has $`|V\cap\mathcal R_i^0(B_0)|=o(N)`$. Then for every fixed $`B_1`$,

```math
\limsup_N \frac{|V\cap\mathcal R(B_1)|}{N}<\frac12. \tag{2}
```

**Proof.** Otherwise extract so the ratio in (2) converges to at least $`1/2`$ and so the fractions at every positive integer $`B_0`$ have limits. Write $`\rho`$ for the increasing limit of these limiting fractions. Choose $`B_N\to\infty`$ slowly with

```math
|V\cap\mathcal R(B_N)|/N\longrightarrow\rho.
```

Let $`W=V\setminus\mathcal R(B_N)`$, electing winners in the **full** list $`V`$. This list $`W`$ satisfies [the relative sparsity condition](consequences.md#1-a-relative-sparsity-condition). Let $`A`$ denote the count of its winning hits at radius $`1/N`$, and $`M=\mathbb E A`$. Thus

```math
M\le 2|W|/N\le 2(1-\rho)+o(1)\le1+o(1). \tag{3}
```

Pass to a further subsequence to take the limit of $`M`$.

We show $`\lim M\ge1`$ by testing linear lattices with short vectors. Here is the limiting argument, including the tails. Assign each speed of $`V\cap\mathcal R(B_N)`$ at the first integer cutoff admitting it and break ties deterministically among presentations. Use one representation for each speed. At any fixed finite collection of cutoffs, the layer-zero labels have density zero by assumption. Only finitely many rational layers with fixed bounded denominators remain. Split into parts by cutoff, presentation, denominator and layer, extracting all limiting densities and horizontal profiles. These densities sum to $`\rho`$ by the choice of $`B_N`$. Consider a joint limit of all the ordinary observations, the raw counts on the fixed parts and $`A`$. The latter has bounded second moment and each part has uniformly integrable counts by [the full-window estimate](../progressions/incidence.md#1-conditional-counts).

A hit from the winner count or from some fixed part occurs almost surely in this joint limit. Indeed a covered point has a winning hit, and the probability of a hit beyond a fixed cutoff but inside $`\mathcal R(B_N)`$ is bounded by twice the intervening fraction. That limiting bound tends to zero with the cutoff. At each fixed cutoff the counts are integer valued, so the probabilities pass to the limit.

Condition just on all the ordinary linear observations with their levels. The limiting winner count has constant conditional mean $`\lim M`$ by [the relative first moment](consequences.md#1-a-relative-sparsity-condition). For every fixed part its raw conditional mean is **twice its limiting density**, by [integration over an unused offset](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one). Indeed the ordinary profile formula holds on this nonzero rational layer, and integrating over an offset with nonzero layer coefficient gives uniform translation on the joint real and finite torus. That calculation works in every dimension. Thus the conditional probability of any hit among assigned parts beyond a fixed cutoff is bounded by twice the limiting tail density, which can be made arbitrarily small independently of the linear observations.

For a fixed finite prefix the conditional probability of any hit in it can also be made arbitrarily small on a positive-probability set of linear observations. To see this, for each part multiply its columns by its fixed denominator $`s`$. A hit requires an integral point in a fixed bounded window on layer $`sk\ne0`$. This necessary condition passes to the limit by unmarked point convergence, using closed boxes with Haar-null boundaries. Require a nonzero vector of norm less than $`\epsilon`$ in each linear lattice, an event of positive probability by the product Haar law. One point would then give at least $`\lfloor1/\epsilon\rfloor`$ points in a fixed enlarged window on the same layer, by adding multiples of that vector. Given the linear data the expected enlarged count is its volume in the horizontal and vertical variables, by uniform translation of the offset. This gives conditional probability $`O(\epsilon)`$ for the part. Sum over the fixed prefix. First choose the tail and then $`\epsilon`$. Since the winner mean is constant and some hit is necessary almost surely, this proves $`\lim M\ge1`$.

By (3) we have $`\rho=1/2`$, $`M\to1`$ and

```math
|(V\setminus W)\setminus\mathcal R(B_1)|=o(N).
```

This is the point where the initial half-density assumption is used. The finite cutoff $`B_1`$ suffices from now on.

## 3. The second time

Let $`F`$ be the event that none of the following ordinary lattice windows contains a point. For every presentation and every denominator $`1\le s\le B_1`$ use the integral layers $`sk\ne0`$ of all allowed indices of $`\mathcal R_i(B_1)`$ and the closed boxes

```math
|b|\le sB_1,\qquad |z|\le s.
```

We may include every such nonzero integral layer of norm at most $`sB_1`$, regardless of which labels are actually present. These tests use only finitely many ordinary observations at level one. By the short-vector argument just given,

```math
\liminf_N\Pr(F)>0.
```

Here $`F`$ excludes the full integral windows themselves, so no assumption about regularity of the selected labels is needed.

Except with probability $`o(1)`$, a point of $`F`$ must have a hit from a winner in $`W`$. Indeed all labels of $`V\setminus W`$ apart from $`o(N)`$ are in the indicated windows when they hit. This follows by clearing their denominators, omitting the negligible zero-layer labels and the negligible remaining tail. Write

```math
F_u=F\cap(F-u),\qquad S(u)=\sum_{v\in W}\omega_v\min(vu,2/N),
```

where $`\omega_v`$ is the winning fraction of $`v`$ in $`V`$. Let $`Z_u`$ count intervals of winners from $`W`$ covering both $`t`$ and $`t+u`$ with the same real center lift. For $`u\ge0`$ this is the interval test $`[-1,1-Nvu]`$ at $`v`$, interpreted as empty when necessary. Its mean is $`M-S(u)`$. By [the relative first moment at both times](consequences.md#1-a-relative-sparsity-condition),

```math
\mathbb E 1_{F_u}Z_u=(M-S(u))\Pr(F_u)+o(1) \tag{4}
```

uniformly in $`u`$. Indeed a failed estimate would give a sequence of shifts and then a joint limit contradicting that formula. The shifted windows have null boundary by the single-time marginal laws, and the counts have uniformly bounded second moments.

Apply [the two-time comparison](../grid-remainder/comparison.md#2-two-times). Its proof after equation (1) uses only (4), coverage by winners on $`F`$ up to $`o(1)`$, a positive lower bound for $`\Pr(F)`$ and the retained-center change estimate. In particular it does not require $`F`$ to be the precise complement of the hits from the other labels. These inputs imply a strict lower bound above one for $`\liminf M`$, contrary to $`M\to1`$. This proves (2).

## 4. Applying the proposition

If the theorem fails, take $`\delta=\eta=1/j`$ and $`C'=j`$, and choose a failing sequence with $`j\to\infty`$, $`N\to\infty`$. The union of the given progressions then contains at least $`(1/2-o(1))N`$ labels and

```math
|V\cap D_{g_i}(D)|=o_D(N)
```

at every given step and every fixed $`D`$.

Extract so that each step ratio is fixed or escapes in reduced height. Group by fixed ratios and use the gcd $`g`$ in each group. Each step in the group is a fixed positive integer multiple of $`g`$. Use $`B=N^{-1}\mathbb Z`$, $`a(b)=Ng b`$ for this group. The resulting bases are pairwise noncomparable.

Process the translates of a group in order, starting with an empty offset row $`h`$. If a translate $`H`$ satisfies

```math
sH=a(b)+h k,\qquad b\in B,\qquad
|b|+|k|+s=O(1),\qquad s\in\mathbb N
```

along a subsequence, pass to it, stabilize $`s,k`$ and use the relation. Otherwise append $`H`$ to $`h`$. The enlarged system still has no bounded nonzero relation by construction. After finitely many steps every given progression speed lies in some $`\mathcal R_i(B_1)`$ for a common fixed $`B_1`$, since each increment is a bounded multiple of $`g`$ and every progression has length at most $`CN`$. The original sparsity at the given steps implies the zero-layer hypothesis of §2 at each new base. Indeed a positive zero-layer value is $`g j/s`$ with $`1\le s\le B_0`$ and $`0<j/s\le B_0 N`$, hence belongs to $`D_{g_i}(D)`$ for some fixed $`D`$ at any given step in that group. This contradicts (2) and proves (1).
