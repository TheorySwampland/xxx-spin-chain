# A Brownian local spectral field and its marked clock limit

Date: 2026-11-01. Status: exact twist factorization and analytic local spectral limits for the iid-spin Potapov ensemble, not independently reviewed. No numerical computation was performed.

The actual finite spectral ensemble has a concrete local limit which retains its matrix norming information. On an angular window of width $L^{-1/2}$, the unitary monodromy converges to an independent Haar matrix multiplied by a Brownian SU(2) stochastic exponential driven by one common three-dimensional Brownian motion. On the finer $L^{-1}$ pole scale, this field freezes and gives two interlaced clock branches. Their projectors alternate, and their properly scaled coherent spin-source marks agree rather than becoming independent.

This is a local law of the established Potapov ensemble, not an identification with CUE, independent Dirichlet residues, or a scalar CMV model. The spectral points are conserved monodromy parameters, not temporal frequencies. Their physical time action remains a common cut Wilson line in the local limit.

## Exact interaction picture in the spectral angle

For iid uniform spins $n_j\in S^2$, define

\[
C_\theta(n)=\cos(\theta/2)I-i\sin(\theta/2)n\cdot\sigma,
\qquad
U_{L}(\theta)=C_\theta(n_{L-1})\cdots C_\theta(n_0).
\tag{1}
\]

Fix a deterministic base angle $\theta_0\in(0,2\pi)$ and put

\[
X_j\cdot\sigma
=U_j(\theta_0)^\dagger(n_j\cdot\sigma)U_j(\theta_0).
\tag{2}
\]

The variables $X_j$ are exactly iid uniform spins: conditional on the preceding variables, the fresh spin is rotated by a fixed rotation. The map is the anchored spatial twist, with its measure-preserving inverse.

For every real or complex $\delta$, direct multiplication gives

\[
\boxed{
U_L(\theta_0+\delta)=U_L(\theta_0)\,
U_L^X(\delta),\qquad
U_L^X(\delta)=C_\delta(X_{L-1})\cdots C_\delta(X_0).
}
\tag{3}
\]

Indeed, $U_j(\theta_0)^\dagger U_j(\theta_0+\delta)$ is updated on the left by $C_\delta(X_j)$. In particular,

\[
U_L(\theta_0)=U_L^X(-\theta_0)^\dagger.
\tag{4}
\]

Thus both the fast base matrix and the nearby slow spectral product are functions of the same iid sequence. Their asymptotic independence below is proved, not imposed.

## Coalescing-parameter limit

Let $W(s)$ be standard three-dimensional Brownian motion, $0\leq s\leq1$. For each $u\in\mathbb C$, define the matrix stochastic exponential

\[
\boxed{
dV_u(s)=-\frac{iu}{2\sqrt3}\,\sigma\cdot dW(s)\,V_u(s)
-\frac{u^2}{8}V_u(s)\,ds,
\qquad V_u(0)=I.
}
\tag{5}
\]

For real $u$ it is SU(2)-valued. The same Brownian motion drives every parameter, and the resulting field is analytic in $u$. Let $H$ be Haar on SU(2), independent of that Brownian motion. Then

\[
\boxed{
\bigl(U_L(\theta_0+u/\sqrt L)\bigr)_u
\Longrightarrow \bigl(HV_u(1)\bigr)_u
}
\tag{6}
\]

in the compact-open topology of analytic matrix functions. The result also holds for a deterministic sequence of base angles tending to an interior angle. Every fixed initial spin block is asymptotically independent of $(H,V)$.

Here are the ingredients of the limit. The bounded iid spins satisfy

\[
\sqrt{3/L}\sum_{j<Ls}X_j\Longrightarrow W(s).
\]

The local expansion

\[
C_{u/\sqrt L}(X_j)
=I-\frac{iu}{2\sqrt L}X_j\cdot\sigma
-\frac{u^2}{8L}I+O_K(L^{-3/2})
\]

identifies the common-noise martingale problem for any finite set of parameters with (5). Its matrix coefficients are linear, so the limiting finite-parameter stochastic system is unique and has finite moments on compact time intervals.

There is also a particularly simple analytic tightness bound:

\[
\boxed{
\mathbb E\|U_L^X(u/\sqrt L)\|_{\rm HS}^2
=2\cosh(\operatorname{Im}u/\sqrt L)^L
\leq2e^{(\operatorname{Im}u)^2/2}.
}
\tag{7}
\]

Indeed the conditional mean of $C_\delta(X)^\dagger C_\delta(X)$ is $\cosh(\operatorname{Im}\delta)I$. The mean-value bound for analytic functions, followed by Cauchy estimates on a slightly larger compact set, makes (7) a compact-open tightness estimate. It also gives convergence of all fixed parameter derivatives in (6).

