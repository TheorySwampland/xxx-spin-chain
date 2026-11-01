# A complete fixed-flux spectral source

Date: 2026-11-01. Status: exact finite-volume representation and controlled boundary regulator, not independently reviewed. No numerical computation was performed.

The two-seam echo can be approximated using a fixed nonzero boundary flux placed outside the source light cone. The flux need not tend to zero. For that finite homogeneous XXX chain, the full transfer algebra has a complete orthogonal set of one-dimensional joint spectral projectors, including every magnetization sector. The echo then has an exact finite sum over four such projectors from two nearby twists.

This removes an ambiguity about completeness at the periodic descendant limit. It does not remove the source: its weights contain coherent overlap quartets. Unitarity controls a positive regrouping of those quartets, but does not supply a volume-independent absolute bound on the expanded sum.

## A remote boundary flux

Fix

\[
K_\phi=e^{i\phi\sigma^z},\qquad \phi\notin\pi\mathbb Z,
\]

independently of time and ring size. On a ring of $m\geq3$ sites, use the unnormalized transfer

\[
\mathsf t_\phi(u)=\operatorname{tr}_a
\left[K_{\phi,a}L_{am}(u)\cdots L_{a1}(u)\right],
\qquad L_{ax}(u)=uI+iP_{ax}.
\tag{1}
\]

Its regular-point unitary and Hamiltonian are

\[
A_\phi=i^{-m}\mathsf t_\phi(0)=K_{\phi,1}\mathsf S,
\]

\[
\begin{aligned}
H_\phi
&=\frac i2\mathsf t'_\phi(0)\mathsf t_\phi(0)^{-1}-\frac m4I\\
&=\sum_{x=1}^{m-1}\boldsymbol S_x\cdot\boldsymbol S_{x+1}
+K_{\phi,1}(\boldsymbol S_m\cdot\boldsymbol S_1)K_{\phi,1}^*.
\end{aligned}
\tag{2}
\]

Here $\mathsf S$ shifts one site to the right. Thus $H_\phi$ is Hermitian, belongs to the commuting transfer algebra, and differs from the periodic XXX Hamiltonian only on the wrap bond.

Place the counted interval $I=[d+1,d+n]$ a distance at least $r$ from that bond in either direction. Let $D_I(\eta)=\exp(i\eta\sum_{x\in I}\sigma_x^z)$ and

\[
\chi^{(m,\phi)}_n(\eta,t)
=\tau_m\!\left[e^{itH_\phi}D_I(\eta)e^{-itH_\phi}D_I(\eta)^*\right].
\tag{3}
\]

The perturbation $D_IH_\phi D_I^*-H_\phi$ has exactly the two ordinary local seams from [the two-seam source](two-seam-current-source.md). Its cocycle comparison with the infinite-chain source therefore obeys the same locality estimate, uniformly in $\phi$:

\[
\boxed{
\left|\chi^{(m,\phi)}_n(\eta,t)-\chi_n(\eta,t)\right|
\leq C(1+|t|)\min\{1,|\eta|\}
e^{-\mu(r-v|t|)}.
}
\tag{4}
\]

Indeed, compare the two unitary cocycles by Duhamel's formula. Their generators are the evolutions of the same two seam bonds; a Lieb–Robinson bound controls the effect of the remote boundary. The norm of the twisted bond equals that of the original bond, so the constants do not depend on the flux.

Write $B_I(t)=Q_I-\alpha_t(Q_I)$ and $B_I^{(m,\phi)}(t)=Q_I-e^{itH_\phi}Q_Ie^{-itH_\phi}$. The corresponding curvature estimate is

\[
\boxed{
\frac1L\left|\tau_m[(B_I^{(m,\phi)}(t))^2]-\tau[B_I(t)^2]\right|
\leq C\frac{\sqrt n}{L}(1+|t|)e^{-\mu(r-v|t|)}.
}
\tag{5}
\]

Use continuity to compare the two integrated seam currents, then $\|B_I\|_2,\|B_I^{(m,\phi)}\|_2\leq2\sqrt n$. For $L\asymp t^{2/3}$ and $n\leq RL$, a margin $r=vt+3\mu^{-1}\log(2+t)$ makes (4) and (5) vanish while $m=O_R(t)$. The thermodynamic source can consequently be recovered with $\phi$ fixed, without a periodic-twist limit inside any spectral summand.

## Adjoint closure and the complete joint spectrum

The ordinary Hilbert-space adjoint of (1) has a useful exact form:

\[
\boxed{\mathsf t_\phi(u)^*=\mathsf t_\phi(\bar u-i).}
\tag{6}
\]

Here is a direct proof that fixes the reversal convention. Let $C=i\sigma^y$ act on the auxiliary spin. The spin-half permutation satisfies

\[
CP_{ax}^{t_a}C^{-1}=I-P_{ax},
\qquad
CL_{ax}(v)^{t_a}C^{-1}=(v+i)I-iP_{ax}.
\tag{7}
\]

