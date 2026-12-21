# Two full-sized translated lists

## 1. Statement

Use the [one-grid tensor](../one-grid/tensor.md#1-statement), including [its stable variant](../one-grid/tensor.md#5-stable-changes-in-the-gcd-cutoffs), requiring also $`y\asymp_*NH`$. Drop the first condition of (1) there. Assume instead

```math
x\equiv a\bmod b,\qquad y\equiv c\bmod b
```

for fixed residues on the two lists, and for some fixed $`\lambda>0`$

```math
i a+j c\equiv0\bmod b,\qquad
|i|,|j|\le H^\lambda
  \quad\Longrightarrow\quad i=j=0. \tag{1}
```

The two conclusions (2) and (7) of that chapter with their stated error still hold.

We give the changes to the proof. Use its notation $`G_X^d,G_Y`$, writing just $`G_X`$ for the first factor where $`d`$ is fixed. Weights on the multipliers in these sums may be any of the permitted ones, including divisibility conditions. For a real $`t`$ write $`\theta_j=(t+j)/b`$. Express

```math
\begin{aligned}
  G_X(\theta_j)
  &=\sum_m u_m\, e(m a(t+j)/b) F_I(mt),
  &F_I(s)&=N^{-1}\sum_{x=a+b h} f_1(x)e(hs),\\
  G_Y(\theta_j)
  &=\sum_n v_n\, e(n c(t+j)/b) F_J(nt),
  &F_J(s)&=N^{-1}\sum_{y=c+b h} f_2(y)e(hs).
\end{aligned}
```

Here take $`0\le a,c<b`$, $`|u_m|,|v_n|\lesssim1`$ and $`|m|,|n|\asymp_* H`$ on the supports. Both Fourier profiles have frequencies $`\lesssim N`$ in absolute value and squared norm $`\lesssim1/N`$. We work with the signs of the multipliers fixed separately in each factor.

## 2. Simultaneous large terms

Put

```math
\Gamma=\{(m,n): u_m v_n\ne0,\quad m a+n c\equiv0\bmod b\}.
```

Each row and column has subpower cardinality since $`(a,b),(c,b)\lesssim1`$ by the pair gcd hypotheses. We have

```math
\sum_{\Gamma}(m,n)\ll H^{2-\eta} \tag{2}
```

for some fixed $`\eta>0`$.

Indeed the part with $`(m,n)\le H^{1/2}`$ costs $`\lesssim H^{3/2}`$. For each integer $`g>H^{1/2}`$ count the pairs in which $`g`$ divides both coordinates. With $`m=g i,n=g j`$ the new pair lies in a square of radius $`\lesssim H/g`$ in the lattice

```math
i a+j c\equiv0\bmod b/(g,b).
```

The covolume is $`\gtrsim H/(g,b)`$ by the gcd bounds. Every nonzero vector has supremum norm $`>H^\lambda/(g,b)`$ since multiplication by $`(g,b)`$ gives the congruence of (1). Thus the number of nonzero points is

```math
\lesssim H(g,b)/g^2 + H^{1-\lambda}(g,b)/g.
```

For points spanning a plane triangulate the hull including zero and use the covolume. Otherwise use the bound for the shortest vector. Sum over $`H^{1/2}<g\lesssim H`$ using
$`\sum_{g\lesssim H}(g,b)/g\lesssim1`$
by the divisor bound. The resulting number of pairs is $`\lesssim H^{1/2}+H^{1-\lambda}`$. Since each gcd is $`\lesssim H`$, (2) follows.

Take $`\sigma>0`$ sufficiently small in terms of $`\eta`$. The event

```math
\mathcal B=\{t:\ \exists (m,n)\in\Gamma,\
|F_I(mt)|, |F_J(nt)|\ge H^{-\sigma}\}
```

satisfies $`NH|\mathcal B|\ll H^{2-\eta/2}`$. To see this, for each profile there are $`\lesssim H^{2\sigma}`$ bins of length $`1/N`$ containing any value this large by the [one-dimensional sampling calculation](../one-grid/projected.md#2-sampling). At fixed bins and $`(m,n)`$, if $`t,t_0`$ give these bins then both $`m(t-t_0)`$ and $`n(t-t_0)`$ are within $`1/N`$ of integers. These integers are in proportion $`m:n`$ by cross multiplication since $`H/N`$ tends to zero with power saving. Thus all $`t`$ lie within $`\lesssim1/(NH)`$ of $`t_0`$ plus a multiple of $`1/(m,n)`$. This costs $`\lesssim(m,n)`$ in normalized measure $`NH\,dt`$. Apply (2) and take $`4\sigma<\eta/2`$.

## 3. Projected sampling with the paired sum

Let $`\mathcal T`$ be a measurable set satisfying the two conditions of [Projected sampling §1](../one-grid/projected.md#1-proposition) on size and scalar tests. Use the scalar list and functions there. We claim that for some fixed $`\gamma>0`$

```math
NH\int_{\mathcal T}
  \left|\sum_{j\bmod b}G_X(\theta_j)G_Y(\theta_j)\right|\,dt
  \ll H^{3-\gamma}. \tag{3}
```

This variant keeps the signs on the lifts.

Suppose the left side is $`\gtrsim H^3`$ on some sequence. Write $`D(t)`$ for the absolute value in (3) and put

```math
P_X(t)^2=b\sum_m |u_m F_I(mt)|^2,
```

and similarly $`P_Y`$.

For **any subset of multipliers**, even one chosen separately at each $`t`$, the square norm on lifts of that part of $`G_X`$ is $`\lesssim P_X(t)^2`$. Indeed sum over $`j`$ by orthogonality and note the subpower multiplicity of $`ma\bmod b`$. The analogous statement holds for $`Y`$, so $`D\lesssim P_X P_Y`$. Partition into cells of length comparable to $`1/(NH)`$ as in [Projected sampling §2](../one-grid/projected.md#2-sampling). Then

```math
\sum_{\mathrm{cells}}\sup(P_X^2+P_Y^2)\lesssim H^3
```

by the same Sobolev sampling estimate, applied individually to $`F_I(mt)`$ and $`F_J(nt)`$ using the frequency and norm bounds in §1.

Use the selection of cells there, taking also dyadic levels of both $`P_X,P_Y`$. Thus we have $`K\lesssim H^2`$ separated cells with retained relative measures $`\gtrsim1`$ and

```math
D(t)\asymp_* P_X^2\asymp_* P_Y^2
\asymp_* A_0^2=H^3/K \tag{4}
```

throughout the retained portions. Indeed their total $`D`$ integral in normalized measure remains $`\gtrsim H^3`$, while summing the suprema of either squared control costs $`\lesssim H^3`$. Combining these bounds with $`D\lesssim P_X P_Y`$ gives all the comparisons and the lower bound on the relative measures.

Every single $`m`$ in the first factor contributes at most $`\lesssim H`$ to the lift pairing before absolute values. In fact it pairs only with the corresponding row of $`\Gamma`$, of subpower size, by orthogonality. Outside $`\mathcal B`$ this improves to $`\lesssim H^{1-\sigma}`$. When $`K\ge H^{2-\eta/4}`$ remove all portions in $`\mathcal B`$, costing only $`o(K)`$ in normalized measure with a power saving, and retain $`\gtrsim K`$ cells with relative measure $`\gtrsim1`$. When $`K<H^{2-\eta/4}`$ use the first bound.

In both cases any one $`m`$ costs $`\ll A_0^2 H^{-\gamma_1}`$ for a fixed $`\gamma_1>0`$ on the retained portions. Choose one representative in each. Dyadically select the contribution magnitudes and common sign of $`m`$ retaining $`\gtrsim K`$ representatives, each with $`L`$ first-position multipliers giving magnitude $`\gtrsim A_0^2/L`$ per multiplier. Here $`L`$ grows as a fixed positive power at least. By Cauchy on the lifts against $`G_Y`$,

```math
\sqrt b\,|F_I(mt)|\gtrsim A_0/L
```

at each such multiplier. The left side is exactly the quantity $`B(mt)`$ of the sampling proof. Consequently (9) in that proof follows, by sampling $`F_I`$ on $`1/N`$ bins. Negative signs can be absorbed by reflection.

## 4. The rational estimates after pairing

To finish (3), we verify the two hypotheses of [Projected sampling §3](../one-grid/projected.md#3-the-two-inputs) on the selected representatives. Its counting argument and [Rows](../one-grid/rows.md) will then give the same contradiction.

The first estimate (10) there is unchanged since it concerns the scalar list only. Suppose as in the second estimate that a band with $`\lesssim K^2/P^2`$ denominators accounts for $`\gtrsim K`$ representatives with their retained portions. At an assigned denominator $`q`$, discard in the $`X`$ factor the multipliers $`m`$ with

```math
(m,q)>H^{1-\gamma_1/2}.
```

There are $`\lesssim H^{\gamma_1/2}`$ such multipliers by the divisor bound. Before taking any classes of lifts, their total cost is negligible in (4) by the single-$`m`$ bound. The remaining $`X`$ norm on all lifts is still $`\lesssim A_0`$ on our set by the uniform subset bound.

Now split the lifts by the divisor $`B`$ of $`b`$ as in [Blocks §1](../one-grid/blocks.md#1-arithmetic-of-the-lifts). On total normalized measure $`\gtrsim K`$ one $`B`$ gives pairing of absolute size $`\gtrsim A_0^2`$. Thus on this class both the remaining $`X`$ norm and the $`Y`$ norm are $`\gtrsim A_0`$. These are the bounds used in [Rational sampling §2](../one-grid/rational.md#2-a-principal-obstruction). Its principal obstruction argument applies unchanged, since the second condition of (1) of Projected sampling is still assumed. The discarded multipliers correspond to whole terms of the exact gcd split there, since $`(m,q)=(d,q)`$ with $`d=(m,Bq)`$. Also $`d\lesssim(m,q)`$ by the support on $`(m,b)\lesssim1`$. Thus the case $`\beta=1`$ at (3) of [Rational sampling §3](../one-grid/rational.md#3-a-reduction-to-smaller-character-multipliers) is already excluded. This replaces the remaining use of the residue concentration assumption. All later estimates there concern selected terms of this exact split and apply without change. This proves the second rational estimate, hence (3).

For use in (3) of [the tensor proof](../one-grid/tensor.md#3-the-residual-contribution), integrate first over the lifts at each $`t=b\theta`$. The scalar residual is unchanged on lifts. A residual contribution $`\gtrsim1`$ after normalization there forces (3) here to fail, by its same sup bound, small-value truncation and scalar set size. Thus all residual terms are handled.

## 5. Nonconstant components on the scalar arcs

In [the nonconstant estimate](../one-grid/central.md#4-the-direct-bound) the only use of residue sparsity is at $`B\asymp_*H`$ and $`R\lesssim1`$ in its notation. At this choice, $`d=(n,M)`$ for $`M=B q`$ and the second multiplier $`n`$, with $`A=M/d\asymp_*H`$. We first show that we may assume $`d\lesssim1`$ if there is no power saving.

Indeed at a single label $`y`$ the reduced second sum has the form

```math
\sum_{|n'|\lesssim H/d}
c_{n'} e(n' y a_0/A)
```

with coefficients $`\lesssim1`$. Its squared norm on $`a_0\bmod A`$ is $`\lesssim A H/d`$ by orthogonality, since $`(y,A)\lesssim1`$ and the frequency multiplicity is subpower. The triangle inequality over the normalized label sum and mean subtraction on the units give the same bound for the second factor in (2) there. Consequently the weighted squared norm in (7) there gains $`1/D`$ up to subpowers. The first factor has the bound $`\lesssim1`$ in (7), so indeed $`d\lesssim1`$ is necessary. This also gives $`q\lesssim1`$ since $`r=q/(d,q)\lesssim1`$.

We now work directly with the two original factors in (1) of the nonconstant estimate at $`q\lesssim1,\ B\asymp_*H`$, before splitting $`n`$. Thus $`M\asymp_*H`$ and $`b/B\lesssim1`$. The product of arithmetic means summed over units costs $`\lesssim H^2/M`$ by (6) of [the tensor proof](../one-grid/tensor.md#4-the-scalar-central-term), also for the stable changes there. We bound the uncentered product. At each fixed grid label $`w`$ the two gcd weights on multipliers expand into subpower many divisibility conditions, with subpower coefficients. Write $`e_1\mid m,e_2\mid n`$ for a given pair of divisibilities.

For either factor its squared norm over all residues modulo $`M`$ is $`\lesssim M H/e_i`$, again by the preceding single-label argument, since the frequencies from the full interval already have subpower multiplicity. Thus any $`e_i\ge H^{\lambda/8}`$ gives a power saving by Cauchy in the product, compared with $`H^2`$.

Decrease $`\lambda`$ to be less than $`1/2`$ if necessary. For both $`e_i<H^{\lambda/8}`$ use Poisson summation in the smooth multipliers, at each $`x,y`$ and unit $`a_0\bmod M`$. Real shifts have already been separated as in §1 of that proof. To avoid negligible errors in the product, we must have

```math
a_0 e_1 x\equiv i,\qquad a_0 e_2 y\equiv j
\pmod M,\qquad |i|,|j|\le H^{\lambda/4}.
```

Indeed outside either range the normalized distance to the nearest integer, multiplied by the corresponding multiplier length $`H/e_i`$, grows as a fixed positive power. Neither $`i`$ nor $`j`$ can vanish, since $`(x,M),(y,M)\lesssim1`$ and $`a_0`$ is a unit. Thus $`M\mid j e_1 x-i e_2 y`$. Multiplying the last relation by $`b/B`$ yields a nontrivial relation forbidden by (1). This proves the required power saving.

To spell out the order of these bounds, a failure of the nonconstant estimate would select a band $`q\asymp Q`$ and a divisor $`B`$ with no power saving. The direct and large-multiplier arguments in that estimate, together with the above $`D`$ bound, force $`Q\lesssim1,\ B\asymp_*H`$ on a subsequence. We have just excluded the whole unsplit band in this case. The rest of [the tensor calculation](../one-grid/tensor.md) applies directly, proving §1.
