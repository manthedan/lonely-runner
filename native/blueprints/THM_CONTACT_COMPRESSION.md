# THM_CONTACT_COMPRESSION

[THM_CONTACT_COMPRESSION](../claims.jsonl) · AI-assisted proof for independent review.

[Yi, Gill, Kim and Bu, Theorem 12.1 and Corollary 12.3](https://arxiv.org/pdf/2610.40694v3#page=49) already establish the codimension-two result and the ordinary four-speed accumulation statement. This independent verification uses the same arithmetic contact construction.

1. **Step 1 [uses OBJ_DUAL_SLICES].** In the distance convention of [Giri–Kravitz, Problem 1.6](https://arxiv.org/pdf/2304.01462#page=4), we claim

```math
S_k(k+2)=S_1(3)\qquad(k\ge1).
```

We use $`S`$ in their convention throughout this blueprint. The reverse inclusion appends free coordinates. By [Dual Slices Step 1](THM_DUAL_SLICES.md) the forward direction asks about integral planar columns generating $`\mathbb Z^2`$, still spanning $`\mathbb R^2`$ after any one deletion. With $`Z`$ the sum of centered column segments, $`d=2D`$ is its first dilation meeting the parity class of the sum of the columns. Properness gives $`d<1`$, and $`d=0`$ occurs for speeds $`1,3,5`$. Assume $`d>0`$.

2. **Step 2 [uses 1].** At a parity point on $`\partial(dZ)`$ choose any incident edge. With a unimodular change let the edge be horizontal and uppermost. Change column signs so the nonhorizontal columns have positive last coordinates. Split the horizontal ones into $`H\ge1`$ copies of $`a=(1,0)`$. These operations preserve the zonotope and its parity rule up to the indicated basis change. The contact therefore has form $`d(\sum_{y_i>0}a_i+\sigma a)`$ with $`|\sigma|\le H`$. Choose

```math
j\in\{1-H,3-H,\ldots,H-1\},\qquad|\sigma-j|\le1.
```

Give the last $`H-1`$ copies signs summing to $`j`$. The columns $`b_i`$ other than the retained copy of $`a`$ span the plane. For $`H=1`$ this follows by deletion, and for $`H>1`$ a horizontal and a nonhorizontal column remain. Write

```math
\sum b_i=g v,\quad v=(X,Q)\text{ primitive},\quad K=gQ>0.
```

Now the contact has the form

```math
Y=(z,P)=d(\tau a+gv),\quad |\tau|\le1,\qquad
P=dK\in\mathbb Z,\qquad Y\equiv a+gv\bmod 2.
```

3. **Step 3 [uses 2].** Every point $`s a+t gv`$ with $`|s|\le d`$ and $`|t|<d`$ is strictly inside $`dZ`$. Indeed use coefficient $`t`$ on every $`b_i`$ and perturb two independent ones. Therefore $`dg\le1`$. Otherwise subtract $`2v`$ from the contact point to obtain such a point of the same parity, since $`|d-2/g|<d`$. In particular $`1\le P\le Q`$ and $`K>P`$.

4. **Step 4 [uses 3].** Choose $`1\le h<K`$ coprime to $`K`$ with $`Xh\equiv-1\bmod Q`$. This is possible by lifting a unit modulo $`Q`$ to a unit modulo $`K`$, including $`Q=1`$. Take

```math
u=((1+Xh)/Q,h),\qquad w=gv-u.
```

Then $`\det(u,v)=1`$, $`\det(w,v)=-1`$, and the three columns $`a,u,w`$ generate $`\mathbb Z^2`$ by the last coordinates. Their kernel is the circle with signed speeds $`(g,-(K-h),h)`$ by the three minors. Their zonotope $`Z'`$ still contains $`Y`$ in $`dZ'`$ by the same representation, and the parity class stays unchanged.

5. **Step 5 [uses 3–4].** If $`Y'=(z',P')`$ of this parity lies strictly inside $`dZ'`$, then

```math
|P'|<dK=P,\qquad
g|\det(Y',v)|<dg(Q+2)\le P+2.
```

But $`g\det(Y',v)\equiv gQ\equiv P\bmod 2`$, so the second left side is at most $`P`$. Thus

```math
Y'=\frac{\det(Y',v)}{Q}a+\frac{P'}{K}gv,\qquad
  \left|\frac{\det(Y',v)}{Q}\right|\le P/K=d,\quad |P'/K|<d.
```

This contradicts Step 3 and first contact. Hence the three speeds $`g,K-h,h`$ have exactly the original distance. Signs do not matter. Repeats are allowed for the spectrum, or one can pad by distinct speeds congruent at a rational maximizing time as in [Codimension Spectrum Step 1](THM_CODIMENSION_SPECTRUM.md). See [verify_contact_compression](../oracle.py).

6. **Step 6 [uses 1–5].** In particular [Giri–Kravitz Conjecture 1.5](https://arxiv.org/pdf/2304.01462#page=4) holds for $`n=4`$. More generally

```math
\operatorname{acc} S_k(k+3)=S_1(3)\qquad(k\ge1).
```

For the forward inclusion take subtori at distinct distances converging to a limit. Pass to a subsequence on which membership in the annihilator stabilizes for each integral vector. The eventual annihilator is saturated, so it defines a connected torus. It is proper since no individual coordinate vanishes, and contains every sufficiently late torus by finite generation. Haar measures converge to its Haar measure by characters, so the distance converges to its distance. Its codimension is at most two since containment at equal dimension would be equality. Apply Step 1. For codimension one or zero first repeat coordinates to reach codimension two, preserving the distance.

For the reverse, a three-speed circle has finitely many rational maximizing times by piecewise linearity. Append one arbitrarily large speed divisible by all their denominators. The new clearance is strictly smaller, since the added speed vanishes at every maximizer. It converges to the old clearance by moving at most half a period. Append $`k-1`$ free coordinates to conclude.
