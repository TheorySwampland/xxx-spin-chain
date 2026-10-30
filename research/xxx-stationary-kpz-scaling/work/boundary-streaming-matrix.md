# The mixed boundary-spin streaming matrix

Date: 2026-10-29. Status: exact mixed first-time covariance and controlled giant-spin limit, with finite-family projection analysis; not independently reviewed outside this exploration. No numerical computation was performed.

The first physical-time moment of the giant boundary family is an explicit Hermitian matrix form. Its static covariance is nonorthogonal in the auxiliary label, and its streaming matrix contains a genuine label-mixing term even at zero spatial momentum. After a known spatial filter, the form is an affine Hermitian pencil in momentum with a strictly positive, momentum-independent metric. Two-label projected normal modes can be diagonalized explicitly.

This determines the orthogonal projection of the microscopic Liouvillian onto every fixed finite carrier family. It does not close that subspace under time evolution. The force remaining outside any such fixed finite projection retains the larger second-frequency moment already found for one carrier.

## Convention

For a finite set of auxiliary labels write

\[
a_i=s_i+\frac12,\qquad
\mathcal D_i=a_i^2+\lambda_i^2,\qquad
r_i=1-\mathcal D_i^{-1},
\]

\[
\kappa_{ij}=\kappa_{a_i a_j}(\lambda_i-\lambda_j),
\qquad
\chi_{ij}=\frac{\kappa_{ij}}3.
\tag{1}
\]

The kernel is the exact mixed-spin kernel in [the Racah calculation](mixed-spin-kernel.md). Spin rotation invariance gives
\(\tau(B_{i,x}^\alpha B_{j,x}^\beta)=\delta_{\alpha\beta}\chi_{ij}\).

The physical generator is

\[
\delta=i[H,\cdot]=i\mathcal L,
\]

where \(\mathcal L\) is self-adjoint in the tracial operator Hilbert space. For one fixed component, use the spatial Fourier convention

\[
C_{ij}^{B}(k)
=\sum_{x\in\mathbb Z}e^{-ikx}\tau(B_{i,x}^\alpha B_{j,0}^\alpha),
\]

\[
A_{ij}^{B}(k)
=\sum_xe^{-ikx}\tau(\delta B_{i,x}^\alpha B_{j,0}^\alpha),
\qquad
H_{ij}^{B}(k)=iA_{ij}^{B}(k).
\tag{2}
\]

Thus \(C^B\) is a Hermitian Gram matrix, \(A^B\) is anti-Hermitian, and \(H^B\) is the Hermitian first-frequency form \((B_i,\mathcal L B_j)_k\). The sign is fixed by differentiating the first, conjugate-linear Hilbert-space argument. All spatial series below converge absolutely at fixed finite labels.

## Exact off-site first derivative

The [boundary-spin time law](boundary-spin-time-law.md) gives

\[
\mathbb E_x\delta B_{i,x}^\alpha
=-\frac{\lambda_i}{\mathcal D_i^2}B_{i,x+1}^\alpha,
\tag{3}
\]

where the physical spin immediately to the left is also traced when applying this identity against a right-tail observable. The physical-bond contribution vanishes by centering of that left spin.

For \(x<y\), the exact mixed spatial covariance is

\[
\tau(B_{i,x}^\alpha B_{j,y}^\beta)
=\delta_{\alpha\beta}\chi_{ij}r_i^{y-x}.
\tag{4}
\]

Apply (3) against \(B_{j,y}\), or use tracial antisymmetry of \(\delta\) for the other ordering. The result is

\[
\boxed{
\tau(\delta B_{i,x}^\alpha B_{j,0}^\beta)
=\delta_{\alpha\beta}\chi_{ij}
\begin{cases}
\displaystyle\frac{\lambda_j}{\mathcal D_j^2}r_j^{x-1},&x\geq1,\\[5pt]
\displaystyle-\frac{\lambda_i}{\mathcal D_i^2}r_i^{-x-1},&x\leq-1.
\end{cases}
}
\tag{5}
\]

