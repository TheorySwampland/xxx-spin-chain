# A weak current form and its fundamental-spin correction

Date: 2026-10-29. Status: analytic comparison of a singular continuum tangent with exact microscopic current pairings, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

The singular continuum tangent

\[
K_\xi=-\frac{J_\xi}{2\xi^2}
=\frac1\xi\left.\partial_yN_{\xi,y}\right|_{y=0}
\tag{1}
\]

has finite weak limits against fixed positive-label carrier polynomials, although its ordinary moments diverge as \(\xi\downarrow0\). Its uncorrected weak form is \(4/3\) times the physical Pauli-current form. Retaining the fundamental spin-\(1/2\) Casimir supplies exactly the factor \(3/4\).

For a finite family of retained labels \((\eta_i,v_i)\), put

\[
D_i=\eta_i^2+v_i^2,\qquad
\mathbb V_b=\sum_iV_{i,b}\cdot\nabla_i,
\qquad V_i=\frac{\eta_iP_{N_i}+v_iR_{N_i}}{D_i}.
\]

The common-cut physical current form is the first-order differential operator

\[
\boxed{
\mathscr J_\alpha
=-\frac14\epsilon_{\alpha bc}[\mathbb V_b,\mathbb V_c]
=\sum_i\frac{
\eta_i v_iG_{i,\alpha}
-\frac12(\eta_i^2-v_i^2)R_{i,\alpha}}{D_i^2},
}
\tag{2}
\]

where \(G_{i,\alpha}=\nabla n_i^\alpha\cdot\nabla_i\) and
\(R_{i,\alpha}=(e_\alpha\times n_i)\cdot\nabla_i\).
For every fixed smooth common-cut carrier test \(F\),

\[
\boxed{
\lim_{\xi\downarrow0}\frac34\mathbb E[K_\xi^\alpha F]
=\mathbb E[\mathscr J_\alpha F]
=\lim_{\delta\downarrow0}
\delta^{-2}\tau\!\left(2j_x^\alpha\operatorname{Op}_\delta F\right).
}
\tag{3}
\]

The microscopic limit in (3) is proved for every fixed polynomial and any fixed ordering prescription; \(F\) uses the normalized giant carriers at the current cut. The smooth continuum statement follows from the same finite-dimensional moment argument. No replacement of the fundamental quantum spin by a sphere is made in the microscopic calculation.

This weak form is not a closed physical-time generator. In particular the exact rescaled current vanishes against every fixed smooth physical-spin packet polynomial, while it is nonzero against appropriate carrier functionals. Its packet norm diverges. These facts prevent an \(L^2\)-continuous identification of the current from the static Gaussian field alone.

## Coordinate and current convention

Use backward spatial coordinate \(u=-\delta^2x\), and let

\[
j_x=\boldsymbol S_x\times\boldsymbol S_{x+1},
\qquad
\delta_H\boldsymbol S_x=j_{x-1}-j_x,
\qquad\delta_H=i[H,\cdot].
\]

The physical Pauli field has current \(2j_x\). On time scale \(T=\delta^3t\), its current density is

\[
\mathcal K_\delta(u)=\frac{2j_x}{\delta^2}.
\tag{4}
\]

One-site shifts of the current anchor do not alter the weak spatial limits below. In this backward coordinate, the continuum initial continuity form has sign

\[
\partial_T\dot W=\partial_u\mathcal K.
\tag{5}
\]

Equation (5) specifies the initial generator pairing, not the existence of a limiting physical-time process.

## Exact microscopic pair kernel

For one finite auxiliary label, write

\[
a=s+\frac12,\quad c=s(s+1)=a^2-\frac14,
\quad\mathcal D=a^2+\lambda^2,
\quad r=1-\mathcal D^{-1}.
\]

The two-Pauli coefficient of the exact boundary recursion gives

\[
\boxed{
\tau(j_x^\alpha B_{a,\lambda;l}^\beta)
=\delta_{\alpha\beta}
\frac{c\lambda}{3\mathcal D^2}
r^{x-l}\mathbf1_{x\geq l}.
}
\tag{6}
\]

