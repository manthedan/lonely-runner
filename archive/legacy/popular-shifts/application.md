# Applying the determinant theorem

[Main results and proof index](README.md)

In the [arithmetic system](reduction.md#4-the-weighted-family) use the two fast roles of [the matrix argument](matrices.md) and their [simultaneous shifts](shifts.md). Write $`Q=Q_2 Q_3`$ and $`q=[Q]\ge1.896>\beta_1`$, $`\tau=1-\alpha>0`$. We exclude both alternatives.

Use (1) of [the determinant theorem](determinant.md#1-the-two-cases) in the first fast role.

* A popular shift $`d\ne0`$ at $`k=\alpha`$ supplies $`N^{1+k-o(1)}`$ solutions with $`X=Q|d|`$, $`z=1`$, $`\ell=0`$ and appropriate signs on the coefficients.
* The progression alternative supplies $`N^{2-o(1)}`$ distinct ordered pairs of labels, each with a solution with $`X=Q L`$ and $`0<|z|\le N^{\ell+o(1)}`$, for some $`1/2<k<\alpha`$ and $`\ell=1-k`$.

In either case retain one witness per pair in the progression setting, and all solutions in the fixed setting. At fixed $`v,b,z`$ one has subpower choices of $`y,a`$ by factoring the nonzero right difference, and symmetrically at fixed $`y,a,z`$. Thus $`(ab,X)`$ can be restricted to be subpower by listing divisors of $`X`$. Fix $`g_y=(y,X),g_v=(v,X)`$ by pigeonholing among subpower many choices. Put $`g=(g_y,g_v)`$. By (1) we have $`g_y\mid v b`$ and $`g_v\mid y a`$, so $`g_y/g,g_v/g`$ are subpower.

The retained first-role labels divisible by $`g`$ number at least $`N^{1-o(1)}`$, since fixing $`y`$ costs at most $`N^{k+\ell+o(1)}`$ choices for $`a,z`$ and a subpower number for $`v,b`$. The [degree divisor cap](duplicate.md#1-a-divisor-cap-from-the-label-degrees) for the original solution family gives $`[g]\le\delta_1`$, since $`1+u_1-1.754>0`$. Divide $`X,y,v`$ by $`g`$. The two remaining gcds with the fixed shift factor are subpower. The common label exponent is now in

```math
[\beta_1-\delta_1,\beta_1]\subset[1.650+2\tau,1.754],
```

and the new $`X`$ still has strictly higher exponent. Thus the filtration theorem gives a contradiction in either case. This proves the required three-list estimate and hence the improvement to the grid theorem.
