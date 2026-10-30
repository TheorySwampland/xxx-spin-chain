# A bounded current map and local density gauges

Date: 2026-10-29. Status: exact tracial operator-Hilbert-space derivation, not independently reviewed. No numerical calculation was performed.

For the XXX normalization in the input, a canonical anchored density has an explicit full continuity current with squared susceptibility norm at most twice the charge norm. The conserved projection of the current obeys the same bound in every gauge. This removes the full-current-norm obstruction in charge-product variational bounds without assuming mixing or a finite diffusion coefficient.

## Translation fiber

Use normalized Pauli words as an orthonormal basis in the tracial operator Hilbert space. Exclude the identity word, and anchor every nonempty word at its leftmost occupied site. A word is uniquely a translation of an anchored finite pattern.

Fourier transforming the translation coordinate gives a momentum fiber \(\mathcal H(k)\), identified for all \(k\) with the same Hilbert space of anchored patterns. For local densities \(a,b\), their zero-momentum fiber pairing is the connected susceptibility form

\[
(a,b)_0=\sum_{x\in\mathbb Z}\tau(a^\dagger\tau_x(b)).
\tag{1}
\]

Spatial differences have zero fiber vector at \(k=0\). Passing to the quotient and completion gives the translation-summed Hilbert space used below. For quasilocal densities, (1) is understood whenever their local approximants converge in this norm.

Let \(\mathcal L(k)\) be the fiber of \([H,\cdot]\). Only two local actions can change the left anchor: creation on the bond immediately to its left, and removal of the leftmost spin on the first occupied bond. Each changes the anchor by one. Hence

\[
\boxed{
\mathcal L(k)=\mathcal L_{\rm stay}
+e^{-ik}T+e^{ik}T^\dagger.
}
\tag{2}
\]

All other bond commutators belong to \(\mathcal L_{\rm stay}\). The finite-pattern core is invariant. The usual linear-in-Pauli-weight generator bound gives analytic vectors on this core, so the fiber closures are self-adjoint. Their domains are common because their differences in (2) are bounded.

## Exact anchor-changing norm

Let the first nonidentity Pauli label be \(a\in\{x,y,z\}\), and leave the remaining tail fixed. The left-creation commutator is

\[
[\,\tfrac14\boldsymbol\sigma_{-1}\cdot\boldsymbol\sigma_0,
\,\sigma_0^a\,]
=-\frac i2\sum_{b,c}\epsilon_{abc}
\sigma_{-1}^b\sigma_0^c.
\]

After reanchoring, \(T\) sends the old first spin to an antisymmetric pair and shifts its tail by one site:

\[
T\,|a;\text{tail}\rangle
=-\frac i2\sum_{b,c}\epsilon_{abc}
|b,c;\text{shifted tail}\rangle.
\tag{3}
\]

Different first-spin labels and different tails have orthogonal images. Since
\(\sum_{b,c}\epsilon_{abc}\epsilon_{a'bc}=2\delta_{aa'}\),

\[
T^\dagger T=\frac12I,\qquad
\|T\|=\frac1{\sqrt2}.
\]

The anchor-removing term is its adjoint. Therefore

\[
\boxed{
V:=\partial_k\mathcal L(k)|_{k=0}
=-iT+iT^\dagger,\qquad
\|V\|\leq\sqrt2.
}
\tag{4}
\]

The bound is independent of the support length or Pauli weight of the density. This is an operator-fiber estimate at the tracial state, not a claim about a ground-state quasiparticle velocity.

## Conserved-current bound

Let \(q_x=\tau_x(q)\) obey a local continuity equation

\[
i[H,q_x]=j_{x-1}-j_x.
\tag{5}
\]

In particular \(\mathcal L(0)q(0)=0\). The fiber vectors of a local density can have a \(k\)-dependent anchoring phase; retain it when differentiating. Fourier transformation of (5) gives

\[
\mathcal L(k)q(k)=i(1-e^{-ik})j(k).
\]

Let \(P\) be the orthogonal projection onto \(\ker\mathcal L(0)\). Differentiation at zero and projection eliminate the anchoring derivative:

\[
Vq(0)+\mathcal L(0)q'(0)=-j(0),
\qquad
\boxed{Pj=-PVq.}
\tag{6}
\]

Thus

\[
\boxed{\|Pj\|_0^2\leq2\|q\|_0^2.}
\tag{7}
\]

For a finite collection of conserved densities \(q_i\), set
\(C_{ij}=(q_i,q_j)_0\) and
\(D^{\rm proj}_{ij}=(Pj_i,Pj_j)_0\).
Applying (7) to every linear combination proves the matrix inequality

\[
\boxed{D^{\rm proj}\leq2C.}
\tag{8}
\]

The sign in (6) follows the current convention in (5); the norm inequality is independent of that sign.

## Canonical gauge controls the full current

There is a stronger, direct version that needs no time averaging. Choose the physical density itself as the sum of its anchored Pauli words. Then \(q(k)=q\) is independent of \(k\). For a finite local density, moving a word to its left anchor changes the density by a finite spatial difference, so the extensive charge is unchanged.

