# Pair restrictions on short three-term relations

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give a power saving in the [raw count](../raw-relations/README.md#1-statements) when the first two labels range over a graph of size at most $`N^{2-\delta}`$. We also describe large families where many equations have the same first two labels and the same last coefficient. In the regime of [the large prime theorem](../raw-walks/README.md#3-a-consequence-for-high-row-multiplicities), any bounded number of typical completions of such a row themselves form a system of short relations at the original exponents.

## 1. Sparse sets of pairs

Take a list $`V`$ of at most $`N`$ distinct positive integers with

```math
[v]=\mu>2,\qquad \gcd(v,w)\le N^{o(1)}
  \quad(v\ne w\in V). \tag{1}
```

Write $`[u]`$ for a uniform limit of $`\log_N |u|`$, take $`\mu`$ finite, and call an upper bound $`N^{o(1)}`$ subpower. A common scale factor may first be divided out.

Count ordered records

```math
a x+b y+c z=0,\qquad x,y,z\in V\ \text{distinct},
  \quad 0<|a|,|b|,|c|\le L, \tag{2}
```

including signs and multiples. Use $`1\le L\le N^{1+o(1)}`$.

**Theorem 1.** For any $`\delta>0`$ and some $`\xi>0`$ along the sequence, on every graph $`G\subset V^2`$ of size at most $`N^{2-\delta}`$ there are at most $`N^{2-\xi}L`$ records (2) with $`(x,y)\in G`$, for all sufficiently large $`N`$.

For example one may discard all records on any label pair supporting more than $`N^\delta L`$ records in two specified positions of (2), at a power saving in the total count. Indeed these pairs form a graph of size at most $`N^{2-\delta+o(1)}`$ by [the unrestricted bound](../raw-relations/README.md#1-statements). Do so for all three pairs, using Theorem 1 with $`\delta/2`$. A slow diagonal choice gives a deletion of $`o(N^2L)`$ with remaining degrees at most $`N^{o(1)}L`$ on every pair simultaneously.

There is no additive energy assumption in Theorem 1. The assertion is about the two labels without prescribing any coefficient. We give the proof in [Sparse pairs](sparse.md).

## 2. Collisions of shorter equations

A critical family consists of $`N^{2+h+o(1)}`$ primitive records (2) of height exponent

```math
[H]=h\in[0,1],\qquad H=\max(|a|,|b|,|c|).
```

Use one sign. Call a restriction **full** if it retains this count exponent, allowing subsequences. We may take such restrictions to fix limiting exponents for finitely many polynomially bounded positive integers.

Choose arbitrary positive divisors $`U\mid b`$, $`W\mid c`$ at each record in such a family and assume

```math
[UW]=t\le h,\qquad 2h-t<\mu-1. \tag{3}
```

Let the settings be the distinct values $`(x,y,U,W)`$. Define their keys

```math
K=\left(x,d,\frac{U y}{W/d}\bmod x/d\right),
  \qquad d=(x,W). \tag{4}
```

Write $`(u,v)`$ for the gcd. The denominator is invertible modulo $`x/d`$.

**Theorem 2.** On a full restriction with all pairwise coefficient gcds subpower, and on every further full restriction, the key multiplicities $`m(K)`$ of the settings attained there satisfy

```math
\sum_K m(K)^2=N^{2+t+o(1)}. \tag{5}
```

If the number of settings has exponent strictly less than $`2+t`$, there are $`N^{2+t+o(1)}`$ distinct shorter records

```math
U_1 W_2 y_1-U_2 W_1 y_2=a' x,\qquad y_1\ne y_2, \tag{6}
```

from settings with a common key. These records need not be primitive. All quantities used in the count come from the restriction in question.

The subpower gcd restriction is available by [the coefficient gcd theorem](../critical-rows/README.md#1-statements). The term *shorter* refers to the possibility $`t<h`$, with equality also allowed. We give the proof in [Keys](keys.md).

## 3. Repeated rows

For the next theorem assume further

```math
\mu>5/2,\qquad E(V)\le N^{3-\kappa}\quad(\kappa>0)
```

where $`E`$ counts ordered quadruples with equal pair sums. As in [the large prime theorem](../raw-walks/README.md#3-a-consequence-for-high-row-multiplicities), use regular critical families, in which all occupied rows in each of the three positions have $`N^{r+o(1)}`$ completions with the same $`r`$. A row in the last position fixes $`x,y,c`$ and varies $`z`$.

Suppose a positive $`r`$ occurs. Maximize $`r`$ and then minimize $`h`$ at that maximum among the regular critical families on subsequences of the given lists. Call these exponents extremal. The choices exist by diagonal selection. In particular $`r\le h-(\mu-1)/2`$.

**Theorem 3.** In any regular extremal family fix an integer $`k\ge3`$. For a common row $`x,y,c`$, take $`k-2`$ distinct completions with coefficients $`a_i,b_i,c`$ and labels $`z_i`$. Form tuples of $`k`$ labels

```math
x,\ y,\ z_1,\ldots,z_{k-2}.
```

There is a collection of $`N^{2+h+(k-3)r+o(1)}`$ such tuples with all the following properties.

* On each tuple there are integer entries $`D_{uv}=-D_{vu}`$ on the ordered pairs of distinct labels of the tuple. The matrix with zero diagonal has rank two. All entries off the diagonal have magnitude $`N^{h+o(1)}`$ and every three different labels in the tuple satisfy

```math
D_{vw}u+D_{wu}v+D_{uv}w=0. \tag{7}
```

The three coefficients in any one equation have pairwise subpower gcds.
* Each triple of positions gives $`N^{2+h+o(1)}`$ distinct triples of labels, with (7) giving critical families after primitive normalization. For any $`3\le j\le k`$, the number of projections onto any $`j`$ positions is $`N^{2+h+(j-3)r+o(1)}`$.
* Fix any two positions and a value of their two labels and entry $`D_{uv}`$. There are at most $`N^{r+o(1)}`$ possible labels at any given third position. For any three positions a further full restriction of their primitive equations gives a regular extremal family.

The proof is in [Tuples](tuples.md). It uses truncation of the rows in the projected families, followed by recovery of the original labels from three arbitrary positions. Theorem 3 describes a necessary pattern if extremal multiplicities occur. We do not show whether they can occur.

Run the [finite checks](checks.md) with Python 3.10 or later and assertions enabled. These verify finite identities, with the asymptotic arguments given separately.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
