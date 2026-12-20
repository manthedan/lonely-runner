# Removing the fixed power gap in energy

[Main results and proof index](README.md)

## 1. Two lists

We first strengthen [the swept-arc theorem](../swept-arcs/README.md#1-a-positive-miss-probability) in the range $`\mu\ge2.694`$. Keep all its assumptions except that we now allow $`G`$ to lie in a union of $`N^{o(1)}`$ sets of small additive growth as in [Theorem 2](README.md#2-weighted-triples). Then its conclusion still holds with the same constant $`10^{-16}`$.

Here are the changes to that proof.

* The mixed Fourier estimates in [Third moments §1](../color-prices/moments.md#1-mixed-fourier-terms) hold with the same changes of terminology, choosing one additive set per $`G`$ position. In fact [the additive list bounds](../additive-fibers/README.md#1-the-count) for $`\mu\ge2.70`$, including the case of a slower third list in their Theorem 2, hold for $`\mu\ge2.694`$. In [their proof](../additive-fibers/consequences.md#1-an-additive-list-in-one-position), at the point where the weights $`1/H`$ have been introduced, we have all the hypotheses of our Theorem 2 after changing the parameter to $`\max(N,|W\cup Z|)`$ as necessary. Indeed the pair gcds are subpower by [the restriction (5)](../additive-fibers/rows.md#1-extremal-exponents), the coefficients have the same positive exponent, and each fixed pair and opposite coefficient permits subpower many records. This contradicts Theorem 2 immediately. For two possibly different choices of additive sets, the zero multiplicity exponent case again uses just one choice in Theorem 2. The projection at positive multiplicity exponent and the case of height exponent zero are unchanged.

* For [the central scores](../color-prices/levels.md#4-central-scores) use the same conversion of (11) there to divisor bounds on the original coefficients in all three orientations. In a height band of positive limiting exponent with weight $`N^{2-o(1)}`$ and fixed maximal position, [the prime floor, Theorem 2](../prime-floor/README.md#1-statements) permits assuming all three absolute coefficient exponents equal that positive exponent. Indeed the weight of every fixed exponent defect saves a power. Take the defect slowly to zero. Apply our Theorem 2, a contradiction. The subpower arguments in that proof use only $`E(G)=o(N^3)`$, the caps and actual central scores with the same arc and speed bounds.
* The [nonzero-level sweep](../swept-arcs/levels.md) uses the inverse theorem on dense triples and $`E(G)=o(N^3)`$ without requiring any progression hypothesis. The moment inputs on $`W`$, the mesh and all the prices are unchanged.

## 2. A finite tolerance

Fix a sequence as in [Theorem 3](README.md#3-application-to-uncovered-measure). For each fixed $`\kappa>0`$ there exists $`\eta>0`$ such that on all sufficiently large members of this sequence the following holds simultaneously for every choice of disjoint sublists $`G,W`$. Suppose

```math
E(W)\le N^{3-\kappa},\qquad
G\subset\bigcup_{j=1}^{\lfloor N^\eta\rfloor} Z_j,\qquad
|k(Z_j\cup(-Z_j)\cup\{0\})|\le N^{1+\eta}
  \quad(1\le k\le 1/\eta).
```

Then the miss probability on $`G\cup W`$ is greater than $`10^{-16}`$. Otherwise take failures with $`\eta`$ tending to zero and apply §1 on the resulting subsequence. The bound $`E(G)=o(N^3)`$ follows by monotonicity.

## 3. Successive removals

There is an absolute constant $`C`$ with the following property for every fixed $`\kappa>0`$ and sufficiently large $`N`$. If $`|R|\le N`$ and $`E(R)>N^{3-\kappa}`$, we may extract $`B\subset R`$ with

```math
|B|\ge N^{1-C\kappa},\qquad
|k(B\cup(-B)\cup\{0\})|\le N^{1+Ck\kappa}
  \quad(k\ge1).
```

Indeed the pairs in $`R^2`$ whose sum has at least $`N^{1-\kappa}/2`$ representations contribute at least $`N^{3-\kappa}/2`$ to energy. There are thus at least $`N^{2-\kappa}/2`$ such pairs, giving at most $`2N^{1+\kappa}`$ sums. Use the [graph argument (25)](../short-span/dilate.md#7-a-large-dilate) with $`M=\lceil2N^{1+\kappa}\rceil`$ to obtain $`B`$ of size at least $`N^{1-O(\kappa)}`$ with $`|B-B|\le N^{1+O(\kappa)}`$. The third additive fact there gives the claimed bounds after summing over choices of signs and zeros.

Take an integer $`m>10^{18}(1+2K)`$. Choose constants $`\kappa_1>\cdots>\kappa_m>0`$ in that order, starting with $`\kappa_1=1/2`$. After each choice take $`\eta_i\le1`$ as in §2 for $`\kappa_i`$ and require

```math
2C\kappa_{i+1}<\min_{j\le i}\eta_j^2.
```

Now perform the removals in **reverse** order $`m,m-1,\ldots,1`$. Starting with $`R=V`$, at stage $`j`$ repeatedly remove such a $`B`$ with $`\kappa=\kappa_j`$ until $`E(R)\le N^{3-\kappa_j}`$. Each stage removes at most $`N^{C\kappa_j}`$ sets.

Some stage $`i`$ removes at most $`N/m`$ labels in total. Let $`W`$ be the remainder immediately after stage $`i`$, and $`G`$ the union of all sets removed at stages $`j>i`$. Those sets meet the growth and number bounds of §2 with tolerance $`\eta_i`$, since $`m`$ is fixed. The miss on $`G\cup W`$ therefore exceeds $`10^{-16}`$. The stage $`i`$ labels cover at most $`2K/m<10^{-18}`$ by a union bound. This proves Theorem 3.
