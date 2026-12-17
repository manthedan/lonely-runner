# A cubic bound on the rational arcs

[Main results and proof index](README.md)

Use the hypotheses of [Minor arcs](minor.md), $`Y=NH`$, $`\eta=\kappa/1000`$, and the smooth weights and truncated divisor condition in [Projection](projection.md). In the neighborhoods of rationals write

```math
B_Q(\theta)=\frac{1}{NH}\sum_v f(v)\sum_{h\ge1}\psi(Qh/H)e(hv\theta),
  \qquad \theta=a/q+u/(YH),\quad a\in U_q,\quad q,|u|\le H^A. \tag{1}
```

The smooth $`\psi`$ is supported in a fixed compact subinterval of $`(0,\infty)`$. We allow bounded families with uniform bounds at each derivative order. All assertions allow negating the phase, by changing the signs of $`a,u`$. Write $`X=H/Q`$, $`u'=u/Q`$.

On $`|u'|\le H^\eta`$ put $`Z_q(u)`$ equal to the sum of the **central** terms, those with $`q\mid v`$, and let $`Z_q=0`$ for other offsets. This function is constant in $`a`$. Let $`R=B_Q-Z_q`$. This chapter handles all of $`R`$ except its constant projection in $`a`$ when $`|u'|\le H^\eta`$. Measure on the arcs means ordinary $`\sum_q\sum_a\int du`$, corresponding to $`YH`$ times the angular integral. We write $`\lesssim`$ for a bound allowing $`H^{o(1)}`$ losses.

## 1. Preliminary size estimates

For any divisor in range let $`\mu_k`$ be its normalized number of multiples in the list. Then

```math
\sum_k\mu_k\lesssim\mu,\qquad
\mu_k\ll \min(\mu,H/k,(H^{1-\kappa}/k)^{1/4}). \tag{2}
```

The second inequality uses Cauchy on sums of multiples, which lie in an interval of length $`O(Y/k)`$ after division. In particular

```math
\sup_k k\mu_k^2\ll H^{1-\kappa/3},\quad
|Z_q|\lesssim\mu_q/Q,\quad \sum_{d\le H^A/n}\mu_{dn}\lesssim\mu_n. \tag{3}
```

For example the last two terms in the minimum cross at $`k=H^{1+\kappa/3}`$, giving the first estimate in (3). Also

```math
|R|\lesssim H^{-\kappa/4+\eta}. \tag{4}
```

To see this use the trivial bound if $`QH^{-1+\eta/2}`$ exceeds a fixed small constant. Otherwise the smooth average decays faster than any power outside

```math
\|v\theta\|\le QH^{-1+\eta/2}.
```

For the remaining labels choose the nearest integer $`m`$. The rows $`(v,m)`$ satisfy $`|v|\le C Y`$, $`|v\theta-m|\le QH^{-1+\eta/2}`$. If there are two independent rows, a reduced basis after scaling each coordinate of $`(v,v\theta-m)`$ by its bound shows that the doubled window contains $`O(NQH^{\eta/2})`$ lattice points. Indeed the second minimum is bounded and the determinant is comparable to $`1/(NQH^{\eta/2})`$. Thus the sumset of these labels has at most this cardinality. By Cauchy and the energy hypothesis there are $`O(NQ^{1/4}H^{-\kappa/4+\eta/8})`$ such labels. Each contributes $`\lesssim1/(NQ)`$. If there is only one direction and at least $`NH^{-1}`$ labels, their centers $`m/v`$ coincide at a rational of denominator $`O(H^2)`$ since all labels are multiples of that denominator. This rational must equal $`a/q`$ modulo one, by rational spacing and $`N=H^{\omega(1)}`$. This requires $`q\mid v`$ and $`|u'|\ll H^{\eta/2}`$, which excludes these terms from $`R`$. This proof works under arbitrary restrictions of the input labels.

## 2. Selecting the projected component

For $`|u'|>H^\eta`$ retain every conductor of $`B_Q`$ and otherwise retain the conductors $`r>1`$. These projections agree with those of $`R`$. Split into bands $`|u'|\asymp U`$ with one sign, including a bounded interval for $`U=1`$. For $`r=1`$ we use only $`|u'|>H^\eta`$. Let $`B_{q,k,r}`$ be the conductor-$`r`$ component on the group of labels with $`(v,q)=k`$, so $`q=kdr`$. Our claim is

```math
\sum_{q\le H^A}\sum_{q=kdr}
\int_{\mathrm{retained}}\sum_{a\in U_q}|B_{q,k,r}(a,u)|^3\,du
  \ll\mu H^{-\gamma} \tag{5}
```

