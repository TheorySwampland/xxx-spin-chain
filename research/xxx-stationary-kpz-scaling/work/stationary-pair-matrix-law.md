# A finite matrix law for the stationary rapidity tangent

Date: 2026-10-29. Status: exact consequence of the proved sequential carrier embedding and finite RLL exchange, with a bounded semiclassical cutoff calculation; not independently reviewed. No numerical computation was performed.

The full noncommutative law of two stationary same-input boundary spins has an exact realization in two independent finite auxiliary factors. For equal auxiliary sizes, this identifies the rapidity derivative itself as an embedded finite matrix, including at coincident labels. No differentiation of an infinite spatial tail is needed for this fixed-size statement.

## The same-input pair in a sequential cut

Fix shifted auxiliary size \(a=s+1/2\), a spatial cut \(x\), and real rapidities \(\lambda,\mu\). Let \(S_1,S_2\) be independent spin-\(s\) generators on \(V_s\otimes V_s\), with normalized product trace \(\operatorname{tr}_{s,s}\).

The [sequential carrier embedding](two-carrier-gauge-algebra.md) is a trace-preserving unital \(*\)-homomorphism

\[
\iota_{\lambda,\mu;x}:M_{2a}\otimes M_{2a}
\longrightarrow\mathcal M_{[x,\infty)}
\]

such that

\[
\iota_{\lambda,\mu;x}(S_1^\alpha)=B_{a,\lambda;x}^\alpha,
\qquad
\iota_{\lambda,\mu;x}(S_2^\alpha)
=\theta_{a,\lambda}(B_{a,\mu;x}^\alpha).
\tag{1}
\]

The two image algebras commute and have product trace. These sequential variables are independent; the original same-input pair need not commute or be independent.

Let \(P_J\), \(J=0,1,\ldots,2s\), project onto total spin \(J\), and define

\[
R_a(\zeta)
=\sum_{J=0}^{2s}
\left[\prod_{u=J+1}^{2s}\frac{\zeta+iu}{\zeta-iu}\right]P_J.
\tag{2}
\]

The exact two-train exchange gives

\[
\boxed{
B_{a,\mu;x}^\alpha
=\iota_{\lambda,\mu;x}
\left(R_a(\lambda-\mu)S_2^\alpha
R_a(\lambda-\mu)^\dagger\right).
}
\tag{3}
\]

Thus, for every noncommutative polynomial \(P\),

\[
\boxed{
\tau\!\left(P(B_{a,\lambda;x},B_{a,\mu;x})\right)
=\operatorname{tr}_{s,s}\!
\left[P(S_1,R_a(\lambda-\mu)S_2R_a(\lambda-\mu)^\dagger)\right].
}
\tag{4}
\]

This is a statement about the entire pair law, not just its mixed second moment. It follows from the full finite matrix-algebra embedding and the exact local RLL relation before taking the common tail limit. In particular it does not infer higher moments from the Racah covariance kernel.

The same construction holds for unequal auxiliary sizes with the corresponding fused \(R\) matrix. Equal sizes are used below to differentiate one stationary family.

## Coincident labels are regular in sequential coordinates

Let \(\mathsf F\) interchange the two equal-spin tensor factors. Its eigenvalue in total-spin sector \(J\) is \((-1)^{2s-J}\), which is also the value of the product in (2) at zero. Therefore

\[
R_a(0)=\mathsf F,
\qquad R_a(0)S_2^\alpha R_a(0)^\dagger=S_1^\alpha.
\tag{5}
\]

The sequential embedding (1) continues to exist at \(\mu=\lambda\). It then consists of the independent factors \(B_{a,\lambda;x}\) and \(\theta_{a,\lambda}(B_{a,\lambda;x})\). The original same-input pair collapses to one spin algebra through (5), as it should. There is no loss of the sequential tensor factorization at this point.

For \(h=\mu-\lambda\), define the finite matrix difference

\[
E_h^\alpha
=R_a(-h)S_2^\alpha R_a(-h)^\dagger-S_1^\alpha.
\]

