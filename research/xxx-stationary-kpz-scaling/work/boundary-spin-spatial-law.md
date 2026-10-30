# A classical spatial law for the boundary spin

Date: 2026-10-29. Status: analytic consequence of the boundary-spin embedding and a finite auxiliary-rank transfer calculation, not independently reviewed outside this exploration. No numerical computation was performed.

## Result

Use the [exact boundary-spin embedding](boundary-spin-algebra.md) at auxiliary spin \(s\), shifted spin \(a=s+1/2\), and rapidity \(\lambda=a\). Write

\[
n_x^\alpha=\frac{B_x^\alpha}{a},\qquad
\|n_x^\alpha\|_{\mathrm{op}}\leq\frac{s}{a}<1.
\]

Let \(\boldsymbol N_y\), \(y\in\mathbb R\), be stationary spherical Brownian motion on the unit sphere, with invariant uniform probability measure and generator \(\Delta_{S^2}/4\). For any fixed positions \(y_1,\ldots,y_m\) and any fixed noncommutative polynomial \(P\) in their vector components,

\[
\boxed{
\tau\!\left[P\left(\boldsymbol n_{\lfloor a^2y_1\rfloor},\ldots,
\boldsymbol n_{\lfloor a^2y_m\rfloor}\right)\right]
\longrightarrow
\mathbb E\!\left[P\left(\boldsymbol N_{y_1},\ldots,
\boldsymbol N_{y_m}\right)\right].
}
\tag{1}
\]

On the right, the polynomial is evaluated on commuting real variables. The convergence error is \(O_P(a^{-1})\), uniformly when the scaled positions range over a fixed compact interval. Thus the full finite-dimensional noncommutative moment law becomes classical; the conclusion is stronger than convergence of spatially ordered moments alone.

The key estimate is uniform in the unscaled separation:

\[
\boxed{
\sum_{\alpha,\beta}
\left\|[n_x^\alpha,n_y^\beta]\right\|_{2,\tau}^2
\leq\frac{2s(s+1)}{a^4}=O(a^{-2})
\qquad(x,y\in\mathbb Z).
}
\tag{2}
\]

Auxiliary operator rank can grow through the unitary train. Its quadratic Casimir has a nonpositive exact drift, which is sufficient for (2). No bounded-rank approximation is used in that estimate.

This is a spatial equilibrium law for the constructed half-chain boundary variables. It does not identify their evolution under the XXX Hamiltonian, equate them with the physical block magnetization, or prove stationary KPZ scaling.

## Finite-segment representation

Retain the unitary convention of the embedding note:

\[
U_x=\frac{\frac12+i\lambda+\boldsymbol\sigma_x\cdot\boldsymbol S}{\sqrt D},
\qquad D=\lambda^2+a^2.
\tag{3}
\]

For \(x<y\), let \(W_{x,y}=U_x\cdots U_{y-1}\). Applying the boundary embedding at \(y\) to the auxiliary entries of this finite train gives

\[
B_x^\alpha=
(\operatorname{id}\otimes\iota_y)
\left(W_{x,y}^\dagger S^\alpha W_{x,y}\right),
\qquad
B_y^\beta=\iota_y(S^\beta).
\tag{4}
\]

The physical interval \([x,y-1]\) and the embedded boundary algebra at \(y\) act on disjoint physical tensor factors. The embedding preserves normalized auxiliary trace. Consequently every joint tracial moment of \(\boldsymbol B_x,\boldsymbol B_y\) equals the corresponding moment of

\[
W_{x,y}^\dagger\boldsymbol S W_{x,y},\qquad
\boldsymbol S
\]

in \(d=y-x\) maximally mixed qubits and one maximally mixed auxiliary spin. This reduces the commutator calculation to a finite repeated-interaction problem, without taking a simultaneous spatial-tail limit.

## Rank transfer under one interaction

Give \(\operatorname{End}(V_s)\) its normalized Hilbert–Schmidt inner product. Define left and right multiplication by