for some fixed $`\gamma>0`$.

If this fails choose a sequence with normalized cubic cost at least $`\mu H^{-o(1)}`$. Comparability selections below are dyadic. All indices and real scales are bounded by fixed powers. The full measure with indices in (5) is at most $`H^{3A+o(1)}`$, by divisor counting. Thus levels below $`H^{-K}`$ are negligible for $`K=10(A+B_*+1)`$. Choose a sufficiently fine fixed mesh as in [Projection](projection.md) so that all discretization errors are negligible even after summing.

Restrict to a band $`U`$, a level $`|B_{q,k,r}|\asymp 1/F`$, and $`Z`$ triples of indices $`(k,d,r)`$ of comparable sizes. Here $`Z`$ without a subscript counts triples. For each triple, partition the contributing set by a largest term in (5) of [Projection](projection.md), choosing one such term with its multiplier parameter $`l`$ per triple. Restrict to comparable $`l`$, and put

```math
d_*=Qd,\qquad L=Hl/d_*,\qquad D=rU,\qquad T=H/k.
```

Writing $`t=u'/U`$, the associated operator $`G(c,t)`$ of [Two-sided estimates](operators.md) for $`s=r`$ has magnitude at least $`\delta\gtrsim d_*/F`$ at the reduced points, where $`c=a\bar l\bmod r`$. Let $`S`$ be the measure of this reduced set in counting measure on $`U_r`$ times $`du'=U\,dt`$. Take comparable $`S`$ and comparable $`m,P`$ from the projected density $`g`$. The trivial bound gives $`m\gtrsim H^{-K}`$ and by Cauchy $`P\gtrsim H^{-2K-1}`$, since the physical domain has measure $`O(r)`$. Very small $`S`$ is negligible by the polynomial upper bounds on all counts and integrands. Thus all the selections lose only subpower factors in total.

A reduced residue lifts at most $`kd`$ times and $`du=Q\,du'`$. For each fixed $`(k,r)`$ the multiplicity within the index family is $`O(d)`$, hence $`O(d_*)`$. By (3) of [Projection](projection.md) and the individual bounds,

```math
\mu F^3\lesssim Zkd_* S,\qquad
ZP\lesssim\mu\min(Z,d_*),\quad Zm^2\lesssim\mu^2\min(Z,d_*),
  \qquad m,P\lesssim\mu_k. \tag{6}
```

By (4) and the subpower projection norm, $`F\gtrsim H^{\kappa/4-\eta}`$. Use only the necessary measure, decreasing $`S`$ to $`\min(S,\mu F^3/(Zkd_*))`$ on each contributing set. This preserves (6) and makes its first inequality tight up to subpowers.

Take limits of all the bounded exponents on a subsequence, writing

```math
\log_H(k,d_*,Z,D,S,F,l)\to (b,j,z,C,\sigma,\rho,f),\qquad
\log_H\mu\to-y.
```

The symbols $`C,j`$ are local. Set

```math
w=\min(z,j),\quad \xi=z-w,\quad e=j-w,\quad p=\rho-w,\quad
t_0=1-b,\quad l_0=1-w,\quad \ell=\lim\log_H L=l_0-e+f.
```

Then $`f,\xi,e,y\ge0`$ and

```math
\sigma=3p+t_0-l_0-\xi-e-y,\quad
P\lesssim H^{-\xi-y},\quad m\lesssim H^{-\xi/2-y},\quad
p\ge e+\xi/2+y. \tag{7}
```

The last inequality uses $`\delta\ll m`$. In particular

```math
S\delta^2\gtrsim \mu Fd_*/(Zk)=(T/L)H^{p+f-\xi-y+o(1)}. \tag{8}
```

## 3. A witness for the sampled frequencies

Take a separated set in the chosen level of size $`M=H^{\max(0,\sigma)+o(1)}`$. In (1) of [Two-sided estimates](operators.md) the inner Fourier sum over the physical variable at an angular sample $`(c,t)`$ and a multiplier $`h`$ is

```math
\mathcal F(hc,h U t/L),\qquad
\mathcal F(a,y)=\sum_{w_0\in U_r}\int
g(w_0,x)e(a w_0/r+y x)\,dx.
```

Here $`g`$ is the projected density for the chosen term, with $`s=r`$. On a family of samples separated by a constant in $`y`$ for each residue $`a`$ we have

```math
\sum |\mathcal F(a,y)|^4\lesssim T H^{-\kappa}. \tag{9}
```

