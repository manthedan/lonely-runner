# Integer matrices in a compact frame chart

[Main results and proof index](README.md)

## 1. The phase variables

We use the [setup of the theorems](README.md). Condition (1) implies the absence of nonzero bounded relations for each presentation. It also implies noncomparability between different factors, even after extraction. Indeed a comparison as in [Bases (1)](../progressions/bases.md#1-presentations) would send a bounded horizontal vector of one to a bounded vector in the other up to a fixed denominator, preserving the speed. The cost of clearing this denominator is fixed. This would contradict (1). Thus we may use the unmarked and nilmanifold observation laws. Fixed integral changes and restrictions of the offset bases preserve (1) as well.

Use a principal level $`m`$. Regard the frame as a function of phases $`(\theta,\phi)`$ modulo $`m`$, with matrix

```math
M(\theta,\phi)=
  \begin{pmatrix} B&0&0\\ N\theta&N&N\phi\\0&0&I_r\end{pmatrix}.
```

Here $`\theta,\phi`$ are rows of lengths $`d,r`$. The actual phases are $`t(aB,h^T)`$. Increasing a phase by $`m`$ effects an integral vertical shear trivial modulo $`m`$ and leaves horizontal and layer indices unchanged.

For any fixed compactly supported continuous test in a local frame chart with bounded arbitrary colors at finitely many columns, we may replace **all** phases by independent uniform variables modulo $`m`$, with error $`o(1)`$ in its mean. This statement is for the unweighted law of the observations. We do not make the replacement in expectations containing the sparse count.

In fact, changing each phase by at most $`\epsilon/(N L_{ij})`$ acts by left multiplication by an element of distance $`O(\epsilon)`$ from the identity of the frame group. For the horizontal row use $`\|N\Delta\theta\,B^{-1}\|\ll\epsilon`$, by the basis assumption. The marks follow the columns without changing. Thus a test in a compact chart, extended by zero with continuous cutoff, changes uniformly by $`o_{\epsilon\to0}(1)`$ for bounded products of colors with continuous frame weights. The same holds for continuous functions of finitely many marks from fixed compact alphabets.

Convolve in the individual phase variables with probability Fejér kernels of orders $`\lceil C N L_{ij}\rceil`$. Their mass outside the indicated ranges is $`O_m(1/(C\epsilon))`$ per coordinate, by the inverse square bound on the kernel. For fixed $`C`$ the convolved test has exactly the product average on the phase curve for large $`N`$, by (1) and character orthogonality. Take $`\epsilon`$ small and then $`C`$ large. This proves the replacement. In particular independent phases have the same limiting uncolored Haar law. Tests restricted to a compact chart with Haar-null boundaries may also be used by approximation. Ordinary frames can be refined to any fixed higher principal level, including one depending on a fixed finite set of primes.

## 2. Unfolding a chart

We describe one factor for independent phases. Use a compact chart in the principal space $`G/\Gamma(m)`$ of the [index observations](../index-colors/observations.md). Test by a continuous compactly supported function $`f`$ of a representative supported in the chart, times any bounded function of the original horizontal indices of that frame. The representative has form $`M(\theta,\phi)\gamma`$ with $`\gamma\in\Gamma(m)`$. Let $`J\in\mathbb Z^{d\times D}`$ be the top $`d`$ rows of the linear part of $`\gamma`$ and $`H\in\mathbb Z^{d\times r}`$ its corresponding offset entries. Write $`T=(J,H)`$, $`k=D+r`$. Thus the original horizontal index at an arbitrary column $`u`$ in this frame is $`Tu`$. In the chart $`|T_{ij}|\le C_f L_i`$.

The matrices $`T`$ used satisfy

```math
T\equiv(I_d,0,0)\bmod m,\qquad
\gcd\{\text{maximal minors of }J\}=1. \tag{2}
```

For such a $`J`$ let $`c(X)`$ be the column of signed cofactors of the last row for the top rows $`X=BJ`$. Then $`c(X)=c(J)/N`$ and $`c(J)`$ is primitive.
The final linear row $`n`$ of $`\gamma`$ must satisfy $`n c(J)=1`$ and $`n\equiv e_D^T\bmod m`$. A solution exists by (2), since the congruence alone gives $`1`$ modulo $`m`$ and the column is primitive. All solutions are $`n_0+m z J`$ with $`z\in\mathbb Z^d`$, since one unimodular completion gives an integral basis. The last offset row varies independently over $`m\mathbb Z^r`$.

Sum over the representatives and integrate $`\theta,\phi`$ on the cube of side $`m`$. At fixed $`T`$ the sum over the linear completions unfolds $`\theta`$ into $`\mathbb R^d`$. For each $`\theta`$ the offset row unfolds the other variables to a free row $`u\in\mathbb R^r`$ with Jacobian $`N^r`$, absorbing the term $`N\theta H`$. The row $`y=N(\theta J+n_0)`$ runs over $`y c(X)=1`$ with volume Jacobian $`N^d|c(J)|=N^D|c(X)|`$, by the sum of squared minors. Thus the expectation with an additional bounded factor $`b_N(T)`$ on the indices equals

```math
\frac{1}{m^{d+r}N^k}
\sum_{T\text{ satisfying (2)}} b_N(T)\,\Psi_f(BT), \tag{3}
```

where with $`X'=BH`$,

```math
\Psi_f(X,X')=\frac1{|c(X)|}\int_{y c(X)=1}\int_{\mathbb R^r}
f\begin{pmatrix}X&X'\\ y&u\\0&I_r\end{pmatrix}
\,du\,d\sigma(y).
```

Here $`d\sigma`$ is Euclidean measure on the hyperplane. This is a continuous compactly supported weight, extended by zero at singular $`X`$. On its support $`|c(X)|`$ is bounded below since $`y`$ is bounded. The empty-offset conventions give the same calculation for $`r=0`$.

## 3. The primitivity condition

In (3) one may test primitivity only at primes up to a fixed $`P`$, at an error tending to zero as $`N\to\infty`$ and then $`P\to\infty`$ for uniformly bounded $`b_N`$. It suffices to count in a full product box $`|J_{ij}|\le C L_i`$, since there are $`O(N^k)`$ matrices $`T`$ in the full box. Draw the entries independently and uniformly in their ranges.

Expose rows in order of increasing $`L_i`$. At step $`i`$ let $`L`$ be the current length parameter, so every preceding entry is $`O(L)`$. For each prime $`p>P`$ charge failure of independence modulo $`p`$ to the first failing row. For $`p\le L`$ the conditional chance on a previously independent prefix is $`O(p^{-(D-i+1)})`$ by solving for $`D-i+1`$ entries, each with largest atom $`O(1/p)`$ modulo $`p`$. Their sum is $`O(1/P)`$ because $`i\le d=D-1`$.

For $`p>L`$, take any nonzero $`(i-1)`$-minor $`\Delta`$ of the preceding rows, or $`1`$ for an empty prefix. If none exists no prime can first fail at this step. Only $`O(1)`$ primes above $`L`$ divide $`\Delta`$, since $`|\Delta|\ll L^{i-1}`$. For each such prime with independent prefix, solve at least one constraint using another pivot minor. Its cost is $`O(1/L)`$.

For the other primes use two of the columns outside $`\Delta`$. Conditional on the new pivot entries, the two enlarged minors are $`\pm\Delta x+c`$ and $`\pm\Delta y+c'`$ with $`x,y`$ independent remaining entries. The first is zero over the integers with probability $`O(1/L)`$. Otherwise its size $`O(L^i)`$ leaves $`O(1)`$ prime candidates larger than $`L`$. Each forces a residue for $`y`$ at cost $`O(1/L)`$. This proves the assertion, uniformly as the sides tend to infinity at unrelated rates.

## 4. Forms on the index matrices

In particular, in a compact chart an unweighted product can be tested by (3) using finitely many residue classes of $`T`$, up to arbitrarily small errors. Also $`\Psi_f(BT)`$ can be approximated uniformly by bounded combinations of box indicators in the entries $`T_{ij}/L_i`$, using a fixed grid. This follows from uniform continuity and the bounds on the unit columns of $`B`$, without any convergence requirement on the unit columns. A joint chart uses the corresponding product calculation, approximating continuous frame weights by finite sums of products.

We will use changes of frame given by fixed rational matrices on a sufficiently fine principal cover. On each smaller chart the relevant column then has horizontal index $`T u`$ for a fixed rational column $`u`$. Indeed the extra transformations on the **left** in the prime calculations preserve horizontal coordinates, while on the **right** we use rational changes of columns. The integral recharting matrices are locally constant where both charts are specified. On compacta finitely many charts suffice for any fixed collection of transformations, by proper discontinuity. We may insert a partition of unity and use the formula above on each, also for chart restrictions with Haar-null boundaries by approximation. When a compact target chart is used without a source cutoff, we may first cut off to an arbitrarily large compact part of the source, since the estimates in this chapter are unweighted. Thus colors at different transformations can be tested together as bounded functions of rational forms $`T u`$.
