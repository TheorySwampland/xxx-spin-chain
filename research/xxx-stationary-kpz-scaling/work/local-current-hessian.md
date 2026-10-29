# Local energy-current Hessian

Date: 2026-10-29. Status: exact local-algebra derivation and thermodynamic Taylor coefficient, not independently reviewed. A targeted rational Pauli calculation is preserved in [local-current-algebra.py](local-current-algebra.py). This is not a numerical simulation or a derivation of a hydrodynamic scaling limit.

## Result

The conserved total energy current \(Q_3\) is not an isolated microscopic realization of the auxiliary velocity in the two-field KPZ proposal. Its own local current couples linearly to energy and to a further conserved charge. A restricted two-parameter Gibbs calculation produces a definite quadratic coupling, but that coupling changes its interpretation as soon as the omitted energy variable is retained.

In the convention

\[
h_x=\mathbf S_x\cdot\mathbf S_{x+1},\qquad
c_x=\mathbf S_{x-1}\cdot(\mathbf S_x\times\mathbf S_{x+1}),\qquad
Q_3=\sum_xc_x,
\]

define

\[
D_x=(\mathbf S_{x-1}\times\mathbf S_x)\cdot
(\mathbf S_{x+1}\times\mathbf S_{x+2}).
\]

An exact local current of \(c_x\), with zero tracial mean, is

\[
\boxed{j_{3,x}=\frac12h_x+D_x,\qquad
\dot c_x=j_{3,x-1}-j_{3,x}.}
\]

For \(M=\sum_xS_x^z\) and the stationary family proportional to \(e^{\mu M+\nu Q_3}\), its mean has the expansion

\[
\boxed{\langle j_{3,x}\rangle_{\mu,\nu}
=\frac{\mu^2}{32}-\frac{9\nu^2}{512}
+O((|\mu|+|\nu|)^4).}
\]

Writing \(m=\langle S_x^z\rangle\) and \(q=\langle c_x\rangle\), a naive closure on that two-parameter manifold gives

\[
j_m=\frac83mq+O(4),\qquad
j_3=\frac12m^2-2q^2+O(4).
\]

After susceptibility normalization and a common rescaling of time, this is the quadratic family in [the hydrodynamic note](hydrodynamic-route.md) with \(\lambda=-3/2\), rather than the decoupled value \(\lambda=1\). This is a statement about that particular thermodynamic restriction, not the effective giant-quasiparticle coupling.

With an independent energy coordinate \(e=\langle h_x\rangle\) instead, the same local calculation gives

\[
\boxed{
j_m=\frac83mq+O(3),\qquad
j_E=q,\qquad
j_3=\frac12e-\frac23q^2+O(3).
}
\]

Here \(O(3)\) denotes terms of total degree at least three in \((m,e,q)\), on the three-parameter Gibbs manifold specified below. The apparent \(m^2\) term in the two-field equation is entirely carried by the energy response that the restriction omitted.

## Local continuity calculation

The commutator convention is \(\dot A=i[H,A]\). Since

\[
[h_x,h_{x+1}]=-i\,\mathbf S_x\cdot
(\mathbf S_{x+1}\times\mathbf S_{x+2}),
\]

one has \(\dot h_x=c_x-c_{x+1}\). The total energy current is therefore \(Q_3\), up to the harmless shift of its density label. The conservation \([H,Q_3]=0\) is established in the hydrodynamic note.

For the centered triple \(c_x\), the two outside interaction bonds contribute

\[
i[h_{x-2}+h_{x+1},c_x]=D_{x-1}-D_x.
\]

This follows directly by differentiating the left or right outer spin. The two internal bonds contribute only two-spin terms. Writing the three sites as \(a,b,c\), permutation algebra or the spin commutators give

\[
i[h_{ab},\chi_{abc}]=\frac12(h_{ac}-h_{bc}),\qquad
i[h_{bc},\chi_{abc}]=\frac12(h_{ab}-h_{ac}),
\]

where \(\chi_{abc}=\mathbf S_a\cdot(\mathbf S_b\times\mathbf S_c)\). Their sum is \((h_{ab}-h_{bc})/2\). Combining inside and outside contributions proves the current formula. In particular, the coefficient of \(D_x\) is one in this convention.

## Tracial contraction

Use the full normalized product trace and take the system size larger than every support entering the following contractions. The susceptibilities are

\[
\chi_m=\frac1L\tau(M^2)=\frac14,\qquad
\chi_e=\frac1L\tau(H^2)=\frac3{16},\qquad
\chi_3=\frac1L\tau(Q_3^2)=\frac3{32}.
\]

All cross susceptibilities vanish. The spin-current mixed derivative, already derived in the hydrodynamic note, is

\[
\tau(j_{m,x}MQ_3)=\frac1{16}.
\]

