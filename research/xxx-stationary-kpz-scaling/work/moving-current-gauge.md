# A moving current gauge and its locality obstruction

Date: 2026-10-29. Status: exact gauge and Hilbert–Schmidt identities, not independently reviewed. No numerical calculation was performed.

Translating each iterated boundary transformation by its spin-correlation drift removes the conserved-spin part of the susceptibility primitive. It preserves the small-current estimate. It does **not** give a narrow spatial window for the transformed spin or current: in the parameter range used by the transport bound, almost all physical Hilbert–Schmidt norm still contains a nonidentity at the original site.

More precisely, let $a=s+1/2$, $\theta=\theta_{s,0}$, and

\[
\chi_a=\frac{a^2-\frac14}{3},\qquad
v_a=4\chi_a,\qquad
t_a=1-\frac4{3a^2}+\frac1{3a^4}.
\]

If $\mathbb E_+$ traces out physical site zero, then for every right-half-chain observable $A$,

\[
\boxed{
\|(I-\mathbb E_+)\theta^n A\|_{2,\tau}^2
=t_a^n\|(I-\mathbb E_+)A\|_{2,\tau}^2.
}
\tag{1}
\]

In particular,

\[
\boxed{
\|(I-\mathbb E_+)\theta^nS_0^z\|_2^2=\frac{t_a^n}{4},
\qquad
\|(I-\mathbb E_+)\theta^nj_0^z\|_2^2=\frac{t_a^n}{8}.
}
\tag{2}
\]

For $n=o(a^2)$ these approach the full respective squared norms. A window centered at $v_an$ with width $Ca^2\sqrt n$ excludes site zero for all sufficiently large $n$. It therefore cannot approximate either observable with a vanishing Hilbert–Schmidt error in this regime. This directly covers $n\leq a$ and the stronger cutoff choice $a\asymp n^2\sqrt{\log n}$ used in the [iterated current bound](iterated-current-gauge.md).

## Exact moving density and current

Write $\tau_m$ for spatial translation by $m$, so $\tau_m(S_x)=S_{x+m}$, and put $g_x=B_{a,x+1}^z$. The exact identities are

\[
\theta S_x^z-S_x^z=g_x-g_{x-1},
\qquad
\delta g_x=j_x-\theta j_x.
\]

Choose integers $m_r=\operatorname{round}(v_ar)$ and define

\[
\psi_r=\tau_{-m_r}\theta^r,
\qquad G_{r,x}=\sum_{p=0}^{r-1}\theta^pg_x,
\]

\[
\boxed{
h_{r,x}=\tau_{-m_r}G_{r,x}
-\sum_{d=0}^{m_r-1}S_{x-d}^z.
}
\tag{3}
\]

Empty sums vanish. Direct telescoping gives

\[
\boxed{
\psi_rS_x^z-S_x^z=h_{r,x}-h_{r,x-1},
\qquad
\delta h_{r,x}=j_x-\psi_rj_x.
}
\tag{4}
\]

Thus

\[
b_{n}^{\mathrm{mov}}=\frac1n\sum_{r=0}^{n-1}h_r,
\qquad
S_n^{\mathrm{mov}}=\frac1n\sum_{r=0}^{n-1}\psi_rS^z,
\qquad
J_n^{\mathrm{mov}}=\frac1n\sum_{r=0}^{n-1}\psi_rj
\tag{5}
\]

form an exact density/current gauge:

\[
S_{n,x}^{\mathrm{mov}}=S_x^z+b_{n,x}^{\mathrm{mov}}-b_{n,x-1}^{\mathrm{mov}},
\qquad
j-J_n^{\mathrm{mov}}=\delta b_n^{\mathrm{mov}}.
\]

The physical operator and translation-fiber density bounds remain

\[
\|S_{n,x}^{\mathrm{mov}}\|_{\mathrm{op}}\leq\frac12,
\qquad
\sup_k\|S_n^{\mathrm{mov}}(k)\|_k\leq\frac12.
\tag{6}
\]

At $a=1$, $v_a=1$, $\theta=\tau_1$, and every $\psi_r$ is the identity. Formula (3) then gives $h_r=0$, fixing the translation sign.

