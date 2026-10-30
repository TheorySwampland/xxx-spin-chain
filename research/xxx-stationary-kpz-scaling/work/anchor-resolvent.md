# Anchored span resolvent and shift obstruction

Date: 2026-10-29. Status: exact operator-Hilbert-space derivation, not independently reviewed. No numerical calculation was performed.

The anchored-pattern generator has two useful radial descriptions. Support span gives an exact operator-valued half-line Jacobi problem with uniformly bounded off-diagonal blocks. It yields a cutoff estimate uniform in momentum, directly applicable to the scaled density resolvent. The pure-isometry coordinate associated with anchor creation is different: its internal generator has nonzero matrix elements from arbitrarily large depth back to the wandering subspace. That coordinate is not a finite-band Jacobi or Toeplitz reduction.

Neither construction identifies the low-frequency Weyl function required for the stationary KPZ profile. They specify a controlled approximation and a precise obstruction to reducing it to a single radial channel.

## Anchored pattern and support span

Use the anchored Pauli-pattern Hilbert space in [the current-gauge note](current-gauge-bound.md). A nonempty word has its first nonidentity factor at site zero. Let its span \(r\) be one plus its rightmost occupied site, and denote the span subspace by \(\mathcal H_r\).

Its dimensions are

\[
\dim\mathcal H_1=3,\qquad
\dim\mathcal H_r=9\,4^{r-2}\quad(r\geq2).
\tag{1}
\]

Both endpoint labels must be nonidentity; each interior site has four Pauli choices. Thus
\(\dim\bigoplus_{r=1}^N\mathcal H_r=3\,4^{N-1}\).

A nearest-neighbor commutator can increase or decrease the span by at most one. A decrease of the left endpoint is possible only when the next site is occupied, so reanchoring also changes the span by exactly one. Hence

\[
\mathcal L(k)=
\begin{pmatrix}
D_1&B_1(k)^\dagger&0&\cdots\\
B_1(k)&D_2&B_2(k)^\dagger&\cdots\\
0&B_2(k)&D_3&\cdots\\
\vdots&\vdots&\vdots&\ddots
\end{pmatrix}.
\tag{2}
\]

Here \(D_r\) is independent of momentum and contains the internal commutators that preserve both endpoints. It is a finite-dimensional self-adjoint matrix with

\[
\|D_r\|\leq r-1,\qquad D_1=D_2=0.
\]

Let \(T_r\) be creation immediately to the left followed by reanchoring, and \(S_r\) creation immediately to the right. Then

\[
B_r(k)=S_r+e^{-ik}T_r,\qquad
T_r^\dagger T_r=S_r^\dagger S_r=\frac12I_{\mathcal H_r},
\]

\[
\boxed{\|B_r(k)\|\leq\sqrt2\quad\text{for every }r,k.}
\tag{3}
\]

The norm identities follow from the antisymmetric pair map at the endpoint, as in the explicit local algebra in [the fusion-defect note](fusion-defect-resolvent.md). The two images can interfere; they must not be treated as orthogonal.

If \(B(k)=\sum_rB_r(k)\) denotes the span-raising operator, its domain and range blocks are orthogonal, so \(\|B(k)\|\leq\sqrt2\). Therefore

\[
\mathcal L(k)=D+B(k)+B(k)^\dagger,
\qquad D=\bigoplus_{r\geq1}D_r,
\tag{4}
\]

is a bounded off-diagonal perturbation of a self-adjoint direct sum. The finite-pattern core is a common core for all \(k\).

## Boundary Weyl function

For a normalized one-spin source \(q=|a\rangle\in\mathcal H_1\), define

\[
R(k,z)=\langle q,(z-i\mathcal L(k))^{-1}q\rangle,\qquad z>0.
\]

This is the exact density resolvent already used in [the equivalent criterion](resolvent-criterion.md).

Let \(G_r(k,z)\) be the first diagonal resolvent block of the tail starting at span \(r\). Schur complementation gives

\[
\boxed{
G_r(k,z)=
\left[
zI-iD_r+B_r(k)^\dagger G_{r+1}(k,z)B_r(k)
\right]^{-1}.
}
\tag{5}
\]

At a finite span cutoff \(N\), the terminal block is
\((zI-iD_N)^{-1}\). This differs from the Pauli-weight fraction: \(D_r\) need not vanish, and the tail matrices are not generally positive self-adjoint. The alternating-order argument for the weight hierarchy should not be transferred to (5).

In a fixed spin component, let \(A_a\in\mathcal H_2\) be the normalized antisymmetric adjacent pair. The first block is

\[
B_1(k)q=\frac{i(1-e^{-ik})}{\sqrt2}A_a.
\]

Thus

\[
\boxed{
R(k,z)=
\frac1{z+(1-\cos k)\,
\langle A_a,G_2(k,z)A_a\rangle}.
}
\tag{6}
\]

At \(k=0\), the density root is exactly disconnected from the tail, as required by spin conservation. The current source \(A_a\) and its tail remain dynamical. The profile-sensitive missing object is the small-\(k,z\) boundary Weyl function in (6), not merely the existence of the root zero mode.

