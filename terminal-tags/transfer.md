# Using the graph bound for large tags

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-an-angular-estimate) via [Transverse Tags](../transverse-tags/README.md) with its scale assumptions replaced by (8). Formulas prefixed by T in this chapter refer to that paper.

## 1. The level bound

We show the [discrete estimate T(4)](../transverse-tags/README.md#2-a-discrete-estimate) in this range. Suppose on a subsequence its absolute sum is $`\gtrsim K`$. Put $`T=Y/D`$. Apply [the selection through T(9)](../transverse-tags/levels.md#1-selecting-a-degree). The projection at $`X/D`$ with $`K/D^2`$ inputs and multipliers of size $`P`$ works since $`K P/(DX)`$ and $`D P/X`$ save powers. Thus on $`W`$ cells $`w`$ at resolution $`1/T`$ the count of incident pairs $`(z,m)`$ per cell is $`\asymp A`$, with

```math
\ell=W A D^2/K,\qquad 1\lesssim\ell\lesssim P,\qquad
W\gtrsim h\ell^2/D^2.
```

For any translate $`F_0`$ of $`F`$ consider a level of size $`\gtrsim1/L`$ at the lifted points $`(w+k)/p`$, allowing a supremum over a fixed $`O(1/Y)`$ neighborhood and $`1\lesssim L\lesssim P`$. By T(6) there are $`\lesssim J=hL^2`$ possible cells $`y`$ at resolution $`1/Y`$. As $`\|p y-w\|\lesssim1/T`$ and $`p,y`$ specify $`w,k`$ up to subpowers, [the centered estimate](../dense-completion/completion.md#1-a-centered-estimate) bounds the count of $`(w,p,k)`$ on any $`W_1`$ retained cells by

```math
\lesssim D\sqrt{J W_1}+J W_1 D/T. \tag{10}
```

The second term matters since $`J D/Y`$ need not save a power.

For the original sum, omit terms with the local supremum below a sufficiently small subpower multiple of $`1/P`$ as in T(11). On each remaining dyadic level the first term gives the bound $`\lesssim A D\sqrt{hW_1}`$ on absolute contributions. The second term costs at most

```math
\lesssim A J W D/(TL)=K\ell L/N\lesssim K P^2/N,
```

negligible even summed over levels. Hence $`K\lesssim A D\sqrt{hW}`$ and we recover T(12),

```math
W\asymp_* h\ell^2/D^2,\qquad A\asymp_* P^2/\ell.
```

Thus we can retain $`\asymp_* W`$ cells of individual signed sum $`\gtrsim K/W`$ in magnitude, as there. Indeed a sufficiently small subpower fraction of that size as threshold retains the sum up to constants, and the displayed bounds apply also to this subfamily. Henceforth $`\sqrt{JW}/T\lesssim L\ell/N`$ saves a power and (10) gives T(10) directly.

## 2. Assignment and large values

Use [Transverse Tags, Levels §§2–3](../transverse-tags/levels.md#2-assignment-bounds-on-the-outputs). At each use of the forward test there, $`B=\ell/L`$ grows by a fixed power if that test is needed, $`W D^2\asymp_* J B^2`$, and

```math
W/D^2\lesssim hP^2/D^4,\qquad W D/T\lesssim P^2/N
```

both save powers by (8). Thus [the forward lemma](forward.md) applies, taking the size parameter $`W=JB^2/D^2`$ up to the indicated subpower comparison.

Specifically, an assignment on $`\gtrsim W`$ retained outputs of cost $`\lesssim W`$ gives $`\gtrsim K L`$ actual incidences into the $`y`$ at some $`1\lesssim L\lesssim\ell`$, as in Levels §2. Keep $`y`$ with $`\gtrsim K L/J`$ actual incidences. The projection and [backward argument](../transverse-tags/covers.md#1-backwards-through-general-multipliers) at $`X,K,P`$ use $`K/Y`$ power-small, so these $`y`$ number $`\gtrsim J`$ and obey the assignment bound. They each have $`\gtrsim B`$ primes since $`p,y`$ leave $`\lesssim A`$ choices by T(9). Thus $`B\lesssim D`$, and the forward lemma using the **input** bound forces $`B\lesssim1`$. Lifting the proposed cover through the primes now costs $`\lesssim W D^2\lesssim J`$ at the inputs, impossible. This proves the output assignment bound by the same subsequence criterion.

If T(13) fails for any sequence of translates, one gets $`\gtrsim J B`$ pairs $`y,p`$ with $`B`$ growing by a power as in Levels §3. Here $`B\lesssim D`$ follows from the number of primes. This time the forward lemma applies via the **output** assignment bound.

## 3. Conclusion

The [mean-zero digit proof](../transverse-tags/correlation.md) now gives T(4). Its orthogonality estimate uses $`N^\epsilon\le D\ll N`$ and polynomial labels, giving $`\ell\gtrsim D^{1/2}`$. The final application of [Digit Graphs](../digit-graphs/README.md#1-the-result) uses $`K/(D Y)=P^2/(ND)`$ power-small. The [passage to the integral](../transverse-tags/README.md#3-from-discrete-to-continuous) uses $`K/Y`$ power-small, proving (9).

The [extensions to lifted sets and prime-dependent exclusions](../transverse-tags/tagged.md) hold as well. The assignment transfer and the square estimate for T(16) require $`K D/X=P D/N`$ power-small. The number of primes of the pool dividing any one label is bounded by the polynomial size and $`D\ge N^\epsilon`$, as required in the exclusion argument.
