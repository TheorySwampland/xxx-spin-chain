# A microscopic weak-field transfer bound

Date: 2026-10-29. Status: analytic microscopic comparison, not independently reviewed. No numerical computation was performed.

The zero-field correlation can be replaced by a connected correlation in the product state \(e^{2hM}\) along a sufficiently weak time-dependent field: \(h(t)^2t\to0\) is sufficient on the proposed \(t^{2/3}\) spatial scale. This follows from locality, spin-flip symmetry, and a uniform tracial fourth-moment bound for spin wave packets. It supplies a controlled regulator window, but not a finite-field hydrodynamic theorem.

The usual giant scaling \(h\asymp t^{-1/3}\) lies outside this guaranteed window. Improving the comparison to that scale requires additional dynamical information beyond finite-velocity locality.

## Microscopic quantity

Put \(q_x=2S_x^z=\sigma_x^z\). Let \(\omega_h\) be the infinite product state with one-site density

\[
\frac{e^{hq_x}}{2\cosh h}
=\frac12(I+m_hq_x),\qquad m_h=\tanh h.
\]

The dynamics remains that of the original XXX Hamiltonian. Since \(H\) conserves \(M=\sum_xS_x^z\), this product state is stationary. Define the connected correlation

\[
C_h^q(x,t)=\omega_h(\alpha_t(q_x)q_0)-m_h^2.
\]

At zero field, \(C_0^q=4C\) in the input's convention. At every fixed time, product-state factorization and locality make the connected spatial sum absolutely convergent.

For coefficients supported on an interval \(I\) of \(\ell\) sites, choose

\[
A=\sum_{x\in I}c_xq_x,\qquad \sum_x|c_x|^2=1.
\]

Its connected wave-packet covariance is

\[
B_h(A,t)=\omega_h(\alpha_t(A)A^\dagger)
-m_h^2\left|\sum_xc_x\right|^2.
\tag{1}
\]

Complex coefficients are allowed.

## Uniform fourth moment

Under the product trace \(\tau=\omega_0\), the commuting \(q_x\) are independent symmetric signs. Direct expansion gives

\[
\tau(|A|^4)
=2\left(\sum_x|c_x|^2\right)^2
+\left|\sum_xc_x^2\right|^2
-2\sum_x|c_x|^4
\leq3.
\tag{2}
\]

Consequently \(\|A\|_{4,\tau}\leq3^{1/4}\), independently of its support length. Trace-preserving dynamics has the same fourth norm. Hölder's inequality gives

\[
\|\alpha_t(A)A^\dagger\|_{2,\tau}
\leq\|\alpha_t(A)\|_{4,\tau}\|A\|_{4,\tau}
\leq\sqrt3.
\tag{3}
\]

This avoids the growing operator norm \(\|A\|\leq\sqrt\ell\) in the state-comparison term.

## Locality reduction

Let \(\Lambda\) contain \(I\) with a buffer of at least \(v|t|+r\) sites on either side, where \(v,\mu,C\) are fixed Lieb–Robinson constants. Write \(N=|\Lambda|\); one can take

\[
N\leq\ell+2\lceil v|t|+r\rceil+2.
\]

Let \(\mathbb E_\Lambda\) be the product-trace conditional expectation. Locality applied to the individual spins gives

\[
\|\alpha_t(A)-\mathbb E_\Lambda\alpha_t(A)\|
\leq C\|c\|_1e^{-\mu r}.
\]

Thus, with \(O_\Lambda=(\mathbb E_\Lambda\alpha_t(A))A^\dagger\),

\[
\|\alpha_t(A)A^\dagger-O_\Lambda\|
\leq C\ell e^{-\mu r}.
\tag{4}
\]

Conditional expectation is contractive in tracial Schatten norms, so the same Hölder argument gives

\[
\|O_\Lambda\|_{2,\tau}\leq\sqrt3.
\tag{5}
\]

The spin flip \(q_x\mapsto-q_x\) commutes with dynamics and conditional expectation. Hence \(O_\Lambda\) is spin-flip even, despite \(A\) being odd.

## Exact even-state comparison

The density of \(\omega_h|_\Lambda\) relative to normalized trace is

\[
D_h=\prod_{x\in\Lambda}(I+m_hq_x).
\]

Since \(O_\Lambda\) is even, its expectation under \(h\) equals that under \(D_{\rm ev}=(D_h+D_{-h})/2\). Product traces give exactly

\[
\tau(D_{\rm ev})=1,\qquad
\|D_{\rm ev}-I\|_{2,\tau}^2
=\frac{(1+m_h^2)^N+(1-m_h^2)^N}{2}-1.
\tag{6}
\]

Cauchy–Schwarz and (5), followed by the locality errors and the connected subtraction in (1), prove

