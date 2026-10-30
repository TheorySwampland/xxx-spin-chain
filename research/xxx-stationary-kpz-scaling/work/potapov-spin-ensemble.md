# A positive spectral ensemble and factorization for the periodic spin chain

Date: 2026-10-29. Status: analytic finite-volume construction, not independently reviewed. No numerical computation was performed.

The product-uniform periodic Ishimori chain has an exact positive matrix spectral representation. An explicit Hermitian matrix supplies real spectral points and positive rank-one norming matrices. Appending one independent spin gives a closed interlacing recursion for their joint law. The full norming data reconstruct every spin, and their physical time evolution closes autonomously and admits a matrix factorization formula.

This provides a finite-dimensional stationary spin integral without an unspecified spectral Jacobian. The spectral points below are conserved monodromy parameters, not the temporal frequencies of [the spin covariance measure](periodic-spin-spectral-measure.md). Their distribution alone does not give a KPZ profile. No thermodynamic or long-time limit is proved here.

## Potapov polynomial and its actual real form

Let \(S_r=\boldsymbol n_r\cdot\boldsymbol\sigma\), with independent uniform \(\boldsymbol n_r\in S^2\), and put

\[
P_r=\frac{I+S_r}{2},\qquad Q_r=I-P_r=u_ru_r^\dagger,
\qquad \|u_r\|=1.
\tag{1}
\]

The spinors can be sampled independently from the uniform law on the unit sphere in \(\mathbb C^2\); their individual phases do not affect the physical configuration. Define

\[
F_L(z)=(P_{L-1}+zQ_{L-1})\cdots(P_0+zQ_0).
\tag{2}
\]

Every factor is contractive for \(|z|<1\) and unitary for \(|z|=1\). Moreover,

\[
\det F_L(z)=z^L,\qquad F_L(1)=I.
\tag{3}
\]

