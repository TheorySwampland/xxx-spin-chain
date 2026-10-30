# A stochastic spin Lax cocycle

Date: 2026-10-29. Status: explicit stochastic linearization, analytic obstruction, and boundary-zero measure calculation, with a focused internal algebra check; not independently reviewed outside this exploration. No numerical computation was performed.

The common-noise sphere carrier is the projective direction of an explicit \(2\times2\) stochastic \(\mathrm{SL}(2,\mathbb C)\) cocycle. Its scalar charge phase is exactly twice the centered lognorm growth along that direction. The finite-interval cocycle is holomorphic in the spectral parameter, but its stationary projective direction has no holomorphic or meromorphic modification on any open parameter disk.

A positive object nevertheless exists: zeros of a finite-interval holomorphic boundary amplitude form a locally finite point process. With one isotropic random terminal boundary spinor, its expected intensity is exactly \(T/(2\pi|z|^4)\) at every interval length \(T\). This equals the zero-field giant-string particle intensity after matching the centered string coordinate. The equality is of intensities, not of point-process laws or Bethe eigenstates. Charge phases also determine its long-interval smooth linear-statistic fluctuations up to a uniformly bounded boundary error.

All evolution parameters in this note are spatial. No physical-time Lax operator or stationary KPZ scaling law is asserted.

## Linear cocycle and spectral convention

Let \(W=(W^1,W^2,W^3)\) be the physical three-dimensional Brownian noise already constructed in the [joint boundary law](joint-boundary-spin-law.md). For

\[
z=y+i\xi,\qquad \xi>0,\qquad D=|z|^2=y^2+\xi^2,
\]

define \(M_z(u,s)\) by the Stratonovich matrix equation

\[
\boxed{
dM_z(u,s)
=-\frac{i}{2z}\,\boldsymbol\sigma\cdot\circ dW(u)\ M_z(u,s),
\qquad M_z(s,s)=I.
}
\tag{1}
\]

The matrices \(\sigma^\alpha\) are numerical Pauli matrices. The same Brownian path drives every spectral parameter. In Itô form,

\[
\boxed{
dM_z
=-\frac{i}{2z}\,\boldsymbol\sigma\cdot dW\ M_z
-\frac{3}{8z^2}M_z\,du.
}
\tag{2}
\]

The correction uses \(\sum_\alpha(\sigma^\alpha)^2=3I\). Since the Stratonovich coefficient is traceless,

\[
\det M_z(u,s)=1,
\qquad
M_z(u,r)M_z(r,s)=M_z(u,s).
\tag{3}
\]

For a fixed finite interval, the linear stochastic equation has a version holomorphic in \(z\in\mathbb C\setminus\{0\}\), jointly on compact parameter sets. For example, use the Itô Picard construction with parameter derivatives on a compact set separated from zero; the linear moment estimates control all derivatives and give a locally uniform holomorphic modification. Equivalently, the stochastic exponential is analytic in \(1/z\). This is a finite-interval statement.

The reality relation is

\[
\boxed{M_{\bar z}(u,s)=(M_z(u,s)^\dagger)^{-1}.}
\tag{4}
\]

Indeed both sides solve the same Stratonovich equation with coefficient \(-i\sigma/(2\bar z)\). In particular \(M_y\in\mathrm{SU}(2)\) for real \(y\ne0\).

## Projective carrier and the sign of the Bloch vector

Take a nonzero spinor \(\psi(u)=M_z(u,s)\psi(s)\), and write

\[
\eta=\frac\psi{\|\psi\|},\qquad
\boldsymbol s=\eta^\dagger\boldsymbol\sigma\eta,
\qquad \boldsymbol N=-\boldsymbol s.
\tag{5}
\]

The minus sign is required. Since

\[
-\frac i{2z}=-\frac{\xi+iy}{2D},
\]

normalizing the spinor in Stratonovich form gives

\[
dN=\frac{\xi P_N+yR_N}{D}\circ dW,
\qquad P_N=I-NN^{\mathsf T},\qquad R_Nv=v\times N.
\]

