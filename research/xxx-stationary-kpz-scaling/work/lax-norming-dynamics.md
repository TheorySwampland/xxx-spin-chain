# Time-sensitive Lax data and noise reconstruction

Date: 2026-10-29. Status: explicit norming-data evolution and controlled finite-interval reconstruction consequences of the fixed-positive-label temporal Lax equation; not independently reviewed outside this exploration. No numerical computation was performed.

The regularized positive-label dynamics acts explicitly on monodromy eigenlines, boundary amplitudes, and norming residues. Fixed-boundary zeros generally move; their velocity depends on norming data that are absent from the conserved trace. Transported boundary frames give a genuine isospectral formulation without imposing a periodic stationary carrier.

Full spatial monodromy paths reconstruct the physical noise exactly. This reconstruction retains the first matrix coefficient that the trace discards and recovers the regularized physical continuity equation from the temporal Lax identity. A single endpoint monodromy has a controlled inverse for a fixed polygonal regularization, but no Brownian endpoint inverse theorem is proved here.

The time parameter throughout is the established fixed-positive-label charge-flow time. Its singular small-label comparison with the fundamental XXX Hamiltonian remains separate.

## Temporal connection in cut variables

Fix the source size \(\xi>0\), and let \(\Omega_\tau=\Phi_\xi(\tau)\Omega\) be the stationary flow in [the regularized time-Lax note](regularized-time-lax.md). At one spatial cut, write

\[
W=\mathcal T_{\xi,0}^{-1}\Omega,
\qquad
n=N_{\xi,0}(W),\qquad m=N_{\xi,0}(\Omega).
\]

The exact centered tangent is

\[
\xi Z=\frac{n\times m}{1+n\cdot m},
\qquad
\mathfrak J_\xi(\Omega)=-\frac{2n\times m}{1+n\cdot m}.
\tag{1}
\]

Substitution into the temporal connection gives the simpler form

\[
\boxed{
B_{\xi,z}
=\frac{i[\xi(n+m)+z\,n\times m]\cdot\sigma}
{(z^2+\xi^2)(1+n\cdot m)},
\qquad z\notin\{0,i\xi,-i\xi\}.
}
\tag{2}
\]

Its poles have explicit rank-one geometry. Put

\[
P_n^+=\frac{I+n\cdot\sigma}{2},\qquad
P_m^+=\frac{I+m\cdot\sigma}{2},
\qquad
P=\frac{P_n^+P_m^+}{\operatorname{Tr}(P_n^+P_m^+)}.
\]

Then \(P^2=P\), \(\operatorname{Tr}P=1\), and

\[
\boxed{
B_{\xi,z}
=\frac{P-I/2}{z-i\xi}
-\frac{P^\dagger-I/2}{z+i\xi}.
}
\tag{3}
\]

The projector is generally oblique. To check the identity, define
\(a=(n+m)/(1+n\cdot m)\), \(b=(n\times m)/(1+n\cdot m)\). Then \(a\cdot b=0\), \(|a|^2-|b|^2=1\), and
\(P=[I+(a+ib)\cdot\sigma]/2\).

At a stationary cut, \(n,m\) are independent uniform orientations. Their antipodal singularity has probability zero, and the connection has finite moments precisely in the range needed here, \(L^p\), \(p<2\). The fixed eigenvalues of its residues do not bound their operator norms: the oblique projector retains the heavy-tailed cut geometry.

## Endpoint gauge and fractional time control

On a finite physical interval \([s,u]\), let

\[
M_\tau(z)=M_z^{\Omega_\tau}(u,s),\qquad
B_R=B_{\xi,z}(\Omega_\tau;u),\quad
B_L=B_{\xi,z}(\Omega_\tau;s).
\]

The established temporal Lax equation is

\[
\boxed{\partial_\tau M_\tau=B_RM_\tau-M_\tau B_L.}
\tag{4}
\]

It integrates to

\[
M_\tau=H_R(\tau)M_0H_L(\tau)^{-1},
\qquad \partial_\tau H_{R,L}=B_{R,L}H_{R,L}.
\tag{5}
\]

