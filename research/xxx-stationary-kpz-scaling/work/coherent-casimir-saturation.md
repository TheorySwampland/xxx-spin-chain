# Coherent source saturation on a growing physical interval

Date: 2026-11-01. Status: analytic finite-network bound, not independently reviewed. No numerical computation was performed.

The actual homogeneous seam-source Casimir has a uniform approximation on physical intervals much longer than the existing whole-sector contraction window. For $N$ zero-rapidity spin-$(a-1/2)$ carrier rows crossing $L$ physical qubits, let $\mathsf C_{a,N,L}$ denote the source Casimir mean from [the multiplicity-matrix evolution](matrix-seam-source.md). Put

\[
b_a=-\frac13+\frac1{3a^2},\qquad a\geq1.
\]

Then, for all integers $N,L\geq1$,

\[
\boxed{
\left|\mathsf C_{a,N,L}
-\frac{3L}{2}(1-b_a^N)\right|
\leq\sqrt{\frac{33}{5}}\,\frac{L^2}{a^2}.
}
\tag{1}
\]

In particular, if $L=o(a^2)$ and $N\to\infty$, the actual source obeys $\mathsf C_{a,N,L}/L\to3/2$. Its transferred Pauli-magnetization variance, equal to $4\mathsf C/3$, tends to $2L$ after this normalization. The estimate is uniform in every carrier count $N$ and retains the complete coherent evolution.

The proof does not contract the entire physical spin-one multiplicity space. It shows that the specific total-spin source is an approximate eigenvector of the exact row channel with error $O(L^{3/2}/a^2)$. Channel contractivity then sums that error uniformly over arbitrarily many rows. This extends the source estimate from the earlier full-sector window $L=O(\sqrt a)$ to $L=o(a^2)$.

## Rotate the same finite rectangle

Use normalized traces and write

\[
c_a=a^2-\frac14,\qquad \chi_a=\frac{c_a}{3},\qquad
K_N=\sum_{i=1}^NS_i^z,\qquad
M_L=\frac12\sum_{x=1}^L\sigma_x^z.
\]

Every elementary gate is the Hermitian unitary

\[
U_{i,x}=\frac{1/2+\boldsymbol\sigma_x\cdot\boldsymbol S_i}{a}.
\tag{2}
\]

The rectangle $W_{N,L}$ can be ordered by its physical columns or by its carrier rows: exchanging factors on distinct carrier and physical labels leaves the product unchanged. Fix either compatible orientation throughout. Column tracing gives the auxiliary channel $\mathcal E_{a,N}$ in the matrix-source note. Tracing each independent carrier row instead gives the physical channel

\[
\mathcal F_{a,L}(X)
=\operatorname{tr}_s\!\left[W_{1,L}^*(X\otimes I)W_{1,L}\right].
\tag{3}
\]

This is completely positive, unital, trace preserving, SU(2) covariant, and a contraction in physical tracial $L^2$. The complete physical compression of the rectangle is exactly $\mathcal F_{a,L}^N$.

Conservation of $K_N+M_L$ identifies the two source contractions:

\[
\boxed{
\begin{aligned}
\mathsf C_{a,N,L}
&=6\left[N\chi_a-
\langle K_N,\mathcal E_{a,N}^LK_N\rangle\right]\\
&=6\left[\frac L4-
\langle M_L,\mathcal F_{a,L}^NM_L\rangle\right].
\end{aligned}
}
\tag{4}
\]

For a direct verification, $W^*K_NW-K_N=-(W^*M_LW-M_L)$. The squared norm of either side is twice its static variance minus twice its return. The two returns are the respective conditional traces of the same rectangle. Multiplying by three gives (4), with the normalization of the source Casimir. This is an equality of coherent contractions, not a change to a rank-dephased network.

## One row and the finite boundary spin

Put

\[
r_a=1-a^{-2},\qquad
\alpha_a=\frac{2\chi_a}{a^2},\qquad
\Phi_{a,L}=\operatorname{tr}_s
\left[W_{1,L}^*(I\otimes S^z)W_{1,L}\right].
\]