To separate the base matrix, discard the last $m=m_L$ variables in the slow product, where $m\to\infty$ and $m/L\to0$. Their slow product differs from the identity by $O_{L^2,K}(\sqrt{m/L})$, also locally uniformly in complex $u$ by (7) and Cauchy estimates. In the fast product (4), those same variables form an independent conjugacy-class random walk. Its nontrivial SU(2) Fourier coefficients are

\[
c_d(-\theta_0)^m,
\qquad c_d(\theta)=\frac{\sin(d\theta/2)}{d\sin(\theta/2)}.
\tag{8}
\]

On a compact interior angle set, $\sup_{d\geq2}|c_d|<1$ and $|c_d|\leq C/d$. The absolutely convergent Fourier sum after a fixed number of steps gives convergence to Haar in total variation, uniformly in the prefix. Thus the base becomes independent of the slow prefix and proves (6). Removing any fixed number of initial variables from the slow product likewise changes it by $o(1)$; the same suffix argument proves independence from each fixed initial spin block. No independence of spectral residues at finite $L$ is claimed.

## An exact two-parameter marginal

Although the field $u\mapsto V_u(1)$ is not Brownian motion in $u$, its two-point relative law is explicit. The same interaction-picture identity (3), applied at any two real angles, gives

\[
U_L(\theta_1)^\dagger U_L(\theta_2)
\overset{\rm law}=U_L(\theta_2-\theta_1).
\tag{9}
\]

Consequently $V_u(1)^\dagger V_v(1)$ has the SU(2) heat-kernel law whose spin-$j$ character coefficient is

\[
\boxed{\exp[-j(j+1)(u-v)^2/6],\qquad j=0,\tfrac12,1,\ldots.}
\tag{10}
\]

For example the adjoint coefficient is $e^{-(u-v)^2/3}$. This follows directly by raising $c_{2j+1}((v-u)/\sqrt L)$ to the $L$th power. Moreover $HV_u(1)$ is Haar and independent of the complete Brownian path after conditioning on that path; hence it is independent of $V_u^\dagger V_v$. Formula (10) is an actual two-parameter law available for norming-axis observables. It does not imply independent increments at three or more parameters.

## Microscopic pole process

For the Potapov polynomial, the angle and real spectral coordinates are

\[
z=e^{i\theta},\qquad \lambda=\cot(\theta/2),
\qquad F_L(e^{i\theta})=e^{iL\theta/2}U_L(\theta).
\tag{11}
\]

A pole of its positive Weyl matrix is a zero of $\det(I+F_L)$, with its eigenline providing the matrix residue. Choose the microscopic origin on the even deterministic grid:

\[
\theta_L=4\pi m_L/L\longrightarrow\theta_0\in(0,2\pi),
\qquad x=L(\theta-\theta_L).
\tag{12}
\]

The finer interaction-picture product has angle $x/L$, so it tends locally uniformly to the identity. Thus

\[
F_L(e^{i(\theta_L+x/L)})\Longrightarrow e^{ix/2}H
\tag{13}
\]

as analytic functions of $x$. Write

\[
H=e^{i\chi}\Pi_++e^{-i\chi}\Pi_-,\qquad0<\chi<\pi.
\]

For Haar $H$, $\chi$ has density $2\sin^2\chi/\pi$, and its eigenaxis is uniform and independent of $\chi$. Analytic zero convergence in (13) gives the locally finite point-process limit

\[
\boxed{
\mathcal X_H=
\{2\pi+4\pi m-2\chi,\ 2\pi+4\pi m+2\chi:m\in\mathbb Z\}.
}
\tag{14}
\]

All its zeros are simple almost surely, so convergence also holds jointly for the poles in any compact interval with no limiting boundary pole. The even-grid choice removes a deterministic phase; at an odd grid origin the displayed process is shifted by $2\pi$. At a general microscopic origin one must retain the limiting value of $L\theta_L$ modulo $4\pi$ rather than silently randomizing it.

The two alternating gaps are $4\chi$ and $4(\pi-\chi)$. After dividing by their mean $2\pi$, either gap has density

\[
\boxed{p_{m gap}(s)=\sin^2(\pi s/2)\,\mathbf1_{0<s<2}.}
\tag{15}
\]

The gap law has bounded support. Consecutive gaps add to two in this unfolding; they are not independent samples of (15). In the real coordinate, the mean local spacing is $\pi(1+\lambda_0^2)/L$, since $d\lambda/d\theta=-(1+\lambda^2)/2$.

## Matrix residue and physical-source marks

