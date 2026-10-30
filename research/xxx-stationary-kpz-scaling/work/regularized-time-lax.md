# A temporal Lax equation for the regularized rapidity flow

Date: 2026-10-29. Status: analytic consequence of the closed positive-label Koopman flow and the spatial Darboux identity, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

At every fixed positive carrier size \(\xi\), there is now a genuine stationary, Gaussian-measure-preserving time flow, obtained by integrating the centered rapidity tangent. The construction and its dense Stone-generator core are proved in [the regularized rapidity-flow note](regularized-rapidity-flow.md). The time variable \(\tau\) in this note is that regularized flow parameter; it is not identified with microscopic Hamiltonian time.

This flow has an explicit temporal Lax connection. Let \(\Omega\) be the input Brownian height to the centered flow, put

\[
W=\mathcal T_{\xi,0}^{-1}\Omega,
\qquad N=N_{\xi,0}(W),
\qquad Z=\left.\partial_yN_{\xi,y}(W)\right|_{y=0}.
\]

For a probe spectral parameter \(z\notin\{0,i\xi,-i\xi\}\), define

\[
\boxed{
\mathcal B_{\xi,z}(\Omega;u)
=\frac{i[\xi N(u)+\xi zZ(u)+\xi^2(Z(u)\times N(u))]\cdot\sigma}
{z^2+\xi^2}.
}
\tag{1}
\]

If \(M_z^\Omega(u,s)\) is the [stochastic spatial spin cocycle](stochastic-spin-lax.md), the regularized time generator obeys

\[
\boxed{
\mathsf A_\xi M_z^\Omega(u,s)
=\mathcal B_{\xi,z}(\Omega;u)M_z^\Omega(u,s)
-M_z^\Omega(u,s)\mathcal B_{\xi,z}(\Omega;s).
}
\tag{2}
\]

The identity holds in every \(L^q\), \(1<q<2\), on a fixed finite spatial interval and away from the two carrier poles. It supplies an integrated temporal endpoint-gauge equation with finite fractional-moment energy. Thus the positive-label regularization is an actual dynamics with a compatible Lax evolution, rather than merely an infinitesimal weak current form.

The generator acting on the cocycle in (2) is the consistent \(L^q\) generator of that group. No \(L^2\)-domain assertion is made for the cocycle derivative.

The physical small-label clock is still singular. Exact Brownian scaling turns a clock proportional to \(\xi^{-2}\) into a large-time, large-space problem for the single \(\xi=1\) regularized flow, with time scale \(\xi^{-3}\) and spatial scale \(\xi^{-2}\). Existence of a nontrivial scaling limit, its profile, and its agreement with the fundamental quantum Hamiltonian are separate spectral questions.

## The closed group and its domain

Write

\[
S_h=\mathcal T_{\xi,h}\mathcal T_{\xi,0}^{-1},
\qquad U_hF=F\circ S_h.
\]