The ordering of the two rates is important. A derivative at a point on the left is propagated through that left carrier's auxiliary channel.

## Exact same-site contact

The missing contact is also elementary finite-gate algebra:

\[
\boxed{
\tau(\delta B_{i,x}^\alpha B_{j,x}^\beta)
=\delta_{\alpha\beta}\chi_{ij}
\frac{\lambda_i-\lambda_j}{\mathcal D_i\mathcal D_j}.
}
\tag{6}
\]

Here is a derivation that does not require mixed auxiliary algebras to commute. At the next boundary put

\[
T_i^{\alpha\beta}
=c_i\delta_{\alpha\beta}-\frac12\{B_i^\alpha,B_i^\beta\},
\qquad
E_i^{\alpha\beta}=\epsilon_{\alpha\beta\gamma}B_i^\gamma,
\qquad c_i=a_i^2-\frac14.
\]

The exact gate recursion is

\[
B_{i,x}^\alpha
=r_iB_i^\alpha
+\frac1{\mathcal D_i}\sum_\beta\sigma_x^\beta
(T_i^{\alpha\beta}+\lambda_iE_i^{\alpha\beta}).
\tag{7}
\]

The internal time derivative is minus one half of its gate rapidity derivative, with the tail variables held fixed:

\[
I_{i,x}^\alpha
=-\frac{\lambda_i}{\mathcal D_i^2}B_i^\alpha
+\sum_\beta\sigma_x^\beta
\left[
\frac{\lambda_i}{\mathcal D_i^2}T_i^{\alpha\beta}
+\frac{\lambda_i^2-a_i^2}{2\mathcal D_i^2}E_i^{\alpha\beta}
\right].
\tag{8}
\]

The physical-bond part of \(\delta B_{i,x}\) has zero overlap with \(B_{j,x}\), because it contains the independent centered physical spin at \(x-1\).

The symmetric/antisymmetric tensor contractions vanish after summing both indices, and rotation invariance makes every fixed row one third of that sum. Also

\[
\sum_{\alpha,\beta}\tau(E_i^{\alpha\beta}E_j^{\alpha\beta})
=2\kappa_{ij}.
\]

Expanding the invariant covariance \(\tau(\boldsymbol B_{i,x}\cdot\boldsymbol B_{j,x})=\kappa_{ij}\) using (7) therefore gives

\[
\boxed{
\sum_{\alpha,\beta}\tau(T_i^{\alpha\beta}T_j^{\alpha\beta})
=(\mathcal D_i+\mathcal D_j-1-2\lambda_i\lambda_j)\kappa_{ij}.
}
\tag{9}
\]

Pair (8) with (7), trace the physical Pauli matrices, and use (9). The fixed-component overlap is

\[
\frac{\kappa_{ij}}{3\mathcal D_i^2\mathcal D_j}
\left[
-\lambda_i(\mathcal D_j-1)
+\lambda_i(\mathcal D_i+\mathcal D_j-1-2\lambda_i\lambda_j)
+(\lambda_i^2-a_i^2)\lambda_j
\right].
\]

The bracket equals \(\mathcal D_i(\lambda_i-\lambda_j)\), proving (6). This also displays the required antisymmetry under exchange of the labels.

## Exact Fourier form

Summing (4)–(6) gives

\[
\boxed{
C_{ij}^{B}(k)
=\chi_{ij}
\left[
\frac1{1-r_i e^{ik}}
+\frac1{1-r_j e^{-ik}}-1
\right],
}
\tag{10}
\]

\[
\boxed{
A_{ij}^{B}(k)
=\chi_{ij}\left[
\frac{\lambda_i-\lambda_j}{\mathcal D_i\mathcal D_j}
+\frac{\lambda_j e^{-ik}}{\mathcal D_j^2(1-r_j e^{-ik})}
-\frac{\lambda_i e^{ik}}{\mathcal D_i^2(1-r_i e^{ik})}
\right].
}
\tag{11}
\]

