# Third moments involving the list with a power saving

[Main results and proof index](README.md)

Use the [list assumptions](README.md#1-statement). We work with indicators of bounded unions of arcs of length at most $`N^{-1+o(1)}`$ uniformly, with sums of measures over a list bounded. Tests on the same list can vary by label.

## 1. Mixed Fourier terms

In a triple with at least one label from each of $`G,W`$, require distinct labels and use zero-mean test functions, one at each label, evaluated at $`vt`$. Allow bounded changes to individual Fourier multipliers. The sum of the triple integrals is $`o(1)`$, even after absolute values on individual Fourier terms. We can also impose any joint restriction on the labels.

For a single progression containing $`G`$ this is [the interval consequence](../additive-fibers/consequences.md#3-interval-counts). We justify the extension to the union stated here. The proof there using the absolute tail bound reduces the question to excluding families of

```math
N^{2+h+o(1)}\ \text{records}\quad
ax+by+cz=0,\quad abc\ne0,\qquad M=\max(|a|,|b|,|c|)=N^{h+o(1)},
  \qquad 0\le h\le1. \tag{6}
```

Indeed the [raw count](../raw-relations/README.md#1-statements) holds on $`V`$, including all multiples. We can fix one progression per $`G`$ position in (6) at subpower cost. With only one such position [the power saving](../additive-fibers/README.md#1-the-count) excludes (6). With two, say $`x,y\in G`$ and $`z\in W`$, divide out common factors as in the [two-position proof](../additive-fibers/consequences.md#2-an-additive-list-in-two-positions), adjusting $`h`$. For clarity, if the content has exponent $`f`$ in a dyadic range preserving (6), division loses at most $`f`$ in count exponent and the raw count gives equality in exponent at $`h-f`$. At exponent zero use exactly the Cauchy bound there, $`\sqrt N(E(G)E(W))^{1/4}`$ per fixed equation.

At positive exponent the three regular row multiplicities have the same exponent. In the zero multiplicity exponent case fix $`x,z`$ and vary $`y`$. The [modular fraction argument](../additive-fibers/consequences.md#1-an-additive-list-in-one-position) needs just the single progression containing the $`y`$ labels. In the positive case pair at fixed $`x,y,c`$ and eliminate $`y`$, as in the two-position proof. This gives (6) on $`x,z_1,z_2`$, where $`x`$ is on a single progression and $`z_i\in W`$, already impossible. Thus the proof applies also when the two progression choices differ.

With exactly two distinct labels, any product of three such centered terms giving positive degrees to both labels has negligible total integral in the same absolute sense by [the two-label bound](../spectral-cover/tails.md#3-exactly-two-labels). Two centered terms at distinct labels have total absolute integral after summing Fourier modes $`o(1)`$ as well. Indeed for labels $`v,v'`$ the two frequencies are opposite integral multiples of $`v'/(v,v'),v/(v,v')`$, giving $`O(N^{-2\mu+o(1)})`$ per pair.

## 2. The moment inputs

Take two disjoint tests at each label, with the counts on $`G`$ called $`x,g`$ and those on $`W`$ called $`u,w_0`$ respectively. Use [the filtered fields](../mesh-prices/harmonics.md#2-filtering-two-disjoint-tests) $`Z_1,Z_2`$ for the two $`W`$ counts. Thus the fields are centered, with nonzero harmonics retained below the largest-prime cutoff $`N^{179/200}`$ and divided by $`1+\log(179/200)`$. Let $`P`$ be an independent Poisson variable of bounded mean $`\lambda`$. Set

```math
w=w_0+P,\qquad U=Z_1/6+Z_2+P-\lambda,
  \qquad z=(x,g,u,w),\quad m=\mathbb E z.
```

Use the groups in [the price list](prices.md#1-the-test-and-the-prices). We have the following formulas.

* The expectations in group 1 equal the prices plus $`o(1)`$ except for the four modified cubics. Also a product of any three counts involving both lists, with the tests disjoint at each label, has expectation the product of its means plus $`o(1)`$.
* Those in group 3 equal their prices plus $`o(1)`$.
* Those in group 4 are at most their prices plus $`o(1)`$.

Indeed within each count the labels are distinct, and factorial powers or disjoint tests leave only distinct labels in the products before Poisson addition. Applying §1 after centering gives the required factorization for the indicated raw terms. In the product of means the repeated-label terms cost $`o(1)`$ by the maximal measure bound.

By [the shifted identities](../mesh-prices/harmonics.md#2-filtering-two-disjoint-tests) and the second and third centered Poisson moments,

```math
\begin{aligned}
  \mathbb E U&=0,\qquad
    \mathbb E U^2\le V_*+o(1),\qquad
    \mathbb E z_i U=d_i m_i+o(1),\\
  \mathbb E z_i U^2
  &=m_i\mathbb E U^2+d_i^2m_i+o(1),\qquad
    d=(0,0,1/6,1),\quad V_*=\tfrac98\sum_j d_j^2m_j.
\end{aligned} \tag{7}
```

Here the identities involving $`x,g`$ follow by the vanishing mixed centered terms of §1. These terms also give $`\mathbb E z_i z_j U=m_i d_j m_j+o(1)`$ at $`i\in\{0,1\}`$, $`j\in\{2,3\}`$. This proves the assertions. In particular we need no third moment estimate for unfiltered counts solely from $`W`$.
