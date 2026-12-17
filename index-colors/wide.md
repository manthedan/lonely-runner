# A smaller relation box under a common-center condition

[Results and proof index](README.md)

Here a summable tail for the mass at shared centers allows a smaller relation box. The extra hypothesis on the centers permits a fixed-period approximation to the winner masks.

## 1. Hypotheses and result

Let $`W=W_N`$ be progression-sparse, with $`|W|\le N`$, and count its winners in a containing list $`V`$, possibly $`V=W`$. For $`v\in W`$ use any one interval $`I_v\subset[-K,K]`$ for the error $`N(vt-n)`$. Denote the count by $`A_N`$ and its mean by $`M_N`$.

**Common centers.** Write $`H(v,w)=\max(v,w)/(v,w)`$. Assume

```math
\lim_{D\to\infty}\limsup_N\frac1N
\sum_{\substack{v\in W,\ w\in V,\ w<v\\ H(v,w)>D}}\frac1{H(v,w)}=0. \tag{C}
```

The summand divided by $`N`$ is, up to a factor two, the intersection mass of the two grids at equal centers for symmetric unit windows. Pairs of bounded reduced height drop out of the tail entirely. The condition imposes no upper bound on speeds. It need not hold on a general progression-sparse list.

**Relation bound.** Use finitely many [factors as in Observations §1](observations.md#1-the-observation-space), allowing offsets even in horizontal dimension one. Assume that for every fixed $`C`$, eventually

```math
\sum_{i,j} c_{ij} z_{ij}=0,\quad
z_{ij}\in\mathbb Z,\quad |z_{ij}|\le C N L_{ij}
  \quad\Longrightarrow\quad z=0. \tag{P}
```

For example, in horizontal dimension one with step $`g`$ and a single offset $`h`$ this says

```math
\max\left(\frac{|h|}{(g,h)N^2},\frac{|g|}{(g,h)N}\right)
  \longrightarrow\infty.
```

For several factors it is a joint condition. The extra factor $`N`$ in (P) is substantive.

**Theorem.** Under (C) and (P), in every joint weak limit with $`M_N\to M`$,

```math
\boxed{\mathbb E[A\mid Z,\ \text{all colors on all factors}]=M.} \tag{1}
```

The observation convention is that of [the main theorem](README.md#observations-and-results). The proof gives vanishing covariance for all products of uniformly bounded functions satisfying the torus continuity condition below.

It is enough in (C) to have its restriction to $`v,w\in W`$ and the following separate approximation of the winner masks. For every $`\epsilon>0`$, at an $`L^1`$ cost of at most $`\epsilon`$ in the count over a common period, replace the masks by $`[0,1]`$-valued functions of $`n\bmod q`$ with $`q`$ fixed, the functions allowed to depend on $`v,N`$. Under (C) this follows by retaining only blockers $`w<v`$ with $`H(v,w)\le R`$, since a blocker shares the center precisely if $`H(v,w)\mid n`$. Dropping the others costs at most $`2K`$ times the tail in (C) with $`D=R`$. Use $`q=\operatorname{lcm}(1,\ldots,\lfloor R\rfloor)`$. These approximating masks as constructed still have period $`v`$.

## 2. Fourier reduction

By [Observations §§2–3](observations.md#2-passing-to-a-conditional-first-moment) we can take a product of torus functions $`F_i`$ at level $`m`$ with sup norms at most one, evaluated at $`x_j=c_{ij}t/m\bmod1`$. Put $`t=T s`$, with $`T`$ divisible by $`m`$ and the chosen mask period $`q`$ and $`s`$ uniform modulo one. Recall the uniform continuity bound

```math
\sup_{x,\ |u_j|\le\eta/(N L_{ij})}
|F_i(x+u)-F_i(x)|\longrightarrow0\quad(\eta\downarrow0).
\tag{2}
```

By [the Fejér approximation](observations.md#3-tests-on-the-phase-torus) use polynomials bounded by one with arbitrarily small uniform error and support

```math
|z_{ij}|\le C N L_{ij}, \tag{3}
```

for a fixed sufficiently large $`C`$. The approximation cost is bounded using just $`\mathbb E A_N\le 2K`$. Write $`u_i(z_i)`$ for the coefficients, so $`\sum |u_i|^2\le1`$. The product polynomial $`F`$ in $`s`$ has frequencies

```math
(T/m)\sum_{ij} c_{ij} z_{ij}.
```

Each frequency has a unique presentation by (P), with coefficient $`\prod_i u_i(z_i)`$.

After the mask approximation described in §1, a label contributes a periodic function of $`x=(T/q)v s\bmod1`$, given by at most $`q`$ intervals of lengths at most $`2K/(qN)`$ with weights at most one. Smooth this function in $`x`$ by a nonnegative trigonometric probability kernel of degree $`\le BN`$ with first absolute moment $`O(1/(BN))`$, taking fixed large $`B`$. For example normalize the square of the order-$`\lfloor BN/2\rfloor`$ Fejér kernel. Its integral before normalization is comparable to $`BN`$ by the central interval and its pointwise bound $`O(\min(BN,1/(BN\|x\|^2)))`$ for the unsquared kernel. Translation of an interval by $`h`$ changes it in $`L^1`$ by at most $`2\|h\|`$. Thus the summed smoothing cost is $`O(q/B)`$. Subtract the mean of each smoothed label and denote the result by $`X_v(s)`$. Its coefficients have magnitude $`\le2K/N`$ and support among

```math
(T/q) k v,\qquad 0<|k|\le BN. \tag{4}
```

It remains to show $`\int F\sum_{v\in W}X_v=o(1)`$ for each fixed choice of approximations. The costs just paid also control the errors in centering.

## 3. Few common frequencies

For each label let $`U_v`$ be the set of positive integers $`k\le BN`$ for which there is a solution in (3) to

```math
m k v=q\sum c_{ij} z_{ij}. \tag{5}
```

The sign is irrelevant since the whole box is symmetric. For fixed $`\delta>0`$ call a label thin when $`|U_v|<\delta N`$. Project $`\sum_{v\text{ thin}}X_v`$ orthogonally to the Fourier support box of $`F`$ in $`s`$, meaning all frequencies obtained from (3). Each projected label has squared norm $`O_K(\delta/N)`$. For $`H(v,w)\le D`$ there are at most $`D^2`$ partners per label since the reduced ratio determines $`w`$ from $`v`$. Thus those pairs, including the diagonal, contribute $`O_K(D^2\delta)`$ to the squared norm of the projected sum.

If $`H(v,w)>D`$, (4) gives at most $`2BN/H(v,w)`$ common frequencies, and the absolute inner product after projection is at most $`8BK^2/(N H(v,w))`$. Their sum tends to zero in the limit $`N\to\infty`$ followed by $`D\to\infty`$ by (C). Since $`\|F\|_2\le1`$, it therefore suffices to estimate the nonthin labels for each fixed $`\delta`$. First take $`D`$ large and then $`\delta`$ small in this estimate.

## 4. A bounded signed sum lemma

Let $`U\subset[1,BN]\cap\mathbb Z`$ with $`|U|\ge\delta N`$. Put $`d=\gcd(U)`$, so $`d\le B/\delta`$. Every multiple $`jd\in[1,BN]`$ is a signed sum of $`O_{B,\delta}(1)`$ elements of $`U`$, with repetitions allowed.

Indeed put $`l=\max U`$ and consider the subgroup generated by $`U\bmod l`$ in $`\mathbb Z/l\mathbb Z`$. The elements of $`U`$ give $`|U|`$ distinct residues. In the Cayley graph with generators $`\pm U`$ the radius-one balls about every third vertex of a geodesic are disjoint, each with size at least $`|U|`$. Thus the diameter is $`O(B/\delta)`$. This represents every $`jd`$ modulo $`l`$ by a bounded signed sum, since the subgroup consists of all multiples of $`d`$. Correct the integer value by adding or subtracting $`O_{B,\delta}(1)`$ copies of $`l`$ using $`l\ge\delta N`$.

Apply this to $`U=U_v`$ for a nonthin label. For each $`k\in U`$ let $`z(k)`$ be its unique representation in (5). The signed sums give representations $`z^*(j)`$ of $`jd`$ for all $`1\le j\le BN/d`$ in a fixed enlargement of (3). By (P) any two such representations agree, and

```math
z^*(j+1)=z^*(j)+z^*(1)
```

by taking differences in a further fixed enlargement. Set $`r=z^*(1)`$. Taking $`j=\lfloor BN/d\rfloor`$ and using the box bounds gives

```math
m d v=q\sum c_{ij}r_{ij},\qquad |r_{ij}|\ll_{B,C,\delta}L_{ij},
  \qquad z(k)=(k/d)r\quad(k\in U_v). \tag{6}
```

## 5. Several factors

Say a factor is active when its block $`r_i`$ is nonzero. If exactly one is active, (6) places $`v`$ in a bounded union of progressions of volume $`O(N)`$ and bounded rank. Indeed each factor has $`\prod L_{ij}\asymp N`$ and $`d`$ is bounded. To handle the fixed rational multiplier split coordinates into residues modulo $`m d`$ and keep only integer outputs. Progression sparsity leaves $`o(N)`$ such labels. Their total cost is $`o(1)`$ since $`\|X_v\|_1\le4K/N`$.

For at least two active factors let

```math
E_i(r_i)=\left(\sum_{j\ge1}|u_i(-j r_i)|^2\right)^{1/2}.
```

By (6) and the product formula for the coefficient of $`F`$,

```math
\left|\int X_v F\right|
  \le \frac{2K}{N}\left(\prod_{i\ \mathrm{active}} E_i(r_i)
  +\prod_{i\ \mathrm{active}} E_i(-r_i)\right).
\tag{7}
```

Use Cauchy–Schwarz on two factors and the sup norm bound by the corresponding square-sum norm on the others. Inactive zero coefficients cost at most one.

For each factor,

```math
\sum_{r_i\ne0} E_i(r_i)^2
  =\sum_{z_i\ne0}\tau(\gcd(z_i)) |u_i(-z_i)|^2
  \ll_\alpha N^\alpha
  \qquad(\alpha>0).
```

Here $`\tau`$ is the divisor function and the gcd uses the absolute entries, ignoring zeros. Each $`|z_{ij}|\ll N^2`$ by (3), and the elementary divisor bound follows by bounding $`e+1\le p^{e\alpha/2}`$ for all sufficiently large primes and absorbing a constant at each of the finitely many others. For fixed $`\beta>0`$, each factor therefore has $`O_{\alpha,\beta}(N^\alpha)`$ choices of $`r_i`$ for which either sign has $`E_i>\beta`$. By (6) all blocks and $`d`$ determine $`v`$. Choosing $`\alpha`$ smaller than the reciprocal of the number of factors shows that only $`o(N)`$ labels have such a choice in every active factor. On the remainder (7) is $`O_K(\beta/N)`$. Sending $`\beta`$ to zero proves the assertion for nonthin labels. Section 3 then gives (1), removing the fixed approximations last.

## Scope

The proof works for arbitrary $`F_i`$ on their phase tori subject to (2) with a common modulus of continuity in the indicated directions. No limit law for the joint color process is presumed. If the projection box meets (4) for $`o(N)`$ positive indices on all but $`o(N)`$ labels, Section 3 by itself suffices, even without (P). The signed sum argument is a sufficient test for controlling larger intersections.

### A sparse family failing (C)

Take a growing integer $`t`$, $`N=t^2`$ and the $`t`$ groups $`W=V=\bigcup_{j=1}^t p_j[t]`$ with $`p_j`$ distinct primes exceeding $`N^4`$. Then (C) fails already within groups. In each group restrict to coprime multiplier pairs in $`[1,t]^2`$ with maximum $`>D`$. There are $`\gg t^2`$ such ordered pairs by the union bound $`\sum_{n\ge2}1/n^2<1`$, and $`1/H\ge 1/t`$. Taking the larger multiplier first retains half the pairs, giving a total $`\gg t^2=N`$ across all groups. Choose $`p_{j+1}>10t p_j`$ as well. This list is progression-sparse. In an additive quadruple compare the signed coefficient of the largest prime, recursively, to see that the coefficients of every prime vanish separately. Hence the energy is $`O(t^4)`$ from one-group quadruples and matched pairs, which is $`o(N^3)`$. So condition (C) cannot simply be inferred from sparsity.