## What the translation removes

At zero momentum define

\[
D_a=g-v_aS^z,
\qquad R_r=\sum_{p=0}^{r-1}\theta^pD_a,
\qquad \epsilon_r=v_ar-m_r.
\]

Since translations act trivially in the susceptibility quotient and $\theta S^z=S^z$ there,

\[
\boxed{h_r=R_r+\epsilon_rS^z,\qquad |\epsilon_r|\leq\frac12.}
\tag{7}
\]

The two terms are orthogonal. Consequently

\[
\boxed{
\|b_n^{\mathrm{mov}}\|_0^2
=\left\|\frac1n\sum_{r<n}R_r\right\|_0^2
+\frac14\left(\frac1n\sum_{r<n}\epsilon_r\right)^2
\leq\left(\frac1n\sum_{r<n}\|R_r\|_0\right)^2+\frac1{16}.
}
\tag{8}
\]

An estimate $\|R_r\|_0^2\leq Ca^4r$ would therefore give the desired $O(na^4)$ primitive cost. It is a new quantitative residual-covariance estimate, not a consequence of moving the origin. The [residual spectrum calculation](residual-carrier-spectrum.md) proves only $\|R_r\|_0^2=o(r^2)$ at each fixed $a$, together with a positive linear lower size along an unbounded sequence. It supplies no rate uniform as $a$ grows.

For clarity, the exact covariance formula is

\[
\|R_r\|_0^2
=rH_0+2\sum_{k=1}^{r-1}(r-k)H_k,
\qquad H_k=(D_a,\theta^kD_a)_0.
\tag{9}
\]

Thus the proposed primitive improvement is precisely a bound on the triangular covariance sum in (9).

The operator norm moves in the opposite direction. Because $\|B_a^z\|_{\mathrm{op}}=s=a-1/2$ and the translated spin sum has norm $m_r/2$,

\[
\boxed{
\|h_r\|_{\mathrm{op}}
\geq\frac{m_r}{2}-rs
\geq\frac{r(a-1)(2a-1)}3-\frac14.
}
\tag{10}
\]

The same triangle argument for (5), using the commuting positive coefficients of its spin sum, gives

\[
\boxed{
\|b_n^{\mathrm{mov}}\|_{\mathrm{op}}
\geq\frac{(n-1)(a-1)(2a-1)}6-\frac14.
}
\tag{11}
\]

The matching elementary upper bound is $O(na^2)$. Thus the moving primitive has operator cost of order $na^2$ for growing $a,n$, although its density remains bounded as in (6). A product trial using the primitive's operator norm must retain this cost.

## The current estimate survives

In a momentum fiber, $\psi_rj=e^{-ikm_r}\theta(k)^rj(k)$. Each pair in the averaged-current norm acquires only a phase of modulus one. The exact contact terms and absolute spatial-tail bound from the iterated-current calculation therefore give unchanged

\[
\boxed{
\sup_k\|J_n^{\mathrm{mov}}(k)\|_k^2
\leq C\left[\frac1n+\frac{n^3\log(2an)}{a^2}\right],
\qquad 2\leq n\leq a.
}
\tag{12}
\]

The existing locality proof also remains available. The moving primitive extends left to approximately $-m_{n-1}$ and has right-tail decay length $16a^2n$. For example,

\[
\left\|b_n^{\mathrm{mov}}-
\mathbb E_{[-m_{n-1}+1,R]}b_n^{\mathrm{mov}}\right\|_{2,\tau}
\leq Cn^2a^3e^{-R/(16a^2n)}.
\tag{13}
\]

The corresponding susceptibility and physical-generator tails retain the previous polynomial prefactors. Translation moves the support interval; it does not shorten this proved interval.

## Exact survival of the original site

At the cut immediately right of site zero, iterating the half-chain factorization gives independent spin-$s$ carrier algebras $\boldsymbol S_1,\ldots,\boldsymbol S_n$ and the output tail $\theta^n(\mathcal M_{[1,\infty)})$. Each carrier algebra has normalized trace and commutes with that output tail.

The physical Pauli transformation is affine in the original Pauli operator:

