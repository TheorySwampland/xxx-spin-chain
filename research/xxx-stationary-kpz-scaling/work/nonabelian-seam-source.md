# A positive SU(2) decomposition of the complete seam source

Date: 2026-11-01. Status: exact tracial representation identity and counting-moment inequality, not independently reviewed. No numerical computation was performed.

The complete interval counting source has a positive spin-character expansion. Its counting distribution is therefore an exact mixture of discrete uniform spin-multiplet distributions. This strengthens scalar counting-field positivity: it proves unimodality, identifies the anchored variance as a positive Casimir mean, and gives a fourth-moment inequality. It retains every fusion sector and does not replace coherent time evolution by a Markov process.

The result applies to the fundamental XXX flow, each scalar calibrated charge flow, and their mixed finite networks. It gives a positive source object for scalar comparison but does not yet estimate the difference of its dynamical Casimir means.

## A unitary representation on tracial operator space

Let $I$ contain $n$ physical spin-$1/2$ sites and write

\[
M_I^\alpha=\sum_{x\in I}S_x^\alpha,
\qquad Q_I=2M_I^z.
\]

For $g\in\mathrm{SU}(2)$ let $D_I(g)$ be its spin representation on this interval. Let $\alpha$ be any trace-preserving automorphism commuting with simultaneous global spin rotations. Hamiltonian time, calibrated-charge time and products of the exact carrier transformations satisfy these assumptions. Define

\[
\chi_I(g;\alpha)=\tau\!\left[\alpha(D_I(g))D_I(g)^*\right].
\tag{1}
\]

On $L^2(\tau)$, use the representation

\[
\boxed{\pi_\alpha(g)X=\alpha(D_I(g))X D_I(g)^*.}
\tag{2}
\]

Left and right multiplication commute, so (2) is an actual unitary group representation. Consequently $\chi_I(g;\alpha)=\langle I,\pi_\alpha(g)I\rangle$ is positive definite on the full group. Global rotation covariance and trace invariance also give

\[
\chi_I(hgh^{-1};\alpha)=\chi_I(g;\alpha).
\tag{3}
\]

Thus the function is central, not merely positive definite on its axial $U(1)$ subgroup. This argument works directly in the infinite tracial algebra; no global infinite-volume Hamiltonian unitary is assumed to belong to that algebra.

The two commuting factors in (2) each have spins at most $n/2$, with the same parity. Their tensor product contains only integer spins $\ell=0,1,\ldots,n$. Let $P_{\ell,\alpha}$ be its isotypic projection and put

\[
p_\ell(I;\alpha)=\|P_{\ell,\alpha}I\|_2^2.
\]

These are nonnegative and sum to one. Centrality makes the matrix coefficient within each magnetic multiplet proportional to its character. Therefore

\[
\boxed{
\chi_I(\eta;\alpha)
=\sum_{\ell=0}^n p_\ell(I;\alpha)
\frac{\sin((2\ell+1)\eta)}{(2\ell+1)\sin\eta},
\qquad p_\ell\geq0,\quad\sum_\ell p_\ell=1,
}
\tag{4}
\]

where $D_I(\eta)=e^{i\eta Q_I}$ and removable points are interpreted continuously. The coefficients can also be extracted from the full source by Haar orthogonality:

\[
p_\ell=\frac{2(2\ell+1)}\pi
\int_0^\pi\sin\eta\,\sin((2\ell+1)\eta)
\chi_I(\eta;\alpha)\,d\eta.
\tag{5}
\]

The integrand in (5) need not be positive; positivity of the result follows from the representation (2).

## An exact Casimir source

The infinitesimal generators of (2) are

\[
\mathbb J_\alpha^\beta=L_{\alpha(M_I^\beta)}-R_{M_I^\beta},
\qquad
\mathbb C_\alpha=\sum_{\beta=x,y,z}(\mathbb J_\alpha^\beta)^2.
\tag{6}
\]

The right multiplication sign is essential: the negative right generators satisfy the same $\mathfrak{su}(2)$ commutation relations as the left ones. The spectrum of $\mathbb C_\alpha$ is $\ell(\ell+1)$, and $p_\ell$ is its spectral measure in the identity vector. Rotation invariance then gives

\[
\boxed{
V_I(\alpha):=\tau\!\left[(Q_I-\alpha(Q_I))^2\right]
=\frac43\sum_{\ell=0}^np_\ell\ell(\ell+1)
=\frac43\langle I,\mathbb C_\alpha I\rangle.
}
\tag{7}
\]

