# Multiplicative conductors and simultaneous projections

[Main results and proof index](README.md)

Write $`U_q=(\mathbb Z/q)^\times`$, including the trivial group for $`q=1`$. The averaging projection from $`U_q`$ to the functions lifted from $`U_r`$, $`r\mid q`$, is conditional expectation over each residue modulo $`r`$. The projection onto **conductor $`r`$** is its part orthogonal to all proper divisors of $`r`$. By CRT it averages down to $`U_r`$ and then applies, for each prime power $`p^j\parallel r`$, the identity minus averaging over the lifts of the reduction to $`p^{j-1}`$. Thus these are orthogonal projections summing to the identity. Their $`L^1`$ and $`L^\infty`$ norms for uniform probability are at most $`2^{\omega(q)}`$. Complex conjugation or replacing an argument by a unit multiple preserves the spaces. The projections are self-adjoint also for bilinear pairing.

Use $`Y=NH`$, with $`H\to\infty`$, $`N=H^{\omega(1)}`$, and allow a bounded range of powers of $`H`$ for all moduli under discussion. Original labels lie in $`[cY,CY]`$. For a set of at most $`\mu N`$ labels with $`H^{-B_*}\le\mu\le1`$ for fixed $`B_*>0`$ write

```math
\mu_k=\#\{v:k\mid v\}/N.
```

Assume that for the fixed modulus range and the larger products of two such moduli, every label has at most $`H^{o(1)}`$ divisors in range. In particular $`\sum_{k,e}\mu_{ke}\lesssim\mu`$ for the moduli we use, by the ordinary divisor estimate on $`ke`$.

Take a weight $`f(v)`$ of size at most $`H^{o(1)}`$ on the labels. Fix a large power $`H^B`$ for a mesh in the real coordinate $`x=v/Y`$ of step $`H^{-B}`$. Replace each label by uniform mass on its mesh interval and use the same mesh for all tests. In a calculation involving smooth phases of polynomially bounded derivatives, the resulting error is smaller than any needed power by taking $`B`$ sufficiently large once. All moment estimates below are valid with this mesh.

## 1. Estimates across conductors

Fix $`k`$. For a modulus $`r`$, take the labels $`v=kw`$ with $`(w,r)=1`$. Place density $`f(v)/N`$ times the uniform mesh mass at $`(w\bmod r,x)`$, with the sum over labels understood. For clarity, “uniform mesh mass” for one label means the probability density $`H^B`$ on its own mesh interval. On the unit coordinate project this density to conductor $`r`$, obtaining $`g_r`$. We may additionally require $`e\mid w`$ for a fixed divisor $`e`$, in which case write $`g_{r,e}`$. Define

```math
T=H/k,\qquad
m_{r,e}=\|g_{r,e}\|_1,\qquad P_{r,e}=(T/r)^{-1}\|g_{r,e}\|_2^2.
```

All norms of densities use ordinary counting times Lebesgue measure. We have

```math
\begin{aligned}
  &m_{r,e},P_{r,e}\lesssim \mu_{ke},\\
  &\sum_r P_{r,e}\lesssim \mu_{ke},\qquad
    \sum_r m_{r,e}^2\lesssim\mu_{ke}+H^{-B_0}.
\end{aligned}\tag{1}
```

Here $`B_0`$ can be any fixed exponent, and the conductor range may start at one. The individual bounds follow since before projection the density in any residue and mesh interval is $`\lesssim T/r`$ by counting integers, and the projection costs a subpower factor.

For the simultaneous estimates we use the following orthogonality. Extend a conductor-$`r`$ function on $`U_r`$ to all residues by zero off the units. If $`p^a\parallel r`$, its conditional mean after removing the last $`p`$ digit is zero. For $`a=1`$ this uses the extension by zero. Thus over a common periodic variable $`w`$, different conductors are orthogonal. This can also be used in any fixed product of tests. Its mean vanishes if for some prime the highest positive exponent occurs just once. Within any mesh interval in $`x=kw/Y`$, replace the average on consecutive integers $`w`$ by its full-period mean. For any fixed number of factors the period is at most a fixed power of $`H`$, whereas the number of integers per mesh interval grows faster than any such power. All errors in sums of polynomially many bounded tests, even with polynomially bounded weights, are smaller than every fixed negative power.

For the square bound test against the sum over $`r`$ of the zero-extended functions $`(r/T)\overline{g_{r,e}}`$. Pairing with our label weights recovers exactly $`\sum_r P_{r,e}`$ by self-adjointness. By Cauchy over the labels the square of this quantity is at most

```math
H^{o(1)}\mu_{ke}
  \left(\frac1N\sum_{w:\ kw/Y\ {\mathrm{in\ the\ mesh}}}
  \left|\sum_r (r/T) g_{r,e}(w,kw/Y)\right|^2\right).
```

The parentheses equal $`\sum_r P_{r,e}`$ up to negligible error by the preceding observation since there are $`T\,dx`$ normalized integers in a real interval $`dx`$. The negligible error may be kept as $`H^{-B_0}`$ throughout if the label mass is extremely small. Alternatively direct Cauchy for the endpoint errors bounds them by $`o(1)\sum P_{r,e}`$ using the exact norms in the mesh cells, giving (1) without this term in the square bound.

More explicitly use complete mesh cells, setting the density to zero on unoccupied ones. For a cell with $`n`$ consecutive integers $`w`$, write $`V_r`$ for the periodic mean square of $`(r/T)g_{r,e}`$ extended by zero. For each pair of moduli, the error when replacing the cell average by the period mean is $`O(\operatorname{lcm}(r,r')\sqrt{V_rV_{r'}}/n)`$, by bounding the partial period using Cauchy over a whole period. Summing over pairs costs $`o(1)\sum_r V_r`$ since their number and periods are polynomially bounded while $`n=H^{\omega(1)}`$. For higher moments likewise take periods separately for each fixed tuple.