For the coefficient at \(x=l\), the antisymmetric tensor in the first gate contributes \(\lambda/\mathcal D\), and the one-Pauli trace of the next boundary contributes \(2c/(3\mathcal D)\). Contracting with \(j=(\sigma_x\times\sigma_{x+1})/4\) gives (6). The symmetric gate tensor has zero antisymmetric contraction. Tracing identity sites propagates the coefficient by \(r^{x-l}\). If \(x<l\), a current Pauli spin lies outside the boundary algebra and remains centered, giving zero.

Normalize \(n_i=B_i/a_i\), let \(\delta a_i\to\eta>0\), \(\delta\lambda_i\to v\), and put \(D=\eta^2+v^2\). With \(w=-\delta^2l\), equation (6) yields

\[
\boxed{
\lim_{\delta\downarrow0}
\tau(\mathcal K_\delta^\alpha(u)n_i^\beta(w))
=\delta_{\alpha\beta}\frac{2\eta v}{3D^2}
e^{-(w-u)/D}\mathbf1_{u<w}
}
\tag{7}
\]

at distinct macroscopic points and in weak spatial testing. The exact lattice formula retains the same-cut value.

Differentiating the limiting current kernel distributionally gives

\[
\boxed{
\frac{2\eta v}{3D^2}\delta_{\alpha\beta}
\left[
\frac1D e^{-(w-u)/D}\mathbf1_{u<w}
-\delta(u-w)
\right].
}
\tag{8}
\]

The negative contact has full weight. This agrees with the fundamental-spin specialization of the exact first-time matrix in [the boundary streaming calculation](boundary-streaming-matrix.md), including its contact.

## Singular giant-tangent pair kernel

The [stationary tangent](noise-transform-tangent.md) exists in \(L^p\), \(p<2\), so its pairing with a bounded retained carrier can be differentiated on the common-noise space. For the fast label \((\xi,y)\) and retained label \((\eta,v)\), let

\[
A=\xi\eta,\qquad B=\xi^2+\eta^2+v^2,
\qquad
L=\log\frac{B+2A}{B-2A}.
\]

Differentiating the exact mixed-angle mean at \(y=0\) gives

\[
b_\xi=\frac{v(BL-4A)}{6\xi A^2}
=\frac{8\eta v}{9D^2}+O(\xi^2).
\tag{9}
\]

Conditional expectation of a carrier at a later backward coordinate multiplies it by its rank-one exponential. Since \(\partial_y(\xi^2+y^2)|_0=0\), no derivative of the fast exponential remains. Thus, with \(s=u-w\),

\[
\boxed{
\mathbb E[K_\xi^\alpha(u)N_i^\beta(w)]
=\delta_{\alpha\beta}b_\xi
\begin{cases}
e^{s/D},&s\leq0,\\
e^{-s/\xi^2},&s\geq0.
\end{cases}
}
\tag{10}
\]

The finite-\(\xi\) kernel is continuous. Its fast positive-\(s\) branch has vanishing \(L^1\) mass, but its derivative contributes a finite contact. Therefore

\[
\mathbb E[K_\xi^\alpha(u)N_i^\beta(w)]
\longrightarrow
\delta_{\alpha\beta}\frac{8\eta v}{9D^2}
e^{-(w-u)/D}\mathbf1_{u<w}
\tag{11}
\]

in \(L^1(du)\), with error \(O(\xi^2)\), and

\[
\partial_u\mathbb E[K_\xi^\alpha(u)N_i^\beta(w)]
\Longrightarrow
\delta_{\alpha\beta}\frac{8\eta v}{9D^2}
\left[D^{-1}e^{-(w-u)/D}\mathbf1_{u<w}-\delta(u-w)\right].
\tag{12}
\]

Both the tail and contact in (12) are \(4/3\) times the microscopic physical-current result (8). Every expression vanishes when \(v=0\), so nonlinear tests are needed to probe zero-rapidity carrier families.

## Exact fundamental-spin normalization

At \(a=1\), \(\lambda=0\), the local unitary is a swap and the boundary spin is the physical spin itself:

\[
B_x=S_x.
\]

Its rapidity derivative is exactly

\[
\boxed{\left.\partial_\lambda B_x\right|_{a=1,\lambda=0}=2j_x.}
\tag{13}
\]

The derivative of the next boundary does not contribute: swapping any spin-\(1/2\) boundary algebra sends its spin to \(S_x\) independently of that algebra. The explicit local rapidity derivative is \(\sigma_x\times S_{x+1}=2j_x\).

