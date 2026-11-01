# A critical-frame Ward identity with an explicit area source

Date: 2026-11-01. Status: analytic static gauge generator and finite-difference response identity, not independently reviewed. No numerical computation was performed.

The critical Brownian gauge has an explicit infinitesimal source: the spatial Lévy area of the spin noise. Combining its static Taylor bound with the proved chiral Euler translation gives a Ward identity for the physical-packet matrix element of the actual temporal Wilson line. Its first critical response is the sum of a physical covariance derivative and two area–spin correlations. The area source has a bounded, explicitly computable norm.

The statement is a finite-difference identity with a quantitative error. It does not exchange a microscopic temporal-frame derivative with the scaling limit. In particular the Wilson line remains part of the observable, and neither its independence from the spin field nor vanishing of the area–spin correlations is assumed.

## Additive critical gauge and normalization

For a real Schwartz profile define the full vector packet

\[
Z_N(f)=\sqrt{\frac3N}\sum_jf(j/N)n_j.
\]

Use the rotation-normalized vector inner product

\[
\langle F,G\rangle=\frac13\mathbb E[F\cdot G].
\tag{1}
\]

Thus $\|Z_N(f)\|_2^2=N^{-1}\sum_j f(j/N)^2$, and the ordinary spin covariance equals that of one susceptibility-normalized Cartesian component. All vector rotations remain unitary for (1).

Choose an additive critical angle,

\[
\theta_N(\gamma)=\frac{2\sqrt3\,\gamma}{\sqrt N},
\qquad
T_{N,\gamma}F=F\circ D_{\theta_N(\gamma)},
\qquad
K_N=\left.\frac{d}{d\gamma}T_{N,\gamma}\right|_{\gamma=0}.
\tag{2}
\]

This is an exact unitary one-parameter group. Its associated spectral label is

\[
\lambda_N(\gamma)=\cot(\sqrt3\gamma/\sqrt N),
\]

with $\lambda_N(0)=\infty$. At every fixed nonzero $\gamma$, it has the critical asymptotic $\lambda_N(\gamma)\sim\sqrt N/(\sqrt3\gamma)$. Using the additive angle instead of fixing the spectral label exactly changes neither the critical spatial limit nor the time comparison.

## The finite-chain area source

Let

\[
b_j=
\begin{cases}
\displaystyle\sum_{l=0}^{j-1}n_l,&j\geq0,\\
\displaystyle-\sum_{l=j+1}^{-1}n_l,&j<0.
\end{cases}
\]

The omitted spin at $j$ on the negative half is harmless because its cross product with itself is zero. Differentiating the finite ordered spatial product gives the exact quadratic observable

\[
\boxed{
\mathcal A_N(f):=K_NZ_N(f)
=-\frac6N\sum_j f(j/N)\,b_j\times n_j.
}
\tag{3}
\]

It is an actual function of the initial iid spins, rather than a surrogate temporal noise.

The static cross-covariance from [the critical twist theorem](critical-spatial-twist.md) is exact at finite $N$:

\[
\langle Z_N(f),T_{N,\gamma}Z_N(g)\rangle
=\frac1N\sum_jf(j/N)g(j/N)\rho_N(\gamma)^{d_j},
\]

\[
\rho_N(\gamma)=\frac{1+2\cos(2\sqrt3\gamma/\sqrt N)}3,
\qquad
d_j=\begin{cases}j,&j\geq0,\\-j-1,&j<0.\end{cases}
\tag{4}
\]

The unitary spectral theorem, or direct differentiation of the finite products followed by their summable tails, therefore gives

\[
\boxed{
\|K_NZ_N(f)\|_2^2
=\frac8{N^2}\sum_jd_j f(j/N)^2,
}
\tag{5}
\]

\[
\boxed{
\|K_N^2Z_N(f)\|_2^2
=\frac1{N^3}\sum_j(192d_j^2-96d_j)f(j/N)^2.
}
\tag{6}
\]

Both norms are bounded uniformly in $N$ for each Schwartz profile. In particular,