The [commuting-isometry construction](regularized-rapidity-flow.md#a-commuting-isometry-lemma) proves

\[
U_h^{\lfloor\tau/h\rfloor}\longrightarrow G_\xi(\tau)
\quad\hbox{strongly in }L^2(\gamma),
\]

uniformly for \(\tau\) in compact intervals. The limit is a Koopman group, \(G_\xi(\tau)F=F\circ\Phi_\xi(\tau)\), preserving Gaussian white-noise measure. Its generator \(\mathsf A_\xi\) is closed and skew-adjoint in \(L^2\).

The original cylinder observables have derivatives in \(L^p\), \(p<2\), rather than in \(L^2\). A dense bounded \(L^2\) graph core is obtained by convolution in the new group parameter:

\[
C_RF=\int R\kappa(R\tau)G_\xi(\tau)F\,d\tau,
\qquad
\|\mathsf A_\xi C_RF\|_\infty
\leq R\|\kappa'\|_1\|F\|_\infty.
\tag{3}
\]

Here \(\kappa\) is a smooth probability kernel with compact Fourier support. This core includes spectral regularizations of bounded nonlinear carrier polynomials at labels separated from \((\xi,0)\). It avoids assigning a nonexistent square-integrable derivative to the unsmoothed Gaussian cylinder core.

The same group acts consistently on every finite \(L^p\). A useful domain test follows from its commuting resolvent proof: if an observable \(F\) satisfies

\[
(U_hF-F)/h\longrightarrow H\quad\hbox{in }L^p,
\]

then \(F\) belongs to the \(L^p\) generator domain and its generator is \(H\). Indeed, pass to the limit in
\((z-D_h)^{-1}(zF-D_hF)=F\), using the strongly convergent Poisson resolvents. This criterion will be applied to the unbounded but finite-moment cocycle entries.

## Differentiating the exact Darboux identity

Keep the probe parameter \(z\) fixed, and distinguish it from the carrier rapidity \(h\). In the common input \(W\), the elementary Darboux matrix is

\[
L_h(z;u)=(z-h)I+i\xi N_{\xi,h}(W;u)\cdot\sigma.
\]

Since \(\Omega=\mathcal T_{\xi,0}W\) and \(S_h\Omega=\mathcal T_{\xi,h}W\), eliminating the original spatial cocycle from the two Darboux identities gives

\[
\boxed{
M_z^{S_h\Omega}(u,s)
=C_h(z;u)M_z^\Omega(u,s)C_h(z;s)^{-1},
\qquad C_h=L_hL_0^{-1}.
}
\tag{4}
\]

The stationary tangent theorem gives

\[
\frac{C_h-I}{h}\longrightarrow
B_{\xi,z}:=(-I+i\xi Z\cdot\sigma)
(zI+i\xi N\cdot\sigma)^{-1}
\quad\hbox{in }L^p,\quad p<2.
\tag{5}
\]

Because \(|N|=1\) and \(N\cdot Z=0\), Pauli multiplication yields

\[
B_{\xi,z}
=-\frac z{z^2+\xi^2}I+\mathcal B_{\xi,z}.
\tag{6}
\]

The scalar part is independent of the spatial endpoint and cancels from the derivative of (4). This proves the expression in (2).

The passage is controlled in fractional moments. For \(z\) in a compact set away from \(\pm i\xi\), both \(C_h\) and its inverse are uniformly bounded for small \(h\). A finite-interval stochastic linear cocycle has moments of every finite order. Hölder's inequality therefore combines (5) with those cocycle moments to prove (2) in every \(L^q\), \(q<2\). By the domain test above, this derivative is the actual closed-group generator on these cocycle entries.

## Temporal gauge and energy

Let \(\Omega_\tau=\Phi_\xi(\tau)\Omega\). For each fixed spatial point \(u\), solve the ordinary matrix equation

\[
\frac{d}{d\tau}H_{\xi,z}(\tau,u)
=\mathcal B_{\xi,z}(\Omega_\tau;u)H_{\xi,z}(\tau,u),
\qquad H_{\xi,z}(0,u)=I.
\tag{7}
\]

The tangent's exact moments give, for \(1<p<2\),

\[
\|Z(u)\|_p
=\frac1\xi
\left[\Gamma(1+p/2)\Gamma(1-p/2)\right]^{1/p}.
\]

Consequently

\[
\boxed{
\|\mathcal B_{\xi,z}(u)\|_p
\leq C_p\frac{|z|+2\xi}{|z^2+\xi^2|}.
}
\tag{8}
\]

Stationarity under the time flow makes the same bound hold at every \(\tau\). In particular, its time integral is finite almost surely on compact intervals. Equation (7) therefore has a unique absolutely continuous solution. The connection is traceless, so \(\det H_{\xi,z}=1\).

The \(L^q\) group identity associated with (2) gives a continuous version satisfying

\[
\boxed{
M_z^{\Omega_\tau}(u,s)
=H_{\xi,z}(\tau,u)
M_z^{\Omega_0}(u,s)
H_{\xi,z}(\tau,s)^{-1}.
}
\tag{9}
\]

For fixed endpoints and \(q<2\), Hölder's inequality, (8), and the stationary cocycle moments also give

\[
\mathbb E\int_0^{T}
\left\|\frac{d}{d\tau}M_z^{\Omega_\tau}(u,s)\right\|^q d\tau
\leq C_{q,z,\xi,|u-s|}T.
\tag{10}
\]

Thus the time dependence of each separated-probe finite-interval cocycle is controlled in \(W^{1,q}\), and hence in Hölder exponents below \(1-1/q\). No exponential moment of the heavy-tailed temporal connection is assumed; Gaussian invariance supplies the cocycle moments directly.

Equation (9) is an endpoint-gauge Lax evolution. It preserves the spatial cocycle identity and determinant. It does not assert a whole-line spectral measure, a periodic monodromy invariant without compatible endpoints, or a physical-time equation for the original XXX chain.

## Exact centered current at a cut

The distinction between the centered generator and the raw same-input tangent can be computed exactly. At one cut set

\[
n=N_{\xi,0}(W),\qquad
m=N_{\xi,0}(\Omega),\qquad\Omega=\mathcal T_{\xi,0}W.
\]

The coincident-label limit of the Darboux companion map gives

\[
m=\frac{(1-\xi^2|Z|^2)n+2\xi(Z\times n)}{1+\xi^2|Z|^2},
\]

and hence

\[
\boxed{
\xi Z=\frac{n\times m}{1+n\cdot m},
\qquad
\mathfrak J_\xi(\Omega)
=-\frac{2n\times m}{1+n\cdot m}.
}
\tag{10a}
\]

For example, choose a spinor basis with \(n=e_z\). The input carrier line at rapidity \(h\) has spinor
\(( -h(Z_x-iZ_y)/2,1)+o(h)\). Multiplication by the resonant Darboux matrix \(\operatorname{diag}(h+2i\xi,h)\) gives the displayed output sphere coordinate. The limit is justified in the established fractional moments; the antipodal singularity has probability zero.

The Burke cut factorization makes \(n\) uniform and independent of the entire output past, while \(m\) is measurable from that past. The current in (10a) is integrable and its conditional azimuthal average vanishes. Therefore

\[
\boxed{
\mathbb E[\mathfrak J_\xi(\Omega;u)
\mid\mathcal F_u^\Omega]=0,
}
\tag{10b}
\]

where \(\mathcal F_u^\Omega\) is generated by output-noise increments ending at or before the cut. In particular the centered current pairs to zero with every bounded common-output-cut carrier polynomial, at every positive \(\xi\).

This does not apply to future output carriers, which use noise beyond that cut. It also does not contradict the nonzero raw same-input current form in [the weak-current note](weak-current-form.md): the tests in those two statements differ by the centering transformation. Thus a physical matching argument must specify the input/output coordinates and the side of the current contact. Initial cut orthogonality alone does not rule out a singular-time two-point limit.

The [centered spatial response calculation](centered-current-kernel.md) resolves that boundary layer for a retained carrier \((\eta,v)\), \(D_i=\eta^2+v^2\). Its common-cut value is exactly zero, but

\[
\mathbb E\!\left[
-\frac{\mathfrak J_\xi^\alpha(u)}{2\xi^2}
N_i^\beta(\Omega;w)\right]
\longrightarrow
\delta_{\alpha\beta}\frac{8\eta v}{9D_i^2}
e^{-(w-u)/D_i}\mathbf1_{u<w}
\]

in the full spatial \(L^1\) norm. The layer has width \(O(\xi^2)\) and no surviving current mass. Its derivative produces the same full negative contact as the raw kernel. Consequently the clock \(-3/(8\xi^2)\) gives an initial packet-generator pairing with a positive carrier that agrees with the microscopic Pauli-continuity form, including the contact. This is a bilinear initial-derivative result, not a finite-time or resolvent comparison.

## Distribution-valued state energy

The time flow itself obeys the stationary continuity equation

\[
\Omega_\tau-\Omega_0
=\partial_u\int_0^\tau\mathfrak J_\xi(\Omega_r,u)\,dr,
\qquad
\mathfrak J_\xi(\Omega,u)
=J_\xi(\mathcal T_{\xi,0}^{-1}\Omega,u).
\]

For a bounded spatial interval \(I\), its energy is explicit:

\[
\boxed{
\mathbb E\int_0^T\int_I
|\mathfrak J_\xi(\Omega_\tau,u)|^p\,du\,d\tau
=T|I|\,2^p\Gamma(1+p/2)\Gamma(1-p/2),
\quad1<p<2.
}
\tag{11}
\]

The right side is independent of \(\xi\). It controls the state derivative in \(W^{-1,p}(I)\), and gives tightness of the discrete rapidity-product regularizations in

\[
C^\alpha([0,T];H^{-s}_{\mathrm{loc}}),
\qquad\alpha<1-1/p,\quad s>1/2+1/p.
\]

This is a stationary constructive regularization with a common distribution space. A clock multiplier \(c_\xi\) multiplies the right side of the velocity estimate by \(|c_\xi|^p\). In particular the proposed physical normalization proportional to \(\xi^{-2}\) is not uniformly controlled by (11).

## A borderline two-point modulus

The closed group permits a useful spectral estimate without assuming that its short-time law equals that of the original rapidity curve. Let \(F=W(f)\) be a nonzero real smooth compactly supported packet, and put

\[
\sigma_f=\|f\|_2,\qquad L_f=\|f'\|_1.
\]

The tangent tail \(\mathbb P(|J|>R)=4/(4+R^2)\) implies the event estimate

\[
\mathbb E\left[\left|\langle v_\xi,f\rangle\right|\mathbf1_E\right]
\leq4L_f\,\mathbb P(E)^{1/2}.
\]

Stationarity and the integrated group equation give the same estimate for the time increment, multiplied by \(|\tau|\). Consequently

\[
\mathbb P(|G_\xi(\tau)F-F|>R)
\leq\frac{16\tau^2L_f^2}{R^2}.
\]

Both endpoint packet marginals remain Gaussian, so also

\[
\mathbb P(|G_\xi(\tau)F-F|>R)
\leq4e^{-R^2/(8\sigma_f^2)}.
\]

Integrating the minimum of these two tails and the trivial bound one yields

\[
\boxed{
\|G_\xi(\tau)F-F\|_2^2
\leq C\tau^2L_f^2
\left[1+\log_+\frac{\sigma_f}{|\tau|L_f}\right]
}
\tag{11a}
\]

for \(|\tau|L_f\leq\sigma_f\), with a universal constant. The bound is uniform in \(\xi\). It uses the actual closed-group integral equation and does not interchange a curve derivative with a group limit.

Let \(\mu_{\xi,f}\) be the spectral measure of \(\mathsf H_\xi=-i\mathsf A_\xi\) in \(F\). Equation (11a), and its time average over \([0,R^{-1}]\), imply

\[
\boxed{
\int_{|\omega|\leq R}\omega^2\,d\mu_{\xi,f}
\leq C_f(1+\log R),
\qquad
\mu_{\xi,f}(|\omega|>R)
\leq\frac{C_f(1+\log R)}{R^2}
}
\tag{11b}
\]

for sufficiently large \(R\), uniformly in \(\xi\). On the other hand, \(F\) has the infinite-variance tangent established in the tangent note, so it is outside the \(L^2\) generator domain and

\[
\int\omega^2\,d\mu_{\xi,f}=\infty,
\qquad
\frac{\|G_\xi(\tau)F-F\|_2^2}{\tau^2}\longrightarrow\infty
\quad(\tau\to0).
\tag{11c}
\]

The second statement follows from the spectral representation and truncation to a bounded frequency interval before sending the interval to infinity. Thus the true group has a critical second-frequency singularity with at most logarithmic cutoff growth. These bounds do not prove an asymptotic \(\tau^2\log(1/|\tau|)\) coefficient or a matching lower logarithm.

## Exact scaling and the unclocked limit

The Brownian dilation

\[
(\mathcal S_\xi W)(u)=\xi W(u/\xi^2)
\]

gives the exact identities

\[
\mathcal T_{\xi,y}
=\mathcal S_\xi\mathcal T_{1,y/\xi}\mathcal S_\xi^{-1},
\qquad
\boxed{\Phi_\xi(\tau)
=\mathcal S_\xi\Phi_1(\tau/\xi)\mathcal S_\xi^{-1}.}
\tag{12}
\]

For any fixed constant \(c_0\), a clock \(\tau=c_0T/\xi^2\) therefore becomes

\[
\boxed{
\Phi_\xi(c_0T/\xi^2)
=\mathcal S_\xi\Phi_1(c_0T/\xi^3)\mathcal S_\xi^{-1}.
}
\tag{13}
\]

This fixes the relation between the candidate spatial and temporal scales. It does not establish the growth law or limiting profile of correlations under \(\Phi_1\).

There is a controlled conclusion without the singular clock. The [tangent averaging result](noise-transform-tangent.md#small-carrier-scale) gives

\[
\|\mathsf A_\xi W(f)\|_p
=\left\|\int f'J_\xi\right\|_p\longrightarrow0
\qquad(1<p<2)
\]

for every smooth compactly supported packet. The inverse centering map does not change this norm because it preserves Gaussian measure. Bounded smooth cylinders satisfy the same conclusion by the chain rule. The group identity then yields

\[
\sup_{|\tau|\leq T}\|G_\xi(\tau)F-F\|_p
\leq T\|\mathsf A_\xi F\|_p\longrightarrow0.
\]

Boundedness upgrades this to \(L^2\), and density extends it to every \(L^2\) observable:

\[
\boxed{G_\xi(\tau)\longrightarrow I
\quad\hbox{strongly in }L^2,
\quad\hbox{uniformly on compact unclocked }\tau\hbox{ intervals}.}
\tag{14}
\]

The unclocked small-label dynamics is therefore frozen. A nontrivial physical candidate requires a singular time scaling, precisely where the uniform energy estimate is lost.

## Why the physical comparison remains a separate limit

There is now a proved fixed-positive-label microscopic comparison. The [stationary quantum tangent calculation](stationary-quantum-tangent.md) identifies the stationary tracial \(L^p\) derivative, \(p<2\), and applies the commuting resolvent argument to the microscopic charge flow. For \(\delta a\to\xi>0\), the charge generator

\[
-\frac i{\delta a}[Q_a(0),\cdot]
\]

converges in bounded stationary covariance and finite ordered multitime moments to \(\mathsf A_\xi\), uniformly on compact regularized time intervals. This is a dynamical theorem at fixed positive label, not only a static transform identity.

The physical boundary is a different corner of the same family. Put \(\xi_\delta=\delta a\). The positive charge Hamiltonian \(Q_a/(2\xi_\delta^3)\) has continuum clock \(G_\xi(-T/(2\xi^2))\). At \(a=1\), \(Q_1=2H\), so it is exactly the physical Hamiltonian \(H/\delta^3\). The fundamental product approximation is controlled separately in [the critical transform-product note](critical-transform-product.md).

The exact finite-auxiliary dispersion factor is

\[
\gamma_a=\frac{4a^2-1}{3a^2},\qquad
\gamma_1=1,\qquad\gamma_a\longrightarrow\frac43.
\]

This motivates the explicitly normalized two-parameter charge family

\[
\boxed{
\mathcal H_{\delta,a}^{\mathrm{reg}}
=\frac{Q_a}{2(\delta a)^3\gamma_a}.
}
\tag{14a}
\]

Its fundamental corner is still exactly \(H/\delta^3\), while its fixed-positive-label continuum flow is

\[
\boxed{G_\xi\!\left(-\frac{3T}{8\xi^2}\right).}
\tag{14b}
\]

The [dressed-dispersion comparison](boundary-charge-dispersion.md) proves a uniform corrected energy and velocity match on fixed positive giant-string target compacts, with error \(O((\delta a)^2)\) and uniformly in \(a\geq1\). This fixes a precise normalization and supplies an equilibrium check. It is not an operator or resolvent comparison of (14a) with the physical corner.

Consequently the remaining two-parameter issue is explicit. One would need to compare the spin resolvent along \(a=1,\delta\downarrow0\) with the limit obtained by first taking \(\delta\downarrow0\), \(\delta a\to\xi>0\), and then \(\xi\downarrow0\), using (14a). Fixed-label charge-flow matching and uniform dressed energies do not establish that these limits commute.

The exact centering identity (10b) must also be retained in any matching proof. The closed generator here uses \(J_\xi\circ\mathcal T_{\xi,0}^{-1}\), whereas the raw rapidity tangent is \(J_\xi\) in the same-input carrier coordinates. Their common-cut weak pairings are different. An approximation small before multiplication by \(\xi^{-2}\) need not remain small afterwards, so contact terms cannot be dropped by treating the centering map as the identity.

The operator-domain and measure obstructions are now explicit rather than generic:

* [The Gaussian-core calculation](carrier-gaussian-core.md) shows that positive-label carriers belong to Gaussian Sobolev \(H_\gamma^s\) exactly below \(s=1\), and gives a graph countersequence for the physical current form on those ordinary cylinder cores. The spectral core (3) is a different domain and is consistent with that obstruction.
* [The area regularization](area-current-regularization.md) realizes the weak current insertion as a spatial rough-path area drift, with an explicit \(z^{-2}\) Lax term. That vertical drift is singular with respect to canonical enhanced Wiener measure and does not preserve the stationary carrier law. It cannot replace the stationary flow constructed here without additional structure.

These facts rule out particular closure shortcuts. They do not rule out a nontrivial singular-time two-point limit, and they do not require a classical limit of the entire quantum space-time field.

## A two-point spectral target

Use the skew-generator convention of the rapidity-flow note. If \(C_\xi F=F\circ\mathcal S_\xi\) and \(f_\xi(v)=\xi f(\xi^2v)\), then

\[
\boxed{
\left\langle W(f),(z-c_0\xi^{-2}\mathsf A_\xi)^{-1}W(g)\right\rangle_\gamma
=\left\langle W(f_\xi),
(z-c_0\xi^{-3}\mathsf A_1)^{-1}W(g_\xi)\right\rangle_\gamma.
}
\tag{15}
\]

The resolvent is defined for every \(\operatorname{Re}z>0\), even though the packets need not lie in the \(L^2\) generator domain. Its bound is \((\operatorname{Re}z)^{-1}\). Thus the regularized problem can be studied on the spin cyclic Hilbert space through ordinary scalar spectral measures.

For the normalized family (14a), take \(c_0=-3/8\) in (15). Let \(\mathscr R_{\delta,a}(z;f,g)\) be the microscopic packet resolvent under that charge Hamiltonian, and let \(R_\xi^{\mathrm{reg}}(z;f,g)\) denote the left side of (15) with this clock. Fixed-positive-label matching proves

\[
\mathscr R_{\delta,a}(z;f,g)\longrightarrow R_\xi^{\mathrm{reg}}(z;f,g)
\qquad(\delta\downarrow0,\ \delta a\to\xi>0).
\]

A concrete sufficient diagonal comparison would choose \(a_\delta\to\infty\), \(\xi_\delta=\delta a_\delta\downarrow0\), and prove both

\[
\boxed{
\begin{aligned}
\mathscr R_{\delta,1}-\mathscr R_{\delta,a_\delta}&\longrightarrow0,\\
\mathscr R_{\delta,a_\delta}-R_{\xi_\delta}^{\mathrm{reg}}&\longrightarrow0.
\end{aligned}}
\tag{16}
\]

The first is a fundamental-to-giant charge comparison. On a prescribed diagonal, the second asks for uniformity of the fixed-label dynamical limit toward its singular boundary. Neither follows from the current weak form or the equilibrium dispersion bound alone. Packet-averaged versions of (16) are enough for the two-point problem; no full classical limit of quantum space-time observables is needed.

For an existence strategy the second comparison can already be arranged along a sufficiently slow diagonal. Choose any sequence of positive targets \(\xi_n\downarrow0\), a countable dense family of packet pairs, and a countable dense set of right-half-plane resolvent parameters. Fixed-label dynamical matching, followed by truncation of the Laplace integral, lets one choose thresholds \(\delta_n\downarrow0\) so that the first \(n\) comparisons have error at most \(1/n\), while \(\delta_n/\xi_n\leq1/n\). For \(\delta\in(\delta_{n+1},\delta_n]\), round \(\xi_n/\delta\) to an admissible auxiliary size \(a_\delta\). Then \(a_\delta\to\infty\) and \(\delta a_\delta\to0\).

The rounding changes the positive continuum label by \(O(\delta)\). Strong continuity of the Brownian dilation and the fixed flow in (15) makes the regularized resolvent continuous in that label away from zero, so it can be included in the threshold choice. The uniform resolvent bound and density extend convergence from the countable family to every fixed packet pair and \(\operatorname{Re}z>0\). Hence the second line of (16) holds on such a selected diagonal.

No power-law rate or arbitrary-diagonal uniformity is obtained. The genuinely new microscopic corner estimate is then the first line of (16), comparing the fundamental dynamics with the selected giant diagonal. The regularized low-frequency limit itself also remains to be determined.

To connect this construction to the input, it suffices to prove the averaged microscopic-versus-regularized resolvent comparison and the subsequent KPZ resolvent limit stated in [the scalar target](regularized-rapidity-flow.md#scalar-resolvent-target-for-physical-matching). The exact dilation (15) reduces the regularized side to a long-time, small-momentum problem for one fixed flow. It provides no convergence of the microscopic fundamental clock by itself.

This separates two concrete tasks: control the fundamental-to-positive-label spectral comparison, and analyze the low-frequency spin resolvent of the explicit \(\xi=1\) regularized flow. The construction supplies the latter flow and its Lax connection; it does not yet solve either singular spectral limit.
