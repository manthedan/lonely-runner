# Two displacements force structural mass

[Main results and proof index](README.md)

We derive a contradiction from the limiting law in [the two shifts](shift.md#3-the-six-counts) when

```math
3/2\le M\le2,\qquad 0\le t\le5/9.
```

Here $`m=M-t`$ and [the sparse cubic bound](README.md#2-the-mass-bound) gives

```math
\mathbb E(X)_3\le U=(2-t)^3-6(m-1)(2-M).
```

The proof uses seven finite certificates. Each one uses a common endpoint distribution at two different displacements. There is no bound on the integer counts.

## 1. Using a certificate

At either displacement put $`z=(A,B,C,D,E,F)`$ in the order of the six counts. Write $`\bar z=(A,C,B,D,F,E)`$ and

```math
x=A+B,\qquad x'=A+C,\qquad y=D+E,\qquad y'=D+F.
```

Both $`(x,y)`$ and $`(x',y')`$ have the same law as $`(X,T)`$. Almost coverage implies $`x+y>0`$ and $`x'+y'>0`$ almost surely.

For a nondecreasing tuple $`h`$ from the indices $`0,\ldots,5`$ write $`d_j`$ for the multiplicity of $`j`$ and

```math
F_h(z)=\prod_{j=0}^5(z_j)_{d_j},\qquad
(n)_r=n(n-1)\cdots(n-r+1),\quad(n)_0=1.
```

Use all lengths from zero through three. At length three require at least one index below 3 and one at least 3. Keep only tuples lexicographically no larger than the sorted image under the permutation $`(1\,2)(4\,5)`$. Order the resulting 38 tuples by length, then lexicographically.

Each block of [the certificates](check_coupled.py) has four lines.

* The first gives the closed rectangle in $`(M,t)`$ by the two $`M`$ endpoints followed by the two $`t`$ endpoints, then the two displacements $`s_1,s_2`$ measured by the expected number of departures.
* The next two give one row per displacement. Row $`i`$ gives coefficients $`q_{ih}`$ in tuple order followed by $`\lambda_i\ge0`$.
* The last line gives a table $`\Psi(x,y)`$ with the entry at index $`\min(x,5)+6\min(y,2)`$, numbering from zero.

Define $`P_i`$ by

```math
P_i(z)=\sum_h q_{ih}\frac{F_h(z)+F_h(\bar z)}2.
```

Write $`P_i^\circ`$ for the same formula replacing falling factorials with powers. For every nonnegative integer vector $`z`$ with both endpoint totals positive the certificate satisfies

```math
P_i(z)+(-1)^{i+1}\frac{\Psi(x,y)+\Psi(x',y')}2
  \le \lambda_i\frac{(x)_3+(x')_3}2. \tag{1}
```

Let $`u_i`$ be the mean number of departures in $`S`$ at displacement $`s_i`$, and $`p_i=s_i-u_i`$. The mean vector is

```math
\nu_i=(m-p_i,p_i,p_i,t-u_i,u_i,u_i),
  \qquad 0\le u_i\le\min(s_i,t).
```

By the moment claim for the six counts, $`\mathbb E P_i(z)=P_i^\circ(\nu_i)`$. In particular only mixed terms of degree three are used in $`P_i`$. Add the expectations of (1) for the two displacements. The table terms cancel by the common endpoint law. The sparse cubic bound gives

```math
\sum_{i=1}^2 (P_i^\circ(\nu_i)-\lambda_i U)\le0.
```

Yet the certificate gives

```math
\sum_{i=1}^2 (P_i^\circ(\nu_i)-\lambda_i U)>900 \tag{2}
```

on the entire rectangle, for every allowed pair of departure means. The seven rectangles cover the required range. This contradiction proves the mass bound.

## 2. Checking all integer vectors

The [exact checker](check_coupled.py) verifies (1) as follows. By reversing the endpoints we may take $`B\le C`$. Substitute $`C=B+r`$ and work with the six nonnegative coordinates $`(A,B,r,D,E,F)`$. Write

```math
L=\lambda_i((x)_3+(x')_3)-2P_i(z).
```

This is a polynomial of total degree at most three. Write $`\Delta_j`$ for the forward difference in coordinate $`j`$ and take $`K=7`$.

1. Check all 56 third forward differences, including repetitions, at zero. They are nonnegative, hence nonnegative everywhere since they are constant.
2. For each of the 21 second differences $`\Delta_j\Delta_k L`$, set the coordinates used equal to $`K`$ and all others equal to zero. Check nonnegativity there. Step 1 shows that each such difference is nondecreasing in every coordinate. Thus it is nonnegative whenever both coordinates used are at least $`K`$, including the case $`j=k`$.
3. For each $`j`$ check $`\Delta_j L\ge0`$ when coordinate $`j`$ equals $`K`$ and all others are in $`[0,K+1]`$. This implies the same sign whenever coordinate $`j`$ is at least $`K`$. Indeed one can reduce that coordinate to $`K`$ and clip all other coordinates exceeding $`K`$ to $`K`$ without increasing $`\Delta_j L`$, by step 2.
4. Check (1) directly in $`[0,K]^6`$ at both endpoint totals positive. Clipping any larger coordinate to $`K`$ leaves the table terms unchanged, since every affected argument is already saturated. It preserves positivity of each endpoint total. Step 3 therefore proves (1) everywhere.

For efficiency, at each fixed $`(A,B,r)`$ the checker constructs the values on the three remaining coordinates by quadratic interpolation. The ten evaluations with $`D+E+F\le2`$ suffice by the degree restriction on $`P_i`$.

## 3. Checking continuous parameters

Write $`u_i=t v_i`$ if the upper endpoint of the $`t`$ interval is at most $`s_i`$, and $`u_i=s_i v_i`$ otherwise. Taking $`v_i\in[0,1]`$ includes every feasible choice. Rescale $`M,t`$ affinely to unit intervals. The left side of (2) has separate degrees at most $`(2,3,3,3)`$ in the two rescaled parameters and $`v_1,v_2`$. Indeed degree three in $`M`$ is excluded by the mixed restriction and the displayed formula for $`U`$.

Interpolate in the tensor product Bernstein basis of those degrees. In each coordinate use the equally spaced nodes $`j/d`$ for $`0\le j\le d`$ and basis $`\binom dj v^j(1-v)^{d-j}`$. The checker verifies each interpolation at every node in exact rational arithmetic. Since these basis functions are nonnegative and sum to one, the smallest coefficient is a lower bound throughout the box. Over all seven certificates the minimum is

```math
\frac{1163290327}{1166400}>900.
```

The checker verifies coverage by forming the partition at all rectangle endpoints.

## 4. Replay

Run the checker with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_coupled.py
```

It verifies 3,669,022 finite comparisons, 4,960,116 first differences, 294 second differences, 784 third differences and 1,344 Bernstein coefficients. The [certificate data](check_coupled.py) contain only integers and rational numbers. No optimization software is needed for the proof.