## Uniform cutoff estimate

Let \(\mathcal L^{[N]}(k)\) be the compression to spans at most \(N\), and
\(R^{[N]}(k,z)=\langle q,(z-i\mathcal L^{[N]}(k))^{-1}q\rangle\).
The bounded off-diagonal blocks give an error estimate uniform in \(k\).

Fix \(\alpha>0\), put

\[
d_\alpha=2\sqrt2\sinh\alpha,\qquad
W_\alpha|_{\mathcal H_r}=e^{\alpha(r-1)}I.
\]

On every finite cutoff, conjugation leaves \(D\) unchanged and multiplies \(B,B^\dagger\) by \(e^\alpha,e^{-\alpha}\). Consequently

\[
\|W_\alpha\mathcal L^{[N]}W_\alpha^{-1}
-\mathcal L^{[N]}\|
\leq d_\alpha,
\]

\[
\|W_\alpha e^{it\mathcal L^{[N]}}W_\alpha^{-1}\|
\leq e^{d_\alpha|t|}.
\tag{7}
\]

The second inequality follows from bounded-perturbation Duhamel estimates relative to the unitary group; no bound on the diagonal \(D\) is needed. In particular,

\[
\|P_Ne^{it\mathcal L^{[N]}}q\|
\leq e^{-\alpha(N-1)+d_\alpha|t|}.
\]

Only \(B_N\) connects the cutoff evolution to the omitted tail. Comparing full and cutoff unitary evolutions therefore gives

\[
\|(e^{it\mathcal L}-e^{it\mathcal L^{[N]}})q\|
\leq\frac{\sqrt2}{d_\alpha}
e^{-\alpha(N-1)}
\big(e^{d_\alpha|t|}-1\big).
\tag{8}
\]

The trivial upper bound is two. Split the Laplace integral at
\(t_*=\alpha(N-1)/(2d_\alpha)\), using (8) before \(t_*\) and the trivial bound afterward. The result is

\[
\boxed{
z\,|R(k,z)-R^{[N]}(k,z)|
\leq
\frac{\sqrt2}{d_\alpha}e^{-\alpha(N-1)/2}
+2e^{-z\alpha(N-1)/(2d_\alpha)}.
}
\tag{9}
\]

All constants are independent of momentum and cutoff. The derivation applies first to finite blocks and passes to the self-adjoint operator (4) on its core. It proves pointwise-in-momentum convergence at every fixed \(z>0\), not only convergence after wave-packet averaging.

On the required scale \(k=\varepsilon p\), \(z=\varepsilon^{3/2}\zeta\), (9) implies

\[
\begin{aligned}
\sup_p\Big|
\varepsilon^{3/2}R(\varepsilon p,\varepsilon^{3/2}\zeta)
-\varepsilon^{3/2}R^{[N]}(\varepsilon p,\varepsilon^{3/2}\zeta)
\Big|
\leq\frac1\zeta\left[
\frac{\sqrt2}{d_\alpha}e^{-\alpha(N-1)/2}
+2e^{-\varepsilon^{3/2}\zeta\alpha(N-1)/(2d_\alpha)}
\right].
\end{aligned}
\tag{10}
\]

For fixed accuracy, a cutoff of order
\(\varepsilon^{-3/2}\log(1/\delta)\) suffices, with constants depending on the fixed Laplace parameter. To make the error vanish as \(\varepsilon\to0\), it is sufficient that
\(\varepsilon^{3/2}N(\varepsilon)\to\infty\).
Multiplying the right side by \(\|\psi\|_1\) gives the corresponding averaged-resolvent error.

The blocks still grow exponentially in dimension. Equation (10) is a constructive analytic approximation theorem, not a practical polynomial-complexity solution or an evaluation of the limiting Weyl function.

## The anchor isometry has a different radial coordinate

Write the anchored decomposition from [the current-gauge note](current-gauge-bound.md) as

\[
\mathcal L(k)=A+e^{-ik}T+e^{ik}T^\dagger,\qquad
T^\dagger T=\frac12I,
\tag{11}
\]

where \(A=\mathcal L_{\rm stay}\). Set \(V=\sqrt2T\). Its action on the first spin and an arbitrary tail is

\[
V|a;\text{tail}\rangle
=-\frac i{\sqrt2}\sum_{b,c}\epsilon_{abc}
|b,c;\text{shifted tail}\rangle.
\tag{12}
\]

It is a pure isometry: \(V^\dagger\) lowers Pauli weight by one, so sufficiently many applications kill any finite word. Let
\(\mathcal W=\ker V^\dagger\) and \(P_{\mathcal W}=I-VV^\dagger\).
The telescoping identity

\[
I-V^NV^{\dagger N}
=\sum_{n=0}^{N-1}V^nP_{\mathcal W}V^{\dagger n}
\]

therefore gives the exact orthogonal decomposition

\[
\boxed{
\mathcal H_{\rm anchor}
=\bigoplus_{n\geq0}V^n\mathcal W.
}
\tag{13}
\]

