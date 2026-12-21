# Separating the prime factors

[Main results and proof index](README.md)

All weights are again in the [original normalization](congruences.md). We start with at least $`N^2B^{-40}`$ weight in the [common coordinates](coordinates.md). The preliminary deletions in §§1–3 together cost $`o(N^2 B^{-100})`$. Write $`X_i=X_{I_i}`$, $`Q_i=Q_{I_i}`$ at label $`x_i`$. Thus $`V_i=d_i X_i/(b_i Q_i)`$. Keep the notation $`s_i(p),k_i(p),C_i`$ of [the vector congruence](congruences.md#2-vector-identities).

## 1. Prime supports

Discard labels with first coordinate zero. There are at most

```math
\frac{n\exp(T^{30})}{L_1}\exp(T^{14})\,m e^{6J}
```

in each position by counting rational vectors for the centers, each of which determines the center. This costs negligible weight, since $`L_1\ge\exp(T^{100})`$ and a label costs at most $`N`$. The remaining two vectors $`X_i,X_j`$ on a participating pair have a nonzero minor involving coordinate one. Otherwise their ratio uses first coordinates of size at most $`n\exp(T^{30})`$. Including $`Q_i,Q_j,b_i,b_j,d_i,d_j`$ in the ratio of actual speeds gives reduced height at most $`N^{1+o(1)}`$, contrary to the hypothesis.

Attach to a label the nonzero integer

```math
P_i=b_i d_i Q_i |(X_i)_1|.
```

Its prime support includes every prime at which $`s_i(p)\ne0`$. Put $`Z=\exp(T^{32})`$.

In upper bounds we can enumerate labels by taking the full box for $`X_i`$, with first coordinate nonzero, all $`Q_i\le\exp(T^{14})`$, all $`b_i\le m e^{6J}`$ and all $`d_i\le e^J`$. The data determine the speed and the product of these ranges is at most $`N\exp(T^{31})`$. For every prime $`p>Z`$, only $`b_i`$ and $`|(X_i)_1|`$ can contain $`p`$. Each divisibility restriction on one of these variables cuts the product count by at least a factor $`p`$. Consequently we may exclude

* any label where these two variables have a common prime greater than $`Z`$,
* any pair sharing such a prime between the two attached integers.

The normalized costs after division by $`N^2`$ are $`O(\exp(2T^{31})\sum_{a>Z}a^{-2})`$, using the pair bound for the second deletion and the individual bound for the first.

Write $`b_{\le Z}`$ for the factor of $`b`$ supported on primes up to $`Z`$. We may assume

```math
\log (P_i)_{\le Z}\le T^{65},\qquad \log (b_i)_{\le Z}\le T^{36}.
\tag{2}
```

Indeed for a uniform integer $`b`$ in any initial interval and $`\sigma=T^{-32}`$,

```math
\mathbb E (b_{\le Z})^\sigma
  \le\prod_{p\le Z}(1-p^{-1+\sigma})^{-1}
  \le \exp(O(\log T)).
```

Sum over possible divisors and use $`p^\sigma\le e`$ together with the reciprocal-prime estimate.
For the first bound apply this to $`b_i`$ and $`|(X_i)_1|`$ in the product count. The other two factors together have logarithm at most $`2T^{14}`$, so Markov gives a negligible loss. For the second, work separately in each group and enumerate only $`b_i,d_i`$. The range product is at most $`m_i\exp(13J)`$ by [the size restrictions](classes.md#2-finding-the-scale). Markov again suffices since $`T^4\gg J`$.

Let $`\mathcal P`$ consist of all primes $`\le T^{200}`$ and the primes $`\le Z`$ occurring in $`P_i`$ for at least $`N/T^{80}`$ labels in at least one role. The latter number at most $`O(T^{145})`$ by (2). Thus $`|\mathcal P|\le T^{201}`$. Delete pairs sharing any prime outside $`\mathcal P`$. For primes $`\le Z`$ each label has $`O(T^{65})`$ candidates in its support and fewer than $`N/T^{80}`$ partners per prime. Larger primes were handled above.

## 2. The three factors

Put

```math
D_i=\prod_{p\notin\mathcal P}p^{(-s_i(p))_+},\qquad
U_i=\prod_{p\in\mathcal P}p^{k_i(p)},\qquad
|a_i|=D_i U_i C_i.
```

Indeed, at any prime outside $`\mathcal P`$, at most one of the three $`s_i`$ is nonzero. Then $`k_i=(-s_i)_+`$. In particular $`D_i`$ is a function of the single speed in its role.

At $`p>Z`$, the factor of $`D_i`$ agrees with that of $`b_i`$, because $`d_i,Q_i`$ are smaller than $`p`$ and $`p`$ cannot divide both $`b_i`$ and $`(X_i)_1`$. Always $`D_i\mid b_i Q_i`$. Therefore (2) gives

```math
|\log(D_i/m)|\le T^{38},\qquad |a_i|/D_i\le\exp(T^{39}).
\tag{3}
```

## 3. Bounding the remaining factor

The part of $`C_i`$ supported on $`\mathcal P`$ has logarithm at most $`T^{1/10}`$ apart from negligible weight. In fact by [the congruence bound (1)](congruences.md#2-vector-identities), at each opposite pair the discarded weight is at most

```math
\exp(-\sigma T^{1/10})\prod_{p\in\mathcal P}(1-p^{-1+\sigma})^{-1}
```

with $`\sigma=1/(201\log T)`$. The logarithm of the product is $`O(\log\log T)`$ by using the prime estimate up to $`T^{201}`$ and counting at most $`T^{201}`$ further factors.

Denote the rest of $`C_i`$ by $`r_i`$. It divides every minor of the other two integral vectors $`d_j X_j,d_l X_l`$. To see this write $`V_i=Y_i/e_i`$ with integer vector and least denominator and similarly at $`j,l`$. Crossing the equation with each of $`Y_j,Y_l`$ shows that $`a_i`$ divides both $`a_j e_i`$ and $`a_l e_i`$ times a given minor of $`Y_j,Y_l`$. Thus the minor is divisible by $`|a_i|/\gcd(a_i,e_i)`$.
Outside $`\mathcal P`$ we have $`v_p(e_i)=k_i(p)`$. This proves the assertion since $`Y_j,Y_l`$ divide the corresponding integral vectors by scalar integer factors.

We give the parameters in the [minor count](../local-coordinates/denominators.md#1-factors-absent-from-the-denominator). For $`s\le L_1`$, the number of pairs with a specified nonzero minor involving coordinate one divisible by $`s`$ is at most

```math
N^2\exp(T^{32})\frac{\tau(s)}s.
```

Use the product enumeration in §1. At fixed $`d_j,d_l`$ test divisibility on the original box by $`s/\gcd(s,d_jd_l)`$ and allow a factor $`d_jd_l\le e^{2J}`$. As in that count, for nonzero minor one of the two other coordinate entries is nonzero. The average of its gcd with this modulus, restricted to nonzero entries, is at most $`\tau(s)`$ by counting multiples. Complete residues in the two first coordinates give the result.

At any fixed pair suppose the weight with $`D<r_i\le2D`$ exceeds $`T^{-100}`$, where $`e^{T^{1/10}}/2\le D\le\exp(T^{39})`$. By (1) for $`C_i`$ there are at least $`DT^{-100}`$ distinct such divisors of a fixed nonzero minor. Form ordered tuples of $`k=\lceil T^{40}\rceil`$ of them. Their least common multiple is at most $`(2D)^k\le\exp(T^{81})<L_1`$.

Each such least common multiple has at most $`D^{1-\eta/2}`$ divisors up to $`2D`$ for $`\eta=1/4000`$. Bound the count by $`(2D)^{1-\eta}`$ times the product of $`(1-p^{-1+\eta})^{-1}`$ over its prime factors. The logarithm of the product is $`O_\eta(T^{81\eta})=o(\log D)`$ by summing over the smallest $`O(T^{81})`$ integers. Thus at least $`D^{k\eta/3}`$ distinct least common multiples divide the minor. Summing the pair bound for minors over $`s\le(2D)^k`$ and at most $`T^{10}`$ coordinate choices, using $`\sum_{s\le U}\tau(s)/s\le (1+\log U)^2`$, bounds the number of these pairs by $`N^2\exp(-T^{36})`$. Each costs at most one.

Summing the exceptional pairs and the $`T^{-100}`$ allowances per pair over $`O(T^{39})`$ dyadic bands and all roles gives

```math
C_i\le\exp(2T^{1/10})
```

on the remaining triples, including the earlier part on $`\mathcal P`$.

## 4. Passing to the entropy estimate

On the current family and for each role, use the original slope $`a_j/a_l`$ at the pair of original labels $`x_j,x_l`$. Call it light there if its weight is at most $`T^{-500}`$. Keep one of the eight patterns of light and other slopes, retaining at least one eighth of the weight. At any pair at most $`T^{500}`$ slopes can be nonlight. On those edges we may further require $`U_i\le\exp(2T^{1/10})`$ for the opposite role. In fact $`U_i\mid a_i`$ and this time [the fixed-slope estimate](congruences.md#1-residues-of-the-numerators) gives the same bound as in §3 for the part on $`\mathcal P`$, summed over at most $`T^{500}`$ slopes. The loss remains negligible.

Apply the [entropy lemma](entropy.md) with the light positions as $`I`$ and $`R_i=C_i`$. Its size bounds follow from (3) here and [the group selection](classes.md#2-finding-the-scale). We have retained at least $`N^2 B^{-50}`$ weight. Hence we can keep at least $`N^2 B^{-51}`$ with

```math
D_i\mid a_i,\qquad 0\le\log(h/D_i)\le T^{.15}
  \quad(i=1,2,3). \tag{4}
```

Recall that each $`D_i`$ depends on just its own label. The [final argument](regrouping.md) uses exactly this information.