Total-spin conservation in one row gives exactly

\[
\boxed{\mathcal F_{a,L}M_L=M_L-\Phi_{a,L}.}
\tag{5}
\]

The finite boundary-spin martingale in [the boundary algebra](boundary-spin-algebra.md) is precisely $\Phi_{a,L}$, with an interval reflection if the opposite row convention is selected. Its physical one-spin projection is

\[
\boxed{
P_1\Phi_{a,L}=\alpha_a
\sum_{j=0}^{L-1}r_a^j\sigma_{j+1}^z.
}
\tag{6}
\]

To see the coefficient, the first nonzero physical trace of the transformed auxiliary spin is $\alpha_a\sigma^z$, and each intervening identity site applies the auxiliary rank-one factor $r_a$. Reflection only reverses the order of these coefficients, which does not change any calculation below.

The exact density norm from [the locality calculation](charge-locality-rate.md), combined with the telescoping identity $q_{a,\leq L+1}=a^{-1}\sum_\alpha\sigma_0^\alpha\Phi_{a,L}^\alpha$, also gives

\[
\boxed{
\|\Phi_{a,L}\|_2^2
=\alpha_a^2\sum_{j=0}^{L-1}
\langle e_1,\mathbb T_a^je_1\rangle,
\qquad \mathbb T_a=I-\frac{\mathbb M_a}{a^4}.
}
\tag{7}
\]

Here $\mathbb M_a=M_{aa}(0)$ is the exact singlet Jacobi matrix of that calculation. The factor in (7) follows either by summing the orthogonal boundary-spin martingale increments or by dividing the squared exact-span charge norm by $3/a^2$. No limit in $L$ or $a$ is taken.

The transfer $\mathbb T_a$ is self-adjoint and has spectrum in $(-1,1)$. Its first two entries have the particularly simple values

\[
\boxed{
(\mathbb T_a)_{11}=r_a^2,
\qquad
|(\mathbb T_a)_{12}|^2
=\frac{12(a^2-1)^2}{5a^8}
\leq\frac{12}{5a^4}.
}
\tag{8}
\]

The second entry is absent, and is assigned value zero, at $a=1$. For completeness, the existing ground-state form has $g_1^2=3/4$, $g_1g_2=\sqrt{15}/12$, and conductances $c_0=a^2-1/4$, $c_1=(a^2-1)/2$. Hence $(\mathbb M_a)_{11}=(c_0+c_1)/g_1^2=2a^2-1$ and $| (\mathbb M_a)_{12}|=c_1/(g_1g_2)=6(a^2-1)/\sqrt{15}$, proving (8).

## Two transfer moments control the whole source remainder

Let $\nu_a$ be the probability spectral measure of $\mathbb T_a$ in $e_1$. Equations (8) say that its mean is $u_a=r_a^2$ and its variance is

\[
\kappa_a^2=\frac{12(a^2-1)^2}{5a^8}.
\]

For every integer $j\geq0$, Taylor's formula on $[-1,1]$ gives

\[
\boxed{
\left|\langle e_1,\mathbb T_a^je_1\rangle-u_a^j\right|
\leq\binom j2\kappa_a^2,
}
\tag{9}
\]

where the right side is zero for $j=0,1$. Indeed the linear Taylor term integrates to zero, and the second derivative of $t^j$ is bounded in absolute value by $j(j-1)$ on this interval. Negative eigenvalues create no problem.

Equations (6) and (7), and orthogonality of the physical one-spin projection, now give the exact identity

\[
\begin{aligned}
\left\|\Phi_{a,L}-\alpha_a\sum_{x=1}^L\sigma_x^z\right\|_2^2
=\alpha_a^2\sum_{j=0}^{L-1}
\left[
\langle e_1,\mathbb T_a^je_1\rangle-r_a^{2j}
+(1-r_a^j)^2\right].
\end{aligned}
\tag{10}
\]

This retains every higher Pauli weight of the finite boundary spin. The first difference is their accumulated norm contribution, while the last term is the deviation of the one-spin coefficients from a constant profile.

