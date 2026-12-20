# [FALSE_ROUGH_VOLUME](../claims.jsonl)

AI-assisted proof for independent review.

1. **Step 1 [uses EX_ROUGH_VOLUME].** For $`N=15`$, put

```math
A=\{0,2,3,\ldots,12,18\},\quad U_W=\{1+Wa:a\in A\},
  \quad B_W=\{x:\max_{u\in U_W}\|ux\|\le1/2-1/N\}.
```

   At $`W=210`$ these thirteen odd speeds are pairwise coprime and coprime to $`420=\operatorname{lcm}(1,\ldots,7)`$. Translation by $`1/2`$ identifies $`|B_W|`$ with the ordinary clearance measure at $`1/15`$ up to endpoints. [The oracle](../oracle.py) function `verify_rough_volume` checks all gcds and obtains by `exact_p_N`

```math
|B_{210}|=\frac{3125517344958857515908216230814900709}
{24645029449184155691460555756523787135}<\frac{2}{15}.
```

2. **Step 2 [uses 1].** For a uniform $`x`$ condition on $`\theta=Wx\bmod 1`$. Then $`1/2-x`$ is uniform on a translated $`W`$-grid. It must avoid the open arcs of radius $`1/15`$ around the points $`a\theta`$. Their complement has at most thirteen interval components. Its conditional probability therefore differs by at most $`13/W`$ from its length, the sum of $`(g-2/15)_+`$ over cyclic gaps $`g`$ of the points.
3. **Step 3 [uses 2].** Cut $`[0,1]`$ wherever $`d\theta=j`$ or $`j\pm 2/15`$, for positive $`d\in A-A`$ and $`j\in\mathbb Z`$. The point $`0`$ belongs to $`A`$, so the order, winding numbers and signs in Step 2 are fixed on each open cell. Midpoint integration of the affine lengths on 374 cells gives

```math
\left||B_W|-\frac{6844417}{54054000}\right|\le\frac{13}{W}.
```

   The oracle sums the 632 positive gap terms exactly.
4. **Step 4 [uses 3].** Every positive multiple of $`510510=\prod_{p\le17}p`$ gives $`|B_W|<2/15`$. Any prime shared by two speeds would divide their slope difference and avoid $`W`$, impossible since that difference is at most 18. Thus increasing speed height at fixed $`N`$ preserves this obstruction. A proof using the extra even speed needs information beyond this volume comparison. The example leaves open a bound holding for all sufficiently large $`N`$.