No endpoint equality has been imposed. In particular the finite-interval trace is not generally conserved:

\[
\boxed{\partial_\tau\operatorname{Tr}M
=\operatorname{Tr}[(B_R-B_L)M].}
\tag{6}
\]

For a compact spectral set away from the source poles, \(B\) has uniform fractional moments, while the stationary finite-interval cocycle and its inverse have all finite moments. Hölder and Cauchy estimates therefore give

\[
\mathbb E\int_0^{T_0}
\|\partial_\tau M_\tau\|_{C^1(K)}^q\,d\tau<\infty,
\qquad1<q<2.
\tag{7}
\]

Use a slightly larger compact set for the Cauchy estimate. The temporal gauge is analytic in the probe parameter because its ordinary differential equation has an integrable analytic coefficient. Thus the norming equations below describe actual locally absolutely continuous time paths, with local Hölder exponents below \(1/2\) after the indicated chart and zero localizations. They are not merely formal derivatives.

## Complete boundary scattering coordinate

Choose fixed determinant-one endpoint frames and write the monodromy and connection matrices in those frames as

\[
M=\begin{pmatrix}a&b\\c&d\end{pmatrix},
\qquad \det M=1,
\qquad m_R=\frac ca,\qquad m_L=\frac ba.
\]

On a zero-free patch of \(a\), these three spectral functions reconstruct the full matrix:

\[
\boxed{
M=
\begin{pmatrix}
a&a m_L\\
a m_R&a m_Rm_L+a^{-1}
\end{pmatrix}.
}
\tag{8}
\]

The amplitude \(a\) and two projective coordinates retain information absent from the trace or zero divisor. In particular, a zero divisor alone also omits the nonzero holomorphic factor of \(a\).

Writing the endpoint connections in the same frames, (4) gives

\[
\boxed{
\partial_\tau\log a
=(B_R)_{11}-(B_L)_{11}
+(B_R)_{12}m_R-(B_L)_{21}m_L,
}
\tag{9}
\]

\[
\boxed{
\begin{aligned}
\partial_\tau m_R={}&(B_R)_{21}
+[(B_R)_{22}-(B_R)_{11}]m_R
-(B_R)_{12}m_R^2-\frac{(B_L)_{21}}{a^2},\\
\partial_\tau m_L={}&-(B_L)_{12}
+[(B_L)_{11}-(B_L)_{22}]m_L
+(B_L)_{21}m_L^2+\frac{(B_R)_{12}}{a^2}.
\end{aligned}
}
\tag{10}
\]

These equations are closed pointwise in the full scattering triple once the two temporal boundary connections are supplied. They do not close on zero locations, or on the finite-interval monodromy alone with its exterior environment discarded.

Near the inverted spectral origin the normalized monodromy approaches \(I\), so fixed standard frames give \(a\to1\). Thus these coordinates are available on an actual random zero-free exterior neighborhood. No periodic carrier or full Baxter-root compactness is needed.

## Moving zero and norming residue

For fixed spinor probes define

\[
f(z,\tau)=v^\dagger M_\tau(z)u_0.
\]

Suppose \(z_j(\tau)\) is a simple zero, away from source poles and the boundary of the retained spectral domain. Define its two endpoint norming residues

\[
\mathcal N_R
=\left.\frac{M u_0v^\dagger}{\partial_z f}\right|_{z_j},
\qquad
\mathcal N_L
=\left.\frac{u_0v^\dagger M}{\partial_z f}\right|_{z_j}.
\tag{11}
\]

They have rank one, trace zero, and square zero. The implicit-zero derivative of (4) gives

\[
\boxed{
\dot z_j
=-\operatorname{Tr}(B_R\mathcal N_R)
+\operatorname{Tr}(B_L\mathcal N_L).
}
\tag{12}
\]

This is an explicit time-sensitive spectral equation. The norming residues are the missing numerator data; zero locations alone cannot determine the motion.