Indeed before projection, sample frequencies $`a/r+y/(Y/k)`$ in the integer variable $`v/k`$. They are separated at scale $`1/(Y/k)`$ in the polynomial range considered. The proof of the fourth-power sampling bound in [Minor arcs](minor.md) applies since the energy in the divided labels is unchanged. Mesh errors are negligible. The conductor projection on the physical units is a signed sum of averages of unit multiplications with total variation $`H^{o(1)}`$. This simply permutes the frequency residues, so (9) follows by the triangle inequality.

Every one of our samples has $`|G|\gtrsim d_*/F`$. By rapid decay of the smooth average there is a common physical point $`(w_*,x_*)`$ witnessing at least $`M d_*/(mF)`$ samples up to subpower factors, in the sense that

```math
\| w_* c_i/r + u'_i x_*/L\|\le H^{o(1)}/L. \tag{10}
```

Indeed each sample has mass at least $`d_*/F`$ up to subpower factors for $`|g|`$ on this set and the total mass is $`m`$. A subpower tolerance follows by taking each fixed small positive power in the rapid decay estimate and diagonalizing. Here $`u'_i=Ut_i`$ and $`c_i`$ incorporates the fixed unit $`\bar l`$. The integer $`w_*`$ is a unit modulo $`r`$.

For each witnessed sample lift $`w_* c_i\bmod r`$ to an integer $`n_i`$ with

```math
|n_i + r u'_i x_*/L|\le r H^{o(1)}/L.
```

This integer is nonzero, by the unit condition when $`r>1`$ and by $`|u'_i|\gg H^\eta`$ when $`r=1`$. Each integer arises for only $`H^{o(1)}`$ samples because the residue $`c_i`$ is fixed and the $`u'_i`$ are separated in an interval of length $`H^{o(1)}`$ since $`x_*`$ is bounded away from zero. For each sample the sum of $`|\mathcal F(hc_i,h u'_i/L)|^4`$ over the multipliers in the support is $`\gtrsim L(d_*/F)^4`$ by Hölder. Bin these Fourier arguments by residue and by intervals of length one in their real coordinate. Within a bin all products $`h n_i`$ are congruent modulo $`r`$ and lie in an interval of length $`rH^{o(1)}`$. Each product is a nonzero polynomially bounded integer. By the divisor bound each bin is used only $`H^{o(1)}`$ times. Thus by (9) and coloring adjacent bins,

```math
M L(d_*/F)^5/m\lesssim T H^{-\kappa}.
```

Using $`\log_H M\ge\sigma+o(1)`$ and (7) gives

```math
\kappa\le 2p+\xi/2-3e-f. \tag{11}
```

Indeed the exponent $`-y`$ in $`\sigma`$ cancels $`+y`$ in the lower bound on $`1/m`$. In particular $`p\ge\kappa/3>0`$.

## 4. Applying the path bound on both sides

Use (2) and (3) of [Two-sided estimates](operators.md). For the angular estimate take a sample of size comparable to $`S`$ when $`S\ge1`$, using a maximal separated set and thinning if needed. If $`S<1`$ take one point and multiply its squared estimate by $`S`$. It follows that

```math
S\delta^2\lesssim \frac{PT}L(1+S^{3/4}/D^{1/4}),\qquad
S\delta^2\lesssim\frac TL\left(P+m^{3/2}P^{1/4}\frac{\sqrt D}{T^{3/4}}\right).
```

As $`m^{3/2}P^{1/4}\lesssim H^{-\xi-7y/4}`$, comparison with (8) gives

```math
p+f\le(3\sigma-C)/4,\qquad p+f\le C/2-3t_0/4. \tag{12}
```

In particular $`\sigma>0`$. With $`u_0=\xi+e+y`$, dropping $`f`$ and using (7) yields

```math
2p+3t_0/2\le C\le5p+3t_0-3l_0-3u_0,\qquad
p\ge l_0-t_0/2+u_0,\qquad C\ge 3l_0-p+3u_0. \tag{13}
```

Now use the unsubtracted bounds (5) of [Two-sided estimates](operators.md), still taking the full selected measure in the physical estimate.

Expanding the two unsubtracted squares over all residues gives factors $`PT/L^2`$ in the angular bound and $`D/L^2`$ in the physical bound. The first uses $`s\|g\|_2^2=PT`$ and the second uses the real integration factor $`U`$. Smooth majorants allow the tolerance $`LH^{o(1)}`$ in both by a diagonal choice of fixed powers in the rapidly decreasing tails. Combining with (8) gives

```math
\frac{J_{\mathrm{ang}}}{LS}\gtrsim H^{p+f},\qquad
J^\lambda_{\mathrm{phys}}\gtrsim (L^2/D)S\delta^2.
```

