# A dimension obstruction to centered carrier locality

Date: 2026-10-29. Status: exact tracial Hilbert–Schmidt argument, not independently reviewed. No numerical calculation was performed.

The drift of the spin two-point function under repeated boundary transformations is not the speed at which the entire local spin operator can concentrate with an exponentially small error. For every fixed auxiliary size $a>1$, the proposed width $a^2\sqrt r$ about the spin drift $v_ar$, where $v_a=(4a^2-1)/3$, is incompatible with an exponential or Gaussian Hilbert–Schmidt tail estimate.

The obstruction follows from the exact finite-dimensional factor removed from a half-chain after $r$ transformations. It does not assume a norm-local automorphism, use a topological index continuity theorem, or identify the spin correlation with a positive probability distribution.

## Exact tail lower bound

Put

\[
d=2a,\qquad
\theta=\theta_{a-1/2,0},\qquad
\sigma_y^\alpha=2S_y^\alpha.
\]

The local Pauli operators have tracial norm $\|\sigma_y^\alpha\|_2=1$. For integers $r,K\geq1$, define

\[
\delta_r(K)
=\max_{\alpha=x,y,z}
\left\|\theta^r(\sigma_0^\alpha)
-\mathbb E_{[K,\infty)}\theta^r(\sigma_0^\alpha)\right\|_2,
\tag{1}
\]

where $\mathbb E_I$ is the product-trace conditional expectation onto the physical algebra of $I$. SU(2) covariance makes the three errors equal, but taking their maximum avoids choosing a component.

The exact lower bound is

\[
\boxed{
\delta_r(K)^2
\geq\frac1{K^2}
\left(1-\frac{d^{2r}}{4^K}\right),
\qquad K>r\log_2d.
}
\tag{2}
\]

In particular, for any fixed $u>\log_2d$ and $K_r=\lfloor ur\rfloor$,

\[
\boxed{
\delta_r(K_r)\geq\frac{1-o(1)}{K_r}.
}
\tag{3}
\]

Thus the transformed Pauli operator cannot be approximated by an operator entirely to the right of $ur$ with error $o(r^{-1})$. The bound concerns the full physical operator, not its projection onto one-spin observables.

## Half-chain factor and its inverse image

Work in the full-chain tracial von Neumann algebra. Let

\[
\mathcal R_+=\mathcal M_{[0,\infty)},
\qquad
\mathcal R_-=\mathcal M_{(-\infty,-1]}.
\]