The formula is controlled locally until a collision or chart failure. Stop on a compact domain where \(|\partial_zf(z_j)|\) is bounded below. Then (7) and the implicit function theorem for absolutely continuous parameter paths give a \(W^{1,q}\) zero trajectory. There is no unconditional inverse-\(\partial_zf\) moment bound, so that localization must be retained.

An equivalent pole description is particularly simple if only the initial spinor is transported: \(u_\tau=H_Lu_0\). The terminal column \(\psi_\tau=M_\tau u_\tau\) then obeys \(\dot\psi=B_R\psi\). In a terminal chart, \(m=\psi_2/\psi_1\) satisfies

\[
\partial_\tau m=(B_R)_{21}
+[(B_R)_{22}-(B_R)_{11}]m-(B_R)_{12}m^2.
\]

At a simple pole,
\(m=r_j/(z-z_j)+m_{0,j}+\cdots\), this gives

\[
\boxed{
\dot z_j=-(B_R)_{12}(z_j)r_j,
\qquad
\dot r_j=[(B_R)_{22}-(B_R)_{11}]r_j
-2(B_R)_{12}r_jm_{0,j}
-(\partial_zB_R)_{12}r_j^2.
}
\tag{13}
\]

The regular part \(m_{0,j}\) remains necessary. Equation (13) therefore does not produce a finite closed soliton system from a list of poles and residues.

## Material boundary and eigenline transport

There is an isospectral formulation without a periodicity assumption. Transport both probes by

\[
u_\tau=H_Lu_0,\qquad
\ell_\tau=\ell_0H_R^{-1}.
\]

Then

\[
\boxed{\ell_\tau M_\tau u_\tau=\ell_0M_0u_0.}
\tag{14}
\]

Its zeros are fixed, while the corresponding norming residues evolve by endpoint conjugation:

\[
\mathcal N_{R,\tau}=H_R\mathcal N_{R,0}H_R^{-1},
\qquad
\mathcal N_{L,\tau}=H_L\mathcal N_{L,0}H_L^{-1}.
\tag{15}
\]

Equivalently, transport an endpoint identification \(J_\tau=H_LJ_0H_R^{-1}\). The glued monodromy obeys

\[
J_\tau M_\tau=H_L(J_0M_0)H_L^{-1}.
\tag{16}
\]

The moving identification in (16) must not be replaced by a fixed periodic boundary without further information.

For comparison, a simple eigenvalue \(\Lambda\) of the fixed-boundary \(M\), with spectral projector \(\Pi\), obeys

\[
\boxed{\partial_\tau\log\Lambda
=\operatorname{Tr}[\Pi(B_R-B_L)].}
\tag{17}
\]

Its eigenline also changes. Off the discriminant, the projector is
\(\Pi_\pm=(M-\Lambda_\mp I)/(\Lambda_\pm-\Lambda_\mp)\); differentiating this expression or (4) gives its controlled local evolution. Only if the endpoint connections agree does it reduce to the usual common conjugation \(\dot\Pi=[B,\Pi]\).

## Projective direction, norm, and angle

These matrix equations also give explicit real projective dynamics. If a nonzero spinor obeys \(\dot\psi=C\psi\), write

\[
C=(a+ib)\cdot\sigma,\qquad a,b\in\mathbb R^3,
\qquad N=-\frac{\psi^\dagger\sigma\psi}{\|\psi\|^2}.
\]

Then

\[
\boxed{
\dot N=-2P_Na-2R_Nb,
\qquad
\partial_\tau\log\|\psi\|=-a\cdot N,
\qquad
\dot\gamma=-b\cdot N,
}
\tag{18}
\]

where \(\gamma\) is the covariant spinor connection phase. With a transported initial probe, \(C=B_R\). With a fixed initial probe,

\[
C=B_R-MB_LM^{-1}.
\tag{19}
\]

The stationary cocycle moments and fractional moments of \(B\) make (18) a genuine \(W^{1,q}\) evolution at each fixed separated probe, \(q<2\). Thus the projective direction and radial/covariant phase are explicit time-sensitive data, in contrast with a conserved scalar trace in a compatible boundary frame.

