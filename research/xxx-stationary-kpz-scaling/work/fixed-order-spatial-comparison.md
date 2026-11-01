# A fixed-order spatial comparison for the growing source

Date: 2026-11-01. Status: analytic channel and semigroup estimate, not independently reviewed. No numerical computation was performed.

The physical-to-cut prefix reconstruction holds in the larger sufficient static window

\[
\boxed{N\to\infty,\qquad N^{13}=o(\log a).}
\tag{1}
\]

The estimate compares the actual coherent auxiliary return at physical length $L\simeq a^2N$ with the stationary classical sequential-carrier diffusion. It retains the propagated source and detector. The improvement comes from expanding a column only to the order needed for its diffusion generator: four angular derivatives suffice, independently of the number of carriers. Exact remaining factors remain contractions. This replaces the carrier-dependent Sobolev order and double-exponential parameter cost in [the preceding spatial comparison](spatial-channel-comparison.md).

The exponent $13$ is deliberately conservative. The resulting window is larger than $N^2\log(e+N)=o(\log\log a)$, but still does not allow $N$ to be a power of $a$. The separate growing-time semiclassical comparison is unchanged.

## Exact channel and harmonic identification

Use the conventions of the preceding spatial comparison. There are $n$ spin-$(a-1/2)$ carriers, with normalized spin coordinates $S_i/a$, and

\[
\mathcal E_{a,n}(X)
=\operatorname{tr}_{1/2}
\left[(U_n\cdots U_1)^*(I\otimes X)(U_n\cdots U_1)\right],
\qquad
U_i=\frac{1/2+\sigma\cdot S_i}{a}.
\tag{2}
\]

Let $\mathcal Q_{a,n}$ be the spin-harmonic map defined there, with local cutoff $\ell\leq2a-1$. Write $\Pi_a$ for that local harmonic projection. On the classical product sphere, set

\[
\mathscr A=-\sum_{i=1}^n\Delta_i,
\qquad
\|f\|_{H^m}=\|(1+\mathscr A)^{m/2}f\|_2.
\]

The limiting generator is

\[
\mathcal L_n
=\frac12\sum_i\Delta_i
+\sum_{i<j}D_i^*\cdot O_{i+1}\cdots O_{j-1}D_j,
\qquad
D_i^\alpha=(e_\alpha-n_i^\alpha n_i)\cdot\nabla_i,
\quad O_i=2n_in_i^{\mathsf T}-I.
\tag{3}
\]

Its semigroup $P_n(u)=e^{u\mathcal L_n}$ and the channel in (2) are contractions in their stationary $L^2$ spaces. The time step of (2) is $h=a^{-2}$.

## A projection-safe unitary extension

On the four-dimensional physical operator space, use the orthonormal identity/Pauli decomposition $\mathbb C\oplus\mathbb C^3$. Conjugation by one gate is a unitary operator on that physical operator space tensored with the local auxiliary operator Hilbert space. Transport it to the retained spherical harmonics and extend it by the identity on $\operatorname{Ran}(I-\Pi_a)$. Denote the resulting unitary by $\mathsf C_i^{(a)}$. Its scalar corner is the exact one-site auxiliary channel on the retained ranks.

This extension preserves $\Pi_a$. Therefore the conjugation product $\mathsf C_1^{(a)}\cdots\mathsf C_n^{(a)}$ preserves the full tensor cutoff, and its physical scalar corner, denoted $\widetilde{\mathcal E}_{a,n}$, obeys

\[
\boxed{
\mathcal E_{a,n}\mathcal Q_{a,n}f
=\mathcal Q_{a,n}\widetilde{\mathcal E}_{a,n}f.
}
\tag{4}
\]

Thus a full classical test function can be used in the comparison without commuting a moving harmonic cutoff through the semigroup.

Let $J_i^\alpha$ be the local rotation generators on spherical harmonics, and let $J_p^\alpha$ be the bounded spin-zero/spin-one generator on the physical operator space. Joint rotation covariance gives the exact identity

\[
\boxed{
[J_i^\alpha,\mathsf C_i^{(a)}]
=-[J_p^\alpha,\mathsf C_i^{(a)}].
}
\tag{5}
\]