Use $0\leq r_a\leq1$, $1-r_a^j\leq j/a^2$, $\alpha_a\leq2/3$, and (9). Since $\sum_{j<L}\binom j2=\binom L3$, the result is

\[
\boxed{
\begin{aligned}
\left\|\Phi_{a,L}-\alpha_a\sum_{x=1}^L\sigma_x^z\right\|_2^2
&\leq\frac{4}{9a^4}
\left[\frac{L(L-1)(2L-1)}6+\frac{12}{5}\binom L3\right]\\
&\leq\frac{44}{135}\frac{L^3}{a^4}.
\end{aligned}
}
\tag{11}
\]

Finally $1-2\alpha_a=b_a$, so (5) turns (11) into the source-specific approximate eigenvector estimate

\[
\boxed{
\|(\mathcal F_{a,L}-b_aI)M_L\|_2
\leq\sqrt{\frac{44}{135}}\,\frac{L^{3/2}}{a^2}.
}
\tag{12}
\]

The relative error is $O(L/a^2)$ because $\|M_L\|_2=\sqrt L/2$. This bound concerns an explicit source, not the operator norm of $\mathcal F_{a,L}-b_aI$ on the whole rank-one sector.

## Sum the coherent row orbit without an iteration loss

Write $e=(\mathcal F_{a,L}-b_aI)M_L$. For every $N\geq1$,

\[
\mathcal F_{a,L}^NM_L-b_a^NM_L
=\sum_{j=0}^{N-1}b_a^j\mathcal F_{a,L}^{N-1-j}e.
\tag{13}
\]

Contractivity of $\mathcal F_{a,L}$ and $|b_a|\leq1/3$ therefore imply

\[
\boxed{
\sup_{N\geq1}\|
\mathcal F_{a,L}^NM_L-b_a^NM_L\|_2
\leq\frac32\sqrt{\frac{44}{135}}\,
\frac{L^{3/2}}{a^2}.
}
\tag{14}
\]

No decay assumption on the orbit of $e$ is needed. Its individual terms are weighted by the known scalar eigenvalue approximation. Combining (14), $\|M_L\|_2=\sqrt L/2$, and the exact dual return (4) proves (1). The constant is $6(\sqrt L/2)(3/2)\sqrt{44/135}=\sqrt{33/5}\,\sqrt L$.

For fixed $N$ and $L/a^2\to0$, (1) retains the alternating factor $b_a^N$. For growing $N$, it gives a plateau uniformly over all relative growth rates of $N$ and $a$ in this interval window. In particular, it is not obtained by multiplying a one-contact error by $N$.

## Exact first curvature in the physical length

Two physical sites admit a further exact evaluation. Their time-reversal-odd rank-one space is spanned by $\sigma_1^z,\sigma_2^z$; the rank-one cross product has even parity. In a compatible row orientation,

\[
\mathcal F_{a,2}(\sigma_1^z)=b_a\sigma_1^z,
\qquad
\mathcal F_{a,2}(\sigma_2^z)
=b_a\sigma_2^z+h_a\sigma_1^z,
\qquad
h_a=\frac{4\chi_a}{a^4}.
\tag{15}
\]

The cross coefficient follows by emitting $2S^z/a^2$ from the second physical gate and using conservation at the first gate. The quadrupole bath part cannot produce rank two on a single physical qubit, so no other odd vector is present. The nilpotent off-diagonal part of (15) squares to zero, giving

\[
\boxed{
\mathsf C_{a,N,1}=\frac32(1-b_a^N),
\qquad
\mathsf C_{a,N,2}
=3(1-b_a^N)-\frac32Nh_ab_a^{N-1}.
}
\tag{16}
\]

The expression is understood polynomially when $b_a=0$, with $b_a^0=1$. Thus the first physical-length curvature is exponentially small in $N$, with its alternating sign retained. This is the same exact signed overlap obtained from the reversed auxiliary emission in [the homogeneous reversal calculation](homogeneous-source-reversal.md). It is much smaller than an absolute current-source norm bound when $N$ is large.

