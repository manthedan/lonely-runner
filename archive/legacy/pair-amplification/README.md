# Exact pair means given a slower Poisson miss

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

An inequality on two fast returns conditional on a slower miss can be amplified to an equality. The input is the [prime exchange comparison](../prime-exchange/README.md) with its [fixed levels](../prime-exchange/residues.md). The proof conditions on many dilates of the slow event at once. Changing the two fast centers by a common integer dilation and a rational translation places many copies of the same deficit in a single variance estimate.

## 1. The lists

Use distinct positive integer speeds, at most $`CN`$ in each of two lists $`H,Y`$, for fixed $`C`$ and $`N\to\infty`$. Use the same $`N`$ in every test. For uniform time $`t`$ modulo a fixed positive integer $`D`$ write

```math
F_H(t)=\mathbf1_{\{\|ht\|>1/N\ (h\in H)\}},\qquad
p_N(H)=\mathbb E F_H.
```

* For some $`B=B_N>0`$ assume $`h/B`$ tight on $`H`$ in $`(0,\infty)`$. Thus for every $`\epsilon>0`$ a fixed compact interval contains these values except on at most $`\epsilon N`$ labels for all large $`N`$. Suppose for some integers $`G=G_N\le N^{C'}`$ with fixed $`C'`$,

```math
d_h=G/\gcd(G,h)\le N^{o(1)}\quad(h\in H),\qquad
\#\{h\in H:d_h\mid L_N\}=o(N)
  \quad(1\le L_N=N^{o(1)}). \tag{1}
```

  Use $`G>0`$, and require the second bound for every such integer sequence.
* Assume

```math
\min_{v\in Y} v/B\longrightarrow\infty,\qquad
\#\{(v,w)\in Y^2:\max(v,w)/\gcd(v,w)\le JN\}
  =o_J(N^2)\quad(J>0\text{ fixed}). \tag{2}
```

  An empty fast list needs no scale convention.

In each of two roles independently assign at most one label $`v\in Y`$ to each rational center $`z=n/v`$ modulo $`D`$. An assignment decision at $`v`$ may use

```math
v,\qquad g_v(n)=\gcd(n,v),\qquad n/g_v(n)\bmod D.
```

These data determine the reduced denominator and the reduced numerator modulo $`D`$ of the center. They suffice even when the election is made on a larger list and then restricted. Let $`\alpha_v,\beta_v`$ be the retained fractions in the two roles over $`n\bmod Dv`$.

For each ordered pair of labels let $`\Phi_{vw}`$ be a nonnegative function bounded by one, supported on $`[-R,R]^2`$ for fixed $`R`$. Allow arbitrary rectangle indicators times constants in $`[0,1]`$, or a uniformly equicontinuous family. Dependence on $`N`$ is allowed. Sum over the two assignments at **different centers**, using real lifts, to form

```math
P(t)=\sum \Phi_{vw}\big(N(vt-n),N(wt-n')\big).
```

**Theorem 1.** Under (1) and (2),

```math
\begin{aligned}
  \mathbb E[F_H P]&=p_N(H)\mathbb E P+o(1),\\
  \mathbb E P&=N^{-2}\sum_{v,w\in Y}\alpha_v\beta_w
    \int_{\mathbb R^2}\Phi_{vw}(x,y)\,dx\,dy+o(1).
\end{aligned} \tag{3}
```

No comparisons between the valuations in the two lists are required. The first identity also holds with any bounded function of finitely many miss indicators on fixed positive integral dilates of sublists of $`H`$ in place of $`F_H`$, replacing $`p_N(H)`$ by the expectation of that function. Indeed products give the miss for a union still satisfying (1) since $`d_h\mid a d_{ah}`$ at a fixed positive integer $`a`$. Expand the function on the finite cube.

The second line and the upper inequality in the first are the input comparison. In the proof we may use it for nonnegative finite sums of the given tests, including partitions by finitely many assignment marks. We also use the [first moment version](../prime-exchange/residues.md#1-extension-of-the-comparison) and [uniform integrability of squares of distinct-center counts](../cluster-pairs/README.md#1-the-theorems). The latter works on period $`D`$ by replacing labels by $`Dv`$ on the unit circle. In results stated for at most $`N`$ labels we may increase the reference size by a fixed integer factor, increasing the phase cutoffs by the same factor. This does not change any actual tests.

## 2. Proof map

1. [Amplification](amplification.md) treats one compact fast scale. It uses a common prime at which all slow valuations far exceed the smaller of the two fast valuations.
2. [Transporting centers](transport.md) puts disjoint copies of a deficit into the enlarged pair window while retaining a single count at each target center.
3. [Cutting the valuations](cuts.md) separates lower slow labels by averaging and removes a possible overlapping atom by the [prime-time independence theorem](../prime-time/README.md#2-a-process-with-prime-time).
4. [Removing the speed cuts](speeds.md) finishes Theorem 1, including different assignments and the fixed period.
5. [Finite checks](checks.md) test the transport and the variance argument.

The conclusion concerns factorial pairs. By itself it supplies no independence of the entire fast process and the slow miss.
