# Horizontal observations on the sample

[Main results and proof index](README.md)

[Sampling statement](README.md#2-local-sampling)

## 1. One-line information

Pass to subsequences as needed throughout. For every $`d\in\mathbb N`$ define

```math
e_{d,N}(k)=1_{\{k/d\in A_N,\ (k,d)=1\}}
```

at positive integers, zero otherwise. Extract for all $`d`$ the limits

```math
\frac1{dN}\sum_{k>0}e_{d,N}(k)\delta_{(k/(dN),k)}
\ \longrightarrow\ f_d(x,J)\,dx\,dJ \tag{1}
```

on compact positive boxes and $`\widehat{\mathbb Z}`$. Comparison with all indices gives $`0\le f_d\le1`$, supported on $`(J,d)=1`$. Tightness in [the hypotheses](README.md#1-setup) gives

```math
\sum_d d\int f_d=\lim_N |A_N|/N\le1.
```

With the extra assumption (5) there we also have $`\sum_d d\int x f_d<\infty`$ by finite truncation.

Use the ordinary grid frame of points $`(k/N,N(k\Theta+h))`$ with all integral $`k,h`$, retaining all principal levels. We may take $`\Theta`$ uniform modulo $`N!D_N`$. For any fixed collection of levels this gives the same law as uniform time modulo $`N!`$ eventually, since translation by $`N!`$ changes only the vertical indices, preserving them at the required levels. For any fixed finite $`D\subset\mathbb N^2`$ use the horizontal test

```math
B_{D,N}(k)=\prod_{(r,d)\in D}(1-e_{d,N}(rk)).
```

Apply [horizontal transport, §1](../shifted-diagonal/transport.md#1-reading-a-horizontal-index). The construction there uses countably many horizontal tests and allows this enlarged list verbatim. We recall the resulting facts, writing $`y`$ for the scaled position of a numerator.

* Use the inverse limits $`\mathcal U,\mathcal V`$ of the coefficient spaces in two and one variables, respectively, with restriction $`R_c`$ to each integral column and one-variable Haar law $`\nu`$. Conditional on the ordinary frame with all levels, the coefficients $`z\in\mathcal U`$ in chart coordinates have compatible Haar law, so $`R_c z`$ has law $`\nu`$ for each nonzero $`c`$.
* Conditional on these ordinary and structured data, the lists of bits at distinct rational lines are independent. The conditional probability that every indicated bit vanishes on the multiples of a position $`c`$ of positive numerator position $`y`$ is

```math
H_D(y,J_c,R_c z), \tag{2}
```

where $`J_c`$ is its original horizontal index at all levels. This holds simultaneously for the countable choices. For $`D=\{(1,d)\}`$,

```math
\int (1-H_D(y,J,w))\,d\nu(w)=f_d(y/d,J). \tag{3}
```

* Let $`V_N(k)`$ be the one-variable coefficient at horizontal index $`k`$, formed at each stage by substituting $`kX`$ for the index in the independent scalar monomials. The horizontal measures $`N^{-1}\sum_{k>0}\delta_{(k/N,k,V_N(k))}`$ tend on compact positive boxes to $`dy\,dJ\,d\nu`$. With weight $`B_{D,N}(k)`$ they tend to $`H_D(y,J,w)\,dy\,dJ\,d\nu(w)`$. In particular the latter formula with (1) proves (3).

## 2. The strip and its residues

First use all pairs from [the sampling rule](README.md#2-local-sampling) before imposing coprimality. Then $`s=j/N`$ tends to the uniform law on $`I`$ and $`(j,v)`$ at all principal levels to an independent pair $`(\alpha,\beta)`$ of uniform profinite integers. Indeed at each fixed modulus the interval of $`W_N`$ choices of $`v`$ averages uniformly over residues and the same holds for the consecutive choices of $`j`$.

The cost of a common divisor $`h>H`$ is $`O(1/H)`$, uniformly for large $`N`$. For $`h\le W_N`$ there are $`O((N/h)(W_N/h))`$ pairs divisible by $`h`$. For $`h>W_N`$ a pair of multiples requires

```math
0< j/h\ll_I N/h,\qquad \|\lambda(j/h)\|\le W_N/h.
```

Each such index has $`O(1)`$ possible values of $`v/h`$. The residues of $`\lambda(j/h)`$ at these positive integer indices are separated from one another and from zero by $`\gg_{\lambda,I} h/N`$. This gives the same bound $`O(N W_N/h^2)`$ even if the right side is small. Summing and normalizing gives the claim. Therefore the probability of coprimality tends to $`1/\zeta(2)`$. Joint limits with any other data may be restricted to coprime pairs by conditioning on the limiting pair being primitive, first imposing the test at finitely many primes.

## 3. Transport along a column

For each column $`c=(m,n)`$ with $`l=m+\lambda n>0`$, record the bits $`e_{d,N}(mj+nv)`$ for all $`d`$. Along with them and the variables of §2 take limits of the two-variable coefficient $`z_N(j,v)\in\mathcal U`$, obtained by substituting $`j X_1+v X_2`$ in the same scalar monomials as $`V_N`$. Then

```math
R_c z_N(j,v)= V_N(mj+nv).
```

Denote the limiting bits by $`b_{c,d}`$ and the limiting coefficient by $`z`$. For each **primitive** $`c`$ of positive $`l`$,

```math
\begin{aligned}
  \mathcal L(R_c z\mid s,\alpha,\beta)&=\nu,\\
  \mathbb E\left[\prod_{(r,d)\in D}(1-b_{rc,d})
    \,\middle|\,s,\alpha,\beta,R_c z\right]
  &=H_D(ls,J_c,R_c z),\qquad J_c=m\alpha+n\beta.
\end{aligned} \tag{4}
```

To prove this before imposing coprimality, complete the row $`(m,n)`$ to a fixed unimodular integral matrix with second row $`(r_0,s_0)`$ and apply it to $`(j,v)`$, writing the outputs as $`k,h`$. At fixed $`k`$, $`j=s_0 k-nh`$ and

```math
v-\lambda j=l h-(r_0+\lambda s_0)k.
```

The strip condition is $`-1<v-\lambda j\le W_N-1`$, so it admits $`W_N/l+O(1)`$ consecutive choices for $`h`$, uniform in each fixed residue modulus up to bounded counting errors. Also $`k/N=l(j/N)+O_c(W_N/N)`$. Thus restricting $`j/N\in I`$ amounts to $`k/N\in l I`$ up to $`O_c(W_N^2)`$ pairs near the boundaries, a negligible fraction.

Use the last item of §1, with and without the horizontal weight, and the uniform additional residue of $`h`$. The factors $`W_N/l`$ from counting and $`l`$ from $`dy=l\,ds`$ cancel after normalization by the number of pairs. The unimodular change is invertible at each residue level. This gives (4), first on finite levels and then by conditional expectation limits. It remains valid under the primitive-pair conditioning in §2. The first equation extends to all positive multiples by Haar preservation under polynomial substitution.

Finally allow the extra row $`(-a,-b)`$, where $`b=(va-1)/j`$. Enlarge $`D_N`$ to $`N!D_N`$ when taking the lift of $`a`$. This does not change any of the tested events. At each fixed residue level the row is eventually uniform among the completions to determinant one. Indeed changing $`a`$ by $`j`$ changes $`b`$ by $`v`$ and the multiples of a primitive row give exactly the differences of all completions. Consequently the limiting rows $`(\alpha,\beta),(\gamma,\delta)`$ form a Haar matrix in $`\mathrm{SL}_2(\widehat{\mathbb Z})`$ and the completion is conditionally uniform given the first row and all other limiting observations. We may thus include the second row in both conditionings of (4).