Since \(y=\delta\lambda\) and \(\xi_\delta=\delta a=\delta\), (13) gives

\[
\xi_\delta^{-1}\partial_y(B_x/a)
=\frac{2j_x}{\delta^2}.
\tag{14}
\]

Thus the microscopic target of the rescaled rapidity tangent is unambiguous. The giant sphere has normalized Casimir one, whereas the fundamental spin retains \(s(s+1)/a^2=3/4\). The order of limits matters even for the finite weak kernels. Equations (7) and (11) identify the exact correction rather than assuming that \(\xi=\delta\) lies in the giant-spin limit.

## Microscopic polynomial current form

Take a fixed polynomial \(F\) of finitely many normalized positive-label carriers at the cut after the two current sites. Let \(\operatorname{Op}_\delta F\) use any fixed ordering. Trace those two fresh physical sites before the old carrier algebra.

Each current Pauli matrix must be supplied by at least one carrier increment. The leading term therefore has order \(\delta^2\). Its antisymmetric Pauli contraction is the difference between the two orders of the noise vector fields, giving

\[
\boxed{
\delta^{-2}\mathbb E_{\mathrm{fresh}}
\left[2j_x^\alpha\operatorname{Op}_\delta F\right]
=\operatorname{Op}_\delta(\mathscr J_\alpha F)+R_\delta.
}
\tag{15}
\]

For every fixed degree,

\[
\|R_\delta\|_2
\leq C_F\left[\delta+
\sum_{i,j,\beta,\gamma}
\|[n_i^\beta,n_j^\gamma]\|_2\right]
\longrightarrow0.
\tag{16}
\]

The additional quantum-ordering corrections cost one old carrier commutator, after the two required fresh increments have already supplied \(\delta^2\). Hence no unproved rate for the stationary commutator is needed. The joint classicality theorem supplies its convergence to zero.

For the noise fields \(V_{i,b}=(\eta_iG_{i,b}+v_iR_{i,b})/D_i\), the sphere identities

\[
[G_b,G_c]=\epsilon_{bc\alpha}R_\alpha,\quad
[R_b,R_c]=-\epsilon_{bc\alpha}R_\alpha,\quad
[G_b,R_c]=[R_b,G_c]=-\epsilon_{bc\alpha}G_\alpha
\]

evaluate the signed commutator in (15) as (2). Different labels have separate coordinates, so their vector fields commute with one another; no cross-label second derivative survives this antisymmetric combination. Taking the old carrier limit proves the microscopic equality in (3).

## Weak tangent form on a finite carrier cut

Here is a derivation of the same form from the singular continuum tangent. It uses the established \(L^p\) tangent, rather than pathwise analyticity in the label.

Set \(r=y/\xi\), let \(n\) be the additional fast carrier, and let \(M\) denote the retained family, with stationary law \(\mu\). Its generator is \(L=\frac12\sum_b\mathbb V_b^2\). The full stationary generator is

\[
\frac1{2\xi^2(1+r^2)}\Delta_n
+\frac1{\xi(1+r^2)}\sum_b(G_b+rR_b)\mathbb V_b+L.
\tag{17}
\]

The marginal law \(\mu\) does not depend on the fast label. Write

\[
S_\alpha(F)=\mathbb E[n_\alpha F(M)],
\quad
T_{\alpha b}(F)
=\mathbb E[(n_\alpha n_b-\delta_{\alpha b}/3)F(M)].
\]

Rank-one stationarity gives exactly

\[
\begin{aligned}
S_\alpha(F)={}&\frac{2\xi}{3}\mu(\mathbb V_\alpha F)
-\xi\sum_bT_{\alpha b}(\mathbb V_bF)\\
&+\xi r\epsilon_{\alpha b\gamma}
S_\gamma(\mathbb V_bF)
+\xi^2(1+r^2)S_\alpha(LF).
\end{aligned}
\tag{18}
\]

All nonzero fast harmonics have bounded moments, and their derivatives with respect to \(r\) at zero are bounded uniformly in \(\xi\): the fast tangent satisfies
\(\mathbb E|\partial_r n|=\mathbb E|\xi\partial_y n|=\pi/2\).
Applying stationarity to a fast harmonic of rank \(j\geq1\) and inverting its nonzero Laplace eigenvalue first gives \(O(\xi)\) bounds for both the moment and its \(r\)-derivative.

