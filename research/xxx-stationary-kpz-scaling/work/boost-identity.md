# Energy-current bias and lattice boost identity

Date: 2026-10-29. Status: exact fixed-time algebraic identities, followed by explicitly conditional hydrodynamic implications. No numerical computation or independent review was performed. The microscopic KPZ conjecture remains unresolved.

## Result

The energy-current bias has an exact dynamical consequence for the spin two-point function. With the charge and sign convention below,

\[
R(x,t)=\left.\partial_\nu\langle S_x^z(t)S_0^z\rangle_{\nu}\right|_{\nu=0}
\]

obeys, for every fixed time,

\[
\sum_xR(x,t)=0,\qquad
\sum_x xR(x,t)=\frac{t}{16}.
\tag{1}
\]

Thus the susceptibility-normalized first-moment response is exactly \(t/4\). This is a space-time sum rule, not an assumption about a hydrodynamic profile.

The lattice boost gives a different exact relation: deforming the Hamiltonian to \(H+gQ_3\), while keeping the tracial state, produces a response determined by the original spin correlation and a mixed spin-current correlation. It does not generate the real part of the state-bias response. A thermal Ward identity relates the latter to additional energy insertions. These distinctions are essential when asking whether a microscopic boost could select the effective coupling \(\lambda=1\).

## Convention and locality

Write

\[
q_x=S_x^z,\qquad
h_x=\boldsymbol S_x\cdot\boldsymbol S_{x+1},\qquad
j_x=S_x^xS_{x+1}^y-S_x^yS_{x+1}^x,
\]

so \(\dot q_x=j_{x-1}-j_x\). Define

\[
q^{(3)}_x=\boldsymbol S_x\cdot
(\boldsymbol S_{x+1}\times\boldsymbol S_{x+2}),
\qquad Q_3=\sum_xq^{(3)}_x,
\qquad M=\sum_xq_x.
\tag{2}
\]