For physical bins one may use a fixed grid starting at a positive lower bound for the physical support, with the density extended by zero. The centers stay in a fixed compact positive interval. Cauchy in each cell gives $`\sum_i\lambda_i^2\le\|g\|_2^2/U=PT/D`$.

Take the tolerance length as the real bin width for products. For the weighted count let $`F_b`$ be the sum of the weights of all products in a bin of the residue and real product coordinate. Neighboring bins suffice for a match, so $`J^\lambda_{\mathrm{phys}}\le3\sum_b F_b^2`$. After discarding masses below $`H^{-10K}`$, Cauchy over the logarithmically many mass levels bounds this by a logarithmic multiple of the sum of the corresponding within-level counts. On any such level of size $`M`$ and squared mass $`B`$, each pair of weights is $`O(B/M)`$ and $`MB\ll m^2`$. Thus one contributing level gives, with $`B=(T/D)H^{-\xi-y-\beta+o(1)}`$,

```math
\beta\ge0,\qquad \log_H M\le C-t_0-y+\beta+o(1),\qquad
  \frac{J_{\mathrm{phys}}}{LM}\gtrsim H^{p+f+\beta}.
```

The sign of $`\beta`$ matters. It helps twice in the path lower bound and costs only once in the upper bound on $`M`$.

Here $`J_{\mathrm{phys}}`$ counts unweighted matches within that level with tolerance enlarged by a constant. The discarded bins cost at most $`H^{2+2A-10K+o(1)}`$ using $`O(D)`$ bins, $`m\lesssim1`$, $`L\ll H`$ and $`D\le H^{2A}`$. The required weighted mass is at least $`H^{-2K-2A-o(1)}`$ by $`\sigma>0`$ and $`\delta\gtrsim H^{-K}`$. Thus the selection involves only $`O(K\log H)`$ levels with bounded exponents, justifying passage to a subsequence also for $`\beta`$.

The angular [path lemma](paths.md) gives $`p+f\le\ell`$, i.e. $`p\le l_0-e`$, hence $`l_0>0`$. In either path application write $`p'=p`$ or $`p'=p+\beta`$, respectively, and let $`m_*`$ denote the limiting exponent of the cardinality. The lower exponent for the normalized count is $`a=p'+f\ge p'+\max(0,\ell-l_0)`$. If $`C\ge3l_0`$, (2) of [Paths](paths.md) yields $`m_*\ge C/2-l_0/2+2p'`$. Adding these bounds for $`\sigma`$ and $`\lim\log_H M\le C-t_0-y+\beta`$ gives

```math
3p-\xi-e-2y+\beta\ \ge\ 4p+2\beta.
```

This is impossible. The two path applications need not have the same limiting $`r`$ or the same rounded $`n`$.

Suppose $`C<3l_0`$. For either path application, write $`p'=p`$ or $`p'=p+\beta`$, respectively. The cardinality exponent $`m_*`$ satisfies

```math
m_*\ \ge\ C-2l_0+2p'.
```

Indeed use $`r_*=\min(r,l_0)`$ and pay for the replacement with $`f`$ as in the proof of (2) in [Paths](paths.md). If rounding $`C/(2r_*)`$ gives $`n\ge2`$, then $`C/2-l_0/2+2p'`$ suffices. Otherwise $`r_*>C/3`$, so take $`n=2`$ and use $`\min(2r_*,C-2r_*)=C-2r_*\ge C-2l_0`$.

Add the two bounds, with $`m_*=\sigma`$ on the angular side and $`m_*\le C-t_0-y+\beta`$ on the physical side. The result is

```math
C\ \le\ 3l_0-p-\xi-e-2y-\beta.
```

Together with (13) this forces $`u_0=\beta=0`$ and equality in both estimates (12), with $`f=0`$. Thus

```math
z=j=w,\quad l_0=p+t_0/2,\quad \sigma=l_0+p,\quad C=3l_0-p.
```

The integral square estimate must attain its upper exponent, so $`m,P=H^{o(1)}`$. In fact the term $`P`$ alone is insufficient and both $`m,P\lesssim1`$ occur to positive powers in the other term. Since $`m\lesssim\mu_k`$, (2) implies $`t_0\ge\kappa`$. In particular $`0<p<l_0`$. We now have

```math
L=H^{l_0+o(1)},\quad
S=L^{1+p/l_0+o(1)},\quad D=L^{3-p/l_0+o(1)},\quad T=L^{2-2p/l_0+o(1)}.
```

On a separated set of $`S`$ samples up to constant factors we have $`|G|\ge L^{-p/l_0-o(1)}`$, excluded by the positive kernel in [Two-sided estimates](operators.md) with parameter $`p/l_0`$. This proves (5).
