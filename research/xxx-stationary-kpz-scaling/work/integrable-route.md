# Integrable route

Date: 2026-10-29. Scope: the fixed Hamiltonian, tracial state, order of limits, and Schwartz-test conjecture in [the input](../input/98-xxx-stationary-kpz-scaling.md). This is an exploration note, not an independent review. No numerical computation was performed.

## Result

The permutation form of the XXX interaction gives an exact stochastic kernel for a single pair of measurement times, but this kernel does not obey the Markov semigroup law. It therefore does not transfer a classical exclusion-process scaling theorem to the requested quantum correlation. The Bethe-ansatz route has a separate, explicit singularity: taking the zero-field limit at any fixed string cutoff loses the entire static susceptibility. A microscopic profile derivation must control an unbounded string sector before taking the hydrodynamic limit.

Neither observation disproves the KPZ conjecture. They isolate failures of two tempting short derivations and identify a concrete resummation problem.

The 2026-11-15 [high-temperature determinant route](high-temperature-determinant-route.md) adds a distinct direct generating-function object from Sakai's quantum-transfer-matrix representation. Its auxiliary dressing kernel is explicitly rational at the isotropic infinite-temperature endpoint, and [the source calculation](rational-determinant-source.md) extracts the spin Hessian at every integration order as bordered determinants or rooted forests. The coefficient algebra is exact; the inherited contour/Trotter limits and collective long-time resummation remain separate obligations.

## Exact permutation representation

On a finite periodic chain with $L\geq3$, let $P_{x,x+1}$ exchange the two local spin factors. Since the triplet and singlet eigenvalues of $\mathbf S_x\cdot\mathbf S_{x+1}$ are $1/4$ and $-3/4$, respectively,

\[
h_{x,x+1}=\frac12P_{x,x+1}-\frac14 I.
\]

Thus, with one term per bond,

\[
H_L=\frac12\sum_xP_{x,x+1}-\frac L4I,
\qquad
G_L=\frac12\sum_x(P_{x,x+1}-I)=H_L-\frac L4I.
\]

In the computational spin basis, $G_L$ is the generator of symmetric nearest-neighbor spin exchange with rate $1/2$. Its off-diagonal entries are nonnegative and its column sums vanish. This algebraic observation is exact. The positive stochastic semigroup is $e^{tG_L}$, whereas the quantum propagator is $e^{-itH_L}$. An analytic continuation of a matrix exponential does not turn the quantum two-point function into a stochastic two-point function.

To make the distinction explicit, label a basis configuration by $\eta\in\{-1,1\}^L$, so that $S_x^z|\eta\rangle=\eta_x|\eta\rangle/2$. Put

\[
U_t=e^{-itH_L},\qquad
K_t(\eta,\xi)=|\langle\eta|U_t|\xi\rangle|^2.
\]

Insertion of two resolutions of the identity gives the exact identity

\[
4C_L(x,t)=2^{-L}\sum_{\eta,\xi}
\eta_x\xi_0K_t(\eta,\xi).
\tag{1}
\]

Unitarity makes $K_t$ doubly stochastic; magnetization conservation makes it block diagonal by total magnetization. Since $H_L$ is real symmetric in this basis, $K_t(\eta,\xi)=K_t(\xi,\eta)$. Equation (1) is a classical joint distribution for outcomes at two measurement times, initially sampled from the uniform state. It does not provide a classical Markov process consistent at all times.

For one isolated bond,

\[
U_t=e^{it/4}\left(\cos(t/2)I-i\sin(t/2)P\right).
\]

On the two configurations $\uparrow\downarrow,\downarrow\uparrow$, the swap probability is $p(t)=\sin^2(t/2)$. The corresponding stochastic matrix has nontrivial eigenvalue $1-2p(t)=\cos t$. The semigroup identity would require

\[
\cos(t+s)=\cos t\cos s,
\]

which is false. For example, $K_\pi$ swaps these states with certainty, whereas $K_{\pi/2}^2$ is the uniform mixing matrix. More generally, $K'_0=0$ for every finite quantum Hamiltonian in this basis, even though $K_t\neq I$ at later times; a differentiable nonconstant stochastic semigroup cannot have zero generator.

