# Wave 64A · Unrestricted Fourier degree by weighted dilation

Step 1 [definitions]. On \(\mathbb T=\mathbb R/\mathbb Z\) use Haar probability \(dx\), distance \(\|x\|\) to zero and characters \(e(x)=\exp(2\pi i x)\).
For \(m\ge2\), \(0\le r_i<1/2\), let \(d^*(m,r)\) be the least total Fourier degree (maximum \(\ell^1\) frequency length) of a real polynomial of positive Haar mean
nonpositive whenever some \(\|x_i\|\le r_i\). Constants in \(\lesssim\) are absolute unless indicated. We prove \(d^*(m,r)\asymp m/\log m\) uniformly for \(r_i\le c/m\) with any fixed \(c>0\), for all \(m \ge m_0(c)\).

## THM_W64A_WEIGHTED_SIGNS

Step 2 [one circle]. Write \(d\nu=d\theta/(2\pi)\) on \([-\pi,\pi]\). For a strictly positive even trigonometric polynomial \(R\) of degree at most \(D\),
\[
 \int \frac{\log R(0)-\log R(\theta)}{1-\cos\theta}\,d\nu\le D.
\]
Indeed \(P(e^{i\theta})=e^{iD\theta}R(\theta)\) defines an analytic polynomial with \(P'(1)/P(1)=D\).
For \(0<r<1\) the Poisson average of \(\log|P|\) at \(r\) dominates \(\log|P(r)|\).
This follows factorwise by harmonicity outside the zero set, reflecting each interior root \(a\) by replacing \(z-a\) with \(1-\bar a z\), of equal boundary modulus and larger interior modulus.
Subtract from \(\log R(0)\), divide by \(1-r\) and let \(r\uparrow1\). The divided kernel is \((1+r)/(1-2r\cos\theta+r^2)\) and the numerator difference vanishes quadratically.
For integer \(j\ge1\), integrating \(\sin^2(j\theta)\) or \(-\log|\cos(j\theta)|\) against \(d\nu/(1-\cos\theta)\) gives \(j\).
The first follows by the geometric sum for \(1-\cos(2j\theta)\). For the second apply the same Poisson calculation with equality to \((1+a z^{2j})/(1+a)\), \(0<a<1\), then increase \(a\) to one by monotone convergence of the negative log modulus.

Step 3 [uses 2]. Let \(j\) range over a finite set of positive integers and \(N_j\ge1\). On \(|x_j|\le N_j/2\) take positive continuous factors \(b_j\) with
\(\log b_j(tx)-\log b_j(x)\ge(1-t^2)x^2/(2N_j)\) for \(|t|\le1\).
For nonzero \(Q\ge0\) on this box of weighted degree \(\max_{\alpha}\sum j\alpha_j\le D\) over its monomials, normalize \(Q\prod b_j\) to probability density \(p\). Then
\[
 \mathbb E_p\sum_j j x_j^2/(2N_j)\le D+\sum_j j .
\]
First add a positive constant to \(Q\). Apply Step 2 to \(R(\theta)=Q(Tx)\), \((Tx)_j=x_j\cos(j\theta)\).
For almost every \(\theta\), Jensen and change of variables give \(\mathbb E_p\log(p(Tx)/p(x))\le\log\int_{\text{box}} p(Tx)\,dx\le-\sum_j\log|\cos(j\theta)|\).
Hence the expected log drop of \(Q\) dominates \(\mathbb E_p\sum_j x_j^2\sin^2(j\theta)/(2N_j)+\sum_j\log|\cos(j\theta)|\).
Integrate by Step 2 (uniform quadratic vanishing for the log drop by compactness), then remove the constant by continuity.

Step 4 [continuous binomial]. For integer \(N\ge1\) set \(b_N(x)=\int_{-1/2}^{1/2}\cos^{2N}(\pi u)e(-ux)\,du\).
At integers this is the law of \(X\), half the sum of \(2N\) independent fair signs.
Integration by parts twice gives \((N^2-x^2)b_N(x)=N(2N-1)b_{N-1}(x)/2\) with the same definition at zero index.
Consequently on \(|x|\le N/2\),
\[
 b_N(x)/b_N(0)=\prod_{l>N}(1-x^2/l^2).
\]
Indeed the normalized transform at index tending to infinity tends to one for fixed \(x\), since the normalized cosine powers concentrate at zero.
Taking log differences gives Step 3's condition by \(\sum_{l>N}l^{-2}\ge1/(N+1)\).
For every polynomial \(A\) of degree \(\le 2N-2\), \(\int_{\mathbb R} b_N(x)A(x)\,dx=\mathbb E A(X)\).
Indeed integration by parts \(2N\) times gives decay \(O_N(|x|^{-2N})\). Fourier inversion and differentiation at zero give the moments since the integrand's cosine power before transformation agrees near zero with \(\mathbb E e(uX)\).

Step 5 [uses 4]. For a prescribed ordered pattern of \(n\ge1\) signs with \(s\) pluses set \(N=1024n\), \(S=2s-n\), and with falling factorials put
\[
 A_s(x)=2^n (N+x)_{\underline{s}}(N-x)_{\underline{n-s}}/(2N)_{\underline n}.
\]
This is positive on \(|x|\le N/2\). At possible \(X\) it is the conditional probability of the pattern on the first \(n\) signs given \(X\), divided by its fair probability.
Thus the full integrals against \(b_N\) of \(A_s,x^2 A_s\) are \(1,(S^2+2N-n)/4\) by Step 4.
Restricting either to the central interval changes it by at most \(2^{-25n}\).
Indeed for even \(k=N/16\), integration by parts gives \(|b_N(x)|\le\mathbb E[X^k]/|x|^k\le(\sqrt{Nk}/|x|)^k\), using the finite exponential expansion.
The moment bound follows coefficientwise from \(\cosh^{2N}(z/2)\preceq\exp(Nz^2/4)\) by the factorial series.
For \(u=2|x|/N\ge1\) we have \(|A_s|\le(3u)^n\), so the absolute tail is at most
\(N(1+N^2)(3/2^{64})^n\int_1^\infty u^{2-63n}\,du\le2^{-25n}\).

Step 6 [uses 3–5]. Take independent fair signs in groups of dyadic weights \(j=1,2,4,\ldots,J\), \(J\) a power of two. Write \(n_j,S_j\) for group size and sign sum, omitting empty groups.
For any nonnegative function \(F\) whose multilinear expansion has weighted degree at most \(D\), charging \(j\) per sign in group \(j\),
\[
 \mathbb E\left[F\sum_j jS_j^2/n_j\right]\lesssim (D+J)\mathbb E F .
\]
Groups with \(n_j<1+\log_2(J/j)\) cost at most \(\sum_j j(1+\log_2(J/j))\le4J\) pointwise. Average them out.
For the rest set \(N_j=1024n_j\), \(Q(x)=\mathbb E[F\prod_j A_{s_j}(x_j)]\) with \(s_j\) the observed plus counts.
This nonnegative polynomial on the central box has weighted degree at most \(D\). Indeed conditioning a monomial on the enlarged group totals only requires the pattern probabilities on its selected signs, of degrees at most their counts by sampling without replacement.
These identities at \(2N_j+1\) points in each variable hold polynomially by interpolation since degrees are at most \(n_j\).
The central masses of each pattern multiply to between \(1/2\) and \(2\) even on any subset of groups since \(\sum_j 2^{-25n_j}<1/4\).
Its central second moment in group \(j\) is at least \(S_j^2/4\) by Step 5. Writing \(b=\prod_j b_{N_j}\), we obtain
\(\int Qb\le 2\mathbb E F\) and \(\int Qb\sum_j j x_j^2/(2N_j)\ge (16\cdot1024)^{-1}\mathbb E[F\sum_j jS_j^2/n_j]\) on this box.
Apply Step 3 with \(\sum_j j\le 2J\). Zero functions and empty lists are immediate.

## THM_W64A_UNRESTRICTED

Step 7 [uses 1]. Fix \(1\le d<m\), let \(J\) be the least power of two at least \(d\), \(L=1+\log_2 J\).
For dyadic \(j\le J\) use \(U_j=|\sum_{a=0}^{j-1}e(ax)|^2/j\), \(K_j=-2U_j+5U_{2j}-2U_{4j}\),
\(g_1=K_1-1\), \(g_j=(K_j-K_{j/2})/j\) for \(j>1\).
The triangular coefficients \((1-|k|/j)_+\) of \(U_j\) give \(\widehat K_j(k)=1\) for \(|k|\le j\), and \(K_j(0)=0\).
Thus \(\sum jg_j=K_J-1\), each \(g_j\) vanishes in frequencies \(|k|<j/2\), and \(\int|g_j|\le18/j\).
Also \(\sum |g_j(x)|\le C\) absolutely uniformly. Indeed \(|K_j|/j\lesssim\min((j\|x\|)^2,(j\|x\|)^{-2})\) off zero by the second derivative bound \(O(j^3)\), evenness and the geometric sum. Sum both geometric ranges and handle zero directly.

Step 8 [uses 6–7]. Take a nonzero nonnegative trigonometric polynomial \(f\) on \(m-1\) circles of total degree at most \(d\), and probability densities \(h_i\ge1/2\).
Write \(Z=\int f\prod h_i\), \(f_i(x_i)=\int f\prod_{l\ne i}(h_l(x_l)\,dx_l)\), \(R=\sum_i\max f_i\).
For arbitrary translates \(g_{ij}=g_j(\cdot-y_i)\) and real \(|a_{ij}|\le1\),
\[
 \left|\sum_{i,j} j a_{ij}\int f_i g_{ij}\right|\lesssim\sqrt{d Z L R}.
\]
Choose fixed \(\eta>0\) with \(\eta C<1/2\). Independently per coordinate choose label \(\ell(i)=j\) with probability \(\eta\int|g_{ij}|\), otherwise null.
Given label \(j\) and fair sign \(\epsilon_i\), use density \((|g_{ij}|+\epsilon_i g_{ij})/\int|g_{ij}|\), skipping zero probabilities. For null use the normalized remainder \(h_i-\eta\sum_j|g_{ij}|\).
Let \(F\) be the conditional integral of \(f\) for these labels and signs. It is nonnegative, has mean \(Z\), and for fixed labels has weighted sign degree at most \(2d\) by Step 7, since each selected sign requires frequency cost at least \(j/2\).
The sum inside absolute values times \(\eta\) equals \(\mathbb E\left[F\sum_j j\sum_{i:\,\ell(i)=j}a_{ij}\epsilon_i\right]\).
By convexity take all coefficients at endpoints and flip signs accordingly. Indeed Step 6 holds for every fixed flip since flipping preserves positivity and weighted degree.
Writing \(S_j\) for the flipped sums, use \((\sum j S_j)^2\le(\sum j S_j^2/n_j)(\sum j n_j)\). Cauchy under the weight \(F\) and Step 6 bound the squared expectation by
\(O(d Z)\mathbb E[F\sum_j j n_j]\), where the last expectation over original labels and signs equals \(\eta\sum_{ij} j\int f_i|g_{ij}|\le18\eta L R\).

Step 9 [uses 7–8]. Center at the individual maxima and take all coefficients one. Reproduction by \(K_J\) gives \(R\le2(m-1)Z+O(\sqrt{dZLR})\) since \(\int f_i\le2Z\).
Assume \(dL\le m\) for the rest of Step 9. Then \(R\lesssim m Z\).
Put \(H(z)=\int f\prod_i(1+\sum_j z_j g_j(x_i))\), of weighted degree at most \(2d\) by Step 7.
For \(|z_j|\le\eta\) real, integrate the logarithmic derivative on the segment from zero, using Step 8 with the current product densities \(h_i=1+v\sum_j z_jg_j\), \(0\le v\le1\), and \(a_{ij}=z_j/(jt)\) for \(t>0\).
When \(|z_j|\le jt\) as well, \(t\ge0\), this gives
\( |\log(H(z)/H(0))|\le C_1 t\sqrt{mdL}\).

Step 10 [uses 9]. Continue to assume \(dL\le m\). Let \(B(t)=H((-jt)_j)\). For all \(t\ge0\),
\[
 |B(t)|\le B(0)\exp(C_2 t\sqrt{mdL}) .
\]
Indeed take \(u=t/\eta\), \(z_j=-jt/\cosh(ju)\). These satisfy both bounds in Step 9 since \(\cosh v\ge v\) for \(v\ge0\).
The trigonometric polynomial \(H((z_j\cos(j\theta))_j)\) has degree at most \(2d\), with Step 9's upper bound on the real axis.
At \(\theta=iu\) its value is \(B(t)\), losing at most \(e^{2du}\) by the maximum principle after multiplying by \(e^{2di\theta}\) to obtain a polynomial in \(e^{i\theta}\).
Also \(B(t)\ge B(0)\exp(-C_1 t\sqrt{mdL})\) for \(0\le t\le\eta/J\) by Step 9 directly.

Step 11 [uses 7,10]. For all sufficiently large \(m\) and \(dL\le\delta m\) with a sufficiently small absolute \(\delta>0\), the functional
\[
 \Lambda(f)=\int_0^\infty B(t)\,m(1+t)^{-m-1}\,dt
\]
is strictly positive for every such \(f\). Normalize \(B(0)=1\), take \(C_2\ge C_1\), \(C_2\sqrt\delta\le1/8\), and \(2\delta\le\eta/32\).
Then \(B\ge0\) through \(32/m\), with contribution on \([0,1/m]\) at least \(e^{-1/8}(1-(1+1/m)^{-m})\ge e^{-1/8}/2\).
On \([32/m,1]\) the absolute contribution is at most \(\int_{32/m}^\infty m e^{-3mt/8}\,dt\) by \(\log(1+t)\ge t/2\).
For \(t\ge1\), \(|B(t)|\le e^{m/8}(4t)^d\) by applying the same circle argument to \(B((1+\cos\theta)/2)\) of degree at most \(d\) (each nonconstant factor costs at least one frequency unit), with \(\cosh u=2t-1\).
This tail costs at most \(e^{m/8}4^d m 2^{d-m}/(m-d)=o(1)\) uniformly on reducing \(\delta\le1/16\). This proves positivity, with zero input giving zero.

Step 12 [uses 1,7,11]. On a character of total degree at most \(d\) with \(s\) nonzero coordinates, the product integral defining \(B(t)\) is \((-t)^s\) by reproduction.
Thus \(\Lambda\) has moments \(b_s=(-1)^s/\binom{m-1}{s}\) by substituting \(t=v/(1-v)\) and integrating by parts.
Pin one uniformly chosen coordinate to zero and apply \(\Lambda\) to the remaining coordinates.
The resulting functional agrees with Haar on degree at most \(d\), since constants are preserved and \((m-s)b_s+s b_{s-1}=0\) for \(1\le s\le d\).
This gives positive cubature. Indeed the vector of real sine and cosine moments of \(\Lambda\) belongs to the compact convex hull of their evaluation vectors on the torus, since strict separation would contradict Step 11 after subtracting a constant.
In particular any polynomial nonpositive on the hyperplanes has nonpositive mean by applying Step 11 to the negatives of the restrictions.
Since \(L\lesssim\log m\), this gives \(d^*(m,r)\gtrsim m/\log m\) for all radii in Step 1.

Step 13 [uses 1,12, THM_HARMONIC_TAPER]. For completeness repeat the Wave 60E upper bound. Fix \(\epsilon>0\), \(r_i\le c/m\), and for large \(m\) set
\(D=M=\lfloor m/\log^2m\rfloor\), \(b=\lceil(1+\epsilon/2)m/(2\log m)\rceil\), \(h=\sum_{j=1}^D1/j\), \(p_j=1/(jh)\).
Set \(a_0=1,a_{\pm j}=-p_j/2\) through \(D\), zero elsewhere, \(Z_0=\sum a_j^2\), \(G=b-m/(2hZ_0)\).
On a subset \(S\) put \(T_S(v)=\sum_{n\in\mathbb Z^S}(v-|n|_1)_+\prod_{i\in S}a_{n_i}e(n_ix_i)\), \(T=T_{[m]}(b)\).
By Parseval and Jensen, \(\int T^2\ge Z_0^m G^2\) for \(G>0\), since the law \(a_j^2/Z_0\) has mean absolute index \(1/(2hZ_0)\).
Omitting coordinate \(i\), set \(V_j=T_S(b-j)\), \(Y_j=V_0-V_j\). Then \(\int V_j^2\le b^2 Z_0^{m-1}\), \(\int Y_j^2\le j^2 Z_0^{m-1}\) by the Lipschitz cutoff.
On slab \(i\), \(T=\sum_{j=1}^D p_j(Y_j+(1-\cos(2\pi jx_i))V_j)\), where the cosine loss is at most \(l_j=20j^2r_i^2\).
By weighted Cauchy with \(C_i=\sum p_j(j+b l_j)\),
\[
 T^2\le R_i=C_i\sum p_j(Y_j^2/j+l_j V_j^2/b),\qquad \int R_i\le C_i^2 Z_0^{m-1}.
\]
The normalized kernel \(W=U_M/M\) has mean \(1/M\) and is at least \(q_i=1-20M^2r_i^2\) there by averaging cosines of differences.
Thus \(T^2-\sum_i W(x_i)R_i/q_i\) works since \(G\sim\epsilon m/(4\log m)\), \(q_i\to1\), \(C_i/G = O_{c,\epsilon}(\log^{-2} m)\) uniformly, giving \(\sum_i C_i^2/(M q_i)< Z_0 G^2\).
The degree is at most \(2b+M-1\le(1+\epsilon)m/\log m\) eventually. Together this determines the unrestricted order, leaving the lower leading constant undetermined.

Step 14 [finite checks, uses 12]. For \(m=6,d=3\), take the five free coordinates in random order on the quarter grid.
The counts at zero and at one half are \((0,1),(0,4),(3,1)\) with probabilities \(2/3,1/6,1/6\), splitting each remaining entry independently between the two odd quarters equally.
The verifier checks the moments in Step 12. For \(m=3\) instead, writing \(u_i=\cos(2\pi x_i)\), the polynomial \(3-2\sum u_i-\sum u_i^2+2\sum_{i<j}u_i u_j\) has mean \(3/2\) and restricts to minus the squared difference of the other two cosines.