\[
\boxed{
\begin{aligned}
|B_h(A,t)-B_0(A,t)|
\leq{}&
\sqrt3\left[
\frac{(1+m_h^2)^N+(1-m_h^2)^N}{2}-1
\right]^{1/2}\\
&+C\ell e^{-\mu r}+m_h^2\ell.
\end{aligned}
}
\tag{7}
\]

The constant in the locality term absorbs both states. This bound is microscopic and uniform over every normalized packet on the interval.

For \(Nm_h^2\leq1\), use \((1+m_h^2)^N\leq e^{Nm_h^2}\) and \((1-m_h^2)^N\leq e^{-Nm_h^2}\). The square bracket is at most \(\cosh(Nm_h^2)-1\), so

\[
|B_h-B_0|
\leq C Nm_h^2+C\ell e^{-\mu r}+m_h^2\ell.
\tag{8}
\]

The quadratic field dependence uses exact spin-flip symmetry. An unsymmetrized trace-distance estimate would lose one power of the small field.

## Transfer on the proposed spatial scale

Take a fixed compactly supported smooth packet \(g\), and let

\[
A_t[g]=t^{-1/3}\sum_xg(x/t^{2/3})q_x,
\]

normalized exactly in tracial \(L^2\). Its support length is \(O(t^{2/3})\). Choose \(r=O(\log(2+t))\) large enough that \(\ell e^{-\mu r}\to0\). Then \(N=O(t)\), and (7) gives

\[
\boxed{
h(t)^2t\longrightarrow0
\quad\Longrightarrow\quad
B_{h(t)}(A_t[g],t)-B_0(A_t[g],t)\longrightarrow0.
}
\tag{9}
\]

This also holds at rescaled times \(\tau t\), uniformly for \(\tau\) in a fixed compact interval, by taking one common locality cone.

To pass from packets to the original weak topology, define

\[
F_h(k,t)=\sum_xC_h^q(x,t)e^{-ikx}.
\]

The centered one-spin vectors in \(L^2(\omega_h)\) are orthogonal with squared norm \(1-m_h^2\), and stationary dynamics is unitary there. The same compression argument as at zero field gives

\[
|F_h(k,t)|\leq1-m_h^2\leq1.
\tag{10}
\]

Wave-packet covariance tests the multiplier against \(|\widehat g|^2/(2\pi)\). Squares of Fourier transforms of compact smooth packets approximate arbitrary nonnegative \(L^1\) weights, and (10) makes the approximation uniform in \(h,t\). Linear decomposition handles complex tests.

Therefore (9) implies, for every Schwartz \(\varphi\) and every fixed length factor \(a>0\),

\[
\boxed{
\sum_x\big[C_{h(t)}^q(x,t)-C_0^q(x,t)\big]
\varphi\!\left(\frac{x}{at^{2/3}}\right)
\longrightarrow0
\quad\text{if }h(t)=o(t^{-1/2}).
}
\tag{11}
\]

There is no assertion of convergence of unbounded spatial moments. Equation (11) compares the states in precisely the test-function topology of the conjecture.

## Resolvent version

Set the spatial Fourier scale to \(\varepsilon\), so the time scale is \(\varepsilon^{-3/2}\). Let \(h_\varepsilon\) be fixed within each Laplace integral and satisfy

\[
h_\varepsilon=o(\varepsilon^{3/4}).
\]

The packet comparison at every fixed rescaled time and (10) permit dominated Laplace integration. Hence, for all Schwartz \(\psi\) and \(z>0\),

\[
\boxed{
\int\psi(p)\varepsilon^{3/2}
\left[
R_{h_\varepsilon}(\varepsilon p,\varepsilon^{3/2}z)
-R_0(\varepsilon p,\varepsilon^{3/2}z)
\right]dp\longrightarrow0,
}
\tag{12}
\]

where \(R_h\) is the Laplace transform of the connected multiplier. A finite-field asymptotic established uniformly in this window would transfer to the original zero-field resolvent criterion.

## Relation to giant regularization

The standard critical giant prescription uses \(h\asymp t^{-1/3}\), for which \(h^2t\asymp t^{1/3}\) and (7) gives no vanishing comparison. This failure of the bound is not evidence that the correlations must differ; it is the limit of this locality-based argument.

In the notation of [the zero-field boundary](zero-field-boundary.md), with observation parameter \(\delta=t^{-1/3}\), the sufficient field window is \(h_{\rm phys}=o(\delta^{3/2})\). Its ratio \(\gamma=h_{\rm phys}/\delta\) tends to zero. The spin susceptibility then leaves every fixed giant-label compact set, exactly the boundary phenomenon established there.

A useful affirmative route is concrete: derive the finite-field nonlinear covariance with estimates uniform in a window such as (12), including the escaping spin/orientation sector, and apply this microscopic comparison. Alternatively, improve (7) using a genuinely subballistic dynamical localization estimate; ordinary finite-velocity locality alone does not give it. Neither step has been completed here, and the KPZ profile remains unidentified.
