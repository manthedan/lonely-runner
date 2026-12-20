# THM_TERMINAL_FLOW

[THM_TERMINAL_FLOW](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_TERMINAL_FLOW]. Use N tending to infinity and the notation of [Marked Flow](THM_MARKED_FLOW.md) Step 1. Take $`1\le P\lesssim W`$, $`W'=W/P`$, $`\mu=N/W'`$, $`A'\gtrsim1`$ polynomial, $`T'=\mu A'`$, $`L=A/A'`$, $`R=P/L`$, $`\sigma'=1/(T'A'^2)`$. Allow a **single arbitrary** measurable target $`Z`$ on the circle of measure $`\lesssim\sigma'`$. Integrate the count of any measurable marks $`(t,d)`$ with $`t\in E`$, $`d\in[P,2P)`$ integral, $`dt\bmod1\in Z`$, writing $`I`$ for the integral.

Step 2 [uses Step 1]. Then $`I\lesssim\sigma L`$. If $`I\gtrsim\sigma L`$, then $`L,R\gtrsim1`$ and $`T'\lesssim N`$. Suppose $`V_0`$ is the original label list and $`V_0\subset[1,Nh]`$, $`h\ge1`$ polynomial. Under either of the next hypotheses for fixed $`\delta>0`$, there is a sample at the **original excess** $`A`$: on measure $`\gtrsim\sigma/R`$ at least $`\gtrsim TR`$ hits on $`V_0`$ have distinct centers at width $`\lesssim R/W`$.
* $`W\le N^{1-\delta}`$ and $`hW\le N^{1-\delta}`$.
* $`W\le N^{1-\delta}`$, $`hW/P\le N^{1-\delta}`$, $`T\ge N^\delta`$ and all marked $`d`$ have no prime factor greater than $`N^{\delta/4000}`$.

Step 3 [uses THM_MARKED_FLOW, THM_LIFT_TAIL]. Keep its Steps 5–7 with this $`Z`$, including (3). They use no comparison list or assumption on $`A'`$. If $`W'\lesssim1`$ one still has at most subpower many numerators per label in each projected row, so the same polynomial divisors and the raw-tail hypothesis at thresholds above the mean by any fixed power still apply. Thus

```math
P T^2 I \lesssim \sigma'\mu^2+(\sigma')^{1/3}\mu^{4/3}
  =\mu/A'^3+\mu/A'\lesssim \mu/A'=P T^2\sigma L.
```

At saturation $`R\gtrsim1`$ follows from $`I\lesssim P\sigma`$. We may suppose $`S_1\lesssim T'`$ and retain $`\gtrsim\sigma L`$ integrated marks with $`b=(v,d)\lesssim1`$ in Marked Flow Step 6. Indeed $`T'=TR\gtrsim T`$, hence for any fixed $`\eta>0`$ the set with $`S_1>T'N^\eta`$ has measure $`\lesssim\sigma' N^{-3\eta}`$. Apply (3) there with $`D=1`$, and on $`Z`$ with $`D=N^\eta`$. Take a slow diagonal.

Step 4 [uses THM_DIVISOR_FLOW, THM_SMOOTH_FLOW, Step 3]. Since $`P\sigma L=\sigma'R^2`$, some set of target points of measure $`\gtrsim\sigma'`$ receives $`\gtrsim R^2`$ such marked preimages per point. A set smaller by a fixed power carries negligible integral by (3) at $`D=1`$. In particular $`L\gtrsim1`$ by counting all preimages. As in Divisor Flow Steps 14–15 there are $`\asymp_*T'`$ distinct primitive points from the projected hits in an ellipse of area $`\lesssim NhP/W`$. The lower bound follows by determinant pairing after reducing the branches by $`b`$. This gives $`T'\lesssim N`$ because $`W'\gtrsim1`$. Apply Divisor Flow Steps 15–16 in the first case or Smooth Flow Step 14 in the second, decreasing $`\delta`$ to $`\delta/2`$ in their inequalities since $`A'\gtrsim1`$. Their proofs after extracting the projected points use only the geometric hypotheses, so give Step 2 also at $`[A']=0`$.

Step 5 [uses Steps 2–4]. Assume as in Divisor Flow Step 17 that $`[W]`$ is minimal for saturation with fixed $`[A]>0`$ and $`|E|\gtrsim\sigma`$. Write $`\mathcal D`$ for all allowed dilations in either case of Step 2. For a common polynomially bounded measurable test $`\Phi\ge0`$ suppose

```math
|\{y:\Phi(y)\ge B\}|\lesssim1/(\mu B^3)
  \qquad(B\ge b_0,\ b_0\gtrsim1).
```

If $`P/A`$ grows by a fixed power, for some $`c>0`$ one has

```math
\int_E\sum_{d\in\mathcal D}\Phi(dt)1_{\Phi(dt)\ge b_0}\,dt
  \le \sigma A N^{-c}. \tag{1}
```

Otherwise a dyadic level $`B\ge b_0`$ gives saturation in Step 2 with $`A'=B`$. This gives a sample with smaller $`[W]`$ since $`R=PB/A`$ grows by a power, capping the excess at $`W/R`$ at subpower cost if necessary. The same holds if the tests depend on $`d`$ but have a common envelope as above.

Step 6 [uses Step 5]. For example let $`B_0`$ be any set of at most $`N`$ polynomial-size positive integers. For arbitrary subpower coefficients put

```math
F(y)=\frac1N\sum_{v\in B_0}\ \sum_{0<|m|\lesssim W'} c_{v,m} e^{2\pi i m v y}.
```

Then $`\int |F|^2\lesssim 1/\mu`$ by Parseval and divisor multiplicity. Thus for any $`b_0,b_1\asymp_*1`$ use $`\Phi=\min(|F|,b_1)`$ in (1). In particular at $`P=W`$, even when only $`W\le N^{1-\delta}`$ and $`h\le N^{1-\delta}`$ in the smooth case, this excludes full-order mass from all individual Fourier peaks of subpower size. One takes $`m=1`$ in $`F`$ and $`[W]>[A]`$ in that application.

Step 7 [uses Step 6]. In Step 6 we may also take the supremum of $`|F|`$ over a real parameter in a fixed compact interval if every coefficient and its first derivative are uniformly subpower. Indeed bound the squared supremum by a constant times the integral of $`|F|^2+|\partial F|^2`$ there and use Parseval on each. The same conclusion holds for several parameters with all mixed derivatives up to order one in each variable bounded in this way. For a shared family satisfying the indicated bounds, (1) also holds for some threshold $`b_0=N^{-\xi}`$ and cap $`b_1=N^\xi`$ with fixed $`\xi>0`$, by a diagonal contradiction $`\xi\downarrow0`$ at failure. The number of parameters is fixed.
