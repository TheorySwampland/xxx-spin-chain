# The collective scalar-charge phase

Date: 2026-10-29. Status: analytic joint quantum-to-classical spatial limit and phase-law calculation, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

The canonical scalar transfer density has a joint continuum limit with the boundary orientations and the physical spin noise. For a label \((\xi_i,y_i)\), put

\[
D_i=\xi_i^2+y_i^2,\qquad
c_i=\frac{\xi_i^2}{D_i},\qquad
V_i(n)=\frac{\xi_iP_n+y_iR_n}{D_i},
\quad P_n=I-nn^{\mathsf T},\quad R_nv=v\times n.
\]

In the backward spatial coordinate, where a fresh physical spin is added on the left, the limiting charge phase is

\[
\boxed{
\mathcal Q_i(u)=c_i\int_0^uN_i(v)\cdot dW(v),
\qquad
dN_i=V_i(N_i)dW-\frac{N_i}{D_i}du.
}
\tag{1}
\]

The driver \(W\) is the same physical Pauli white noise for every label. The integral is Itô: the carrier immediately to the right of the fresh site is evaluated before the corresponding noise increment.

For one label, the normalized phase \(A_i=\mathcal Q_i/c_i\) is standard Brownian motion independent of its entire orientation path \(N_i\). Together they reconstruct the physical noise:

\[
\boxed{
dW=(\xi_iP_{N_i}-y_iR_{N_i})\,dN_i+N_i\,dA_i.
}
\tag{2}
\]

For distinct labels the phases have random cross brackets and are not jointly Gaussian. In fact their two-component endpoint law is non-Gaussian at every positive cell length, as shown by a strictly positive mixed third moment below. Thus the collective law contains more information than a Gaussian covariance matrix, even though every individual charge phase is Brownian.

These are equilibrium spatial limits. The microscopic commutator normalization suggests \(\mathcal Q_{\xi,y}/\xi\) as a rapidity Hamiltonian, but the required nonlocal Poisson-limit passage is not proved here. The fundamental \(a=1\) Hamiltonian boundary remains outside the fixed-positive-\(\xi\) limit.

## Exact density and scaled increment

The [boundary-spin embedding](boundary-spin-algebra.md) gives, with \(a=s+1/2\) and \(\mathcal D=a^2+\lambda^2\),

\[
q_{a,\lambda;x}
=\frac a{\mathcal D}\,\boldsymbol\sigma_x\cdot\boldsymbol B_{x+1}.
\tag{3}
\]

Take finitely many labels with

\[
\xi_{i,\delta}=\delta a_i\longrightarrow\xi_i>0,
\qquad y_{i,\delta}=\delta\lambda_i\longrightarrow y_i,
\qquad D_{i,\delta}=\xi_{i,\delta}^2+y_{i,\delta}^2.
\]

Writing \(n_i=B_i/a_i\), equation (3) becomes exactly

\[
q_{i,x}=c_{i,\delta}\,\boldsymbol\sigma_x\cdot\boldsymbol n_{i,x+1},
\qquad c_{i,\delta}=\frac{\xi_{i,\delta}^2}{D_{i,\delta}}.
\]

For a critical cell in backward coordinates, define

\[
\mathcal Q_{i,\delta}(u)
=\delta\sum_{x=-\lfloor u/\delta^2\rfloor}^{-1}q_{i,x}.
\tag{4}
\]

The fresh physical Pauli spin commutes with the old carrier algebra. In a finite train, the phase update is therefore

\[
\boxed{
\Delta\mathcal Q_{i,\delta}
=\delta c_{i,\delta}\sum_\alpha\sigma^\alpha n_i^\alpha,
\qquad\mathbb E_r\Delta\mathcal Q_{i,\delta}=0.
}
\tag{5}
\]

Here \(\mathbb E_r\) traces the fresh physical site. The phase increment is Hermitian and has operator norm \(O(\delta)\), uniformly over a fixed compact positive label set.

## Conditional quadratic variation

Use the exact orientation update from [the joint boundary law](joint-boundary-spin-law.md),

\[
n_i'{}^\beta=q_i n_i^\beta
+\delta\sum_\alpha\sigma^\alpha H_i^{\beta\alpha}(n_i),
\qquad q_i=1-\frac{\delta^2}{D_{i,\delta}}.
\]

The coefficient \(H_i\) is a bounded polynomial of degree at most two and converges to \(V_i\) in the commutative limit. The exact ordered conditional products are

