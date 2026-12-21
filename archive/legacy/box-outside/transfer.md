# Transfer to a restricted harmonic sum

[Theorem](README.md) · [Pairs](pairs.md) · [Exceptional set](cells.md)

We are on one of the last rectangles of [Pairs §4](pairs.md#4-short-rational-lifts). The label $`x`$ satisfies the exclusion (6). At least one of the first two lists is sparse. Write

```math
v=(x,y,z),\quad D=(x,y)\le D_0\lesssim1,\quad g=(x,y,z),\qquad
\mathbf x=v/(NH),\quad m=(v/g)\times n.
```

All three pair gcds on the scored triples are subpower by [the preliminary exclusions](pairs.md#2-preliminary-exclusions). We fix a small constant $`\eta>0`$, with errors $`O(\eta)`$ permitted in the final comparison. We can retain

```math
|m_i|\ge\eta H/g\qquad (1\le i\le3)
```

at this cost. Indeed at the opposite pair with gcd $`b`$ this discards only $`0<|l|<\eta H/b`$ in the displacement count of Pairs §1. All $`|m_i|\ll H/g`$.

## 1. A cutoff on the common factor

At further expected cost $`o(1)`$ we may require

```math
\gcd(m_1,m_2,m_3)\le H^{1/10}. \tag{7}
```

Here are the details using the earlier results on short relations. The primitive normal $`a`$ obtained from $`m`$ has $`a\cdot v=a\cdot n=0`$ and its three absolute entries are comparable. Two independent such integer normals of size $`O(H)`$ are impossible, since their cross product would have size $`O(H^2)`$ and be a nonzero multiple of $`v/g`$ of size $`\asymp_*NH`$. Fix the sign of $`a`$. Every pair has reduced height $`\asymp_*NH`$, so by [the subpower relation bound](../harmonic-projections/README.md#2-hits-and-the-single-grid-question) the weight where $`\max |a_i|`$ is subpower has expected score $`o(1)`$. Split lists into boundedly many pieces if needed.

If the discarded part of (7) had positive limiting weight, we could therefore keep positive weight with $`\max|a_i|\ge N^\lambda`$ for some fixed $`\lambda>0`$. Otherwise use diagonal cutoffs tending to exponent zero. The normal has height at most $`O(H^{9/10})`$. This contradicts [the argument at a progression position](../critical-triples/progression.md#3-positive-exponent-heights-at-a-pair). To check its use, give a label triple weight $`N^2`$ times its expected score. At fixed $`x,y`$, the weight with $`d\mid a_3/(D/g)`$ is $`O(1/d)`$ by the pair cap and the displacement bound $`d\mid l`$. Indeed $`D/g\mid a_3`$ by primitivity of $`v/g`$ and the relation, and $`m_3=(D/g)l`$. This is the opposite divisor estimate used there. The reduced first label $`x/D\asymp_*NH`$ exceeds $`N\max |a_i|`$ by a fixed power, $`D/g`$ is subpower, and the integer indices of $`z`$ have all square minors $`O(N)`$. Thus the positive-exponent contradiction there applies, with the dyadic restrictions there preserving $`N^{2-o(1)}`$ weight. This proves (7).

## 2. Positive majorization

Use $`\Phi=\prod_i1_{I_i}`$ for the three fixed intervals. On $`\mathbf x\cdot A=0`$ put

```math
K_{\mathbf x}(A)=
  \int_{\mathbb R}\Phi\left(\frac{\mathbf x\times A}{|\mathbf x|^2}
  +u\mathbf x\right)\,du.
```

Choose a finite sum of smooth tensors $`T(\mathbf x,A)`$ supported where $`0<c_\eta\le |A_i|\le C_\eta`$, satisfying on that plane

```math
1_{\{\min_i |A_i|\ge\eta\}} K_{\mathbf x}(A)
  \le T(\mathbf x,A)
  \le K_{\mathbf x}(A)+\eta K^+_{\mathbf x}(A). \tag{8}
```

Here $`K^+`$ uses a fixed sufficiently large centered cube. This is [the continuous approximation (7)](../box-mesh/transfer.md#4-a-positive-replacement-for-masks). The size bound on the cube can be fixed independently of $`\eta`$ since the support of the original plane kernels lies in one compact set. The tensor factors may be taken as products of a smooth label weight and a smooth one-variable multiplier test.

Group the numerator vectors modulo $`\mathbb Z v`$. The error vector $`N(vt-n)`$ runs on the line in this definition at $`A=gm/H`$, with parameter rate $`N^2H`$. Thus at each class the ordinary integral is $`K_{\mathbf x}(g m/H)/(N^2H)`$. Replace the kernel by $`T`$, replace the weights by the nonnegative squared masks (4), keep (7), $`D\le D_0`$ and the individual label conditions. Drop other restrictions by positivity. In particular we no longer filter by the gcds at the structural pairs.

## 3. Divisibility data

Expand the squared masks into divisibility conditions $`q_i\mid n_i`$, $`q_i\mid v_i`$ with $`q_i\le B^2`$ and their coefficients from (4). Use

```math
\begin{aligned}
  v_i'&=v_i/q_i,\quad n_i'=n_i/q_i,\quad
    D'=(v_1',v_2'),\quad g'=(v_1',v_2',v_3'),\quad h=H/g',\\
  m'&=(v'/g')\times n',\qquad P=q_1q_2q_3,\qquad B_i=P/q_i.
\end{aligned}
```

Here $`D'\mid D`$, $`g'\mid g`$ and $`m_i=(g'/g)B_i m'_i`$. The numerator classes in use are exactly $`n'\bmod\mathbb Z v'`$, and each integral $`m'\perp v'`$ comes from exactly $`g'`$ classes by [the primitive cross-product identity](../wiener-cubics/transfer.md#1-the-speed-scales-and-the-gcd). Thus the prefactor per label triple and $`m'`$ is $`1/(N^2 h)`$. The tensor is evaluated at $`A_i=B_i m_i'/h`$. The cutoff becomes

```math
\gcd(B_1m_1',B_2m_2',B_3m_3')\le H^{1/10}g/g'. \tag{9}
```

Fix $`D,D',g,g'`$, the $`q_i`$, the tensor and the content $`b`$ of the structural index. Thus $`z=b\,s\cdot j`$ with $`j`$ primitive. The third weight imposes $`(D,z)=g`$, $`(D',z/q_3)=g'`$ and depends only on the third label. All weights and the number of choices of these data are subpower. We need errors saving a fixed power uniformly after fixing them. The remaining pair restriction is

```math
(x,y)=D,\qquad (x/q_1,y/q_2)=D'. \tag{10}
```

It can be imposed by an average of products of separate subpower weights. For instance enforce $`D\mid x,y`$ first. Multiply the weights in the two roles by $`\sum_{e\mid x/D}\mu(e)\xi_e`$ and $`\sum_{e\mid y/D}\xi_e`$, respectively, with independent uniform signs $`\xi_e`$ and Möbius function $`\mu`$. Average and do the same independently for the second condition. These signs are independent of the third weight. We will take the average before any bounds needing the small pair gcd.

## 4. Two forms of the sum

Write $`\psi_i`$ for the three multiplier factors in the tensor, absorbing label factors in weights $`\beta_i(v_i)`$. By orthogonality the corresponding sum is

```math
\frac Nh\int_{\mathbb T}
  \frac1{N^3}\sum_{v:\ (10)}\prod_i\beta_i(v_i)
\sum_{m':\ (9)}
\prod_i\psi_i(B_i m'_i/h)e(q_3 v_i' m_i' t)\,dt,
\tag{11}
```

where $`e(r)=\exp(2\pi i r)`$. Indeed $`q_3 v'\cdot m'=0`$ is the same orthogonality constraint as before. Only nonzero multipliers occur.

We also expand (9) exactly as

```math
\sum_{\ell\mid B_i m'_i\ (1\le i\le3)}\alpha_\ell,\qquad
\alpha_\ell=\sum_{\substack{j\mid\ell\\ j\le H^{1/10}g/g'}}
\mu(\ell/j).
```

All coefficients are subpower, $`\alpha_1=1`$, and other nonzero terms have $`\ell>H^{1/10}g/g'`$. Put

```math
a=(\ell,\operatorname{lcm}_i B_i),\quad d=\ell/a,\quad
e_i=a/(a,B_i),\quad M=h/d,\qquad w_i=q_3 e_i v_i'.
```

Then $`\ell/(B_i,\ell)=d e_i`$, by prime exponents, and we take $`m'_i=d e_i k_i`$. There are only subpower many values of $`a`$, and $`a,e_i`$ are subpower. We have $`d\ll h`$ by support, and except for $`\ell=1`$ we have $`d\ge H^{1/10-o(1)}`$. For fixed $`a`$ the $`w_i`$ are independent of $`d`$.

For any measurable set $`E`$ of times let

```math
E_d(u)=\frac1d\sum_{j=0}^{d-1}1_E((u+j)/d),\qquad
G_i(u;M)=\frac1N\sum_{v_i}\beta_i(v_i)
\sum_{k}\psi_i(B_i e_i k/M)e(k w_i u).
```

On $`E`$, changing variables to $`u=dt`$, the term of (11) at $`\ell`$ becomes

```math
\frac{\alpha_\ell}{d}\frac N M
\int_{\mathbb T} E_d(u)\,G_1(u;M)G_2(u;M)G_3(u;M)\,du, \tag{12}
```

with (10) understood inside the product, or realized by the sign average. Each $`w_i`$ is an integer of size $`\asymp_*NH`$, distinct within its list. The third one is $`e_3 z`$. The first inherits (6) with $`\omega/2`$ in place of $`\omega`$, since multiplying a putative relation by $`q_1`$ would give a forbidden one at $`x`$. All multiplier tests as functions of $`k/M`$ have subpower bounds on each fixed derivative and are supported where $`|k|/M\asymp_*1`$.

Next we [choose the set of times](cells.md) on which to use (12).
