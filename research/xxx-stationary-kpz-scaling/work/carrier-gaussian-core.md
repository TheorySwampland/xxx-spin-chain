# Carrier regularity and the Gaussian form-core obstruction

Date: 2026-10-29. Status: analytic Gaussian-chaos calculation and functional-analytic obstruction, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

The stationary boundary orientation has a sharp regularity threshold in the Gaussian noise space. Let \(\gamma\) be the law of the two-sided physical white noise, let \(\mathcal N\) be its Ornstein–Uhlenbeck number operator, and put

\[
H_\gamma^s=D((1+\mathcal N)^{s/2}),\qquad s\geq0,
\]

with the usual completed negative spaces when needed. For every positive carrier label \((\xi,y)\), every component at a fixed spatial cut satisfies

\[
\boxed{N_{\xi,y}^\alpha\in H_\gamma^s\quad\Longleftrightarrow\quad s<1.}
\tag{1}
\]

Every nonzero smooth spatial smearing has the same threshold. At the critical index, its cutoff Gaussian Dirichlet energy diverges logarithmically with an explicit coefficient.

This yields a concrete graph obstruction for the physical weak-current form from [the current comparison](weak-current-form.md). One can choose a linear physical packet \(U=W^\alpha(f)\) and a positive-rapidity carrier \(F\) such that its initial Hamiltonian row \(L(G)=B(U,G)\) obeys

\[
L(P)=0\quad\hbox{for every fixed Gaussian packet polynomial }P,
\qquad L(F)\ne0.
\tag{2}
\]

For every \(s<1\), there is an explicit sequence of finite Gaussian packet polynomials \(F_n\to F\) in \(H_\gamma^s\). Hence

\[
\boxed{g_n:=F-F_n\longrightarrow0\text{ in }H_\gamma^s,
\qquad L(g_n)=L(F)\ne0.}
\tag{3}
\]

The scalar current row is therefore nonclosable on each such Gaussian Sobolev space. At \(s\geq1\), the carrier is not in the space. Changing to a logarithmically weakened critical Gaussian norm does not remove the obstruction whenever ordinary Gaussian cylinders remain dense and the carrier is included.

The scope is specific. A nonclosable row does not by itself exclude a closed form with a stronger, different form norm. The result excludes an \(L^2(\gamma)\)-valued generator containing the linear physical packet in its operator domain, and excludes a continuous antisymmetric form whose form core is the ordinary Gaussian cylinder algebra and whose domain also contains the tested carrier. It does not exclude a Stone or Koopman group on a different spectral core, with the cylinder observables outside its \(L^2\) generator domain.

## Mehler coupling of two carrier copies

Use the [stationary common-noise carrier](joint-boundary-spin-law.md),

\[
dN=V(N)dW-\frac ND\,du,
\quad
V(n)=\frac{\xi P_n+yR_n}{D},
\quad D=\xi^2+y^2,
\quad R_nv=v\times n.
\]

