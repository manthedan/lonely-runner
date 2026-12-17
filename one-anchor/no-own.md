# A coefficient cannot be determined at its own endpoint

[Main results and proof index](README.md)

Work in the [two-cap graph](README.md) of [the earlier path argument](../prime-pairs/quotient.md), §1. The component is $`x,G`$ and the endpoints are $`y,z`$. At $`y`$ call $`b`$ the **own coefficient** and $`c`$ the **opposite coefficient**. The roles interchange at $`z`$. The divisor bound, also called a cap, is on the opposite coefficient at each endpoint.

Write $`[u]`$ for a limiting value of $`\log_N|u|`$ and call weight $`N^{2-o(1)}`$ large. Data are **specified** by some parameters if they belong to a list of $`N^{o(1)}`$ choices given those parameters. We may make the choice single valued at a cost of a subpower factor in total weight, by keeping a most productive value at each setting. All arguments allow further large restrictions and subsequences.

Write $`X=x/G,\ Y=y/G,\ Z=z/G`$. For $`0<\alpha\le1`$ the edge equation is

```math
aX+bY+cZ=0,\qquad |a|\le N^{\alpha+o(1)},\quad
|b|,|c|=N^{\alpha+o(1)}.
```

The labels come from at most $`N`$ distinct speeds of polynomial size and $`G`$ divides them all. The common speed scale $`M`$ has $`[M/G]=\mu>5/2`$ and $`x,y,z\le M N^{o(1)}`$. If $`[x/M]<0`$, both other labels are fast, of size $`M N^{o(1)}`$. We require

```math
(X,Y),(X,Z),(b,c),(b,XZ),(c,XY)=N^{o(1)}.
```

The weight with $`n\mid c`$ at each $`x,y`$ is at most $`N^{o(1)}/n`$ for every positive integer $`n`$. A symmetric bound holds for $`n\mid b`$ at $`x,z`$.

**Lemma.** For every assignment $`d\mid |c|`$ with $`[d]<\alpha`$, the coefficient $`b`$ cannot be specified by $`x,y,d`$ on a large family. The symmetric assertion holds with the two endpoints interchanged.

### The weighted path inequalities

We record the inputs from [the weighted path calculation](../high-primes/main.md), §3, in the scope verified in [the full-exponent argument](../prime-pairs/zero.md), §1. In particular the final step to a fixed vertex is valid for parallel edges. At fixed $`x,G,y,z`$ the ratios $`b/c`$ have range at most $`N^{o(1)}x/M`$ by the size bounds and, for slow $`x`$, the equation. Distinct ratios have separation at least $`XN^{-2\alpha-o(1)}`$, since the cross determinant is divisible by $`X/(X,Y)`$. Each ratio has subpower many representatives by $`(b,c)=N^{o(1)}`$. Thus there are at most

```math
N^{o(1)}(1+N^{2\alpha-\mu})
```

choices of the two coefficients. Each $`|c|`$ costs at most $`N^{-\alpha+o(1)}`$ by the opposite cap. As $`2\alpha<\mu`$, this also bounds the aggregate between two fixed labels. This is the [height check](../prime-cells/iteration.md), §1. The spacing estimate itself holds at larger coefficient exponents too.

Given the assignment $`d`$ with $`\tau=[d]<\alpha`$, the path calculation selects divisors $`F\mid b`$ and $`C_1\mid c/d`$ specified by $`x,y,d`$ and $`x,z`$, respectively, on a further large family. A previously specified divisor at either end can be prescribed before selection, so the chosen exponent is at least its exponent. Put

```math
\beta=\alpha-\tau,\quad p_l=\alpha-[F],\quad p_r=\beta-[C_1],\quad
S=p_l+p_r,\quad q=\min(p_l,p_r).
```

For a real $`t`$ let $`t_+=\max(t,0)`$. The inequalities are

```math
\begin{aligned}
  \beta+j S&\le1+\big((2j+1)S-\mu\big)_+ &&(j\ge0),\\
  \beta-q+j S&\le1+(2j S-\mu)_+ &&(j\ge1).
\end{aligned}
```

