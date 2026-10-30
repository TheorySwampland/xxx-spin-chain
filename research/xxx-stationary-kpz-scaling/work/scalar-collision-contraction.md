# Scalar-current contraction under a retained collision

Date: 2026-10-29. Status: analytic finite-spin channel estimate, not independently reviewed. No numerical computation was performed.

A retained two-carrier collision contracts the leading scalar-current source by a factor bounded away from one. The error is $O(a^{-1})$ uniformly in the number of collisions. A three-physical-site version gives the same uniform bound for the adjacent spatial contact. These are local channel statements; summing the complete spatial current Gram requires the separate control of its distant marker tail.

## Retained channel

The target charge has auxiliary spin $s=a-1/2$, rapidity $\lambda$, and $D_a=a^2+\lambda^2$. The bath transformation has auxiliary spin $t=b-1/2$ and rapidity zero. Let $\boldsymbol A$ and $\boldsymbol B$ denote their independent auxiliary generators, and put

\[
c_a=a^2-\frac14,\qquad c_b=b^2-\frac14,
\qquad
U_{b,x}=\frac{\frac12+\boldsymbol\sigma_x\cdot\boldsymbol B}{b}.
\]

On $L$ retained physical sites, define $W_b=U_{b,0}\cdots U_{b,L-1}$ and

\[
\boxed{
\Psi_{a|b}^{(L)}(Z)
=\operatorname{tr}_b
\left[R_{ab}(\lambda)W_b^\dagger ZW_bR_{ab}(\lambda)^\dagger\right].
}
\tag{1}
\]

The fused $R$ and the sequential cut convention are those of [the two-carrier gauge algebra](two-carrier-gauge-algebra.md). This channel is unital, completely positive, trace preserving, and SU(2) covariant. In particular it contracts both operator norm and normalized Hilbert–Schmidt norm.

The leading target-current source on a physical bond is

\[
\ell_{a,x}=\frac{2a}{D_a}\boldsymbol j_x\cdot\boldsymbol A,
\qquad
\boldsymbol j_x=\boldsymbol S_x\times\boldsymbol S_{x+1}.
\tag{2}
\]

On $\lambda=a$, this is $\boldsymbol j_x\cdot\boldsymbol A/a$, with operator norm bounded by an absolute constant. Its squared product-trace norm is

\[
\boxed{\|\ell_a\|_2^2=\frac{a^2c_a}{2D_a^2}
=\frac{c_a}{8a^2}\quad(\lambda=a).}
\tag{3}
\]

The exact canonical current has this leading term plus a bounded correction of operator norm $O(a^{-1})$ on the same ray. The correction is kept when translating the channel estimate back to the microscopic current.

## Quantum bath rotation and its error

Normalize $m^\alpha=B^\alpha/b$. Then

\[
\|m^\alpha\|\leq1,\qquad
[m^\alpha,m^\beta]=\frac i b\epsilon_{\alpha\beta\gamma}m^\gamma,
\qquad \sum_\alpha(m^\alpha)^2=1-\frac1{4b^2}.
\tag{4}
\]

The exact one-site conjugation of a physical Pauli spin is

\[
U_{b,x}^\dagger\sigma_x^\alpha U_{b,x}
=\sum_\beta O_b^{\alpha\beta}\sigma_x^\beta+\frac2b m^\alpha,
\]

\[
\boxed{
O_b^{\alpha\beta}
=\{m^\alpha,m^\beta\}
-\left(1-\frac1{2b^2}\right)\delta_{\alpha\beta}.
}
\tag{5}
\]

The finite correction $1/(2b^2)$ in (5) matters in the exact coefficient below. Replacing it prematurely by the classical rotation $2mm^{\mathsf T}-I$ changes that coefficient.

For two physical sites, expand $W_b^\dagger\boldsymbol j_xW_b$ using (5). A later gate changes $m$ and every degree-two polynomial in $m$ by $O(b^{-1})$ in operator norm, directly from (4). The Pauli-independent terms in (5) have the same order. Finally, the cross-product identity for a common rotation holds modulo $O(b^{-1})$: expand its two sides, use (4) to reorder the finitely many $m$ factors, and use its Casimir identity. Thus

\[
\boxed{
W_b^\dagger\boldsymbol j_xW_b
=O_b\boldsymbol j_x+E_b,
\qquad \|E_b^\alpha\|_{\rm op}\leq\frac{C}{b}.
}
\tag{6}
\]

