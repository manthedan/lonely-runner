# Pairwise nonconcentration in low-rank progressions

[Main results and proof index](README.md)

This is independent of the prime theorem. It uses only one opposite divisor estimate.

Let $`V`$ be a list of at most $`N`$ distinct positive integers. On some ordered triples $`x,y,z`$ choose primitive relations

```math
ax+by+cz=0,\qquad abc\ne0,\qquad h=\max(|a|,|b|,|c|),\quad D=\frac{\max(x,y,z)}{\gcd(x,y,z)}.
```

Assume $`h\le N^C,\ |c|=h N^{o(1)}`$ in both directions, $`h\ge N^\kappa`$ for fixed $`\kappa>0`$, and nonnegative weights satisfying

```math
\sum_{z:\ n\mid c}w(x,y,z)\le N^{o(1)}/n
```

for every fixed pair $`x,y`$ and positive integer $`n`$. No bound on the other two pair loads, no energy hypothesis, and no shortest-relation hypothesis is needed.

Fix $`d\ge3`$. At every $`x,y`$, prescribe a list of at most $`N^{o(1)}`$ progressions containing them of the form

```math
\mathcal P=\{g\cdot U: U\in\mathbb Z^d,\ |U_j|\le L_j\},\qquad
B=\prod_{j=1}^d L_j,\qquad 1\le L_j\le N^C,
```

with arbitrary integer $`g\ne0`$. The progressions may depend on the pair and need not be proper. Rational $`g`$ also works, by clearing denominators. Translated progressions of rank at most $`d-1`$ are allowed by taking one coordinate constant in the representations that are used and assigning it bound one.

**Theorem.** At **each** fixed pair, the weight of all completions $`z`$ lying in any listed progression for which

```math
D>N^\delta h^{d-2}B \tag{1}
```

is at most $`N^{-\min(\delta,\kappa)+o(1)}`$, for every fixed $`\delta>0`$.

In particular at the heights $`\mu=\log_N D>5/2+\delta`$, $`h\le N^{1+o(1)}`$, any such list of translated rank-two progressions with $`B\le N^{3/2}`$ captures only power-saving weight. More generally the excluded range in this case extends to $`B\le N^{\mu-\alpha-\epsilon}`$ for every fixed $`\epsilon>0`$, with $`\alpha=\log_N h`$. This also excludes rank-three progressions centered at zero in the same range. We mean the products of side bounds throughout, even if there are collisions in the progression. If $`h`$ has exponent below $`\mu/3`$, even a rank-four progression centered at zero of volume parameter $`h N^{o(1)}`$ lies in the excluded range, provided the exponent gap is fixed.

## 1. Short kernel vectors

Fix one progression and representations $`X,Y`$ of $`x,y`$. Use a dyadic band $`H\le h<2H`$. For each completion take any representation $`Z`$. Then

```math
K=aX+bY+cZ\in\mathbb Z^d,\quad g\cdot K=0,\quad |K_j|\le6H L_j.
```

Let $`\mathcal K`$ contain **all** integral vectors with this last equation and these bounds, including zero. Let $`W`$ be their rational span, of dimension $`r\le d-1`$, and fix $`r`$ independent members $`K_1,\dots,K_r`$.

Here is the determinant observation we need. Let $`U`$ be any rational subspace of $`\ker(g)`$ spanned by $`s\le d-2`$ independent members of $`\mathcal K`$, known at the pair. Restrict to completions satisfying $`K\in U`$.

* Suppose $`X,Y`$ are independent modulo $`U`$. Choose a nonzero $`(s+2)`$-row minor $`T`$ of the columns comprising the chosen basis of $`U`$, followed by $`X,Y`$. By the coordinate relation, $`c\mid bT`$ and $`c\mid aT`$, by replacing one or the other of $`X,Y`$ in that minor. Thus $`c\mid T`$ by primitivity. Since $`0<|T|\ll_d H^s B`$, the divisor bound and opposite cap give total weight at most $`N^{o(1)}/H`$ for these completions.
* Suppose $`X,Y`$ are dependent modulo $`U`$. Then the images of $`X,Y,Z`$ are on one line, since $`c\ne0`$. None vanishes there since $`g`$ annihilates $`U`$ and the speeds are positive. Choose an $`(s+1)`$-row minor $`T_X\ne0`$ of the basis and $`X`$, and use the same rows for $`T_Y,T_Z`$. The triples $`(T_X,T_Y,T_Z)`$ and $`(x,y,z)`$ are rationally proportional, since both linear forms on that line are nonzero. Therefore $`D\le\max(|T_X|,|T_Y|,|T_Z|)\ll_d H^s B`$. This contradicts (1) for large $`N`$.