Equations (1), (3), and (5) give

\[
\boxed{
B_{a,\lambda+h;x}^\alpha-B_{a,\lambda;x}^\alpha
=\iota_{\lambda,\lambda+h;x}(E_h^\alpha),
\qquad E_0^\alpha=0.
}
\tag{6}
\]

Since a unital homomorphism from a full matrix algebra is injective, it is isometric in operator norm. It also preserves every normalized Schatten \(L^p\) norm and singular-value distribution. Consequently (6) proves, exactly for each finite \(a\),

\[
\|B_{a,\lambda+h;x}^\alpha-B_{a,\lambda;x}^\alpha\|_{p,\tau}
=\|E_h^\alpha\|_{p,\operatorname{tr}_{s,s}}
\quad(0<p\leq\infty).
\tag{7}
\]

The finite matrix on the right is smooth in real \(h\). In particular the boundary-spin curve is locally operator-norm Lipschitz at fixed \(a\), even though its individual embeddings need not lie in the norm-quasilocal spin algebra.

## Exact derivative matrix and sign

Write \(H_J=\sum_{u=1}^J u^{-1}\), with \(H_0=0\), and use the same symbol for the scalar function of the total-spin operator. The logarithmic derivative of (2) is

\[
\mathsf P_a(\zeta)
=iR_a(\zeta)^\dagger\partial_\zeta R_a(\zeta),
\qquad
\mathsf P_a(0)=2(H_{2s}I-H_J).
\]

Because \(\zeta=-h\), differentiation of the conjugation in (6) gives

\[
\left.\frac{d}{dh}E_h^\alpha\right|_{h=0}
=i[\mathsf P_a(0),S_1^\alpha]
=-i[2H_J,S_1^\alpha].
\tag{8}
\]

Set

\[
\boxed{T_a^\alpha:=-i[2H_J,S_1^\alpha].}
\tag{9}
\]

The sign in (9) uses exactly the convention (2) and \(\lambda-\mu\) in (3). Reversing that spectral difference reverses the displayed derivative sign.

To justify differentiation of the physical observable, note first from (7) that \(B_{a,\mu;x}\) is operator-norm continuous in \(\mu\). Hence (1), the isometry of \(\theta_{a,\lambda}\), and polynomial multiplication show that \(\iota_{\lambda,\mu;x}(X)\) is operator-norm continuous in \(\mu\) for each fixed finite matrix \(X\). Since \(E_h/h\to T_a\) in finite-dimensional operator norm,

\[
\begin{aligned}
&\left\|
\frac{B_{a,\lambda+h;x}^\alpha-B_{a,\lambda;x}^\alpha}{h}
-\iota_{\lambda,\lambda;x}(T_a^\alpha)
\right\|_{\rm op}\\
&\quad\leq
\|E_h^\alpha/h-T_a^\alpha\|_{\rm op}
+\|\iota_{\lambda,\lambda+h;x}(T_a^\alpha)
-\iota_{\lambda,\lambda;x}(T_a^\alpha)\|_{\rm op}
\longrightarrow0.
\end{aligned}
\]

Therefore the exact stationary derivative is

\[
\boxed{
\partial_\lambda B_{a,\lambda;x}^\alpha
=\iota_{\lambda,\lambda;x}(T_a^\alpha)
}
\tag{10}
\]

in operator norm for every fixed finite auxiliary size. In particular its entire tracial law, jointly with the two sequential boundary spins, is a finite matrix law. Its one-point distribution is independent of the base rapidity \(\lambda\) and the cut \(x\).

For the giant scaling \(\lambda=y/\delta\), \(N_\delta=B_{a,\lambda}/a\), and \(\xi_\delta=\delta a\), this gives

\[
\partial_yN_\delta^\alpha
=\frac1{\xi_\delta}\iota_{\lambda,\lambda}(T_a^\alpha).
\tag{11}
\]

Thus uniform stationary \(L^p\) control reduces to finite matrix estimates for (9). The known logarithmic second moment from [rapidity differentiation](rapidity-flow-limit.md) is consistent with this representation; it does not obstruct estimates for \(p<2\).

