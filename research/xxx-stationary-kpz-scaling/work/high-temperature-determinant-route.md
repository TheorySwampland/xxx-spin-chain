# High-temperature determinant route

Date: 2026-11-15. Status: a direct integrable reduction, not independently reviewed. The fixed [XXX stationary-profile conjecture](../input/98-xxx-stationary-kpz-scaling.md) remains unresolved. No numerical simulation was performed.

## Result

The infinite-temperature specialization of the dynamical master equation has an explicitly solvable dressing kernel. Its isotropic form is rational:

\[
g(w-z)=\frac{1}{(w-z)((w-z)^2-1)}.
\tag{1}
\]

Every finite-order integrand of the dynamical master equation therefore becomes explicit, with no unevaluated thermodynamic integral equation. The inherited finite-Trotter precursor is a different exact starting object from the physical-chain thermal form-factor sum in [the earlier integrable route](integrable-route.md). Passing from that precursor to the sum of its limiting rational coefficients is a separate issue; this note does not establish that interchange, remove the infinite integration-order sum, or identify the Prähofer–Spohn profile.

The published starting point is [Sakai, arXiv:cond-mat/0703319v4, Theorem 1, equations (3.17), (4.23)–(4.25)](https://arxiv.org/html/cond-mat/0703319v4). That work derives a longitudinal dynamical generating function using a quantum transfer matrix. Its Section 6 explicitly identifies the infinite-temperature specialization as a remaining asymptotic problem. The algebra below solves the linear auxiliary equation in this specialization and isolates its rational source and phase.

The subsequent [source-contour theorem](rational-source-contour.md) makes the coefficient contours compact and independent of integration order. The [series convergence theorem](rational-series-convergence.md) then proves normal convergence of that explicit compact-contour candidate, its counting derivatives, and a finite-order cutoff for every time Taylor coefficient. These results justify independently summing the rational coefficients. Identifying the resulting sum with the physical finite-Trotter source remains a separate step, as formulated in [the source-jet criterion](rational-source-jet-criterion.md).

## Residue reduction

Use Sakai's anisotropy parameter $\Delta=\cosh\eta$ initially with $\eta>0$. At infinite temperature and zero dimensionless field, the auxiliary function is $\mathfrak a(\lambda)=1$. Put

\[
K_\eta(d)=\frac{\sinh(2\eta)}{\sinh(d+\eta)\sinh(d-\eta)}
=\coth(d-\eta)-\coth(d+\eta).
\]

The remaining linear equation is

\[
G(\lambda,\zeta)
=\frac{\sinh\eta}{\sinh(\zeta-\lambda)\sinh(\zeta-\lambda+\eta)}
+\frac12\oint_{\mathcal C}\frac{d\omega}{2\pi i}\,
K_\eta(\lambda-\omega)G(\omega,\zeta).
\tag{2}
\]

Take $\zeta$ near zero and the positively oriented canonical contour around zero. At infinite temperature its vertical sides can be placed at $\operatorname{Re}\omega=\pm c\eta$, with $0<c<1/2$; the horizontal sides are identified using the $i\pi$ periodicity. For $\lambda$ in this narrower strip, the kernel poles $\omega=\lambda\pm\eta$ lie outside. The source has residue $-1$ at $\lambda=\zeta$; its shifted pole is outside. The solution in the meromorphic class inherited from (2) therefore obeys

\[
\oint_{\mathcal C}\frac{d\omega}{2\pi i}\,
K_\eta(\lambda-\omega)G(\omega,\zeta)
=-K_\eta(\lambda-\zeta).
\]

Consequently

\[
\boxed{
G(\lambda,\zeta)
=-\coth(\lambda-\zeta)
+\frac12\coth(\lambda-\zeta-\eta)
+\frac12\coth(\lambda-\zeta+\eta).
}
\tag{3}
\]

Conversely, (3) has only its residue $-1$ pole inside the chosen contour, so substitution proves (2) directly. The difference between two solutions in this meromorphic class is analytic inside the contour; its integral in (2) vanishes, establishing uniqueness in that class. The same contour makes the constant solution $\mathfrak a=1$ satisfy the nonlinear equation: its kernel integral against $\log2$ is zero.

Scale $\lambda=\eta w$, $\zeta=\eta z$. Then $\eta G(\eta w,\eta z)\to g(w-z)$ in (1). Equivalently, the rational equation is solved directly by the residue at $u=z$:

\[
g(w-z)
=\frac{1}{(z-w)(z-w+1)}
+\frac12\oint_{\mathcal C_{\rm rat}}\frac{du}{2\pi i}
\frac{2g(u-z)}{(w-u)^2-1}.
\tag{4}
\]

Here $\mathcal C_{\rm rat}$ encloses the strip $|\operatorname{Re}u|<c$ and closes at imaginary infinity. The integrand decays there. There is no magnetic-field regulator or fixed-string truncation in this calculation.

## Rational master equation

Write $\mathscr Q_{\kappa,N,\epsilon}(m,t)$ for the rational finite-Trotter generating precursor, with the inhomogeneity regulator and endpoint-limit prescription inherited from Sakai's construction. Here $N$ stands for its real-time Trotter data and $\epsilon$ for the source regulators. Source derivatives are taken in this finite precursor before removing its regulators and taking its Trotter limit. The notation $\operatorname{Reg}$ below means precisely this inherited operation; it is not defined by independently summing the continuum coefficients. Set

\[
b_{m,t}(w)
=\exp\!\left[-\frac{it}{2w(w-1)}\right]
\left(\frac{w}{w-1}\right)^m,
\qquad
\mathfrak t(u,v)=\frac{1}{(u-v)(u-v+1)}.
\tag{5}
\]

The coefficient $1/2$ matches the input Hamiltonian: Sakai uses Pauli matrices with coupling $J$, hence $J=1/4$ here. At the isotropic point his $\mathscr H_0$ is exactly $H-L/4$ on a periodic $L$-site chain. The scalar shift cancels, time is unchanged, and $\sigma^z=2S^z$ accounts for $F=4C$ below. The ensemble remains the full normalized trace, with its thermodynamic limit taken before the long-time limit.

For vectors $\boldsymbol w,\boldsymbol z$ of length $n$, define

\[
M_{jk}^{(\kappa)}
=\mathfrak t(z_k,w_j)
\prod_{l=1}^{n}\frac{w_j-z_l-1}{w_j-w_l-1}
+\kappa\mathfrak t(w_j,z_k)
\prod_{l=1}^{n}\frac{w_j-z_l+1}{w_j-w_l+1},
\tag{6}
\]

\[
R_{jk}^{(\kappa)}
=
\begin{cases}
g(w_j-z_k),&z_k\text{ near }0,\\[2mm]
-\kappa g(w_j-z_k+1)
\displaystyle\prod_{l=1}^{n}
\frac{(z_k-w_l-1)(z_k-z_l+1)}{(z_k-w_l+1)(z_k-z_l-1)},&z_k\text{ near }1.
\end{cases}
\tag{7}
\]

The coefficientwise rational specialization of the master equation is recorded as

\[
\boxed{
\begin{aligned}
\mathscr Q_\kappa^{\rm formal}(m,t)
:={}&\sum_{n=0}^{\infty}\frac{\kappa^{m-n}}{2^n(n!)^2}
\int_{\Gamma_{0,1}^{n}}\prod_{j=1}^{n}\frac{dz_j}{2\pi i}
\int_{\mathcal C_{\rm rat}^{n}}\prod_{j=1}^{n}\frac{dw_j}{2\pi i}\\
&\quad\times\prod_{j=1}^{n}\frac{b_{m,t}(w_j)}{b_{m,t}(z_j)}
\prod_{j,k=1}^{n}\frac{w_j-z_k-1}{z_j-z_k-1}
\det M^{(\kappa)}\det R^{(\kappa)}.
\end{aligned}
}
\tag{8}
\]

The $n=0$ term is $\kappa^m$. The factor $2^{-n}$ is exactly the infinite-temperature occupation factor, not an omitted normalization. Each pair of differentials contributes $\eta^2$ in the rational limit, canceled by one $\eta^{-1}$ from each determinant.

Equation (8) records the limiting coefficient expressions, rather than asserting an unregulated whole-series equality. The shorthand $\operatorname{Reg}\partial_\kappa^2\mathscr Q_\kappa^{\rm formal}|_{\kappa=1}$ will mean the source derivative of the inherited finite precursor followed by its prescribed endpoint limits. It does not assert that those limits equal a termwise differentiated and summed version of (8). In particular, $\Gamma_{0,1}$ denotes the two source neighborhoods near $0$ and $1$, not a license to pick coincident translated circles independently for every variable. Factors at $z_j-z_k=1$ require keeping the inherited inhomogeneity prescription before coalescing source parameters. The narrow-strip argument proving (3)–(4) concerns the auxiliary linear equation; it does not independently settle every multidimensional contour deformation in (8).

One can formulate the precursor directly with the rational $R$ matrix $(uI+P)/(u+1)$ and a finite Trotter number, avoiding an exchange of the isotropic limit with the infinite series. The rational factors (5)–(8) are the resulting coefficientwise expressions. Exactness of the physical source is inherited from the precursor; it is not inferred by exchanging a limit with the infinite sum. No new theorem of absolute convergence, termwise differentiation of the unregulated series, or uniform isotropic/Trotter convergence is claimed here. A calculation using (8) as a standalone infinite series must first justify the required exchange or give a resummation retaining the precursor.

## Physical source and contact

Let

\[
q_2(m,t)=\operatorname{Reg}\left.\partial_\kappa^2\mathscr Q_\kappa^{\rm formal}(m,t)\right|_{\kappa=1},
\qquad
r(m,t)=q_2(m,t)-\frac{m(m-1)}4.
\]

Sakai's source identity, at zero mean magnetization, gives for positive integer $m$

\[
F(m,t):=4C(m,t)
=2\bigl[q_2(m+1,t)-2q_2(m,t)+q_2(m-1,t)\bigr]-1
=2\Delta_m r(m,t).
\tag{9}
\]

Thus $q_2$ is defined by the finite-precursor source derivative, not by differentiating an unproved convergent infinite series. The subtraction is fixed by the static product state, whose physical generating function is $[(1+\kappa)/2]^m$. It removes the constant background before performing a spatial sum.

The source formula is often written for separated sites. The contact at $m=0$ need not be guessed or silently dropped. For $\ell>0$ and any Schwartz test, define

\[
W_\ell(m)=\varphi(m/\ell)+\varphi(-m/\ell)-2\varphi(0).
\]

Reflection and the exact susceptibility sum rule yield the source-preserving identity

\[
\boxed{
4\sum_{x\in\mathbb Z}C(x,t)\varphi(x/\ell)
=\varphi(0)+2\sum_{m\geq1}\Delta_m r(m,t)W_\ell(m).
}
\tag{10}
\]

At every fixed time this converges because $\Delta_m r=F(m,t)/2$ has the physical locality tail. Equation (10) does not split the canceled constant in (9) into separate divergent sums. It includes the entire contact through conservation and uses neither positivity nor spatial moment convergence.

The original conjecture is equivalent to obtaining its specified limit from the right side of (10), with $\ell=at^{2/3}$ and the physical $q_2$ defined through the finite precursor. Equation (8) supplies explicit candidate coefficients for evaluating that source. Replacing its regulated meaning by an independently summed rational series would require an additional interchange or resummation theorem, which is not proved here. The [rational determinant source analysis](rational-determinant-source.md) shows why taking only two twist derivatives does not impose a finite integration-order cutoff.

## Bare phase geometry

The phase of a single $w$ factor has derivative

\[
\frac{d}{dw}\log b_{m,t}(w)
=\frac{it(2w-1)}{2w^2(w-1)^2}-\frac{m}{w(w-1)}.
\]

For $m>0$ its two stationary points are

\[
w_\pm=\frac{m+it\pm\sqrt{m^2-t^2}}{2m}.
\tag{11}
\]

For $m=Xt^{2/3}$, $X>0$ fixed, one lies near $1/2+iXt^{-1/3}/4$, while the other escapes to $1/2+it^{1/3}/X$. On $w=t^{1/3}u$, away from $u=0$,

\[
\log b_{m,t}(t^{1/3}u)
=t^{1/3}\left(\frac{X}{u}-\frac{i}{2u^2}\right)+O(1).
\tag{12}
\]

These are statements about the explicit bare factor only. They locate a large-rapidity sector on the same $t^{1/3}$ scale as giant quasiparticles, but do not identify the integration order $n$, prove either saddle dominates the full source, or justify a contour deformation through interacting poles. The two saddles coalesce at the ballistic front $m=t$, not in the proposed $m\asymp t^{2/3}$ window. Thus an isolated cubic saddle calculation does not already explain the stationary KPZ profile.

The concrete next problem is the collective asymptotic of the twist-differentiated rational determinant series in this escaping-rapidity window, with its source contour retained. Its compact-contour sum is now controlled by the linked convergence theorem. The separate physical identification can be approached through the finite time-jet criterion; neither that identification nor the large-time profile has been established.