\[
\boxed{
\begin{aligned}
\mathbb E_r[\Delta\mathcal Q_i\Delta\mathcal Q_j]
&=\delta^2c_{i,\delta}c_{j,\delta}
\sum_\alpha n_i^\alpha n_j^\alpha,\\
\mathbb E_r[\Delta W^\alpha\Delta\mathcal Q_j]
&=\delta^2c_{j,\delta}n_j^\alpha,\\
\mathbb E_r[\Delta n_i^\beta\Delta\mathcal Q_j]
&=\delta^2c_{j,\delta}
\sum_\alpha H_i^{\beta\alpha}n_j^\alpha.
\end{aligned}
}
\tag{6}
\]

For the same label, the spin Casimir gives the exact scalar variance

\[
\boxed{
\mathbb E_r[(\Delta\mathcal Q_i)^2]
=\delta^2c_{i,\delta}^2
\left(1-\frac1{4a_i^2}\right)I.
}
\tag{7}
\]

The same-label mixed contraction also displays the vanishing limiting orientation/phase bracket without assuming finite-spin commutativity:

\[
\sum_\alpha H_i^{\beta\alpha}n_i^\alpha
=\left[
\frac{\delta^2}{2\xi_{i,\delta}D_{i,\delta}}
-\frac{i y_{i,\delta}\delta}{\xi_{i,\delta}D_{i,\delta}}
\right]n_i^\beta.
\tag{8}
\]

Thus the ordered mixed product in (6) is \(O(\delta^3)\); its symmetric real part is \(O(\delta^4)\). In the classical coefficient this is the identity \(V_iN_i=0\).

## Classicality and the phase limit

The phase must be included in the quantum commutator estimates; its martingale variance alone is insufficient. Here is the relevant extension of the finite-train argument.

For \(C=[n_i^\beta,\mathcal Q_j]\), direct use of the two updates gives

\[
C'=q_iC+\delta^2c_j\sum_\alpha[H_i^{\beta\alpha},n_j^\alpha]
+\sum_\ell\sigma^\ell(\delta K_\ell+i\delta^2L_\ell),
\]

\[
K_\ell=[H_i^{\beta\ell},\mathcal Q_j]
+q_ic_j[n_i^\beta,n_j^\ell],
\qquad
L_\ell=c_j\epsilon_{\alpha\kappa\ell}
\{H_i^{\beta\alpha},n_j^\kappa\}.
\tag{9}
\]

The scalar part contains only controlled old commutators. The Pauli part is centered at the fresh site. Since the carrier coefficients are bounded, the summed squared commutator energy obeys

\[
E_{n\mathcal Q}(r+1)
\leq(1+C\delta^2)E_{n\mathcal Q}(r)
+C\delta^2E_{nn}(r)+C\delta^4.
\]

The established bound \(E_{nn}=O_T(\delta^2)\) therefore gives
\(E_{n\mathcal Q}=O_T(\delta^2)\) for \(r\leq T/\delta^2\).
The \(W\)-phase and phase-phase commutators have the same decomposition and conclusion. Freezing an earlier observable extends the estimate to distinct spatial positions.

Each phase increment is centered and has norm \(O(\delta)\). Expanding even powers and using tracial Hölder gives uniform moments of every fixed order on compact scaled intervals. Orthogonality of martingale differences and the fourth-power expansion give

\[
\tau\!\left[
(\mathcal Q_i(r+k)-\mathcal Q_i(r))^4
\right]\leq C_T(k\delta^2)^2.
\tag{10}
\]

The phases are not uniformly bounded in operator norm after summation, so the generator passage uses those moment bounds. For bounded Fourier tests in \((W,\mathcal Q)\), a Duhamel expansion handles the fact that the new phase coefficient need not commute with the old phase. The first-order conditional term vanishes, and second-order reorderings vanish by the commutator estimates. Polynomial tests follow by truncation and the uniform higher moments.

Writing \(p_i\) for the phase coordinate, the additional terms in the limiting generator are

\[
\boxed{
\sum_jc_jn_j\cdot\nabla_w\partial_{p_j}
+\sum_{i,j}c_j(V_in_j)\cdot\nabla_{n_i}\partial_{p_j}
+\frac12\sum_{i,j}c_ic_j(n_i\cdot n_j)
\partial_{p_i}\partial_{p_j}.
}
\tag{11}
\]

Together with the established generator of \((N_i,W)\), this is precisely the SDE (1). Its smooth bounded orientation coefficients give uniqueness for the augmented martingale problem. Hence all finite-train subsequences have the same classical joint limit, including all fixed mixed moments of orientations, physical noise, and phases.