Its Itô correction is \(-N/D\), so

\[
\boxed{
dN=\frac{\xi P_N+yR_N}{D}\,dW-\frac ND\,du.
}
\tag{6}
\]

This is exactly the boundary-carrier equation, with its established physical noise normalization.

The sign also follows from the [Darboux refactorization](orientation-refactorization.md). For \(p=\xi N\), its elementary matrix is

\[
G(z';p)=(z'-y)I+i\boldsymbol p\cdot\boldsymbol\sigma.
\]

At the upper-half-plane label \(z'=z=y+i\xi\),

\[
G(z;p)=i\xi(I+N\cdot\sigma).
\]

Its kernel is the spinor line with Bloch vector \(-N\), exactly as in (5).

In the chart \(w=\psi_2/\psi_1\), the linear equation becomes the Riccati equation

\[
\boxed{
dw=-\frac i{2z}
\left[(1-w^2)\circ dW^1+i(1+w^2)\circ dW^2-2w\circ dW^3\right].
}
\tag{7}
\]

The holomorphic Itô correction in this chart vanishes: the sum of each coefficient times its \(w\)-derivative is zero. The equation therefore has the same displayed drift-free expression in Itô form until a chart change is required. The sphere interpretation is global. Its stationary chart law is

\[
\frac{d^2w}{\pi(1+|w|^2)^2},
\]

the stereographic image of uniform sphere measure.

## Lognorm and covariant phase

Let \(r=\log\|\psi\|\). Directly from (1) and (5),

\[
dr=\frac\xi{2D}N\cdot\circ dW.
\tag{8}
\]

The [scalar-charge phase](boundary-charge-phase.md) is

\[
\mathcal Q_{\xi,y}(u)-\mathcal Q_{\xi,y}(s)
=\frac{\xi^2}{D}\int_s^uN\cdot dW.
\]

Put \(A(u)-A(s)=\int_s^uN\cdot dW\). Since \(|N|=1\), \(A\) is Brownian. The joint orientation/radial generator proves that its increments are independent of the entire orientation path for one label. The cross-variation correction is

\[
N\cdot\circ dW=N\cdot dW+\frac\xi D\,du.
\]

Consequently

\[
\boxed{
dr=\frac\xi{2D}\,dA+\lambda(z)\,du,
\qquad
\lambda(z)=\frac{\xi^2}{2D^2}.
}
\tag{9}
\]

Along the stationary carrier line this gives the exact charge identity

\[
\boxed{
\frac{\mathcal Q_{\xi,y}(u)-\mathcal Q_{\xi,y}(s)}\xi
=2\log\frac{\|M_z(u,s)\psi(s)\|}{\|\psi(s)\|}
-2\lambda(z)(u-s).
}
\tag{10}
\]

Thus the real scalar charge is a centered lognorm cocycle. It is not a particle count or the logarithm of \(\det M_z\), which is identically zero.

There is also a covariant phase. For the normalized spinor, define the connection integral

\[
d\gamma=\operatorname{Im}(\eta^\dagger\circ d\eta).
\]

The same calculation gives

\[
\boxed{
d\gamma=\frac y{2D}N\cdot\circ dW
=\frac y{2D}\,dA+\frac{y\xi}{2D^2}\,du.
}
\tag{11}
\]

This is the Berry-connection integral of the moving normalized spinor, not a globally chosen scalar argument of a projective coordinate. Along an interval, multiplying \(\eta\) by \(e^{-i\gamma}\) gives its horizontal lift. In that lift the complex amplitude is \(e^{r+i\gamma}\), and \(d\gamma=(y/\xi)dr\). Any fixed coordinate-phase description must additionally retain the corresponding chart connection.

## Lyapunov exponent and stationary pullback

Equation (9) holds for every fixed nonzero starting spinor, whether or not its direction is stationary. Therefore

\[
\lim_{T\to\infty}\frac1T\log\|M_z(T,0)v\|
=\lambda(z)
\quad\text{almost surely}
\tag{12}
\]

for every fixed \(v\ne0\). Applying this to two fixed basis spinors bounds the matrix operator norm from above and below, so the top matrix exponent is \(\lambda(z)\). The determinant-one identity gives the other exponent:

\[
\boxed{\lambda_+(z)=\lambda(z),\qquad\lambda_-(z)=-\lambda(z).}
\tag{13}
\]

The projective contraction has an exact determinant expression. If \(v_1,v_2\) are unit representatives of two different lines and \(d_{\rm ch}\) is their chordal projective distance, then

\[
\boxed{
d_{\rm ch}(M_zv_1,M_zv_2)
=\frac{d_{\rm ch}(v_1,v_2)}{\|M_zv_1\|\,\|M_zv_2\|}.
}
\tag{14}
\]

For fixed initial lines the almost-sure contraction exponent is \(2\lambda(z)\). The mean-distance contraction used to construct the stationary carrier has the weaker rate \(\lambda(z)\), consistently with the earlier sphere calculation.

On a two-sided Brownian path, send a fixed spinor line from time \(-T\) to a fixed observation point and then let \(T\to\infty\). The established spherical synchronization gives a limit in \(L^p\), \(p<2\), and along integer \(T\) almost surely. The result is the unique stationary causal projective line

\[
L_z(u)=\ker(I+N_z(u)\cdot\sigma),
\qquad
L_z(u)=M_z(u,s)L_z(s).
\tag{15}
\]

It is measurable from the input noise before \(u\). This is the attracting projective direction, corresponding to the growing forward exponent \(+\lambda\). Calling it a stable direction means stability in projective space; it must not be confused with the future-dependent line that decays at exponent \(-\lambda\).

For every fixed finite spectral family, (15) is exactly the common-noise orientation family already constructed microscopically. The linear cocycle therefore supplies a simultaneous projective realization of that law, not merely a separate one-label model.

## Darboux covariance of the linear equation

Let \(Y=\mathcal T_{\xi_i,y_i}W\) and \(p_i=\xi_iN_i(W)\). The elementary Darboux identity from the refactorization note integrates to

\[
\boxed{
M_{z'}^{Y}(u,s)G_i(z';p_i(s))
=G_i(z';p_i(u))M_{z'}^{W}(u,s).
}
\tag{16}
\]

Away from the two roots \(y_i\pm i\xi_i\), this is an ordinary endpoint gauge relation. At the upper root it transports the kernel line in (15). Equation (16) verifies the normalization and sign of the stochastic connection against the earlier two-sphere Bianchi identity.

It is a spatial zero-curvature identity between the noise transformation and the spectral cocycle. It does not supply a second connection for microscopic Hamiltonian time.

## Obstruction to stationary holomorphy

Finite-interval holomorphy does not survive the stationary pullback. In fact there is no holomorphic, or meromorphic in a projective chart, modification of \(z\mapsto L_z(u)\) on any nonempty open parameter disk contained in the upper half-plane.

The proof is short and also handles the possible infinite mean of the stationary parameter derivative. Suppose such a holomorphic version existed on a disk. For a local nonzero holomorphic lift \(v(z)\) of its projective line, define the nonnegative curvature measure

\[
\kappa_L=\Delta_z\log\|v(z)\|,
\qquad
\Delta_z=\partial_y^2+\partial_\xi^2.
\tag{17}
\]

This is independent of the nonzero holomorphic scalar used to change lifts. In a chart \(v=(1,f)\),

\[
\kappa_L=
\frac{2|f'(z)|^2}{(1+|f(z)|^2)^2}\,d^2z.
\]

It is locally finite for every holomorphic map into \(\mathbb{CP}^1\), including meromorphic charts at their poles.

For the cocycle evolution over a fixed length \(t>0\), put

\[
g_t(z)=\log\frac{\|M_z(t,0)v(z)\|}{\|v(z)\|}.
\]

Holomorphy and covariance (15) would imply

\[
\kappa_{L_t}-\kappa_{L_0}=\Delta_z g_t.
\tag{18}
\]

Let \(\phi\geq0\) be nonzero and smooth, supported compactly in the disk. The finite nonnegative variables

\[
X_t=\int\phi\,d\kappa_{L_t},\qquad
X_0=\int\phi\,d\kappa_{L_0}
\]

have identical laws by spatial stationarity. Their difference is integrable: from (9), uniformly on compact parameter sets,

\[
\mathbb E|g_t(z)|
\leq\lambda(z)t+\frac\xi{2D}\sqrt t.
\tag{19}
\]

Consequently \(\mathbb E(X_t-X_0)=0\), even if the separate means are infinite. To justify that step, truncate both variables at height \(n\); the truncated expectations agree, and
\(|(X_t\wedge n)-(X_0\wedge n)|\leq|X_t-X_0|\) permits dominated convergence.

On the other hand, the initial line is measurable from the input past, so future Brownian increments give \(\mathbb E g_t(z)=t\lambda(z)\). Equation (18) therefore yields

\[
\mathbb E(X_t-X_0)
=t\int\phi(z)\Delta_z\lambda(z)\,d^2z.
\]

Since \(\xi/D=-\operatorname{Im}(1/z)\) is harmonic,

\[
\boxed{\Delta_z\lambda(z)=\frac1{|z|^4}>0.}
\tag{20}
\]

The expectation is strictly positive, a contradiction.

Thus the finite-window analytic spinor cannot be replaced by a stationary holomorphic Weyl spinor. The fractional stationary rapidity tangent in [the tangent note](noise-transform-tangent.md) is compatible with this result; finite-time Cauchy–Riemann identities and \(L^p\), \(p<2\), tangent convergence do not imply a holomorphic stationary modification.

## Positive finite-interval zero process

Fix a deterministic unit initial spinor \(u\). Let \(v\) be one independent isotropic unit terminal spinor, chosen once and used for all \(z\). Define

\[
\boxed{f_T(z)=v^\dagger M_z(T,0)u.}
\tag{21}
\]

Because \(v\) is constant in the spectral parameter, \(f_T\) remains holomorphic. It is not identically zero almost surely; for instance its value as \(z\to\infty\) approaches \(v^\dagger u\ne0\) almost surely. Its zeros in the upper half-plane, counted with multiplicity, therefore form a locally finite positive measure

\[
\mu_T=\sum_{z\in\mathbb H:f_T(z)=0}\operatorname{mult}_z(f_T)\,\delta_z.
\tag{22}
\]

For every fixed nonzero \(w\in\mathbb C^2\), isotropy makes
\(|v^\dagger w|^2/\|w\|^2\) uniform on \([0,1]\). Hence

\[
\mathbb E_v\log|v^\dagger w|=\log\|w\|-\frac12,
\qquad
\operatorname{Var}_v\left(\log\frac{|v^\dagger w|}{\|w\|}\right)=\frac14.
\tag{23}
\]

Equation (9) gives \(\mathbb E_W\log\|M_z(T,0)u\|=T\lambda(z)\) exactly. Thus

\[
\boxed{\mathbb E_{W,v}\log|f_T(z)|=T\lambda(z)-\frac12.}
\tag{24}
\]

The elementary zero-counting identity
\(\Delta\log|f|=2\pi\sum\operatorname{mult}_z(f)\delta_z\), interpreted distributionally, now proves

\[
\boxed{
\mathbb E\mu_T(dy\,d\xi)
=\frac{T}{2\pi(\xi^2+y^2)^2}\,dy\,d\xi,
\qquad \xi>0.
}
\tag{25}
\]

Interchanging expectation and the distributional pairing is legitimate: (9) bounds the absolute first moment of the lognorm on compact parameter sets, and the log projection in (23) has finite absolute moments. Equation (25) is exact at every \(T>0\), with the stated isotropic random terminal boundary condition.

For a fixed deterministic terminal spinor, the same intensity holds asymptotically per unit length. Its normalized projected spinor has spherical heat-kernel law, so
\(\mathbb E\log|v^\dagger\eta_T|\to-1/2\) locally uniformly in \(z\). Applying the same distributional identity gives

\[
T^{-1}\mathbb E\mu_T
\ \longrightarrow\ \frac{d^2z}{2\pi|z|^4}
\tag{26}
\]

vaguely on compact subsets of the upper half-plane. This argument proves an expected-measure limit, not a pathwise zero-density limit.

## Charge potential and zero-count fluctuation

The scalar charge family is more directly related to the zero process than its mean intensity alone suggests. Couple the carrier obtained from the fixed initial spinor \(u\) with the canonical stationary carrier, using the same future noise. Write their radial Brownian integrals as \(A_z^u\) and \(A_z^{\rm st}\). Synchronization and \(|N-\widetilde N|^2\leq2|N-\widetilde N|\) give

\[
\mathbb E|N_z^u(t)-N_z^{\rm st}(t)|^2
\leq4e^{-\lambda(z)t}.
\]

Itô isometry therefore yields the uniform bound

\[
\mathbb E\left|
\frac\xi{2D}\bigl(A_z^u(T)-A_z^{\rm st}(T)\bigr)
\right|^2\leq2.
\tag{27}
\]

Using (9), define the centered boundary error

\[
R_T(z)=
\frac\xi{2D}\bigl(A_z^u(T)-A_z^{\rm st}(T)\bigr)
+\log|v^\dagger\eta_z^u(T)|+\frac12.
\]

The second term is conditionally centered after adding \(1/2\), and its variance is \(1/4\). It is orthogonal in \(L^2\) to the first error because \(v\) is independent of the full noise. Consequently

\[
\mathbb E R_T(z)=0,
\qquad \|R_T(z)\|_2\leq\frac32,
\]

uniformly in \(T\geq0\) and \(z\in\mathbb H\). The exact potential identity is

\[
\boxed{
\log|f_T(z)|
=T\lambda(z)+\frac{\mathcal Q_z(T)}{2\xi}
+R_T(z)-\frac12.
}
\tag{28}
\]

Here \(\mathcal Q_z(T)\) is the stationary charge phase on \([0,T]\), with zero initial phase. The identity retains a bounded boundary error; it does not equate the charge phase itself with a zero measure.

For a real \(\phi\in C_c^\infty(\mathbb H)\), let

\[
\rho(\phi)=\int_{\mathbb H}\frac{\phi(z)}{2\pi|z|^4}\,d^2z.
\]

Taking the distributional Laplacian of (28) gives

\[
\boxed{
\mu_T(\phi)-T\rho(\phi)
=\frac1{4\pi}\int\frac{\mathcal Q_z(T)}\xi\Delta\phi(z)\,d^2z
+\frac1{2\pi}\int R_T(z)\Delta\phi(z)\,d^2z.
}
\tag{29}
\]

The second term has \(L^2\) norm at most \(3\|\Delta\phi\|_1/(4\pi)\), independently of \(T\).

The first term is a continuous martingale. Stochastic Fubini writes it as

\[
\int_0^T b_\phi(u)\cdot dW(u),
\qquad
b_\phi(u)=\frac1{4\pi}
\int_{\mathbb H}\frac\xi D\,N_z(u)\Delta\phi(z)\,d^2z.
\tag{30}
\]

The coefficient is bounded and stationary. Joint measurability in \((z,u)\) follows from the measurable finite-window construction and its locally integrable pullback limit; no stationary analytic modification is used. As a factor of the two-sided Brownian shift, the process is ergodic.

The continuous-martingale central limit theorem and the bounded boundary error in (29) consequently give, jointly for any finite set of smooth tests,

\[
\boxed{
\frac{\mu_T(\phi)-T\rho(\phi)}{\sqrt T}
\ \Longrightarrow\ \text{a centered Gaussian linear statistic}.
}
\tag{31}
\]

Its covariance is explicit in the previously derived pair orientation kernel:

\[
\boxed{
\Sigma(\phi,\psi)
=\frac1{16\pi^2}
\iint_{\mathbb H^2}
\frac{\xi\eta}{D_zD_w}\,m(z,w)
\Delta\phi(z)\Delta\psi(w)\,d^2z\,d^2w,
}
\tag{32}
\]

where \(z=y+i\xi\), \(w=v+i\eta\), and \(m(z,w)=\mathbb E(N_z\cdot N_w)\). The same expression is the limit of \(T^{-1}\operatorname{Cov}(\mu_T(\phi),\mu_T(\psi))\), by (29) and its uniform boundary bound.

This gives a concrete charge-to-zero-process relation and a long-interval fluctuation law. The covariance can be simplified further, and it contains a nonzero contribution absent from Poisson shot noise.

## A positive covariance operator

Invert the spectral coordinate,

\[
\zeta=-\frac1z=x+ia,\qquad
\omega=-\frac1w=t+ib,
\qquad a,b>0.
\]

The mean intensity (25) becomes the constant measure \(T\,d^2\zeta/(2\pi)\). If \(\Phi(\zeta)=\phi(-1/\zeta)\), conformal covariance of the planar Laplacian gives
\(\Delta_z\phi\,d^2z=\Delta_\zeta\Phi\,d^2\zeta\). Hyperbolic distance is unchanged by this inversion. Therefore the covariance kernel in (32) becomes

\[
K(\zeta,\omega)=ab\,m(q),
\qquad
q=\frac{(x-t)^2+a^2+b^2}{2ab},
\]

\[
m(q)=q-(q^2-1)\operatorname{arccoth}q,
\qquad
\operatorname{arccoth}q=\frac12\log\frac{q+1}{q-1}.
\tag{32a}
\]

The diagonal value is understood by continuity. The ordinary derivatives satisfy

\[
m'(q)=2-2q\operatorname{arccoth}q,
\qquad (q^2-1)m''(q)=2m(q).
\]

Using \(|\nabla_\zeta q|^2=(q^2-1)/a^2\), \(\Delta_\zeta q=2q/a^2\), and \(\partial_aq=1/b-q/a\), one obtains

\[
\Delta_\zeta K=\frac{2K}{a^2}+2m'(q).
\]

Introduce the positive inverse-square Schrödinger operator and its zero-energy Green kernel,

\[
\boxed{
L=-\Delta_\zeta+\frac2{a^2},
\qquad
G_L(\zeta,\omega)=\frac{q\operatorname{arccoth}q-1}{2\pi}.
}
\tag{32b}
\]

Use the Friedrichs realization associated with the quadratic form
\(\int(|\nabla f|^2+2|f|^2/a^2)\,d^2\zeta\). The displayed kernel is positive, vanishes at the boundary, and has singularity \(-\log|\zeta-\omega|/(2\pi)\). Direct differentiation away from the diagonal and that singularity give

\[
L_\zeta G_L=\delta^{(2)}(\zeta-\omega),
\qquad L_\zeta K=8\pi G_L.
\]

Green's identity then yields

\[
\boxed{
K(\zeta,\omega)
=8\pi\int_{\mathbb H}
G_L(\zeta,u)G_L(u,\omega)\,d^2u.
}
\tag{32c}
\]

The integral converges: each fixed-source Green kernel decays quadratically at infinity and quadratically toward the real boundary. In the Green-identity proof, \(K\) is bounded at infinity and is \(O(a^2)\) at the boundary, so the boundary terms vanish. The zero-energy Green operator is used here on compact sources; no bounded inverse on all of \(L^2\) is asserted.

Substitution in (32) gives the manifestly positive covariance

\[
\boxed{
\Sigma(\Phi,\Psi)
=\frac1{2\pi}
\left\langle L^{-1}\Delta\Phi,
L^{-1}\Delta\Psi\right\rangle_{L^2(\mathbb H)}.
}
\tag{32d}
\]

For compactly supported smooth tests strictly inside the upper half-plane, the displayed Green solutions lie in \(L^2\). The limiting zero fluctuation is therefore a specified linear filtering of planar white noise. In particular,
\(L^{-1}\Delta\Phi=-\Phi+L^{-1}(2\Phi/a^2)\), which retains the nonlocal contribution.

An explicit distributional version makes the difference from Poisson fluctuations visible:

\[
\boxed{
\Delta_\zeta\Delta_\omega K
=8\pi\delta^{(2)}(\zeta-\omega)
+\frac{4m(q)}{ab}
+4(a^{-2}+b^{-2})m'(q).
}
\tag{32e}
\]

The second line has an integrable logarithmic singularity at the diagonal and is not identically zero away from it. For example, at equal heights and sufficiently large horizontal separation it is positive. Accordingly (32e) produces nonzero covariances for suitable disjointly supported tests. The long-interval zero fluctuations are not those of a Poisson process with the same constant mean intensity. This does not by itself identify another finite-interval point-process law.

## Exact giant-string intensity match

The zero-field thermodynamic Bethe-ansatz formula follows from the finite-field density in [the giant-string measure note](giant-string-measure.md) by taking \(h\to0\):

\[
\boxed{
\rho_s(u;0)
=\frac1{4\pi(u^2+s^2/4)(u^2+(s+2)^2/4)}.
}
\tag{33}
\]

Indeed \(\chi_s\to s+1\), the filling is \((s+1)^{-2}\), and the difference of the two neighboring Cauchy denominators cancels that factor exactly.

Use the centered string coordinate and rapidity

\[
\xi=\frac{\varepsilon(s+1)}2,\qquad y=\varepsilon u,
\qquad L=T\varepsilon^{-2}.
\]

Then \(ds\,du=2\varepsilon^{-2}d\xi\,dy\), while

\[
\rho_s(y/\varepsilon;0)
=\frac{\varepsilon^4}
{4\pi[y^2+(\xi-\varepsilon/2)^2]
[y^2+(\xi+\varepsilon/2)^2]}.
\]

Thus the thermodynamic particle intensity in a cell of length \(L\) has the local limit

\[
\boxed{
L\,\rho_s(u;0)\,ds\,du
\longrightarrow
\frac{T}{2\pi(\xi^2+y^2)^2}\,d\xi\,dy.
}
\tag{34}
\]

This agrees exactly, including its coefficient and the factor of two in the centered string coordinate, with the randomized-boundary Lax zero intensity (25). Both statements are naturally tested on compact parameter sets with \(\xi>0\); the singular small-label boundary cannot be included without additional control.

The match identifies a promising positive candidate for a giant-occupation law. It does not establish equality of its multi-point correlations, finite-cell fluctuations, charge eigenvalues, or physical-time evolution with Bethe strings. Those are separate comparisons. In particular the long-interval covariance (32) is an explicit quantity available for such a comparison rather than an assumed thermodynamic covariance.

## What spectral interpretation is justified

The finite-interval holomorphic cocycle, the boundary-zero process (22), its exact mean (25), and the charge-potential relation (28) are established directly by the stochastic model. One carrier path together with its phase reconstructs \(W\), as proved in the phase note, and hence determines every finite-interval cocycle and boundary-zero observable once the terminal boundary spinor is specified.

The ordinary stationary Weyl/Herglotz interpretation is unavailable here. The projective line is not holomorphic by (17)–(20). In addition, its value in any fixed projective chart has full complex-plane support, so it does not satisfy a fixed upper-half-plane positivity condition. Real-axis unitarity of \(M_y\) alone does not create a positive real-axis spectral measure.

The scalar charges are centered signed random variables, while the zero measure is positive only after the full distributional potential and boundary term in (28) are retained. No Bethe particle-count law, self-adjoint spectral problem, or inverse-scattering reconstruction theorem is being inferred from positivity of the mean density.

The resulting constructive target is now precise: compare the actual finite-interval zero process and its charge linear statistics with giant-string equilibrium data, then derive a physical-time equation for the cocycle from the microscopic XXX dynamics. The spatial Darboux structure and intensity agreement do not supply that missing time connection or the stationary KPZ profile.
