# Cancellation in the scalar-current tail

Date: 2026-10-29. Status: analytic finite-spin detector identity and source-specific absorption estimate, not independently reviewed. No numerical computation was performed.

The scalar-current estimate in [the original tail construction](scalar-current-tail.md) can be strengthened to

\[
\boxed{
\sup_k\|\kappa_{a,N}^{g}(k)\|_k^2
\leq C\left[\frac1N+\frac1a+
\frac{N^3\log(2aN)}{a^2}\right],
\qquad 2\leq N\leq a.
}
\tag{1}
\]

Here the charge is still \(Q_a=aX_{a-1/2}(a)\), the transformation is still \(\Theta=\theta_{a,0}\), and the current is the full continuity current of the averaged density. The same estimate holds after odd-reflection projection. Choosing

\[
N\asymp\left[\frac{a^2}{\log(2a)}\right]^{1/4}
=a^{1/2}[\log(2a)]^{-1/4}
\]

gives

\[
\boxed{
\sup_k\|\kappa_{a,N}^{g}(k)\|_k^2
\leq C a^{-1/2}[\log(2a)]^{1/4}.
}
\tag{2}
\]

Two improvements enter. The apparent \(a^{-1}\) detector contribution cancels in the exact two-site target-row algebra. Also, absorption of the source's product of two-carrier intertwiners costs only a polynomial prefactor, so the full auxiliary dimension need not enter its relaxation estimate. The old bounds remain valid but are weaker than (1).

## Exact target-row algebra

Let the target auxiliary spin be \(s=a-1/2\), with generators \(\boldsymbol S\) and Casimir \(c_a=a^2-1/4\). On the two physical sites define

\[
A=\frac12+\boldsymbol\sigma_0\cdot\boldsymbol S,
\qquad
B=\frac12+\boldsymbol\sigma_1\cdot\boldsymbol S,
\qquad
P=A+B,\quad Q=A-B.
\]

Then

\[
A^2=B^2=a^2I,\qquad
\{P,Q\}=0,\qquad
[A,B]=-PQ,
\]

\[
Z:=-i[A,B]=4\boldsymbol j_0\cdot\boldsymbol S,
\qquad
P^2+Q^2=4a^2I.
\tag{3}
\]

There are two further identities specific to the physical spin one-half pair:

\[
\boxed{P^2Q=Q,\qquad \|Q^2P\|_{\mathrm{op}}=4c_a.}
\tag{4}
\]

To see them, decompose the physical pair into singlet and triplet sectors. The operator \(Q\) is odd under their interchange and is invariant under simultaneous rotations of the physical and auxiliary spins. It connects only the singlet total-spin-\(s\) block to the triplet total-spin-\(s\) block. On these two blocks \(P=1+2\boldsymbol T\cdot\boldsymbol S\), where \(\boldsymbol T=\boldsymbol S_0+\boldsymbol S_1\), has eigenvalues \(+1\) and \(-1\). Thus \(P^2Q=Q\). On the active block, \(Q^2=4a^2-1=4c_a\); on its orthogonal complement \(Q=0\). This also proves the norm assertion in (4).

For a target rapidity \(\lambda\), put \(D=a^2+\lambda^2\) and

\[
W_a=U_{a,0}U_{a,1}
=\frac{(A+i\lambda)(B+i\lambda)}D.
\]

Multiplying this finite expression and reducing with (3)–(4) gives

\[
\boxed{
W_aZW_a^\dagger
=\left(1-\frac{2\lambda^2}{D^2}\right)Z
+\frac{\lambda(2D-1)}{D^2}Q
+\frac{\lambda}{D^2}Q^2P.
}
\tag{5}
\]

In particular, on the selected ray \(\lambda=a\), the normalized current \(\ell=a^{-1}\boldsymbol j_0\cdot\boldsymbol S=Z/(4a)\) obeys

\[
\boxed{
W_a\ell W_a^\dagger
=\left(1-\frac1{2a^2}\right)\ell
+\frac{4a^2-1}{16a^4}Q
+\frac1{16a^4}Q^2P.
}
\tag{6}
\]

The final term already has operator norm at most \(1/(4a^2)\). The middle term still has a single physical Pauli factor, so its trace through the probe rows supplies another small factor. Estimating the target-spin displacement before retaining this structure would lose that factor.

## Detector Hilbert–Schmidt norm

Use \(m\) zero-rapidity probe rows, all with spin \(a-1/2\), and let \(W_{\mathrm{bath}}\) be their two-site train. The composite detector from the original tail construction is

\[
D_m=\operatorname{tr}_{0,1}
\left[W_{\mathrm{bath}}W_a\ell W_a^\dagger
W_{\mathrm{bath}}^\dagger\right].
\tag{7}
\]

Reordering the rectangular train gives precisely this row order. The target auxiliary spin commutes with every bath gate. We estimate the three terms of (6) separately.