Then \(q^{(3)}_x=i[h_x,h_{x+1}]\), \([H,Q_3]=[M,Q_3]=0\), and \(Q_3\) is the total energy current with the orientation used here. The local permutation derivation of its conservation and the relevant static trace contractions appear in [the hydrodynamic note](hydrodynamic-route.md#microscopic-energy-current-response). For primary-literature context on conserved currents and boost operators, see [Yoshimura–Spohn, arXiv:2004.07113v3, Section 4](https://arxiv.org/html/2004.07113v3).

Auxiliary equilibrium states are defined first on periodic chains by

\[
\rho_{\mu,\nu}=Z^{-1}e^{\mu M+\nu Q_3}.
\]

Their thermodynamic limits near \(\mu=\nu=0\) have high-temperature clustering, since the exponent is a bounded finite-range interaction. At each fixed time, locality and clustering justify the connected charge-insertion sums and spatial moments used below. At zero bias the same statements follow directly from product-trace factorization and finite-range locality. No estimate uniform as \(t\to\infty\) is asserted.

The target state remains the original product trace \(\tau\). Biased states and modified Hamiltonians are response probes, not replacements for the problem's ensemble or dynamics.

## Exact state-bias response

At \(\mu=0\), spin rotation gives \(\langle q_x\rangle_\nu=0\), so define

\[
C_\nu(x,t)=\langle q_x(t)q_0\rangle_\nu,
\qquad K_\nu(x,t)=\langle j_x(t)q_0\rangle_\nu.
\]

The bias derivative at zero is the convergent insertion

\[
R(x,t)=\sum_y\tau\bigl(q^{(3)}_yq_x(t)q_0\bigr).
\tag{3}
\]

It can be complex away from \(\nu=0\), because the biased state is not tracial. Let \(R_{\mathrm{s}}=\operatorname{Re}R\), the derivative of the symmetrized covariance. Reflection changes \(Q_3\) to \(-Q_3\), hence \(R(-x,t)=-R(x,t)\). In particular \(R(0,t)=0\).

Conservation gives

\[
\partial_tC_\nu(x,t)=K_\nu(x-1,t)-K_\nu(x,t).
\tag{4}
\]

Spatial summation with the weight \(x\) yields

\[
\frac{d}{dt}\sum_xxC_\nu(x,t)=\sum_xK_\nu(x,t).
\]

On a periodic chain, translation invariance and conservation of \(M\) give

\[
\sum_xK_\nu(x,t)
=\frac1L\langle J(t)M\rangle_\nu
=\frac1L\langle JM\rangle_\nu
=\left.\partial_\mu\langle j_0\rangle_{\mu,\nu}\right|_{\mu=0},
\tag{5}
\]

where \(J=\sum_xj_x\). The infinite-volume statement follows with local cutoffs. Equal-time density operators commute, so their translation-invariant covariance is even in separation; its first moment is zero. Therefore

\[
\sum_xxC_\nu(x,t)
=t\left.\partial_\mu\langle j_0\rangle_{\mu,\nu}\right|_{\mu=0}.
\tag{6}
\]

The local normalized traces are

\[
\left.\partial_\mu\langle q_0\rangle\right|_0=\frac14,
\qquad
\left.\partial_\mu\partial_\nu\langle j_0\rangle\right|_0
=\tau(j_0MQ_3)=\frac1{16}.
\tag{7}
\]

For the second contraction, only the two triples extending the current bond by one site contribute. The magnetization insertion occupies that third site, and each contribution is \(4^{-3}\sum_{a,b}\epsilon^{zab}\epsilon^{zab}=1/32\). Differentiating (6) proves the first-moment identity in (1). Conservation fixes \(\sum_xC_\nu(x,t)\) to the static susceptibility; its first derivative in the reflection-odd bias \(\nu\) vanishes, proving the other identity. Both identities also hold for \(R_{\mathrm{s}}\).

The first magnetic derivative of a density-density correlation at \(\mu=0\) vanishes by spin flip, including its mixed derivative with \(\nu\). The nonzero drift coefficient arises instead from the magnetic derivative of the spin **current** in (7).

## Exact initial response

There is a more local version of the trace calculation. A chirality insertion can saturate the spin on site zero only when that site lies just outside the current bond. Consequently

\[
\tau(j_xq_0Q_3)=\frac{\delta_{x,-2}+\delta_{x,1}}{32}.
\]

Equation (4) then gives

\[
R(x,0)=0,\qquad
\partial_tR(x,0)=
\frac{\delta_{x,2}-\delta_{x,1}+\delta_{x,-1}-\delta_{x,-2}}{32}.
\tag{8}
\]

For the normalized structure factor
\(F_\nu(k,t)=4\sum_xe^{-ikx}C_\nu(x,t)\), this reads

\[
\left.\partial_\nu\partial_tF_\nu(k,t)\right|_{\nu=t=0}
=-\frac{i}{4}\bigl(\sin(2k)-\sin k\bigr)
=-\frac{ik}{4}+O(k^3).
\tag{9}
\]

The leading long-wavelength term matches the drift coefficient \(1/4\). The higher lattice terms show why an exact microscopic translation formula would require more than this first-moment agreement.

## Boost derivation and boundary term

Use the bond-centered formal boost

\[
B=\sum_x\left(x+\frac12\right)h_x,
\qquad \delta_BA=i[B,A].
\tag{10}
\]

For a local observable, \(\delta_BA\) is a finite sum. Weighted locality bounds extend it to the fixed-time evolved observables needed here. As identities of local derivations,

\[
i[B,H]=-Q_3,\qquad
[\delta_B,\delta_H]=-\delta_{Q_3},\qquad
[\delta_H,\delta_{Q_3}]=0.
\tag{11}
\]

These are not exact operator identities for a naive finite periodic boost. On a ring with \(N\) bonds labelled consecutively,

\[
i[B_N,H_N]=-Q_{3,N}+Nq_{\mathrm{cut}},
\qquad q_{\mathrm{cut}}=i[h_{N-1},h_0].
\tag{12}
\]

The final term comes from the jump in the coordinate at the periodic cut. It cannot be omitted: if a nonzero conserved \(Q_3\) were a finite-dimensional commutator \(-i[B,H]\), then \(\operatorname{Tr}(Q_3^2)\) would vanish by cyclicity and \([H,Q_3]=0\). To obtain (11), put the cut far from the fixed local observables and use locality before taking the thermodynamic limit. This argument does not give a boundary error uniform for times proportional to the system size.

Since \(\delta_H\) and \(\delta_{Q_3}\) commute, (11) integrates to

\[
\delta_B\alpha_t(A)
=\alpha_t(\delta_BA)-t\alpha_t(\delta_{Q_3}A).
\tag{13}
\]

For the spin density itself,

\[
\delta_Bq_x=x\dot q_x-\bar j_x,
\qquad \bar j_x=\frac{j_{x-1}+j_x}{2}.
\tag{14}
\]

This endpoint current term is the main difference between the lattice boost and an assumed Galilean translation of a scalar density.

## Hamiltonian-deformation Ward identity

Let \(\alpha_t^{(g)}\) be generated by \(H+gQ_3\), but leave the state equal to \(\tau\). Define

\[
D(x,t)=\left.\partial_g\tau\bigl(\alpha_t^{(g)}(q_x)q_0\bigr)\right|_{g=0}
=t\tau\bigl(\alpha_t(\delta_{Q_3}q_x)q_0\bigr).
\tag{15}
\]

Tracial integration by parts gives
\(\tau(\delta_B[\alpha_t(q_x)q_0])=0\). Using (13) and (14),

\[
D(x,t)=x\partial_tC(x,t)
-\tau\bigl(\bar j_x(t)q_0\bigr)
-\tau\bigl(q_x(t)\bar j_0\bigr).
\]

At zero bias, translation, reflection, time reversal and traciality identify the two mixed correlations. Writing
\(\bar K(x,t)=\tau(\bar j_x(t)q_0)\), the identity becomes

\[
\boxed{D(x,t)=x\partial_tC(x,t)-2\bar K(x,t).}
\tag{16}
\]

The mixed function is itself determined by continuity and its finite-time decay:

\[
K(x,t)=-\sum_{y\leq x}\partial_tC(y,t),
\qquad \bar K(x,t)=\frac{K(x-1,t)+K(x,t)}2.
\tag{17}
\]

Thus (16) is a closed identity for the **Hamiltonian-deformation response**, not the real state-bias response.

In Fourier space, with \(F(k,t)=4\sum_xe^{-ikx}C(x,t)\), it is

\[
\boxed{
\left.\partial_gF^{(g)}(k,t)\right|_0
=i\left(\partial_k-\cot\frac{k}{2}\right)\partial_tF(k,t).
}
\tag{18}
\]

Here \(k\notin2\pi\mathbb Z\); the singularity at the origin is removable. Indeed \(\partial_tF(0,t)=0\), and the order-\(k\) terms cancel. If \(M_r(t)=4\sum_xx^rC(x,t)\), expansion around \(k=0\) gives the exact moment responses

\[
\left.\partial_gM_1^{(g)}(t)\right|_0=0,
\qquad
\left.\partial_gM_3^{(g)}(t)\right|_0
=\frac12\frac{d}{dt}\bigl(M_4(t)-M_2(t)\bigr).
\tag{19}
\]

Equations (1) and (19) distinguish the two probes sharply: biasing the ensemble by \(Q_3\) creates a first-moment drift response; changing the Hamiltonian by \(Q_3\) at infinite temperature does not.

## Quantum antisymmetric response

There is one part of the state-bias response that (16) does determine. At the tracial point, cyclicity gives

\[
R(x,t)-R_{\mathrm{s}}(x,t)
=\frac12\tau\bigl(Q_3[q_x(t),q_0]\bigr)
=-\frac{i}{2}\tau\bigl(\delta_{Q_3}q_x(t)q_0\bigr).
\]

Therefore, for \(t\ne0\),

\[
\boxed{\operatorname{Im}R(x,t)=-\frac{D(x,t)}{2t}.}
\tag{20}
\]

The continuous limit is understood at \(t=0\). The real part contains the symmetrized charge insertion and is not fixed by this commutator identity. The vanishing first-moment response of \(D\) is consistent with (1) being real.

## Thermal Ward identity

To see precisely what is missing for the real bias response, temporarily introduce
\(\omega_{\beta,\mu,\nu}\) with density proportional to \(e^{-\beta H+\mu M+\nu Q_3}\). For fixed \(\beta\) and \(\mu\), let \((X;O)\) denote canonical connected covariance,

\[
(X;O)=\int_0^1\operatorname{Tr}(\rho^{1-s}X\rho^sO)\,ds
-\langle X\rangle\langle O\rangle.
\]

The exact finite-ring identity is

\[
\beta\left.\partial_\nu\langle O\rangle_{\beta,\mu,\nu}\right|_0
=-\langle\delta_{B_N}O\rangle_{\beta,\mu}
+\beta N(q_{\mathrm{cut}};O)_{\beta,\mu}.
\tag{21}
\]

It follows by differentiating the Gibbs operator under the boost and using (12). The total magnetization term gives no contribution since \(\delta_BM=0\). For local \(O\), or a product of observables at fixed times, high-temperature exponential clustering and locality make the last term vanish when the cut is taken to infinity. Hence

\[
\beta R_\beta(O)=-\omega_\beta(\delta_BO).
\tag{22}
\]

At \(\beta=0\), both sides vanish. Differentiating once in \(\beta\), using high-temperature analyticity, gives

\[
R_0(O)=\tau(H\delta_BO),
\tag{23}
\]

where the right-hand side denotes a connected sum of local energy insertions. This is an exact identity but does not close in the unperturbed two-point function.

For the symmetrized density covariance at \(\mu=0\), define \(C_\beta^{\mathrm{s}}\), \(\bar K_\beta^{\mathrm{s}}\) and \(D_\beta^{\mathrm{s}}\) as above, with the state held fixed at \(\omega_\beta\) when taking the Hamiltonian-deformation derivative. Then

\[
\beta R_\beta^{\mathrm{s}}(x,t)
=D_\beta^{\mathrm{s}}(x,t)-x\partial_tC_\beta^{\mathrm{s}}(x,t)
+2\bar K_\beta^{\mathrm{s}}(x,t).
\tag{24}
\]

At the tracial point this reduces to (16), while its thermal derivative introduces three-point energy-density correlations. A unitary boost cannot create a bias from the identity density matrix. This is the exact reason that a state-bias translation formula does not follow directly from \([B,H]=iQ_3\).

## Energy-dipole response

There is also a fixed-temperature dynamical form of the same charge relation. Let \(O=q_x(t)q_0\), and define the weighted energy insertion under a common shift of the observation times,

\[
E_B(x,t;s)=\sum_y\left(y+\frac12\right)
\tau\bigl(h_yq_x(t+s)q_0(s)\bigr).
\]

The sum converges at every fixed \(x,t,s\). Energy continuity gives \(\delta_HB=Q_3\), and tracial integration by parts therefore yields

\[
\frac{d}{ds}E_B(x,t;s)=-R(x,t),
\qquad
E_B(x,t;s)=E_B(x,t;0)-sR(x,t).
\tag{25}
\]

This identifies the bias response as the stationarity defect of a temperature-gradient insertion. It may be useful for a hierarchy of response functions, but again involves more than the spin two-point function.

## Conditional emergence from the giant gas

The [giant-string drift calculation](giant-string-drift.md), equations (1) and (1a), derives both infinitesimal and finite scaled common drifts within equilibrium TBA. With its magnetization-field convention \(e^{2hM+\nu Q_3}\), and for each compact set of giant labels \(\xi=(s+1)h>0\), \(y=hu\), the infinitesimal statement is

\[
\lim_{h\downarrow0}\sup_{(\xi,y)\in K}
\left|\left.\partial_\nu v_s^{\mathrm{eff}}(u;h,\nu)\right|_{\nu=0}-\frac14\right|=0.
\tag{26}
\]

This matches (1) and (7). The source-string tail estimate in equations (19)–(20) of that note includes all source species. Its uniform analytic continuation of the biased TBA branch then supplies the bound \(\partial_\nu^2v_s^{\mathrm{eff}}=O_{K,c}(1)\) for \(|\nu|\leq ch\), and therefore proves

\[
\frac{v_s^{\mathrm{eff}}(u;h,\eta h)}h
\longrightarrow V(\xi,y)+\frac\eta4
\tag{26a}
\]

uniformly on compact giant-label sets and bounded \(\eta\). The leading equilibrium data \(n_s/h^2\) and \(P_s/h^2\), where \(P_s\) is the dressed momentum derivative, are unchanged. The same note bounds the change of the dressed scattering kernel between compact source and target giant labels by \(O(h[1+\log(h^{-1})])\), uniformly in their rapidity difference, including near the diagonal logarithmic peak. These are controlled equilibrium TBA results, not a construction of fluctuating hydrodynamics or a proof of the microscopic limit.

The following would turn this common drift into an emergent boost identity.

1. A controlled giant-field fluctuation dynamics exists on \(X=h^2x\), \(T=h^3t\), with a specified stationary measure and a well-defined identification of the biased and unbiased giant variables.
2. The equilibrium common shift (26a) extends to a velocity **functional on the fluctuating configurations**, or to the required order in their tangent expansion: \(V_\nu[n]=V_0[n]+\nu/4+o(h)\), in the norms and label ranges carrying the spin covariance. A finite family of homogeneous biased equilibria does not establish this functional covariance.
3. The proven invariance of the leading equilibrium occupation/density data and compact dressed kernel extends to the complete stationary fluctuation covariance and any dissipative or stochastic law, with the necessary configuration dependence and label-tail control. Collision terms depending only on velocity differences would be unchanged by a common shift, but this structural observation does not derive the quantum noise law.
4. The relevant tail and error estimates permit passage from the giant-field covariance back to the microscopic Schwartz-test pairing. The thermodynamic limit is still taken first.

Under these assumptions the biased giant process is the unbiased one in the coordinate \(X-\eta T/4\), and the magnetization covariance is translated by the same amount. This covariance translation leaves the unbiased scaling profile undetermined; it is compatible with many different profiles.

For example, if the input's KPZ limit and a differentiable pure-advection response both held with adequate control of the response errors, they would predict the additional Schwartz-test limit

\[
\lim_{t\to\infty}t^{-1/3}\,4\sum_xR_{\mathrm{s}}(x,t)
\varphi\left(\frac{x}{at^{2/3}}\right)
=\frac1{4a}\int f_{\mathrm{KPZ}}(u)\varphi'(u)\,du.
\tag{27}
\]

This is a concrete response target, not a consequence of the original two-point conjecture or of the unbounded first-moment sum rule alone. Exchanging the bias derivative with the scaling limit requires its own estimate.

There is a more focused conditional coupling-selection statement. Suppose a quantitatively valid local two-field closure has currents

\[
Q_m=m\phi,\qquad Q_\phi=\frac{m^2+\lambda\phi^2}{2},
\]

and the microscopic bias projects to the mean-field change \(m_0=0\), \(\phi_0=\nu/4+o(\nu)\). Suppose further that this projection commutes with the infinitesimal common-velocity shift, with no singular variation of the projected basis or omitted-mode contribution. The flux Jacobian then obeys, on the one hand,

\[
\left.\partial_\nu A\right|_0
=\begin{pmatrix}1/4&0\\0&\lambda/4\end{pmatrix},
\]

and on the other hand the inherited common drift requires \(\partial_\nu A|_0=I/4\). Therefore

\[
\lambda=1.
\tag{28}
\]

This is a conditional use of the positive TBA result, rather than an appeal to symmetry alone. The projection and closure assumptions are substantive: the explicit hidden even mode in [the hydrodynamic note](hydrodynamic-route.md#failure-of-exact-two-moment-closure) prevents exact two-moment closure for arbitrary occupation perturbations. A parameter-dependent projection can also generate extra terms unless its variation is controlled. For the full vector-plus-scalar closure, the same common-drift argument selects the self-coupling but does not eliminate transverse modes or establish a scalar KPZ profile.

## Next analytic target

The most concrete remaining positive step is a boost Ward identity for the projected **full fluctuation generator**, beyond the equilibrium transformation now established in (26a). One should compute its derivative along the \(Q_3\)-biased family, track the bias dependence of the projection and discarded-mode memory, and determine whether the result equals the spatial-translation generator with coefficient \(1/4\). Equations (26)–(26a) supply the equilibrium transport part, together with the leading equilibrium kernel invariance above; equations (1), (8), (16), and (24) give exact microscopic constraints on any proposed answer. None currently determines the required stationary scaling function.