These are exact finite-spin formulas. They obey \(A_{ji}^{B}(k)^*=-A_{ij}^{B}(k)\), so \(H^B=iA^B\) is Hermitian. On the diagonal they reduce to

\[
H_{ii}^{B}(k)
=\frac{2\lambda_i}{2\mathcal D_i-1}\sin k\ C_{ii}^{B}(k),
\tag{12}
\]

which recovers the one-carrier initial velocity.

If every retained rapidity is zero, (11) makes the entire mixed first-frequency matrix vanish exactly at every momentum. In that case projecting the force onto another finite collection of zero-rapidity boundary carriers removes no force component.

For normalized carriers \(n_i=B_i/a_i\), divide each matrix entry by \(a_i a_j\). If
\(M_{ij}^{(\varepsilon)}=\kappa_{ij}/(3a_i a_j)\), \(R=\operatorname{diag}(r_i)\), and \(F_k=\operatorname{diag}(1-r_i e^{ik})^{-1}\), the static formula has the useful factorization

\[
C^n(k)=F_k\bigl(M^{(\varepsilon)}-RM^{(\varepsilon)}R\bigr)F_k^\dagger.
\tag{13}
\]

The middle matrix is the covariance of the exact one-step centered spatial increment, so its positivity does not have to be inferred from an entrywise expression.

## Giant-spin scaling

Take a finite family with

\[
\varepsilon a_i\to\xi_i>0,\qquad
\varepsilon\lambda_i\to y_i,
\qquad
k=\varepsilon^2p,
\qquad T=\varepsilon^3t.
\tag{14}
\]

The physical spatial coordinate here is \(X=\varepsilon^2x\), increasing to the right. It is the negative of the forward stochastic coordinate in the common-noise orientation SDE.

Define the continuum label data

\[
D_i=\xi_i^2+y_i^2,\qquad v_i=\frac{y_i}{D_i},
\qquad
M_{ij}=\frac13m_{ij},
\tag{15}
\]

where \(m_{ij}=\mathbb E(N_i\cdot N_j)\) is the explicit same-cut overlap from [the joint spatial law](joint-boundary-spin-law.md). For distinct labels, with

\[
A_{ij}=\xi_i\xi_j,\qquad
B_{ij}=\xi_i^2+\xi_j^2+(y_i-y_j)^2,
\]

it is

\[
m_{ij}
=\frac{B_{ij}}{2A_{ij}}
-\frac{B_{ij}^2-4A_{ij}^2}{8A_{ij}^2}
\log\frac{B_{ij}+2A_{ij}}{B_{ij}-2A_{ij}},
\qquad m_{ii}=1.
\tag{16}
\]

The static and first-frequency scaling limits are

\[
\boxed{
\varepsilon^2C^n(\varepsilon^2p)\longrightarrow C(p),
\qquad
\varepsilon^{-1}H^n(\varepsilon^2p)\longrightarrow H(p),
}
\tag{17}
\]

\[
\boxed{
C_{ij}(p)
=M_{ij}\left[
\frac{D_i}{1-ipD_i}+\frac{D_j}{1+ipD_j}
\right],
}
\tag{18}
\]

\[
\boxed{
H_{ij}(p)
=iM_{ij}\left[
\frac{v_j}{1+ipD_j}-\frac{v_i}{1-ipD_i}
\right].
}
\tag{19}
\]

These limits follow directly from (10)–(11) and the already proved limit \(M^{(\varepsilon)}\to M\). The normalized contact in (6) is of order \(\varepsilon^3\). Its contribution to \(\varepsilon^{-1}H^n\) is therefore of order \(\varepsilon^2\) and disappears from the spatial Fourier form. No interchange with a nonzero physical-time limit is used.