For the main term, let \(Q_m^\alpha\) be the vector-current source in [the iterated-current construction](iterated-current-gauge.md), and let \(\Pi\) reverse the probe order. Physical site interchange together with probe reversal takes the Hermitian zero-rapidity train to its adjoint and reverses \(\boldsymbol j_0\). Therefore

\[
\operatorname{tr}_{0,1}
(W_{\mathrm{bath}}j_0^\alpha W_{\mathrm{bath}}^\dagger)
=-\Pi Q_m^\alpha\Pi.
\tag{8}
\]

The target factor has independent normalized trace. Rotational covariance and the exact vector-source norm give

\[
\left\|\frac1a\sum_\alpha
(-\Pi Q_m^\alpha\Pi)S^\alpha\right\|_2^2
=\frac{c_a}{a^2}\|Q_m^z\|_2^2
\leq\frac{m^2}{9a^4}.
\tag{9}
\]

This uses the Hilbert–Schmidt norm of the marker, rather than its weaker operator-norm estimate.

For the \(Q\) term, write the bath in columns as \(W_{\mathrm{bath}}=V_0V_1\). Tracing the image of \(\sigma_0^\alpha\) leaves its one-site affine source. Tracing the image of \(\sigma_1^\alpha\) gives a unital auxiliary channel applied to that source. The one-row affine coefficients obey \(\|A_i\|\leq1+1/a\) and \(\|v_i\|\leq2/a\), including their three-dimensional vector indices. Hence, for \(m\leq a\), both partial traces have operator norm at most

\[
C\sum_{r=0}^{m-1}(1+1/a)^r/a
\leq Cm/a.
\]

Since \(Q=(\boldsymbol\sigma_0-\boldsymbol\sigma_1)\cdot\boldsymbol S\), its bath trace has operator norm at most \(Cm\). Its coefficient in (6) is \(O(a^{-2})\). The last term of (6) remains \(O(a^{-2})\) under the bath channel by unital complete positivity. Together with (9), this proves

\[
\boxed{
\|D_m\|_2\leq C\frac{m+1}{a^2},
\qquad 0\leq m\leq a.
}
\tag{10}
\]

Also \(D_0=0\) exactly: it is an SU(2)-invariant centered matrix in one irreducible auxiliary algebra. Thus there is no fixed-\(m\) detector term of order \(a^{-1}\).

## Absorption of the actual scalar source

Retain the exact source and channel from the original construction:

\[
S_m=R_mX_mR_m^\dagger,
\qquad
X_m=\frac1a\sum_\alpha Q_m^\alpha S^\alpha,
\]

\[
\mathcal E_m(X)=\operatorname{tr}_{1/2}
\left[V_m^\dagger(I\otimes X)V_m\right],
\qquad
V_m=U_{b_m}\cdots U_{b_1}U_a.
\tag{11}
\]

Here \(R_m\) is a product of \(m\) fused intertwiners, each acting on the target and one probe. It is essential that each factor acts on only two auxiliary algebras, even though the product acts on all \(m+1\) of them.

Let \(n=m+1\). The mixed-row version of [composite generator absorption](composite-carrier-gap.md), with the target one-row gap at rapidity \(a\), gives two trace-preserving embeddings \(Z_{n,L}\) and \(\iota_n\) such that

\[
\|Z_{n,L}(S_i^\alpha)-\iota_n(S_i^\alpha)\|_2
\leq Cna^3e^{-\beta L},
\qquad \beta=(Ca^2n)^{-1}.
\tag{12}
\]

The constant is absolute; only the earlier one-row gap changes by a fixed factor. Both maps are \(*\)-homomorphisms. A representation matrix of \(SU(2)\) is an exponential of a spin generator with bounded rotation angle, so Duhamel's formula transfers (12) to a rotation on one factor. Telescoping two such rotations gives the same bound, up to a fixed constant, for a product rotation on any two selected factors.

For any matrix \(Y\) on those two factors, product-group Schur orthogonality gives

\[
Y=d^4\int_{SU(2)^2}
\operatorname{tr}_{d^2}(V(g)^\dagger Y)V(g)\,dg,
\qquad d=2a,
\]

\[
\int|\operatorname{tr}_{d^2}(V(g)^\dagger Y)|^2\,dg
=d^{-4}\|Y\|_2^2.
\]

Thus Cauchy–Schwarz costs only \(d^2\), rather than \(d^n\), and proves

\[
\boxed{
\|Z_{n,L}(Y)-\iota_n(Y)\|_2
\leq Cna^5e^{-\beta L}\|Y\|_2
}
\tag{13}
\]

for every two-factor matrix. In particular, each fused intertwiner has \(\|Y\|_2=\|Y\|_{\mathrm{op}}=1\). Telescoping the \(m\) unitary factors yields

\[
\|Z_{n,L}(R_m)-\iota_n(R_m)\|_2
\leq Cmn a^5e^{-\beta L}.
\tag{14}
\]

No differentiability or low-degree polynomial approximation of the fused \(R\) matrix is needed.

