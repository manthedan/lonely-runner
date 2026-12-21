# Quadratic tests for four counts

[Main results and proof index](README.md)

We give a finite certificate independent of the arithmetic of the speeds. Its inputs are the four counts

```math
z=(x,g,u,w)
```

in this order, a real variable $`U`$, and an integer $`0\le B\le x^2/4`$. All counts are nonnegative integers. We will use $`x,g`$ for two types of hits in one list and $`u,w`$ for the corresponding counts in the other. Put

```math
C=\max(B,1_{\{g+w=0\}}).
```

## 1. The test and the prices

Index positions by $`0,1,2,3`$. Write $`z_{[a]}=\prod_i (z_i)_{a(i)}`$ for a tuple $`a`$ of indices with $`a(i)`$ copies of $`i`$, using the falling factorial $`(t)_k=t(t-1)\cdots(t-k+1)`$. For a tuple of means $`m`$, use $`m^a=\prod_i m_i^{a(i)}`$.

Set $`K=11`$, $`n=\sum z_i`$ and

```math
l(n)=
\begin{cases}
  1,& n<K,\\
  1-(n-K)^3/(n)_3,& n\ge K.
\end{cases}
```

Thus $`0\le l(n)\le 1`$ and $`l(n)=O(1/(n+1))`$.

A row of [the certificate](patterns.txt) starts with four integers $`g_0,g_1,q_0,q_1`$ specifying the closed rectangle

```math
g_0\le 96b\le g_1,\qquad q_0\le96q\le q_1.
```

The following 48 integers, divided by $`10^7`$, are coefficients of a function $`Q`$ of $`z,B,U`$. Use the following terms in order, each list of tuples in increasing length then lexicographic order, using only nondecreasing tuples.

1. Use $`z_{[a]}`$ through degree two, including the constant. Use also degree three if some entry is in $`\{0,1\}`$. For just the four triples **entirely** in $`\{0,1\}`$ multiply by $`l(n)`$.
2. Use $`C,B,Bw`$ in this order.
3. Use $`U z_{[a]}`$ through degree one in counts, and also degree two if $`a`$ has one index in each of $`\{0,1\},\{2,3\}`$.
4. Use $`U^2 z_{[a]}`$ through degree one in counts.

Take $`s=1/3`$ and use the parameters

```math
0\le b\le5/3,\quad 0\le q\le2/3,\quad
m=(q,b,2s-q,2-s-b),\quad 0\le\beta\le q^2/8.
```

The price of $`Q`$ uses the same linear combination of the following numbers, with $`d=(0,0,1/6,1)`$ and $`V_*=\frac98\sum_i d_i^2m_i`$.

```math
\begin{array}{c|c}
  1&m^a\\
  2&s^2/2-(1-s)(q^2/8-\beta),\quad \beta,\quad \beta m_3\\
  3&m^a\sum_{i\in a}d_i\\
  4&m^a(V_*+\sum_{i\in a}d_i^2)
\end{array} \tag{1}
```

**Certificate.** The rectangles cover the whole parameter range. On each rectangle its test has price below $`-1/10000`$ throughout the indicated $`\beta`$ interval. All its coefficients have modulus at most seven. The coefficients of $`C`$ and the entire fourth group are nonnegative.

Write $`a_3,a_2,a_1,a_0`$ for the coefficients of the four modified cubics in $`x,g`$, indexed by degree in $`x`$. The following are nonnegative, and hence so are all four $`a_i`$.

```math
a_3,\quad a_2-3a_3,\quad a_1-2a_2+3a_3,\quad
a_0-a_1+a_2-a_3. \tag{2}
```

For every choice of the variables,

```math
Q\ge0 \quad\text{if } g+w>0\text{ or } x+u\ge2. \tag{3}
```

At all other states $`Q\ge -21-14|U|`$. Indeed at most one count equals one and the rest vanish, $`B=0`$, $`C=1`$, and terms of degree two in $`U`$ can only help.

## 2. Checking the price

All computations are in [the exact check](check.py), which uses integers and rational numbers. Test the signs and coefficient bounds directly. The union of rectangles contains every elementary cell on the mesh of width $`1/96`$.

By affinity in $`\beta`$ test $`\beta=\alpha q^2/8`$ at $`\alpha=0,1`$. Insert

```math
b=\frac{g_0+g_1 X}{96(1+X)},\qquad
q=\frac{q_0+q_1 Y}{96(1+Y)}.
```

Multiply the price by $`(1+X)^3(1+Y)^3`$. For each of its 16 polynomial coefficients divide by the corresponding binomial product in this multiplier. Their maximum over all tests is

```math
-66834703/138240000000.
```

This proves the strict price claim by nonnegativity of $`X,Y`$ and continuity to the far edges.

## 3. From 11 objects to any number

In (3) for $`n<K`$ test every stated count vector and take $`B=0,\lfloor x^2/4\rfloor`$, also $`B=1`$ if allowed. This suffices by linearity between the tested values. A quadratic $`A+EU+DU^2`$ passes the check if $`A,D\ge0`$ and $`4AD\ge E^2`$.

For $`n\ge K`$, lower $`C`$ to $`B`$ and test $`B=0,x^2/4`$. Expand $`x^2=(x)_2+x`$ in the latter case, including in $`Bw`$. View the counts as the numbers among $`n`$ objects of four types. Choose $`K`$ uniformly without replacement, with counts $`z'`$. Then for $`j=|a|\le3`$,

```math
\mathbb E z'_{[a]}=\frac{(K)_j}{(n)_j} z_{[a]},
```

by counting ordered tuples of distinct objects.

Substitute $`U=n Z`$, $`n=K+T`$. Thus the lowered test is the average over samples of the expression obtained by replacing each term $`z_{[a]}U^r`$ by

```math
z'_{[a]}Z^r\,\frac{(K+T)_j(K+T)^r}{(K)_j}. \tag{4}
```

For the four modified cubics replace $`(K+T)_3`$ by $`(K+T)_3-T^3`$ in (4). This is exactly the prescribed factor $`l(n)`$.

For both endpoint choices and every count vector $`z'`$ of sum 11, test each coefficient of $`T^h`$, $`0\le h\le3`$, as a quadratic in $`Z`$. All are nonnegative by the same criterion. The check clears the additional denominators by $`4(K)_3`$. Since $`T\ge0`$, this proves (3) with 1,823 small and 2,912 extrapolated tests per rectangle.