\[
L_\alpha X=S^\alpha X,\qquad
R_\alpha X=XS^\alpha,
\qquad
J_\alpha=L_\alpha-R_\alpha,\qquad
K_\alpha=L_\alpha+R_\alpha.
\]

The adjoint SU(2) representation decomposes without multiplicity as

\[
\operatorname{End}(V_s)=\bigoplus_{j=0}^{2s}\mathcal V_j,
\qquad J^2|_{\mathcal V_j}=u_j I,
\qquad u_j=j(j+1).
\]

Expand the conjugated auxiliary operator in the orthonormal physical Pauli basis:

\[
U^\dagger(I\otimes X)U
=\sum_{\mu=0,x,y,z}\sigma^\mu\otimes\mathcal X^\mu X.
\]

Direct Pauli multiplication gives

\[
\boxed{
\mathcal X^0=I-\frac{J^2}{2D},\qquad
\mathcal X^\alpha=
\frac{K_\alpha/2+i\lambda J_\alpha-[J^2,K_\alpha]/4}{D}.
}
\tag{5}
\]

For example, \([J^2,K_\alpha]=-4i(\boldsymbol L\times\boldsymbol R)_\alpha\), which fixes the sign of the commutator term. Unitary conjugation is an isometry in Hilbert–Schmidt norm, so \(\sum_\mu(\mathcal X^\mu)^\dagger\mathcal X^\mu=I\).

The vector operator \(K\) has only transitions \(j\to j\pm1\). The diagonal vector component is absent because \(\boldsymbol J\cdot\boldsymbol K=0\). Its summed reduced strengths, averaged over the initial rank-\(j\) space, are

\[
A_j^+=\frac{(j+1)[4a^2-(j+1)^2]}{2j+1},\qquad
A_j^-=\frac{j(4a^2-j^2)}{2j+1}.
\tag{6}
\]

These formulas follow without a higher-rank closure: \(K^2=4s(s+1)-J^2\) fixes \(A_j^++A_j^-=4a^2-1-u_j\), Hermiticity gives \((2j+1)A_j^+=(2j+3)A_{j+1}^-\), and \(A_0^-=0\) fixes the solution.

On the upward and downward rank blocks, the first and third terms in \(\mathcal X^\alpha\) combine to coefficients \(-j/2\) and \((j+1)/2\), respectively. The \(i\lambda J_\alpha\) term stays at rank \(j\).

After summing the three initial spin components, the auxiliary Hilbert–Schmidt density matrix is SU(2) invariant. At every step it is therefore a convex combination of the normalized rank projectors. Equation (5) turns its rank weights into a Markov chain \(J_r\) on \(\{0,1,\ldots,2s\}\), started at \(J_0=1\), with

\[
\boxed{
\begin{aligned}
p_{j,+}&=\frac{j^2(j+1)[4a^2-(j+1)^2]}{4D^2(2j+1)},\\
p_{j,-}&=\frac{j(j+1)^2(4a^2-j^2)}{4D^2(2j+1)},\\
p_{j,0}&=1-\frac{u_j(4a^2-u_j)}{4D^2}.
\end{aligned}
}
\tag{7}
\]

The upper transition vanishes at \(j=2s\), and rank zero is absorbing. Positivity also follows directly from the squared Kraus coefficients. In particular,

\[
p_{j,0}=\left(1-\frac{u_j}{2D}\right)^2
+\frac{\lambda^2u_j}{D^2}.
\]

## Casimir supermartingale and commutator

The rank increments satisfy \(u_{j+1}-u_j=2(j+1)\) and \(u_{j-1}-u_j=-2j\). Substitution in (7) gives the exact drift

\[
\boxed{
\mathbb E[u_{J_{r+1}}-u_{J_r}\mid J_r=j]
=-\frac{u_j^2}{2D^2}.
}
\tag{8}
\]

Thus \(u_{J_r}\) is a nonnegative supermartingale and

\[
\mathbb E_1u_{J_d}\leq2
\qquad(d\geq0).
\tag{9}
\]