Conservation means \(\mathcal L(0)q=0\), hence
\(\mathcal L_{\rm stay}q=-(T+T^\dagger)q\).
Before taking the zero-momentum quotient, the physical commutator is

\[
\delta q_0
=i\tau_{-1}(Tq)+i\mathcal L_{\rm stay}q+i\tau_1(T^\dagger q).
\]

Therefore an explicit continuity current is

\[
\boxed{
j_0^{\rm can}=i\big[Tq-\tau_1(T^\dagger q)\big],
\qquad
\delta q_x=j_{x-1}^{\rm can}-j_x^{\rm can}.
}
\tag{9}
\]

Its zero-fiber vector is \(i(T-T^\dagger)q=-Vq\). Consequently the **full** current Gram in this canonical gauge satisfies

\[
\boxed{D^{\rm can}\leq2C.}
\tag{10}
\]

Hermiticity and scalar SU(2) transformation properties are preserved. No reflection-symmetric choice of density is required.

The same construction applies to exponentially Hilbert–Schmidt-quasilocal densities: anchoring or aggregating translations costs at most polynomial factors in the support span, which preserve exponential Hilbert–Schmidt decay. The operators \(T,T^\dagger\) shift the range by at most one. The continuity equation holds in the corresponding Hilbert/graph limit. Operator-norm summability is not being assumed.

## Approximating the projected current by a local gauge

A density gauge does not change the extensive charge. For a local Hermitian \(b\), define

\[
q'_x=q_x+b_x-b_{x-1},\qquad
j'_x=j_x-\delta b_x,\qquad
\delta b=i[H,b].
\tag{11}
\]

Equation (5) continues to hold. In the susceptibility Hilbert space, \(q'=q\), whereas the current changes by a vector in the range of \(\delta\).

Conversely, the closure of this range is the orthogonal complement of the conserved subspace. A constructive approximation uses the Cesàro average

\[
j_T=\frac1T\int_0^T\alpha_s(j)\,ds.
\]

The mean-ergodic theorem gives \(j_T\to Pj\) in \(\|\cdot\|_0\). Put

\[
b_T=-\int_0^T(1-s/T)\alpha_s(j)\,ds.
\]

Integration by parts yields \(\delta b_T=j-j_T\), so (11) gives \(j'=j_T\). For a local current and every fixed finite \(T\), locality makes \(b_T\) quasilocal. More generally, for any current vector in the susceptibility Hilbert space, the integral defines a vector in the generator domain by the same identity. The finite-pattern Pauli core approximates it in graph norm. Thus actual local gauges approximate \(j_T\), and then \(Pj\), to arbitrary accuracy, without requiring operator-norm summability of an entire Hilbert–Schmidt-quasilocal charge series.

This argument supplies no rate as \(T\to\infty\). It requires neither a spectral gap nor decay of the current correlation. For a finite family, choose the gauges simultaneously to any prescribed Gram-matrix accuracy. Scalar SU(2) transformation properties and required discrete symmetries can be preserved by averaging the gauge over those symmetries.

## Use in a variational charge family

For each fixed finite family, the susceptibility matrix \(C\) and extensive contact overlaps are unchanged by a density gauge. The canonical construction (9) directly supplies the bound (10). A smooth spatial cutoff may be taken flat over the contact region, while the large-separation commutator cost uses this current Gram. Exponential Hilbert–Schmidt tails permit the same limit for the admitted quasilocal densities.

If one wants the smaller conserved-projection Gram instead, the optional mean-ergodic gauge construction uses this order of limits:

1. Fix the finite charge family and a finite local gauge approximation.
2. Take the low-frequency limit in the spatially smoothed variational bound.
3. Improve the gauge approximation.
4. Only then increase the charge family.

This permits replacing the full current Gram by \(D^{\rm proj}\) without a uniform finite-frequency gauge claim. It is unnecessary for the bound \(D\leq2C\), already provided by the canonical current.

For example, the finite-family expression derived in [conserved-charge dressing](conserved-charge-dressing.md),

\[
2\sqrt2\,A^{\mathsf T}C^{-1/2}
\left[I+2C^{-1/2}DC^{-1/2}\right]^{-1/2}
C^{-1/2}A,
\]

is bounded below in the canonical gauge by

\[
\boxed{2\sqrt{\frac25}\,A^{\mathsf T}C^{-1}A.}
\tag{12}
\]

A singular \(C\) is handled on the span of independent charge vectors. Equation (12) uses the finite-family variational expression and its charge locality assumptions; (2)–(10) supply its current bound directly. The charge family is fixed before taking the low-frequency limit and then enlarged, so no estimate uniform in the size of the family is asserted.

A divergent sequence of static capacities \(A^{\mathsf T}C^{-1}A\), established for genuinely quasilocal conserved charges with controlled contact overlaps, forces a divergent Abel current response. The linked conserved-charge construction proves the needed sparse capacity and charge admissibility directly. This does not determine a power law or the momentum-dependent KPZ profile; no conjectured closed all-spin kernel is used.