For rank two the bound improves to \(O(\xi^2)\). Its gradient-field derivative has only ranks one and three, and its rotation derivative has rank two; none has a uniform-sphere mean. Substituting the first \(O(\xi)\) bounds into its stationary equation gives the improvement, including its rapidity derivative. Only finitely many harmonics and derivatives of the fixed test are used.

Equation (18) then yields, at \(r=0\),

\[
S_\alpha(F)=\frac{2\xi}{3}\mu(\mathbb V_\alpha F)+O(\xi^3),
\]

\[
\left.\partial_rS_\alpha(F)\right|_0
=\frac{2\xi^2}{3}\epsilon_{\alpha b\gamma}
\mu(\mathbb V_\gamma\mathbb V_bF)+O(\xi^3).
\tag{19}
\]

Since \(K_\xi=\xi^{-2}\partial_r n|_0\), antisymmetrizing the last expression proves

\[
\boxed{
\lim_{\xi\downarrow0}\mathbb E[K_\xi^\alpha F]
=-\frac13\epsilon_{\alpha bc}
\mu([\mathbb V_b,\mathbb V_c]F)
=\frac43\mu(\mathscr J_\alpha F).
}
\tag{20}
\]

Thus the factor \(3/4\) matches the whole fixed common-cut polynomial algebra, rather than being a fitted pair normalization.

## Conditional current score and nonlinear example

For a fixed family of pairwise distinct positive labels, the [orientation refactorization](orientation-refactorization.md) gives a smooth strictly positive density \(\rho\) on the sphere product. Integration by parts represents the physical weak current form by the bounded score

\[
\mu(\mathscr J_\alpha F)=\mu(k_\alpha F),
\qquad
k_\alpha=-\rho^{-1}\operatorname{div}(\rho\mathscr J_\alpha).
\]

Writing \(a_i=\eta_i v_i/D_i^2\) and
\(b_i=-(\eta_i^2-v_i^2)/(2D_i^2)\), this is

\[
\boxed{
k_\alpha
=\sum_i\left[
2a_i n_i^\alpha-a_iG_{i,\alpha}\log\rho
-b_iR_{i,\alpha}\log\rho\right].
}
\tag{21}
\]

The fast-label density construction is regular as \((\xi,y)=(\xi,\xi r)\to(0,0)\): every fast–slow refactorization denominator tends to \(D_i>0\), uniformly on the compact sphere product. The map becomes the identity on the slow variables and its Jacobian tends to one. Its uniform parameter Taylor expansion strengthens (20) to smooth convergence of conditional means,

\[
\frac34\mathbb E[K_\xi\mid M]\longrightarrow k(M).
\tag{22}
\]

This is a finite-family conditional representative. It is not an assertion that the full microscopic current has a bounded classical limit.

For two distinct zero-rapidity labels, put \(z=N_1\cdot N_2\). The score becomes the explicit bounded nonlinear vector

\[
\boxed{
k=
\frac{2\eta_1\eta_2(\eta_1^{-2}-\eta_2^{-2})}
{\eta_1^2+\eta_2^2-2\eta_1\eta_2z}
(N_1\times N_2).
}
\tag{23}
\]

In particular,

\[
\boxed{
\mu[\mathscr J_\alpha(N_1\times N_2)_\beta]
=\delta_{\alpha\beta}\frac{m_{12}}3
(\eta_1^{-2}-\eta_2^{-2}).
}
\tag{24}
\]

The current form can therefore be nonzero on nonlinear carrier tests even when every retained rapidity is zero and all one-carrier current overlaps vanish.

## A separated carrier cut

Let \(P_t\) be the retained family's spatial Markov semigroup. For a test at one future cut \(w>u\), conditioning on the carrier state at \(u\) gives

\[
\boxed{
\lim_{\xi\downarrow0}
\mathbb E[K_\xi^\alpha(u)F(M_w)]
=\frac43\mu(\mathscr J_\alpha P_{w-u}F).
}
\tag{25}
\]

For \(u>w\), the exact conditional mean of the fast tangent instead gives

\[
\mathbb E[K_\xi^\alpha(u)F(M_w)]
=e^{-(u-w)/\xi^2}
\mathbb E[K_\xi^\alpha(w)F(M_w)],
\]