The new coefficients reduce to two short local computations.

First, the square of a three-spin chirality is

\[
\chi_{abc}^2=\frac3{32}
-\frac18\big(\mathbf S_a\cdot\mathbf S_b+
\mathbf S_a\cdot\mathbf S_c+\mathbf S_b\cdot\mathbf S_c\big).
\]

For example, this follows by decomposing three spin halves into total spin \(3/2\) and \(1/2\): chirality vanishes in the former and its square is \(3/16\) in the latter. Equivalently it follows by multiplying Pauli monomials.

In \(\tau(h_xQ_3^2)\), unequal chirality supports leave an unmatched traceless spin. The only surviving terms are the two equal triples containing the bond \((x,x+1)\). Each contributes \(-3/128\), so

\[
\tau(h_xQ_3^2)=-\frac3{64}.
\]

Second, in \(\tau(D_xQ_3^2)\), only the two orders of the adjacent chirality triples covering all four sites can survive. For sites \(0,1,2,3\), write

\[
D=(\mathbf S_0\cdot\mathbf S_2)(\mathbf S_1\cdot\mathbf S_3)
-(\mathbf S_0\cdot\mathbf S_3)(\mathbf S_1\cdot\mathbf S_2).
\]

The part of \(\chi_{012}\chi_{123}\) with a nonidentity spin on all four sites is

\[
-\frac14\left[
(\mathbf S_0\cdot\mathbf S_1)(\mathbf S_2\cdot\mathbf S_3)
+(\mathbf S_0\cdot\mathbf S_2)(\mathbf S_1\cdot\mathbf S_3)
\right].
\]

It follows from \(S^aS^b=\delta_{ab}/4+(i/2)\epsilon_{abc}S^c\). Tracing against \(D\) gives \(-3/512\). The reversed product gives the same number. Thus

\[
\tau(D_xQ_3^2)=-\frac3{256},\qquad
\boxed{\tau(j_{3,x}Q_3^2)=-\frac9{256}.}
\]

The remaining needed contractions are

| Contraction | Exact value | Reason |
| --- | --- | --- |
| \(\tau(j_{3,x}H)\) | \(3/32\) | Only \(h_x/2\) overlaps \(H\) |
| \(\tau(j_{3,x}M^2)\) | \(1/16\) | The two magnetization insertions pair with the bond |
| \(\tau(h_xH^2)\) | \(-3/32\) | Only the same bond cubed survives |
| \(\tau(D_xH^2)\) | \(0\) | The possible disjoint-bond pairing is orthogonal to \(D_x\) |
| \(\tau(D_xM^2)\) | \(0\) | Two one-site insertions cannot cover four sites |
| \(\tau(D_x^2)\) | \(3/64\) | Twelve orthogonal four-spin monomials |

Spin rotation, reflection, and time reversal eliminate the other mixed second derivatives needed here. Since all these local observables have zero trace and \(\tau(H)=\tau(M)=\tau(Q_3)=0\), the partition-function denominator does not alter their second-order coefficients.

## Parameter expansion and density coordinate

To retain energy independently, use

\[
\rho_{\theta,\mu,\nu}=Z^{-1}
\exp(\theta H+\mu M+\nu Q_3).
\]

The real parameter \(\theta\) is an energy chemical parameter, with sign opposite to the usual inverse temperature. The three charges commute. Their local Taylor coefficients at the tracial state stabilize with volume, so the following coefficients have unambiguous thermodynamic limits:

\[
\begin{aligned}
m&=\frac\mu4+\frac{\theta\mu}{8}+O(3),\\
e&=\frac{3\theta}{16}-\frac{3\theta^2}{64}
+\frac{\mu^2}{16}-\frac{3\nu^2}{128}+O(3),\\
q&=\frac{3\nu}{32}-\frac{3\theta\nu}{64}+O(3),\\
\langle j_m\rangle&=\frac{\mu\nu}{16}+O(3),\\
\langle j_3\rangle&=\frac{3\theta}{32}-\frac{3\theta^2}{128}
+\frac{\mu^2}{32}-\frac{9\nu^2}{512}+O(3).
\end{aligned}
\]

The coefficient \(\theta\nu\) in \(q\) equals \(\tau(HQ_3^2)/L=-3/64\); the coefficient \(\theta\mu\) in \(m\) follows from the two bonds touching the magnetization insertion. These identities also provide thermodynamic consistency checks on the local contraction.

The simplest conversion to density variables uses the exact decomposition \(j_3=h/2+D\). To second order,

\[
\langle D\rangle=-\frac{3\nu^2}{512}+O(3),
\]

so substituting only the linear relation \(\nu=32q/3+O(2)\) gives