The vector source \(Q_m\) has the explicit matrix-product formula in the composite absorption note. Its two small factors obey \(\|A_i'\|\leq3/a\), \(\|v_i\|\leq2/a\), while every other factor has norm at most \(1+1/a\). For \(2\leq m\leq a\), that formula and (12) give

\[
\|Q_m\|_{\mathrm{op}}\leq Cm^2/a^2,
\qquad
\|Z_{n,L}(Q_m)-\iota_n(Q_m)\|_2
\leq Cnm^3e^{-\beta L}.
\tag{15}
\]

The proof is the earlier product telescoping argument, with \(n=m+1\) rows in the generator bound and \(m\) probe factors in the source polynomial. Consequently

\[
\|X_m\|_{\mathrm{op}}\leq Cm^2/a^2,
\qquad
\|Z_{n,L}(X_m)-\iota_n(X_m)\|_2
\leq Cnm^3e^{-\beta L}.
\tag{16}
\]

Using (14) on the two outside unitary factors in \(S_m=R_mX_mR_m^\dagger\), and (16) on its middle factor, now gives

\[
\|Z_{n,L}(S_m)-\iota_n(S_m)\|_2
\leq Cnm^3a^3e^{-\beta L}.
\tag{17}
\]

The exact source norm is unchanged by \(R_m\):

\[
\|S_m\|_2^2=\frac{c_a}{a^2}\|Q_m^z\|_2^2,
\qquad
c\frac m{a^2}\leq\|S_m\|_2\leq C\frac m{a^2}
\quad(2\leq m\leq a).
\tag{18}
\]

The lower inequality follows from the established exact vector-source sum, not from an assumed nonzero scalar component. Taking physical trace in (17), using centeredness of \(S_m\), and combining with channel contractivity proves

\[
\boxed{
\|\mathcal E_m^LS_m\|_2
\leq\|S_m\|_2
\min\{1,K_{a,m}e^{-\beta L}\},
\qquad K_{a,m}\leq Cn m^2a^5.
}
\tag{19}
\]

Only a polynomial relative prefactor appears. Summing the contraction envelope therefore gives

\[
\boxed{
\sum_{L\geq0}\|\mathcal E_m^LS_m\|_2
\leq Ca^2(m+1)\log(2am)\|S_m\|_2.
}
\tag{20}
\]

This is a bound on the actual scalar source orbit. It does not improve the operator-norm inverse on the complete centered auxiliary algebra.

## Complete tail and averaged current

The exact offsite formula remains

\[
C_m(x)=\langle D_m,\mathcal E_m^{x-2}S_m\rangle,
\qquad x\geq2.
\]

Combining (10), (18), and (20) yields

\[
\boxed{
\sum_{x\geq2}|C_m(x)|
\leq C\frac{m^3\log(2am)}{a^2},
\qquad 2\leq m\leq a.
}
\tag{21}
\]

The \(m=1\) tail is zero because \(Q_1=0\). The absolute sum in (21) controls every spatial Fourier phase.

The already established local contacts satisfy

\[
C_m(0)=\frac{C_a}{2}\gamma_a^m+O(a^{-1}),
\qquad |\gamma_a|\leq\frac35,
\qquad |C_m(1)|\leq C/a,
\]

uniformly in the number of transformations. Inserting these and (21) into the exact Cesàro norm, and using \(\sum_{m<N}(N-m)m^3\leq CN^5\), gives

\[
\sup_k\left\|\frac1N\sum_{m<N}\Theta^m\ell_a(k)\right\|_k^2
\leq C\left[N^{-1}+a^{-1}
+N^3a^{-2}\log(2aN)\right].
\]

The canonical correction \(q_{a,x+1}/(2a)\) has squared norm at most \(C/a^2\) after averaging. Adding it proves (1). Odd-reflection projection preserves the same supremum bound, exactly as in the original construction.

## Gauge scale and scope

The [existing gauge and locality bounds](scalar-gauge-locality.md) apply to the new iteration count without changing their proofs. They give

\[
\|\chi_{a,N}\|_{\mathrm{op}}\leq CNa,
\qquad
H_\chi:=\sup_k\|\chi_{a,N}(k)\|_k^2
\leq CN^2a^4\log(2a),
\]

and exponential HS range tails with length \(O(Na^2)\) and polynomial prefactors. At the choice in (2), these become

\[
\boxed{
H_\chi\leq Ca^5[\log(2a)]^{1/2},
\qquad
L_{\mathrm{tail}}\leq Ca^{5/2}[\log(2a)]^{-1/4}.
}
\tag{22}
\]

The density operator and density-fiber norms remain uniformly bounded. For a polynomially small truncation tolerance, the effective support acquires one additional logarithm. The new current estimate is therefore compatible with the quantitative product trial and its finite-momentum counterpart.

This result improves an explicit full-current gauge. It establishes neither an optimal scalar-current decay rate nor a physical-time scaling law. No cancellation of the spatial tail's sign, no conserved-current projection, and no unproved temporal mixing estimate has been used.
