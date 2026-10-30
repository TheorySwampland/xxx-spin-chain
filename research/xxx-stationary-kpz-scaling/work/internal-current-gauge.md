# Internal current gauge

Date: 2026-10-29. Status: exact transfer-density and momentum-fiber identities, not independently reviewed. No numerical computation was performed.

## Result

The elementary spectral-defect construction of a higher-spin transfer density produces an endpoint gauge. Its adjoint gives the opposite endpoint. Consequently the standard Sutherland continuity construction, applied to these elementary densities, does not evade the full-current obstruction in [the slow-charge current calculation](slow-charge-current.md). Uniformly distributing each density over its supporting interval also has the same zero-momentum current as the midpoint gauge.

A further exact restriction concerns an auxiliary connection: a single SU(2)-invariant auxiliary insertion in the unperturbed paired transfer has no connected local density in the thermodynamic limit. A successful internal gauge must therefore involve more than that elementary insertion, or must control an actual temporal gauge. These statements do not exclude a different quasilocal gauge with a small full current.

## Endpoint selected by the spectral defect

Use the local doubled auxiliary matrices of [Ilievski, Medenjak and Prosen, arXiv:1506.05049v2, equations (11)–(15) and (19)](https://arxiv.org/html/1506.05049v2). Let \(s=a-1/2\), let the real rapidity be \(\lambda\), and set

\[
z_-= -\frac12+i\lambda,\qquad z_+=\frac12+i\lambda,
\qquad \tau=-(\lambda^2+a^2).
\]

Choose the auxiliary ordering in which the right singlet is annihilated. The local paired product is \(L_1(z_+)L_2(z_-)\); exchanging auxiliary row labels changes the alternative convention. Its tensor is

\[
\mathbb L^0=z_-z_+I+\boldsymbol s_1\cdot\boldsymbol s_2,
\qquad
\mathbb L^\alpha=i(\boldsymbol s_1\times\boldsymbol s_2)^\alpha
+z_-s_1^\alpha+z_+s_2^\alpha.
\]

Write \(\mathbb X^\alpha=\mathbb L^\alpha/\tau\), and let \(|0\rangle\) be the singlet in \(V_s\otimes V_s\). Then

\[
\mathbb X^0|0\rangle=|0\rangle,
\qquad
\mathbb X^\alpha|0\rangle=0\quad(\alpha=x,y,z).
\tag{1}
\]

Consider the local charge density obtained by differentiating the \(z_-\)-row Lax factor at physical site \(x\), with the other row fixed; its overall sign is fixed to the charge convention in the linked charge note. For a Pauli word supported on a finite interval, its thermodynamic coefficient is a matrix element of the tensor product between singlet boundary vectors. The identity transfer outside the interval converges to the singlet projector. If any nonidentity tensor lies strictly to the right of the derivative site, the rightmost such tensor annihilates the right singlet by (1). If the derivative hits an identity site strictly to the right of the word, its singlet action is scalar and the rightmost nonidentity tensor again annihilates the singlet.

Thus a nonzero connected coefficient requires that the derivative site be exactly the rightmost occupied site of the Pauli word. At that site,

\[
\partial_{z_-}\mathbb L^\alpha|0\rangle=s_1^\alpha|0\rangle,
\]

which supplies the spin-one endpoint. This is the endpoint mechanism behind the density formula (19) in the cited source. It proves that the elementary logarithmic-derivative density is right anchored, despite the finite-volume formula containing a transfer inverse or its paired-transfer approximation.

Differentiating the other row in the same paired order does not create an internal endpoint:

\[
\partial_{z_+}\mathbb L^\alpha|0\rangle
=s_2^\alpha|0\rangle=-s_1^\alpha|0\rangle.
\tag{2}
\]

It gives the same endpoint with the opposite connected coefficient. The left-anchored representative instead comes from the reversed or adjoint paired order, whose singlet annihilation identity acts on the left. Hermitian combinations of these elementary constructions therefore remain endpoint mixtures. The explicit full-current norm of those mixtures is evaluated in the linked slow-charge note.

A Sutherland identity computes a continuity current for the chosen density. It does not alter that density's anchoring merely by providing a different algebraic expression for the same continuity equation. At zero momentum, any square-summable current for a specified density is fixed up to the trivial scalar ambiguity: their difference would be invariant under one-site translation, hence has no nonzero connected density vector. Therefore an alternative Sutherland expression for this endpoint density cannot remove its connected full-current norm.

## Spatial redistribution only sees the first moment

Let \(q=\sum_{r\geq2}q_r\) be the anchored conserved density, where \(q_r\) has exact span \(r\). Distribute its translates using real weights \(w_{r,\ell}\) with

\[
\sum_\ell w_{r,\ell}=1,
\qquad m_r=\sum_\ell\ell w_{r,\ell}.
\]

The extensive charge is unchanged. Up to the fixed Fourier-sign convention, its density fiber is

\[
q_w(k)=\sum_r\phi_r(k)q_r,
\qquad
\phi_r(k)=\sum_\ell w_{r,\ell}e^{-ik\ell},
\]

\[
q_w(0)=q,
\qquad q_w'(0)=-i\sum_rm_rq_r.
\tag{3}
\]

Differentiating the exact momentum-fiber continuity equation gives

\[
j_w(0)=-Vq-\mathcal L(0)q_w'(0),
\tag{4}
\]

in the convention of [the current-gauge note](current-gauge-bound.md). Thus the full zero-momentum current depends on the redistribution only through its first spatial moment for each range component. Polynomially weighted density bounds in [the locality-rate note](charge-locality-rate.md) justify the derivative and generator domain for the distributions used here.

Both the average of the two endpoints and the uniform distribution over the \(r\) sites satisfy

\[
m_r=\frac{r-1}{2}.
\]

They therefore give exactly the same full current vector at zero momentum. Any other normalized redistribution with this mean has the same property. Such redistributions may change the finite-momentum current, but they cannot improve its zero-momentum norm. An internal coordinate depending on the Pauli labels or on intermediate auxiliary states would be a genuinely different gauge and is not covered by this argument.

## A single scalar auxiliary connection is null

There is an elementary obstruction to the simplest such auxiliary modification. Insert a fixed auxiliary endomorphism \(A\) at one cut of the unperturbed normalized paired transfer. Suppose it is SU(2) invariant:

\[
[A,\boldsymbol s_1+\boldsymbol s_2]=0.
\]

The singlet in \(V_s\otimes V_s\) has multiplicity one, so

\[
A|0\rangle=a_0|0\rangle.
\tag{5}
\]

Every connected local Pauli coefficient of this cut insertion has the form

\[
\langle0|\mathbb X^{\alpha_1}\cdots\mathbb X^{\alpha_j}
A\mathbb X^{\alpha_{j+1}}\cdots\mathbb X^{\alpha_r}|0\rangle.
\tag{6}
\]

If a nonidentity tensor occurs to the right of \(A\), the rightmost one kills the singlet by (1). If all those tensors are identities, (5) reduces the remaining matrix element to one without \(A\), and its rightmost nonidentity tensor again kills the singlet. Hence (6) vanishes whenever the physical word is nonidentity. Only the scalar coefficient \(a_0\) remains.

In particular, the familiar auxiliary tangent modification
\(\mathbb X^\alpha\mapsto\mathbb X^\alpha+[A,\mathbb X^\alpha]\)
does telescope as a gauge variation of the transfer product, but its associated one-cut scalar insertion has no connected local limit here. Averaging a nonscalar \(A\) over spin rotations gives the same conclusion for its scalar part. This argument concerns one auxiliary insertion in the unperturbed paired transfer; it does not cover multiple insertions or a transverse derivative of an already inserted transfer.

## A surviving transverse cut derivative

A concrete class is not excluded by the preceding argument. First insert \(A=f(\boldsymbol J^2)\), where \(\boldsymbol J=\boldsymbol s_1+\boldsymbol s_2\) and \(f(0)=0\), at an auxiliary cut. Then differentiate one spectral row transversely to the paired line before setting \((z_-,z_+)\) to their physical values. The derivative creates the usual right endpoint, while \(A\) acts on a nonvacuum intermediate auxiliary spin. For a word of span \(r\) and a cut after its \(j\)-th site, \(1\leq j\leq r-1\), the resulting coefficient is, with the normalization of \(Q_a=aX_{a-1/2}(\lambda)\),

\[
\boxed{
b_{A;r,j}^{\alpha_1\ldots\alpha_r}
=a\langle\psi_{\alpha_1}|
\mathbb X^{\alpha_2}\cdots\mathbb X^{\alpha_j}
A
\mathbb X^{\alpha_{j+1}}\cdots\mathbb X^{\alpha_{r-1}}
|\psi_{\alpha_r}\rangle.
}
\tag{7}
\]

An empty tensor product is the identity. The gauge density is located at the cut, so its two endpoints can lie on either side. The condition \(f(0)=0\) removes cuts outside the occupied interval. Formula (7) is generally nonzero: the spin-one endpoints and internal tensors can carry a nonzero auxiliary spin across the cut. It is an internal auxiliary-state weight, not a redistribution depending only on the physical span.

There is a quantitative locality bound for this class on the selected ray \(\lambda=a\). Let

\[
p_{a,2}=\frac{(a^2-1/4)^2}{12a^6},
\qquad
\gamma_a=\frac1{4a^2H_{2a-1}},
\]

as in the locality-rate note. The squared norm of a fixed-cut coefficient contracts the same nonvacuum singlet transfer \(\mathbb T_a\), with one insertion of \(A\otimes\overline A\). In its singlet basis this insertion is diagonal with entries \(|f(j(j+1))|^2\). Consequently

\[
\|b_{A;r,j}\|_2
\leq\sqrt{p_{a,2}}\,\|A\|
(1-\gamma_a)^{(r-2)/2}.
\]

After aggregating all cuts into a left-anchored density, the triangle inequality gives

\[
\boxed{
\|b_{A,r}\|_2
\leq(r-1)\sqrt{p_{a,2}}\,\|A\|
(1-\gamma_a)^{(r-2)/2}.
}
\tag{8}
\]

Thus a polynomial bound on \(\|A\|\) gives polynomially controlled range moments and an exponential HS tail. Hermitian and reflection projections preserve these bounds. Commuting with the nearest-neighbor Hamiltonian costs another polynomial range factor, so these gauge vectors lie in the required generator domain. This makes (7) an admissible family, although it does not yet show that any member reduces the current norm.

The exact local Sutherland identity fixes the algebraic optimization problem. For one auxiliary row, \(L_x(z)=z+\boldsymbol\sigma_x\cdot\boldsymbol s\), the permutation identity gives

\[
[h_{x,x+1},L_x(z)L_{x+1}(z)]
=\frac12\big[L_x(z)L'_{x+1}(z)-L'_x(z)L_{x+1}(z)\big].
\]

The factor \(1/2\) is from \(h=P/2-I/4\). Applying the product commutator rule to the two auxiliary rows and commuting factors on different physical sites yields

\[
\boxed{
[h_{x,x+1},\mathbb X_x\mathbb X_{x+1}]
=\frac12\big[\mathbb X_x\mathbb Y_{x+1}
-\mathbb Y_x\mathbb X_{x+1}\big],
\qquad
\mathbb Y=\tau^{-1}(\partial_{z_-}+\partial_{z_+})\mathbb L.
}
\tag{9}
\]

Here \(\tau\) is held fixed while forming the derivative. Differentiating a chosen normalization instead changes \(\mathbb Y\) by a scalar multiple of \(\mathbb X\), which cancels from (9). A cut insertion has the explicit two-site residual tensor

\[
\mathbb Z_A
=i[h,\mathbb X_1A\mathbb X_2]
-\frac i2(\mathbb X_1A\mathbb Y_2-\mathbb Y_1A\mathbb X_2).
\tag{10}
\]

All ordinary Sutherland terms away from the cut telescope. The remaining cut tensor and its transverse derivative generate the exact \(\delta b_A\). Thus the gauge-modified current is the full microscopic operator

\[
j_A=j_{\rm endpoint}-\delta b_A,
\qquad \delta=i[H,\cdot].
\tag{11}
\]

Equations (7)–(11) reduce this proposed improvement to a finite auxiliary matrix problem followed by the known singlet-transfer contractions. The follow-up [parity calculation](internal-gauge-parity.md) finds that the unweighted real scalar-cut family has the wrong reflection/time-reversal symmetry to reduce the midpoint current. A cut-position-antisymmetric modification survives that symmetry obstruction; its explicit local residual and finite-matrix Gram are derived in [the cut-Gram note](internal-cut-gram.md). However, the subsequent [low-weight current calculation](antisymmetric-cut-current.md) proves a positive full-current residual for the entire linear cut-position family as well.

## Remaining target

The desired estimate concerns the full microscopic continuity current, for example

\[
\|j_a(0)\|_0^2\leq C\frac{\|q_a\|_0^2}{a^2},
\]

together with a polynomially controlled spatial range and a finite-momentum modulus. The \(a^{-2}\) target should be applied specifically to the reflection-odd charge sector: the separate lower-current calculation finds a logarithmic obstruction for the unprojected charge. Neither the elementary spectral defect nor an undifferentiated scalar single-cut auxiliary connection supplies such a gauge. The unweighted transverse cut derivative (7) is ruled out by symmetry, and its linear cut-position-antisymmetric version is ruled out by an explicit output-sector residual. A construction with additional spatial or internal dependence, or a quantitative temporal gauge, remains necessary. A formula for mean current or for its conserved projection alone does not establish the required full-current estimate.
