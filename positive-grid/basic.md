# Common intervals at two displacements

[Main results and proof index](README.md)

Use the polynomially bounded list $`V=W\sqcup S`$ and its progression classes in [the main proof](README.md). The list has at most $`N`$ distinct positive speeds and almost covers at radius $`1/N`$. We use the weak pair condition

```math
\#\{(v,w)\in V^2:H(v,w)\le C N\}=o_C(N^2)
  \quad\text{for every fixed }C>0,\qquad
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}.
```

The two displacements below are defined using **all** the intervals. For counts at their midpoints we will keep just the least speed at each center, separately in $`W`$ and in each class of $`S`$.

## 1. Displacements and widths

At speed $`v`$ use the intervals centered at $`n/v`$ for integers $`n`$, of length $`2/(Nv)`$. Take real lifts with uniform initial time modulo one. For $`s=3/8`$ and $`s=1/8`$ choose the first $`\tau\in[0,2/N]`$ with

```math
F_N(\tau)=s,\qquad
F_N(u)=\sum_{v\in V}\min(vu,2/N).
```

This is the expected number of original intervals that cover the initial time but cease to cover by displacement $`u\ge0`$. It is continuous, increasing up to its maximum and concave. Its value at $`2/N`$ is $`2|V|/N\ge1-o(1)`$ by almost coverage.

An interval covers both times exactly when the midpoint passes the centered test

```math
|N(v\theta-n)|\le a_v,\qquad a_v=(1-Nv\tau/2)_+,
```

up to null events. Here $`\theta`$ is the midpoint, again uniform modulo one. Since $`a_v/v`$ is nonincreasing in the speed, the intervals at each center remain nested in the same order. Thus in each election a common hit is present exactly when that center contributes to the elected common count.

Call the elected midpoint counts $`H,D`$ in $`W,S`$ respectively. The two-argument $`H(v,w)`$ will continue to denote pair height. Use the same notation for the counts in a joint limiting law, taking subsequences as needed. Write $`h,t`$ for their limiting means. These pass to the limiting law by the argument in [the common line calculation](common.md). With $`K=2-s`$ we have

```math
\begin{gathered}
h+t\le K,\qquad h\ge m-s,\qquad
\mathbb E(H)_3\le(K-t)^3,\\
\mathbb E (H)_i(D)_j=h^it^j
  \quad(i+j\le2\text{ or }(i+j=3,\ ij>0)).
\end{gathered} \tag{1}
```

Here $`(x)_j`$ denotes the falling factorial, $`(x)_0=1`$, and $`m`$ is the original winning mean in $`W`$. Indeed the total raw midpoint mean is $`2|V|/N-s\le K`$. Thus the sparse raw midpoint mean is at most $`K`$ minus the elected structural mean, proving the cubic bound by [the sparse estimate](sparse.md). The loss of sparse winners is at most the total raw loss. The factorial identities are proved in [the common line calculation](common.md).

## 2. A bound on the probability of no common interval

We claim that

```math
\Pr(H+D=0)\le s^2/2. \tag{2}
```

We give a version of the [last-departure argument](../return-pairs/mesh.md) using only the weak pair condition. Fix a positive integer $`J`$ and take $`x_0=0<x_1<\cdots<x_J=\tau`$ with $`F_N(x_j)=js/J`$. For $`0<\epsilon<1/J`$ take $`u_j`$ independently uniform on $`[x_j,(1+\epsilon)x_j]`$ for $`j\ge1`$, and $`u_0=0`$. The order is preserved because $`F_N((1+\epsilon)x_j)\le (1+\epsilon)F_N(x_j)<F_N(x_{j+1})`$ at $`j<J`$.

Write $`L_j`$ for the number of initial intervals lost at displacement $`u_j`$, $`R_j`$ for the intervals newly present there and $`M_j`$ for the indicator of no hit there. All counts in this paragraph use every raw interval. Then

```math
1_{\{H+D=0\}}\le\sum_{j=0}^J M_j+
  \sum_{j=1}^J(L_j-L_{j-1})R_j
```