For any auxiliary operator, \(\sum_\beta\|[X,S^\beta]\|_2^2=(X,J^2X)\). The summed initial squared norm is \(\sum_\alpha\|S^\alpha\|_2^2=s(s+1)\). Combining this identity with the rank transfer and the finite-segment representation proves the exact formula

\[
\boxed{
\sum_{\alpha,\beta}
\left\|[n_x^\alpha,n_y^\beta]\right\|_2^2
=\frac{s(s+1)}{a^4}\,
\mathbb E_1u_{J_{|x-y|}}.
}
\tag{10}
\]

Equations (9)–(10) prove (2), including equal positions. They control arbitrary ranks reached by the interaction train rather than assuming that the rank remains fixed. The estimate is in tracial \(L^2\); operator-norm commutation between different positions is not asserted.

There is a sharper asymptotic on the spatial scale of interest. A second substitution in (7) gives

\[
\mathbb E[u_{J_{r+1}}^2-u_{J_r}^2\mid J_r=j]
=\frac{u_j^2(4a^2-1-2u_j)}{D^2}.
\tag{11}
\]

On \(\lambda=a\), this implies \(\mathbb E_1u_{J_r}^2\leq4(1+a^{-2})^r\). Summing (8) therefore yields

\[
0\leq2-\mathbb E_1u_{J_d}
\leq\frac{(1+a^{-2})^d-1}{2a^2}.
\]

Consequently, uniformly for \(d\leq Ta^2\),

\[
\sum_{\alpha,\beta}
\left\|[n_x^\alpha,n_y^\beta]\right\|_2^2
=\frac2{a^2}+O_T(a^{-4}).
\tag{12}
\]

## Exact ordered moment

Tracing one physical site in (5) leaves the unital completely positive auxiliary channel

\[
\mathcal E=I-\frac{J^2}{2D}.
\]

On the selected ray,

\[
\mathcal E|_{\mathcal V_j}
=\left(1-\frac{j(j+1)}{4a^2}\right)I.
\tag{13}
\]

For ordered sites \(x_1\leq\cdots\leq x_m\) and auxiliary polynomials \(Q_1,\ldots,Q_m\), the finite-segment representation gives an exact nested recursion:

\[
F_1=Q_1,\qquad
F_{r+1}=\mathcal E^{x_{r+1}-x_r}(F_r)Q_{r+1},
\]

\[
\boxed{
\tau\!\left[\iota_{x_1}(Q_1)\cdots\iota_{x_m}(Q_m)\right]
=\operatorname{tr}_s F_m.
}
\tag{14}
\]

Products at equal sites remain in their specified order. Equation (14) follows by tracing the physical interval to the left of the next retained site, then repeating. It is an exact quantum identity at finite \(s\).

## Semiclassical heat channel

For a fixed spherical polynomial \(p\), let \(Q_a(p)\) be its symmetrized harmonic quantization: each symmetric traceless harmonic tensor is contracted with the symmetrized product of \(S^\alpha/a\), and \(Q_a(1)=I\). For every fixed degree and sufficiently large \(a\), this identifies a degree-\(j\) spherical harmonic with an auxiliary rank-\(j\) tensor. It obeys

\[
\operatorname{tr}_s Q_a(p)=\int_{S^2}p\,d\omega,
\qquad
Q_a(p)Q_a(q)=Q_a(pq)+O_{p,q}(a^{-1})
\tag{15}
\]

in operator norm. The first identity is SU(2) invariance and vanishing trace of every nonzero rank. For the second, reorder finitely many normalized spin generators using

\[
\left[\frac{S^\alpha}a,\frac{S^\beta}a\right]
=\frac{i}{a}\epsilon_{\alpha\beta\gamma}\frac{S^\gamma}a,
\qquad
\sum_\alpha\left(\frac{S^\alpha}a\right)^2
=1-\frac1{4a^2}.
\]

Every interchange costs \(O(a^{-1})\), and replacing the radial relation by that of the unit sphere costs \(O(a^{-2})\). For fixed degrees only finitely many such operations are needed. This also gives uniformly bounded operator norms of the quantized polynomials.

