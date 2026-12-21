# Duplicate slopes at smaller divisors

[Main results and proof index](README.md)

Write $`[A]=\log_N|A|`$ to leading order for a nonzero quantity, and assume polynomial heights throughout. In the [arithmetic system](reduction.md#4-the-weighted-family) take the target fast role to be position two and the other fast role to be position one, relabeling if necessary. The moduli have exponents $`[Q_i]=u_i\le\alpha`$ and are pairwise coprime. We have the gcd condition

```math
(Q_i n_i,Q_j n_j)=N^{o(1)}\qquad(i\ne j)
```

at each solution, with $`n_i`$ the labels and $`Q_i n_i`$ the corresponding normalized speeds. Count solutions, called edges, including their coefficients. Set $`\delta_i=\alpha-u_i`$, $`\rho=\delta_1+\delta_3`$, $`Q=Q_1Q_3`$ and $`H=N^\alpha`$. Retain only second labels $`y=n_2`$ occurring in at least $`N^{1+\alpha-o(1)}`$ edges, which costs a negligible fraction of $`N^{2+\alpha-o(1)}`$ with a slow enough cutoff. Assume $`[y]=\beta`$ for all such labels, and that the labels in the first slot are bounded by $`N^{B_1+o(1)}`$. Here $`B_1=1.754`$.

For a fixed set $`D`$ of nonzero integers, $`|D|\le N^{\sigma+o(1)}`$, consider the pairs of labels from the retained second list with multipliers satisfying

```math
y h-y'h'=Qd,\qquad d\in D,\qquad
0<|h|,|h'|\le H N^{o(1)},\qquad (yhy'h',Q)=N^{o(1)}. \tag{1}
```

All pairs are counted with the labels and multipliers included. No assumption of primality on $`h,h'`$ is needed for the independent part below.

**Lemma.** Put $`\sigma_0=.28`$ and $`\kappa=\max(0,\sigma-\sigma_0)`$. The number of distinct slopes $`h/h'`$ in (1), summed over ordered label pairs, is at most $`N^{2+\kappa+o(1)}`$. For $`\sigma\le\sigma_0`$ the number of solutions on label pairs admitting two or more slopes saves a fixed power off $`N^2`$, counting all choices of $`h,h'`$.

Use $`\lambda=\rho+\delta_2+.001`$. The required inequalities are

```math
\begin{aligned}
  \rho&<\lambda-\delta_2,\\
  2\rho&<1+u_2+\lambda-B_1,\\
  \lambda+\rho&<\min(.5+\delta_2,1+u_2+2\delta_2-B_1),\\
  2\sigma_0+\max(\rho,2\alpha-\beta+\delta_2)&\le.56+.350+.052<1.
\end{aligned} \tag{2}
```

Indeed $`u_i\ge.948`$, $`\alpha\le1`$ and $`\beta\ge1.650`$, so $`\rho\le 2(\alpha-.948)\le.104`$ and $`\delta_2\le.052`$. In the second and third lines the margins against the bounds containing $`B_1`$ are respectively $`\alpha-.753-\rho\ge.143`$ and $`\alpha-.755-2\rho\ge.037`$.

## 1. A divisor cap from the label degrees

Given a positive integer $`r`$ of exponent $`w`$, bound the number of retained $`y`$ divisible by $`r`$. Write $`x=n_1`$, $`z=n_3`$ and assume the height bound $`B_1`$ is on $`x`$. For every contributing pair $`x,z`$ the congruence on their signed coefficients

```math
aQ_1x+cQ_3z\equiv0\bmod Q_2r
```

has lattice index $`N^{u_2+w+o(1)}`$ by the gcd condition.
Each choice of the two coefficients $`a,c`$ determines the nonzero product $`b y`$ in slot two, leaving subpower possibilities by factoring. If the solutions in the coefficient square span the plane, their number per pair is at most $`N^{2\alpha-u_2-w+o(1)}`$ by the elementary lattice area bound. Otherwise let $`N^{v+o(1)}`$ be the dyadic size of the maximum norm of a generator $`(s,t)`$ of the one-dimensional lattice in their span. Both entries must be nonzero. This gives at most $`N^{\alpha-v+o(1)}`$ choices per pair.

For fixed $`z,s,t`$, the possible $`x`$ are in one class modulo $`Q_2r/(Q_2r,sQ_1)`$, and $`(Q_1,Q_2r)`$ is subpower on contributing pairs. By the divisor bound, the sum of $`(Q_2r,s)`$ over the nonzero $`s`$ in range is at most $`N^{v+o(1)}`$. Hence the number of contributing $`x,z`$ for this dyadic size is at most

```math
N^{1+2v+o(1)}(1+N^{B_1-u_2-w}),
```

as well as $`N^{2+o(1)}`$. Using the geometric mean of these bounds in the line case and adding the plane case, then dividing by the degree lower bound, yields

```math
\#\{y:r\mid y\}\le N^{1+o(1)}
  \left(N^{\delta_2-w}
  +N^{-1/2}+N^{-(1+u_2+w-B_1)/2}\right). \tag{3}
```

For each fixed $`y`$, list its divisors above $`N^\lambda`$ and apply (3) to $`y'`$. Thus for some $`\epsilon>0`$ at most $`N^{2-\rho-\epsilon}`$ label pairs have $`(y,y')>N^\lambda`$ under (2).

## 2. Slope spacing

Fix $`y,y'`$. Any two nonproportional coefficient pairs $`(h_i,h_i')`$ satisfying (1) have nonzero determinant divisible by $`Q/(Q,y)`$. It follows that $`(h_1,h'_1)`$, now denoting the gcd of the first coefficient pair, has size at most $`N^{\rho+o(1)}`$ because its gcd with $`Q`$ is subpower. Likewise $`(h'_1,h'_2)`$ is at most $`N^{\rho+o(1)}`$.

Whenever there are two distinct slopes, bound all solutions there by grouping according to the gcd of the two coefficients in each solution. At gcd size $`N^{\theta+o(1)}`$ there are at most $`N^{\max(0,\rho-2\theta)+o(1)}`$ primitive directions. Indeed, removing these gcds still leaves any nonzero determinant divisible by an integer of size $`N^{2\alpha-\rho+o(1)}`$. On either of the two charts of slopes of absolute value at most one, distinct directions are therefore separated by at least $`N^{2\theta-\rho-o(1)}`$. The number of scales per direction is at most $`N^{\theta+o(1)}`$. Since $`0\le\theta\le\rho`$, the total is at most $`N^{\rho+o(1)}`$. By §1, pairs with $`(y,y')>N^\lambda`$ admitting two slopes contribute at most $`N^{2-\epsilon+o(1)}`$ solutions.

## 3. Two independent solutions at small common divisor

Restrict to $`(y,y')\le N^\lambda`$. Count ordered pairs of solutions with distinct slopes, at least as numerous as the individual solutions on the pairs concerned. Fix $`y,d_1,d_2`$ and

```math
G=(y,h'_1,h'_2)\le N^{\rho+o(1)},
```

the last at subpower cost by listing divisors of $`y`$.
The nonzero vector $`(v_1,v_2)=(h'_1,h'_2)/G`$ has norm at most $`HN^{o(1)}/G`$ and lies in the lattice

```math
y\mid QG(d_1v_2-d_2v_1).
```

Put

```math
E=(y,Qd_1,Qd_2)=(y,y'h'_1,y'h'_2)\le (y,y')G.
```

The index of the lattice is at least $`y/(GE)`$. If the vectors span the plane there are therefore at most $`N^{2\alpha-\beta+o(1)}E/G`$ choices. If they span a line their number is at most $`N^{\rho+o(1)}/G`$ since the gcd of their two coordinates is at most this large by §2.

Each choice fixes $`y'`$ modulo $`y/G`$ by the two congruences

```math
h'_i y'\equiv-Qd_i\bmod y.
```

Since $`[y']=[y]`$, there are at most $`G N^{o(1)}`$ lifts, with $`h_i`$ then determined. For fixed $`d_1,d_2`$ there are only subpower choices of $`E`$ since $`E\mid Qd_1`$. Also $`[E]\le\lambda+\rho`$, so the two bounds on $`\lambda+\rho`$ ensure that (3) for $`r=E`$ implies at most $`N^{1+\delta_2+o(1)}/E`$ choices for $`y`$. Use this in the plane case, and the trivial label count in the line case. Over all $`y,d_1,d_2,G`$ the count of independent pairs is at most

```math
N^{1+2\sigma+\max(\rho,2\alpha-\beta+\delta_2)+o(1)},
```

which is at most $`N^{2+2\kappa-\epsilon}`$ for some sufficiently small $`\epsilon>0`$ by (2). For $`\kappa=0`$ this proves the assertion about all solutions on pairs with multiple slopes. In general, if $`s(y,y')`$ counts distinct slopes at each small-gcd pair, we have

```math
\sum_{y,y'}(s(y,y')-1)_+^2\le
  \sum_{y,y'}s(y,y')(s(y,y')-1)\le N^{2+2\kappa-\epsilon}.
```

Cauchy and the trivial count of the first slope at each pair prove the lemma.
