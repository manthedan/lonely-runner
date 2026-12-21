# Exchanging all agreements

[Results](README.md) · [Local laws](local.md)

## 1. The array and the full product

We prove (1)–(2) of [Theorem 2](README.md#2-lattices-of-agreements) for the full ordered pair measure. Use both $`|s|\le R`$ and $`|s|\le 2R`$, with $`R`$ arbitrary. In these finite measures two useful bounds hold.

* The finite displacement has density bounded by a constant for Haar probability, even given all the invariant lists. This is [the conditional pair bound](../prime-layers/change.md#1-pair-measure).
* The marginal of $`(\omega,j)`$ is absolutely continuous relative to ordinary component law times Haar probability. Indeed counts with first finite coordinate in any fixed clopen set on a time interval of length $`L`$, divided by $`L`$, tend in mean square to their constant rate by product factorial pairs. By ergodic decomposition the rates in almost all components agree with these rates simultaneously on a countable generating algebra. Thus first-point intensity has that product form. Adding a count of partners in a bounded gap window preserves absolute continuity.

Take integers $`H\to\infty`$, $`m=m(H)\to\infty`$ with $`m=o(H)`$. Put $`Y=\exp(e^m)`$, $`T=\exp(e^H)`$ and $`I_*=\{p:Y<p\le T\}`$.
Use the [two arrays and one-label primes](../phase-sequences/profiles.md#1-two-arrays) for this deterministic range. In their notation the invariant sublist $`I\subseteq I_*`$ omits reciprocal sum $`o(1)`$ uniformly. The one-label prime $`l_X(p)`$, with a failure value, satisfies

```math
l_{D_v X+b}(p)=l_X(p)\qquad(v\in\mathbb N,\ p\nmid v,\ b\in\mathbb Z).
\tag{5}
```

Take the sufficiently slow tolerances and cutoffs giving the comparisons in that result. Outside events of vanishing pair measure we have all of the following.

1. Every agreement in $`I_*`$ is in $`I`$ and has valuation one, by the two reciprocal estimates for omissions and prime squares.
2. $`\sum_{p\in I:\ l_X(p)\ne p}1/p=o(1)`$ by (13) there.
3. For $`p\in I`$ and $`d_1`$ a product of other primes in $`I`$, the local modules $`p d_1 K_\ell(X_{p d_1})`$ are contained in $`d_1 K_\ell(X_{d_1})`$ with equality except for index $`l_{X_p}(p)`$ at the place $`\ell=l_{X_p}(p)`$. Here $`X_n`$ is defined using the first label for any $`n`$. This uses the array starting at the restriction by all of $`I`$, and (5), since the restriction by $`p`$ alone is reached by an integral dilation prime to $`p`$ and an integral translation.

The last two assertions transfer by absolute continuity in $`(\omega,j)`$. All vanishing errors can use deterministic bounds decreasing sufficiently slowly.
Restrict initially **only** by item 1. Put

```math
d=\prod_{p\in I:\ p\mid a}p,\qquad
B=\{p\in I:l_{X_d}(p)\ne p\}.
```

On nonagreements (5) gives $`l_{X_d}(p)=l_X(p)`$. On agreements it gives $`l_{X_d}(p)=l_{X_p}(p)`$. Since the expected reciprocal sum of the agreements here is $`O_R(\sum_{p>Y}p^{-2})`$, item 2 gives

```math
\sum_{p\in B}1/p=o_{\Pr}(1). \tag{6}
```

No assertion about the unweighted number of agreements in $`B`$ has yet been used.

## 2. Replacement

With $`P`$ the power of two such that $`P\le d<2P`$, take $`\mathcal D`$ to be all squarefree products in this bin from $`I`$, including primes of $`B`$ on the same footing as the others. Choose $`q`$ uniformly from $`\mathcal D`$ and $`0\le b<q`$ uniformly, then apply (4), with $`0\le j_d<d`$. In the target, item 1 still holds and the product of the agreements in $`I`$ is exactly $`q`$. The component after removing these factors is the same at both ends, since subtracting $`b`$ and dividing by $`q`$ recovers $`X_d`$. In particular $`B`$ and $`\mathcal D`$ are unchanged without using items 2 or 3.
The target integral on $`|s'|\le R`$ starting from $`|s|\le2R`$ is **exactly** the pair integral there restricted by item 1. In fact for fixed choices the map is invertible and the first-point time factor $`q/d`$ converts weight $`1/(q|\mathcal D|)`$ to $`1/(d|\mathcal D|)`$. Summing over the reversed choices gives one, since $`1/2<q/d<2`$ makes every reversed branch available. This is the [product exchange argument](../phase-sequences/profiles.md#2-which-primes-can-be-moved) with the whole list in use.

For any desired small loss one can fix $`0<c<1<C`$ so that $`T^c\le d\le T^C`$ except on that loss for all sufficiently large $`H`$. Indeed no agreement above $`T^c`$ through $`T`$ costs $`O_R(c)`$ by Mertens' product, and $`\log d`$ has integral $`O_R(\log T)`$. In this range, [the replacement count (17)](../phase-sequences/profiles.md#3-enough-replacements) applied to $`I`$ gives

```math
|\mathcal D|\gg_{c,C} P/\log Y.
```

It requires only the uniform reciprocal estimate for $`I_*\setminus I`$.
The number of $`q\in\mathcal D`$ containing any prime of $`B`$ is at most

```math
O(P/\log P)+O\left(\frac{P}{\log Y}
  \sum_{p\in B}\frac1p\right).
```

The first term covers prime $`q`$. Otherwise, after removing $`p\in B`$ we count integers in $`(1,2P/p]`$ with all prime factors above $`Y`$. For an upper endpoint $`x<Y`$ the number is zero. For $`x\ge Y`$ it is $`O(x/\log Y)`$, as follows for example by the [elementary upper sieve](../phase-sequences/sieve.md#2-lattice-counts). Use primes up to $`Y^{1/40}`$ and divisors up to $`Y^{1/10}`$. The expected log divisor under normalized weights $`1/\varphi(s)`$ on all squarefree products of those primes is at most $`(\log Y)/40+O(1)`$. The retained sum of weights is therefore $`\gg\log Y`$. The quadratic majorant gives the stated bound, since the total rounding error using coefficients of magnitude $`\le d`$ at divisor $`d`$ is $`O(Y^{4/10})`$.

By (6) and $`\log Y=o(\log T)`$ this exceptional fraction tends to zero in probability in the indicated range. Since the fraction is at most one and the initial loss was arbitrary, the replacement identity proves that outside vanishing measure the **original** agreements in $`I`$ also avoid $`B`$.
## 3. An almost sure cutoff

Now item 3 gives (1) and (2) for all the agreements in $`I_*`$. At a given place where one prime changes the module, put that prime first, since each other prime gives equality there. An index $`p`$ at one finite place gives index $`p`$ on the rational lattice by the Chinese remainder theorem.

The failures in (1)–(2) are intrinsic, each detected by finitely many primes. If with positive measure there were failures arbitrarily far out, then for each fixed lower cutoff $`Y=\exp(e^m)`$ this positive mass could be recovered to within any prescribed loss using a sufficiently large finite upper cutoff $`T`$. Taking a sequence $`m\to\infty`$ and $`H`$ that large with $`H\ge m^2`$ contradicts the preceding conclusion. This proves the simultaneous almost sure statement. In particular we can use it also at every $`X_n`$ with $`n\mid a`$, by the fixed-branch transformation of pair measure and countability.
