# Temporal spin sector and coherent source return

Date: 2026-10-29. Status: exact finite-channel derivation, not independently reviewed. No numerical computation was performed.

A rational sequential-collision channel gives an explicit model of the spin-one source sector in a folded integrable transfer network. Its smallest nontrivial source block already contains a three-step Jordan chain. A one-spin source produces every Pauli weight up to the channel width, and at the swap point a zero spectral radius coexists with memory lasting for the entire width. These facts identify information that an eigenvalue or maximal-spin reduction would discard.

The channel below is the forward-train channel. It is not asserted to be the complete mixed-orientation transfer of the critical product in [the product note](critical-transform-product.md). That identification would require the inverse-train boundary contractions and their source and detector. The present calculation gives an exact local component and a constraint on possible reductions, rather than an evaluation of the critical covariance.

## Channel definition

Let the temporal register contain $M$ spin-$1/2$ factors and introduce one additional spin, labelled $0$. Use normalized traces and define

\[
D=1+\lambda^2,\qquad
U_{0j}=\frac{P_{0j}+i\lambda I}{\sqrt D},\qquad
V_M=U_{0M}\cdots U_{01},
\]

\[
\boxed{
\mathcal E_M(A)
=\operatorname{tr}_0\!\left[V_M(I_0\otimes A)V_M^\dagger\right].
}
\tag{1}
\]

For real $\lambda$, this is a completely positive, unital, trace-preserving map and a contraction for the normalized Hilbert–Schmidt norm. It is SU(2) covariant. Reversing the train changes conventions but not the conclusions about sector dimensions or Jordan blocks.