If $`S>0`$, the first left side to exceed one in order of path length gives

```math
\mu\le2-2\beta+S+q\le2+p_l
```

by [the general first crossing](../prime-cells/iteration.md), §3. If also $`p_l,p_r\le\beta`$, the crossing must have length two and gives $`\mu\le1-\beta+S+q`$. Our lemma will exclude $`S=0`$ for all these assignments.

## 1. A longer range of the small-height lemma

[The small-height lemma](../prime-cells/small.md) holds throughout $`0<g<(\mu-1)/2`$ with $`g\le1`$. Use its argument unchanged up to the path inequalities in §3. The aggregate estimate in §1 only uses $`2g<\mu`$. In the selection, the same number of steps works because each maximal product is still at most $`N^{2+o(1)}`$.

For clarity, in the notation of that lemma let $`t=[M/z_1]`$, $`e=[(Z_1,Z_2,|k|)]`$, $`A=p_x+p_z`$ and $`l=\min(p_x,p_z)`$. The parameters there satisfy $`0\le A\le2g-t-e`$ and $`l\le g`$. The two left sides for lengths $`2i+1`$ and $`2i`$ are $`g+iA`$ and $`g-l+iA`$. Their right sides are $`1+(jA-\mu+t+e)_+`$ at length $`j`$.

When $`A>0`$, the first crossing has length at least two. For length two, the first inequality on the even crossing in §3 gives

```math
\mu-t-e\le1-g+A+l\le1+2g-t-e,
```

using $`A\le2g-t-e`$ and $`l\le g`$. This is impossible. For lengths at least three, the length-two left side is at most one, so

```math
g+A/2\le g+A-l\le1.
```

Together with $`A\le2g`$ this implies $`A\le1`$. The two crossing inequalities in §3 give

```math
\mu-t-e\le2-2g+A+l\le 2-t-e+A/2\le 5/2-t-e,
```

again impossible. This uses only $`l\le A/2`$, including the case of a negative parameter at one endpoint. When $`A=0`$ the remainder of §3 already proves the contradiction.

## 2. Pairing after fixing $`b`$

Suppose $`b`$ is specified by $`x,y,d`$. The opposite cap on $`c`$ permits the usual deletions for $`(c,x)`$ and the square part of $`c`$ by summing over divisors of $`x`$ and then over large square divisors of $`c`$. Remove the part of $`d`$ supported on primes of $`x`$. It is at most $`(c,x)|c|/\operatorname{rad}(|c|)`$, where $`\operatorname{rad}`$ is the product of distinct prime factors. The second factor is at most the largest square divisor, so the removal costs subpowers. This changes none of the specifications because the removed part can be listed. Keep the name $`d`$ and write $`c=d s`$ with $`s>0`$ after choosing a sign convention. Put $`g=\alpha-[d]>0`$. Fix signs, common dyadic speed bands and a single $`b,G`$ at each $`x,y,d`$. Prescribe this $`b`$ in the path selection with this $`d`$. The left residual has exponent $`p_l=0`$. If $`S>0`$, the first crossing bound of [iteration §3](../prime-cells/iteration.md) would give $`\mu\le2+p_l=2`$, impossible. Hence $`S=0`$, and we can fix $`s`$ at every $`x,z`$ after further restriction.

At $`x,y,d`$ form ordered pairs with weights $`d w_1 w_2`$. This gives large total by Cauchy since $`\sum 1/d\le N^{2+o(1)}`$ over settings. Each marginal is bounded by a subpower times the initial weight by the cap on $`d\mid c`$. The paired equation, after subtraction and division by $`d`$, is

```math
kX+s_1 Z_1-s_2 Z_2=0,\qquad k=(a_1-a_2)/d\in\mathbb Z,\qquad
|k|\le N^{g+o(1)}.
```

Integrality uses $`(d,X)=1`$. For a fixed first edge, $`s_2 Z_2=s_1 Z_1`$ leaves subpower many choices of $`s_2`$, each of cost at most $`N^{-g+o(1)}`$ in the second-edge weights $`d w_2`$ by the cap on $`d s_2\mid c_2`$. Thus $`k=0`$ can be excluded.

