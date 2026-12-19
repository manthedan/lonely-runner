# Classes of comparable rational grids at a relative scale

[Main results and proof index](README.md)

Use the local hypothesis data in [Descent §1](descent.md#1-three-excesses), with $`H\to\infty`$, $`H\le N^{1/3+o(1)}`$. Make [the common normalization](lifts.md#1-normalization), calling the resulting step G. Write

```math
v=G a_v/d_v,\qquad (a_v,d_v)=1,
  \qquad d_v\le D(H)^{1/2},\qquad a_v\le NH^{1+o(1)}.
```

All uses of subpower here mean $`H^{o(1)}`$. Frequencies $`a_v`$ may repeat at most $`D(H)^{1/2}`$ times in one original list. Denote by $`V`$ the union of W and the selected observed labels if any. Two lists are separated in measure when they have $`o(N^2)`$ cross pairs of reduced ratio height at most $`NH^{o(1)}`$ for every such threshold. This holds equivalently on their $`a_v`$ frequencies since the ratio heights change by at most a subpower. We always allow passage to subsequences.

For a positive integer b write

```math
e_v(b)=\frac b{(b,a_v)}.
```

A class at b is a set of labels on which

```math
e_v(b)\le H^{o(1)},\qquad a_v/b\le NH^{o(1)}. \tag{1}
```

Every two members have reduced height at most $`NH^{o(1)}`$. A class of size $`\gg N`$ requires $`b\le H^{1+o(1)}`$, since the frequencies are multiples of $`b/e_v`$ with subpower many choices for $`e_v`$. No common denominator is required.

## 1. Inverse to pair separation

If $`V`$ is not separated in measure from itself, it has a class of size $`\gg N`$ on a subsequence. We give the details to avoid any dependence on divisor estimates at scale N.

Outside $`o(N)`$ labels we may assume

```math
a_v\ge NH^{-o(1)},\qquad
\#\{d\mid a_v:d\le H^{10}\}\le H^{o(1)}. \tag{2}
```

Indeed use the multiplicity bound for the lower estimate. For the other estimate the divisor count supported on primes $`\le H^{10}`$ has moments of each fixed order $`k`$ bounded on average by $`(\log H)^{O_k(1)}`$ over an initial interval of arbitrary length. Expand the moment, bounding simultaneous divisibility by the reciprocal of the lcm. The resulting Euler product has prime factors $`1+O_k(1/p)`$, by summing $`(j+1)^k/p^j`$ for $`j\ge1`$. Use Markov with k sufficiently large at each fixed positive exponent, then diagonalize. Also $`o(N^2)`$ pairs have $`(a_v,a_w)>H^{10}`$ by the bound

```math
H^{o(1)}\sum_{d>H^{10}}(NH^{1+o(1)}/d)^2=o(N^2).
```

Take a positive proportion of pairs with $`H(a_v,a_w)\le NH^{o(1)}`$, imposing these cuts. Write $`g_{vw}=(a_v,a_w)`$ and $`h_v=a_v/N`$. Outside $`o(N^2)`$ more pairs one has

```math
g_{vw}=h_v H^{o(1)}=h_w H^{o(1)}. \tag{3}
```

The lower bounds are given. To exclude $`g_{vw}>h_w H^\eta`$ for fixed $`\eta>0`$ and fixed v, each of the subpower choices of $`g_{vw}\mid a_v`$ allows at most $`NH^{-\eta}`$ values of $`a_w`$, by counting the possible $`a_w/g_{vw}`$. Include the subpower multiplicity and use both orders, then let $`\eta`$ decrease slowly.

View these pairs as edges of an undirected graph. It has $`\gg N^3`$ ordered paths $`u,v,w`$ of length two by Cauchy–Schwarz. For all but $`o(N^3)`$ paths,

```math
(a_u,a_w)\ge h_v H^{-o(1)}. \tag{4}
```

Indeed for fixed endpoints list the subpower many choices $`g_{uv}\mid a_u,\ g_{vw}\mid a_w`$. They both have size $`h_v H^{o(1)}`$ and $`h_v=h_u H^{o(1)}`$ on the path. If the endpoint gcd is below $`h_v H^{-\eta}`$, their lcm exceeds $`h_u H^{\eta-o(1)}`$. As $`a_v\le N h_u H^{o(1)}`$ is a multiple of that lcm, this gives $`o(N)`$ choices for fixed $`\eta>0`$. Diagonalize.

Now fix v and the two edge gcds $`c=g_{uv},d=g_{vw}`$. Write $`a_u=c x,\ a_w=d y`$ so $`x,y\le NH^{o(1)}`$. For any $`T>0`$,

```math
\sum_{t\ge T}\frac{(t,c)(t,d)}{t^2}
  \ll \frac{\tau(c)\tau(d)(c,d)}T.
```

To see this expand both gcds over divisors i of c and j of d. The tail of $`t^{-2}`$ over multiples of $`[i,j]`$ is $`O(1/(T[i,j]))`$, while $`ij/[i,j]=(i,j)\le(c,d)`$. Counting the multiples of $`t/(t,c)`$ and $`t/(t,d)`$ in the two coordinate ranges shows that the number of pairs with $`(a_u,a_w)\ge T`$ is at most $`N^2H^{o(1)}(c,d)/T`$. This includes the multiplicities and uses $`c,d\le H^{10}`$. Apply (4), summing over the subpower choices of c and d at v. We may therefore require $`(c,d)\ge h_v H^{-o(1)}`$ on all but $`o(N^3)`$ paths. Some fixed $`u,v`$ then have $`\gg N`$ choices of w with (3) and this last condition. At $`b=g_{uv}`$ they satisfy (1), proving the claim.

## 2. Maximal classes and common divisors

Extract a class $`A_i`$ of largest limiting size divided by N in each successive remainder, among all further subsequences and steps. The supremum is attained by diagonalization with subpower bounds. Stop at zero or pass to a final diagonal preserving all fixed steps. For any fixed K the total relative size of the parts beyond K tends to zero as K increases after the large-N limit. Use a number of parts tending to infinity sufficiently slowly in an infinite construction so their total relative size tends to the sum of their limiting sizes. The final remainder has no positive class by maximality, and is separated in measure from itself by §1.

At fixed $`b=b_i`$ there are $`o(N)`$ labels in the remainder satisfying (1) at b with any subpower bounds. Equivalently at any prescribed tolerance the bounds there can use some fixed positive power of H instead, leaving at most that tolerance times N labels. Otherwise let the exponent tend to zero slowly. The cross-pair argument of [Close §3](../poisson-rows/close.md#3-extracting-the-parts-with-short-relations) holds as well. Here are details. For a fixed outside w write $`b/a_w=c/d`$ in lowest terms. On the class write $`a_v=b n/e`$ with $`e\le H^{o(1)}, n\le NH^{o(1)}`$. Then $`(cn,de)\le e(n,d)`$. A height at most $`NH^{o(1)}`$ implies

```math
n/(n,d)\le NH^{o(1)}/c,\qquad d/(n,d)\le NH^{o(1)}.
```

If $`c>H^\eta`$ or $`d/c>NH^\eta`$ then $`n/(n,d)\le NH^{-\eta+o(1)}`$. The second case uses $`(n,d)\ge H^{\eta-o(1)}`$. By (2) at w there are subpower many choices of $`(n,d)\le H^{10}`$. For larger values note $`(n,d)\mid (a_v,a_w)`$, since $`e\mid b`$. These pairs already have negligible size by §1. Hence the class and remainder are separated in measure. Previous classes give the same conclusion using their own later remainders.

In particular distinct fixed steps have relative height at least $`H^\epsilon`$ for some fixed $`\epsilon>0`$, since otherwise they would give a single class on a subsequence. The full remainder outside all extracted classes is separated in measure from any list of the stated frequency size and multiplicity, by applying the same decomposition to their union. Indeed its intersection with each fixed positive class is negligible. This also follows directly from §1 by using the two orientations of a positive bipartite graph.

At each step b maximize the limiting size of a set $`T\subseteq A_i`$ on which $`e_v(b)\mid K`$ for a single $`K=H^{o(1)}`$. The remainder U in the class is diffuse, meaning no such K captures more than $`o(N)`$ of U, by adjoining any further common-divisor set and taking the lcm. On T put $`b_0=b/(b,K)`$. Then $`b_0\mid a_v`$ on T, $`b/b_0\le H^{o(1)}`$, and

```math
v/(G b_0)\le NH^{o(1)},\qquad
  \frac{G b_0}{(G b_0,v)}=d_v. \tag{5}
```

The last equality uses $`(a_v,d_v)=1`$. Thus T is an admissible restriction for [Descent (3)](descent.md#1-three-excesses).

## 3. Observed selections

In the mixed problem take the full affine presentation

```math
p(j)=p_0+\sum_{i=1}^r b_i j_i,\qquad |j_i|\le L_i
```

with the given growing lengths and rank, and a positive selection P. We may assume $`|P|\gg N`$ or the mixed excess is negligible by the pair cap. There is a common divisor $`J\mid G`$ of all coefficients with

```math
G/J\le H^{o(1)},\qquad
\max(|p_0|,\max_i|b_i|L_i)/J\le NH^{1+o(1)}. \tag{6}
```

Indeed on each axis a fiber has $`\gg L_i`$ selected indices. Two of them have bounded difference, so $`b_i/G`$ has subpower denominator by the hypotheses on the selected labels. Two others have difference $`\gg L_i`$, giving the asserted size bound before the subpower change. Use one selected point to bound the offset and take the lcm of the finitely many denominators, a divisor of G.

The same argument shows that if $`e_v(b)\le H^{o(1)}`$ on $`\gg N`$ selected labels, then all coefficients divided by $`Gb`$ have a common subpower denominator. Here $`v/(Gb)=a_v/(b d_v)`$ has subpower denominator at each of those labels. Consequently $`e_v(b)`$ divides one common subpower integer on all of P. If also $`a_v/b\le NH^{o(1)}`$ on the given positive portion then the corresponding length estimate holds on all of P, by the same extreme points in the fibers. Thus P either lies entirely on a common-divisor class or is separated in measure from itself. Its intersection with the diffuse remainder U at any fixed step is negligible. These conclusions need only one layer and a fixed sign, which may be changed together.

In applying the local hypothesis first use classes of W, and, if present, the step of P as one more fixed step. Identify the latter with a step of W whenever their reduced relative height is subpower. By subsequences its height against each of the other finitely many steps is at least a fixed positive power of H. A positive portion lying at both steps is impossible in this case. Indeed for frequencies $`a_v`$ in the overlap, $`a_v`$ is a multiple of each of the steps divided by one of subpower many subpower factors. Counting multiples of the resulting lcm through the smaller length bound gives $`o(N)`$ labels. Hence the cross-pair calculation of §2 applies in this situation as well.
