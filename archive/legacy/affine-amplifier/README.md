# Detecting a character from short Fourier correlations of dilates

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Suppose we dilate one function on the units of a cyclic ring by integers up to $`P`$. For each pair of dilations form the product of one function with the conjugate of the other. If a substantial fraction of its Fourier energy on average lies at frequencies of size at most $`P`$, the original function correlates with a multiplicative character times an additive phase of small rational frequency.

## 1. Result

Fix $`0<\gamma<1/20`$ and $`\epsilon>0`$. Take $`P=A^\gamma`$ with $`A`$ a sufficiently large positive integer and write $`e_A(x)=\exp(2\pi i x/A)`$.
There is a $`\delta>0`$ depending only on these parameters with the following property.

Let $`X`$ be a function of magnitude at most one modulo $`A`$, supported on the units.
Assume for every pair of integers $`1\le t\le A^\epsilon`$, $`|r|\le A^\epsilon`$, and every Dirichlet character $`\chi`$ modulo $`At`$ that

```math
\left|\mathbb E_{x\bmod At}X(x\bmod A)\chi(x)e_{At}(rx)\right|
  \le A^{-\epsilon}.
```

Then

```math
\frac1{P^2}
\sum_{\substack{1\le a,b\le P\\(ab,A)=1}}
\ \sum_{|k|\le P}
  \left|\mathbb E_{x\bmod A} X(ax)\overline{X(bx)}e_A(kx)\right|^2
  \le A^{-\delta}.
```

Both expectations are uniform over all residues of the indicated moduli.
In the hypothesis one can think of the character and phase on the larger ring as a single test on the original ring, averaged over all lifts of a residue.
The characters are allowed to have large conductor.

The [proof](amplifier.md) gives the result for subpower losses and enlargements, including in the lengths of the dilation and frequency windows. The formulation above follows by contradiction with $`\delta\to0`$. The proof takes a high even power of an operator formed from the measured correlations. A gcd weight controls the multiplicity of the resulting products. Numerous representations of a modular dilation and frequency in the longer box force a rational plane with small normal. This plane gives the denominator in the character test.

## 2. Finite checks

Run the [arithmetic checks](check.py) using Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

They verify operator products and adjoints, the weighted word count, and the plane and character lift on finite samples with composite moduli. The limiting estimates require mathematical review separately.

OpenAI Codex and collaborating AI agents developed this argument and the checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