## Reconstructing the physical noise from spatial data

For one fixed probe \(z\ne0\), the entire prefix path \(u\mapsto M_z(u,s)\) reconstructs the physical noise through its matrix logarithmic differential:

\[
\boxed{
d\Omega^\alpha(u)
=iz\operatorname{Tr}\left[\sigma^\alpha(d_uM_z)M_z^{-1}\right].
}
\tag{20}
\]

It can be read in either Itô or Stratonovich form: the Itô correction is scalar and disappears under the Pauli trace. At fixed time the right side is an adapted stochastic integral and is exactly the original noise. The intrinsic geometric version also follows directly from the spatial rough differential equation.

The same reconstruction is visible at the inverted spectral origin:

\[
\boxed{
\Omega^\alpha(u)-\Omega^\alpha(s)
=i\left.\partial_w
\operatorname{Tr}[\sigma^\alpha M_{1/w}(u,s)]\right|_{w=0}.
}
\tag{21}
\]

This first coefficient has an exact microscopic precursor: the normalized fundamental monodromy has coefficient
\(-i\varepsilon\sigma_a\cdot\sum_x\sigma_x/2\). Thus (21) retains the physical Pauli packet under the finite-chain monodromy limit; the physical spin field is \(d\Omega/2\).

A fixed deterministic initial spinor supplies another global chart-free reconstruction. For a probe \(z=y+i\eta\), \(\eta>0\), let \(N\) be its negative Bloch vector and \(r=\log\|M_zu_0\|\). Then

\[
dA=\frac{2|z|^2}{\eta}\,dr-\frac\eta{|z|^2}\,du,
\]

\[
\boxed{
d\Omega=(\eta P_N-yR_N)dN+N\,dA.
}
\tag{22}
\]

This is the established projective/radial reconstruction in the spatial Itô filtration. A temporally transported initial spinor can depend on the spatial future, so (22) must not be used in that filtration without an additional adaptedness argument; the actual prefix cocycle in (20) avoids this issue.

Expanding (2) at infinity gives

\[
B_{\xi,z}=\frac{i\xi Z\cdot\sigma}{z}+O(z^{-2})
=-\frac{i\mathfrak J_\xi\cdot\sigma}{2z}+O(z^{-2}).
\]

Taking the first coefficient of (4) therefore yields

\[
\boxed{
\partial_\tau[\Omega_\tau(u)-\Omega_\tau(s)]
=\mathfrak J_\xi(\Omega_\tau;u)-\mathfrak J_\xi(\Omega_\tau;s).
}
\tag{23}
\]

The temporal spectral equation thus reproduces the actual regularized continuity law. Trace data omit precisely this vector coefficient.

For example, the regularized physical packet covariance is a coefficient of the time-dependent matrix data:

