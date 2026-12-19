# A test with two overlapping windows

[Main results and proof index](README.md)

Let $`X_1,X_2,X_3`$ be nonnegative integer random variables on a sequence of probability spaces, and let $`Z_1,Z_2,Z_3`$ be real random variables. Write

```math
d=(31,169,31)/100,\qquad s=1+\log(569/625).
```

Assume that each of the following two inequalities fails with probability at most $`10^{-9}+o(1)`$,

```math
X_1+X_2\ge1,\qquad X_2+X_3\ge1. \tag{3}
```

The variables can be dependent. We will rule out certain joint moment conditions.

## 1. The conditions

**Lemma.** Under (3) the following cannot all hold, where each expectation has the indicated limit:

```math
\begin{aligned}
  \mathbb E X_i &\longrightarrow d_i,&
  \mathbb E X_i X_j &\longrightarrow d_i d_j+\delta_{ij}d_i,\\
  \mathbb E Z_i &\longrightarrow0,&
  \mathbb E X_i Z_j &\longrightarrow\delta_{ij}d_i,\\
  \mathbb E Z_i Z_j &\longrightarrow\delta_{ij}d_i/s,&
  \mathbb E X_k Z_i Z_j &\longrightarrow
    \delta_{ij}d_k d_i/s+\mathbf1_{i=j=k}d_i.
\end{aligned} \tag{4}
```

To prove the lemma let $`v=(1,X_1,X_2,X_3)^{\mathsf T}`$ and $`Z=(Z_1,Z_2,Z_3)^{\mathsf T}`$. We use

```math
Q=v^{\mathsf T} A v+2 Z^{\mathsf T} B v+
  Z^{\mathsf T}\left(\sum_{i=0}^3 v_i M_i\right) Z
```

with integer matrices given next. Use indices starting at zero in $`v`$ and the indices corresponding to $`v`$ in the matrices. All other indices start at one.

```math
\begin{aligned}
  A&=\begin{pmatrix}
  -183848&207558&1022&207558\\
  207558&254239&-138178&93263\\
  1022&-138178&341892&-138178\\
  207558&93263&-138178&254239
  \end{pmatrix},\\
  B&=\begin{pmatrix}
  93324&-379161&-61749&259154\\
  972953&-117671&-787505&-117671\\
  93324&259154&-61749&-379161
  \end{pmatrix}.
\end{aligned}
```

For $`M_0,M_1,M_2`$ add $`20`$ times the identity to the following matrices, in order:

```math
\begin{gathered}
\begin{pmatrix}
124044&0&-124044\\
0&0&0\\
  -124044&0&124044
\end{pmatrix},\qquad
\begin{pmatrix}
128405&78722&-97670\\
78722&203588&-90291\\
  -97670&-90291&80247
\end{pmatrix},\\
\begin{pmatrix}
22661&22931&22661\\
22931&226157&22931\\
22661&22931&22661
\end{pmatrix}.
\end{gathered}
```

Reverse both rows and columns of $`M_1`$ for $`M_3`$.

## 2. Positivity

Each $`M_i`$ is positive definite. We claim $`Q\ge0`$ whenever (3) holds pointwise and $`Q\ge-5\cdot10^{10}`$ otherwise. These are the finite tests, verified with integers by [the checker](check_pencil.py), which forms positive multiples of successive Schur complements at a positive first pivot.

* For each of the $`15576`$ triples with $`0\le X_i<25`$ satisfying (3) test positivity of the matrix

```math
\begin{pmatrix} v^{\mathsf T} A v & (Bv)^{\mathsf T} \\
Bv & \sum_{i=0}^3 v_i M_i \end{pmatrix}.
```

* For the remaining $`49`$ triples with $`0\le X_i<25`$ test the same matrix after adding $`5\cdot10^{10}`$ to the top left entry.
* In each position $`i=1,2,3`$, test positivity of the matrix with top entry $`2900000`$, remaining first column the column $`i`$ of $`B`$, remaining first row its transpose and lower block $`M_i`$.

Indeed if $`X_i`$ is a largest count and $`X_i\ge25`$, decrease it by one, which preserves the truth of each inequality in (3). The old matrix minus the new matrix is the matrix from the increment test with top entry

```math
2(Av)_i-A_{ii}\ \ge\
2 X_i\left(A_{ii}+\sum_{1\le j\le3,\ j\ne i}\min(0,A_{ij})\right)
  +2 A_{i0}-A_{ii}\ \ge\ 2900000.
```

The inequalities hold directly for the displayed integers. This proves positivity by induction, evaluating at $`(1,Z)`$.

## 3. The expectation

The union of the two exceptional events in (3) has probability at most $`2\cdot10^{-9}+o(1)`$. By §2 we get $`\liminf \mathbb E Q\ge-100`$.

On the other hand let $`w=(100,31,169,31)^{\mathsf T}`$. By (4),

```math
10000\,\mathbb E Q\longrightarrow C+D/s,
```

where

```math
\begin{aligned}
  C&=w^{\mathsf T}Aw+100\sum_{i=1}^3 w_i
    \left(A_{ii}+2B_{ii}+(M_i)_{ii}\right)=-11039581612,\\
  D&=\sum_{i=0}^3\sum_{j=1}^3 w_i w_j(M_i)_{jj}=10001538263.
\end{aligned}
```

We have $`s>9061/10000`$, since for $`u=56/625`$

```math
-\log(1-u)\le u+u^2/2+u^3/3+\frac{u^4}{4(1-u)}
  <939/10000.
```

The [same checker](check_pencil.py) verifies the displayed constants and $`9061(C+10^6)+10000D<0`$. Thus $`C+D/s<-10^6`$, the required contradiction.