which vanishes away from the cut. Conditional-score bounds and spatial semigroup contraction give \(L^1(du)\) convergence of this kernel. Its derivative therefore has the full contact

\[
-\frac43\mu(\mathscr J_\alpha F)\delta(u-w),
\]

in addition to the regular future branch
\(-\frac43\mathbf1_{u<w}\mu(\mathscr J_\alpha L P_{w-u}F)\).
For a linear carrier test this is exactly (12).

Several future observations can similarly be collapsed by the slow Markov semigroup. These are continuum weak-tangent consequences. The direct microscopic polynomial matching proved in (15) is at a common cut; extending it to arbitrary separated spatial polynomial cylinders requires a differentiated transition-limit estimate and is not inferred solely from ordinary joint convergence.

## Smooth physical-spin cylinders

The limiting weak current has a different behavior on fixed smooth cylinders of the coarse physical spin noise. Let

\[
W_\delta(f)=\delta\sum_zf(-\delta^2z)\cdot\sigma_z,
\]

and let \(F\) be any fixed ordered polynomial in finitely many such packets. Then

\[
\boxed{
\big|\tau(2j_x^\alpha F)\big|\leq C_F\delta^4,
\qquad
\delta^{-2}\tau(2j_x^\alpha F)\longrightarrow0.
}
\tag{26}
\]

An exact two-site swap argument proves this without assuming commutativity of the packets. In each packet, replace its coefficients at \(x,x+1\) by their average. The resulting packet is swap-even, whereas \(j_x\) is swap-odd, so the all-even contribution has zero trace. A remaining swap-odd local factor has size
\(\delta[f_x-f_{x+1}]=O(\delta^3)\).
One local Pauli factor alone has zero trace against the two-Pauli current; a nonzero term needs another local packet factor of size \(O(\delta)\). Uniform outside-packet moments therefore give \(O(\delta^4)\), including every fixed noncommutative ordering.

Bounded Weyl cylinders have the same conclusion directly. For one smooth vector test \(f\),

\[
\begin{aligned}
\delta^{-2}\tau(2j_x^\alpha e^{iW_\delta(f)})
={}&-\frac12\operatorname{sinc}(\delta|f_x|)
\operatorname{sinc}(\delta|f_{x+1}|)
(f_x\times f_{x+1})^\alpha\\
&\times\prod_{z\ne x,x+1}\cos(\delta|f_z|),
\end{aligned}
\tag{27}
\]

which is \(O(\delta^2)\) by smoothness. Here \(\operatorname{sinc}z=\sin z/z\), with its continuous value at zero.

For a current packet

\[
\mathcal K_\delta^\alpha(g)
=2\sum_xg(-\delta^2x)j_x^\alpha,
\]

equation (26) implies vanishing pairings with those fixed spin cylinders. Its exact norm nevertheless diverges:

\[
\boxed{
\|\mathcal K_\delta^\alpha(g)\|_2^2
=\frac12\sum_xg(-\delta^2x)^2
\sim\frac1{2\delta^2}\int g^2.
}
\tag{28}
\]

This uses \(\tau(j_x^\alpha j_y^\alpha)=\delta_{xy}/8\).

The positive-label carriers are measurable nonlinear functionals of the same Gaussian input noise, as proved by the stationary construction. Their nonzero limits in (7) and (24) do not contradict (26): approximating a carrier by fixed smooth spin cylinders is not uniform after multiplication by the diverging current norm. No common \(L^2\)-continuous current functional can represent both classes of limits. The exact Weyl-cylinder result makes the failure visible on bounded tests as well.

## What the weak form establishes

The singular rapidity tangent has a computable one-sided spatial kernel and a finite weak form on every fixed positive carrier cut. The fundamental quantum Casimir changes its normalization by \(3/4\); after that correction, the form agrees with a direct two-site microscopic current calculation on all fixed common-cut polynomials. The bounded score (21) is a useful finite-family representation of this initial current form.

These statements do not supply current-process convergence, an \(L^2\) current field, or a closed limiting Hamiltonian generator. In particular the initial physical-time derivative and a limiting finite-time process cannot be interchanged on the basis of these static limits. The nonuniformity exposed by (26)–(28), the residual force outside fixed carrier projections, and the singular fundamental-spin boundary remain genuine dynamical requirements. Neither the pair agreement nor the polynomial weak form determines the stationary KPZ exponent or profile.
