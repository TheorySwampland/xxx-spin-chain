# Fredholm winding sector

Date: 2026-11-15. Status: an exact auxiliary-field reduction on the established compact contours, not independently reviewed. No numerical simulation or quadrature was performed. The stationary KPZ asymptotic remains unresolved.

The nonperiodicity of the Gaussian field in [the scalar Fredholm representation](gaussian-fredholm-source.md) comes from a symmetric covariance of rank two. Those two Gaussian degrees of freedom can be integrated out exactly. The result is an absolutely convergent sum over the number of shifted sources, with a periodic analytic residual Gaussian field and explicit integer monomials in the vertex weights. This removes a genuine obstacle to samplewise local contour analysis without replacing the full expectation by a mean kernel.

## Winding covariance

Use the contours and angular coordinates of the Fredholm construction,

\[
w=ce^{i\theta},\qquad a=\epsilon e^{i\vartheta},\qquad b=(\epsilon/2)e^{i\upsilon},\qquad c=\frac14.
\tag{1}
\]

The components are $W_-$, $W_+$, $Q_0$, and $Q_1$. Define two real functions on the disjoint union of their parameter intervals by

\[
e(x)=\mathbf1_{Q_1}(x),\qquad
f(x)=
\begin{cases}
\theta,&x\in W_-,\\
2\theta,&x\in W_+,\\
-2\vartheta,&x\in Q_0,\\
0,&x\in Q_1.
\end{cases}
\tag{2}
\]

Inspecting the explicit logarithms defining the covariance $C$ gives the decomposition

\[
\boxed{C(x,y)=C^{\rm per}(x,y)+i[f(x)e(y)+e(x)f(y)].}
\tag{3}
\]

Indeed, the only angular terms in those logarithms are $i\theta$ in the $W_-Q_1$ entry, $2i\theta$ in the $W_+Q_1$ entry, and $-2i\vartheta$ in the $Q_0Q_1$ entry. Every other term is a constant or a convergent logarithmic power series in rational coordinate ratios. Removing these three terms leaves a single-valued, periodic covariance on the four circles. Both summands in (3) have zero diagonal.

The periodic remainder is jointly holomorphic on sufficiently small product annuli about the four circles. To see this directly, its nonconstant terms involve the same convergent series as the original construction: $|w-w'|\leq1/2$, $|b/a|=1/2$, and $|q/w|\ll1$. These inequalities remain strict on slightly enlarged closed annuli. Their separated-function expansions have absolutely summable square-root coefficients on any strictly smaller such enlargement. The same real-Gaussian construction used for the original field therefore produces a centered complex Gaussian field $\psi$ with covariance $C^{\rm per}$ and almost surely holomorphic sample paths there. This statement is local to the separated annuli; it does not assert a continuation through source or interaction poles.

Let $X,Y$ be independent standard real Gaussians, independent of $\psi$, and set

\[
\eta=\frac{X+iY}{\sqrt2},\qquad
\xi=\frac{X-iY}{\sqrt2}.
\]

Then $\mathbb E\eta^2=\mathbb E\xi^2=0$ and $\mathbb E\eta\xi=1$. Consequently

\[
\boxed{\phi(x)=\psi(x)+f(x)\eta+i e(x)\xi}
\tag{4}
\]

is another admissible realization of the full covariance $C$. The scalar determinant expectation is unchanged: its integrable Fredholm expansion depends on the Gaussian field only through its prescribed bilinear contractions.

## Exact integration of the winding

Consider a balanced Fredholm configuration with $n$ row vertices and $n$ source vertices, of which $r$ belong to $Q_1$. Write $F=\sum_x f(x)$ for the sum over all its vertices. Its winding multiplier is

\[
\exp(F\eta+i r\xi).
\]

The elementary Gaussian moment identity gives

\[
\boxed{\mathbb E_{X,Y}\exp(F\eta+i r\xi)=e^{irF}.}
\tag{5}
\]

Since $r$ is an integer, the right side is a product of single-valued monomials. Specifically, define

\[
\chi_r(W_s,w)=\left(\frac wc\right)^{r(s+3)/2},\qquad
\chi_r(Q_0,a)=\left(\frac a\epsilon\right)^{-2r},\qquad
\chi_r(Q_1,b)=1.
\tag{6}
\]

Here $s=-1,+1$, so the row exponents are respectively $r$ and $2r$. On the original circles all these factors have modulus one. Equation (5) is exactly

