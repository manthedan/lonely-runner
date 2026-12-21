# Retaining the multiples

[Main results and proof index](README.md)

## 1. A single modulus

Use $`p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V)`$ for uniform $`t`$ modulo one. First suppose that $`V`$ is an almost cover of at most $`N`$ distinct positive integers of the form $`q u`$ with one common positive integer $`q`$ and $`u\le N^C`$. Take $`W,H`$ from [the product estimate](products.md#2-restricting-the-multipliers), using the exponent $`C+1`$ throughout to allow any fixed extra multiplier. For $`g,\mathbf r`$ assume [the nonvanishing condition (1)](projection.md#1-statement), and use $`h(v)`$ and $`d_v`$ defined there. Suppose for some fixed $`\epsilon>0`$ and positive integer $`J`$ that

```math
\#\{v\in V\setminus g\mathbb Z:h(v)>J\}
  \le(1/2-\epsilon)N. \tag{1}
```

Also suppose for every fixed $`M\ge1`$ that

```math
\sum_{\substack{d\in\{d_v:v\in V\}\\1<d\le M H}}\frac1d=o_M(1).
\tag{2}
```

This sums over distinct orders. We prove

```math
p_N(V_0)\to0,\qquad V_0=V\cap g\mathbb Z,
  \qquad |V_0|>0.51N\quad\text{eventually}. \tag{3}
```

## 2. Projecting the labels of small order

Take a sublist of speeds of the form $`m v`$ with $`v\notin V_0`$, $`m\ge1`$ a fixed integer, of orders $`d_{mv}\le H`$. These orders are $`d_v/\gcd(d_v,m)`$. For large $`N`$ none is one, and their distinct reciprocals sum to $`o_m(1)`$ by (2) since $`d_v\le mH`$.

For this sublist, [the union bound (2) with a test](projection.md#1-statement) holds for the centered arcs $`[-1/N,1/N]`$, with no assumption on $`h(mv)`$. Here are the details. Write $`mv/g=a/d`$ in lowest terms, so $`d=d_{mv}\mid g`$. At $`t=(x+n)/g`$ with $`0\le x<1`$ and $`n`$ uniform modulo $`g`$, a hit is equivalent to

```math
|a x-j|\le d/N,\qquad a n\equiv-j\bmod d
```

for some integer $`j`$. The projected center $`j/a`$ can be written in lowest terms $`c/s`$, so $`s\mid a`$ and $`\gcd(a/s,d)=1`$. Hence the congruence is $`s n\equiv-c\bmod d`$.

At each projected center and each $`d`$ keep only the interval with least $`a`$. It has largest radius and the congruence is identical at this center. This preserves the union. Given $`x`$, average $`f(gt,\mathbf r t)`$ on the solutions of this congruence. The average equals $`\int f(x,\mathbf y)\,d\mathbf y`$, since a nonzero frequency $`\mathbf b`$ would need $`g\mid d\,\mathbf b\cdot\mathbf r`$, impossible by nonvanishing and $`d\le H`$. The congruence has probability $`1/d`$.

Let $`Z(x)`$ count the retained intervals in the circle coordinate $`x`$ with weights $`1/d`$, using all projected centers modulo one. Their real lifts give the same periodic count. All radii are $`d/(aN)\le1/(2s)`$ and the same lists of radii and weights occur at every reduced numerator of a given denominator $`s`$, since availability requires just $`s\mid a`$. The total weight per center is $`o_m(1)`$ and $`\int Z`$ is at most $`2/N`$ times the number of labels on this sublist. Thus [the weighted variance bound](../fixed-height/scales.md) gives $`\operatorname{Var} Z=o_m(1)`$. Summing the preceding conditional averages bounds the pairing of the union by

```math
\iint Z(x) f(x,\mathbf y)\,dx\,d\mathbf y
  \le \left(\int Z\right)\left(\int f\right)+o_m(1).
```

This is the required estimate.

## 3. A bounded number of torus coordinates suffice

For a fixed integer $`j\ge J`$ set

```math
C_j=\{v\in V\setminus V_0:h(v)\le j\},\qquad
m=\operatorname{lcm}(1,\ldots,j).
```

Replace time by $`mt`$, which preserves its uniform distribution. For each $`v\in C_j`$ choose one representation

```math
av=\mathbf b\cdot\mathbf r+c g,\qquad
1\le a\le j,\qquad 0<|\mathbf b|_\infty\le j.
```

The phase $`mvt`$ is given at $`x=gt,\mathbf y=\mathbf r t`$ by the integral form

```math
(mc/a)x+(m/a)\mathbf b\cdot\mathbf y.
```

For $`v\in V_0`$ use $`(mv/g)x`$. Let $`D_j`$ be the set on the full torus avoiding all these forms at radius $`1/N`$, and write $`P_j=|D_j|`$.

The $`\mathbf b`$ vectors above have rank bounded in terms of $`C`$, uniformly in the dimension. Indeed let $`t_0`$ be an integer greater than $`C+1`$. If $`t_0`$ of the vectors were independent, take their corresponding integers $`a_i u_i`$ where $`v_i=q u_i`$. The sums

```math
\sum_{i=1}^{t_0} n_i a_i u_i,\qquad
0\le n_i\le\lfloor N\rfloor
```

have $`O_{C,j}(N^{C+1})`$ possible values. Two distinct tuples agree. Subtract and multiply by $`q`$ to obtain a relation modulo $`g`$ among the entries of $`\mathbf r`$ with coefficient vector nonzero by independence and of maximum magnitude at most $`t_0 jN`$. This contradicts nonvanishing.

Choose a set $`I`$ of as many coordinates as the rank, giving a nonsingular minor on a basis of the vectors. Then

```math
\mathbf b\cdot\mathbf y=\mathbf b_I\cdot P\mathbf y
```

for a rational matrix $`P`$ with $`P_I`$ the identity and entries bounded by $`O_{C,j}(1)`$. Indeed use the inverse of the chosen minor, whose determinant is a nonzero integer. These equalities are on real lifts. In particular $`\mathbf1_{D_j}`$ at $`(x,\mathbf y)`$ is its value with coordinates in $`I`$ equal to $`P\mathbf y`$ and other coordinates zero.

Convolve $`\mathbf1_{D_j}`$ in the coordinates $`I`$ with a product of Fejér kernels of degree $`\lfloor K N\rfloor`$, $`K\ge1`$ fixed. Call the result $`f`$. At each $`x`$ it is a trigonometric polynomial in $`P\mathbf y`$, so its frequencies in the full $`\mathbf y`$ variables are $`P^\top\vec\ell`$ with $`|\vec\ell|_\infty\le KN`$. The frequencies occurring are integral by periodicity in every original coordinate, since the restrictions to $`I`$ give distinct frequencies $`\vec\ell`$. They have maximum magnitude $`O_{C,j}(K N)`$. For rank zero take $`f=\mathbf1_{D_j}`$. Always $`0\le f\le1`$, $`\int f=P_j`$ and $`\int f(gt,\mathbf r t)\,dt=P_j`$ by nonvanishing.

Both on the full torus and on these original times, the $`L^1`$ error between $`f`$ and $`\mathbf1_{D_j}`$ is $`O_{C,j}(K^{-1/2})`$. Indeed shifts in $`I`$ of size at most $`1/(N\sqrt K)`$ in each coordinate change each form by $`O_{C,j}(1/(N\sqrt K))`$, and each individual phase is uniform in both measures. Sum the boundary errors over at most $`N`$ forms. The other shifts have kernel mass $`O_C(K^{-1/2})`$ by the inverse-square bound on each Fejér kernel. The bounded rank is what permits this estimate independently of the number of residues.

## 4. Avoidance and the surviving line

Pass to a subsequence where $`\alpha_j=\lim |C_j|/N`$ exists for every fixed $`j`$, and write $`\alpha=\lim_{j\to\infty}\alpha_j`$. Choose $`j_N\to\infty`$ slowly enough that $`|C_{j_N}|/N\to\alpha`$. For the labels $`v`$ in

```math
T_N=V\setminus(V_0\cup C_{j_N})
```

we have $`h(mv)\ge h(v)/m\to\infty`$ uniformly for each fixed $`j`$, since a relation for $`mv`$ gives one for $`v`$. Apply [the union estimate (2)](projection.md#1-statement) to the speeds $`mv`$ with $`d_{mv}>H`$ and Section 2 to the others. All normalized speeds $`m u`$ are below $`N^{C+1}`$ for large $`N`$. The union of hits from $`T_N`$ on the original times intersects $`D_j`$ in measure at most

```math
P_j(1-2\epsilon)+O_{C,j}(K^{-1/2})+o_{j,K}(1)
```

by (1) and the error estimate on $`f`$. The intermediate list $`C_{j_N}\setminus C_j`$ costs at most $`2(\alpha-\alpha_j)+o_j(1)`$ by the union bound. Since the original list almost covers, comparing with the measure of $`D_j`$ on the original times gives, letting $`N\to\infty`$ and then $`K\to\infty`$,

```math
\limsup_{N\to\infty}P_j\le(\alpha-\alpha_j)/\epsilon.
```

Choose $`j\to\infty`$ sufficiently slowly that $`P_j\to0`$ and $`j^2=o(N)`$. On a line other than the $`x`$ axis in the space of forms there are at most $`2j^2`$ forms. Indeed the nonzero $`\mathbf b`$ vectors must be integer multiples of a fixed primitive vector, with signed multiplier of magnitude at most $`j`$. The line also fixes the ratio of $`c`$ to this multiplier. Thus each multiplier and each $`a`$ determine the speed uniquely. By [the torus direction theorem for a common start](../torus-lines/README.md#the-direction-that-almost-covers), one line has more than $`0.51N`$ forms and alone has avoidance at most $`50P_j`$. This must be the $`x`$ axis, whose avoidance is exactly $`p_N(V_0)`$. This proves (3), since the argument applies along any subsequence.