For physical time evolution, $Q_I-\alpha_t(Q_I)$ is exactly the difference of the currents integrated through the two interval seams. Thus (7) retains the common history of both seams. Its positivity is unrelated to a nonnegative spatial spin correlation.

## Discrete uniform mixture and unimodality

At the tracial state, the [two-measurement counting law](two-seam-current-source.md) gives $\chi_I(\eta;\alpha)=\mathbb E e^{i\eta\Delta Q_I}$. The possible transfers are $\Delta Q_I=2k$, $k\in\{-n,\ldots,n\}$. Since

\[
\frac{\sin((2\ell+1)\eta)}{(2\ell+1)\sin\eta}
=\frac1{2\ell+1}\sum_{k=-\ell}^\ell e^{2i\eta k},
\]

equation (4) says exactly that, conditional on $\ell$, the transfer is uniform on the multiplet $\{-2\ell,-2\ell+2,\ldots,2\ell\}$. If $P_I(k)=\mathbb P(\Delta Q_I=2k)$, then

\[
\boxed{
P_I(k)=\sum_{\ell\geq|k|}\frac{p_\ell}{2\ell+1},
\qquad
p_\ell=(2\ell+1)[P_I(\ell)-P_I(\ell+1)].
}
\tag{8}
\]

In particular $P_I(k)$ is symmetric and nonincreasing for $k\geq0$. This is a finite-time consequence of the full $\mathrm{SU}(2)$ symmetry, stronger than the vanishing of odd moments alone. It does not require integrability.

There is also an exact continuous radial realization after adding a harmless uniform lattice cell. Let $U$ be independent and uniform on $[-1,1]$. Conditional on $\ell$, the law of $\Delta Q_I+U$ is uniform on $[-(2\ell+1),2\ell+1]$. Consequently

\[
\boxed{\Delta Q_I+U\ \stackrel{\rm law}{=}\ R\Omega_z,
\qquad R=2\ell+1,}
\tag{9}
\]

where $\Omega$ is an independent uniform unit vector. This constructs an isotropic three-dimensional random vector for this single counting experiment. It is not a construction of a simultaneous stochastic spin-transfer process at different times or intervals.

On an observation scale $L\to\infty$, the added variable $U/\sqrt L$ vanishes. The bound $V_I\leq4n$ gives tightness of $R/\sqrt L$ whenever $n/L$ stays bounded, since $\mathbb ER^2=3V_I+1$. Therefore every subsequential scaled counting-law limit is an isotropic radial mixture of uniform one-dimensional components. Its radius law remains dynamical and is not specified by symmetry.

## Fourth moment and the commutator correction

Write $c_\ell=\ell(\ell+1)$ and denote the scalar counting fourth moment by $M_{4,I}=\mathbb E(\Delta Q_I)^4$. Summing powers in a uniform multiplet gives

\[
V_I=\frac43\mathbb E_p c_\ell,
\qquad
\boxed{M_{4,I}=\frac{16}{15}\mathbb E_p[c_\ell(3c_\ell-1)].}
\tag{10}
\]

Jensen's inequality for $c_\ell$ yields the exact finite-time bound

\[
\boxed{M_{4,I}\geq\frac95V_I^2-\frac45V_I.}
\tag{11}
\]

In particular, for any sequence with $V_I\to\infty$, the counting kurtosis has lower limit at least $9/5$. No growing-variance asymptotic is assumed to derive (11). The existing binomial-marginal upper bound $M_{4,I}\leq48n^2$ remains valid, so (11) is consistent with the required uniform curvature estimate.

This fourth moment must be distinguished from the fourth tracial moment of the current-difference operator. Put $X=\alpha(Q_I)$, $Y=Q_I$. The two-measurement expansion and cyclicity give the exact relation

\[
\boxed{
M_{4,I}=\tau[(X-Y)^4]+\|[X,Y]\|_2^2.
}
\tag{12}
\]

Indeed the first expansion contains $6\tau(X^2Y^2)$, while the fourth power contains $4\tau(X^2Y^2)+2\tau(XYXY)$. Their difference is $\|[X,Y]\|_2^2$. Only the second moments coincide automatically. Thus (11) does not silently identify quantum operator moments with a classical transfer law.

## The scalar fundamental comparison in this source