\[
e^{irF}=\prod_{\text{all vertices }x}\chi_r(x).
\tag{7}
\]

The dependence on $r$ is essential. Replacing it by a fixed typical occupation or dropping the $Q_0$ monomial changes the pair interaction.

## Sector Fredholm representation

Retain the original definitions

\[
b_{m,t}(w)=\exp\!\left[-\frac{it}{2w(w-1)}\right]
\left(\frac w{w-1}\right)^m,
\qquad
\alpha_s(w)=\frac{s w}{2}\kappa^{\mathbf1_{s=+1}-1}b_{m,t}(w),
\]

\[
\beta_\sigma(q)=q\kappa^\sigma b_{m,t}(q+\sigma)^{-1},\qquad
t_s(w,z)=\frac1{(w-z)(w-z+s)},\qquad
g(w-q)=\frac1{(w-q)((w-q)^2-1)}.
\tag{8}
\]

Let $V^{\rm per}(x)=e^{\psi(x)}$; no diagonal Wick correction is needed because $C^{\rm per}(x,x)=0$. For an external integer $r\geq0$ and a fugacity $y$, set

\[
\begin{aligned}
\mathsf L^{\psi;r}_{\kappa,m,t}(y;w,w')
={}&\sum_{s=\pm1}\alpha_s(w)\chi_r(W_s,w)V^{\rm per}_{W_s}(w)\\
&\times\sum_{\sigma=0}^1\int\frac{d\vartheta}{2\pi}\,
t_s(w,q_\sigma+\sigma)\,
\beta_\sigma(q_\sigma)y^\sigma
\chi_r(Q_\sigma,q_\sigma)V^{\rm per}_{Q_\sigma}(q_\sigma)
g(w'-q_\sigma).
\end{aligned}
\tag{9}
\]

Every operator in (9) is trace class almost surely. Its determinant is entire in $y$. The exact generating series is

\[
\boxed{
\mathcal Q^{\rm rat}_\kappa(m,t)
=\kappa^m\sum_{r=0}^{\infty}[y^r]\,
\mathbb E_\psi\operatorname{Det}
\bigl(I-\mathsf L^{\psi;r}_{\kappa,m,t}(y)\bigr).
}
\tag{10}
\]

To prove (10), expand its order-$n$ Fredholm coefficient. A source configuration with $k$ shifted sources carries $y^k$. The extraction $[y^r]$ forces $k=r$, and the remaining monomial product is precisely (7). Averaging $\psi$ and restoring the winding moment (5) reproduces every pair factor of the original order-$n$ coefficient. Summing over $r$ restores every source assignment exactly once.

The extra sector index does not represent a new approximation or a cutoff of the particle number. It is the original number of $Q_1$ vertices, and satisfies $0\leq r\leq n$ in each coefficient. The two original source phases in (8) are retained unchanged.

## Convergence and source operation

The passage to (10) is controlled by the existing determinant-alternant estimate. After the winding covariance is removed, the only covariance coefficient diverging as $\epsilon\downarrow0$ is still the common $Q_0Q_1$ coefficient $2\log(1/\epsilon)$. The remaining covariance has a uniform bounded-variance realization. Thus its absolute Gaussian product moment has the same bound

\[
\mathbb E_\psi\left|\prod_{j=1}^{2n}V^{\rm per}(x_j)\right|
\leq e^{C n^2+C n}\epsilon^{-n^2/2}.
\tag{11}
\]

The factors (6) have modulus one on the original contours. They therefore do not affect the source divided-difference estimate or the absolute integral estimate for a fixed occupation sector. Including the sector multiplicities gives, after making the fixed $\epsilon$ sufficiently small if necessary,

\[
\sum_{r=0}^{n}\mathbb E_\psi\bigl[
\text{absolute order-$n$, $r$-source coefficient integral in (10)}
\bigr]
\leq\frac{n^n}{(n!)^2}B(m,t,\epsilon)^n
\bigl(C\epsilon^{1/4}\bigr)^{n^2}.
\tag{12}
\]

This proves absolute summability and justifies the Gaussian integration, coefficient extraction and order summation. The same proof with Cauchy's formula in $\kappa$ permits the complete physical operation

\[
2\Delta_m\partial_\kappa^2\big|_{\kappa=1}
\left[\mathcal Q^{\rm rat}_\kappa(m,t)-\mathcal Q^{\rm rat}_\kappa(m,0)\right]
\tag{13}
\]

inside the sum and expectation. At positive separation (13) is $4C(m,t)$ by the adopted physical endpoint identity. The susceptibility identity still supplies the origin contact. In the established controlled hydrodynamic window, $n\leq K_t=O(t)$ also gives $r\leq K_t$ with the same Gaussian order-tail error.

## Full logarithmic mode

The constant source covariance $2\log(1/\epsilon)$ can also be integrated out in the same occupation-sector construction. This gives a stronger moment estimate for the resulting sector sum. Define, using the original angular branches,

\[
\lambda(W_-,w)=\log w,\qquad
\lambda(W_+,w)=2\log w,\qquad
\lambda(Q_0,a)=-2\log a,\qquad
\lambda(Q_1,b)=0,
\]

\[
C^0(x,y)=C(x,y)-\lambda(x)e(y)-e(x)\lambda(y).
\tag{13a}
\]

The covariance $C^0$ is periodic and holomorphic on the same product annuli. Its separated-function construction now has bounded variance uniformly as $\epsilon\downarrow0$: both the angular winding and the sole diverging constant have been removed. Let $\psi^0$ realize it.

For a compatible full-field realization, put $A=2\log(1/\epsilon)\geq1$ and take the independent null Gaussian pair $\eta,\xi$ used above. Then

\[
\phi(x)=\psi^0(x)+\frac{\lambda(x)}{\sqrt A}\eta+\sqrt A\,e(x)\xi.
\tag{13b}
\]

Its covariance is exactly $C$. Its absolute product moments obey the original integrability bound: in a configuration with $\ell$ unshifted and $r$ shifted sources, $\sum_x\lambda(x)=A\ell+O(n)$, where the complex remainder is uniformly bounded by $Cn$. The real variance of the last two terms summed over the vertices is therefore $An^2/2+O(n^2)$. Their exponential absolute moment is bounded by $\epsilon^{-n^2/2}e^{Cn^2}$, as in the original representation. This rescaling is needed: using unit-scale null modes without the factors $\sqrt A$ can introduce an unnecessary variance of order $\log^2(1/\epsilon)$ and would not justify the same Fubini argument.

Integrating those two modes gives $\exp(r\sum_x\lambda(x))$. Thus (9)–(10) remain exact with $\psi$ replaced by $\psi^0$ and the monomials replaced by

\[
\widetilde\chi_r(W_s,w)=w^{r(s+3)/2},\qquad
\widetilde\chi_r(Q_0,a)=a^{-2r},\qquad
\widetilde\chi_r(Q_1,b)=1.
\tag{13c}
\]

Unlike (6), these factors do not all have modulus one. Their complete magnitude is nevertheless controlled after the coefficient extraction fixes the actual shifted occupation to $r$. The undressed determinants and source differentials supply $\epsilon^{n^2-\ell r}$, the new $Q_0$ factors cost $\epsilon^{-2\ell r}$, and the row monomials have modulus at most one. The remaining source degree is consequently

\[
\boxed{\epsilon^{n^2-3\ell r}\leq\epsilon^{n^2/4},\qquad \ell+r=n.}
\tag{13d}
\]

For each fixed finite $p\geq1$, the residual field obeys

\[
\left\|\prod_{j=1}^{2n}e^{\psi^0(x_j)}\right\|_{L^p}
\leq e^{C_p n^2}.
\tag{13e}
\]

Minkowski's inequality, (13d), and a sufficiently small fixed $\epsilon$ therefore give a summable Gaussian order bound in $L^p$ for the **complete occupation-sector sum**

\[
Z(m,t)=\sum_{r\geq0}[y^r]\operatorname{Det}
\bigl(I-\widetilde{\mathsf L}^{\psi^0;r}_{\kappa,m,t}(y)\bigr).
\]

Here the tilde means exactly the substitutions (13c); in particular both source phases are unchanged. One obtains $\|Z(m,t)\|_{L^p}\leq C_p\exp[C_p(1+m+|t|)^2]$. This is a statement about the partially averaged source, not an assertion of arbitrary $L^p$ moments for the original random determinant before these two modes are integrated out.

The same scaled analytic-kernel interpolation as in [the source Taylor reduction](fredholm-source-taylor-reduction.md) applies after (13c). If $Z_N$ uses that note's degree-$N-1$ truncation of $g$, its scalar determinant has rank at most $N$, and its sector sum terminates at $r=N$. The complete estimate is

\[
\|Z(m,t)-Z_N(m,t)\|_{L^p}
\leq C_p\rho^N\exp[C_p(1+m+|t|)^2],\qquad 0<\rho<1.
\tag{13f}
\]

It also holds after the complete counting Hessian, with its prefactor included, by Cauchy's formula. This identifies a finite family of random finite matrices with analytic residual samples and a controlled source error. It does not give a uniform-in-time bound on their moments or a long-time limiting law.

## Sector phase

The winding elimination changes the deterministic phases that a sectorwise steepest-descent calculation would have to use. Write

\[
\Phi(x)=m\log\frac{x}{x-1}-\frac{it}{2x(x-1)}.
\tag{14}
\]

Apart from the fixed contour Jacobians and other rational amplitudes, the row phase is $\Phi(w)+ar\log(w/c)$, with $a=1$ on $W_-$ and $a=2$ on $W_+$. The unshifted source phase is $-\Phi(q)-2r\log(q/\epsilon)$, while the shifted source phase is $-\Phi(q+1)$. Hence their deterministic stationary equations are respectively

\[
\Phi'(w)+\frac{ar}{w}=0,\qquad
\Phi'(q)+\frac{2r}{q}=0,\qquad
\Phi'(q+1)=0.
\tag{15}
\]

The first two belong to the explicit cubic equation

\[
\boxed{2ar x(x-1)^2-2m x(x-1)+it(2x-1)=0,}
\tag{16}
\]

with $a=1,2$. At $r=0$ it reduces to the already known bare quadratic saddle equation. Thus selecting one common bare saddle for all vertices is not justified even after removing the sample monodromy.

For example, if one formally scales $m=Xt^{2/3}$, $r=Rt^{1/3}$ and $x=t^{1/3}u$, the $u$-dependent leading row phase, up to an additive constant, is

\[
t^{1/3}\left[\frac Xu-\frac{i}{2u^2}+aR\log u\right].
\tag{17}
\]

Its stationary equation is $aRu^2-Xu+i=0$. For real $X>0$, $R>0$, its discriminant $X^2-4iaR$ is nonzero, so this particular deterministic sector scaling has no coalescing pair of saddles. Neither (17) nor that observation selects a dominant $r$: coefficient extraction and the residual Gaussian expectation still couple all vertices, and continuation to this escaped scale lies outside the local annuli established above. Equation (16), rather than a bare one-particle phase alone, is the exact source-coupled phase information supplied by the sector reduction.

## Contour implication and limitation

The unaveraged field (4) is not periodic on its parameter circles. Increasing the row angle by $2\pi$ changes its winding part by $2\pi\eta$ on $W_-$ and by $4\pi\eta$ on $W_+$; increasing the $Q_0$ angle changes it by $-4\pi\eta$. Their multipliers consequently have nontrivial random monodromy almost surely. A usual scalar contour deformation that treats these sample multipliers as single-valued holomorphic functions is therefore not justified. The fact that their averaged products are rational does not repair that samplewise step.

After (5), the residual samples and the integer monomials are single-valued and holomorphic in the separated annuli. Small contour deformations within that common domain can consequently be carried out samplewise, with uniform-on-compact Gaussian bounds supplying the subsequent expectation interchange. The winding obstruction has been removed explicitly.

This is still insufficient for the large-time saddle deformation. Reaching the escaping rapidity scale crosses the boundary of the available annuli and the shifted interaction geometry; that continuation has not been constructed. Moreover the new monomials have exponents proportional to $r$. In the normalized angular version (6), their modulus is one on the original circles and can grow exponentially in $r$ under a radial deformation. The full-logarithm version (13c) instead has the complete original-cycle bound (13d). Neither estimate supplies radial control automatically. Thus a contour estimate uniform in the necessary occupation sector is a further task, not a consequence of local analyticity.

The reduction makes the obstruction and its exact remedy concrete: the two winding modes can be eliminated, at the cost of an integer occupation sector coupled to explicit monomial weights. It supplies no limiting kernel or averaged resolvent estimate on the KPZ scale.

The independent [shift-displacement identity](fredholm-shift-displacement.md) gives further samplewise operator structure while retaining these source integrals. Its shifted-denominator approximation has a distinct determinant-integrability gap; the source Taylor approximation, rather than that unproved determinant truncation, is the controlled finite-matrix step used in (13f).