At separated macroscopic points, the associated initial derivative is

\[
\left.\partial_T
\tau(n_{i,\lfloor X/\varepsilon^2\rfloor}(\varepsilon^{-3}T)n_{j,0})
\right|_{T=0}
\longrightarrow M_{ij}
\begin{cases}
\displaystyle\frac{y_j}{D_j^2}e^{-X/D_j},&X>0,\\[5pt]
\displaystyle-\frac{y_i}{D_i^2}e^{X/D_i},&X<0.
\end{cases}
\tag{20}
\]

The value at the single point \(X=0\) is instead determined by (6), and does not affect (19). The finite-spin formulas are the appropriate way to retain that contact.

## Fixed metric and affine Hermitian pencil

Let \(D=\operatorname{diag}(D_i)\), \(V=\operatorname{diag}(v_i)\), and

\[
\mathcal A_p=(I-ipD)^{-1},\qquad
G=DM+MD.
\]

Equations (18)–(19) become

\[
\boxed{
C(p)=\mathcal A_pG\mathcal A_p^\dagger,
}
\tag{21}
\]

\[
\boxed{
H(p)=\mathcal A_p\mathcal H(p)\mathcal A_p^\dagger,
\qquad
\mathcal H(p)=i(MV-VM)+p(DMV+VMD).
}
\tag{22}
\]

Thus the known spatial filter removes all resolvent denominators and leaves a momentum-independent metric and an affine Hermitian pencil.

At zero momentum,

\[
\boxed{H_{ij}(0)=iM_{ij}(v_j-v_i).}
\tag{23}
\]

This term is absent from a diagonal velocity assignment. A diagonal operator with entries \(v_i\) is self-adjoint in the nonorthogonal carrier metric only when the relevant off-diagonal covariances vanish or the velocities agree. Here \(m_{ij}>0\) for every finite pair of distinct positive-\(\xi\) labels, so generic velocity differences require mixing.

Conversely, if every retained label has the same \(v_i=v\), then the exact limiting identity is

\[
\boxed{H(p)=pv\,C(p).}
\tag{24}
\]

This identifies the precise special case in which the projected first moment is a scalar drift. It remains a statement about the projection, not invariance of the carrier subspace.

## Strict positivity of the finite-family metric

Although a general Jordan product of two positive matrices need not be positive, the specific \(G=DM+MD\) has a direct noise-Gram representation. In the stationary common-noise orientation law, put

\[
Q_i=\xi_iP_{N_i}+y_iR_{N_i}.
\]

Stationarity of \(\mathbb E(N_i^\alpha N_j^\alpha)\) in the spatial SDE gives

\[
\boxed{
G_{ij}=\frac13\mathbb E\operatorname{tr}(Q_iQ_j^{\mathsf T}).
}
\tag{25}
\]

In fact \(G\) is strictly positive for every finite set of pairwise distinct labels. This follows constructively from [orientation refactorization](orientation-refactorization.md). At a cut, the carriers of the successive inputs

\[
N_1(W),\quad N_2(\mathcal T_1W),\quad
N_3(\mathcal T_2\mathcal T_1W),\quad\ldots
\]

are independent and uniform. The companion two-sphere map dresses each later carrier while retaining the current first carrier. Iterating it is a smooth triangular diffeomorphism from the original same-input family \((N_i(W))\) to these independent sequential carriers. Its inverse undresses the later carriers using the product-cut refactorization map. Distinct labels bound all denominators away from zero.

The original finite-family invariant law therefore has a smooth strictly positive density on the entire sphere product. A useful uniform lower bound on that density is

\[
\boxed{
m_*=
\prod_{i<j}
\frac{(\xi_i-\xi_j)^2+(y_i-y_j)^2}
{(\xi_i+\xi_j)^2+(y_i-y_j)^2}>0.
}
\tag{26}
\]