This is a finite Blaschke–Potapov product. Matrix inner functions have positive matrix Clark measures; the relevant matrix Herglotz construction is stated in [Liaw–Martin–Treil, Section 2.1](https://arxiv.org/pdf/2005.02897). Below the finite-dimensional realization is derived directly.

Use the Cayley coordinate

\[
z=\frac{q-1}{q+1},\qquad
\mathcal F_L(q):=F_L(z)=\frac{P(q)}{(q+1)^L},
\qquad
P(q)=\prod_{r=L-1}^{0}(qI+S_r),\quad \tau(q)=\operatorname{tr}P(q).
\tag{4}
\]

The right half-plane in \(q\) corresponds to the unit disk. In particular \(q=1\) means \(z=0\), while \(z=1\) means \(q=\infty\).

The Cauchy focusing Ablowitz–Ladik variable can indeed be changed to \(\beta=\alpha/\sqrt{1+|\alpha|^2}\), which is uniform on the unit disk. Its local unitary matrix is

\[
\begin{pmatrix}
\sqrt{1-|\beta|^2}&\beta\\
-\bar\beta&\sqrt{1-|\beta|^2}
\end{pmatrix}\in\mathrm{SU}(2).
\]

This identity does not identify the focusing transfer with the \(\mathrm{SU}(1,1)\) Szegő transfer of scalar OPUC. The positive representation below comes from the actual matrix inner function, with its full matrix norming data. It assumes no iid scalar Verblunsky law.

## An explicit Hermitian realization

Let \(V=[u_0\ \cdots\ u_{L-1}]\), and let \(G_<\) be the strictly lower-triangular matrix

\[
(G_<)_{rs}=\begin{cases}u_r^\dagger u_s,&r>s,\\0,&r\leq s.
\end{cases}
\qquad
A=i(G_<-G_<^\dagger)=A^\dagger.
\tag{5}
\]

Since the columns have unit norm,

\[
V^\dagger V=I+G_<+G_<^\dagger,
\qquad
V^\dagger V-iA=I+2G_<.
\tag{6}
\]

To derive the realization, propagate \(w_{r+1}=(I+(z-1)u_ru_r^\dagger)w_r\), and write \(a_r=u_r^\dagger w_r\). Then

\[
a=V^\dagger w_0+(z-1)G_<a,\qquad
w_L=w_0+(z-1)Va.
\]

Substituting (4) gives

\[
\mathcal F_L(q)
=I-2V(qI+V^\dagger V-iA)^{-1}V^\dagger.
\tag{7}
\]

Consequently the Weyl matrix

\[
\boxed{
W(q):=V(qI-iA)^{-1}V^\dagger,
\qquad
\mathcal F_L(q)=(I-W(q))(I+W(q))^{-1}
}
\tag{8}
\]

follows by the matrix inversion identity. For \(\operatorname{Re}q>0\), \(\operatorname{Re}W(q)\) is nonnegative. The physical reality condition is

\[
W(-\bar q)=-W(q)^\dagger.
\tag{9}
\]

The Hermitian matrix has a direct relation to the conserved trace:

\[
\boxed{
4\det(qI-iA)=(q+1)^L+(q-1)^L+\tau(q).
}
\tag{10}
\]

Indeed, the determinant of the denominator matrix in (7) is \((q+1)^L\) by (6), and the determinant lemma gives
\(\det(I+\mathcal F_L)=4\det(qI-iA)/(q+1)^L\). Equation (10) follows from \(\det(I+\mathcal F_L)=1+\operatorname{tr}\mathcal F_L+\det\mathcal F_L\).

Thus the entire conserved trace is encoded in the eigenvalues \(\lambda_a\) of \(A\). They are real and satisfy \(\sum_a\lambda_a=0\). The physical Hamiltonian is

\[
\boxed{
H=\kappa\left[2L\log2-
\log\left|4\prod_{a=1}^{L}(1-i\lambda_a)-2^L\right|^2\right].
}
\tag{11}
\]

This is the Hamiltonian \(-\kappa\sum_r\log[(1+\boldsymbol n_r\cdot\boldsymbol n_{r+1})/2]\) with the time convention of [the periodic spin note](periodic-spin-spectral-measure.md).

For a simple spectrum, let \(E_a\) be the spectral projector of \(A\), and put

\[
\boxed{
R_a=VE_aV^\dagger\geq0,
\qquad
W(q)=\sum_{a=1}^{L}\frac{R_a}{q-i\lambda_a}.
}
\tag{12}
\]

The recursion below proves that almost surely every eigenvalue is simple and every \(R_a\) is nonzero of rank one. Their total matrix mass is

\[
\sum_aR_a=VV^\dagger
=\sum_rQ_r=\frac{LI-\boldsymbol J\cdot\boldsymbol\sigma}{2}.
\tag{13}
\]

The trace of each residue is already fixed by the spectrum. A two-by-two calculation in (8) gives

\[
\operatorname{tr}W(q)
=\frac{(q+1)^L-(q-1)^L}{2\det(qI-iA)},
\tag{14}
\]

so

\[
\operatorname{tr}R_a
=\frac{(i\lambda_a+1)^L-(i\lambda_a-1)^L}
{2\prod_{b\ne a}(i\lambda_a-i\lambda_b)}>0.
\tag{15}
\]

The missing norming information is the direction of each rank-one matrix, subject to the matrix relations in (8); these directions cannot be discarded.

## Fixed spectral interlacing

Since \(i\operatorname{tr}W(ix)=\sum_a\operatorname{tr}R_a/(x-\lambda_a)\) is a scalar positive-residue resolvent, its zeros interlace its poles. Equation (14) fixes those zeros deterministically:

\[
\gamma_a=-\cot(\pi a/L),\qquad a=1,\ldots,L-1.
\]

With the eigenvalues ordered increasingly,

\[
\boxed{
\lambda_1<\gamma_1<\lambda_2<\cdots<\gamma_{L-1}<\lambda_L.
}
\tag{16}
\]

There is also a deterministic outer bound. The matrix \(A\) is a compression of the tensor product of \(i\operatorname{sgn}(r-s)\) with \(I_2\), by the isometry sending \(e_r\) to \(e_r\otimes u_r\). The scalar matrix has eigenvalues \(\cot[(2a-1)\pi/(2L)]\), up to ordering and an overall reversal. Therefore

\[
\|A\|\leq\cot\frac{\pi}{2L}.
\tag{17}
\]

For \(L=1\), this says \(A=0\). These support restrictions are properties of the actual spin ensemble. They do not require identification with a circular random-matrix ensemble.

## A closed joint-law recursion

Suppose the current state is \(\{(\lambda_a,R_a)\}_{a=1}^{L}\). Draw one independent uniform rank-one projector \(uu^\dagger\) in \(\mathbb C^2\). In the original realization, adjoining this spin gives

\[
A_{L+1}=\begin{pmatrix}
A_L&-iV^\dagger u\\
iu^\dagger V&0
\end{pmatrix}.
\tag{18}
\]

Define the positive scalar weights

\[
w_a=u^\dagger R_au.
\]

The new eigenvalues \(\mu_b\) are the \(L+1\) real roots of

\[
\boxed{
\mu-\sum_{a=1}^{L}\frac{w_a}{\mu-\lambda_a}=0.
}
\tag{19}
\]

Almost surely every \(w_a>0\). The secular function has positive derivative, tends to opposite infinities on each side of an old pole, and has one root in each interlacing interval. Thus the new spectrum is simple and strictly interlaces the old spectrum.

For each new root, put

\[
K(\mu)=\sum_a\frac{R_a}{\mu-\lambda_a},
\qquad
d(\mu)=1+\sum_a\frac{w_a}{(\mu-\lambda_a)^2}.
\]

The corresponding matrix residue is

\[
\boxed{
R'_b=
\frac{(I-iK(\mu_b))uu^\dagger(I+iK(\mu_b))}{d(\mu_b)}.
}
\tag{20}
\]

To see this, a normalized eigenvector of (18) is proportional to
\(( -i(\mu_b-A_L)^{-1}V^\dagger u,1)\). Applying \([V\ u]\) gives (20). Since \(K(\mu_b)\) is Hermitian, \(I-iK(\mu_b)\) is invertible, so the new residue is again positive, nonzero, and rank one.

Start from the empty state, or equivalently from \(\lambda_1=0\) and one uniform \(R_1=uu^\dagger\). Equations (19)–(20), with a fresh uniform projector at each step, specify an exact Markov kernel \(\mathsf K_L\) and a probability law

\[
\varrho_{L+1}=\varrho_L\mathsf K_L.
\tag{21}
\]

This is the full eigenvalue-and-matrix-norming law of the product-uniform spins. It is a constructive recursive measure, not an asserted closed joint density. The \(w_a\) are coupled quadratic forms of one two-component vector; replacing them by independent Dirichlet weights would change the law.

## Spin source reconstruction

The matrix data in (12) determine \(W\), hence \(\mathcal F\) and \(F\). At \(z=0\), almost surely \(F_L(0)\) is nonzero of rank one. Its right projector recovers the first physical spin:

\[
\boxed{
P_0=\frac{F_L(0)^\dagger F_L(0)}{\operatorname{tr}[F_L(0)^\dagger F_L(0)]},
\qquad
S_0=2P_0-I.
}
\tag{22}
\]

Peel the factor by

\[
F_{\rm next}(z)=F_L(z)(P_0+z^{-1}Q_0).
\tag{23}
\]

The apparent pole cancels and the result is polynomial. Repeating (22)–(23) reconstructs the ordered chain. The left projector of \(F_L(0)\) likewise gives \(P_{L-1}\).

Write \(\mathcal S_r(W)\) for this reconstructed Pauli matrix. The spectrum alone reconstructs \(\tau\), but generally not \(\mathcal S_r\). The positive matrices \(R_a\) retain exactly the additional information needed by this inverse.

## The physical Poisson bracket

The monodromy inherits the quadratic spin bracket

\[
\{\mathcal F_1(q),\mathcal F_2(p)\}
=[r(q,p),\mathcal F_1(q)\mathcal F_2(p)],
\qquad r(q,p)=\frac{i\Pi}{q-p},
\tag{24}
\]

where \(\Pi\) exchanges the two matrix factors. Under the Cayley transform,
\(\delta W=-\tfrac12(I+W)\delta\mathcal F(I+W)\). Thus, putting \(X=W_1(q)\), \(Y=W_2(p)\),

\[
\boxed{
\{W_1(q),W_2(p)\}
=\frac12\big[(X+Y)r(I+XY)-(I+XY)r(X+Y)\big].
}
\tag{25}
\]

It contains a linear and a cubic term. In particular the eigenvalues are commuting Hamiltonians, not Casimirs of an ordinary matrix Lie–Poisson bracket.

More explicitly, if \(a_\alpha=i\lambda_\alpha\), then

\[
\boxed{
\{\lambda_\alpha,\lambda_\beta\}=0,
\qquad
\{W(q),\lambda_\alpha\}
=\frac{[R_\alpha,W(q)]}{2(q-a_\alpha)}.
}
\tag{26}
\]

One derivation puts \(D(p)=(p+1)^L+(p-1)^L+\tau(p)\). Equation (24) gives

\[
\{W(q),\tau(p)\}
=-\frac{iD(p)}{2(q-p)}[W(p),W(q)].
\]

Taking the bracket of \(D(a_\alpha)=0\), using the simple pole of \(W\), proves (26). This also explains how a Hamiltonian depending only on the conserved eigenvalues can produce nontrivial norming evolution.

## Autonomous positive norming evolution

Set

\[
\Pi_\pm=\frac{P(\pm1)}{\tau(\pm1)}.
\]

If \(S_-=S_{L-1}\), \(S_0\) is the first spin, and \(d=1+\boldsymbol n_-\cdot\boldsymbol n_0\), rank-one endpoint algebra gives

\[
\Pi_\pm=\frac I2+
\frac{\pm(S_-+S_0)+[S_-,S_0]/2}{2d}.
\tag{27}
\]

The exact periodic temporal connection is therefore

\[
B(q)=-i\kappa\left[
\frac{\Pi_+-I/2}{q-1}+
\frac{\Pi_--I/2}{q+1}\right],
\qquad
\dot W=[B,W].
\tag{28}
\]

There are no independent endpoint variables left: directly from (8),

\[
\Pi_+=\frac{I-W(1)}{2-\operatorname{tr}W(1)},
\qquad
\Pi_-=\frac{\operatorname{adj}[I+W(-1)]}{2+\operatorname{tr}W(-1)}.
\tag{29}
\]

The adjugate in the second formula is required. Define the invariant scalars

\[
c_+=\frac1{2-\operatorname{tr}W(1)},\qquad
c_-=\frac1{2+\operatorname{tr}W(-1)}=\overline{c_+}.
\tag{30}
\]

Then (28) equivalently reads

\[
B(q)=i\kappa\left[
\frac{c_+W(1)^{\rm tl}}{q-1}+
\frac{c_-W(-1)^{\rm tl}}{q+1}\right].
\tag{31}
\]

The apparent poles at \(\pm1\) in \([B,W]\) cancel because their residues commute with \(W(\pm1)\). At each actual spectral pole,

\[
\boxed{
\dot\lambda_a=0,
\qquad
\dot R_a=[B(i\lambda_a),R_a].
}
\tag{32}
\]

The right side is a rational function of the finite spectral state alone. By (9), \(B(i\lambda_a)\) is anti-Hermitian. Hence every residue preserves positivity, rank, and trace. The ensemble \(\varrho_L\) is invariant under this flow because it is the injective image of the stationary spin ensemble.

For an arbitrary real smooth spectral Hamiltonian \(H(\lambda)\), (26) also gives the useful divided-difference form

\[
\dot R_a=\frac i2\sum_{b\ne a}
\frac{\partial_{\lambda_a}H-\partial_{\lambda_b}H}{\lambda_a-\lambda_b}
[R_b,R_a].
\tag{33}
\]

This is an identity for the inherited bracket, not a replacement of (25) by a linear bracket.

## A conditional Gaudin level

The fixed spectrum imposes explicit constraints on the positive norming directions. Write

\[
R_a=\frac{w_a}{2}(I+\boldsymbol m_a\cdot\boldsymbol\sigma)
=\frac{w_a}{2}I+\boldsymbol s_a\cdot\boldsymbol\sigma,
\qquad |\boldsymbol m_a|=1,\quad |\boldsymbol s_a|=w_a/2,
\]

where \(w_a=\operatorname{tr}R_a\) is fixed by (15), and put \(d(q)=\prod_a(q-i\lambda_a)\). Taking determinants in (8) gives

\[
\det W(q)=\frac{(q+1)^L+(q-1)^L}{2d(q)}-1.
\tag{33a}
\]

On the other hand, rank one of each residue implies

\[
\det W(q)=\sum_{a<b}
\frac{w_aw_b(1-\boldsymbol m_a\cdot\boldsymbol m_b)}
{2(q-i\lambda_a)(q-i\lambda_b)}.
\]

Equating residues at \(a_a=i\lambda_a\) yields the real constraints

\[
\boxed{
\sum_{b\ne a}
\frac{w_aw_b(1-\boldsymbol m_a\cdot\boldsymbol m_b)}{\lambda_a-\lambda_b}
=\frac{i[(a_a+1)^L+(a_a-1)^L]}{d'(a_a)}.
}
\tag{33b}
\]

Equivalently, the rational Gaudin integrals

\[
G_a=\sum_{b\ne a}\frac{\boldsymbol s_a\cdot\boldsymbol s_b}{\lambda_a-\lambda_b}
\]

have the fixed values

\[
G_a=\frac14\sum_{b\ne a}\frac{w_aw_b}{\lambda_a-\lambda_b}
-\frac{i[(a_a+1)^L+(a_a-1)^L]}{4d'(a_a)}.
\tag{33c}
\]

Their sum is zero. The total norming vector satisfies \(\sum_a\boldsymbol s_a=-\boldsymbol J/2\), while comparison of the quadratic coefficient in (10) gives \(|\boldsymbol J|^2=2\sum_a\lambda_a^2-L(L-2)\).

There is also an exact vector-field identification. Give the auxiliary vectors \(\boldsymbol s_a\) their ordinary spin Lie–Poisson bracket \(\{s_a^\alpha,s_b^\beta\}_{\rm G}=\delta_{ab}\epsilon^{\alpha\beta\gamma}s_a^\gamma\), treating \(\lambda_a,w_a\) as fixed parameters. The physical Hamiltonian flow generated by \(\lambda_a\), computed from (26), coincides with the auxiliary Gaudin flow generated by \(-G_a\). For example, at \(b\ne a\), both give

\[
\frac{d\boldsymbol s_b}{dt}
=-\frac{\boldsymbol s_a\times\boldsymbol s_b}{\lambda_a-\lambda_b}.
\tag{33d}
\]

Thus the physical flow on a fixed spectral level agrees with the restriction of the Gaudin Hamiltonian \(-\sum_a(\partial_{\lambda_a}H)G_a\), with its coefficients held fixed there. This is equality of the specified vector fields on a common level set. It does not identify the full physical bracket (25) with the auxiliary linear bracket.

On a regular connected level with the total vector fixed, the complete commuting hierarchy acts transitively on the corresponding Liouville torus. The conditional pushforward of spin Liouville measure is invariant under every physical \(\lambda_a\)-flow, hence is Haar measure on that Gaudin torus. Different connected components can have different weights, fixed by (21). The spectral marginal and those component weights have not been replaced by an assumed Gaudin equilibrium density.

## A normalized matrix factorization

Put

\[
f(q)=i\kappa\left[\frac{c_+}{q-1}+\frac{c_-}{q+1}\right].
\tag{34}
\]

The pole part at \(q=\pm1\) of \(f(q)W(q)\) is
\(i\kappa[c_+W(1)/(q-1)+c_-W(-1)/(q+1)]\). It differs from (31) only by a scalar matrix, which does not affect the commutator.

This generator is the physical Hamiltonian generator. Differentiating (11) gives

\[
\partial_{\lambda_a}H=-2f(i\lambda_a).
\]

Using (26),

\[
\dot W=
\left[-\sum_a\frac{f(i\lambda_a)R_a}{q-i\lambda_a},W\right]
=[\operatorname{polar}_{\pm1}(fW),W].
\tag{35}
\]

The second equality follows by partial fractions: the two commutator generators differ by \(-f(q)W(q)\).

Choose two disjoint small disks around \(\pm1\), avoiding all imaginary spectral poles. On their boundaries factor

\[
\boxed{
\exp[-t f(q)W_0(q)]=G_-(t,q)^{-1}G_+(t,q),
\qquad G_-(t,\infty)=I.
}
\tag{36}
\]

Here \(G_-\) is holomorphic and invertible outside the two disks, and \(G_+\) is holomorphic and invertible inside them. The solution is

\[
\boxed{
W_t(q)=G_-(t,q)W_0(q)G_-(t,q)^{-1},
\qquad
R_a(t)=G_-(t,i\lambda_a)R_a(0)G_-(t,i\lambda_a)^\dagger.
}
\tag{37}
\]

To check the sign and generator, differentiate (36). Since its exponential commutes with \(W_0\), the inside and outside conjugations coincide. Projecting the logarithmic derivative onto the pole part gives
\(\dot G_-G_-^{-1}=\operatorname{polar}_{\pm1}(fW_t)\), which proves (35). This is the usual factorization mechanism described by [Semenov-Tian-Shansky](https://arxiv.org/pdf/nlin/0209057); the calculation here specifies its generator and the inherited spin Hamiltonian.

The reality conditions imply \(f(-\bar q)=\overline{f(q)}\). Uniqueness of the normalized factorization, with disks exchanged by \(q\mapsto-\bar q\), gives

\[
G_-(t,-\bar q)=G_-(t,q)^{\dagger-1}.
\tag{38}
\]

Thus \(G_-(t,i\lambda_a)\) is unitary, explaining the positive conjugation in (37).

Local factorization near \(t=0\) follows from the standard normalized loop factorization. For this physical finite-energy family it continues for all real times. Indeed the complete finite-ring flow keeps every bond denominator bounded away from zero. Along that flow solve the outside equation above; the complementary logarithmic derivative is holomorphic inside the disks, producing \(G_+\), and differentiating their product gives exactly (36). This global continuation uses completeness of the finite spin flow; it is not a general claim for arbitrary initial matrix loops.

## A stationary spin integral with all data specified

Let \(\Phi_t\) be the norming evolution (32), or equivalently (36)–(37), and use the reconstructed spins from (22)–(23). Then

\[
\boxed{
3\mathbb E[n_r^z(t)n_0^z(0)]
=\int\frac12\operatorname{tr}
\left[\mathcal S_r(\Phi_tW)\mathcal S_0(W)\right]\,d\varrho_L(W).
}
\tag{39}
\]

Global rotation invariance supplies the factor three. Every ingredient on the right is specified: (19)–(21) generate the joint spectral measure, (36) evolves it, and (22)–(23) give the actual spin source. No invariant divisor density, torus ergodicity assumption, or unproved scalar stochasticization enters this identity.

Equation (39) is not yet an evaluated large-volume correlation formula. The norming average is still coupled to the matrix factorization, and reconstruction is not replaced by an eigenvalue statistic.

## An explicit mean matrix spectral transform

There is also a closed static average. Let \(h_k(z)=1+z+\cdots+z^k\). Haar conjugation and independence give

\[
\mathbb E\,\chi_{\operatorname{Sym}^k}(F_L(z))
=\frac{h_k(z)^L}{(k+1)^{L-1}}.
\tag{40}
\]

For two eigenvalues, the power sum is the symmetric-power character minus the determinant times the preceding character. Therefore, for \(k\geq2\),

\[
\mathbb E\operatorname{tr}F_L(z)^k
=\frac{h_k(z)^L}{(k+1)^{L-1}}
-z^L\frac{h_{k-2}(z)^L}{(k-1)^{L-1}}.
\tag{41}
\]

The second term is absent at \(k=1\). To keep the total matrix mass normalized for every \(L\), set \(\Theta_L(z)=zF_L(z)\) and

\[
\mathcal H_L(z)=(I+\Theta_L(z))(I-\Theta_L(z))^{-1}.
\]

It is a matrix Herglotz function with \(\mathcal H_L(0)=I\), hence defines a positive matrix Clark measure of total mass \(I\). Since \(\|zF_L(z)\|\leq|z|\), its series is absolutely summable inside the disk. Summing (41) gives

\[
\boxed{
\mathbb E\mathcal H_L(z)
=\frac{1-z^{L+2}}{z(1-z)^L}
\sum_{a=0}^{L}(-1)^a\binom La
\operatorname{Li}_{L-1}(z^{a+1})\,I,
\qquad |z|<1,
}
\tag{42}
\]

with the removable value \(I\) at zero. This is an explicit transform of a positive norming measure, obtained from the actual iid projector law.

Its fixed atom at \(z=1\) retains total-spin information:

\[
\boxed{
\boldsymbol\mu_L(\{1\})
=(I+F_L'(1))^{-1}
=\frac{2[(L+2)I+\boldsymbol J\cdot\boldsymbol\sigma]}
{(L+2)^2-|\boldsymbol J|^2}.
}
\tag{43}
\]

The total-spin density in [the periodic spectral note](periodic-spin-spectral-measure.md) therefore gives its exact eigenvalue law. The other atoms occur at the zeros of \(1-z\operatorname{tr}F_L(z)+z^{L+2}\), with their matrix directions retained. Formula (42) evaluates one static average; it does not replace the time-dependent norming average in (39).

## Remaining profile estimate

The construction produces an exact positive spectral ensemble and an explicit finite-time matrix factorization for the observable of interest. Its advantages over trace data alone are the closed joint-law recursion and the retained spin source. Its remaining limitation is equally specific: the recursion, matrix factorization, and reconstruction have not been controlled jointly as the ring length and observation time diverge.

To settle the selected-chain profile one still needs finite-ring approximation to that particular infinite critical flow, followed by the momentum-averaged KPZ-scale limit of (39), or of its Laplace transform. The fixed-volume atom, the thermodynamic order of limits, and the required profile-sensitive spectral test are spelled out in [the periodic spin measure](periodic-spin-spectral-measure.md). Neither the positive norming law nor the mean transform (42) establishes those limits.