## Exact finite-window sequential law

The same representation is available on any finite spatial interval without first differentiating or removing a remote boundary. At its right endpoint, the two sequential matrix factors have product normalized trace and lie in the right half-chain. They are therefore independent of all physical input spins strictly to their left.

The exact recursion of the sequential embedding is

\[
\iota_{\lambda,\mu;x}(X)
=\iota_{\lambda,\mu;x+1}
\left[(U_{2,x}U_{1,x})^\dagger X(U_{2,x}U_{1,x})\right],
\tag{11a}
\]

with the physical spin at \(x\) retained outside the tail embedding. Iterating (11a) expresses every mixed moment on a finite interval, jointly with its physical input spins, as a finite product-trace calculation with two independent auxiliary spins at the right endpoint. This statement also holds at \(\lambda=\mu\).

Thus a stationary finite-window sequential-carrier limit can be studied directly as a finite-horizon two-stage quantum circuit with product-tracial initial auxiliary state. In a continuum formulation, the first carrier is driven by the input noise and the second by the first carrier's output noise. The exact representation eliminates a remote-tail derivative estimate from that formulation; a diffusion-limit proof for the composite circuit remains a separate step from the matrix identities here.

## A bounded semiclassical cutoff

There is an explicit classical candidate in the same sequential coordinates. Put

\[
n_i=S_i/a,
\qquad
K_a=\frac{(S_1+S_2)^2}{a^2}
=2\left(1-\frac1{4a^2}\right)I+2n_1\cdot n_2.
\]

The exact commutator is

\[
\boxed{[K_a,S_1^\alpha]=2i(n_1\times n_2)^\alpha.}
\tag{12}
\]

For a fixed smooth function \(g\) on the spectrum interval, the commutator
\(-i[g(K_a),S_1]\) therefore has bounded semiclassical symbol

\[
2g'(|n_1+n_2|^2)(n_1\times n_2).
\tag{13}
\]

This follows directly for polynomials from the Leibniz rule: the normalized spin commutators are \(O(a^{-1})\), so all orders of the bounded factors have the same limit. Extension to \(C^1\) functions can be controlled using the adjacent-total-spin selection rule for \(S_1\). Indeed only \(J\to J,J\pm1\) blocks occur, and the difference of two functions in the commutator is bounded by their derivative difference times the adjacent \(K_a\)-eigenvalue gap. That gap is \(2(J+1)/a^2\), while each spin block has norm at most \(a\). Hence the commutator approximation is uniform in \(a\) under \(C^1\) polynomial approximation.

Away from \(J/a=0\), the adjacent differences of \(2H_J\) agree uniformly with those of \(\log K_a\), up to errors vanishing as \(a\to\infty\). Applying (13) with a smooth cutoff of \(\log\) near zero identifies the tangent symbol outside the antipodal set:

\[
\boxed{
T(n_1,n_2)
=\frac{2n_1\times n_2}{|n_1+n_2|^2}.
}
\tag{14}
\]

The sequential spins converge under product normalized trace to independent uniform unit vectors. Conditional on \(n_1\), their dot product \(z=n_1\cdot n_2\) is uniform on \([-1,1]\), and

\[
|T|^2=\frac{1-z}{1+z}.
\]

Consequently the formal limiting squared radius has density

\[
\frac{dr}{(1+r)^2},\qquad r\geq0,
\tag{15}
\]

and its direction is uniform in the tangent plane to \(n_1\). This is the heavy-tailed stationary tangent law after the factor \(\xi^{-1}\) in (11).

Equation (13) proves the bounded cutoff limit. Removing the low-total-spin cutoff requires a uniform singular-value or \(L^p\) estimate for (9); that is an additional finite-matrix estimate, not a conclusion from the covariance cusp. Likewise, matching the derivative jointly with an entire physical-noise path requires the corresponding joint limit of the sequential carrier coordinates. The present exact representation supplies the stationary finite-size derivative and eliminates an infinite-tail differentiation step from those remaining questions.