Removing the remote auxiliary endpoint does not create an accumulating inverse power of \(\delta\). Phase errors are sums of centered fresh-site martingale differences, so their squared norm is the sum of their squared increment norms:

\[
\begin{aligned}
\|\mathcal Q_{i,\infty}-\mathcal Q_{i,\mathrm{finite}}\|_2^2
&=\delta^2c_{i,\delta}^2
\sum_r\sum_\alpha
\|n_{i,\infty}^\alpha(r)-n_{i,\mathrm{finite}}^\alpha(r)\|_2^2\\
&\leq C L e^{-cT_{\mathrm{buffer}}}
\end{aligned}
\tag{12}
\]

on an observation interval of scaled length \(L\). The uniform boundary-tail estimate was proved in the joint orientation note. Uniform higher moments extend (12) to fixed polynomial joint tests. Taking the continuum limit first and then sending the buffer to infinity proves (1) with the unique stationary orientation family.

## One carrier and its independent radial phase

Put

\[
A_i(u)=\frac{\mathcal Q_i(u)}{c_i}
=\int_0^uN_i\cdot dW.
\]

Its quadratic variation is \(u\), so it is Brownian in the common input filtration. A stronger statement follows from the joint generator. The cross covariance is \(V_iN_i=0\), and the marginal generator of \((N_i,A_i)\) is exactly

\[
\boxed{
\frac1{2D_i}\Delta_{S^2}+\frac12\partial_{a_i}^2.
}
\tag{13}
\]

The initial phase is zero and the initial orientation is stationary. Uniqueness of this product martingale problem proves independence of the entire two paths, including the initial orientation. The statement extends consistently to stationary two-sided orientation paths and phase increments.

For any deterministic square-integrable test \(f\), one charge functional

\[
\mathcal Q_i(f)=c_i\int f(u)\,dA_i(u)
\]

is therefore Gaussian with variance \(c_i^2\int f^2\), independent of its own orientation path.

The phase supplies the part of the physical noise omitted by that orientation. Since

\[
D_iV_i^{\mathsf T}V_i=P_{N_i},\qquad
V_i^{\mathsf T}N_i=0,
\]

the orientation equation gives

\[
\boxed{
dW=D_iV_i^{\mathsf T}dN_i+N_i\,dA_i
=(\xi_iP_{N_i}-y_iR_{N_i})dN_i+N_i\,dA_i.
}
\tag{14}
\]

Conversely, start with independent spherical Brownian motion of generator \(\Delta/(2D_i)\) and scalar Brownian motion. The right side of (14) has zero drift and quadratic variation \(I\,du\), hence defines standard three-dimensional Brownian motion. Substitution recovers the original carrier equation. This is an explicit nonlinear completion of one orientation path into the physical Gaussian spin field \(dW/2\).

## Collective phase law

Different phases retain the common-noise geometry:

\[
\boxed{
d\langle A_i,A_j\rangle=(N_i\cdot N_j)du,
\qquad
d\langle N_j,A_i\rangle=V_jN_i\,du.
}
\tag{15}
\]

For stationary orientations, let \(m_{ij}=\mathbb E[N_i\cdot N_j]\). Their phase covariance is

\[
\mathbb E[\mathcal Q_i(t)\mathcal Q_j(s)]
=c_ic_j(t\wedge s)m_{ij}.
\tag{16}
\]

The exact value of \(m_{ij}\) is the continuum mixed-charge kernel derived in the joint orientation note. Equation (16) does not make the vector of phases Gaussian: its instantaneous cross brackets in (15) are random.

A closed pair law gives a stronger endpoint test. For two distinct labels define

\[
z=N_i\cdot N_j,\quad
\alpha=\xi_i\xi_j,\quad
\beta=\xi_i^2+\xi_j^2+(y_i-y_j)^2>2\alpha,
\quad K=D_iD_j.
\]

The angle has drift and variance

\[
b(z)=\frac{\alpha(1+z^2)-\beta z}{K},\qquad
v(z)=\frac{(1-z^2)(\beta-2\alpha z)}K,
\]

with stationary density

\[
\rho(z)=\frac{\beta^2-4\alpha^2}{2(\beta-2\alpha z)^2},
\qquad-1<z<1.
\]

The additional cross variations are

\[
d\langle z,A_i\rangle=r_i(z)du,
\qquad r_i(z)=\frac{\xi_j}{D_j}(1-z^2),
\]