## Real rapidity and a mixed carrier word

The source estimate also extends to a row with any real rapidity $\lambda$. Put

\[
D=a^2+\lambda^2,\qquad
r=1-D^{-1},\qquad
\alpha=\frac{2\chi_a}{D},\qquad
b=1-\frac{4\chi_a}{D}.
\]

The physical one-spin projection in (6) has coefficients $\alpha r^j$. The density norm in (7) uses $\mathbb T=I-\mathbb M_a/D^2$, whose first mean and variance satisfy

\[
u=1-\frac{2a^2-1}{D^2}
=r^2+\frac{2\lambda^2}{D^2},
\qquad
\kappa^2=\frac{12(a^2-1)^2}{5D^4}.
\tag{17}
\]

Here $0\leq r^2\leq u\leq1$. Apply the same spectral Taylor estimate around $u$, and use $0\leq u^j-r^{2j}\leq2j\lambda^2/D^2$. The exact analogue of (10) yields

\[
\boxed{
\|(\mathcal F_{a,L,\lambda}-bI)M_L\|_2^2
\leq\frac{4\chi_a^2}{D^4}
\left[\frac{11}{15}L^3+\lambda^2L^2\right].
}
\tag{18}
\]

The $\lambda^2$ term records the additional lower-weight source allowed away from zero rapidity. It is retained rather than being absorbed into a zero-rapidity parity assumption.

Now consider any finite word of fresh independent carrier rows, with sizes $a_1,\ldots,a_N$ and real rapidities $\lambda_1,\ldots,\lambda_N$. The row orientation may also be reversed: its physical channel is an interval reflection of the opposite-rapidity row channel, and $M_L$ is reflection invariant. Thus (18) has the same bound for either orientation. Define

\[
a_* =\min_i a_i,\qquad
b_i=1-\frac{4\chi_{a_i}}{a_i^2+\lambda_i^2},\qquad
|\lambda_i|\leq A a_i,
\qquad
q_A=\max\left\{\frac13,\frac{A^2}{1+A^2}\right\}<1.
\]

Each row obeys $|b_i|\leq q_A$. Since $\chi_a\leq a^2/3$, (18) gives the common source-error bound

\[
\|e_i\|_2
\leq\frac23\left[
\sqrt{\frac{11}{15}}\frac{L^{3/2}}{a_*^2}
+A\frac L{a_*}\right].
\]

The exact telescoping identity for the ordered product of row channels weights $e_i$ by $\prod_{j<i}b_j$, while all channels after that error are contractions. Therefore the total error is bounded by this displayed quantity divided by $1-q_A$, independently of $N$ and of the row ordering. The dual conservation identity (4) remains valid with $K=\sum_iS_i^z$, and proves

\[
\boxed{
\left|\mathsf C_{\mathrm{word},L}
-\frac{3L}{2}\left(1-\prod_{i=1}^Nb_i\right)\right|
\leq\frac2{1-q_A}
\left[
\sqrt{\frac{11}{15}}\frac{L^2}{a_*^2}
+A\frac{L^{3/2}}{a_*}\right].
}
\tag{19}
\]

Thus $L=o(a_*^2)$ controls the normalized Casimir of an arbitrary growing fresh-row word with bounded scaled real rapidities. If its number of rows tends to infinity, the scalar product tends to zero at least as $q_A^N$, and its Casimir per physical site tends to $3/2$. All carrier multiplicities and all row-to-row physical coherences remain present in this estimate. No commutativity or stochastic resetting of the physical spin is needed.

## Scope of the gain

Equation (1) estimates the actual Casimir of a growing homogeneous carrier rectangle and preserves every source multiplicity through the dual channel. It is stronger for this source than the existing whole-sector common-rotation contraction, whose admissible interval is only of order $\sqrt a$. The key improvement is the use of the exact boundary-spin spectral measure and its first two moments, followed by the uniform orbit identity (13).

