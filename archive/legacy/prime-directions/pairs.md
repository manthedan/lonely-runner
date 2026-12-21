# The cost of many nearby physical coordinates

[Overview](README.md) · [Lattice data](data.md)

## 1. A probability bound

Use any selected color in [the restricted laws](data.md). We use a fixed bound $`D_0\ge1`$ on the auxiliary real coordinates. Give an ordinary vector $`v^{\mathsf T}g`$ physical coordinates $`L(v),\lambda(v)`$, and real auxiliary vector $`\rho_\infty v`$. We use the sup norm on real coordinates.

**Lemma 1.** There is an integer $`J`$ depending on the fixed restriction, the color and $`D_0`$ such that, for $`X>0`$ and integer $`m\ge1`$,

```math
\begin{split}
\mathbb P\big(&\text{there are at least }J\text{ distinct ordinary vectors with}\\
&\|\rho_\infty v\|\le D_0,\quad |L(v)|\le X,\qquad
\lambda(v)\in mK\big)
  \ll_{D_0} X/m.
\end{split} \tag{6}
```

The implicit constant may also use the fixed restriction and color. In fact the same bound holds when the last test requires just that the physical finite coordinates of these vectors agree modulo $`m`$ with one another.

To prove this, work in a single component supporting $`J`$ such vectors $`v_j`$. Then $`v_j\in D_U\subset D`$, and $`P(v_j)\in C B`$ for a fixed $`C`$ by the lower bound on the inradius. In the color sample on $`[0,T]`$ one may keep a subset of expected size $`\ge cT/3`$ for sufficiently large $`T`$, whose displacements from a common reference point lie in $`H`$.
Indeed choose a reference minimizing omissions, using the empty subset if the window is empty. If the window count exceeds $`cT/2`$, the number omitted is at most $`2/(cT)`$ times the number of ordered pairs with difference outside $`H`$. By [the large-window estimate](../prime-lattices/support.md#1-a-limiting-distribution-preserved-by-projection) this has expected upper limit at most $`2c\zeta<c/2`$ after division by $`T`$. The complementary event has probability tending to zero by ergodicity and costs at most $`cT/2`$ there.

Translate these retained displacements by each of the $`J`$ vectors. All resulting points lie in $`D`$, have real coordinate in an interval of length $`T+2X`$ and projection $`P`$ in $`(1+C) B`$. The number of distinct possibilities is at most

```math
(T+2X+O_\xi(1))(n+1+C)^{n-1}M.
```

This is the [fundamental-cell count](../prime-lattices/coverage.md#1-a-single-marked-component) obtained by choosing $`n`$ independent vectors of $`H`$ and summing over cosets of their lattice. Choose $`J`$ large enough, using just fixed bounds, so that the expected number of coincidences of two distinct translated copies is at least $`T`$ for all sufficiently large $`T`$. Indeed the excess of total count over the number of possibilities already gives this many coincidences in expectation.

Every coincidence gives two different original points with real gap at most $`2X`$ in absolute value and agreement of their finite marks modulo $`m`$. Each ordered pair accounts for at most $`J^2`$ coincidences. Thus in this component the expected number of these pairs per unit root time is at least $`J^{-2}`$ by stationarity.
Integrated over components, the same count per unit time is at most a fixed constant times $`4X c^2/m`$ by the product law before restriction. This proves (6).

In particular the event that some nonzero ordinary vector has every real coordinate at most $`\epsilon`$ in absolute value has probability $`O(\epsilon)`$. Use $`0,1,\ldots,J-1`$ multiples of the vector with $`D_0=1`$, $`X=J\epsilon`$ and $`m=1`$, first for $`\epsilon\le 1/J`$.

## 2. A finite set of places

Take a finite set $`S`$ of places including infinity and at least two primes including 2. Write $`S_f=S\setminus\{\infty\}`$,

```math
G_S=\prod_{v\in S}SL_r(\mathbb Q_v),\qquad
\Delta_S=SL_r(\mathbb Z[S_f^{-1}]),\qquad X_S=\Delta_S\backslash G_S.
```

Push the law to $`X_S`$ by using representatives integral away from $`S`$. This is well defined since a change between two such representatives lies in $`\Delta_S`$. We can always use the original representative integral at every finite place. The ordinary vectors can still be read off on $`X_S`$. They are rows of the $`\mathbb Z[S_f^{-1}]`$-module with all finite coordinates in $`S`$ integral. At places outside $`S`$ integrality is then automatic.

Average independently for each marginal at each $`p\in S_f`$ by right translation by $`a_r(z_p)`$ with $`z_p`$ Haar on $`\mathbb Z_p^*`$. Write $`\mu_S`$ for such a marginal. It is invariant under the group $`A`$ of elements

```math
b(t)=\left(a_r(t)_\infty,(a_r(p^{k_p}))_{p\in S_f}\right),\qquad
t=\prod_{p\in S_f}p^{k_p},\quad k_p\in\mathbb Z,
```

since dropping the other unit factors at each finite place is allowed after averaging. For the joint law the corresponding simultaneous action uses $`b_i(t^{R/r_i})`$. All ordinary-vector events in (6) with $`m`$ supported in $`S_f`$ are preserved by the averaging. The ordinary real lattice law $`\mu_\infty`$ on $`SL_r(\mathbb Z)\backslash SL_r(\mathbb R)`$ is also unchanged.

## 3. Rational obstructions

We can choose $`S`$ sufficiently large and make one further invariant restriction of positive probability, before any of the projections and averaging in §2, to ensure the following two properties for each marginal. Write $`e_1`$ for the first coordinate column and $`u^{\mathsf T}=e_1^{\mathsf T}g_\infty^{-1}`$ as in [the lattice construction](data.md#2-real-and-finite-coordinates).

* The physical map $`v\mapsto (v^{\mathsf T} g_w e_1)_{w\in S}`$ is injective on $`\mathbb Q^r`$.
* Put $`W_u=\sum_i\mathbb Q u_i`$ and $`F_u=\{z\in\mathbb R:zW_u\subseteq W_u\}`$. Each subfield $`F\ne\mathbb Q`$ of $`F_u`$ has a prime $`\ell\in S`$ admitting no embedding $`F\to\mathbb Q_\ell`$.

Indeed the first property is true with all places by the embedding of $`V`$. The kernels for increasing finite sets form a decreasing sequence of rational subspaces with intersection zero, so eventually equal zero. The algebra $`F_u`$ is a number field of degree at most $`r`$ since it is an integral domain and maps injectively into $`W_u`$ by evaluation at a nonzero element. It has only finitely many subfields by passing to a finite Galois closure. For any number field $`F\ne\mathbb Q`$ there is a set of primes $`\ell`$ of positive natural density among primes with no degree-one prime of $`F`$ above $`\ell`$. Indeed in the transitive action of the Galois group on the embeddings the mean number of fixed points is one and the identity fixes more than one. Apply the [Chebotarev density theorem](https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3) to an element fixing none, discarding ramified primes. This also gives $`\gg Q/\log Q`$ such primes in $`[Q,2Q]`$ for all sufficiently large $`Q`$.

These properties are unchanged under (5), which changes the rational coordinates by a rational basis change and scalings. They are measurable using rational combinations and the countably many number fields in $`\mathbb R`$. Thus a fixed finite $`S`$ suffices on a restriction as claimed. Both properties and the rational independence of the entries of $`u`$ hold on $`\mu_S`$ almost surely since the extra unit factors preserve them.

**Lemma 2.** For $`\mu_S`$-almost every $`\Delta_S g`$ there is no nonzero proper rational row subspace $`W\subset\mathbb Q^r`$ such that all its local images $`W_{\mathbb Q_v}g_v`$ are invariant under $`b(t)_v`$ for all $`t`$ above.

Indeed such a local image splits into subspaces of the physical axis and the auxiliary hyperplane by the two distinct eigenvalues. At infinity it must lie in the auxiliary hyperplane, since containment of the physical axis would give $`u^{\mathsf T}\in W_\mathbb R`$. Write $`d=\dim W`$. If the image at $`p\in S_f`$ contains the physical axis, take the exterior product of a rational basis of $`W`$ cleared to integral coordinates. For this nonzero exterior vector, after applying $`g b(p)^j`$ the product of its local norms is multiplied relative to $`g`$ by

```math
p^{-dj}p^{-(r-d)j}=p^{-rj}.
```

This is impossible for a recurrent point of $`b(p)`$. On any compact subset of $`X_S`$ the product is bounded below uniformly over all nonzero $`S`$-integral exterior vectors. To see this, lift the compact set into a compact set of representatives, use bounded inverse matrices on the exterior power and apply the product formula to any one nonzero entry. A change of representative preserves the set of vectors. Poincaré recurrence on a countable compact exhaustion supplies the needed recurrence simultaneously for these finitely many primes. Thus all images lie in the auxiliary hyperplanes, contradicting the injectivity already proved.