If $`r\le d-2`$, take $`U=W`$ to finish this band. Otherwise apply the observation separately with $`U=\mathbb Q K`$ for each $`K\in\mathcal K`$, using $`U=0`$ for the zero vector. This is where $`d\ge3`$ is needed.

## 2. Counting in full span

Divide $`g`$ by the gcd of all its entries to obtain a primitive integer vector $`g'`$ with the same kernel. Then $`g'\cdot X,g'\cdot Y,g'\cdot Z`$ are integer representatives proportional to the speeds. In particular, choosing $`j`$ to maximize $`|g'_j|L_j`$, we have

```math
D\le d|g'_j|L_j.
```

Project the integral kernel to the coordinates other than $`j`$. This projection is injective and its image $`\Lambda`$ has index $`|g'_j|`$ in $`\mathbb Z^{d-1}`$, since

```math
\sum_{i\ne j}g'_i u_i\equiv0\pmod{|g'_j|}
```

is a single surjective congruence to that cyclic group.

The projected $`d-1`$ independent vectors $`K_i`$ generate a full sublattice $`\Lambda_0\subseteq\Lambda`$. In any one coset of $`\Lambda_0`$, the parallelepipeds spanned by those vectors based at the projected points of $`\mathcal K`$ have disjoint interiors. Their union lies in a box with side lengths $`O_d(H L_i)`$ for $`i\ne j`$. Dividing by the parallelepiped volume $`\det(\Lambda_0)`$ and summing over $`\det(\Lambda_0)/|g'_j|`$ cosets gives

```math
|\mathcal K|\ll_d \frac{H^{d-1}B}{|g'_j|L_j}\ll_d \frac{H^{d-1}B}{D}.
```

If there is even one completion satisfying (1), use its $`D`$ here to obtain $`|\mathcal K|\ll_d H N^{-\delta}`$. The determinant observation applied to each $`K`$ now costs at most $`N^{-\delta+o(1)}`$ weight at this pair. Sum over bands and the prescribed lists to conclude.

## 3. Conditioning on a divisor improves the higher-rank threshold

Let $`n`$ range over positive integers. We now allow the list of progressions at each $`x,y`$ to depend also on $`n`$. Fix $`\epsilon,\delta>0`$. For each pair restrict to completions admitting any $`n`$ with

```math
n\mid c,\qquad n\le h N^{-\epsilon},\qquad (n,x,y)\le N^{o(1)}
```

where the last subpower cutoff is uniform. As before the progressions must contain $`x,y`$ and have rank $`d\ge3`$.

**Conditional theorem.** The total weight at the fixed pair admitting such an $`n`$ with $`z`$ in a corresponding progression and

```math
D>N^\delta \frac{h^{d-2}B}{n^{d-3}} \tag{2}
```

is at most $`N^{-\min(\epsilon,\delta)+o(1)}`$.

We give the changes to the proof. Fix $`H`$ as before, then $`n`$ and a progression. Set $`u=(n,x,y)`$, $`m=n/u`$. Now use for $`\mathcal K`$ the kernel vectors in the same box which also reduce modulo $`m`$ to the cyclic subgroup generated by

```math
(y/u)X-(x/u)Y.
```

Indeed $`a(x/u)+b(y/u)\equiv0\pmod m`$, while $`(x/u,y/u,m)=1`$. The kernel of this row modulo $`m`$ is generated by $`(y/u,-x/u)`$, by Bézout. Since $`n\mid c`$, every admissible $`K`$ is accounted for.