Indeed the conditional angle transformation at one dressing step is
\(w=(Bz-2A)/(B-2Az)\), with Jacobian
\((B^2-4A^2)/(B-2Az)^2\geq(B-2A)/(B+2A)\). Axial rotation equivariance makes this the sphere-area Jacobian at fixed first carrier. The triangular construction uses each pair once, so these lower bounds multiply.

For a complex coefficient vector \(f\), the scalar, symmetric traceless, and skew parts of \(Q_i\) are Frobenius-orthogonal. Hence

\[
\begin{aligned}
f^*Gf={}&\frac49\left|\sum_i f_i\xi_i\right|^2\\
&+\frac13\mathbb E\left\|
\sum_i f_i\xi_i\left(N_iN_i^{\mathsf T}-\frac I3\right)
\right\|_F^2
+\frac23\mathbb E\left|\sum_i f_i y_iN_i\right|^2.
\end{aligned}
\tag{27}
\]

Comparing the last two expectations with independent uniform orientations using (26) gives the explicit bound

\[
\boxed{
G\succeq\frac49\xi\xi^{\mathsf T}
+m_*\operatorname{diag}\left(
\frac{2\xi_i^2}{9}+\frac{2y_i^2}{3}\right)\succ0.
}
\tag{28}
\]

Thus whitening and finite-family projection are justified. The bound deteriorates near coincident labels and is not a uniform estimate for a continuum or growing number of auxiliary labels.

## Projected normal mode

For each fixed momentum, the projected first-frequency operator is the generalized Hermitian problem

\[
\boxed{H(p)u=\omega C(p)u.}
\tag{29}
\]

By (21)–(22), it is equivalent to

\[
\mathcal H(p)v=\omega Gv,
\qquad v=\mathcal A_p^\dagger u.
\]

All frequencies are therefore the real eigenvalues of the ordinary Hermitian matrix

\[
\boxed{
\Omega(p)=G^{-1/2}
\bigl[i(MV-VM)+p(DMV+VMD)\bigr]G^{-1/2}.
}
\tag{30}
\]

This gives the normal-mode decomposition for every fixed finite carrier family. Equivalently, multiplying the \(i\)-th momentum-fiber carrier by \(1+ipD_i\) gives a basis with Gram matrix \(G\); its orthonormal combinations are supplied by (30).

For two labels the eigenvalues are explicit. Put

\[
a=D_1,\quad b=D_2,\quad c=m_{12},\quad
\Delta=4ab-c^2(a+b)^2>0,
\quad \Delta v=v_2-v_1,
\]

\[
v_*=
\frac{v_1+v_2}{2}
-\frac{c^2(a^2-b^2)\Delta v}{2\Delta}.
\]

Then

\[
\boxed{
\omega_\pm(p)
=pv_*
\pm\frac{|\Delta v|}{\Delta}
\sqrt{4a^2b^2(1-c^2)p^2+c^2\Delta}.
}
\tag{31}
\]

For verification, these are the two roots of

\[
4ab(pv_1-\omega)(pv_2-\omega)
-c^2\left(
[p(av_2+bv_1)-(a+b)\omega]^2+(\Delta v)^2
\right)=0.
\tag{32}
\]

In particular,

\[
\boxed{\omega_\pm(0)=\pm\frac{c|v_2-v_1|}{\sqrt\Delta}.}
\tag{33}
\]

A signed eigenbasis at zero momentum is

\[
u_\sigma=
\begin{pmatrix}
-c(a+b)+i\sigma\sqrt\Delta\\2a
\end{pmatrix},
\qquad
\omega_\sigma=\frac{\sigma c(v_2-v_1)}{\sqrt\Delta},
\quad \sigma=\pm1.
\tag{34}
\]

Its squared \(C(0)\)-norm is \(4a\Delta/3\). These conjugate modes mix the two labels. The nonzero values in (33) are eigenvalues of the projected first moment; they do not establish a gap or a pole in the full microscopic spectral measure.