At $`x,z_1`$ the paired weight with $`n\mid s_2`$ is at most $`N^{o(1)}/n`$ by the total cap at $`x,z_1`$ for the first edge and the cap on $`d n\mid c_2`$ for the second. A symmetric estimate holds at $`x,z_2`$. Thus $`(s_1,s_2),(s_1,Z_2),(s_2,Z_1)`$ are subpower after the usual deletions, using specification of $`s_i`$ by $`x,z_i`$. The other required gcds $`(s_i,X),(Z_i,X)`$ are inherited. The aggregate per $`x,G,z_1,z_2`$ is at most $`N^{-g+o(1)}`$ by the same height check at exponent $`g`$.

For $`g<(\mu-1)/2`$, §1 gives the desired contradiction.

## 3. The large-height branch without prime assumptions

Suppose $`g\ge(\mu-1)/2>3/4`$. Choose

```math
2g+1-\mu < \tau < 3g/2-1.
```

The gap is positive since $`\mu>2+g/2`$. In particular $`0<\tau<g`$.

On a large family of the pairs of §2 we can impose a prime divisor $`D`$ of $`k`$ in $`[N^\tau,2N^\tau]`$ with $`D\nmid s_1s_2z_1z_2`$. Indeed work before any pair deletions. For each candidate prime discard original edges with $`D\mid d s z`$. A single edge excludes only boundedly many candidates because $`d s z`$ is polynomially bounded. Summing the discarded weights over candidates shows that all but boundedly many primes retain at least half the original weight. Within each group $`x,y,d`$ pair edges with the same $`a\bmod D`$. This forces $`D\mid k`$ since $`D\nmid d`$. Cauchy first on the residues and then on settings as in §2 gives at least $`N^{2-\tau-o(1)}`$ weight per retained prime. The zero difference costs at most $`N^{2-g+o(1)}`$ per prime, negligible since $`\tau<g`$. The prime number theorem and the subpower divisor count on nonzero $`k`$ give the desired large family, choosing one $`D`$ per pair. The gcd deletions of §2 can now be imposed.

Apply [the single-cap count of the auxiliary determinant](../prime-cells/determinants.md), §§2–3, up to the conclusion $`f\ge2\beta-1-\tau`$, with $`\beta=g`$, $`B_i=s_i`$, $`C=k`$ and this $`D`$. This part uses no primality of factors of $`B_i`$. If $`z_i`$ are slow, $`t=[M/z_i]>0`$, then $`x`$ is fast and the paired equation gives $`|k|\le N^{g-t+o(1)}`$ as needed there. All gcd and cap conditions were checked above. Specifically, let $`Q=(Z_1,Z_2,|k|)`$, $`e=[Q]`$, and take $`t=0`$ for fast $`z_i`$. As $`D`$ is prime to $`z_1 z_2`$, it divides $`k/Q`$. The cited count chooses factors of $`s_2`$ and $`|k|/(QD)`$ of exponents $`f,j`$ with maximal combined exponent among choices specified by $`z_1,z_2,G,Q,D`$. It gives

```math
2g-\tau\le1+f+(4g-2\tau-2f-2j-\mu-t-e)_+.
```

Here $`Q\mid z_1`$ costs only subpowers. A strictly positive argument of the positive part would force $`\tau\le2g+1-\mu`$, excluded. We obtain a factor $`F_2\mid s_2`$ specified by $`z_1,z_2,G,D`$ with

```math
[F_2]\ge2g-1-\tau>g/2.
```

Reverse the roles on the surviving large family to obtain such $`F_1\mid s_1`$ as well.

There are at most $`N^{2+\tau+o(1)}`$ settings $`z_1,z_2,G,D`$ since $`G\mid z_1`$. Put $`T_i=s_i/F_i`$ and $`t_i=[T_i]<g/2`$. At each setting, fix $`F_i`$ at subpower cost. The congruence

```math
F_1 Z_1 T_1\equiv F_2 Z_2 T_2\pmod D
```