The [half-chain tensor factorization](boundary-spin-transform.md#exact-half-chain-tensor-decomposition), iterated $r$ times, gives

\[
\boxed{
\mathcal R_+
=\mathcal D_r\ \overline\otimes\ \theta^r(\mathcal R_+),
\qquad
\mathcal D_r\cong M_{d^r}.
}
\tag{4}
\]

The factors commute and have the product trace. In particular,

\[
\dim L^2(\mathcal D_r)=d^{2r}.
\tag{5}
\]

Applying $\theta^{-r}$ to (4), and writing $\mathcal D'_r=\theta^{-r}(\mathcal D_r)$, gives

\[
\theta^{-r}(\mathcal R_+)
=\mathcal D'_r\ \overline\otimes\ \mathcal R_+.
\tag{6}
\]

Because $\mathcal D'_r$ commutes with $\mathcal R_+$, it lies in the physical left-half algebra $\mathcal R_-$. Conditional expectation onto $\mathcal R_-$, restricted to the tensor product in (6), is therefore the identity on $\mathcal D'_r$ and the trace on $\mathcal R_+$. Consequently, for every $A\in\mathcal R_+$,

\[
\boxed{
\mathbb E_{\mathcal R_-}\theta^{-r}(A)
=\theta^{-r}\mathbb E_{\mathcal D_r}(A),
}
\]

\[
\boxed{
\|A-\mathbb E_{\mathcal D_r}A\|_2
=\|\theta^{-r}A-\mathbb E_{\mathcal R_-}\theta^{-r}A\|_2.
}
\tag{7}
\]

This exact identity is the link between a physical operator-tail estimate and the dimension of the extracted auxiliary algebra.

## Reflection and the physical Pauli block

Choose reflection about the bond between $-1$ and $0$,

\[
\mathsf R(\sigma_y^\alpha)=\sigma_{-y-1}^\alpha.
\]

It exchanges $\mathcal R_+$ and $\mathcal R_-$. At zero rapidity the full-chain inverse relation is

\[
\theta^{-1}=\mathsf R\theta\mathsf R.
\tag{8}
\]

The choice of the reflection center does not alter this identity, because $\theta$ commutes with translations. Applying reflection and then a translation to (7) for $A=\sigma_y^\alpha$, $y\geq0$, gives

\[
\boxed{
\|\sigma_y^\alpha-\mathbb E_{\mathcal D_r}\sigma_y^\alpha\|_2
=\left\|\theta^r\sigma_0^\alpha
-\mathbb E_{[y+1,\infty)}\theta^r\sigma_0^\alpha\right\|_2.
}
\tag{9}
\]

The right side increases with the cutoff. Thus for all $0\leq y<K$ and all components,

\[
\|\sigma_y^\alpha-\mathbb E_{\mathcal D_r}\sigma_y^\alpha\|_2
\leq\delta_r(K).
\tag{10}
\]

The conditional expectations of these Pauli operators are contractions in operator norm and belong to the same finite algebra $\mathcal D_r$.

## Pauli-word dimension bound

Let $P$ be any Pauli word on the $K$ physical sites $0,\ldots,K-1$. Replace every nonidentity factor by its conditional expectation onto $\mathcal D_r$, retaining the spatial order. The resulting product $\widehat P$ belongs to $\mathcal D_r$. Telescoping the replacements and using (10), together with operator-norm contractivity of the remaining factors, gives

\[
\|P-\widehat P\|_2\leq K\delta_r(K).
\]

Orthogonal projection onto $L^2(\mathcal D_r)$ is the best such approximation. Since $\|P\|_2=1$,

\[
\boxed{
\|\mathbb E_{\mathcal D_r}P\|_2^2
\geq1-K^2\delta_r(K)^2.
}
\tag{11}
\]

There are $4^K$ mutually orthonormal Pauli words on this block. Bessel's inequality for the finite-rank orthogonal projection $\mathbb E_{\mathcal D_r}$, using (5), yields

\[
\sum_{P}\|\mathbb E_{\mathcal D_r}P\|_2^2
\leq d^{2r}.
\]

Combining this with (11),

\[
4^K\bigl[1-K^2\delta_r(K)^2\bigr]\leq d^{2r}.
\tag{12}
\]

Rearrangement proves (2). The argument uses only conditional expectations, products of contractions, and the dimension of a matrix algebra. In particular, it has no exponentially large error factor from expanding an arbitrary operator in the Pauli basis.

## Consequence for a window centered at the spin drift

The exact [residual carrier moment identity](residual-carrier-spectrum.md#consequence-for-the-residual-cocycle) gives the spin drift

\[
v_a=4\chi_a=\frac{4a^2-1}{3}=\frac{d^2-1}{3}.
\tag{13}
\]

For every allowed $a>1$, equivalently integer $d>2$,

\[
\boxed{v_a>\log_2d.}
\tag{14}
\]

Equality holds at $d=2$. The difference $(d^2-1)/3-\log_2d$ increases for real $d\geq2$, since its derivative is $2d/3-1/(d\log2)>0$ there.

Choose $u$ strictly between $\log_2d$ and $v_a$, and put $K_r=\lfloor ur\rfloor$. Any interval about $v_ar$ with lower endpoint at least $K_r$ lies in $[K_r,\infty)$. Conditional expectation onto the whole half-chain is at least as accurate as conditional expectation onto that interval, so its approximation error cannot be smaller than (3).

For example, suppose a centered tail claim had the form

\[
\left\|\theta^r\sigma_0^\alpha
-\mathbb E_{[v_ar-L,\,v_ar+L]}\theta^r\sigma_0^\alpha\right\|_2
\leq P_a(r)\exp\!\left[-c_a\frac{L^2}{a^4r}\right],
\tag{15}
\]

where rounding endpoints changes them by at most one, $P_a$ is polynomial, and $c_a>0$ at fixed $a$. Taking $L$ to be a fixed positive multiple of $r$ smaller than $(v_a-u)r$ makes the right side exponentially small in $r$, contradicting (3). An exponential tail with decay length $a^2\sqrt r$ leads to the same contradiction, since its error at such a linear deviation is polynomial times $e^{-c_a\sqrt r}$.

More generally, (2) rules out any proposed centered-window estimate that implies an error $o(r^{-1})$ at a cutoff $K_r/r\to u>\log_2d$. It does **not** rule out arbitrary $o(1)$ concentration with a slower error. It also does not by itself prove a positive constant lower bound on the tail norm or determine a butterfly velocity.

The [moving current gauge](moving-current-gauge.md) has a separate and stronger original-site obstruction in the growing-auxiliary regime used by the current bootstrap. The present dimension bound complements that calculation by applying at every fixed $a>1$ as $r\to\infty$.

## Scope

Centering cancels the deterministic spin contribution in the susceptibility primitive, but it cannot make the whole transformed spin operator obey the proposed narrow Gaussian locality law. The two-point drift and the algebraic information carried through a half-chain are different exact quantities. A sharper primitive bound could still follow from cancellation in susceptibility correlations; (2) does not exclude that route.

At $a=1$, $d=2$ and $v_a=1$. The boundary transformation is exact lattice translation, and the inequality has no conflicting interval of speeds. Thus the obstruction respects the fundamental swap case.
