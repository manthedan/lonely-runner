# Multiplicative energy of an interval and an arbitrary set

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Let $`p`$ be prime, let $`\mathcal M\subseteq\mathbb F_p^*`$ have size $`M\ge1`$, and take an integer $`1\le H<p`$. Write

```math
J(H,\mathcal M)=\#\{(a,b,u,v):1\le a,b\le H,\ u,v\in\mathcal M,\ au\equiv bv\pmod p\}.
```

The $`HM`$ diagonal solutions give an immediate lower bound. For each fixed positive integer $`K`$ we prove

```math
\boxed{\displaystyle
  M\le p^{K/(2K+1)},\qquad H^K M\le p
  \quad\Longrightarrow\quad J(H,\mathcal M)\le HM p^{o(1)}.}
```

For example, when $`M\le p^{0.38}`$ this applies throughout $`H\le p^{0.31}`$ by taking $`K=2`$. If every prime factor of each multiplier is at most $`(p/M)^{1/K}`$, the corresponding restricted count satisfies the same upper bound throughout $`HM\le p`$ under the same size condition on $`M`$.

## 1. Uniform bound with a main term

Put $`m=\log_p M`$, $`h=\log_p H`$, $`L=1-m`$ and

```math
D_j(m)=\frac12\left(\frac{m}{j}-\frac{L}{j+1}\right),
  \qquad j=1,2,\ldots.
```

For $`t>0`$ put $`n=\max(1,\lfloor1/(2t)\rfloor)`$ and define

```math
\Delta(m,t)=\max\left(0,D_{n+1}(m),\min\left(D_n(m),t-\frac{L}{n+1}\right)\right).
```

Set $`\Delta(m,0)=0`$ and write $`\Delta_*(m,h)=\Delta(m,\min(h,1-h))`$. Uniformly,

```math
\boxed{\displaystyle
  0\le J(H,\mathcal M)-\frac{H^2M^2}{p}
  \le HM p^{\Delta_*(m,h)+o(1)}.} \tag{1}
```

The same statement holds with $`p-1`$ in the denominator of the main term. A factor $`p^{o(1)}`$ allows a loss at most $`p^\epsilon`$ for every fixed $`\epsilon>0`$ and all sufficiently large $`p`$. The excess exponent satisfies $`\Delta_*(m,h)\le (3m-1)_+/4`$, with $`v_+=\max(v,0)`$. Some values are

```math
\Delta_*(0.38,0.31)=0,\qquad
\Delta_*(0.45,0.15)=1/160,\qquad
\Delta_*(1/2,4/5)=1/30.
```

A direct counting argument proves (1) with $`\Delta(m,h)`$ in place of $`\Delta_*(m,h)`$. The two exponents agree for $`H\le\sqrt p`$. Finite additive Fourier completion gives the sharper long-interval bound.

## 2. Weights, shifts and smooth multipliers

Let $`I`$ be a set of $`H`$ consecutive residues modulo $`p`$, and let $`\alpha`$ be a complex function on $`\mathbb F_p^*`$ supported on at most $`M`$ residues. Use counting measure. For $`I=[1,H]`$, and for any translate when $`H\ge\sqrt p`$,

```math
\sum_{z\in\mathbb F_p}
  \left|\sum_{u\ne0}\alpha(u)1_I(z/u)
  -\frac Hp\sum_{u\ne0}\alpha(u)\right|^2
  \le H p^{\Delta_*(m,h)+o(1)}\|\alpha\|_2^2. \tag{2}
```

Here the sum includes zero even when $`0\in I`$. For arbitrary translates with $`H<\sqrt p`$ the same bound holds with an additional $`M p^{o(1)}\|\alpha\|_2^2`$ term. For $`I=[1,H]`$ the variance on the nonzero residues, centered at its own mean, is unchanged on replacing $`H`$ by $`p-1-H`$. This allows the shorter length near the end of the range.

For $`y\ge1`$ let $`J_y(H,\mathcal M)`$ denote the count restricted to multipliers $`a,b`$ having only prime divisors at most $`y`$. For every fixed positive integer $`K`$ and $`y\le(p/M)^{1/K}`$,

```math
J_y(H,\mathcal M)
  \le p^{o(1)}\left(\frac{H^2M^2}{p}+HM p^{(K D_K(m))_+}\right).
```

## 3. Comparison

For this same $`J(H,\mathcal M)`$, [Banks and Shparlinski, *Congruences with intervals and arbitrary sets*, Theorem 2.1](https://arxiv.org/pdf/1907.03943#page=2) give the upper bound

```math
J(H,\mathcal M)\ll
\begin{cases}
  H^2M^2/p+HM p^{o(1)} & H>p^{2/3},\\
  H^2M^2/p+HM^{7/4}p^{-1/4+o(1)}+M^2
  & H<p^{2/3},\ M>p^{1/3},\\
  HM p^{o(1)}+M^2 & H<p^{2/3},\ M<p^{1/3}.
\end{cases}
```

The inequalities here use the fact that $`p^{1/3}`$ and $`p^{2/3}`$ are nonintegers. Their theorem uses an implied constant. In the same paper [equation (1.3)](https://arxiv.org/pdf/1907.03943#page=1) records a coefficient-one main term with error $`O(HM^{3/2}\log p)`$.

For $`H<p^{2/3}`$, (1) removes the separate $`M^2`$ term and the exponent formula can reduce the other error as well. For example, at limiting exponents $`(m,h)=(0.38,0.31)`$ the displayed comparison gives $`p^{0.76+o(1)}`$, while (1) gives $`p^{0.69+o(1)}`$. For $`H>p^{2/3}`$ the first line of their theorem already gives an upper bound with an $`HM p^{o(1)}`$ summand. Formula (1) estimates the difference from the specified main term, with a possibly positive loss exponent.

## 4. Proof map

1. [Factoring the multipliers](powers.md) proves both counting bounds by maximizing the coprime-pair count over small scales. Splitting the maximizing multipliers into factors permits a separate moment order for each factor size. A sums-of-squares identity combines the moments. The last section gives the weighted form.
2. [The main term and translated intervals](intervals.md) counts lattice points on parallel lines. Summing the resulting error uses only the short-interval bound from the first chapter. This also treats short translated intervals and complementation.
3. [A sharper error for long intervals](completion.md) uses the first chapter directly. The Fourier coefficients of a long interval reduce the problem to positive interval counts beginning at length approximately $`p/H`$ on the inverse set. This proves (1) and (2).

## 5. Finite checks

Run with standard Python 3.10 or later in this directory, with assertions enabled.

```sh
python3 -IB check_energy_powers.py
python3 -IB check_energy_intervals.py
python3 -IB check_energy_completion.py
```

* [Power checks](check_energy_powers.py) cover 600 exponent cells, 7,200 moment costs, 634 cases of the diagonal range, 4,095 Gram inequalities and 94,206 smooth interval counts.
* [Interval checks](check_energy_intervals.py) cover 113,004 lattice counts at or above the shortest vector length, 10,542 below it and 3,680 complementary interval cases.
* [Completion checks](check_energy_completion.py) cover 102,960 exponent comparisons, 3,000 translated intervals including 1,849 containing zero, and 17,118 signed frequency bands.

The exponent and counting checks use exact arithmetic. The Fourier sums use numerical tolerances. These calculations test finite steps of the proofs. The uniform limiting arguments are separate.