The physical length in the calibrated reconstruction is of order $a^2$ times a growing index length. That critical aspect ratio lies beyond $L=o(a^2)$. The present estimate therefore neither compares the fundamental and calibrated Hamiltonian source nor proves the stationary KPZ profile. Equation (19) covers mixed sizes, real rapidities, and orientations only when the network has the stated fresh independent auxiliary rows. A centered signed boundary-flow word must first be given its actual boundary source; it cannot be replaced automatically by that contraction. The quantitative source plateau does not remove this distinction or include a fundamental carrier inside the condition $a_*\to\infty$.

## The prescribed prefix diagonal is unchanged

The [exact prefix identity](prefix-channel-saturation.md) needs $L=\operatorname{round}(4\chi_aN)$ and the vanishing of $R_{a,N}(L)/(\chi_aN)$, where $R_{a,N}(L)=\langle K_N,\mathcal E_{a,N}^LK_N\rangle$. Substitution in (1) and (4) gives only

\[
\boxed{
\frac{R_{a,N}(L)}{\chi_aN}=b_a^N+O(N),
\qquad
\frac{\|Q_{a,N}-M_L\|_2^2}{\chi_aN}
=2b_a^N+O(N)+O((a^2N)^{-1}).
}
\tag{20}
\]

The growing error is not a reconstruction estimate. The source window $L/a^2\to0$ is disjoint from this prescribed box, where $L/a^2\sim4N/3\to\infty$. In physical variables $L=\delta^{-2}$, the new window requires $\delta a\to\infty$, while the singular matching corner has $\delta a\to0$.

There is an intrinsic obstruction to extending the same scalar approximate-eigenvector mechanism to that box. Conditional-expectation contraction gives $\|\Phi_{a,L}\|_2\leq\sqrt{\chi_a}$, and (5) therefore implies, ignoring only endpoint rounding,

\[
\frac{\|(\mathcal F_{a,L}-I)M_L\|_2}{\|M_L\|_2}
\leq N^{-1/2},
\qquad
\frac{\|(\mathcal F_{a,L}-b_aI)M_L\|_2}{\|M_L\|_2}
\geq\frac{4\chi_a}{a^2}-N^{-1/2}
\longrightarrow\frac43.
\tag{21}
\]

Thus the row source is close to its unchanged value at the reconstruction scale. Its relative error as a $b_a$ eigenvector stays of order one; higher transfer moments cannot turn that particular approximation into a small error there.

Short-block tiling does not reset the auxiliary response. For a tile length $\ell$ the exact increment is

\[
\boxed{
R_{a,N}(j\ell)-R_{a,N}((j+1)\ell)
=\left\langle(\mathcal E_{a,N}^*)^{j\ell}K_N,
(I-\mathcal E_{a,N}^{\ell})K_N\right\rangle.
}
\tag{22}
\]

The new estimate controls the initial detector $K_N$, not the propagated detector in (22). The carriers retain this operator response across adjacent tiles even though the stationary background trace is a product state. A momentum average needs the same missing long-distance pairings: its prescribed momenta are of order $(a^2N)^{-1}$, below the inverse length of the controlled $o(a^2)$ interval. Neither independent tiling nor a sum of diagonal tile variances supplies those pairings.

Consequently (1) and (19) alone do not enlarge the original sufficient static window $N^2\log(e+N)=o(\log\log a)$, and do not change the separate growing-time condition $N^{15}=o(\log\log\log a)$. The proposed late fixed-probe regime is much farther away: using $\delta^{-2}=4\chi_aN$, the requirement $a=o(\delta^{-3/5})$ is equivalent to $N/a^{4/3}\to\infty$. No such diagonal follows from the present source plateau. This is a limitation of these estimates and their actual source identities, not a claim that reconstruction itself fails on a faster diagonal.

Subsequent arguments obtain two larger static windows by different source mechanisms: [fixed-order diffusion comparison](fixed-order-spatial-comparison.md) gives $N^{13}=o(\log a)$, while [the polynomial Euler corrector](polynomial-prefix-reconstruction.md) gives $N/a^{26}\to\infty$. The latter does overlap the late-current size arithmetic on the static side. Neither result extends the plateau (1) to the prescribed box or supplies the separate growing-time matching.