\[
\|T_{N,\gamma}Z_N(f)-Z_N(f)\|_2
\leq |\gamma|\|\mathcal A_N(f)\|_2,
\]

\[
\boxed{
\|T_{N,\gamma}Z_N(f)-Z_N(f)-\gamma\mathcal A_N(f)\|_2
\leq\frac{\gamma^2}{2}\|K_N^2Z_N(f)\|_2.
}
\tag{7}
\]

The same second-generator norm controls the gauge change of the area source itself: $\|(T_{N,\gamma}-I)\mathcal A_N(f)\|_2\leq|\gamma|\|K_N^2Z_N(f)\|_2$.

## Brownian gauge generator

Let $W$ be the two-sided standard three-component Brownian noise of the critical twist theorem, with its two halves integrated in their adapted directions from the anchor. The joint static limit of (3) and the spin packets is

\[
\boxed{
\mathcal A(f)=-2\int_{\mathbb R}f(x)W(x)\times dW(x).
}
\tag{8}
\]

On the negative half this denotes the corresponding reverse-oriented Itô integral. Equivalently it is the second Wiener-chaos integral obtained by taking the two noises on the interval between the anchor and $x$; the same-site cross term is zero. The discrete expression (3) is its martingale Riemann sum. Its quadratic variations and vanishing maximal increments identify the usual joint Brownian-area limit, while (5) supplies convergence of the second moment.

The additive measure-preserving Brownian gauge $\mathscr D_\gamma$ induces a unitary group, with skew-adjoint generator $K$. Equation (8) says $KW(f)=\mathcal A(f)$. The exact static covariance

\[
\langle W(f),W(g)\circ\mathscr D_\gamma\rangle
=\int f(x)g(x)e^{-4\gamma^2|x|}\,dx
\tag{9}
\]

also evaluates all generator moments on this source:

\[
\boxed{
\|K^mW(f)\|_2^2
=\frac{(2m)!}{m!}\,4^m
\int |x|^m f(x)^2\,dx,
\qquad m\geq1.
}
\tag{10}
\]

Indeed the spectral measure of $-iK$ in $W(f)$ is the positive mixture, with weight $f(x)^2dx$, of centered Gaussian laws of variance $8|x|$. This determines its moments and domains directly. In particular

\[
\|\mathcal A(f)\|_2^2=8\int|x|f(x)^2dx,
\qquad
\|K^2W(f)\|_2^2=192\int x^2f(x)^2dx.
\]

If $P_1$ denotes Gaussian first-chaos projection, the exact gauge projection in the critical twist theorem further gives

\[
\boxed{
P_1KW(f)=0,
\qquad
P_1K^2W(f)=-8W(|\cdot|f).
}
\tag{11}
\]

Thus the first response is entirely nonlinear in the physical noise. Its correlation with a later physical spin need not vanish, because the selected time evolution need not preserve Gaussian chaos.

## A frame correlation made from ordinary physical packets

Write $t_N=tN^{3/2}$ and define

\[
U_N(t)=G_A(t_N),
\qquad
V_N(\gamma,t)=\mathscr U_{A,\lambda_N(\gamma)}(t_N).
\]

The second operator includes the actual ordered temporal Wilson line. In particular the correlation

\[
\boxed{
C_N^{\mathrm{fr}}(\gamma,t;f,g)
=\langle Z_N(f),V_N(\gamma,t)Z_N(g)\rangle
}
\tag{12}
\]

means

\[
\frac13\mathbb E\left[
Z_N(f;n(0))\cdot
\operatorname{Ad}(V_{A,\lambda_N(\gamma)}(t_N)^\dagger)
Z_N(g;n(t_N))\right].
\]

Its two sources are ordinary physical packets. The temporal frame has not been averaged independently or replaced by its mean.

For comparison put

\[
C_N(t;f,g)=\langle Z_N(f),U_N(t)Z_N(g)\rangle,
\qquad v(\gamma,t)=4\sqrt3\,\gamma t.
\tag{13}
\]

