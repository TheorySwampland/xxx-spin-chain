# Rapidity differentiation at the giant-string scale

Date: 2026-10-29. Status: exact microscopic norm calculation and weak parameter-limit result, not independently reviewed. No numerical computation was performed.

Uniform tracial $L^2$ differentiation fails even when the scaled auxiliary spin $\xi$ stays strictly positive. The stationary carrier's rapidity derivative has a logarithmically divergent norm, and the divergence survives every nonzero smooth spatial test of the transformed spin field. This is a precise obstruction to matching the microscopic charge derivation to a strong $L^2$ generator in the giant static limit.

Two weaker statements remain valid. Differentiation commutes with the finite-tail diffusion limit, before sending the auxiliary endpoint to the remote past. For the stationary transformation, differentiation commutes with the limit after testing against a smooth function of rapidity. Neither statement supplies the missing physical-time limit at the fundamental auxiliary spin.

The later [stationary quantum tangent construction](stationary-quantum-tangent.md) strengthens the fixed-positive-label conclusion: an exact two-carrier matrix representation proves stationary tracial $L^p$ derivative matching for $1<p<2$, and then convergence of the corresponding charge flow. It bypasses remote-tail differentiation and preserves the $L^2$ divergence calculated here. The singular fundamental-spin comparison remains open.

## Parameter and field convention

Choose allowed auxiliary sizes $a=a_\delta$ independent of $y$, with

\[
\xi_\delta=\delta a_\delta\longrightarrow\xi>0,
\qquad \lambda=\frac y\delta,
\qquad D_\delta=\xi_\delta^2+y^2.
\]

Write $B_{\lambda,x}$ for the spin-$s=a-1/2$ boundary generator, and

\[
N_\delta^\alpha(y,u)
=\frac1a B_{y/\delta,-\lfloor u/\delta^2\rfloor}^\alpha.
\tag{1}
\]

The exact [rapidity-flow identity](boundary-transform-dynamics.md) is

\[
\boxed{
\partial_y\theta_{s,y/\delta}(A)
=-\frac i{\delta a}
[Q_{a,y/\delta},\theta_{s,y/\delta}(A)].
}
\tag{2}
\]

Thus the formal scaled charge is $Q_a/\xi_\delta$. The question is whether the derivative on the left has the same limiting topology as the finite-rapidity maps themselves. The calculations below show why the answer is negative in stationary $L^2$.

Use Pauli normalization for the physical fluctuation packet,

\[
A_\delta^\alpha[\varphi]
=\delta\sum_{x\in\mathbb Z}\varphi(\delta^2x)\sigma_x^\alpha,
\qquad
F_\delta^\alpha(y;\varphi)
=\theta_{s,y/\delta}(A_\delta^\alpha[\varphi]),
\tag{3}
\]

where $\varphi$ is real Schwartz. The physical spin packet is $A_\delta/2$. For each fixed $\delta$, the sum in (3) is absolutely convergent in operator norm; its tracial moments are uniformly bounded as $\delta\downarrow0$.

## Exact one-boundary derivative norm

The exact density identity and the [mixed-spin kernel](mixed-spin-kernel.md) give

\[
\tau(B_{\lambda,x}^\alpha B_{\mu,x}^\beta)
=\frac{\delta_{\alpha\beta}}3\kappa_{aa}(\lambda-\mu),
\]

\[
\kappa_{aa}(t)
=\frac1{4a^2}\sum_{r=1}^{2a-1}
\frac{r^3(4a^2-r^2)}{r^2+t^2}.
\tag{4}
\]

For every fixed $a$, this Hilbert-space kernel is smooth, so $B_\lambda$ has an $L^2$ derivative; the same conclusion follows from the differentiated density series. Let

\[
\boxed{
L_a:=-\kappa_{aa}''(0)
=2H_{2a-1}-1+\frac1{2a}.
}
\tag{5}
\]

Indeed, differentiating (4) gives $2\sum_{r\leq2a-1}r^{-1}-(2a-1)(2a)/(4a^2)$. Consequently

\[
\boxed{
\|\partial_\lambda B_{\lambda,x}^\alpha\|_2^2
=\frac{L_a}{3},
\qquad
\|\partial_yN_\delta^\alpha(y,u)\|_2^2
=\frac{L_a}{3\xi_\delta^2}.
}
\tag{6}
\]

Since $H_{2a-1}=\log(2a)+\gamma_E+o(1)$,

\[
\boxed{
\frac{\|\partial_yN_\delta^\alpha\|_2^2}{\log(1/\delta)}
\longrightarrow\frac2{3\xi^2}.
}
\tag{7}
\]