This also explains the failure of a naive one-particle random-walk closure. The quantum continuity equation is

\[
\frac d{dt}S_x^z(t)=j_{x-1}(t)-j_x(t),
\qquad
j_x=S_x^xS_{x+1}^y-S_x^yS_{x+1}^x.
\]

The first commutator already leaves the linear span of single-site spin operators. An exclusion-process self-duality argument based on closure of the density sector is consequently unavailable for this unitary dynamics. Integrating out the additional operator sector can produce memory; proving its scaling behavior is a new dynamical problem.

Equation (1) does not prove $C_L(x,t)\geq0$: the product $\eta_x\xi_0$ takes both signs. Positivity of the configuration transition kernel and positivity of a connected spin correlation are different statements.

## Exact spectral starting point

Choose a simultaneous energy and translation eigenbasis, with translation convention $TS_x^zT^{-1}=S_{x+1}^z$, $T|m\rangle=e^{ip_m}|m\rangle$. Then

\[
C_L(x,t)=2^{-L}\sum_{m,n}
e^{it(E_m-E_n)+ix(p_m-p_n)}
|\langle m|S_0^z|n\rangle|^2.
\tag{2}
\]

This finite-dimensional identity includes all magnetization sectors, as required by the input. At infinite temperature the trace has no low-energy restriction. Ground-state spinon expansions or a fixed finite number of excitations above the ground state cannot be inserted into (2) as a representation of this trace.

The natural target for an integrable calculation is the momentum-frequency window

\[
q=O(t^{-2/3}),\qquad \omega=O(t^{-1}),
\qquad \omega=O(|q|^{3/2}).
\]

The frequency statement identifies the part of an oscillatory spectral integral expected to survive; it is not a sharp support claim. An exact form-factor representation still needs estimates that justify its thermodynamic limit, resum the relevant thermal excitations, and control the resulting oscillatory long-time limit.