\[
\begin{aligned}
&\mathbb E[(\Omega_\tau(u)-\Omega_\tau(s))^\alpha
(\Omega_0(v)-\Omega_0(r))^\beta]\\
&\quad=-\left.\partial_w\partial_{w'}
\mathbb E\left[
\operatorname{Tr}(\sigma^\alpha M_{1/w}^{\Omega_\tau}(u,s))
\operatorname{Tr}(\sigma^\beta M_{1/w'}^{\Omega_0}(v,r))
\right]\right|_{w=w'=0}.
\end{aligned}
\tag{24}
\]

Stationary cocycle moment bounds justify these derivatives. Equation (24) specifies a time-sensitive spectral observable for the two-point problem, but it does not evaluate that expectation.

## Finite-interval boundary information

The temporal connection has a useful finite-interval interpretation. At the source label, \(m(u)=N_{\xi,0}(\Omega;u)\) is the forward carrier of the input past, while \(n(u)=N_{\xi,0}(\mathcal T_{\xi,0}^{-1}\Omega;u)\) is reconstructed from the input future. At an interval's left and right ends, respectively, their external boundary orientations are independent uniform variables, independent of the interval's Brownian increments. The first propagates forward through the interval; the second propagates backward. Their cut values determine (2).

This is an exact stationary boundary augmentation, not a periodic carrier assumption. A finite interval's endpoint monodromy alone does not contain the two exterior time connections. Evolving the whole-line regularized flow retains that information.

The sequential-carrier/Ishimori representation supplies another path-level reconstruction. In centered coordinates with \(c=n\cdot m\), its geometric form is

\[
\boxed{
d\Omega=\xi\,dm
+\xi m\frac{c\,n\cdot dm-m\cdot dn}{1-c^2}.
}
\tag{25}
\]

The neighboring carrier paths and their spatial increments are needed; an individual carrier spin is not the physical noise. The [Ishimori–Hasimoto construction](ishimori-ablowitz-ladik.md) and its [Ablowitz–Ladik spectral representation](ablowitz-ladik-spectral-law.md) retain the corresponding frame and phase data in the transformation index. That additional integrable structure must be combined with (25), rather than identifying an Ablowitz–Ladik spin observable directly with \(\Omega\).

## Endpoint inverse and its limitation

Trace and discriminant data are noninjective even under Wiener law. The reversed inverse path

\[
\Omega^\leftarrow(u)=\Omega(T-u)-\Omega(T)
\]

is again Brownian and has \(M_z^\leftarrow(T)=M_z(T)^{-1}\). Since \(\det M=1\), its entire trace function is unchanged, while its endpoint displacement changes sign. Cyclic shifts of the increment interval also preserve Wiener law and conjugate the monodromy. Thus zero or trace data cannot reconstruct the physical path.

Full endpoint matrix data are stronger. For a fixed reduced polygonal path, put \(\gamma=-\Omega\) and evaluate \(z=i/(2r)\):

\[
M_r=e^{r\ell_m n_m\cdot\sigma}\cdots
e^{r\ell_1n_1\cdot\sigma}.
\]

After combining adjacent collinear pieces, let \(\eta_r\) be the unit Bloch direction of \(M_rM_r^\dagger\). If at least two nonparallel pieces remain,

\[
n_m=\lim_{r\to\infty}\eta_r,
\qquad
\ell_m=-\lim_{r\to\infty}\frac{\log|\eta_r-n_m|}{2r}.
\tag{26}
\]

In the last-direction basis, conjugation multiplies the leading diagonal entry by \(e^{2r\ell_m}\) while leaving the transverse entry unchanged, which proves the rate. Remove the last factor and repeat; the final single segment's length follows from \(r^{-1}\log\|M_r\|\). This is the spinor version of [Lyons–Xu's hyperbolic-development reconstruction, Theorem 4.1](https://arxiv.org/html/1507.00286v3). It recovers the ordered polygonal increments and, with a specified mesh, the parameterized polygon.

This inverse is not uniform as a Brownian mesh is refined. The segment lengths and turning-angle bounds deteriorate, and the peeling probes approach \(z=0\), outside the fixed spectral compacts on which cocycle convergence is controlled. No Brownian endpoint inverse follows from (26).

Canonical quadratic variation alone does not repair that gap for arbitrary geometric rough paths. A Brownian segment followed by its exact reverse has quadratic variation \(I\,du\) but identity endpoint monodromy for every \(z\). Such a retracing path is not Wiener-distributed, so this is not a counterexample to almost-sure Brownian injectivity. It shows why a deterministic reconstruction theorem for the entire quadratic-variation class would be false.

## Scope

The established time-sensitive data are the full boundary scattering triple, its projective and radial components, and the endpoint norming residues. Their equations follow from the actual fixed-\(\xi\) temporal gauge and have controlled fractional time regularity. With spatial prefix data they reconstruct the physical noise and its continuity law exactly.

Reconstruction from one Brownian endpoint spectral function, diagonal evolution of a complete stationary scattering transform, and the singular small-label physical-time comparison remain open. The conserved trace and its successful static Bethe matches do not by themselves determine the spin covariance in (24).
