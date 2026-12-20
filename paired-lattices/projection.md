# Projecting the finer rows to the original bins

[Ranges](ranges.md) · [Pairing](improvement.md) · [Reverse traversal](reverse.md)

## 1. A square estimate for preimages

Use the original chosen bins $`\mathcal B`$ of [Finer Rows](../finer-rows/ranges.md), with $`|\mathcal B|\lesssim R`$. Partition the circle into cells of length comparable to $`1/X`$ with centers $`f`$. For a sufficiently large subpower $`C`$, let

```math
M_f=\#\{p:\ \|p f-y\|\le C/Y
\text{ for some } y\in\mathcal B\}.
```

Here and below $`y`$ denotes the bin center, and we use all primes of the common multiplier range $`p\asymp_*P`$. We have

```math
\sum_f M_f^2\lesssim R P^2. \tag{1}
```

Indeed the diagonal has this bound by counting the $`p`$ preimage intervals per $`p,y`$ and using $`X=PY`$. For two distinct primes $`p,p'`$ the two tests at $`f`$ require $`\|p' y-p y'\|\lesssim P/Y`$. At given $`p,p',y,y'`$ there are subpower choices of $`f`$. For two such choices the integers approximating the two multiples of their difference are exactly proportional since $`P/Y`$ saves a power. Coprimality and spacing give the assertion. Thus the off-diagonal count is bounded by the projected square sum for $`\mathcal B`$ at scale $`Y`$ and multipliers $`\asymp_*P`$, allowing subpower slack. This is $`\lesssim RP^2`$ by [the centered projection estimate (2)](../dense-completion/completion.md#1-a-centered-estimate) and Cauchy over the multipliers, since $`RP/Y=P^{\beta-2t+o(1)}\lesssim1`$.

## 2. Selection across systems

Before selecting a system as in [Ranges §3](ranges.md#3-selecting-a-system-and-taking-the-limit), use all legs of [Finer Rows, Graphs §3](../finer-rows/graphs.md#3-one-system-of-two-primes), with distinct labels $`p,q`$. The system labels are $`r_1,r_2`$. The leg has the data

```math
q u-v=I+O(P^{o(1)}/X),\qquad
p u_*-v=J_p+O(P^{o(1)}/X).
```

Take $`z\equiv (I-J_p)/q\bmod p`$ in $`[-(p-1),0]`$ and put

```math
w=(u-z)/p,\qquad pI'=I-J_p-qz,\qquad
q w-u_*=I'+O(P^{o(1)}/T). \tag{2}
```

Give the leg weight $`M_f`$ using the cell of $`r_1r_2 w\bmod1`$. We claim that over all systems the total weight is

```math
\lesssim R P^{3+2c}. \tag{3}
```

The exponent $`c`$ is from [Graphs (8)](../finer-rows/graphs.md#1-two-sets-of-neighbors).


In fact by definition of the two lifts, $`r_1r_2 u`$ and $`r_1r_2 u_*`$ reduce modulo one to the selected bin $`y`$ and unrestricted bin $`y_*`$ respectively. Both use the original partition. Therefore

```math
\|p f-y\|\lesssim 1/Y,\qquad
\|q f-y_*\|\lesssim 1/Y,
```

using $`P^2/T=1/Y`$. For given $`f`$ there are at most $`M_f`$ choices of $`p`$, and $`\lesssim P`$ choices of $`q`$. They specify $`y,y_*`$ up to subpowers. Also the coarse bin of the leg is specified up to subpowers since its center is within $`\lesssim P/Y`$ of $`p y_*\bmod1`$.

At this coarse bin the unrestricted neighbor $`(p,y_*)`$ has at most $`\lesssim P^c`$ adjacent items $`(r,b)`$ in use, by the degree band in (8). The ordered choice of two such items specifies the system and right vertex. The two neighbors $`(q,y),(p,y_*)`$ there give only subpower many legs, since each adjacency has subpower multiplicity by the two distinct labels and spacing. Hence there are $`\lesssim M_f P^{1+2c}`$ legs per cell, proving (3) by (1).

Thus we can take our system with the degree and count properties of [Ranges §3](ranges.md#3-selecting-a-system-and-taking-the-limit) and total leg weight

```math
\lesssim R P^{1+2c+e}. \tag{4}
```

All counts above use common subpower slack fixed before selecting the system. In $`M_f`$ take $`C`$ also large enough to include the first test at any cell within $`\lesssim P^2/(PT)`$ of $`r_1r_2 w`$ for a point $`w`$ in the same cell of a partition of width comparable to $`1/(PT)`$ as the given finer row. This requires only the upper bound on the multiplier sizes and the original bin widths. These choices are retained in the diagonal passage of Ranges.


## 3. The finer graph

Now use the [limiting exponents and groups in (E1)](improvement.md). We have $`R\asymp_*P^{5/2},c=1/4,e=0`$, so (4) is $`\lesssim P^4`$. The count of retained legs in groups of size $`\asymp_*P^a`$ is $`\asymp_*P^{s+J}=P^{4+o(1)}`$, with $`a>0`$. Each group has a single $`w`$ at its middle vertex and each leg in it has the same weight. We may remove groups of weight above a sufficiently large subpower and keep this count.

Partition the circle into cells of width comparable to $`1/T'`$, where $`T'=PT`$. **Every occupied cell now contains subpower many groups.** Indeed fix one retained group there, with projected cell center $`f`$. Every other group in its finer cell has $`p`$ counted by $`M_f`$, using the slack of §2. At fixed $`p`$ the row $`u=p w+z`$ is determined modulo one to within $`\lesssim1/T`$. The local count at this scale is subpower, and $`z`$ is determined at each such $`u`$ up to subpowers. This proves the assertion.

Use graph $`Q`$ of [Finer Rows, Lifting §§1–2](../finer-rows/lift.md#1-the-finer-rows), with $`u_*`$ from $`U`$. Explicitly each retained leg joins the finer cell of $`w`$ to its $`u_*`$ with label $`q`$ and branch $`I'`$ by (2), with the cell center substituted for $`w`$. At fixed cell and label there are subpower choices since the group leaves $`u,p,z`$ fixed, $`u,q`$ give the first edge up to subpowers, and $`z`$ then gives $`J_p\bmod p`$ for the second edge. At fixed endpoint, label and branch there are subpower choices by (2) and the finer spacing.

There are $`\asymp_*P^4`$ edges. At a finer cell the degree is $`\asymp_*P^a`$. At an endpoint there are at most $`\lesssim P^{l+\theta}=P^{1.70+o(1)}`$ edges by choosing the unrestricted edge there and then the selected edge at $`v`$. A prescribed $`q`$ lowers this to $`\lesssim P^{l+\sigma}=P^{.70+o(1)}`$ by the selected right label bound. Since there are at most $`\lesssim P^{2.30}`$ endpoints, pruning low degrees preserves both vertex exponents and leaves every endpoint of degree $`\asymp_*P^{1.70}`$ and every cell in use of degree $`\asymp_*P^a`$. Indeed the original count saturates both degree bounds times the respective vertex bounds, so deleting below sufficiently small subpower fractions in succession loses little.