Every minor using $`s\ge1`$ columns from $`\mathcal K`$ is divisible by $`m^{s-1}`$. Expand each such column as a multiple of the same vector plus $`m`$ times an integral vector. Two or more copies of the common vector make the term vanish. Therefore in the dependent case of the determinant observation of §1, divide $`T_X,T_Y,T_Z`$ by this power to obtain

```math
D\ll_d \frac{H^s B}{m^{s-1}}
  \le N^{o(1)}\frac{h^{d-2} B}{n^{d-3}}
  \qquad (1\le s\le d-2).
```

For $`s=0`$ use $`D\ll_d B`$. Thus dependence is again impossible, and any single subspace as in that observation costs only $`N^{o(1)}/H`$.

In full span, the primitive integral kernel has rank $`d-1`$, and its reduction modulo $`m`$ has cardinality $`m^{d-1}`$. For instance a primitive integer row extends to a unimodular basis by the Euclidean algorithm, in which the kernel is a coordinate hyperplane. Restricting the reduction to the displayed cyclic group, of order at most $`m`$, therefore incurs index at least $`m^{d-2}`$. The same index holds after the injective projection of §2. The packing argument gives

```math
|\mathcal K|\ll_d
  \frac{H^{d-1} B}{m^{d-2}D}\le N^{-\delta+o(1)} H/n
```

when a relevant completion exists. The full-span case thus costs $`N^{-\delta+o(1)}/n`$ at this $`n`$. The deficient-span case costs $`N^{o(1)}/H`$ here, and $`n\le2H N^{-\epsilon}`$. Summing both over $`n`$, the lists of progressions and the dyadic ranges proves the conditional theorem.

## 4. Progressions for the third label alone

At every $`x,y,n`$ one can prescribe a list of arbitrary **translated** rank $`r`$ progressions for $`z`$, with volume parameter $`B`$. Append three coordinates of bounds one with generators $`x,y`$ and the translation, and apply §3 at $`d=r+3`$. Neither $`x`$ nor $`y`$ has to lie in the original progression. Thus the threshold is

```math
D>N^\delta h(h/n)^r B. \tag{3}
```

For the notation of [the prime theorem](main.md), let $`\mu>5/2+\delta_0`$ with fixed $`\delta_0>0`$. For triples with $`\gamma_c=\log_N s_c`$ bounded away from zero, set $`n=p_c`$, which is coprime to $`x,y`$ after the usual negligible deletions on the polynomial normalization. Since $`h/p_c=N^{\gamma_c+o(1)}`$, apply (3) with margin $`\delta/2`$ for any fixed $`\delta>0`$. Thus even after prescribing the opposite prime one can exclude every listed progression for $`z`$ with

```math
\log_N B < \mu-\alpha-r\gamma_c-\delta.
```

For $`r=1`$ this includes arbitrary intervals or arithmetic progressions of length $`N`$ on taking $`0<\delta<2\delta_0`$, since $`\mu>5/2+\delta_0,\ \alpha\le1+o(1),\ \gamma_c\le L+o(1)<1/2-\delta_0+o(1)`$.

The packing estimates also control a single such progression without summing over divisors. In a limiting band with parameters $`\mu,\alpha,\gamma_c`$ and $`\log_N B=b`$, let $`b<\mu-\alpha-r\gamma_c`$. At fixed $`x,y,p_c`$ the weight it carries is at most

```math
N^{-\alpha+o(1)}\left(1+N^{\alpha+(r+1)\gamma_c+b-\mu}\right)
```

by the two span cases of §3. In particular it costs only $`N^{-\alpha+o(1)}`$ if $`b\le \mu-\alpha-(r+1)\gamma_c`$.

For $`\gamma_c=0`$ in a limiting band the single-setting bound $`N^{-\alpha+o(1)}`$ holds for arbitrary $`B`$ by the original opposite divisor estimate at $`n=p_c`$. The saving after summing over primes in this argument requires $`\gamma_c`$ bounded away from zero.

Coprimality here is asserted on the polynomial normalization only. To pull back a progression on restoring a common factor, divide all its generators and its translation by that factor and use the rational-generator form, keeping the speeds in the conditioning formulas on the polynomial normalization.