It continues to hold across the cutoff because $\Pi_a$ commutes with every $J_i^\alpha$, and the extension on its complement is the identity. Repeated local rotation commutators of any fixed order are consequently bounded uniformly in $a$. Rotations at a different carrier commute with $\mathsf C_i^{(a)}$.

The leading block

\[
\mathsf D_i=\begin{pmatrix}I&0\\0&O_i\end{pmatrix}
\tag{6}
\]

is also unitary and has the same covariance and commutator bounds. Both $\mathsf C_i^{(a)}$ and $\mathsf D_i$ change the local harmonic rank by at most two.

For any subproduct $\mathsf W$ of these blocks that visits each carrier at most once, the Leibniz rule and (5) therefore give, for every fixed integer $m\geq0$,

\[
\boxed{
\|\mathsf W f\|_{H^m}
\leq C_m(1+n)^{m/2}\|f\|_{H^m}.
}
\tag{7}
\]

There is no factor exponential in the subproduct length. To see the parameter count, commute a word of $m$ local rotations through $\mathsf W$. Each rotation differentiates only the block at its own carrier; its commutator is uniformly bounded by (5). Summing the squares over the $(3n)^m$ derivative words supplies at most $(1+n)^m$ in the squared norm. The undifferentiated subproducts are unitary. Rotation-word norms of order at most $m$ are equivalent, with constants depending only on $m$, to the displayed $H^m$ norm because each local Casimir commutes with every local rotation.

## Local difference estimates at fixed derivative order

Put $\mathsf Z_i=\mathsf C_i^{(a)}-\mathsf D_i$. The exact local blocks from the preceding spatial comparison imply the following bounds; physical matrix indices are included in their norms:

\[
\begin{aligned}
\|\mathsf Z_i f\|_{H^{r-1}}
&\leq C_r a^{-1}\|f\|_{H^r}, &&r\geq1,\\
\|\mathsf Z_i^{\mathrm{diag}} f\|_{H^{r-2}}
&\leq C_r a^{-2}\|f\|_{H^r}, &&r\geq2,\\
\left\|\left(\mathsf Z_i^{\mathrm{off}}
-a^{-1}\begin{pmatrix}0&D_i^*\\D_i&0\end{pmatrix}\right)f\right\|_{H^{r-3}}
&\leq C_r a^{-3}\|f\|_{H^r}, &&r\geq3.
\end{aligned}
\tag{8}
\]

The physical scalar corner has the sharper identity with cutoff remainder

\[
\boxed{
\left\|\left(\mathsf Z_i^{00}-\frac{\Delta_i}{2a^2}\right)f\right\|_2
\leq C a^{-4}\|f\|_{H^4}.
}
\tag{9}
\]

These estimates have constants independent of $n$ and $a$. Here is the local rank justification, including the highest retained rank. The normalized anticommutator has edge coefficient $\sqrt{1-\ell^2/(4a^2)}$ relative to coordinate multiplication. Its error is $O(\ell^2/a^2)$; the adjacent-rank commutator in the off-diagonal block adds only one power of $\ell$, giving the $a^{-3}H^3$ error in (8). The vector diagonal block has an $a^{-2}H^2$ error. Outside the retained range, $\ell\geq2a$, so its bounded difference from the leading block obeys the same weighted estimate. The scalar extension differs from $I+\Delta_i/(2a^2)$ only on those omitted ranks, where $a^{-2}\ell^2\leq C a^{-4}\ell^4$; this proves (9).

The first line of (8) follows from the off-diagonal $a^{-1}H^1$ estimate and the diagonal $a^{-2}H^2$ estimate combined with its uniform $L^2$ bound. Equivalently, interpolate the latter two bounds on each local finite-band block. Changing local rank by at most two transfers these bounds to the global Sobolev weights without a factor depending on the spectator dimensions. These arguments do not assume Sobolev contractivity of the full exact row.

## Stop the column expansion after four differences

Expand the ordered product of $\mathsf C_i^{(a)}=\mathsf D_i+\mathsf Z_i$ through three selected differences. Collect every remaining term by its first four selected differences from the right. The factors to the left of the fourth difference remain an exact product of $\mathsf C_i^{(a)}$; all factors between the four selected differences are leading $\mathsf D_i$ blocks. This is an exact finite telescoping expansion, rather than a sum over every physical-index path.

