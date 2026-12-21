# Short harmonic relations from paths of both parities

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Results

Write $`\lesssim`$ for an upper bound up to $`N^{o(1)}`$, $`\asymp_*`$ for comparisons both ways, and $`[w]`$ for the limiting exponent $`\log_N|w|`$ on a subsequence. For a fixed integer $`n\ge3`$ set

```math
\begin{aligned}
  b&=2k-n,\qquad k=\lceil n/2\rceil,\qquad
    L=\max(k+1-b,2k-2),\\
  \alpha_n&=\frac n{3n-1},\qquad
    h_n=\frac{n(n-2)-L}{3n-1}.
\end{aligned} \tag{1}
```

Here $`n`$ counts edges. The proof allows either parity.

**Theorem 1.** Use the [weighted relation setting of Prime Paths](../prime-paths/README.md#1-results). Thus we take three sets of at most $`N`$ distinct positive integers each, of polynomial height, and weight their solutions to

```math
a_1 x_1+a_2 x_2+a_3 x_3=0
```

with primitive integral coefficient vectors, $`a_1>0,\ a_2 a_3\ne0`$. For every position $`i`$ and fixed other labels $`x_j,x_l`$, require the nonnegative weights to satisfy

```math
\sum_{x_i,a:\ d\mid a_i} w(x,a)\lesssim1/d
  \qquad(d\ge1).
```

Assume, uniformly on the support, with $`G=\gcd_i x_i`$,

```math
(x_j,x_l)/G\lesssim1,\qquad [a_i]=\alpha,\qquad
[\max_i x_i/G]=\mu
```

for all permutations $`i,j,l`$. If

```math
0<\alpha<\alpha_n,\qquad
1+\alpha<\mu\le 1+h_n,
```

the total weight is at most $`N^{2-\xi}`$ eventually for some fixed $`\xi>0`$.

**Corollary 2.** For the [actual shorter records](../dense-completion/README.md#4-actual-scores), put $`H=\max_i|a_i|`$ and $`D=\max_i x_i/G`$. For any fixed $`\epsilon>0`$, the weight on

```math
H\le N^{5/14-\epsilon},\qquad
D\ge N^{1+\epsilon} H
```

is $`o(N^2)`$. The same holds on

```math
H\le N^{4/11-\epsilon},\qquad
N^{1+\epsilon}H\le D\le N^{1+5/11}.
```

Indeed use the [conversion in Prime Paths](../prime-paths/README.md#1-results). With $`n=5`$ we have $`\alpha_n=5/14`$ and $`h_n=11/14`$, so the [pairing bound](../pairing/README.md#2-consequences-for-the-single-grid-question) permitting $`D\lesssim NH^2`$ gives the required height. For the second range use $`n=4`$ and the stated bound on $`D`$.

The range close to $`D=NH`$, the unrestricted single-grid assertion and the Lonely Runner conjecture remain open.

## 2. Graph form

**Lemma 3.** The [graph conclusion of Prime Paths](../prime-paths/README.md#2-graph-form) holds with

```math
0<[h]\le h_n,\qquad [P]<\alpha_n.
```

Explicitly let $`P\ge1`$, $`Y=Nh`$, $`X=YP`$, $`K=hP^2`$. Use $`\asymp_*K`$ rows $`x`$ in the circle with spacing $`\gtrsim1/X`$. For every finite family of pairs $`(e,U)`$ with $`e`$ a positive integer and $`U\ge1`$, the arcs of radius $`U/X`$ about all fractions with denominator $`e`$, taken over the family, must cover at most

```math
\lesssim N^{-c}\left(K+\sum eU\right)
```

rows for some common fixed $`c>0`$. Choose $`\lesssim h\ell^2`$ equal partition bins of width $`\asymp_*1/Y`$. Suppose for each row there are $`\gtrsim\ell`$ distinct positive integer labels $`p\asymp_*P`$ with $`p x`$ in the chosen bins, where $`1\le\ell\lesssim P`$. Then $`\ell\lesssim1`$.

Theorem 1 follows from Lemma 3 by [the same one-list reduction](../prime-paths/README.md#2-graph-form), which uses only scales with $`0<[h]\le\mu-1`$ and $`0<[P]\le\alpha`$ and requires $`\alpha<1/2`$.

The proof has two changes in the path count. At a fixed projected path and prime we use both endpoints of an edge to count its possible lifts. For odd lengths we also use that one endpoint of the whole path belongs to the original partition. This affects how many lines can be prescribed at a prime. To exploit the resulting estimates we use a quadratic dependence on degree in a bound for points on curves.

* [Paths](paths.md) counts the lifts and the projective points at fixed endpoints.
* [Margins](margins.md) verifies the inequalities at every scale and gives the determinant argument.
* [Assignments](assign.md) gives the separate list sizes at the two types of vertex and finishes the graph proof.

## 3. Checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

The [finite checks](check.py) exercise 1,512 paths of lengths three to fourteen, 146,160 prescriptions including 76,104 failures charged to endpoint denominators, 7,452 branches at fixed primes and 1,344 choices of scales. The arguments above cover the general statements.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
