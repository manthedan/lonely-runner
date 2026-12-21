# Conditional second moments for sparse speeds

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

At a random time, record the lattice points describing the hits of some arithmetic progressions. We show that the count of winning hits from a sparse list has the same mean and variance after conditioning on these lattice observations. The result uses a polynomial bound on the speeds and a lower bound on the heights of almost all pairs in the sparse list. We allow offsets in every horizontal dimension.

## 1. Statement

Let $`N\to\infty`$. Take $`W\subset[1,N^C]`$ of at most $`N`$ distinct positive integers for a fixed $`C`$. Assume

```math
\begin{aligned}
  E_+(W)&=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3),\\
  \#\{(v,w)\in W^2:H(v,w)<N^{\beta-\eta_N}\}&=o(N^2),
    \qquad H(v,w)=\max(v,w)/\gcd(v,w),
\end{aligned}
```

for some $`\eta_N\downarrow0`$. Here $`\beta=2.71397957871768\ldots`$ is the exact exponent of [Compatible branches](../branches/README.md#1-a-bound-for-weighted-triples).

Use uniform time $`t`$ modulo $`N!`$ to retain all fixed congruence levels eventually. At a rational center $`n/v`$ the least speed having that center in $`W`$ wins. One may also elect winners in a prescribed containing list. Keep this election for all subsequent sublists and interval choices. Let $`\omega_v`$ be the fraction of numerators modulo $`v`$ won at $`v`$.

For a fixed $`K>0`$ take intervals $`I_v,J_v\subset[-K,K]`$, possibly empty, varying arbitrarily with the labels and $`N`$. A winning hit for the first family has $`v\in W`$ and $`N(vt-n)\in I_v`$ at a winning center. Define $`Y`$ to count ordered pairs of **distinct** winning hits for the two families in order. Let

```math
\mu_I=\frac1N\sum_{v\in W}\omega_v|I_v|,\qquad
\mu_J=\frac1N\sum_{v\in W}\omega_v|J_v|
```

be their individual means.

For the conditioning use [the lattice observations of Progressions](../progressions/bases.md#observations), including offsets and congruence levels. Each presentation has fixed horizontal dimension $`d\ge1`$, a basis matrix $`B`$ of determinant $`1/N`$ with columns tending to zero, a real functional $`a`$ with $`aB`$ integral and a fixed number $`r\ge0`$ of integral offsets in a column $`h`$. The extended lattice has points

```math
(Bj,N(v_{j,k}t+n),k),\qquad
v_{j,k}=aBj+h^Tk,\qquad
(j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

For each fixed $`R>0`$ the nonzero indices $`(j,k)`$ with $`|Bj|,|k|\le R`$ must for large $`N`$ have $`v_{j,k}\ne0`$ and $`|v_{j,k}|`$ bounded by a fixed power of $`N`$. No lower bound on heights between $`W`$ and the observed labels is needed. Use any finite or countable family with pairwise noncomparable bases on every subsequence in the sense of [Bases (1)](../progressions/bases.md#1-presentations). Write $`Z_N`$ for the joint data and $`Z`$ for their limit with product Haar law.

**Theorem.** The pair counts $`Y`$ are uniformly integrable. For every fixed bounded continuous test $`F`$ of finitely many factors and levels,

```math
\mathbb E[Y F(Z_N)]
  =\mu_I\mu_J\,\mathbb E F(Z_N)+o(1).
```

Consequently in every joint weak limit along which the means converge,

```math
\mathbb E[Y\mid Z]=\lim\mu_I\mu_J.
```

No covering assumption is used. In particular for $`I_v=J_v=[-1,1]`$, let $`A`$ count the winning hits and $`M=\lim\mathbb E A`$. Then $`Y=A(A-1)`$, so the [conditional first moment](../progressions/external.md) with [its plane extension](../polynomial-marks/plane.md) gives

```math
\mathbb E[A\mid Z]=\operatorname{Var}(A\mid Z)=M.
```

The [earlier two-hit estimate](../sparse-pairs/pairs.md) applies at arbitrary heights under sparsity alone, with a bound involving lattice laws with one prescribed primitive point. The additional hypotheses here give the exact conditional moment. They do not give the full conditional distribution or allow arbitrary selection marks in the conditioning.

## 2. Application at two times

Under the additional assumptions of [the displacement inequality](../sparse-pairs/README.md#application-to-two-times), arbitrary structural selections still enter through a first moment. We obtain a version uniform in the conditioning test.

More precisely take the sparse winners in $`[-1,1]`$ and finitely many raw structural counts on arbitrary selections allowed there, in horizontal dimensions at least two. In this application any additional observed factors of horizontal dimension one are linear, with no offsets. Assume their intervals together almost cover the circle. For some scale $`B_N>0`$ let the sparse speeds $`v/B_N`$ lie in a fixed compact subinterval of $`(0,\infty)`$ and let all the structural functionals and offset columns in physical coordinates be $`O(B_N)`$. Take a fixed $`h_0>0`$ and compare $`t`$ and $`t+h_0/(NB_N)`$. Write $`C,C'`$ for the sums of the structural counts at the two times. Take joint limits, including limits of all normalized functionals and offsets, the measures $`(2/N)\sum_{v\in W}\omega_v\delta_{v/B_N}`$, and the means of the sparse departures

```math
D=\lim_N\frac2N\sum_{v\in W}\omega_v
\min(1,h_0v/(2B_N)).
```

For any nonnegative bounded measurable $`F=F(Z)`$ in the limit with $`\mathbb E F=1`$, put $`s=\mathbb E[FC]`$ and $`s'=\mathbb E[FC']`$. Then

```math
M+s\ge 1+D(1-s')-D^2. \tag{1}
```

In particular this holds pointwise almost surely with $`s,s'`$ replaced by $`\mathbb E[C\mid Z],\mathbb E[C'\mid Z]`$.

Indeed let $`U,V`$ count sparse departures and arrivals, respectively. Each is given by a bounded scaled interval per speed, of length $`\min(2,h_0v/B_N)`$. The two intervals at a given label are disjoint and the same winning center cannot occur in both. Thus the theorem gives $`\mathbb E[FUV]=D^2`$. The [mixed identity](../sparse-pairs/mixed.md#the-mixed-identity) yields $`\mathbb E[FUC']=Ds'`$, as in [the shifted structural count](../sparse-pairs/README.md#the-shifted-structural-count). For clarity, partition the compact speed ratio interval with endpoints avoiding atoms of the limiting weighted ratio measure. In each cell bound the departure interval above and below by fixed intervals with lengths differing by $`O(h_0)`$ times the mesh. Apply the identity on each sparse sublist with the shifted structural height bands, then let the mesh tend to zero. This gives the claimed formula in the joint limit and likewise $`\mathbb E[FU]=D`$. All the identities apply after multiplying by bounded measurable $`F`$ since they hold conditionally in that limit.

Almost coverage at both times gives $`A+C\ge1`$ and $`A-U+V+C'\ge1`$ almost surely. Hence

```math
U\le A-1+C+U(V+C').
```

For $`U=0`$ use the first inequality. If $`A>U`$ the conclusion is immediate, and for $`A=U>0`$ use the second inequality. Multiplying by $`F`$ gives (1). Arbitrary bounded densities then give the pointwise version.

## 3. Proof and checks

* [A third-moment bound](triples.md) controls sparse pairs with an additional lattice point in a narrow window. It also gives uniform integrability of the pairs.
* [Prime means away from bounded points](escape.md) proves the required decay estimate, including affine offsets over a one-dimensional progression.
* [Prime averages for two sparse hits](prime.md) treats pairs with a large common prime divisor, lifts both hits simultaneously and uses the preceding two estimates to prove the theorem.

Run the [finite checks](check_joint.py) with Python 3 and assertions enabled.

```sh
python3 -IB check_joint.py
```

They test 3,911 simultaneous prime lifts including 2,703 common powers and 67,308 translations, 205,488 shear substitutions, 13,456 frame pairs, 1,599 cap and tail comparisons and 32,641 two-time inequalities. The limiting arguments are separate.