with the counts before taking limits.
 If there was no common winning interval at $`\tau`$, there was no common raw interval either. Since $`u_J\ge\tau`$, every initial interval has departed by $`u_J`$. If none of the tested times misses, at the first step by which all have departed there is a positive departure increment and at least one arrival.

At fixed displacements the two counts in the product at $`j`$ have means

```math
F_N(u_j)-F_N(u_{j-1})\le s/J+\epsilon s,
  \qquad F_N(u_j)\le (1+\epsilon)js/J.
```

For a pair $`a,b`$ of speeds with $`H(a,b)>CN`$ the two interval tests are single subintervals of translates of the original intervals. Their intersection probability differs from the product by $`O(1/(N H(a,b)))`$. Indeed the overlap function on the difference mesh has variation at most twice the smaller original length, and the mesh multiplicity is $`\gcd(a,b)`$. Summing the errors costs $`O(1/C)`$.

For each remaining pair, average over $`u_j`$. The cost is $`O(1/(\epsilon N^2))`$ by the [averaged interval argument](turnover.md#2-the-averaged-interval-bound), since the first count requires a departure by $`u_j`$ and the second an arrival at $`u_j`$. The estimate holds also on the diagonal. Hence all these pairs cost $`o_{C,\epsilon}(1)`$.

Taking expectations and passing to the limit at fixed $`C,\epsilon,J`$ removes all the miss terms by stationarity. Then send $`C`$ to infinity and $`\epsilon`$ to zero. This bounds the left side of (2) by $`s^2(J+1)/(2J)`$. Let $`J`$ tend to infinity to get (2).

## 3. A lower bound on the common structural mean

At $`s=3/8`$ we have

```math
t>1/2.
```

This remains true for every smaller displacement, by the containment of the midpoint windows.

Indeed for all nonnegative integers $`x,y`$,

```math
\begin{aligned}
  1_{\{x+y=0\}} \ge P(x,y)
  ={}&1-x-y+\tfrac7{20}(x)_2-\tfrac1{20}(x)_3\\
  &+y(\tfrac9{10}x-\tfrac14(x)_2)-\tfrac3{40}x(y)_2.
\end{aligned}
```

At $`y=0`$ this is the comparison with $`(1-x)(4-x)(5-x)/20`$. At $`y=1`$ the polynomial is $`-x(x-2)(x-3)/20`$. Its forward difference in $`y`$ from any $`y\ge1`$ is at most

```math
-1+\tfrac34 x-\tfrac14(x)_2=-(x-2)^2/4.
```

Apply this at $`x=H`$ and $`y=D`$, take expectations, replace $`\mathbb E(H)_3`$ by its upper bound and subtract $`s^2/2`$. The result

```math
F=1-h-t+\tfrac7{20}h^2-\tfrac1{20}(K-t)^3+
  t(\tfrac9{10}h-\tfrac14h^2)-\tfrac3{40}h t^2-s^2/2
```

must be nonpositive. Write $`h=K-t-\Delta`$ with $`\Delta\ge0`$. At fixed $`\Delta`$ this is concave on $`t\ge0`$, since the coefficients of $`t^2,t^3`$ are $`-33/320-17\Delta/40`$ and $`-1/8`$. At $`t=0,1/2`$ respectively we obtain

```math
\frac{147}{10240}-\frac{11\Delta}{80}+\frac{7\Delta^2}{20},
  \qquad
  \frac{7}{2048}+\frac{\Delta}{16}+\frac{9\Delta^2}{40}.
```

Both are positive since the discriminant of the first is $`-61/51200`$. This excludes the whole interval.

At $`s=1/8`$ the mean $`t`$ is at least its value at $`s=3/8`$ by monotonicity at a common midpoint. By the bound $`m\ge1`$ of [the sparse inputs](inputs.md), the remaining domain is therefore

```math
7/8\le h\le11/8,\qquad 1/2\le t\le15/8-h.
```

The [profile argument](profiles.md) will contradict (2) throughout this domain.