\[
\langle j_3\rangle=\frac e2-\frac23q^2+O(3).
\]

In particular its second derivative with respect to magnetization at fixed \((e,q)\) vanishes at the origin. The two-parameter restriction \(\theta=0\) instead induces

\[
e=m^2-\frac83q^2+O(4).
\]

Substituting this into the energy-inclusive flux gives \(j_3=m^2/2-2q^2+O(4)\), explaining exactly where the apparent magnetization-square current comes from. Fixing the energy chemical parameter is not the same operation as retaining energy as an independent conserved density.

## Two-field comparison

On the restricted \(\theta=0\) manifold, define susceptibility-normalized fields

\[
u=\frac m{\sqrt{\chi_m}}=2m,\qquad
v=\frac q{\sqrt{\chi_3}}=\sqrt{\frac{32}{3}}\,q.
\]

Their quadratic fluxes are

\[
\left(g\,uv,\frac g2\big[u^2-\tfrac32v^2\big]\right),
\qquad g=\sqrt{\frac23}.
\]

Absorbing \(g\) into time units yields \(\lambda=-3/2\). The algebraic decoupling test in the hydrodynamic note therefore rules out constant linear decoupling for this naive two-charge closure.

This does not measure the giant-quasiparticle theory's \(\lambda\). The local \(Q_3\) density is a different candidate field, and the retained manifold is not closed under inhomogeneous dynamics. Already the energy-inclusive linear flux matrix on \((m,e,q)\) is

\[
A_{\{M,H,Q_3\}}=
\begin{pmatrix}
0&0&0\\
0&0&1\\
0&1/2&0
\end{pmatrix}.
\]

Its energy-current sector has nonzero projected velocities \(\pm1/\sqrt2\), rather than an isolated zero-velocity auxiliary field. These are eigenvalues of the displayed restricted thermodynamic matrix, not a claim that the full XXX Euler operator has only those modes.

## Coupling to the next conserved charge

The next local conserved charge can be chosen, up to an overall normalization and an additive constant, as

\[
Q_4=H-\frac12H_2-2\sum_xD_x,
\qquad H_2=\sum_x\mathbf S_x\cdot\mathbf S_{x+2}.
\]

This is the bulk boost derivative of \(Q_3\) with the sign convention \(i[B,H]=-Q_3\). It also agrees with [Borsi–Pozsgay–Pristyák, Appendix B, equation (B3)](https://arxiv.org/abs/1908.07320): their Pauli-normalized fourth charge is \(-8Q_4+L\). The corresponding first charges are \(Q_2^{\mathrm{there}}=2H-L/2\) and \(Q_3^{\mathrm{there}}=-4Q_3\). These conversions fix the charge convention without importing a tabulated current coefficient.

Define the conserved charge \(R_4=Q_4-H\), which is tracially orthogonal to \(H\), \(M\), and \(Q_3\). Orthogonality of two-spin and four-spin monomials gives

\[
\frac1L\tau(R_4^2)=\frac{15}{64},\qquad
\frac1L\tau(R_4J_3)=-\frac3{32},
\qquad J_3=\sum_xj_{3,x}.
\]

Thus an independent chemical potential for \(R_4\) changes the \(Q_3\) current already at first order. In independent density coordinates it contributes the nonzero linear coefficient

\[
\left.\frac{\partial\langle j_3\rangle}{\partial r_4}\right|_0
=\frac{-3/32}{15/64}=-\frac25.
\]

Even the energy-inclusive three-field tangent space therefore omits a conserved direction with a direct linear current overlap. This is a concrete microscopic obstruction to identifying the local energy-current density with a closed auxiliary velocity field.

## Exact algebra record

Run the saved calculation with

```sh
uv run research/xxx-stationary-kpz-scaling/work/local-current-algebra.py
```

The script represents operators as sparse Pauli polynomials with exact rational coefficients and the exact symbol \(i\). It returns the contraction values above, zero residual for the local continuity equation, and zero commutators \([H,Q_3]\), \([H,Q_4]\) on a nine-site periodic ring. Its supports are large enough to keep all local words distinct. These are checks of finite algebraic identities, not finite-size evidence for a long-time limit.

A comparison with a tabulated Pauli-normalized generalized current raised an ambiguity in the four-spin coefficient. The saved local calculation resolves the coefficient for the density fixed here: \(h/2+D\) leaves zero Pauli words in the continuity residual, while \(h/2+2D\) leaves 24. The analytic outside-bond derivation above gives the same answer. No conclusion about a different density gauge or an external formula is needed for this note.

The remaining task is to construct the actual coarse auxiliary field, project away or retain its coupling to the conserved hierarchy, and then derive its nonlinear current or memory. The local Hessian calculation supplies constraints on that construction, but it does not determine the stationary spin two-point limit.