The character weights also have a time-uniform label cutoff. The tracial counting marginals give $\mathbb E e^{v\Delta Q_I}\leq e^{2nv^2}$ and hence $\mathbb P(|\Delta Q_I|\geq r)\leq2e^{-r^2/(8n)}$. Conditional on any $\ell\geq r\geq1$, at least half of its uniform multiplet has $|\Delta Q_I|\geq r$. Therefore

\[
\boxed{\sum_{\ell\geq r}p_\ell\leq
\min\{1,4e^{-r^2/(8n)}\}.}
\tag{12a}
\]

In particular, for an observation length $L\geq1$, $n\leq UL$, and any $b\geq1$,

\[
\frac1L\sum_{\ell<b}p_\ell c_\ell\leq\frac{b(b+1)}L,
\]

\[
\boxed{
\frac1L\sum_{\ell\geq R\sqrt L}p_\ell c_\ell
\leq C_U(1+R^2)e^{-c_U R^2},\qquad R\geq1.
}
\tag{12b}
\]

The second bound follows by summation of the tail (12a); endpoint rounding is absorbed in its constants. These bounds hold for every time and every scalar-charge flow, as well as for positive time averages of their weights.

On the explicit fundamental-to-giant comparison diagonal, $L=\delta^{-2}=v_aN$ with $v_a=a^2\gamma_a$. Choose $b=aN^{1/4}$. Then $b/a\to\infty$, while $b^2/L=O(N^{-1/2})$. Consequently the normalized Casimir mean can be restricted, with error

\[
\boxed{O_U(N^{-1/2})+C_U(1+R^2)e^{-c_U R^2},}
\tag{12c}
\]

to the band $aN^{1/4}\leq\ell\leq R/\delta$, uniformly over all times. This is genuine source-weight control on a band separated from the calibrated auxiliary size. The label $\ell$ is the seam representation rank from (2), however, not automatically the carrier label in the existing mixed-current kernel. Relating the corresponding multiplicity spaces is an additional dynamical or intertwining step; (12c) does not substitute one for the other.

For each physical interval and positive scaled Laplace parameter $z$, average the weights of the two commuting flows:

\[
\overline p^{H}_{\ell}(I;\delta,z)
=z\int_0^\infty e^{-zT}
p_\ell(I;\alpha^H_{T\delta^{-3}})\,dT,
\]

and define $\overline p^{K_a}$ in the same way. Both are probability laws. The Laplace-averaged difference of normalized anchored variances is exactly

\[
\boxed{
\frac4{3L}\sum_\ell c_\ell
\left[\overline p^{H}_{\ell}(I;\delta,z)
-\overline p^{K_a}_{\ell}(I;\delta,z)\right],
\qquad L=\delta^{-2}.
}
\tag{13}
\]

The [anchored source equivalence](anchored-current-profile.md), applied after Laplace averaging, identifies vanishing of (13), locally uniformly for interval lengths $|I|/L$ in bounded sets, with the averaged scalar spin-resolvent comparison. The proof uses the same uniformly integrable interval Fourier kernels and bounded multipliers as that note. It imposes no equality of the full counting laws and no freezing of the difference flow.

Thus the weaker scalar target can be phrased as equality of one positive Casimir mean, with the two dynamics entering only through their character weights. Equations (12b)–(12c) remove its small-label and far-tail parts uniformly, so only the displayed intermediate band needs a further signed comparison. The signed difference inside that band has not been bounded. Positivity of each weight law alone cannot force their means to agree.

## Consequence for fusion

An axial twist commutes with every total-spin projector in a tensor product, so it can be passed through an exact fusion decomposition before taking the source curvature. Equation (4) shows how to retain that source with positive weights at the level of the complete echo. It does not say that an individual dynamical vertex preserves a chosen fusion sector.

The [two-fundamental seam calculation](fusion-seam-contact.md) gives an explicit positive curvature contribution from inter-sector transitions at a real-rapidity giant vertex. These contributions must remain in any proposed source fusion recurrence. Dropping them is not licensed by centrality, positive character weights, or the scalar character fusion rule.

The same note diagonalizes the complete one-carrier row in auxiliary operator rank. That rank, bounded by $2a-1$, is different from the source representation label $\ell\leq n$ in (4). Its coefficients are squared projections of an auxiliary twist, rather than the probabilities $p_\ell$ above. Both expansions retain a complete source, but their indices and weights must not be interchanged.

The remaining task is dynamical control of the Casimir mean in (13), or a source-preserving recursion that evaluates it on the mixed fundamental/giant network. The character expansion and inequalities above constrain such a recursion but do not close it and do not establish the stationary KPZ profile.