## Exact residual-force projection

The projection can be made before taking the limit. Work in a fixed momentum fiber, or use a nonnegative momentum average if a literal fiber representative is not chosen. Let

\[
\Psi_{i,\varepsilon}=\varepsilon\,n_i(\varepsilon^2p),
\qquad
\mathscr L_\varepsilon=\varepsilon^{-3}\mathcal L.
\]

Their Gram and first-frequency matrices are

\[
\mathsf C_\varepsilon=\varepsilon^2C^n(\varepsilon^2p)\to C(p),
\qquad
\mathsf H_\varepsilon=\varepsilon^{-1}H^n(\varepsilon^2p)\to H(p).
\tag{35}
\]

Strict positivity of \(C(p)\) makes \(\mathsf C_\varepsilon\) invertible for all sufficiently small \(\varepsilon\). If \(P_\varepsilon\) is orthogonal projection onto their finite span, then

\[
P_\varepsilon\mathscr L_\varepsilon\Psi_{j,\varepsilon}
=\sum_i\Psi_{i,\varepsilon}
(\mathsf C_\varepsilon^{-1}\mathsf H_\varepsilon)_{ij}.
\tag{36}
\]

Define the remaining force

\[
F_{j,\varepsilon}=(I-P_\varepsilon)\mathscr L_\varepsilon\Psi_{j,\varepsilon}.
\]

If \(K^n_{ij}(k)=(\delta n_i,\delta n_j)_k\) is the exact microscopic force Gram, its residual is

\[
\boxed{
\mathsf E_\varepsilon
=\bigl((F_{i,\varepsilon},F_{j,\varepsilon})\bigr)_{ij}
=\varepsilon^{-4}K^n(\varepsilon^2p)
-\mathsf H_\varepsilon\mathsf C_\varepsilon^{-1}\mathsf H_\varepsilon
\succeq0.
}
\tag{37}
\]

This is an exact orthogonal decomposition. The second term has the finite limit \(H(p)C(p)^{-1}H(p)\). It is the complete force contribution captured by the chosen carrier family, including its label mixing.

The diagonal microscopic force covariance is already explicit in [the one-carrier time law](boundary-spin-time-law.md). On (14), its leading term is

\[
K^n_{ii}(\varepsilon^2p)
=\frac{\varepsilon^2}{3D_i}+o(\varepsilon^2).
\tag{38}
\]

The local force term supplies this leading contribution; the nearest-neighbor and geometric-tail terms are of smaller order. Combining (35)–(38) yields

\[
\boxed{
\varepsilon^2\|F_{i,\varepsilon}\|^2\longrightarrow\frac1{3D_i}.
}
\tag{39}
\]

Thus no fixed finite set of giant carriers removes the larger second-frequency moment. This does not decide whether its spectral weight survives at frequencies of order \(\varepsilon^3\): a small high-frequency tail can dominate the second moment. Nor does (39) apply to a number of labels growing with \(\varepsilon^{-1}\), where the projection and conditioning require separate estimates.

The general-rapidity mixed force Gram and its low-frequency memory remain additional dynamical quantities. Equation (37) specifies exactly what must be estimated after the streaming projection; it does not replace that force by noise or drop its evolution.

## Consequence and scope

The diagonal initial velocities are compatible with the exact mixed family only through the nontrivial Hermitian form (22). The continuum bilinear form, its finite-family normal modes, and its orthogonal force subtraction now follow from the fixed XXX dynamics and the static giant-spin law, without a generalized-hydrodynamic closure.

A true evolution equation for these modes would require control of the residual-force memory, or a larger projection with a uniform limiting argument. The present result gives initial spectral moments and a precise projection framework. It does not prove propagation at the eigenvalues (31), identify physical quasiparticle velocities, or determine the stationary KPZ profile.