The actual [critical-time comparison](critical-spatial-twist.md), with the [continuous chiral Euler theorem](chiral-euler-iteration.md), gives

\[
\boxed{
\|V_N(\gamma,t)T_{N,\gamma}Z_N(g)
-T_{N,\gamma}U_N(t)Z_N(g(\cdot+v(\gamma,t)))\|_2
\leq C_{g,T,\gamma_0}e_N,
\quad e_N=[\log(e+N)]^{-1/8},
}
\tag{14}
\]

uniformly for $|t|\leq T$ and $|\gamma|\leq\gamma_0$. The extension through $\gamma=0$ uses the exact identity there. Uniformity follows from the bounded interval of chiral Euler times, the compact family of translated profiles, and the clock errors $O(\gamma^2\sqrt N)$ and $O(\gamma^3)$; no inverse power of $\gamma$ enters those estimates.

A direct consequence of (7) and unitarity is the useful ordinary-source comparison

\[
\boxed{
|C_N^{\mathrm{fr}}(\gamma,t;f,g)
-C_N(t;f,g(\cdot+v(\gamma,t)))|
\leq C_{f,g}|\gamma|+C_{f,g,T,\gamma_0}e_N.
}
\tag{15}
\]

There is also an exact static form of the comparison. Put

\[
d_{N,\gamma}(f)=\|(T_{N,\gamma}-I)Z_N(f)\|_2,
\qquad
d_{N,\gamma}(f)^2
=\frac2N\sum_j f(j/N)^2[1-\rho_N(\gamma)^{d_j}].
\]

Then the right side of (15) can be replaced by

\[
\boxed{
d_{N,\gamma}(f)\|Z_N(g)\|_2
+\|Z_N(f)\|_2d_{N,\gamma}(g)+C e_N.
}
\tag{15a}
\]

For fixed $\gamma$, its static factors converge according to

\[
d_{N,\gamma}(f)^2\longrightarrow
2\int f(x)^2(1-e^{-4\gamma^2|x|})\,dx.
\]

The simpler $O(|\gamma|)$ constant in (15) uses only $\|\mathcal A_N(f)\|_2\|Z_N(g)\|_2+\|Z_N(f)\|_2\|\mathcal A_N(g)\|_2$, whose limiting values are explicit in (5).

In particular, for any spectral-label sequence satisfying $|\lambda_N|/\sqrt N\to\infty$, take $\gamma_N=(\sqrt N/\sqrt3)\arctan(1/\lambda_N)\to0$. Equations (14)–(15) and smooth profile translation prove

\[
\boxed{
\sup_{|t|\leq T}
\left|\langle Z_N(f),\mathscr U_{A,\lambda_N}(tN^{3/2})Z_N(g)\rangle
-C_N(t;f,g)\right|\longrightarrow0.
}
\tag{15b}
\]

The quantitative error is at most $C_{f,g,T}(|\gamma_N|+e_N)$. Thus the logarithmic excess previously needed in a sufficient label condition is removed for this packet covariance comparison. This controls the specified Wilson-line matrix elements; it does not assert convergence of the frame itself to the identity.

## The Ward coefficient

Define two ordinary, bounded-norm dynamical matrix elements

\[
A_N(t;f,g)=\langle\mathcal A_N(f),U_N(t)Z_N(g)\rangle,
\qquad
B_N(t;f,g)=\langle Z_N(f),U_N(t)\mathcal A_N(g)\rangle.
\tag{16}
\]

Then the actual finite-$N$ correlation (12) has the uniform expansion