Each four-difference remainder term costs $Ca^{-4}\|f\|_{H^4}$ by the first line of (8). Applying (7) to its intervening leading segments costs at most

\[
(1+n)^{(4+3+2+1)/2}=(1+n)^5.
\]

There are at most $n^4$ choices of the four positions. The entire remainder is consequently bounded by $C(1+n)^9a^{-4}\|f\|_{H^4}$. The exact product remaining on its left is used only in $L^2$, where it is unitary.

Now take the physical scalar corner of the terms containing at most three differences. A scalar-to-scalar path has an even number of off-diagonal blocks.

* One scalar difference contributes $\Delta_i/(2a^2)$, with the remainder (9).
* Two off-diagonal differences contribute $a^{-2}D_i^*\cdot O_{i+1}\cdots O_{j-1}D_j$. Replacing either off-diagonal block by its remainder costs four derivatives and $a^{-4}$ by (8).
* Two diagonal scalar differences already cost $a^{-4}H^4$.
* Three differences contain either two off-diagonal blocks and one diagonal block, or only scalar diagonal blocks. The former costs $a^{-1}a^{-1}a^{-2}$ with four derivatives. For the latter, use the $a^{-2}H^2$ estimate on two scalar blocks and the uniform bound on the third; the scalar blocks act at distinct carriers and commute with their Casimirs.

The remaining leading segments are covered by (7). Including their polynomial factors and at most $n^3$ positions stays below the common conservative power $(1+n)^{12}$. The only terms of order $a^{-2}$ are exactly (3). Hence

\[
\boxed{
\left\|\mathcal E_{a,n}\mathcal Q_{a,n}f
-\mathcal Q_{a,n}(f+a^{-2}\mathcal L_nf)\right\|_2
\leq C(1+n)^{12}a^{-4}\|f\|_{H^4}.
}
\tag{10}
\]

The derivative order is fixed. Higher-transition terms have not been approximated by an operator acting on a high-order Sobolev space; the four selected small differences suffice while the rest of their exact product remains contractive.

## Polynomial Sobolev cost for the classical semigroup

The classical generator has the Stratonovich representation

\[
\mathcal L_n=\frac12\sum_{\alpha=1}^3X_\alpha^2,
\qquad
X_\alpha
=\sum_i(P_iO_{i-1}\cdots O_1e_\alpha)\cdot\nabla_i,
\tag{11}
\]

with product-uniform invariant measure. Express the tangent gradients in the divergence-free local rotation fields. Each coefficient of $X_\alpha$ and each of its fixed local-rotation derivatives through order six is bounded by an absolute constant depending only on the derivative order: a specified local rotation differentiates only the factor carrying that site. There are $3n$ such coefficient components. The divergence and its fixed-order derivatives are bounded by $Cn$.

These elementary coefficient bounds yield

\[
\boxed{
\|P_n(u)f\|_{H^4}
\leq e^{C(1+n)^{12}u}\|f\|_{H^4},\qquad u\geq0.
}
\tag{12}
\]

One can verify the polynomial parameter dependence directly in the energy calculation. For a local-rotation word $J_w$ of length at most four, put $Y_{w,\alpha}=[J_w,X_\alpha]$. This is a differential operator of order at most $|w|$ with at most $C n$ coefficient terms, all uniformly bounded with their required derivatives. Its commutator with $X_\alpha$ has at most $C n^2$ such terms. Counting the derivative words gives

\[
\sum_{|w|\leq4,\alpha}
\left(\|Y_{w,\alpha}f\|_2^2
+\|[Y_{w,\alpha},X_\alpha]f\|_2^2\right)
\leq C(1+n)^8\|f\|_{H^4}^2.
\tag{13}
\]

Use

\[
[J_w,X_\alpha^2]
=2X_\alpha Y_{w,\alpha}
+[Y_{w,\alpha},X_\alpha].
\]

Stationarity gives the negative square $-\sum_\alpha\|X_\alpha J_wf\|_2^2$ in the differentiated energy. Integration by parts in the first term of the commutator, followed by Young's inequality, absorbs its highest derivative into that square. Its divergence term costs only the additional $Cn$ bound above. Equation (13) controls every remaining term by a polynomial in $n$ times $\|f\|_{H^4}^2$; the common power $12$ is more than sufficient. Gronwall proves (12), initially for smooth functions and then by the semigroup approximation. No ellipticity, spectral gap, or uniform derivative bound of the stochastic flow is assumed.