\[
\theta^n(\sigma_0^\alpha)
=P_n^{\alpha\beta}\sigma_0^\beta+w_n^\alpha,
\qquad P_n=A_1\cdots A_n,
\tag{14}
\]

where the coefficients lie in the extracted carrier algebra and

\[
(A_i)^{\alpha\beta}
=\left(1-\frac{2s(s+1)}{a^2}\right)\delta_{\alpha\beta}
+\frac{\{S_i^\alpha,S_i^\beta\}}{a^2}.
\]

The exact single-carrier contraction is

\[
\operatorname{tr}_s(A_iA_i^\dagger)=t_aI_3.
\]

Successive independent auxiliary traces imply

\[
\boxed{\operatorname{tr}_{\mathrm{aux}}(P_nP_n^\dagger)=t_a^nI_3.}
\tag{15}
\]

For a general right-half observable, use the exact decomposition

\[
A=C_0+\sum_\alpha\sigma_0^\alpha C_\alpha,
\qquad C_\alpha\in\mathcal M_{[1,\infty)}.
\]

After applying $\theta^n$, the only term retaining a Pauli factor at original site zero is

\[
\sum_{\alpha,\beta}P_n^{\alpha\beta}\sigma_0^\beta\theta^n(C_\alpha).
\]

The output-tail operators $\theta^n(C_\alpha)$ are independent of the extracted carriers. Orthogonality of the physical Pauli factors, (15), and trace preservation therefore give

\[
\begin{aligned}
\|(I-\mathbb E_+)\theta^nA\|_2^2
&=t_a^n\sum_\alpha\|C_\alpha\|_2^2\\
&=t_a^n\|(I-\mathbb E_+)A\|_2^2.
\end{aligned}
\]

This proves (1), first for bounded local observables and then by $L^2$ completion. It retains the full Pauli support; the rapidly decaying local two-point return does not remove the original-site factor from higher-weight Pauli strings.

For spin and current, (2) follows immediately. Since any window strictly to the right of zero is a subalgebra of $\mathcal M_{[1,\infty)}$, the best physical $L^2$ approximation on that window has at least the error in (2). In particular,

\[
\|\mathbb E_{[1,\infty)}\theta^nS_0^z\|_2^2
=\frac{1-t_a^n}{4}
\leq\frac{n\chi_a}{a^4}.
\tag{16}
\]

Thus a centered window excluding zero captures a vanishing fraction of spin norm when $n=o(a^2)$.

There is also an independent fixed-$a$ dimension obstruction. The [centered locality note](centered-carrier-locality-obstruction.md) proves that a window moving at $v_a$ cannot have exponentially small errors outside a sublinear width as $n\to\infty$: the half-chain factor transports an algebra of dimension $2a$ per step, while $v_a>\log_2(2a)$ for every $a>1$. This addresses the regime in which the elementary anchor factor $t_a^n$ has already decayed.

## Drift of correlations versus location of an operator

The distinction is visible in one step. For $m\geq1$,

\[
\mathbb E_{[m,\infty)}\theta(S_0^z)
=\frac{r_a^{m-1}}{a^2}B_{a,m}^z,
\qquad r_a=1-a^{-2}.
\]

Expanding the normalized Pauli operator in the orthogonal Pauli-word basis gives a positive distribution of its leftmost occupied site $L$. Its exact probabilities are

\[
\mathbb P(L=0)=t_a,
\qquad
\mathbb P(L=x)=(1-t_a)(1-r_a^2)r_a^{2(x-1)},\quad x\geq1.
\]

Consequently

\[
\boxed{\mathbb E L=\frac{4\chi_a}{2a^2-1}\longrightarrow\frac23.}
\tag{17}
\]

The spin two-point drift is instead $v_a=4\chi_a\sim4a^2/3$. It is a moment of a signed spin-correlation kernel, not the mean of this positive operator-support distribution. No independent-increment law for $L$ under repeated transformations is asserted.

The moving gauge is therefore algebraically legitimate and removes one susceptibility obstruction. Its full-operator locality cannot be improved by placing generic iterated spins or currents in a narrow window about the spin drift. A special estimate for the residual carrier height in (9), or a product trial that controls its distributed support directly, remains a distinct possibility.
