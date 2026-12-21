# Cyclic colors in translated lattice boxes

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Color the points of a lattice of rank three by their cosets modulo a sublattice with cyclic quotient of order $`q`$. Form an open sum of segments in lattice directions, with positive real weights. Assume that at most one unit of weight lies on any line through zero and at most two on any plane through zero. If the total weight is greater than $`q+2`$, **every translate meets every color**. Both the threshold and its strictness are sharp.

The same method counts colors at all intermediate weights and yields an integer representation theorem for arbitrary marks. The proof uses the [interior moment theorem](../lattice-trace/moments.md) and the [geometry of three colors](../three-colors/).

[Affine labels](labels.md) · [The planar criterion](planar.md) · [Lattice segments](segments.md) · [Four colors](four.md) · [The induction](induction.md)

## 1. The count in any translate

Write $`C_q=\mathbb Z/q\mathbb Z`$ for the cyclic group of positive order $`q`$. Let $`\Gamma`$ be a lattice of rank $`1\le r\le3`$ and $`V=\Gamma\otimes_{\mathbb Z}\mathbb R`$. Take a finite list of nonzero columns $`v_i\in\Gamma`$ with positive real weights $`\lambda_i`$. Define

```math
L=\sum_i\lambda_i,\qquad
\lambda(U)=\sum_{v_i\in U}\lambda_i,\qquad
S_z=\Gamma\cap\left(z+\sum_i (0,\lambda_i)v_i\right).
```

A point of $`\Gamma`$ is a *site*. The color of a site is the value of a chosen homomorphism $`\chi`$ there. We call the translated open sum a *box image*. The **subspace caps** are

```math
\lambda(U)\le\dim U
  \qquad\text{for every proper linear subspace }U\subset V.
```

**Theorem 1.** Assume the subspace caps and let $`\chi:\Gamma\to C_q`$ be onto. For every integer $`m\ge1`$ and every $`z\in V`$,

```math
\boxed{\displaystyle L>r+m-1\quad\Longrightarrow\quad
  |\chi(S_z)|\ge \min(m,q).}
```

The columns need not generate $`\Gamma`$. In particular $`L>r+q-1`$ suffices to meet every coset of $`\ker\chi`$.

**Sharp examples.** For $`1\le m\le q`$ use the last coordinate modulo $`q`$ on $`\mathbb Z^r`$ and weights one throughout. Use the following columns.
* In rank one take $`m`$ copies of the positive unit.
* In rank two take $`e_1`$ and $`(t,1)`$ for $`1\le t\le m`$.
* In rank three take $`e_1,e_2`$ and $`(t,t^2,1)`$ for $`1\le t\le m`$.

In each list every $`r`$ columns are independent. For three columns of height one in rank three this is the Vandermonde determinant. With two such columns and one horizontal axis it follows from strict monotonicity of both horizontal coordinates. This verifies the caps. The total is $`r+m-1`$ and the heights of the untranslated open sum lie in $`(0,m)`$, leaving at most $`m-1`$ colors. For $`m>1`$ the theorem at $`m-1`$ shows that exactly $`m-1`$ occur.

The plane cap matters for this translated assertion. For example in rank three take the same list with $`m=q`$ and add $`e_1+e_2`$. The line cap still holds and the total is $`q+3`$, yet the untranslated open sum misses height zero modulo $`q`$.

## 2. Integer representations with prescribed marks

Suppose now that the columns generate $`\Gamma`$. Give them arbitrary marks $`c_i\in C_q`$. A *supported selection* consists of counts $`0\le t_i<\lambda_i`$, some positive, and integers $`n_i`$ with

```math
\sum_i t_i v_i=\sum_i n_i v_i,\qquad
t_i=0\ \Longrightarrow\ n_i=0.
```

Its mark is $`\sum_i n_i c_i`$. Negative integers are allowed and the common vector may vanish. *Full support* means every $`t_i>0`$.

**Corollary 2.** Under the subspace caps, $`L>r+q-1`$ gives a full-support selection of mark zero. In ranks one and two the same bound gives a supported selection of mark zero without the caps.

In fact if $`L>r+m-1`$, either mark zero occurs or at least $`m`$ different marks occur, with the same support conventions.