Let \(W'\) be independent white noise and couple a second input by

\[
W_c=cW+\sqrt{1-c^2}\,W',\qquad0<c<1.
\]

The corresponding stationary carriers \(N(W)\) and \(N(W_c)\) have correlated Brownian increments with cross covariance \(cI\,du\). Their angle \(z=N(W)\cdot N(W_c)\) has the closed drift and variance

\[
b_c(z)=\frac{A_c(1+z^2)-B_cz}{D^2},
\qquad
v_c(z)=\frac{(1-z^2)(B_c-2A_cz)}{D^2},
\]

\[
A_c=c\xi^2,
\qquad B_c=2[\xi^2+(1-c)y^2]>2A_c.
\tag{4}
\]

For example, the cross drift uses
\(\operatorname{tr}(V(N)V(M)^{\mathsf T})
=[\xi^2(1+z^2)+2y^2z]/D^2\).
The same calculation of the one-dimensional stationary equation as in the joint orientation note gives

\[
\rho_c(z)=\frac{B_c^2-4A_c^2}{2(B_c-2A_cz)^2},
\qquad -1<z<1.
\]

Put

\[
q(c)=\frac{B_c}{2A_c}
=\frac{\xi^2+(1-c)y^2}{c\xi^2},
\qquad
m(q)=q-(q^2-1)\operatorname{arccoth}q.
\]

Rotation covariance yields the exact Mehler covariance

\[
\boxed{
\mathbb E[N^\alpha(W)N^\beta(W_c)]
=\frac{\delta_{\alpha\beta}}3m(q(c)).
}
\tag{5}
\]

Here \(\operatorname{arccoth}q=\frac12\log[(q+1)/(q-1)]\). The Mehler semigroup \(P_t=e^{-t\mathcal N}\) corresponds to \(c=e^{-t}\).

As \(t\downarrow0\),

\[
q(e^{-t})-1=\frac D{\xi^2}t+O(t^2),
\]

\[
\boxed{
1-m(q(e^{-t}))
=\frac D{\xi^2}t\log\frac1t+O(t).
}
\tag{6}
\]

Thus the failure of Gaussian first-order regularity is logarithmic, despite boundedness of the carrier itself.

## Exact chaos weight

Write one component as a Wiener-chaos expansion

\[
N^\alpha=\sum_{n\geq1}I_n(f_n),\qquad
a_n=n!\|f_n\|^2.
\]

Then \(\langle N^\alpha,P_tN^\alpha\rangle=\sum_na_ne^{-nt}\). Put

\[
r=\frac{y^2}{\xi^2},\qquad A=1+r=\frac D{\xi^2}.
\]

The convergent expansion

\[
m(q)=\sum_{\substack{j\geq1\\j\text{ odd}}}
\frac2{j(j+2)}q^{-j},
\qquad q(c)=\frac{A-rc}{c},
\]

gives the exact positive coefficients

\[
\boxed{
a_n=\frac2{3A^n}
\sum_{\substack{1\leq j\leq n\\j\text{ odd}}}
\binom{n-1}{j-1}\frac{r^{n-j}}{j(j+2)}.
}
\tag{7}
\]

For \(r>0\), a useful equivalent formula is

\[
a_n=\frac2{3A}\,
\mathbb E\left[
\frac{\mathbf1_{K\text{ even}}}{(K+1)(K+3)}
\right],
\qquad K\sim\operatorname{Bin}(n-1,A^{-1}).
\]

Binomial concentration, or its elementary integral representation, gives

\[
a_n=\frac A{3n^2}+O(n^{-3})
\qquad(r>0).
\tag{8}
\]

The parity correction is exponentially small for fixed \(r>0\). At \(r=0\), the exact answer is instead

\[
\boxed{
a_n=\begin{cases}
2/[3n(n+2)],&n\text{ odd},\\
0,&n\text{ even}.
\end{cases}}
\tag{9}
\]

Both cases imply

\[
\boxed{
\sum_{n>L}(1+n)^sa_n
\sim\frac{D}{3\xi^2(1-s)}L^{s-1},\qquad s<1,
}
\tag{10}
\]

and

\[
\boxed{
\sum_{n\leq L}na_n
\sim\frac D{3\xi^2}\log L.
}
\tag{11}
\]

These formulas prove (1) and quantify its critical divergence. In particular, the carrier is not in the first Gaussian Dirichlet domain \(D(\mathcal N^{1/2})\).

## Spatial smearing and local noise sensitivity

Spatial smoothing does not improve this Gaussian threshold. For the same carrier label in the two correlated inputs, conditioning on the joint past at the earlier position gives

\[
\mathbb E[N^\alpha(W,u)N^\beta(W_c,v)]
=\frac{\delta_{\alpha\beta}}3
m(q(c))e^{-|u-v|/D}.
\tag{12}
\]

For \(F_g=\int g(u)N^\alpha(u)du\), define

\[
K_D(g,h)=\iint g(u)h(v)e^{-|u-v|/D}\,du\,dv.
\]

Its Mehler covariance is \(m(q(c))K_D(g,h)/3\). Consequently every chaos coefficient in (7) is multiplied by \(K_D(g,g)\). The exponential kernel has strictly positive Fourier transform \(2D/(1+D^2k^2)\), so \(K_D(g,g)>0\) for every nonzero smooth test. Equations (1), (10), and (11) therefore hold for every such smearing, with that additional factor.

There is a direct interpretation in terms of Gaussian noise derivatives. A perturbation of the input at a finite earlier position \(r<u\) gives the local Malliavin derivative

\[
D_rN(u)=H_{u,r}V(N(r)),
\]

where \(H\) is the homogeneous tangent propagator. Its second moment is critical:
\(\mathbb E|H_{u,r}v|^2=|v|^2\) for tangent \(v\).
Hence

\[
\boxed{
\mathbb E\|D_rN(u)\|_F^2=\frac2D,
\qquad r<u.
}
\tag{13}
\]

Integrating over an arbitrarily long input past gives infinite Gaussian Dirichlet energy. This can also be read as a contradiction proof: if the stationary carrier belonged to the closed Malliavin domain, the finite-window chain rule would give (13) on every finite past interval, forcing an infinite domain norm. The localized derivative formula is valid even though the global Gaussian derivative is not square integrable.

The same argument applies after spatial smearing. For \(r\) earlier than the support of \(g\), its component derivative has constant mean-square size

\[
\mathbb E\|D_rF_g\|^2
=\frac{2}{3D}K_D(g,g)>0.
\]

The stationary carrier forgets a finite boundary in ordinary \(L^p\), \(p<2\), but its critical mean-square sensitivity to arbitrarily remote noise does not decay. This distinguishes spatial tail convergence from Gaussian differentiability.

## A concrete current-row countersequence

The [weak microscopic current form](weak-current-form.md) supplies a nonzero example directly in the initial Hamiltonian row. Fix a retained label \((\eta,v)\) with \(v\ne0\), put \(D_i=\eta^2+v^2\), and take \(F=N_i^\alpha(w)\). Choose \(f\geq0\), nonzero and supported strictly before \(w\), and let \(U=W^\alpha(f)\). Then

\[
\boxed{
L(F):=B(U,F)
=\frac{2\eta v}{3D_i^3}
\int f(u)e^{-(w-u)/D_i}du\ne0.
}
\tag{14}

The same microscopic limit gives \(L(P)=0\) for every fixed ordered Gaussian packet polynomial \(P\). This is the initial physical-time generator pairing of \(U\), not an unrelated linear functional chosen afterward.

Choose a smooth compactly supported Cameron–Martin orthonormal basis \((e_k)\), and let \(P_M\) be projection onto its first \(M\) elements. In the chaos expansion of \(F\), set

\[
F_{L,M}=\sum_{n\leq L}I_n(P_M^{\otimes n}f_n).
\tag{15}
\]

This is an ordinary finite polynomial in the smooth Gaussian packets \(W(e_1),\ldots,W(e_M)\). Finite chaos truncation alone would not ensure this finite-coordinate property; the tensor projection in (15) does.

For each \(s<1\), choose \(M(L)\) large enough that the retained-chaos \(H_\gamma^s\) error is at most \(L^{s-2}\). Equation (10) then gives

\[
\|F-F_{L,M(L)}\|_{H_\gamma^s}^2=O(L^{s-1})\longrightarrow0.
\]

On the linear domain generated by cylinders and \(F\), define
\(g_L=F-F_{L,M(L)}\). These are the promised explicit graph witnesses:

\[
g_L\to0\text{ in }H_\gamma^s,
\qquad L(g_L)=L(F)\ne0.
\tag{16}

Thus the scalar row is nonclosable on \(H_\gamma^s\), and its amplification on these approximants is at least of order \(L^{(1-s)/2}\). Spatially smeared carrier tests can be used instead by (12), without changing the conclusion.

The argument extends to any diagonal Gaussian-chaos energy norm in which finite cylinders are dense and the tested carrier belongs. For example, weights \(n/(\log n)^p\), \(p>1\), include the carrier but still allow the same countersequence. A change of Gaussian Sobolev weights alone does not repair the row.

## A positive critical defect energy

A logarithmic normalization identifies precisely which energy is lost by ordinary Gaussian approximation. For a finite set of distinct labels and one fixed component, the correlated-input covariance is

\[
\mathbb E[N_i^\alpha(W)N_j^\alpha(W_c)]
=\frac13m(q_{ij}(c)),
\]

\[
q_{ij}(c)
=\frac{D_i+D_j-2c y_i y_j}{2c\xi_i\xi_j}.
\tag{17}

For distinct labels \(q_{ij}(1)>1\), so the OU-Abel Dirichlet pairing is finite:

\[
\boxed{
-\left.\frac d{dt}\right|_{0+}
\langle N_i^\alpha,P_tN_j^\alpha\rangle
=-\frac{D_i+D_j}{6\xi_i\xi_j}m'(q_{ij}(1)).
}
\tag{18}

This is an Abel pairing, not an ordinary closed Dirichlet-form pairing of two domain vectors: the individual carriers lie outside that domain. For generic distinct labels the chaos cross-series converges absolutely. The only unit-circle boundary exception is a reflected pair with the same \(\xi\) and opposite nonzero rapidities. Then its chaos coefficients are \((-1)^{n+1}a_n\), and the Dirichlet cross-series converges conditionally. In both cases its cutoff divided by \(\log L\) tends to zero.

To check this distinction, write \(q_{ij}(c)=A/c-b\). Its possible branch points come from \(q=\pm1\). Distinct positive labels put both outside the unit circle, except that the reflected pair places one at \(c=-1\). In that exceptional case \(m(q_{ij}(c))=-m(q_{ii}(-c))\), giving the stated alternating coefficients. Equation (8) then controls their cutoff sum.

Let \(\Pi_n\) be the \(n\)-th chaos projection. For
\(F=g+\sum_i a_iN_i^\alpha\), with \(g\in H_\gamma^1\), equations (11) and (18) give the positive limit

\[
\boxed{
\mathcal E_{\mathrm{bdry}}(F)
:={\lim_{L\to\infty}}\frac1{\log L}
\sum_{n\leq L}n\|\Pi_nF\|_2^2
=\sum_i|a_i|^2\frac{D_i}{3\xi_i^2}.
}
\tag{19}

The cross terms with \(g\) vanish after division by \(\log L\), by Cauchy–Schwarz and its finite ordinary Dirichlet energy. In particular, a nonzero finite linear combination of distinct carriers is not in \(H_\gamma^1\). Spatial smearing replaces each diagonal coefficient in (19) by \(D_iK_{D_i}(g_i,g_i)/(3\xi_i^2)\).

This positive defect energy is itself nonclosable on Gaussian \(L^2\). For the sequence in (16),

\[
\mathcal E_{\mathrm{bdry}}(g_L)>0,
\qquad
\mathcal E_{\mathrm{bdry}}(g_L-g_M)=0,
\qquad g_L\to0\text{ in }L^2.
\]

Thus merely appending the renormalized quadratic energy to the \(L^2\) norm creates extra completion directions whose Gaussian observable is zero. It does not produce a closed energy on the original Gaussian probability space.

An explicit faithful larger energy space is possible at the level of a fixed finite linear carrier family: take the direct sum
\(H_\gamma^1\oplus\operatorname{span}\{N_i^\alpha\}\)
with the \(H_\gamma^1\) norm on the first part and the positive carrier metric in (19) on the second. The decomposition is unique by (19), and its embedding into \(L^2\) is continuous. Ordinary Gaussian cylinders are not dense in this new energy topology. This construction delineates an available type of domain enlargement; it does not supply a Hamiltonian generator, a product-preserving flow, or a microscopic energy estimate selecting that enlargement.

## Precise closed-form scope

Suppose a densely defined \(L^2(\gamma)\)-valued operator \(A\) contains the linear packet \(U\) from (14) in its operator domain and realizes the weak microscopic pairings. Since Gaussian packet polynomials are dense in \(L^2\),

\[
\langle AU,P\rangle=0\quad\hbox{for every such }P
\quad\Longrightarrow\quad AU=0.
\]

Its nonzero pairing with \(F\) is then impossible. This excludes such an operator realization, independently of whether one subsequently asks for skew-adjointness.

A closed form requires a separate statement. Let \(V\) be its Hilbert form domain, continuously embedded in \(L^2\), and suppose the form is continuous on \(V\times V\). If ordinary Gaussian cylinders are a form core and both \(U,F\in V\), continuity of the row \(B(U,\cdot)\) again contradicts (2). For \(V=H_\gamma^s\), (1) makes this obstruction exhaustive: below one the carrier belongs and the cylinder core is dense; at or above one the carrier is excluded.

A nonclosable scalar row by itself does not exclude all closed forms with different form norms. Rows of familiar closed Dirichlet forms can also be unbounded and nonclosable as scalar functionals of the ambient \(L^2\) norm. The valid obstruction here is the combination of the nonzero carrier pairing with Gaussian-cylinder form-core density. A different spectral core, a corrected observable domain, or an enlarged state space can evade that premise.

Nor can a finite loss of spatial Sobolev regularity turn this into an \(L^2\) current random distribution. Any \(L^2(\gamma;H^{-r}_{\mathrm{loc}})\) current would have square-integrable pairings with every smooth spatial packet. The vanishing Gaussian-cylinder pairings and nonzero carrier pairings would then repeat the same density contradiction. Such a statement concerns an ordinary \(L^2\)-valued random distribution, not a generalized functional on a specially chosen nonlinear core.

The result is compatible with a fixed-positive-label Stone/Koopman group whose \(L^2\) generator uses a different spectral domain. In particular an \(L^p\), \(p<2\), derivative of a cylinder observable need not place that observable in the \(L^2\) generator domain. The missing physical-time construction must justify its core and its fundamental-label limit; Gaussian invariance and the finite weak current form do not make those domain choices automatic.