The divergence is independent of the base rapidity $y$. It comes from the harmonic sum of the auxiliary spectral scales $1\leq r\lesssim a$ in (4). It is an equilibrium parameter-response divergence, not a logarithmic correction to the physical spin-transport profile.

Higher derivatives are even less uniform. For $m\geq1$,

\[
\|\partial_\lambda^mB^\alpha\|_2^2
=\frac{(2m)!}{12a^2}
\sum_{r=1}^{2a-1}(4a^2-r^2)r^{1-2m}.
\tag{8}
\]

For $m\geq2$ the right side tends to a nonzero finite constant, so the scaled derivative $\partial_y^m(B/a)$ has squared norm of order $\delta^{2-2m}/\xi^2$. The microscopic analytic poles nearest the real rapidity axis occur at distance one in $\lambda$, hence at distance $\delta$ in $y$; no fixed analytic neighborhood survives the scaling.

## Exact spatial covariance of the derivative

For $x\leq z$, the [mixed spatial covariance](joint-boundary-spin-law.md#mixed-spatial-covariance) reads

\[
\tau(B_{\lambda,x}^\alpha B_{\mu,z}^\beta)
=\frac{\delta_{\alpha\beta}}3\kappa_{aa}(\lambda-\mu)
r_\lambda^{z-x},
\qquad r_\lambda=1-\frac1{a^2+\lambda^2}.
\]

Differentiate once in each rapidity, then set $\mu=\lambda$. Terms containing the derivative of $r_\lambda$ vanish because $\kappa_{aa}'(0)=0$. Thus

\[
\boxed{
\tau(\partial_\lambda B_{\lambda,x}^\alpha
\partial_\lambda B_{\lambda,z}^\beta)
=\frac{\delta_{\alpha\beta}}3L_a r_\lambda^{|x-z|}.
}
\tag{9}
\]

This identity makes the fate of spatial smoothing explicit.

## Divergence for a smooth physical packet

The exact exchange law gives

\[
\theta(\sigma_x^\alpha)-\sigma_x^\alpha
=2(B_{x+1}^\alpha-B_x^\alpha).
\]

With $\varphi_x=\varphi(\delta^2x)$ and $d_x=\varphi_x-\varphi_{x-1}$, differentiation of (3) yields

\[
\partial_yF_\delta^\alpha(y;\varphi)
=-2\sum_xd_x\partial_\lambda B_{\lambda,x}^\alpha.
\]

By (9), its full norm is exactly

\[
\boxed{
\|\partial_yF_\delta^\alpha(y;\varphi)\|_2^2
=\frac{4L_a}{3}
\sum_{x,z}d_xd_z r_\lambda^{|x-z|}.
}
\tag{10}
\]

For fixed $(\xi,y)$, $r_\lambda=1-\delta^2/D_\delta$. The sum in (10) is a Riemann approximation to

\[
\mathcal Q_D(\varphi)
=\int_{\mathbb R^2}\varphi'(u)\varphi'(v)
e^{-|u-v|/D}\,du\,dv,
\qquad D=\xi^2+y^2.
\tag{11}
\]

Schwartz decay gives the required integrable domination. In Fourier variables,

\[
\mathcal Q_D(\varphi)
=\frac1{2\pi}\int_{\mathbb R}
\frac{2Dk^2}{1+D^2k^2}|\widehat\varphi(k)|^2\,dk.
\]

It is strictly positive for every nonzero Schwartz $\varphi$. Therefore

\[
\boxed{
\frac{\|\partial_yF_\delta^\alpha(y;\varphi)\|_2^2}
{\log(1/\delta)}
\longrightarrow\frac83\mathcal Q_D(\varphi)>0.
}
\tag{12}
\]

For packets of the physical spin $S=\sigma/2$, divide (10) and (12) by four. Ordinary spatial smearing does not restore a strong $L^2$ rapidity derivative.

The same conclusion is especially transparent for the output increment of [the noise transformation](orientation-noise-transform.md),

\[
Y_\delta^\alpha(u)
=W_\delta^\alpha(u)
-2\delta[B_{-n}^\alpha-B_0^\alpha],
\qquad n=\lfloor u/\delta^2\rfloor.
\]

Equation (9) gives

\[
\boxed{
\|\partial_yY_\delta^\alpha(u)\|_2^2
=\frac{8L_a}{3}(1-r_\lambda^n),
\qquad
\frac{\|\partial_yY_\delta^\alpha(u)\|_2^2}{\log(1/\delta)}
\longrightarrow\frac{16}{3}(1-e^{-u/D}).
}
\tag{13}
\]

Thus the failure is already visible in a finite Brownian-output increment.

## Match to the limiting rapidity cusp

The stationary classical carriers at labels $(\xi,y)$ and $(\xi,y+h)$ have the exact overlap

\[
m_\xi(h):=\mathbb E[N_{\xi,y}\cdot N_{\xi,y+h}]
=1+\frac{h^2}{2\xi^2}
-\frac{h^2(4\xi^2+h^2)}{8\xi^4}
\log\frac{4\xi^2+h^2}{h^2}.
\tag{14}
\]

This is the equal-size case of the two-label angle law in the joint-boundary note. As $h\to0$,

\[
1-m_\xi(h)
=\frac{h^2}{\xi^2}\log\frac{2\xi}{|h|}
-\frac{h^2}{2\xi^2}
+O\!\left(\frac{h^4}{\xi^4}\log\frac{\xi}{|h|}\right).
\tag{15}
\]

Consequently the componentwise difference quotient has variance

\[
\frac{\mathbb E[(N_{y+h}^\alpha-N_y^\alpha)^2]}{h^2}
=\frac2{3\xi^2}\log\frac{2\xi}{|h|}+O(\xi^{-2}).
\tag{16}
\]

This is the continuum counterpart of (7): the microscopic cutoff rounds the cusp at rapidity differences of order $\delta$.

For the output increment, the exact mixed spatial covariance gives

\[
\begin{aligned}
\mathbb E[(Y_{y+h}^\alpha(u)-Y_y^\alpha(u))^2]
={}&\frac{8\xi^2}{3}[1-m_\xi(h)]\\
&\times\left[2-e^{-u/(\xi^2+(y+h)^2)}-e^{-u/(\xi^2+y^2)}\right].
\end{aligned}
\tag{17}
\]

Its variance divided by $h^2$ has leading term
$(16/3)(1-e^{-u/D})\log(2\xi/|h|)$, agreeing with (13). The limiting noise-preserving map is therefore itself not strongly $L^2$ differentiable on these linear output observables. The microscopic divergence is not merely a failure of one estimate.

An infinite second moment does not exclude a pathwise or $L^p$, $p<2$, tangent. The [stationary noise-transform tangent](noise-transform-tangent.md) proves the classical $L^p$ derivative for every $p<2$ and identifies its heavy-tailed law. The later [stationary quantum tangent](stationary-quantum-tangent.md) proves microscopic matching for $1<p<2$ using an exact matrix law and uniform Schatten bounds; it is not inferred from the covariance cusp or the classical result alone.

## Finite-tail differentiated limit

Before removing the auxiliary endpoint, the derivative has a regular diffusion limit. Start a finite train from an auxiliary spin independent of $y$, and retain a finite scaled spatial horizon $T$. Introduce

\[
\eta=\frac\delta{\xi_\delta}=\frac1a,
\qquad \rho=\frac y{\xi_\delta},
\qquad K_\delta=\xi_\delta\partial_yN_\delta=\partial_\rho N_\delta.
\]

The exact recursion in [the finite-tail tangent note](finite-tail-rapidity-tangent.md) is

\[
n'=qn+\eta\sum_\alpha\sigma^\alpha F_\rho^\alpha(n),
\qquad q=1-\frac{\eta^2}{1+\rho^2},
\]

\[
K'=qK+q_\rho n
+\eta\sum_\alpha\sigma^\alpha
\left[D_nF_\rho^\alpha(n)[K]+\partial_\rho F_\rho^\alpha(n)\right],
\qquad K(0)=0.
\tag{18}
\]

Its coefficients and their required polynomial derivatives are uniformly bounded in $\rho$. Fresh-site Pauli orthogonality and moment expansion give, for each fixed finite $p$,

\[
\boxed{
\sup_{u\leq T}\|\partial_yN_\delta(u)\|_p^p
\leq\frac{C_p}{\xi_\delta^p}
\left[e^{C_pT/\xi_\delta^2}-1\right].
}
\tag{19}
\]

The augmented component commutators vanish as $\delta\to0$ at fixed positive $\xi$ and finite $T$. The same polynomial martingale argument as for the undifferentiated carrier then proves convergence of every fixed mixed moment of the carrier, its tangent, and the physical noise. The limiting tangent is the usual linearized sphere SDE, with parameter-independent initial condition.

The order matters: first differentiate and take the finite-tail limit with $T$ fixed. Sending the initial endpoint to the remote past afterwards does not preserve the $L^2$ estimate, as (6)–(13) prove exactly. The growth of the convenient bound (19) is not asserted sharp.

## A stationary weak-rapidity derivative that does commute

There is a direct stationary matching statement after smooth testing in the rapidity parameter. Let $\eta\in C_c^\infty(\mathbb R)$; here $\eta$ is a test function, unrelated to the small parameter in (18). Define the Bochner integral

\[
\mathcal Z_\delta^\alpha[\eta,\varphi]
=\int\eta(y)\partial_yF_\delta^\alpha(y;\varphi)\,dy.
\]

Exact integration by parts gives

\[
\boxed{
\mathcal Z_\delta^\alpha[\eta,\varphi]
=-\int\eta'(y)F_\delta^\alpha(y;\varphi)\,dy.
}
\tag{20}
\]

Since $\theta$ preserves the trace, for every finite $p$,

\[
\|\mathcal Z_\delta^\alpha[\eta,\varphi]\|_p
\leq\|\eta'\|_1\|A_\delta^\alpha[\varphi]\|_p
\leq C_{p,\varphi}\|\eta'\|_1,
\tag{21}
\]

uniformly for small $\delta$. This bound does not differentiate the stationary carrier.

The passage to the continuum integral is controlled, rather than a formal interchange. From (4),

\[
0\leq\kappa_{aa}(0)-\kappa_{aa}(t)
\leq t^2\sum_{r=1}^{2a-1}\frac r{r^2+t^2}
\leq C t^2\log\left(e+\frac a{|t|}\right).
\tag{22}
\]

Combine this with the exchange law and
$\sum_x|\varphi(\delta^2x)-\varphi(\delta^2(x-1))|\leq\|\varphi'\|_1$.
For $\xi_\delta$ in a fixed compact subset of $(0,\infty)$,

\[
\boxed{
\|F_\delta^\alpha(y+h;\varphi)-F_\delta^\alpha(y;\varphi)\|_2
\leq C_\varphi |h|
\sqrt{\log\left(e+\frac{\xi_\delta}{|h|}\right)}.
}
\tag{23}
\]

This bound is uniform in $\delta$ and in the base rapidity. The exact output-spin product law supplies uniform higher moments. Interpolation therefore controls Riemann-sum errors in every fixed finite $L^p$ norm. Finite-label joint convergence of the noise transformations, followed by this uniform approximation, proves convergence of all fixed mixed moments of (20) to

\[
\boxed{
\mathcal Z^\alpha[\eta,\varphi]
=-\int\eta'(y)F^\alpha(y;\varphi)\,dy
=\langle\partial_yF^\alpha,\eta\otimes\varphi\rangle.
}
\tag{24}
\]

Here $F(y;\varphi)$ is the spatial packet of the limiting Brownian output field. The same argument works for the bounded carrier after testing in $y$. Thus the microscopic charge-flow identity (2) has a rigorous derivative limit as a distribution in rapidity, even though its pointwise action on the output packet leaves the strong $L^2$ domain.

## Small auxiliary label and physical-time matching

The relevant estimates become singular in distinct ways as $\xi\downarrow0$.

* The one-boundary tangent variance coefficient in (7) is $2/(3\xi^2)$.
* Finite-tail moment bounds carry $\xi^{-p}e^{C_pT/\xi^2}$.
* Removal of a stationary tail uses a decay rate proportional to $\xi^2/(\xi^2+y^2)^2$. At fixed nonzero $y$ this rate tends to zero; the required spatial buffer grows as $y^4/\xi^2$. Near $y=0$ the decay is faster, but the parameter-tangent coefficients are larger.
* The quantum commutator scale of the carrier is $1/a=\delta/\xi_\delta$. A classical sphere limit requires $\delta/\xi_\delta\to0$. It cannot include $\xi_\delta=\delta$, where the auxiliary spin remains $1/2$ and the carrier algebra stays quantum.

The last point is a structural boundary layer, not merely a large prefactor in an otherwise uniform classical theorem. The physical Hamiltonian tangent is at $a=1$, $\lambda=0$:

\[
X_{1/2}(0)=2H,
\qquad
\left.\partial_y
\bigl(\theta_{1/2,y/\delta}\,\tau_{-1}\bigr)\right|_{y=0}
=-\frac2\delta\,\delta_H,
\qquad \delta_H=i[H,\cdot].
\tag{25}
\]

The proposed physical time scale $t\sim\delta^{-3}$ would magnify this parameter tangent by an additional factor of order $\delta^{-2}$. Neither the finite-positive-$\xi$ spatial theorem nor the weak rapidity identity (24) controls that operation. A matching result must retain the finite-spin boundary sector, justify the physical-time evolution in the required topology, and control its interaction with the giant family. Strong $L^2$ differentiation is already unavailable inside the fixed-$\xi$ stationary family, so it cannot be used as a shortcut through this boundary layer.

The obstruction does not contradict the stationary KPZ conjecture. It identifies which parameter-limit interchange fails, preserves a valid weak derivative statement, and separates the exact spatial noise transformation from the unresolved Hamiltonian-time scaling limit.