**Proof under the caps.** Let $`J\le C_q`$ be the subgroup of marks of integral relations among the columns. The marks induce a homomorphism $`\Gamma\to C_q/J`$. Identify its image with $`C_d`$ and use Theorem 1 at order $`d`$ with $`z=0`$. Each resulting site has strictly positive real counts and an integral representation since the columns generate $`\Gamma`$. If its quotient mark vanishes, adding a relation to that representation gives mark zero. If no quotient mark vanishes, Theorem 1 gives at least $`m`$ quotient marks, hence at least $`m`$ distinct marks.

**Proof in ranks at most two without caps.** Use induction on $`m`$. Rank one has no caps to check. In rank two we only need the case of a line of mass above one. If its columns point in opposite directions, a small nonnegative relation gives mark zero directly. Otherwise use the positive generator $`u`$ of the lattice generated on that line. The columns there are $`a_i u`$ with positive integers $`a_i`$. The counts

```math
t_i=\lambda_i\Big/\sum_j a_j\lambda_j
```

on the line, with the sum restricted to that line and all other counts zero, give $`u`$ at total cost $`\sum_i t_i\le1`$. These counts have strict upper slack and all line columns participate, so an integral representation on the support exists. Write $`b`$ for its mark.

This already suffices for $`m=1`$. For $`m>1`$ subtract the counts from the capacities. The residual list has the same columns and total greater than $`r+m-2`$. If no selection of mark zero exists, the residual mark set $`T`$ has size at least $`m-1`$ by induction. The original set contains

```math
T\cup(T+b)\cup\{b\}
```

by addition of selections. This strictly enlarges $`T`$, since $`b\in T`$ and $`T+b=T`$ would imply $`0\in T`$. This proves the corollary.

At $`m=q`$ the sharp examples in Section 1, with marks given by height, exclude even a supported selection of mark zero. Height zero would use only the horizontal axes, and counts below one there can give an integral site only when all are zero. Every other attainable height is strictly between zero and $`q`$. The rank-three conclusion of Corollary 2 assumes the caps.

## 3. Proof of Theorem 1

We may decrease $`m`$ to $`q`$ when $`m>q`$. The induction on $`m`$ proves the bound at every cyclic order simultaneously.

1. [Affine labels and the first three colors](labels.md) derive the initial counts from moment interpolation, saturation of the difference lattice and the quadratic theorem for order three. Removing a unit segment whose shift changes the color then gives the induction step whenever such a segment is available.
2. [A planar criterion](planar.md) proves Theorem 1 in ranks one and two. It also treats a larger line cap in rank two. Failure of the required count there forces a line of mass above one whose lattice has color zero and whose transverse width is small.
3. [A lattice segment of cost at most one](segments.md) exists in rank three at total weight above six. The proof bounds the number of separating slabs by parity and uses the planes determined by their boundary points. When the segment has color zero, projection along it leads to the planar criterion.
4. [Four colors in rank three](four.md) use parity and affine labels for every order except five. At order five a constrained moment calculation in degree three controls the middle layer of the projection.
5. [The induction from four colors](induction.md) shows that at most one plane can cause the obstruction in projection. Reserving one unit of weight away from this plane before choosing the segment rules out the obstruction.

The argument works for all real translates. The finite checks below are independent of the proof.

## 4. Finite checks

Run in this directory with standard Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_uniform.py
python3 -IB check_growth.py
python3 -IB check_slices.py
```

* [Translated boxes](check_uniform.py) tests 2,520 cyclic colorings on 36 open translates of rank-three boxes with 48,759 sites in total. The script uses exact facet inequalities in twelfths. It checks 123,410 determinants in the sharp examples, the seven witness arrangements, 1,512 middle-level bounds and 788,544 plane-overlap bounds.
* [Growth](check_growth.py) tests the planar criterion at orders through 40, including 111,925 triples of nonzero shifts up to permutation. It tests the four-color argument on 135,729 generating color triples containing zero at orders 6 through 100, as well as 226,680 residual quotient tests and 196,519 supported mark tests.
* [Slices](check_slices.py) checks the seven witness arrangements independently from 216 initial choices. It also tests 30,272 partitions for the middle level, 45,961 segment adjustments, 5,530 reservations of high columns, 40,401 plane label comparisons and all 14 parity planes.