\[
\boxed{
\begin{aligned}
C_N^{\mathrm{fr}}(\gamma,t;f,g)
={}&C_N(t;f,g)\\
&+\gamma\left[
4\sqrt3\,t\,C_N(t;f,g')
-A_N(t;f,g)-B_N(t;f,g)
\right]\\
&+O_{f,g,T,\gamma_0}(\gamma^2)+O_{f,g,T,\gamma_0}(e_N).
\end{aligned}
}
\tag{17}
\]

The estimate is an expansion with two explicitly ordered errors; it does not assert convergence of the derivative at $\gamma=0$ for each $N$.

Here is a proof avoiding a temporal-frame derivative. Pair (14) with $T_{N,\gamma}Z_N(f)$. By (7), expanding its two static sources changes the resulting correlation by

\[
\gamma\langle\mathcal A_N(f),V_N(\gamma,t)Z_N(g)\rangle
+\gamma\langle Z_N(f),V_N(\gamma,t)\mathcal A_N(g)\rangle
+O(\gamma^2).
\]

The first mixed term differs from $A_N$ by $O(|\gamma|)+O(e_N)$. Indeed apply (14) to the physical packet $g$, move $T_{N,\gamma}$ onto the area test, and use its gauge modulus after (7). The profile translation also costs $O(|\gamma|)$.

For the second mixed term, move the adjoint propagator $V_N(\gamma,-t)$ onto the physical packet $f$ and apply (14) at time $-t$. Move its static twist onto the area test and use the same modulus. This proves the corresponding comparison with $B_N$, without an Euler assertion for the area source itself. Finally Taylor-expand the smooth profile translation in (13). The uniform source norms in (5)–(7) control every remainder and prove (17).

## An actual finite-difference response

For $0<|\gamma|\leq\gamma_0$ define

\[
\mathcal R_N(\gamma,t;f,g)
=\frac{C_N^{\mathrm{fr}}(\gamma,t;f,g)
-C_N^{\mathrm{fr}}(-\gamma,t;f,g)}{2\gamma}.
\]

Equation (17) gives the directly evaluable Ward estimate

\[
\boxed{
\begin{aligned}
\mathcal R_N(\gamma,t;f,g)
={}&4\sqrt3\,t\,C_N(t;f,g')
-A_N(t;f,g)-B_N(t;f,g)\\
&+O_{f,g,T,\gamma_0}\left(|\gamma|+\frac{e_N}{|\gamma|}\right).
\end{aligned}
}
\tag{18}
\]

For instance the admissible choice $\gamma_N=e_N^{1/2}$ makes the error $O([\log(e+N)]^{-1/16})$. This is a statement about two actual Wilson-line correlations at labels asymptotic to $\pm\sqrt N/(\sqrt3\gamma_N)$, the physical spin covariance, and the explicit quadratic source (3). It is not an uncontrolled differentiation of a limiting formula.

Along any subsequence on which the displayed ordinary matrix elements converge, every pointwise limiting family of frame correlations inherits the first-order response specified by their right side. The finite-difference assertion (18) itself needs no such family or identification of a joint limiting time process.

## Symmetry and the remaining response

For real profiles, simultaneous spin inversion fixes $\mathcal A_N(f)$, negates $Z_N(g)$, and reverses the selected $A$ time. Hence $A_N(t;f,g)$ is odd in $t$. Stationarity gives

\[
B_N(t;f,g)=A_N(-t;g,f)=-A_N(t;g,f).
\tag{19}
\]

The two area terms in (17) therefore enter only as the antisymmetric combination $A_N(t;f,g)-A_N(t;g,f)$. They cancel for $f=g$. Ordinary spin covariance is even in time under the same inversion, and stationarity makes it symmetric in its two real profiles. Its pairing with the skew-adjoint central lattice difference consequently vanishes. Replacing $f'$ by that difference has packet norm $O_f(N^{-2})$, so $C_N(t;f,f')=O_f(N^{-2})$ uniformly in time. Thus the limiting first coefficient in (17) vanishes for equal profiles; the nontrivial first Ward response compares different profiles.

If a proposed limiting two-time spin field were jointly Gaussian, both area–spin terms would vanish as odd Gaussian moments. The Ward identity would then require its temporal-frame response to equal $4\sqrt3\,t\,C(t;f,g')$. This is a conditional restriction on such a model, not a claim that the physical limiting field is jointly Gaussian.

The identity identifies the precise finite-norm nonlinear source and frame response needed to constrain the physical two-point function. It does not evaluate the area–spin correlations, remove the Wilson line, or determine the stationary KPZ profile.