Here $C$ is an absolute constant. This is a finite polynomial estimate: only degree at most four in normalized bath generators occurs. No semiclassical convergence theorem for the full fused $R$ is used.

For $L=3$ and either retained nearest-neighbor bond, the same estimate holds with another absolute constant $C_3$. A gate before the source bond cancels exactly; an additional gate after it changes the normalized bath coefficients by $O(b^{-1})$. This extends (6) without introducing a growing collision count.

## Exact rank-one coefficient

The vector

\[
V^\alpha
=\operatorname{tr}_b R
\left[\sum_\beta O_b^{\beta\alpha}A^\beta\right]R^\dagger
\]

transforms as rank one in the target matrix algebra. That rank occurs with multiplicity one in $\operatorname{End}(V_s)$, so $V^\alpha=\gamma_{ab}A^\alpha$. Its coefficient can be evaluated exactly through the mixed boundary kernel.

Use product normalized trace on the two auxiliary spins and set

\[
\boldsymbol A_-=R^\dagger\boldsymbol A R,
\qquad
\Omega=\boldsymbol A\cdot\boldsymbol B,
\qquad \kappa=\kappa_{ab}(\lambda).
\]

The exact sequential exchange and boundary overlap give

\[
\operatorname{tr}_{ab}(\boldsymbol A_-\cdot\boldsymbol B)=\kappa,
\qquad
H:=\operatorname{tr}_{ab}(\boldsymbol A_-\cdot\boldsymbol A)=c_a-\kappa.
\tag{7}
\]

The second equality uses conservation of $\boldsymbol A+\boldsymbol B$ by $R$ and the zero product-trace overlap of the original independent spins.

Define the weighted contraction

\[
T=\sum_{\alpha,\beta}
\operatorname{tr}_{ab}
\left[A_-^\alpha\frac{\{B^\alpha,B^\beta\}}2 A^\beta\right].
\]

Its exact value is

\[
\boxed{T=c_ac_b-\frac{\lambda^2+c_a+c_b}{2}\kappa.}
\tag{8}
\]

Here is a spectral derivation. The rank-one operator $\boldsymbol A$ connects total auxiliary spin only between equal or neighboring $J$. Equal-$J$ blocks see no $R$ phase difference. For the neighboring pair $J=u-1,u$, the deficit in (7) is the positive kernel term

\[
\kappa_u=w_u\frac{u}{u^2+\lambda^2},
\qquad
w_u=\frac{[u^2-(a-b)^2][(a+b)^2-u^2]}{4ab}.
\]

The mean of the two $\Omega$ eigenvalues on that pair is $(u^2-c_a-c_b)/2$. At $R=I$, the contraction $T$ is $c_ac_b/3$. Therefore

\[
T=\frac{c_ac_b}{3}
+\frac12\sum_u(u^2-c_a-c_b)\kappa_u.
\]

The exact finite-kernel normalization gives
$\sum_uw_uu=4c_ac_b/3$, so
$\sum_u u^2\kappa_u=4c_ac_b/3-\lambda^2\kappa$.
This proves (8). The sum is the already established finite Racah kernel, not a large-spin approximation.

Contracting (5) with (7)–(8) yields

\[
\gamma_{ab}c_a
=\frac{2T}{b^2}
-\left(1-\frac1{2b^2}\right)H
=c_a-\frac{D_a}{b^2}\kappa.
\]

Thus

\[
\boxed{
\gamma_{ab}
=1-\frac{D_a\kappa_{ab}(\lambda)}{b^2c_a}.
}
\tag{9}
\]

Combining (6) and (9), using unitarity of $R$ and operator-norm contractivity of the auxiliary trace, gives on $\lambda=a$ and $L=2,3$

\[
\boxed{
\Psi_{a|b}^{(L)}(\ell_{a,x})
=\gamma_{ab}\ell_{a,x}+E_{a,b,L},
\qquad
\|E_{a,b,L}\|_{\rm op}\leq\frac{C_L}{b}.
}
\tag{10}
\]

The target spin contributes no growing factor: $(2a/D_a)\|\boldsymbol A\|=O(1)$ on the stated ray.

## Uniform contraction for equal auxiliary sizes