For a harmonic of degree \(j\), (13) is exact. Hence at \(x_r=\lfloor a^2y_r\rfloor\),

\[
\mathcal E^{x_{r+1}-x_r}Q_a(p)
=Q_a\!\left(e^{(y_{r+1}-y_r)\Delta_{S^2}/4}p\right)
+O_{p,T}(a^{-2}),
\tag{16}
\]

uniformly for ordered scaled positions in a compact interval. Only fixed degrees occur here, so the spectral comparison uses finitely many eigenvalues. This fixed-degree use of the channel is separate from the unrestricted-rank argument proving (2).

Insert (15)–(16) into (14). Contractivity of \(\mathcal E\) prevents earlier errors from growing. The limiting recursion is

\[
f_1=p_1,\qquad
f_{r+1}=\left(e^{(y_{r+1}-y_r)\Delta_{S^2}/4}f_r\right)p_{r+1},
\qquad
\lim\operatorname{tr}_sF_m=\int f_m\,d\omega.
\tag{17}
\]

This is the ordered moment formula for the stationary reversible spherical diffusion, with an \(O(a^{-1})\) error for fixed polynomial tests.

## Sorting arbitrary quantum word

Consider a component word of length \(r\),

\[
W=n_{x_1}^{\alpha_1}\cdots n_{x_r}^{\alpha_r}.
\]

Let \(W_{\mathrm{sort}}\) be its stable ordering by position, preserving the relative order at equal positions. An adjacent interchange changes the expectation by

\[
|\tau(A[n_x^\alpha,n_y^\beta]C)|
\leq\|CA\|_2\,\|[n_x^\alpha,n_y^\beta]\|_2
\leq\frac{\sqrt{2s(s+1)}}{a^2},
\]

because every component is an operator contraction. There are at most \(r(r-1)/2\) inversions. Therefore

\[
\boxed{
|\tau(W)-\tau(W_{\mathrm{sort}})|
\leq\frac{r(r-1)}2\frac{\sqrt{2s(s+1)}}{a^2}
=O_r(a^{-1}).
}
\tag{18}
\]

Linearity gives the corresponding estimate for every fixed noncommutative polynomial, with its coefficient sum and total degree controlling the constant. Sorted blocks are covered by (14)–(17); reordering within a block is also controlled by the single-spin commutator relation. This proves (1) for all finite-dimensional words, including crossed products such as \(n_x^\alpha n_y^\beta n_x^\gamma n_y^\delta\).

The limiting variables lie on \((S^2)^m\), a compact space, so their polynomial moments determine their joint probability law. The conclusion is a genuine classical limiting finite-dimensional law. A path-space tightness assertion or a norm-commutative approximation is not needed for this statement and has not been claimed.

## Covariance and scope

The vector rank-one eigenvalue gives the exact two-point formula

\[
\tau(n_x^\alpha n_y^\beta)
=\frac{s(s+1)}{3a^2}\delta_{\alpha\beta}
\left(1-\frac1{2a^2}\right)^{|x-y|}.
\tag{19}
\]

Its spatial scaling limit is

\[
\mathbb E[N_u^\alpha N_v^\beta]
=\frac{\delta_{\alpha\beta}}3e^{-|u-v|/2},
\]

as required by generator \(\Delta_{S^2}/4\). The higher-moment result identifies the whole finite-dimensional orientation law, rather than only this covariance.

The construction resolves the spatial-commutativity gap left by the one-boundary sphere law. Its variables are bounded, nonlocal operators obtained in the tracial von Neumann closure, with spatial scale \(a^2\). Their quantum Hamiltonian-time evolution, their relation to the physical magnetization fluctuation field, and any joint spatial-temporal scaling limit require additional results. The spherical diffusion obtained here evolves in the spatial coordinate and is not a stochastic equation for physical time.

The [weak-field extension](boundary-spin-biased-law.md) proves the corresponding full spatial law at \(h=b/a\) in the established biased embedding window. It has the tilted sphere equilibrium, a polar drift, and a spatial precession term whose sign depends on the direction of the coordinate.
