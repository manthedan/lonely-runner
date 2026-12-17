# Counting configurations with short primitive dependencies

[Main results and proof index](README.md)

We need a counting lemma for integer labels that admit a common rational parametrization. The number of parameters is fixed, but the parameters and all the representing vectors may depend on the entire tuple.

## 1. The estimate

Fix $`r\ge1`$ and constants $`0<\delta<\alpha`$, $`C>0`$. Suppose nonzero integers $`h`$ of size at most $`N^C`$ carry nonnegative weights of total at most $`N^{\alpha+o(1)}`$ with each atom of weight at most $`N^{o(1)}`$. For a sufficiently large fixed $`K`$, the following ordered $`K`$-tuples have total product weight at most $`N^{K\alpha-\eta}`$ for some $`\eta>0`$.

* There exist rational row vectors $`v_1,\ldots,v_K\in\mathbb Q^r`$ with every $`r`$ of them independent and a common rational vector $`b`$ such that $`h_i=v_i b`$.
* For every $`r+1`$ positions, the unique primitive integer relation among their vectors has all coefficients of absolute value at most $`T=N^\delta`$.

Here primitive means that the coefficients have gcd one. The relation is taken up to common sign. We will obtain the stated saving whenever $`K\ge2r+1`$ and

```math
K(\alpha-\delta)>r\alpha+(r^2-2r)\delta.
```

Normalize the first $`r`$ vectors to the coordinate basis by a linear change, so $`b=(h_1,\ldots,h_r)^{\mathsf t}`$. Each other vector has the form

```math
v_j=a_j/q_j,\qquad a_j\in\mathbb Z^r,\quad
1\le q_j\le T,\quad \|a_j\|_\infty\le T,\quad (a_{j1},\ldots,a_{jr},q_j)=1.
```

Indeed use the relation with the first $`r`$ vectors. Once $`a_j`$ and the first labels are known, the nonzero integer $`a_j b=q_j h_j`$ has polynomial size. Its divisors specify the remaining $`q_j,h_j`$ up to $`N^{o(1)}`$ choices.

## 2. Reconstructing one vector

Consider $`r+1`$ of the remaining positions, indexed by a set $`I`$, and put

```math
P_i=\left|\det(a_j)_{j\in I\setminus\{i\}}\right|>0,\qquad i\in I.
```

Define

```math
G=\gcd_{i\in I}(q_iP_i),\qquad
D_i=\prod_{p\mid G} p^{v_p(P_i)},\qquad L_i=P_i/D_i.
```

The primitive relation has absolute coefficients $`q_iP_i/G`$ by the signed-minor formula. Thus $`L_i\le T`$ since $`L_i`$ divides this coefficient. Choose a position $`i`$ maximizing $`L_i`$.

We show that given the other $`r`$ vectors, the number of possibilities for $`a_i`$ is at most

```math
T N^{o(1)}.\tag{1}
```

We allow all bounded choices of signs in the minor identity

```math
\sum_{j\in I}\pm P_j a_j=0.
```

The number $`P_i`$ is known. Moreover

```math
G\mid P_i\prod_{j\ne i}q_j.
```

Indeed multiplying the minor identity by $`\prod_{j\ne i} q_j`$ proves the corresponding divisibility after a factor $`a_{i\nu}`$ is inserted, for each coordinate $`\nu`$. Inserting $`q_i`$ also suffices by definition of $`G`$, and primitivity removes these extra factors. Therefore $`G`$ and $`D_i,L_i`$ can be listed at subpower cost.

For each $`j\ne i`$, the part $`D_j`$ can also be listed at subpower cost. It is polynomially bounded and supported on the primes of a known polynomially bounded integer. There are $`O(\log N/\log\log N)`$ such primes by comparison with a factorial, and the sum of their exponents is $`O(\log N)`$. If the number of primes is $`l\ge1`$ and the exponent sum is at most $`m`$, the number of choices is bounded by $`\binom{m+l}{l}\le(e(m+l)/l)^l=N^{o(1)}`$. For $`G=1`$ all $`D_j`$ equal one.

The missing row must have integer entries. Hence

```math
\sum_{j\ne i}\pm D_j L_j a_j\equiv0\pmod{L_i}.
```

Here every $`D_j`$ is a unit modulo $`L_i`$. The number of choices of the $`r`$ residues $`L_j\bmod L_i`$ is exactly $`L_i`$. To see this, reduce the known matrix of the other $`r`$ rows to integral Smith form by unimodular operations. The product of the absolute diagonal entries is $`P_i=D_i L_i`$ with $`(D_i,L_i)=1`$. For a prime $`p\mid L_i`$ their valuations thus sum to $`v_p(L_i)`$, so the kernel modulo $`p^{v_p(L_i)}`$ has size $`p^{v_p(L_i)}`$. Multiply over the primes. For $`L_i=1`$ there is just one residue tuple. Since $`i`$ maximizes $`L_i`$, every $`L_j`$ lies in $`[1,L_i]`$ and each residue has a unique lift to this interval. This gives at most $`L_i\le T`$ choices once the signed $`D_j`$ are known. It specifies every $`P_j`$, and the minor identity determines $`a_i`$. This proves (1).

## 3. Reconstructing the tuple

Keep the first $`r`$ positions fixed. Repeatedly select any $`r+1`$ of the remaining positions, remove a position maximizing $`L_i`$ on that set and record its index and the other indices used. Stop when $`r`$ positions remain in addition to the first $`r`$. For fixed $`K`$ the index data have boundedly many possibilities.

Reverse the construction. The first $`r`$ labels cost weight at most $`N^{r\alpha+o(1)}`$. For the $`r`$ other positions left at the end, list the numerator vectors at cost $`N^{r^2\delta+o(1)}`$ and recover their denominators and labels by divisibility. Each of the $`K-2r`$ further positions costs at most $`N^{\delta+o(1)}`$ by (1) and divisibility. The individual weight bound applies each time. The total product weight is therefore at most

```math
N^{r\alpha+r^2\delta+(K-2r)\delta+o(1)}.
```

The chosen inequality on $`K`$ makes the exponent smaller than $`K\alpha`$ by a fixed positive amount.