Take $b=a$, target rapidity $\lambda=a$, and bath rapidity zero. The positive finite kernel shows that

\[
\frac{\kappa_{aa}(a)}{c_a}
=\sum_{u=1}^{2a-1}\pi_u\frac{u^2}{u^2+a^2},
\qquad
\pi_u=\frac{u(4a^2-u^2)}{4a^2c_a},
\qquad \sum_u\pi_u=1.
\]

Since $u<2a$, the ratio inside the average is at most $4/5$. Its lower bound is $u^2/(5a^2)$, and the exact second moment is

\[
\sum_u\pi_u u^2=\frac43c_a=\frac{4a^2-1}{3}.
\]

Consequently

\[
\frac15\leq\frac{\kappa_{aa}(a)}{c_a}\leq\frac45,
\qquad
\boxed{|\gamma_a|\leq\frac35.}
\tag{11}
\]

The bounds hold for every allowed $a\geq1$. They do not require an asymptotic diagonalization of the full six-dimensional scalar invariant block.

Iterate (10). For any $n\geq0$,

\[
\Psi^n\ell
=\gamma_a^n\ell
+\sum_{r=0}^{n-1}\gamma_a^r\Psi^{n-1-r}E.
\]

Unital complete positivity gives $\|\Psi^mE\|_{\rm op}\leq\|E\|_{\rm op}$. Therefore

\[
\boxed{
\|\Psi^n\ell-\gamma_a^n\ell\|_{\rm op}
\leq\frac{C_L}{a(1-|\gamma_a|)}
\leq\frac{5C_L}{2a}
\qquad\text{for every }n.
}
\tag{12}
\]

This remains uniform for arbitrarily many collisions. The error may have a component in a fixed subspace of $\Psi$; the geometric weights in (12), rather than a gap for that entire subspace, control its contribution.

In particular the retained same-site current covariance has the form

\[
\boxed{
\langle\ell,\Psi^n\ell\rangle
=\gamma_a^n\frac{c_a}{8a^2}+O(a^{-1}),
}
\tag{13}
\]

uniformly in $n$. Adding the $O(a^{-1})$ canonical-current correction preserves that error bound.

## Adjacent spatial contact

Use three retained physical sites $0,1,2$ and a target carrier at the cut after site two. The two bare sources are

\[
\ell_0=\frac1a\boldsymbol j_0\cdot\boldsymbol A,
\qquad
\ell_1=\frac1a\boldsymbol j_1\cdot\boldsymbol A.
\]

They have exactly zero product-trace cross covariance:

\[
\langle\ell_0,\ell_1\rangle=0,
\tag{14}
\]

because the physical bond currents leave unmatched Pauli factors at their outside sites. Both obey the three-site version of (12). Hence

\[
\boxed{\langle\ell_0,(\Psi^{(3)})^n\ell_1\rangle=O(a^{-1})}
\tag{15}
\]

uniformly in $n$.

There is one embedding correction when aligning the two microscopic sources at this common cut. The first source naturally contains $B_{a,2}$, whereas the common retained spin is $B_{a,3}$. The exact local exchange gives, componentwise,

\[
B_{a,2}^\alpha-B_{a,3}^\alpha
=S_2^\alpha-\theta_a(S_2^\alpha),
\qquad
\|B_{a,2}^\alpha-B_{a,3}^\alpha\|\leq1.
\tag{16}
\]

Its contribution to the normalized source is $O(a^{-1})$ in operator norm. Applying any number of unitary boundary transformations or retained CP collisions cannot increase that error. Together with the canonical-current correction, (15) therefore controls the actual adjacent contact uniformly in the collision count. The opposite orientation follows by exchanging the two sources.

## Scope for a slow-current average

Equations (12)–(15) give a geometric same-site correlation and a uniform $O(a^{-1})$ adjacent contact for repeated independent sequential carrier collisions. The exact two-carrier density identity makes each transformed charge an admissible gauge of the original extensive charge. For an average over $N$ iterates, the same-site contribution is consequently $O(N^{-1}+a^{-1})$.

This is not yet a bound for the complete zero-momentum current norm: spatial contacts beyond the three retained sites require the separate marker-transfer estimate. No assumption that the bath collisions form a classical Markov evolution of the physical spin density is made. The contraction concerns the explicit finite retained operator channel (1), with its exact fused auxiliary rotation and its quantum bath trace.