There are appropriate algebraic starting points. [Göhmann, Karbach, Klümper, Kozlowski and Suzuki, arXiv:1708.04062](https://arxiv.org/abs/1708.04062) develop dynamical thermal form-factor expansions using a quantum transfer matrix. [Göhmann, Kozlowski and Minin, arXiv:2307.13789](https://arxiv.org/abs/2307.13789) extend this construction to arbitrary local operators; their fully explicit worked-out regime is the antiferromagnetic massive chain at zero temperature. Neither result, as stated in these sources, supplies the infinite-temperature isotropic scaling asymptotics required here. [Kitanine and Kulkarni, arXiv:2105.10244v4](https://arxiv.org/abs/2105.10244v4) treat thermodynamic form factors with complex roots for low-lying excited states. That regime does not cover the full tracial sum in (2).

## Singular zero-field string limit

The following uses standard thermodynamic Bethe-ansatz identities. Their use here is a diagnostic of a prospective Bethe calculation, not a proof of the dynamical scaling conjecture.

Introduce a dimensionless regulator $h>0$ through the product state

\[
\rho_{L,h}=\frac{e^{2h\sum_xS_x^z}}{(2\cosh h)^L}.
\]

Its magnetization and static connected susceptibility are obtained directly without Bethe ansatz:

\[
m(h)=\frac12\tanh h,\qquad
\chi(h)=\frac1L\operatorname{Var}_{\rho_{L,h}}\!\left(\sum_xS_x^z\right)
=\frac{1}{4\cosh^2h}.
\tag{3}
\]

The infinite-temperature string filling and dressed magnetization, in the same $2h$ convention, are

\[
\vartheta_s(h)=\left[\frac{\sinh h}{\sinh((s+1)h)}\right]^2,
\qquad
m_s^{\rm dr}(h)=\frac12\partial_h\log\!\left(\vartheta_s(h)^{-1}-1\right).
\tag{4}
\]

In particular, at each fixed $s$,

\[
\vartheta_s(0)=\frac1{(s+1)^2},\qquad
m_s^{\rm dr}(h)=\frac{(s+1)^2}{3}h+O_s(h^3).
\tag{5}
\]

The occupation and dressed-spin formulas and their large-string implications are given in [Ilievski, De Nardis, Medenjak and Prosen, arXiv:1806.03288v3, equation (9)–(12) and supplement](https://arxiv.org/html/1806.03288v3). Their divergent transport lower bound does not determine a dynamical exponent or a profile.

To see the nonuniformity explicitly, expand $\sinh((s+1)h)/\sinh h=(s+1)[1+(((s+1)^2-1)/6)h^2+O_s(h^4)]$. Subtracting one after squaring yields

\[
\log(\vartheta_s^{-1}-1)
=\log[s(s+2)]+\frac{(s+1)^2}{3}h^2+O_s(h^4),
\]

which proves (5) algebraically from (4).

For $h>0$, the thermodynamic susceptibility formula reads

\[
\chi(h)=\sum_{s\geq1}\int d\lambda\,
\rho_s(\lambda;h)[1-\vartheta_s(h)]
[m_s^{\rm dr}(h)]^2.
\tag{6}
\]

For every fixed finite string cutoff $S$, its partial sum is $O_S(h^2)$, since the fixed-species integrated density remains finite as $h\to0$. Consequently,

\[
\lim_{S\to\infty}\lim_{h\downarrow0}
\sum_{s=1}^S\int d\lambda\,
\rho_s(1-\vartheta_s)(m_s^{\rm dr})^2=0,
\]

whereas, by (3) and (6),

\[
\lim_{h\downarrow0}\sum_{s\geq1}\int d\lambda\,
\rho_s(1-\vartheta_s)(m_s^{\rm dr})^2=\frac14.
\tag{7}
\]

Thus finite-species truncation fails already for the equilibrium normalization, before any long-time approximation is introduced. This is an obstruction to a truncation strategy, not a contradiction within TBA: the missing weight is in the singular large-string sector. A dynamical method organized differently could resum this sector implicitly.

## Giant-string scale

[Gopalakrishnan and Vasseur, arXiv:1812.02701v2, equation (7)–(10)](https://arxiv.org/html/1812.02701v2) use a kinetic closure with $v_s^{\rm eff}=O(s^{-1})$. The diffusion sum has an asymptotically constant contribution per string; cutting it off at $s_*(t)$ gives $D(t)\sim s_*(t)$. Matching the ballistic travel distance $t/s_*$ to the spreading length $\sqrt{D(t)t}$ gives $s_*\sim t^{1/3}$ and a length $t^{2/3}$. This matching uses a physical assumption about background spin fluctuations, rather than a microscopic long-time error bound.

In the distinct small-field scaling, [De Nardis, Gopalakrishnan, Ilievski and Vasseur, arXiv:2003.13708v2, equation (7)–(8)](https://arxiv.org/html/2003.13708v2) hold $sh$ and $\lambda h$ fixed and obtain the classical Landau–Lifshitz soliton scattering kernel. Their kinetic calculation estimates the KPZ scale using the presumed profile variance; it explicitly does not derive the scaling function.

Combining these scaling variables suggests the prospective dynamical limit

\[
s=t^{1/3}\sigma,\qquad
\lambda=t^{1/3}u,\qquad
x=t^{2/3}X.
\tag{8}
\]

This is a research direction, not an established limit theorem. It asks for collective thermal fluctuations of a continuum of giant strings, including their mutual scattering and the normalization (7). A calculation of a single string trajectory, or of the coefficient of $D(h)\sim h^{-1}$, leaves the required shape undetermined.

## Next target

A useful next step would be an explicit finite-temperature isotropic form-factor or resolvent representation with an error estimate uniform in the sector (8). The error must remain negligible after pairing with every Schwartz test at $x/t^{2/3}$, with one fixed scale $a$. Alternatively, a controlled continuum soliton-gas limit could replace that representation, but its two-point profile would then still need to be identified with the specified Prähofer–Spohn function.

The current note establishes the finite-volume identities and the noncommuting-limit diagnostic above. It does not establish this uniform resummation, exclude persistent logarithmic corrections, or determine the truth value of the conjecture.

## Equilibrium projection residual

The two-field system in [the hydrodynamic note](hydrodynamic-route.md) has nonlinear currents $j_m=m\phi$ and $j_\phi=(m^2+\lambda\phi^2)/2$. Its Gaussian stationary measure constrains the relative coefficients of $m\phi$ and $m^2$, but leaves $\lambda$ free. Can equilibrium TBA close the remaining gap? The following calculation gives a specific negative answer for exact finite-mode closure, without deciding the infrared relevance of the omitted modes.

Use susceptibility-normalized giant-string fluctuation coordinates $\eta(\xi,u;x)$ around a frozen equilibrium background. Their static covariance has the form

\[
\langle\eta(a;x)\eta(b;y)\rangle
=\delta(a-b)\delta(x-y),\qquad a=(\xi,u),
\]

with any positive susceptibility weight absorbed into the definitions of $\eta$ and $f$. This is the normal-mode covariance of thermodynamic fluctuation theory. The giant-string linear convection equation and the moments used below are those underlying the closure in [De Nardis–Gopalakrishnan–Vasseur, arXiv:2212.03696v5, equation (4), (6), and (7)](https://arxiv.org/html/2212.03696v5). The subsequent projection argument is a derivation within that framework; it is not a microscopic fluctuation theorem.

Let $v=v(\xi,u)$ be the rescaled equilibrium velocity, odd in $u$, and $f=f(\xi,u)$ the even magnetization weight. Define

\[
Q_n(x)=\int d\xi\,du\,f(\xi,u)v(\xi,u)^n\eta(\xi,u;x),
\qquad
M_r=\int d\xi\,du\,f(\xi,u)^2v(\xi,u)^r.
\tag{9}
\]

Assume the moments in use are finite. One may first impose a symmetric compact cutoff in $(\xi,u)$; removing it requires moment control. Parity gives $M_{2r+1}=0$, but it does not relate the even $M_{2r}$. With frozen $h>0$, the linearized convection equation gives the full hierarchy

\[
\partial_t Q_n+h\partial_xQ_{n+1}=0.
\tag{10}
\]

The covariance per unit length is $\langle Q_nQ_m\rangle=M_{n+m}$. Hence the best static linear approximation of $Q_2$ by $Q_0$ is

\[
c_*=\frac{M_2}{M_0},\qquad
\min_c\langle(Q_2-cQ_0)^2\rangle
=M_4-\frac{M_2^2}{M_0}.
\tag{11}
\]

The right side is $M_0$ times the variance of $v^2$ under the probability weight $f^2\,d\xi\,du/M_0$. It is strictly positive whenever $v^2$ is nonconstant on that support. The thermal giant-string velocity is a smooth odd, nonzero function of rapidity, and its fluctuation weight is supported on a continuum. Thus a regular cutoff covering two distinct speed magnitudes already gives a strictly positive residual. The closure $Q_2\propto Q_0$ cannot be an identity of all equilibrium fluctuations. Divergence of the unregularized moments would obstruct this projection rather than make the identity valid.

More generally, a finite linear relation among the $Q_n$ would imply

\[
0=\left\langle\left(\sum_{n=0}^Nc_nQ_n\right)^2\right\rangle
=\int f^2\left|\sum_{n=0}^Nc_nv^n\right|^2\,d\xi\,du.
\tag{12}
\]

A nonzero polynomial cannot vanish on an interval of velocities. Therefore the hierarchy has infinitely many independent modes whenever the velocity distribution has continuous support. Its even and odd sectors alternate under convection; each sector remains infinite dimensional. Parity labels a sector, not a single mode.

## Memory of the omitted velocity moment

The residual in (11) can be retained explicitly. In the weighted Hilbert space with measure $d\mu=f^2d\xi\,du$, let $V$ multiply a function by $v$, and set

\[
e_0=\frac1{\sqrt{M_0}},\qquad
e_1=\frac{v}{\sqrt{M_2}},\qquad
b=\sqrt{\frac{M_2}{M_0}}.
\]

Let $P$ project onto $\operatorname{span}\{e_0,e_1\}$ and $\mathsf Q=1-P$. The only coupling from this two-dimensional space to its complement is

\[
\mathsf QVe_0=0,\qquad
r:=\mathsf QVe_1
=\frac{v^2-M_2/M_0}{\sqrt{M_2}},
\]

\[
\|r\|^2=\frac{M_4}{M_2}-\frac{M_2}{M_0}>0.
\tag{13}
\]

For the frozen linear hierarchy, Fourier-Laplace transformation and a Schur complement give the exact two-dimensional resolvent

\[
\left[P(z+ikhV)^{-1}P\right]^{-1}
=
\begin{pmatrix}
z & ikhb\\
ikhb & z+(kh)^2\mathfrak M(kh,z)
\end{pmatrix},
\]

\[
\mathfrak M(kh,z)
=\bigl(r,(z+ikh\mathsf QV\mathsf Q)^{-1}r\bigr).
\tag{14}
\]

The plus sign follows from the two factors of $i$ in the off-diagonal blocks. The omitted even moment supplies a frequency-dependent self-energy in the odd field. Replacing it by zero is exactly the two-moment truncation in this linear calculation; replacing it by a constant local coefficient is another closure.

The scaling makes the difficulty sharper. Take

\[
k=\varepsilon p,\qquad
h=\varepsilon^{1/2}h_0,\qquad
z=\varepsilon^{3/2}z_0.
\]

Then, with the giant-string measure and velocity held fixed,

\[
(kh)^2\mathfrak M(kh,z)
=\varepsilon^{3/2}p^2h_0^2
\bigl(r,(z_0+iph_0\mathsf QV\mathsf Q)^{-1}r\bigr).
\tag{15}
\]

This has the same scaling order as $z$. There is no separation of scales in this frozen hierarchy that suppresses the residual automatically. Equation (15) does not prove that its contribution survives the nonlinear stochastic limit of the quantum chain. It identifies the estimate an elimination argument must provide, and explains why static orthogonality alone is insufficient.

## Missing current derivative

Equilibrium TBA can, in principle, compute the moments $M_r$ and the projection coefficient $c_*$. It does not select $\lambda=1$ through the static closure above. The coefficient $\lambda$ is the Hessian of the effective velocity-field current in the velocity-field direction, after the other fields have been treated. If a conserved density $\phi$ and its current could be defined microscopically, the bare local-equilibrium version would require

\[
\lambda_{\rm bare}
=\left.\frac{\partial^2 j_\phi}{\partial\phi^2}\right|_{m=\phi=0}
\]

in the normalization of the hydrodynamic note. This is a current derivative, not a susceptibility. In a finite family of commuting conserved charges, with $\rho_{\boldsymbol\beta}\propto e^{\sum_i\beta_iQ_i}$, current derivatives in chemical-potential coordinates involve connected current-charge correlations,

\[
\partial_{\beta_i}\langle J_\phi\rangle
=\langle J_\phi Q_i\rangle_c,\qquad
\partial_{\beta_i}\partial_{\beta_j}\langle J_\phi\rangle
=\langle J_\phi Q_iQ_j\rangle_c.
\tag{16}
\]

Converting to density coordinates also uses the inverse susceptibility matrix and its derivative. Neither the static susceptibility nor a Gaussian fluctuation law fixes (16). Here $\phi$ is introduced as a state-dependent weighted velocity moment of infinitely many conserved modes, and an exact microscopic conserved density/current pair with the required limiting normalization has not been constructed. Differentiating its weights and dressed velocities also couples to the omitted hierarchy. Even a well-defined bare Hessian would not establish its infrared value after these modes are integrated out.

A route that avoids constructing $\phi$ can instead target the exact scalar projected-current memory already derived in [the memory note](memory-route.md):

\[
\mathcal K(k,z)
=\lim_{L\to\infty}
\bigl(J_k,Q_k(z-iQ_k\mathcal LQ_k)^{-1}Q_kJ_k\bigr).
\tag{17}
\]

The smallest unresolved scalar object for that route is its joint limit

\[
\varepsilon^{1/2}\mathcal K(\varepsilon p,\varepsilon^{3/2}z).
\]

Computing the equilibrium norm of $J_k$, a zero-momentum transport coefficient, or the static residual norm (13) does not determine this function of $p$ and $z$. The follow-up therefore produces a concrete hierarchy and memory barrier, while leaving a credible resummation target. It establishes neither $\lambda=1$ nor a competing microscopic profile.