has unit scalar coefficients. By cross-determinant spacing, since $`(T_1,T_2)`$ is subpower, there are at most $`N^{(t_1+t_2-\tau)_++o(1)}`$ possibilities for the two residuals. Each then specifies $`X`$ at subpower cost because $`X`$ divides the nonzero integer $`s_1 Z_1-s_2 Z_2`$. By the aggregate bound the total weight is at most

```math
N^{2+\max(\tau,t_1+t_2)-g+o(1)},
```

a contradiction. This proves the lemma.

## 4. Consequences for divisors in the two-cap graph

If $`S=0`$ then $`b/F`$ has exponent zero, contradicting the lemma since $`F`$ is specified by $`x,y,d`$. In particular at $`d=1`$ the length-two conclusion applies, so

```math
\mu\le1+2\alpha,\qquad L=2\alpha+1-\mu\ge0.
```

For an assigned $`d\mid c`$ with $`\tau=[d]<\alpha`$ prescribe any specified divisor of $`b`$ at $`x,y,d`$ before the selection. Write $`f=[F]`$ for the selected exponent, at least the prescribed one, and $`u=[C_1]`$. The general first crossing $`\mu\le2+p_l`$ gives

```math
f\le J=\alpha+2-\mu<1/2.
```

We spell out the consequences of the [length-two calculation](../high-primes/main.md), §4, that need only the two caps. At $`\tau=0`$ the length-two crossing gives $`f+u+\max(f,u)\le L`$, hence $`f\le L/2`$. For arbitrary $`\tau`$, the length-two inequality implies

```math
\beta+p_l\le1+(2S-\mu)_+.
```

If $`\beta+p_l>1`$, rearrangement gives $`\tau+f+2u\le L`$. Otherwise $`f\ge2\alpha-1-\tau`$. At $`\tau\le L`$ this second possibility would give $`f\ge2\alpha-1-L=\mu-2>1/2`$, contrary to the bound $`J`$. At $`\tau>L`$ the first possibility is impossible. Thus

```math
\begin{aligned}
  &\tau\le L &&\Longrightarrow\quad f\le L-\tau,\\
  &L<\tau<\alpha &&\Longrightarrow\quad f\ge2\alpha-1-\tau.
\end{aligned}
```

The upper bounds apply to every specified divisor. In the second case write $`B_d=F`$ for the selected divisor attaining the lower bound. These conclusions concern $`b`$ and hold for $`c`$ after exchanging the endpoints.

In fact for any $`d,e\mid |c|`$ with $`L<[d],[e]<\alpha`$ and $`t=[(d,e)]\le L`$ one has

```math
[\operatorname{lcm}(d,e)]=\alpha .\tag{1}
```

By [Rule 2](../high-primes/main.md) at $`x,y`$, which only needs the cap on $`c`$, the overlap $`(B_d,B_e)`$ is specified by $`x,y,(d,e)`$ and has exponent at most $`L-t`$. Indeed the overlap can be listed among the divisors of either assignment. Thus

```math
[\operatorname{lcm}(B_d,B_e)]\ge 4\alpha-2-[d]-[e]-L+t
  \ge 3\alpha-2-L=J+(2\mu-5)>J.
```

The lcm is specified by $`x,y,\operatorname{lcm}(d,e)`$. If the last parameter had exponent below $`\alpha`$, this would contradict the upper bound $`J`$. This proves (1).

A balanced splitting $`|c|=d e`$ with $`L<[d],[e]`$ is impossible. Indeed $`2\alpha-1-[d]\le J`$ and the same for $`e`$, so both exponents are at least $`\alpha+\mu-3`$ and at most $`3-\mu<\mu-2`$. Consequently

```math
L<[B_d],[B_e]\le J.
```

The square deletion on $`c`$ gives $`[(d,e)]=0`$. By Rule 2, $`[(B_d,B_e)]\le L/2`$. Apply (1) with $`b,c`$ swapped at $`B_d,B_e`$ to obtain $`\alpha\le 2J`$, impossible since $`2\mu-4>\alpha`$. This excludes balanced splits on both sides without using a third cap, a lower bound on the size of $`|a|`$, or the sum of exponents of specified divisors at different anchors.