In these coordinates \(V\) is a unilateral shift with multiplicity \(\mathcal W\), and \(T=V/\sqrt2\). The wandering space is infinite-dimensional: for example it includes every anchored pattern whose second site is the identity, as well as patterns whose first two triplets are in the symmetric spin-zero or spin-two sector.

The depth \(n\) in (13) counts repeated antisymmetric prefix fusion. It is neither support span nor Pauli weight.

## An exact obstruction to Toeplitz reduction

The shift part in (11) is simple, but \(A\) is not a finite-band operator in the depth (13). Define an isometry into the wandering space by

\[
J_{\rm gap}|a;\text{tail}\rangle
=\frac1{\sqrt2}\sum_{b,c}\epsilon_{abc}
|b,0,c;\text{shifted tail}\rangle.
\tag{14}
\]

Its image has an identity at the second site, so \(P_{\mathcal W}J_{\rm gap}=J_{\rm gap}\).
Direct local commutation gives the operator identity

\[
\boxed{
P_{\mathcal W}AV^2
=\frac{i}{2\sqrt2}J_{\rm gap}.
}
\tag{15}
\]

Here is an explicit derivation. For a first-spin label \(a\),

\[
V^2|a;\text{tail}\rangle
=\frac12\sum_{b\ne a}
\big(|a,b,b;\text{tail}\rangle
-|b,a,b;\text{tail}\rangle\big).
\]

Only the first two internal bonds can take this state out of the antisymmetric first-pair subspace. The first bond's anchor-preserving term contributes \(iA_{\rm gap}/\sqrt2\), and the second contributes \(-iA_{\rm gap}/(2\sqrt2)\), where
\(A_{\rm gap}=J_{\rm gap}|a;\text{tail}\rangle\).
Terms on later bonds commute with the first-pair projector and vanish after \(P_{\mathcal W}\). The remaining terms with two occupied first sites are antisymmetric and are also projected out. This proves (15) for every tail.

For every \(n\geq2\), it follows that

\[
P_{\mathcal W}AV^n\big|_{\mathcal W}
=\frac{i}{2\sqrt2}J_{\rm gap}V^{n-2}\big|_{\mathcal W},
\]

\[
\boxed{
\left\|P_{\mathcal W}AV^n\big|_{\mathcal W}\right\|
=\frac1{2\sqrt2}\qquad(n\geq2).
}
\tag{16}
\]

Thus the zeroth radial row couples to every arbitrarily deep level with a nonvanishing operator norm. A finite-band half-line Jacobi or Toeplitz approximation in this coordinate would discard actual matrix elements, not merely a change of notation. The infinite multiplicity in \(\mathcal W\) accommodates these channels.

One can move the explicit phases in (11) by the depth gauge
\(U_kV^nw=e^{ikn}V^nw\):

\[
U_k\mathcal L(k)U_k^\dagger
=U_kAU_k^\dagger+\frac{V+V^\dagger}{\sqrt2}.
\tag{17}
\]

But the block in (16) then acquires the phase \(e^{-ikn}\). At depths of order \(1/|k|\), these phases are not small. Removing momentum from the unilateral shift does not remove it from the resolvent; it transfers the dependence to nonlocal internal channels. More precisely, the difference \(U_kAU_k^\dagger-A\) on the common finite-pattern core cannot have a bounded operator norm tending to zero: choose \(n\) near \(\pi/|k|\) in (16), and its zeroth-row block has norm tending to \(1/\sqrt2\).

## Conserved charge as a zero-energy boundary state

The span Jacobi representation makes the role of charge densities precise. If an anchored density \(q=\bigoplus_rq_r\) satisfies \(\mathcal L(0)q=0\), its components obey

\[
B_{r-1}(0)q_{r-1}+D_rq_r+B_r(0)^\dagger q_{r+1}=0.
\tag{18}
\]

Exponentially Hilbert–Schmidt-quasilocal charges give square-summable, exponentially decaying solutions. Bilocal or more extended conserved-charge constructions can instead yield generalized threshold solutions or finite-range approximate solutions, subject to their domain and norm estimates. This is compatible with the variational constructions in [conserved-charge dressing](conserved-charge-dressing.md).

The zero-energy solutions alone do not determine the Weyl function near zero. They constrain poles or threshold trial states, whereas (6) also depends on the continuous spectral response of the tail and its momentum dependence. SU(2) must be retained: scalar conserved densities lie in a different adjoint-spin sector from the spin-one source, while their products with spin densities can enter a more extended spin-one construction.

The bounded current map in the current-gauge note controls the first momentum derivative on admissible conserved states. The present Jacobi representation adds a uniform span cutoff and explicit internal channels, but does not convert that derivative bound into the singular two-variable self-energy required for KPZ.

## Continuation target

The constructive object is the family of finite-span boundary Weyl functions (5), with the uniform error (10). A useful next advance would identify their joint \(N,k,z\) asymptotic, or a smaller invariant tail subspace whose omission error remains controlled on that scale.

The pure-isometry decomposition cannot supply such a smaller space by itself: (16) proves that a single shift chain or a finite depth band is not invariant. The half-line representation that is exact is the support-span Jacobi problem, with growing internal blocks. Its profile-sensitive low-frequency tail remains the central unresolved calculation.
