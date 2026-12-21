# The displacement test at two speeds

[Statement and proof index](README.md)

## 1. A uniform divisibility bound

Let $`v,w`$ be positive integers, $`s,r`$ nonzero integers, and $`d`$ a positive divisor of $`s w-r v`$, allowing every $`d`$ if this difference is zero. At uniform time modulo one count the event

```math
|v t-n|\le K/N,\qquad |w t-m|\le K/N,\qquad
v m-w n\ne0,\qquad d\mid s m-r n
```

with integer $`n,m`$ and $`N>2K`$. Its probability is at most

```math
\frac{8K^2}{N^2}\frac{\gcd(s,r)}{d}. \tag{4}
```

Write $`g=\gcd(v,w)`$, $`V=v/g`$, $`W=w/g`$, $`M=\max(V,W)`$, $`D=V m-W n`$ and $`e=\gcd(d,sW-rV)`$. The congruences imply $`e\mid s D`$ and $`e\mid r D`$ by multiplying and subtracting. Thus the nonzero integer $`D`$ is divisible by $`e/\gcd(e,s,r)`$. Also $`|D|\le 2KM/N`$. There are at most $`4KM\gcd(s,r)/(N e)`$ such integers.

For fixed $`D`$ the numerator solutions are a translate of $`\mathbb Z(V,W)`$. Use just the $`g`$ shifts modulo $`g`$, since a further shift by $`g`$ translates the time intervals by one. The congruence on $`s m-r n`$ leaves either no shifts or one residue class modulo $`d/e`$, which divides $`g`$ since $`d\mid g(sW-rV)`$. Thus there are at most $`g e/d`$ shifts. For each the intersection on the time line before periodization has length at most $`2K/(NgM)`$. Multiplication proves (4). For $`s=r=1`$ this bounds the probability of $`d\mid m-n`$ for every divisor $`d`$ of $`w-v`$.

## 2. Fixed auxiliary vector

Use the setting of [Theorem 2](README.md#2-three-simultaneous-returns). For now take a fixed integral $`u`$ with $`1\le |u_i|\le T`$. Restrict to hits with $`a\cdot u=0`$, keeping only a band $`H\le h<H^2`$. Write $`x_i=v_i/u_i`$. Put

```math
b_i=a_i u_i/G,\qquad G=\gcd_i(a_i u_i).
```

Since $`a`$ is primitive, $`G`$ divides $`|u_1 u_2 u_3|`$, as seen at each prime by taking an index where $`a_i`$ is a unit. The coefficients $`b_i`$ are primitive with zero sum and satisfy $`\sum_i b_i x_i=0`$. Their maximum absolute value is at least $`H/T^3`$.

We use $`T=\exp(\gamma\sqrt{2\log H})`$ for a small absolute $`\gamma`$, and may take $`H`$ sufficiently large depending on $`K`$. The $`x_i`$ are distinct. Indeed equality at two positions forces equality at the third by the relation. Then $`v`$ is proportional to $`u`$, and $`v`$ divided by its gcd has entries of size at most $`T`$. The cross product of this primitive vector with $`n`$ is a nonzero integral multiple of $`a`$, with entries bounded by $`2K T/N`$ using the errors. This is impossible for large $`H`$.

Fix the labels at two positions $`j,k`$ and a positive integer $`d`$. For triples with $`d\mid b_i`$ in the remaining position, the zero sum and primitivity imply $`b_j\equiv-b_k\bmod d`$ with both coefficients coprime to $`d`$. We also have

```math
\sum_{l=1}^3 b_l n_l\prod_{m\ne l}u_m=0
```

by the normal equation, and likewise with $`v`$ in place of $`n`$. Reducing both gives

```math
d'\mid u_k n_j-u_j n_k,\qquad d'\mid u_k v_j-u_j v_k,
  \qquad d'=d/\gcd(d,u_i).
```

Consequently (4) and the pointwise bound on completing a pair imply

```math
N^2\sum_{v_i}\mathbb E\big[S_v(t)
1_{\{d\mid b_i\}}\big] \le 8K^2 T^2/d, \tag{5}
```

where the fixed-vector and height restrictions on the score are understood. Crucially $`d'`$ is fixed along this sum.

Take the union of the three sets of rational labels $`x_i=v_i/u_i`$, of size at most $`3 C N`$. Give an unordered triple the total weight from all its realizations, with weight $`N^2\mathbb E S_v`$ in each. At a fixed pair of these rational labels there are at most six assignments to the two occupied positions, and each determines the speeds there. The primitive relation agrees up to sign across assignments. Thus the resulting weights satisfy (1) of Theorem 1 with factor $`48K^2 T^2`$. Applying (2) and dividing by $`N^2`$ bounds the total score expectation in this band for fixed $`u`$ by

```math
O_{C,K}\left(T^2 e^{-c\sqrt{\log(H/T^3)}}\right).
```

With at most $`(2T)^3`$ choices of $`u`$ the factor becomes $`O(T^5)`$. For instance take $`\gamma=c/100`$. At all sufficiently large $`H`$ this gives a bound $`O_{C,K}(e^{-(c/2)\sqrt{\log H}})`$ on the whole band. Summing as at the end of the [weighted proof](cuts.md#4-counting-coefficients) proves the first assertion. The total score expectation is $`O_{C,K}(1)`$ by the pair bound and (4) at $`d=1`$, covering bounded $`H`$.

## 3. A sparse list

For a fixed normal $`a`$ with three nonzero entries, the number of possible speed triples is $`o(N^2)`$ if one list has additive energy $`o(N^3)`$. Indeed sum two scaled lists including the sparse one. The sum of squares of the multiplicities is bounded by the geometric mean of their two energies, by counting equal differences and applying Cauchy. Each nonzero scaling preserves energy and every list has energy $`O_C(N^3)`$. Thus the sum of squares is $`o(N^3)`$. Cauchy against the remaining scaled list gives the claim. Each triple costs $`O_K(N^{-2})`$ by (4) and the pointwise score bound. First handle all normals below a fixed height and then send that height to infinity in the first assertion. This proves the second assertion of Theorem 2.