The rational folded transfer construction of [Claeys–Herzog-Arbeitman–Lamacraft, Section 2 and Appendix A.2](https://arxiv.org/html/2106.00640v3) provides the corresponding integrable context: a commuting temporal transfer family, spin-one selection by the physical spin insertions, and nontrivial homogeneous Jordan blocks. Here the source block and the weight formula are derived directly from (1), without assuming completeness of a Bethe representation.

## Spin-one selection leaves exponentially many multiplicities

Under global conjugation, one register site has operator representation $V_0\oplus V_1$. Thus

\[
\operatorname{End}\!\left((\mathbb C^2)^{\otimes M}\right)
\cong(V_0\oplus V_1)^{\otimes M}
\cong V_{1/2}^{\otimes 2M}.
\]

A single Pauli source has total adjoint spin one, which covariance preserves. For one fixed magnetic component, the multiplicity space has dimension

\[
\boxed{
d_1(M)
=\binom{2M}{M-1}-\binom{2M}{M-2}
=\frac{3M}{(M+1)(M+2)}\binom{2M}{M}.
}
\tag{2}
\]

Indeed, the number of irreducible spin-$J$ copies is the difference between the dimensions of the magnetic-weight-$J$ and magnetic-weight-$(J+1)$ subspaces. Stirling's formula gives

\[
d_1(M)\sim\frac{3\,4^M}{\sqrt\pi\,M^{3/2}}.
\tag{3}
\]

The full spin-one isotypic space is three times larger. This count is not a claim that one specific source is cyclic on the whole multiplicity space. It shows that SU(2) selection alone supplies only a polynomial factor of reduction. In particular total spin one is different from one occupied triplet rung.

## Exact two-site source block

Fix a Cartesian component $a$ and put

\[
X=\sigma_1^a,\qquad
Y=\sigma_2^a,\qquad
Z=\frac{(\boldsymbol\sigma_1\times\boldsymbol\sigma_2)^a}{\sqrt2}.
\]

These are orthonormal and exhaust the three spin-one multiplicities for $M=2$. The elementary identities needed to compute (1) are

\[
\begin{aligned}
U_{0j}\sigma_j^aU_{0j}^\dagger
&=\frac{\sigma_0^a+\lambda^2\sigma_j^a
-\lambda(\boldsymbol\sigma_0\times\boldsymbol\sigma_j)^a}{D},\\
U_{0j}\sigma_0^aU_{0j}^\dagger
&=\frac{\sigma_j^a+\lambda^2\sigma_0^a
+\lambda(\boldsymbol\sigma_0\times\boldsymbol\sigma_j)^a}{D},\\
\operatorname{tr}_0\!\left[
U_{0j}\sigma_0^b\sigma_j^cU_{0j}^\dagger
\right]
&=\frac{\lambda}{D}\epsilon_{bcd}\sigma_j^d.
\end{aligned}
\tag{4}
\]

They follow by inserting $P_{0j}=(I+\boldsymbol\sigma_0\cdot\boldsymbol\sigma_j)/2$. Applying them successively yields

\[
\boxed{
\begin{aligned}
\mathcal E_2X&=rX+\beta Z+\gamma Y,\\
\mathcal E_2Z&=rZ+\beta Y,\\
\mathcal E_2Y&=rY,
\end{aligned}
\qquad
r=\frac{\lambda^2}{D},\quad
\beta=\frac{\sqrt2\lambda}{D^2},\quad
\gamma=\frac1{D^2}.
}
\tag{5}
\]

Writing $\mathcal E_2=rI+N$ on this sector gives

\[
N^3=0,\qquad N^2X=\beta^2Y.
\]

For $\lambda\ne0$, the sector is a single Jordan block of size three. The middle vector is a two-triplet operator. Projecting onto $\operatorname{span}\{X,Y\}$ removes a coherent birth-and-return contribution, even though every retained and discarded vector has the same total adjoint spin.

For every integer $n\geq0$, with terms of degree larger than $n$ omitted,

\[
\boxed{
(Y,\mathcal E_2^nX)
=n\gamma r^{n-1}
+\binom n2\beta^2r^{n-2}.
}
\tag{6}
\]

The two terms respectively contain the direct source transfer and the return through $Z$. The corresponding generating function is

\[
\boxed{
(Y,(I-s\mathcal E_2)^{-1}X)
=\frac{\gamma s}{(1-rs)^2}
+\frac{\beta^2s^2}{(1-rs)^3}.
}
\tag{7}
\]

It is enough initially to take $|s|<1$; the formula then gives the rational continuation. The eigenvalue $r$ does not determine (6) or (7). If a diagonalizable regularization splits this block into eigenvalues tending to $r$, its source/detector spectral weights cannot have bounded total variation: such a bound would leave only a multiple of $r^n$ in the limit, contrary to the nonzero quadratic prefactor in (6). For a generic linear splitting, the third-order pole is represented by partial-fraction coefficients of order the inverse square of the splitting.

## Exact source-weight generating function

Let $P_w$ project onto Pauli strings with exactly $w$ nonidentity factors, and set

\[
W_M(z)=\sum_{w=1}^Mz^w
\|P_w\mathcal E_M(\sigma_1^a)\|_2^2.
\]

For $M\geq2$, direct propagation of the auxiliary vector in (4) gives

\[
\boxed{
W_M(z)=r^2z+
\frac{z(1+2\lambda^2z)}{D^4}
\sum_{k=0}^{M-2}
\left(\frac{\lambda^4+2\lambda^2z}{D^2}\right)^k.
}
\tag{8}
\]

Here is a norm-level derivation. After the first collision, the absorbed term is $r\sigma_1^a$. The remaining auxiliary-vector sector has weight polynomial $(1+2\lambda^2z)/D^2$. At a subsequent site, absorption into that site's Pauli operator multiplies the squared norm by $z/D^2$. Continued propagation contributes either $\lambda^4/D^2$, with an identity at the new site, or $2\lambda^2z/D^2$, with a Pauli factor. The identity and vector terms are orthogonal. The factor two in the latter case is exactly

\[
\sum_{b,c}\epsilon_{abc}\epsilon_{a'bc}=2\delta_{aa'}.
\]

Different absorption sites have different final nonidentity sites, so their outputs are orthogonal. Summing over the possible absorption time proves (8); the final auxiliary-vector remainder vanishes under $\operatorname{tr}_0$.

In particular,

\[
\boxed{
\|P_M\mathcal E_M(\sigma_1^a)\|_2^2
=\frac{2^{M-1}\lambda^{2M-2}}{D^{2M}},
\qquad M\geq2.
}
\tag{9}
\]

The corresponding tensor is the nested cross product obtained by choosing the cross-product term at sites $1,\ldots,M-1$ and absorption at site $M$. This is the unique route to full Pauli weight. Consequently no cutoff at a fixed number of occupied triplet rungs is exactly invariant, although its one-step leakage can be small when $\lambda$ is small.

Equation (8) also gives the exact norm loss

\[
\boxed{
\|\mathcal E_M(\sigma_1^a)\|_2^2
=1-\frac{1+2\lambda^2}{D^2}
\left(1-\frac1{D^2}\right)^{M-1}.
}
\tag{10}
\]

This formula concerns one collision sweep. It does not bound leakage accumulated under a growing power of $\mathcal E_M$, and it cannot be iterated after discarding the higher-weight components. In particular the forward transformation $\theta_{1/2,\lambda}^M$ carries a deterministic shift by $M$ at $\lambda=0$. A covariance near that moving center uses a transfer power comparable to $M$, rather than simply the centered spatial displacement. An estimate based only on $x\lambda^2$ therefore cannot justify a finite-triplet truncation for the critical mixed product.

## Nilpotent memory at the swap point

At $\lambda=0$, every $U_{0j}$ is a swap. On a tensor-product operator,

\[
\mathcal E_M(A_1\otimes\cdots\otimes A_M)
=\operatorname{tr}(A_M)\,
I\otimes A_1\otimes\cdots\otimes A_{M-1}.
\tag{11}
\]

Thus on the centered operator space,

\[
\boxed{
\mathcal E_M^M=0,\qquad
\mathcal E_M^{M-1}(\sigma_1^a)=\sigma_M^a.
}
\tag{12}
\]

The centered spectral radius is zero, but its operator norm stays equal to one through power $M-1$. Complete positivity and Hilbert–Schmidt contraction do not turn this spectral radius into a uniform mixing estimate.

There is also a quantitative resolvent obstruction. The restriction to the one-spin basis is the nilpotent unilateral shift $S_M$. The least singular value of its bidiagonal difference $I-S_M$ is $2\sin[\pi/(4M+2)]$, as follows by diagonalizing $(I-S_M)^\dagger(I-S_M)$. Therefore, on the centered space,

\[
\boxed{
\|(I-\mathcal E_M)^{-1}\|
\geq\frac1{2\sin[\pi/(4M+2)]}
\sim\frac{2M}{\pi}.
}
\tag{13}
\]

For a proposed transfer reordering with width $M\asymp\delta^{-4}$ and spatial power $x\asymp\delta^{-2}$, (12) would leave the source norm equal to one at the swap point, despite the vanishing centered eigenvalues. This is a warning about that aspect ratio, not an assertion that (1) already represents the mixed product or that the bound is stable at $\lambda=\delta$.

## Scope of the integrable reduction

One must distinguish the forward-train channel (1), the transfer along a diagonal of a brick circuit, and the physical influence-matrix transfer. The latest [Vilkoviskiy–Matirko version, equations (2.11) and (3.10)](https://arxiv.org/html/2508.13883v3) gives the latter a characteristic polynomial $(x-1)x^{2^{4N}-1}$ and embeds it as $\mathcal T=T(0)T(u)$ in a commuting family. Its conjectural Bethe formula is explicitly labelled conjectural. These spectral statements are not formulas for the channel (1) or for the critical mixed rectangle.

The useful target is consequently a source/detector contraction retaining the generalized eigenspace, or a uniform estimate on its powers or resolvent. Neither total-spin selection, complete positivity, a small eigenvalue, nor a one-step source-weight bound provides that estimate. The explicit return term (6), the full-weight source (9), and the memory bound (12) show precisely where those proposed shortcuts lose information. No lower-dimensional critical source evolution or stationary KPZ profile has been obtained here.