Let $R_a$ be a positive matrix residue at a microscopic pole, and let $\lambda_L=\cot(\theta_L/2)$. The pole at $2\pi+4\pi m\mp2\chi$ carries respectively $\Pi_\pm$, and the marked convergence is

\[
\boxed{\frac{L}{2(1+\lambda_L^2)}R_a\Longrightarrow\Pi_\pm.}
\tag{16}
\]

For example, near a limiting zero $x_a$, the Weyl Cayley transform obeys
$W=(I-F)(I+F)^{-1}\sim4i\Pi_\pm/(x-x_a)$. Meanwhile $q-i\lambda_a\sim-i(1+\lambda_L^2)(x-x_a)/(2L)$. Equating these residues proves (16), with derivative convergence justified by the analytic convergence in (13). This argument evaluates the actual random poles; it does not substitute a deterministic-label law at a random crossing without its Jacobian.

The coherent source mark has a nontrivial next order. Define the transported-axis sum by

\[
U_L(\theta)^\dagger\partial_\theta U_L(\theta)
=-\frac i2Y_L(\theta)\cdot\sigma.
\]

Equation (6) and its derivative at zero give jointly

\[
\frac{Y_L(\theta_L+x/L)}{\sqrt L}\Longrightarrow
Z:=\frac{W(1)}{\sqrt3},
\tag{17}
\]

locally uniformly in bounded microscopic $x$, with $Z$ independent of $H$. The exact crossing formula from [the thermodynamic source calculation](thermodynamic-norming-source.md) is

\[
w_a=\frac{2(1+\lambda_a^2)}{L-m_a\cdot Y_L(\theta_a)},
\qquad \alpha_a=\frac{m_a\cdot Y_L(\theta_a)}L.
\tag{18}
\]

If $m_\pm=\pm m$ are the Bloch vectors of $\Pi_\pm$, then

\[
\boxed{
\sqrt L\,\alpha_a\Longrightarrow m_\pm\cdot Z,
\qquad
\sqrt L\,\alpha_am_a\Longrightarrow(m\cdot Z)m.
}
\tag{19}
\]

Thus neighboring clock branches have opposite norming axes and opposite scalar coefficients, but the same coherent vector-source mark. The bounded local-frame source also remains explicit: its coefficient is $a_{a,0}=n_0\cdot m_a$, so its limiting vector is $(n_0\cdot m)m$ on either branch. The fixed initial spin $n_0$ is independent of $(H,Z)$ in this limit by the finite-prefix assertion following (8). These facts exclude a replacement by independently marked clock points.

## Physical time is a common retained rotation

On a finite periodic chain, the actual unitary-axis monodromy evolves as

\[
U_L(\theta,t)=V_{\lambda(\theta)}(t)
U_L(\theta,0)V_{\lambda(\theta)}(t)^\dagger,
\]

where the physical cut connection is as follows. Here $a_0$ and $g_0$ denote the sum and cross-product currents of the reference pair $(n_{L-1},n_0)$, with their common denominator $1+n_{L-1}\cdot n_0$:

\[
\dot V_\lambda=C_{A,0}(\lambda;t)V_\lambda,
\qquad C_{A,0}(\lambda)=
\frac{i\kappa(a_0-\lambda g_0)\cdot\sigma}{1+\lambda^2}.
\tag{20}
\]

For a fixed compact real label set and $1<p<2$, the connection and its label derivative have bounded $L^p$ norms, uniformly in the ring size and time, by product stationarity. Unitary Duhamel therefore gives, for fixed $T,U<\infty$,

\[
\boxed{
\sup_{|u|\leq U}
\left\|\sup_{|t|\leq T}
|V_{\lambda(\theta_L+u/\sqrt L)}(t)
-V_{\lambda(\theta_L)}(t)|\right\|_p
\leq C_{T,U,p}L^{-1/2}.
}
\tag{21}
\]

Thus the coalescing local spectral field has one common temporal conjugation, up to a controlled vanishing error on fixed time intervals. Its eigenphases, residue traces, and coefficients $\alpha_a$ are conserved; the norming axes rotate with that frame. The local amplitudes $a_{a,0}(t)=n_0(t)\cdot m_a(t)$ need not be conserved. The joint coupling of the frame and the limiting Brownian spectral field is not identified here. In particular the static Haar factor is not refreshed independently in physical time, and (21) is not uniform on a time scale growing with $L$.

The retained result is an explicit marked local spectral model and a controlled common-frame action. Evaluating the physical spin covariance still requires the actual temporal frame and its correlation with the complete source. No stationary KPZ scaling follows solely from the clock gap law or the Brownian parameter field.