To bound the first norms over a set of $`Z`$ conductors, test with the zero-extended projection of the sign of each density (use the complex conjugate phase for pairing). These functions have subpower sup norm. For every fixed integer $`\ell\ge1`$ the $`2\ell`$-th moment of their sum in a common period at any fixed real mesh cell is

```math
\lesssim Z^\ell. \tag{2}
```

To verify the count in this assertion, in a tuple of $`2\ell`$ moduli group each maximal prime power according to the subset of indices at which that power occurs. All the nonempty groups of indices used have at least two members. Let $`b_J`$ be the product of the prime powers assigned to $`J`$. For a fixed index $`i`$, the product of its incident $`b_J`$ divides its modulus. Once all $`b_J`$ are chosen, the remaining lower powers in the various moduli give at most $`H^{o(1)}`$ choices, since each divides the product of the $`b_J`$. For each $`i`$ the number of possible tuples of the incident $`b_J`$ is at most $`Z H^{o(1)}`$ by divisor counting. The number of compatible assignments is at most the product of the square roots of these bounds. Indeed sum the product of the incident-list indicators over the variables one at a time. Each variable occurs in at least two factors, so Hölder in that variable followed by $`\ell^{d}\le\ell^2`$ in norm for $`d\ge2`$ replaces each involved factor by its $`\ell^2`$ norm in this variable. Iterate. This proves (2).

Pairing the tests against the labels and applying Hölder gives

```math
\sum_{r\ {\mathrm{tested}}}m_{r,e}
  \lesssim \mu_{ke}^{1-1/(2\ell)} T^{1/(2\ell)}\sqrt Z.
```

For $`\mu_{ke}\le1`$, square this on each dyadic level of the norms above a sufficiently small fixed negative power, then let $`\ell`$ be arbitrarily large. This proves the last part of (1). In this argument the quantifier $`N=H^{\omega(1)}`$ allows the period replacement for every fixed $`\ell`$.

If the condition $`(w,d)=1`$ is appended with $`d`$ varying in the same range, write $`m_{r,d}^*,P_{r,d}^*`$ for the corresponding statistics after projection. Then

```math
\sum_{k,r}\sup_d P_{r,d}^*\lesssim\mu,\qquad
\sum_{k,r}\sup_d (m_{r,d}^*)^2\lesssim\mu^2. \tag{3}
```

Indeed for fixed $`k,r`$, Möbius expansion and Cauchy bound each supremum by a subpower times the corresponding sum over $`e`$. Use (1) and divisor sparsity for $`P`$. For the other sum keep the power of $`\mu_{ke}`$ from the preceding Hölder bound. For each fixed $`\ell`$ the cost up to subpower factors and negligible errors is at most

```math
\sum_{k,e}\mu_{ke}^{2-1/\ell}(H/k)^{1/\ell}
  \lesssim H^{1/\ell}\mu^{2-1/\ell}
  \le H^{(1+B_*)/\ell}\mu^2.
```

Let $`\ell`$ tend to infinity after taking limiting exponents. Individually $`m_{r,d}^*,P_{r,d}^*\lesssim\mu_k`$. The notation $`\mu(l)`$ below denotes the Möbius function.

## 2. A projected kernel

For an angle

```math
\theta=a/q+u/(YH),\qquad a\in U_q,
```

fix $`1\le Q\le H`$, group labels by $`k=(v,q)`$ so $`v=k w`$, and write $`q=k d r`$. We describe the conductor-$`r`$ component as a function of $`a`$. The original sum is

```math
\frac1{NH}\sum_v f(v)\sum_{h}\psi(Qh/H)e(hv\theta)
```

with fixed smooth positive-interval support for $`\psi`$. On this $`k`$ group the function factors through $`U_{dr}`$. Project on $`a`$ there. Averaging over the lifts of $`a_0\in U_r`$, for $`w`$ a unit modulo $`dr`$, gives

```math
\mathbb E_{a\in U_{dr}:\ a=a_0\bmod r} e(hwa/(dr))
  =
  \frac{d\varphi(r)}{\varphi(dr)}
\sum_{\substack{l\mid d\\(l,r)=1}}\frac{\mu(l)}l
{\mathbf{1}}_{d/l\mid h}\ e\big((h l/d) w a_0\bar l/r\big). \tag{4}
```

Here $`\mu(l)`$ is the Möbius function and $`\bar l`$ the inverse modulo $`r`$. To see this, exclude nonunits at primes of $`d`$ not dividing $`r`$ by inclusion-exclusion. For the term $`l\mid a`$ write $`a=l b`$ and sum over $`b`$ in a prescribed residue modulo $`r`$.

Projection to exact conductor $`r`$ now transfers to the $`w`$ coordinate, since in $`e(j w a_0/r)`$ multiplication by a unit on one side equals multiplication by the same unit on the other. Hence (4), up to the negligible mesh error, expresses the component as a sum of $`H^{o(1)}`$ terms of the form

```math
\frac{O(H^{o(1)})}{Qd}\,G(a_0\bar l,t),\qquad
L=H l/(Qd),\quad u/Q=Ut,\quad T=H/k, \tag{5}
```

where $`G`$ is (1) of [operators.md](operators.md), $`s=r`$, the density is the one for $`(m_{r,d}^*,P_{r,d}^*)`$. Indeed $`1/(lH)=1/(QdL)`$. Terms with very small $`L`$ vanish by the support, so the operator bounds apply. For the $`s=1`$ case we will use (5) only on large real offsets.