The same coefficient count gives $\|\mathcal L_n^2f\|_2\leq C(1+n)^{12}\|f\|_{H^4}$. Contractivity therefore bounds the ordinary semigroup Taylor remainder over $h=a^{-2}$ by $C(1+n)^{12}a^{-4}\|f\|_{H^4}$.

## Propagate the actual source

Combine this Taylor estimate with (10), and telescope the exact channel against $P_n(h)$. At every intermediate time use (12) on the propagated classical source, while keeping the quantum channel and harmonic map contractive. For every integer $L\geq0$ and $u=L/a^2$,

\[
\boxed{
\left\|\mathcal E_{a,n}^L\mathcal Q_{a,n}f
-\mathcal Q_{a,n}P_n(u)f\right\|_2
\leq C(1+n)^{12}u\,a^{-2}
e^{C(1+n)^{12}u}\|f\|_{H^4}.
}
\tag{14}
\]

This is a bound for the full propagated vector in its own microscopic Hilbert space, not only for an initial source or one column. In particular it allows the original detector to be paired with the complete evolved source without resetting either at a spatial tile boundary.

Set $K_n=\sum_iS_i^z$, $g_n=\sum_i n_i^z$, and $\chi_a=(a^2-1/4)/3$. The rank-one identification is exactly $K_n/a=\sqrt{1-1/(4a^2)}\,\mathcal Q_{a,n}g_n$. Also

\[
\|g_n\|_2^2=\frac n3,
\qquad \|g_n\|_{H^4}=9\sqrt{\frac n3}.
\]

Choose $L=\operatorname{round}(4\chi_an)$. Then $u=4n/3+O((n+1)/a^2)$. Use (14), the exact rank-one normalization, and a single generator bound to adjust this clock difference. After increasing the absolute constant, the normalized scalar return satisfies

\[
\boxed{
\left|
\frac{\langle K_n,\mathcal E_{a,n}^{L}K_n\rangle}{\chi_an}
-\frac3n\langle g_n,P_n(4n/3)g_n\rangle
\right|
\leq C(1+n)^{13}a^{-2}
e^{C(1+n)^{13}}.
}
\tag{15}
\]

Every propagated detector is retained implicitly by this norm comparison. In particular (15) is not obtained by adding independent short-interval Casimir plateaux.

## Prefix reconstruction and remaining scale

Condition (1) makes the right side of (15) tend to zero. The established classical prefix reconstruction gives $(3/n)\langle g_n,P_n(4n/3)g_n\rangle\to0$. The [exact quantum prefix identity](prefix-channel-saturation.md) then implies

\[
\boxed{
\frac1{\chi_aN}
\left\|\sum_{r=0}^{N-1}\theta_a^rB_{a,0}^z
-\sum_{x=0}^{\operatorname{round}(4\chi_aN)-1}S_x^z\right\|_2^2
\longrightarrow0
}
\tag{16}
\]

along every diagonal in (1). The same condition holds for any fixed positive multiple of $N$. Signed-prefix reflection and the existing bounded step-profile argument therefore transfer (16) to every Schwartz packet, uniformly under any common trace-preserving time evolution. Those passages need no new approximation estimate.

This improves the static source-transfer diagonal. It does not improve the finite-rapidity circuit approximation used for growing Hamiltonian time, whose present sufficient condition remains $N^{15}=o(\log\log\log a)$. Nor does (1) overlap the proposed late-current condition $N/a^{4/3}\to\infty$. Extending the direct finite-carrier diffusion estimate (15) to a power-law relation between $N$ and $a$ would need additional control of the classical source under its semigroup, beyond (12). The fixed-order channel expansion removes the earlier carrier-dependent derivative loss, but does not assert that this separate dynamical cost is polynomial in time.

A complementary [polynomial large-prefix theorem](polynomial-prefix-reconstruction.md) obtains reconstruction when $N/a^{26}\to\infty$ by a quantitative quantum Euler corrector. It compares the two normalized returns because each tends to zero, rather than by extending the finite-carrier semigroup estimate (15). The two proved static windows have different scale orderings; neither changes the separate growing-time semiclassical bound.