\[
d\langle z,A_j\rangle=r_j(z)du,
\qquad r_j(z)=\frac{\xi_i}{D_i}(1-z^2).
\]

Consequently the full two-phase law is specified by the three-variable generator

\[
\boxed{
b\partial_z+\frac v2\partial_z^2
+\frac12(\partial_{a_i}^2+\partial_{a_j}^2)
+z\partial_{a_i}\partial_{a_j}
+r_i\partial_z\partial_{a_i}
+r_j\partial_z\partial_{a_j}.
}
\tag{17}
\]

Let \(P_r\) be the angle semigroup. Itô's formula and the Markov property give the exact mixed third moment

\[
\boxed{
\mathbb E[A_i(T)^2A_j(T)]
=2\int_0^T(T-r)
\int_{-1}^1\rho(z)r_i(z)
(P_r\operatorname{id})'(z)\,dz\,dr>0
\qquad(T>0).
}
\tag{18}
\]

To see the formula, \(d\mathbb E[A_i^2A_j]/du=2\mathbb E[A_i z]\), and
\(\mathbb E[A_i(u)f(z_u)]
=\int_0^u\mathbb E_\rho[r_i(z)(P_r f)'(z)]dr\).
One-dimensional comparison makes \(P_r\operatorname{id}\) nondecreasing; its derivative approaches one as \(r\downarrow0\) on compact interior sets. Since \(r_i\rho>0\) in the interior, the last integral is strictly positive for every \(T>0\). In particular its small-cell expansion is

\[
\mathbb E[A_i(T)^2A_j(T)]
=\frac{\xi_j}{D_j}\mathbb E(1-z^2)T^2+O(T^3).
\]

A centered Gaussian endpoint vector has zero mixed third moments. Equation (18) therefore proves non-Gaussianity for every positive cell length, even though both marginals are exactly Brownian.

Conditioning on all orientation paths does not produce a Gaussian mixture with covariance (15). Any two distinct orientation paths reconstruct \(W\) by [the physical-noise reconstruction](orientation-noise-reconstruction.md), and hence determine every phase. Given those paths, the conditional phase law is a point mass. The independent Brownian statement applies to one phase and its own carrier path alone.

## An additional long-cell limit

There is a distinct Gaussian limit after averaging over a long spatial cell. The stationary orientation family is ergodic, so

\[
\frac1T\langle A_i,A_j\rangle_{Tu}
=\frac1T\int_0^{Tu}N_i\cdot N_j\,dv
\longrightarrow u\,m_{ij}.
\]

The brackets are bounded and the phase vector is a continuous martingale. The martingale functional central limit theorem therefore gives

\[
\boxed{T^{-1/2}\mathcal Q(T\,\cdot)
\Longrightarrow\hbox{Brownian vector with covariance }
(c_ic_jm_{ij})_{ij}.}
\tag{19}
\]

This follows by applying the scalar martingale limit to every linear combination and using the bracket bounds for tightness. It is an additional large-spatial-cell limit of the already constructed continuum theory. It does not replace the non-Gaussian finite-cell law (17), or assert any Hamiltonian-time scaling.

## Phase under its own noise transformation

For the output \(Y=W-2\xi_i(N_i-N_i(0))\) in [the Burke transformation](orientation-noise-transform.md), forward Itô integration in the input-and-carrier filtration gives

\[
\int_0^uN_i\cdot dY
=A_i(u)+\frac{2\xi_i}{D_i}u.
\tag{20}
\]

This is not an Itô integral in the smaller output-noise filtration, where the carrier is not adapted. The Stratonovich expression has the invariant geometric form

\[
\boxed{
\int N_i\cdot\circ dY
=\int N_i\cdot\circ dW
=A_i+\frac{\xi_i}{D_i}u.
}
\tag{21}
\]

Indeed \(N_i\cdot\circ dN_i=0\), while the input and output cross-variation traces are \(2\xi_i/D_i\) and \(-2\xi_i/D_i\). In the legitimate reversed output filtration,

\[
\widehat N_v=N_i(T-v),\qquad
\widehat Y_v=Y_T-Y_{T-v},
\]

the radial Itô phase is exactly

\[
\boxed{
\int_0^u\widehat N_v\cdot d\widehat Y_v
=A_i(T)-A_i(T-u).
}
\tag{22}
\]

The right-endpoint quadratic-covariation correction cancels the forward drift in (20). Thus the phase is consistent with the inverse transformation and its reversal of rapidity, without treating an anticipative integral as ordinary forward Itô noise.

## Controlled local Poisson bracket

The ordinary classical limit can be strengthened to a Poisson limit for fixed polynomial cylinders of the physical spin packets. For vector test functions \(f,g\), put

\[
W_\delta(f)=\delta\sum_x f(\delta^2x)\cdot\boldsymbol\sigma_x.
\]

The Pauli algebra gives the exact relation

\[
\boxed{
\frac{[W_\delta(f),W_\delta(g)]}{i\delta}
=2W_\delta(f\times g).
}
\tag{23}
\]

Let \(\operatorname{Op}_\delta\) be a fixed ordering prescription for a polynomial cylinder. Leibniz expansion, followed by reordering using (23), gives

\[
\left\|
\frac{[\operatorname{Op}_\delta F,\operatorname{Op}_\delta G]}{i\delta}
-\operatorname{Op}_\delta\{F,G\}
\right\|_p=O_{F,G,p}(\delta),
\qquad1\leq p<\infty,
\tag{24}
\]

where the classical bracket is the Leibniz extension of

\[
\{W^\alpha(f),W^\beta(g)\}
=2\epsilon_{\alpha\beta\gamma}W^\gamma(fg).
\]

Uniform packet moments control every fixed-degree reordering remainder. Thus (24) also yields mixed-moment bracket convergence with any fixed polynomial test. For the physical spin field \(M=W/2\), the bracket is
\(\{M^\alpha(f),M^\beta(g)\}
=\epsilon_{\alpha\beta\gamma}M^\gamma(fg)\).

This proof concerns fixed polynomial cylinders in the physical packets. The phase contains a stationary nonlocal carrier functional, so ordinary joint convergence in (1) does not automatically extend (24) to a phase argument.

## Rapidity Hamiltonian normalization and boundary gap

The microscopic density satisfies \(q_a=a\,x_s\), where \(x_s\) is the density of \(X_s\). Hence for a cell,

\[
\mathcal Q_\delta=\delta\sum_x q_{a,x}
=\delta a\sum_x x_{s,x}.
\]

For the full extensive charge, write \(\mathcal Q_{\delta,\mathrm{tot}}=\delta aX_s\). Its local commutator is interpreted in the same sense as the exact rapidity derivation. Put \(\xi_\delta=\delta a\) and
\(\{A,B\}_\delta=[A,B]/(i\delta)\).
The exact global rapidity identity
\(\partial_\lambda\theta(A)=-i[X_s,\theta(A)]\), with \(y=\delta\lambda\), becomes

\[
\boxed{
\partial_y\theta(A)
=\left\{\frac{\mathcal Q_{\delta,\mathrm{tot}}}{\xi_\delta},\theta(A)\right\}_\delta.
}
\tag{25}
\]

This fixes the candidate continuum charge Hamiltonian as

\[
\boxed{
\frac{\mathcal Q_{\xi,y}}\xi
=\frac\xi{\xi^2+y^2}\int N\cdot dW,
}
\tag{26}
\]

with the Hamiltonian in the first bracket slot. Under the convention \(X_HF=\{F,H\}\), the Hamiltonian has the opposite sign.

Equation (25) uses the full extensive conserved charge. Replacing it by a finite-cell phase requires control of cutoff boundary terms. More importantly, the commutator estimates proving classicality in (9) vanish at order \(\delta\); they do not identify those commutators after division by \(\delta\). Therefore (26) is a correctly normalized candidate, not an established Hamiltonian representation of the continuum rapidity derivation. The [stationary tangent calculation](noise-transform-tangent.md) also shows why an \(L^2\) Hamiltonian-vector-field argument cannot simply be assumed.

The fundamental Hamiltonian boundary gives a concrete static nonuniformity. At \(a=1\), \(\lambda=0\), one has \(X_{1/2}(0)=2H\), and the finite-cell phase is \(2\delta H\). Its limiting variance is

\[
\operatorname{Var}(2\delta H_I)\longrightarrow\frac34|I|,
\]

using \(\tau(h_x^2)=3/16\) and orthogonality of distinct bonds. The giant zero-rapidity phase instead has variance \(|I|\). The difference is exactly the radius factor \(1-1/(4a^2)\) retained in (7). Thus \(\xi_\delta=\delta\) keeps a finite quantum correction and is outside the fixed-positive-\(\xi\) sphere limit, even before a physical-time comparison.

The result supplies a full finite-label equilibrium charge law and an independent radial completion of each orientation. A controlled nonlocal Poisson limit, the fundamental-spin boundary, and uniform matching to Hamiltonian time remain separate requirements for a dynamical application.
