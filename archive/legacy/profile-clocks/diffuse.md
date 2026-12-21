# The diffuse part is conditionally Poisson

[Statement and proof index](README.md)

## 1. A density for the diffuse compensator

Use [the clock construction](clocks.md) and take the predictable compensator $`A`$ of $`X`$ in $`\mathcal G_t`$. Write $`A^c`$ for its restriction to times of zero total atom mass. Let $`P`$ be the actual points at these times and $`S=X-P`$. By predictability of the time-atom set, $`A^c`$ compensates $`P`$ in this filtration. The joint law with the clocks respects all real time shifts and rational dilations by uniqueness, since they act on clock zero in the ordinary way and transport the entire filtration.

We claim

```math
\mathbb E[A(ds,dC)A(dt,dC')]
  =\eta(ds,dC)\eta(dt,dC')\qquad(s\ne t). \tag{1}
```

We use only the deterministic-test part of [predictable orthogonality](../forecast/predictable.md). Here are the details allowing the enlarged filtration. The compensator estimates, including the exponential inequality in §2 of that proof, need only the compensator identity and simplicity of $`X`$. The arithmetic bounds on mark overlaps in §3 use only the intensity of $`X`$. In the prime switch of §4 take $`g`$ independent of any history. The cutoff uses $`(X,A)`$ strictly before the tested time, so it is predictable for $`\mathcal G_t`$. Pulling it back by a dilation still gives a predictable cutoff, since the dilation rescales real time and transports the filtration. Its continuity under real shifts again uses only the translated time weights. The pair terms there use $`X`$ alone. Thus the same argument gives the one-sided bound for deterministic tests in §4. The stationarity, integral variance bound and dilation contradiction of §5 require only the same joint symmetries of $`(X,A)`$, the deterministic tests and the pair law of $`X`$.

Consequently on pairs of disjoint bounded time intervals with $`s<t`$,

```math
\mathbb E[A(ds,dC)X(dt,dC')]
  =\mathbb E[X(ds,dC)X(dt,dC')].
```

Replace the later $`X`$ on the left by $`A`$ by predictability of the earlier count of $`A`$, and use the factorial measure on the right. Reverse roles and exhaust the off-diagonal to get (1). No pair measure between different clocks is used.

In particular $`\mathbb E[A^c(E)^2]\le\eta(E)^2`$ for every deterministic finite window $`E`$, since the equal-time part is absent. This gives a density $`A^c(ds,dC)=h(s,C,\omega)\eta(ds,dC)`$ almost surely. Indeed on a finite reference window take refining finite partitions generating its sigma field. On each cell of positive measure divide its $`A^c`$ mass by its $`\eta`$ mass, ignoring null cells, which have zero expected mass. These step densities form a martingale in probability times $`\eta`$ with the entire sample already supplied, refining only the time-mark coordinate. The expected squared $`L^2`$ norm is bounded by the reference measure of the window by the square bound. Thus a limit density exists in $`L^2`$, giving the required cell integrals by convergence. Use countable generation and exhaust the windows.

## 2. The density is invariant in time

Under each fixed time shift and rational dilation, uniqueness of the product-space density implies

```math
\begin{aligned}
  h(s-r,C,\theta_r\omega)&=h(s,C,\omega),\\
  h(qs,qC,D_q\omega)&=h(s,C,\omega)
\end{aligned}
```

almost everywhere for probability times $`\eta`$, where $`\theta_r`$ subtracts $`r`$ from all clock times. These transformations preserve the predictable sigma field and transport both measures. We use a jointly measurable version for the product space, available since completed filtration sets have measurable representatives modulo null sets.

With the sample recentered, the first equality gives

```math
h(s,C,\omega)=H(C,\theta_s\omega)
```

almost everywhere. Indeed $`h(s,C,\theta_{-s}\omega)`$ is invariant in $`s`$ under every rational translation almost everywhere, hence constant there by translation continuity on bounded ranges after truncation. The second equality gives $`H(qC,D_q\omega)=H(C,\omega)`$ almost everywhere, using $`D_q\theta_s=\theta_{qs}D_q`$.

For fixed $`r`$ put $`G=\min(1,H)`$ and $`\delta_r(C,\omega)=|G(C,\theta_r\omega)-G(C,\omega)|`$. On a finite mark window $`U`$ defined by meeting a fixed finite root window, for any prime $`l`$,

```math
\int_{lU}\mathbb E[\delta_r(C,\cdot)]\,d\tau(C)
  =\frac1l\int_U\mathbb E[\delta_{r/l}(C,\cdot)]\,d\tau(C)
  =o(1/l).
```

The first equality is by dilation, and the second follows by continuity of shifts in $`L^1`$ on the finite product. One can check this continuity first on bounded continuous cylinder functions of the raw clock tuple, where it follows from continuity of time translation on the vague spaces, and then approximate in $`L^1`$. Sum over $`l\le L`$ and divide by $`\sum_{l\le L}1/l`$. The [selected-root normal order](../prior-coordinates/lists.md#2-divisibility-on-a-mark-window) gives zero integral of $`\delta_r`$ on $`U`$. Use all positive integer truncations in place of one, exhaust windows, then take rational $`r`$ and use shift continuity again. Thus $`H`$ depends on the sample through the completed real-shift invariant field $`\mathcal I`$. Equivalently the product-space function belongs to the product of the mark sigma field and $`\mathcal I`$ modulo null sets, as is seen by integrating over any set in a countable generating family on each finite mark window.

The field $`\mathcal I`$ is known before every deterministic cutoff, by shifting approximations by finite observations into the past. Hence $`A^c`$ itself is measurable in $`\mathcal I`$ as a random measure, and

```math
\nu:=A^c=\mathbb E[P\mid\mathcal I]\le\eta \tag{2}
```

almost surely. The equality follows by testing compensation against invariant events. The inequality uses $`P\le X`$ and $`\mathbb E[X\mid\mathcal I]=\eta`$ by the variance of long time counts, as in [the colored second moment](../prior-coordinates/covariance.md#2-the-colored-second-moment).

## 3. Adding independent points

Conditional on $`\mathcal I`$, the process $`P`$ is Poisson of intensity $`\nu`$. Indeed let $`g`$ be a nonnegative bounded test supported on a bounded time interval and a finite-intensity mark window. In increasing time the process

```math
\exp\left(-\int_{s\le t}g\,dP+\int_{s\le t}(1-e^{-g})\,d\nu\right)
```

is a martingale. Its differential is its left limit times the integral of $`e^{-g}-1`$ against $`P-\nu`$ at the current time, by the product rule and absence of time atoms in $`\nu`$. All terms are integrable on this finite window, with the exponential bounded by the exponential of the deterministic window intensity from (2). Taking expectations against events in $`\mathcal I`$ gives the conditional Laplace functional. A determining family and exhaustion give the assertion on the whole process.

Given the observations add a process $`P'`$ with Poisson law of intensity $`\eta-\nu`$, using fresh randomness. Put

```math
Z=P+P'.
```

Then $`Z`$ is marginally Poisson of intensity $`\eta`$, by conditional independence given $`\mathcal I`$. In particular its raw root bound is the original one. Almost surely $`P'`$ shares no time with the actual observations by conditional diffuseness in time. We will show that $`Z`$ is independent of $`S`$.
