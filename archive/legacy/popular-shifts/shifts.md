# Two alternatives for the shifts

[Main results and proof index](README.md)

Use the [arithmetic input and retained family](matrices.md#1-the-arithmetic-input), including the split of prime factors between the two fast roles. All the assertions below allow passage to a subsequence with uniform subpower errors. At a fast role $`i`$ use its retained label set $`\mathcal Y`$, abbreviating $`Q=Q^{(i)}`$, $`q=q_i`$, $`\rho=\rho_i`$, $`\beta=\beta_i`$. Thus $`q\ge1.896>\beta`$.

For $`0<k\le\alpha`$ put $`K=N^k`$, $`T'=N/K`$. Call a nonzero integer $`v`$ popular at $`k`$ if there are at least $`NK N^{-o(1)}`$ solutions

```math
y a-y'a'=Qv,\qquad y,y'\in\mathcal Y,
  \quad 0<|a|,|a'|\le K N^{o(1)},\qquad (aa',Q)=N^{o(1)}. \tag{1}
```

Every use of this convention fixes subpower cutoffs, which may differ between assertions.

**Proposition.** At the first fast role at least one of the following holds.

* Some nonzero shift is popular at $`k=\alpha`$.
* For some $`1/2<k<\alpha`$ there are $`T'N^{-o(1)}`$ distinct popular shifts of the form $`v=L z`$ with $`L`$ a single positive integer and $`0<|z|\le T'N^{o(1)}`$. These shifts supply $`N^{2-o(1)}`$ distinct ordered pairs of labels $`(y,y')`$ in (1).

## 1. Normalized shift sets

At either fast role there are at most $`T' N^{o(1)}`$ popular shifts at $`k`$. Given a list of this size to leading exponent, the contributing pairs of labels have cardinality $`N^{2+o(1)}`$, and the list has a sublist of the same size to leading exponent with additive doubling $`N^{o(1)}`$.

For the first assertion suppose otherwise and choose $`T'N^\epsilon`$ distinct nonzero popular shifts with $`\epsilon>0`$ sufficiently small. At any fixed $`v`$, $`(a,a')`$ divides $`Qv`$ and has subpower many choices. Pairs with $`(a,a')>N^\eta`$ for any fixed $`\eta>0`$ cost at most $`NK N^{-\eta+o(1)}`$, by specifying $`y,a`$ and factoring $`y a-Qv`$. Keep $`(a,a')=N^{o(1)}`$ by a slow cutoff. Thus at fixed $`y,y'`$ a slope $`a/a'`$ specifies the coefficient pair to subpower choices, then also the shift.

If $`2k\le q`$ there are at most subpower many slopes per ordered pair by spacing. Otherwise $`1-k<\tau+\rho/2\le.104`$, so the [multiple-slope estimate](matrices.md#2-the-separate-upper-bounds) at original height $`H`$ applies for sufficiently small $`\epsilon`$ since $`1-k+\epsilon<.28`$. Either way the total number of distinct slopes summed over label pairs is at most $`N^{2+o(1)}`$, contrary to the count $`T'N^\epsilon NK N^{-o(1)}`$. For a list of size $`T'N^{o(1)}`$ the same argument gives $`N^{2-o(1)}`$ distinct ordered pairs of labels contributing. Indeed when $`2k>q`$ the pairs admitting multiple slopes cost $`O(N^{2-\eta})`$ by that estimate, while for $`2k\le q`$ each pair has subpower many slopes.

For the small-doubling conclusion use the set $`S`$ of products $`ya`$ in (1). At every popular shift $`v`$, at least $`NK N^{-o(1)}`$ distinct $`s\in S`$ have $`s-Qv\in S`$ by the divisor bound. Cauchy on $`s`$ gives at least $`T'^2 N^{-o(1)}`$ pairs of shifts with $`NK N^{-o(1)}`$ such common elements. Discard the diagonal, negligible since $`T'`$ grows by a power. Every resulting difference is itself popular, with possibly enlarged subpower losses, and so has at most $`T'N^{o(1)}`$ possible values. Consequently the additive energy of the list is at least $`T'^3 N^{-o(1)}`$, giving the required sublist by [polynomial BSG](../common-residues/tools.md#3-additive-energy).

## 2. The common gcd scale

Use [the joint lower bound (1)](matrices.md#3-the-three-matrices) on nonzero shifts, keeping a dyadic level of gcd and count at each role attaining its exponent. More precisely, first choose a gcd band at each of the two roles by expansion, then a dyadic level for each of their positive counts. The common set of shifts $`d`$ retains the exponent $`3+\alpha`$ in the sum of products of these counts. By Cauchy and the separate bounds, each square sum on this set attains the same exponent. By [the equality case (2)](matrices.md#2-the-separate-upper-bounds) the gcd exponent $`\theta`$ is the same on both sides, since the support exponent is common.

Thus there are $`N^{\tau+2\theta+o(1)}`$ distinct nonzero integers $`d`$ with the following property at both fast roles. Writing the supporting products as $`y h`$, $`y'h'`$, there are at least $`N^{1+\alpha-\theta-o(1)}`$ choices at this shift with $`g=(h,h')=N^{\theta+o(1)}`$. A single value of $`g`$ keeps the same lower exponent since $`g\mid Qd`$. We have $`(g,Q)=N^{o(1)}`$. Put

```math
g'=g/(g,Q),\qquad k=\alpha-\theta.
```

The integer $`g'`$ divides $`d`$. With $`a=h/g'`$, $`a'=h'/g'`$ we get (1) at $`v=d/g'`$, so $`k\ge q-\beta>0`$ and this shift is popular at $`k`$. If $`\theta=0`$ this proves the first alternative.

## 3. A short progression when the common scale is positive

Suppose $`\theta>0`$, and write $`T=N^\tau`$, $`m=N^\theta`$. Use $`i=1,j=2`$. We claim there is a positive integer $`L`$ such that at least $`T m^2 N^{-o(1)}`$ distinct original shifts admit

```math
d=r s L z,\qquad [r]=[s]=\theta,\qquad
0<|z|\le T N^{o(1)}, \tag{2}
```

where $`(r,s)=1`$, $`d/r`$ is popular at $`i`$, and $`d/s`$ is popular at $`j`$, both at $`k=\alpha-\theta`$.

Indeed take $`r,s`$ to be the respective divisors $`g'`$ from §2, one choice for each original shift. Their gcd is subpower by the color split, so divide $`s`$ by this gcd if needed, preserving popularity after subpower enlargement. Use

```math
w=d/(rs)\ne0.
```

The popular list of $`s w`$ at $`i`$ has size at most $`T m N^{o(1)}`$ and at least this size to leading order by the number of $`d`$ and possible $`r`$. Similarly for $`r w`$ at $`j`$. Each $`w`$ therefore occurs on at most $`m^2 N^{o(1)}`$ shifts. After restricting dyadically to a set of $`w`$ with comparable numbers $`A,B`$ of distinct $`r,s`$ choices, we may retain $`T m^2 N^{-o(1)}`$ shifts. Write $`W`$ for the size of this set. Then

```math
T m^2 N^{-o(1)}\le W A B,\qquad
W A,W B\le T m N^{o(1)}
```

by the divisor bound on the corresponding normalized shifts. Thus $`A,B=m N^{o(1)}`$ and $`W=T N^{o(1)}`$. Discard any $`w`$ supporting fewer than $`m^2 N^{-o(1)}`$ shifts with a slow enough cutoff. This leaves $`T N^{o(1)}`$ choices of $`w`$, each with $`m N^{o(1)}`$ distinct $`s`$ giving a popular value $`s w`$.

The list of these $`s w`$ has size $`T m N^{o(1)}`$ by the divisor bound. By §1 choose a sublist of this size to leading order with additive doubling $`N^{o(1)}`$. Consequently there are still $`T N^{o(1)}`$ values of $`w`$ with $`m N^{o(1)}`$ partners $`s`$ each in this sublist.

Apply the [small multiplier compression argument §§2–3](../common-residues/small.md#2-counting-possible-spans) with its $`\mathcal A`$ these $`w`$, its $`B_w`$ these $`s`$, its $`H=m`$, $`R=T`$ and its $`T=mT`$. The proof there needs only the bound $`mT N^{o(1)}`$ on each fixed iterated sumset of the chosen sublist, which follows from Plünnecke. Equivalently one may change the main asymptotic parameter there to $`\widehat N=Tm^2`$, so the new multiplier exponent $`\theta/(\tau+2\theta)`$ lies strictly between zero and $`1/2`$. We obtain $`T N^{-o(1)}`$ of the $`w`$ in $`L[-T N^{o(1)},T N^{o(1)}]`$ for one positive integer $`L`$. Each such $`w`$ still supplied $`m^2 N^{-o(1)}`$ original shifts, proving (2).

At the first role the distinct values $`v=d/r=s L z`$ in (2) number at least $`T m N^{-o(1)}`$ by the number of eligible $`r`$. This is $`T' N^{-o(1)}`$ since $`1-k=\tau+\theta`$. All have $`|v/L|\le T' N^{o(1)}`$. Each popular shift satisfies $`|v|\le N^{\beta+k-q+o(1)}`$ by (1), so the number of distinct shifts implies $`1-k\le\beta+k-q`$ and $`k>1/2`$. Their contributing ordered label pairs number $`N^{2+o(1)}`$ by §1. This proves the second alternative.