For $v=\bar u-i$, the second expression is $L_{ax}(u)^*$. Also $C^{-1}K_\phi^*C=K_\phi^{\mathsf T}$. Taking the adjoint of the transfer reverses the order of its local factors. Their operator coefficients on different physical sites commute, so partial transposition in the auxiliary spin reverses that order back. Auxiliary trace is invariant under this transposition. These three observations give (6), with no extra sign or spatial reflection.

In particular,

\[
\boxed{\mathsf t_\phi(x-i/2)^*=\mathsf t_\phi(x-i/2)
\quad(x\in\mathbb R).}
\tag{8}
\]

The transfer coefficients hence generate a commutative $*$-algebra. In rank two, the only additional antisymmetric fused transfer is the scalar quantum determinant; higher fused transfers are generated from these. Thus this is the represented $\mathfrak{gl}_2$ Bethe algebra.

[Chernyak–Leurent–Volin, Theorem 4.6 and Corollaries 4.7–4.9](https://arxiv.org/pdf/2004.02865v2), identify the Bethe algebra with the Wronskian algebra, give its regular representation on each weight space, and imply simple joint spectrum when it is diagonalizable. Their sufficient specialization condition is $\theta_j+\hbar\ne\theta_k$ for $j<k$, with pairwise distinct twist eigenvalues. Here $\hbar=i$, all $\theta_j=0$, and the two twist eigenvalues are distinct, so the hypotheses hold. The rank-two generator statement follows from their Section 2.3. The adjoint argument above supplies diagonalizability directly in the physical inner product.

Different magnetization sectors are also separated by the fundamental transfer. Its coefficient of $u^{m-1}$ is

\[
i\sum_{x=1}^mK_{\phi,x}
=im\cos\phi\,I-\sin\phi\,Q_{\rm tot},
\qquad Q_{\rm tot}=\sum_x\sigma_x^z.
\tag{9}
\]

Consequently the full $2^m$-dimensional space has a complete orthogonal collection of rank-one joint projectors $P_\alpha^\phi$. Accidental degeneracies of $H_\phi$ alone cause no difficulty. Nor is any assertion needed that all solutions of ordinary ratio-form Bethe equations have regular roots: the completeness input concerns the Wronskian algebra.

There is a finite polynomial construction of these projectors. Choose $m+1$ distinct real values $x_j$ and a real linear combination

\[
X_\phi=\sum_{j=0}^m a_j\mathsf t_\phi(x_j-i/2)
\]

whose joint eigenvalues $\xi_\alpha$ are distinct. Such coefficient choices exist because the evaluation points determine the transfer polynomial and its joint spectrum is simple; the excluded choices lie in finitely many real hyperplanes. Then

\[
\boxed{
P_\alpha^\phi
=\prod_{\gamma\ne\alpha}
\frac{X_\phi-\xi_\gamma I}{\xi_\alpha-\xi_\gamma}.
}
\tag{10}
\]

These are the actual orthogonal spectral projectors. Formula (10) is a finite algebraic construction, without a claim of a uniformly well-conditioned large-volume interpolation.

## Two nearby twists retain the interval source

Put $g_\eta=e^{i\eta\sigma^z}$ and $B=A_{\phi+\eta}$. For real $\eta$ small enough that $\phi+\eta\notin\pi\mathbb Z$, both transfer algebras have the preceding complete joint spectra. Because the twists are axial,

\[
B=g_{\eta,1}A_\phi,
\qquad
A_\phi g_{\eta,x}A_\phi^{-1}=g_{\eta,x+1}.
\]

Thus for the remote interval,

\[
\boxed{D_I(\eta)=A_\phi^d B^n A_\phi^{-(n+d)}.}
\tag{11}
\]

Commuting $A_\phi$ through the Hamiltonian evolution and using traciality yields

\[
\boxed{
\chi^{(m,\phi)}_n(\eta,t)
=2^{-m}\operatorname{Tr}
\left(e^{itH_\phi}B^ne^{-itH_\phi}B^{-n}\right).
}
\tag{12}
\]

This also proves independence of $d$, while the remote placement was needed for the locality comparison. The two twists used in (12) are global boundary twists. The Hamiltonian gauge conjugation in (3) still creates the two opposite local seams; these are distinct descriptions of the same source, not an identification of a global twist with a zero-net-flux perturbation.

Let $P_\alpha=P_\alpha^\phi$ and $\widetilde P_\beta=P_\beta^{\phi+\eta}$ be the full joint projectors. Write

\[
H_\phi P_\alpha=E_\alpha P_\alpha,
\qquad B\widetilde P_\beta=b_\beta\widetilde P_\beta,
\qquad |b_\beta|=1.
\]

If $\lambda_\alpha(u)$ is the unnormalized transfer eigenvalue at flux $\phi$, then $E_\alpha=(i/2)\lambda'_\alpha(0)/\lambda_\alpha(0)-m/4$. The $b_\beta$ are $i^{-m}$ times the regular-point eigenvalues at flux $\phi+\eta$. Inserting the two complete resolutions of the identity gives

\[
\boxed{
\chi^{(m,\phi)}_n(\eta,t)
=2^{-m}\sum_{\alpha,\gamma,\beta,\delta}
e^{it(E_\alpha-E_\gamma)}
\left(\frac{b_\beta}{b_\delta}\right)^n
\operatorname{Tr}
\left(P_\alpha\widetilde P_\beta P_\gamma\widetilde P_\delta\right).
}
\tag{13}
\]

Every term is finite, and (10) specifies its projector weight. The complete finite sum must be formed before the limit $m,t\to\infty$ or the source curvature is taken.

## Coherent overlap and its absolute-sum obstruction

Choose normalized joint eigenvectors and set $O_{\alpha\beta}=\langle\alpha|\widetilde\beta\rangle$. The projector trace in (13) is the gauge-invariant quartet

\[
O_{\alpha\beta}\overline{O_{\gamma\beta}}
O_{\gamma\delta}\overline{O_{\alpha\delta}}.
\tag{14}
\]

The positive Hamiltonian-frequency representation is recovered by the coherent regrouping

\[
\begin{aligned}
p_{\alpha\gamma}
&=2^{-m}\left|
\sum_\beta b_\beta^n
O_{\alpha\beta}\overline{O_{\gamma\beta}}
\right|^2,\\
\chi^{(m,\phi)}_n(\eta,t)
&=\sum_{\alpha,\gamma}
e^{it(E_\alpha-E_\gamma)}p_{\alpha\gamma}.
\end{aligned}
\tag{15}
\]

The matrix inside the modulus is $B^n$ in the $\phi$ basis, hence is unitary. Therefore $p\geq0$, $\sum p=1$, and both its marginals equal $2^{-m}$. This gives a volume-independent bound on the complete source. Static diagonal overlap probabilities $|O_{\alpha\beta}|^2$ do not replace the off-diagonal coherent amplitudes in (15).

The distinction can be quantified without a dynamical assumption. Both bases preserve total magnetization, whose sector with $M$ down spins has dimension $d_M=\binom mM$. Since all phase factors in (13) have modulus one, its expanded absolute coefficient sum is

\[
\mathcal A_m
=2^{-m}\sum_{\alpha,\gamma}
\left(\sum_\beta
|O_{\alpha\beta}|\,|O_{\gamma\beta}|
\right)^2.
\]

The diagonal terms equal one, and Cauchy–Schwarz bounds each same-sector inner sum by one. Hence

\[
\boxed{
1\leq\mathcal A_m
\leq2^{-m}\sum_{M=0}^m d_M^2
=2^{-m}\binom{2m}{m}.
}
\tag{16}
\]

Permutation overlap matrices attain the lower bound. Flat Fourier matrices in each magnetization block attain the upper bound. These are statements about magnetization-preserving unitary matrices, not claims that the XXX overlap matrix attains the upper bound. They show precisely that unitarity and sector completeness alone cannot justify a volume-uniform absolute majorant for the quartet expansion.

The regular-point transfer itself also remains degenerate. Indeed,

\[
A_\phi^m=K_\phi^{\otimes m},
\qquad
B^m=K_{\phi+\eta}^{\otimes m}.
\tag{17}
\]

In a fixed charge sector $Q_{\rm tot}=q$, all $b_\beta$ satisfy $b_\beta^m=e^{i(\phi+\eta)q}$. Every nonzero quartet lies within one such sector, so $b_\beta/b_\delta$ is an $m$th root of unity. The continuous counting-field dependence is retained by the projectors and their overlaps. One cannot construct (10) from the regular-point translation eigenvalues alone or infer that its spectrum becomes simple when the flux is nonzero.

## Consequence for the profile target

For the fixed-flux echo, the tracial two-measurement law still has the same binomial marginals. Thus for $\eta=\theta/\sqrt L$ the general unitary curvature estimate is

\[
0\leq
\frac{\tau_m[(B_I^{(m,\phi)}(t))^2]}L
-\frac{2[1-\operatorname{Re}\chi^{(m,\phi)}_n(\theta/\sqrt L,t)]}{\theta^2}
\leq4\theta^2(n/L)^2.
\tag{18}
\]

Only the cosine remainder and the fourth moment of the two binomial marginals are used. A finite-flux reflection or spin-reversal identity is not required. Together, (5) and (18) transfer the anchored profile target to the complete source (13) with a fixed nonzero flux, a box of length $O(t)$, and $n\asymp t^{2/3}$.

The new finite representation eliminates a periodic-completeness and descendant-regularization issue while keeping the entire source. It does not evaluate (13), bound its actual overlap quartets uniformly in the observation scale, or produce a Fredholm reduction. The remaining task is a coherent large-volume resummation, with the source weights retained, that controls the curvature after the long-time limit.
