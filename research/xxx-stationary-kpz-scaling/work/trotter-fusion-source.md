# Fundamental-carrier fusion at the critical time scale

Date: 2026-10-29. Status: exact local recoupling and trace estimate, not independently reviewed. No numerical computation was performed.

The controlled product in [the critical transform note](critical-transform-product.md) uses $m\asymp\delta^{-4}$ fundamental transformations with rapidities of order $\delta$. Collecting these auxiliary factors does not turn them into one irreducible large-spin carrier. There are two distinct obstructions: local collisions mix auxiliary total-spin sectors by an order-one amount, and the full tracial spin distribution has a different scale from the fixed-positive-label Brownian limit.

These statements concern a direct fusion replacement. They do not exclude a coherent resummation retaining the whole auxiliary tensor product, nor do they decide the KPZ conjecture.

## Local mixing between auxiliary spin sectors

Use the repository's fundamental gate

\[
U_{0a}(\lambda)=\frac{P_{0a}+i\lambda I}{\sqrt{1+\lambda^2}},
\qquad \lambda\in\mathbb R,
\tag{1}
\]

where $0$ is a physical spin and $a$ an auxiliary spin, both spin $1/2$. This follows from $\frac12+\boldsymbol\sigma_0\cdot\boldsymbol S_a=P_{0a}$. For two auxiliary factors define

\[
W(\lambda,\mu)=U_{0b}(\mu)U_{0a}(\lambda).
\tag{2}
\]

Let $P_s,P_t$ project the auxiliary pair $ab$ onto spin zero and spin one. The full three-spin total spin $J=3/2$ occurs only in the pair-triplet sector. In each of the two magnetic components of total spin $J=1/2$, choose the pair-singlet/pair-triplet basis, with the triplet basis phase fixed so that

\[
P_{0a}=
\begin{pmatrix}
\frac12&\frac{\sqrt3}{2}\\
\frac{\sqrt3}{2}&-\frac12
\end{pmatrix},
\qquad
P_{0b}=
\begin{pmatrix}
\frac12&-\frac{\sqrt3}{2}\\
-\frac{\sqrt3}{2}&-\frac12
\end{pmatrix}.
\tag{3}
\]

These matrices follow by exchanging the physical spin with either member of the singlet, or directly from the three-spin Clebsch–Gordan coefficients. Multiplication gives

\[
\boxed{
W\big|_{J=1/2}
=\frac1{\sqrt{(1+\lambda^2)(1+\mu^2)}}
\begin{pmatrix}
-\frac12-\lambda\mu+\frac i2(\lambda+\mu)
&\frac{\sqrt3}{2}[1+i(\mu-\lambda)]\\
\frac{\sqrt3}{2}[-1+i(\mu-\lambda)]
&-\frac12-\lambda\mu-\frac i2(\lambda+\mu)
\end{pmatrix}.
}
\tag{4}
\]

In particular,

\[
\boxed{
\|P_tWP_s\|_{\rm op}^2
=\|P_sWP_t\|_{\rm op}^2
=\frac{3[1+(\mu-\lambda)^2]}
{4(1+\lambda^2)(1+\mu^2)}.
}
\tag{5}
\]

For equal rapidities tending to zero, (5) tends to $3/4$. The auxiliary Casimir $(\boldsymbol S_a+\boldsymbol S_b)^2=2P_t$ is therefore not conserved by a local collision, even for identical real rapidities. Decomposing the auxiliary tensor product under SU(2) is a valid change of basis, but it does not block-diagonalize the local monodromy into independently propagated irreducible-spin carriers.

At the polynomial level, either off-diagonal entry in (4) can vanish only when $\mu-\lambda=+i$ or $-i$. These are complex fusion separations, where a triangular invariant-subspace or quotient construction becomes possible after appropriate scalar normalization. Neither occurs for the repeated real rapidities in the critical product. This calculation only diagnoses the proposed real-parameter fusion; it does not make a general assertion about all complex fusion limits.

An exact scalar-population consequence makes the size of this mixing transparent. Trace out an initially maximally mixed physical spin after applying $W$. On auxiliary SU(2)-invariant density matrices, the singlet and triplet populations form a closed two-state channel. If $p$ denotes the right side of (5), its transition probabilities are

\[
p_{s\to t}=p,
\qquad p_{t\to s}=\frac p3.
\tag{6}
\]

The factor $1/3$ follows from the dimensions of the auxiliary sectors; equivalently only the two-dimensional $J=1/2$ part of the six-dimensional physical-times-triplet space can enter the singlet. At $\lambda=\mu=0$, the channel sends every invariant auxiliary state to singlet/triplet weights $1/4,3/4$ in one collision. Equation (6) is a finite auxiliary-channel statement, not a stochastic representation of the quantum spin correlation.

## Tracial scale of a collected carrier block

For $M$ fundamental auxiliary factors in their product trace, let $j$ denote their total spin. Its exact probability is

\[
p_M(j)=\frac{2j+1}{2^M}
\left[
\binom M{M/2-j}-\binom M{M/2-j-1}
\right],
\tag{7}
\]

with allowed integer or half-integer $j$ according to the parity of $M$. The two binomial coefficients count highest-weight multiplicity by subtracting neighboring magnetic-weight multiplicities. Equivalently,

\[
p_M(j)=\frac{(2j+1)^2}{M/2+j+1}
\frac1{2^M}\binom M{M/2-j}.
\tag{8}
\]

The central-binomial bound gives, for every $J\geq0$,

\[
\boxed{
\sum_{j\leq J}p_M(j)
\leq C\frac{(J+1)^3}{M^{3/2}}.
}
\tag{9}
\]

The estimate is useful when $J\ll\sqrt M$; a bound larger than one is simply vacuous. The usual central-binomial asymptotic also identifies $j\asymp\sqrt M$ as the typical scale. The maximal-spin sector has the much smaller exact trace weight $(M+1)/2^M$.

Take one same-orientation block of $M\asymp\delta^{-4}$ fundamental transformations in $T_\delta^{m_\delta}$. Its typical total spin is of order $\delta^{-2}$. If it were replaced by a single spin-$j$ carrier, its scaled label would be $\xi=\delta(j+1/2)\asymp\delta^{-1}$, outside every fixed compact positive-label set. Equation (9) gives the quantitative statement

\[
\boxed{
\mathbb P\{\delta(j+\tfrac12)\leq R\}
\leq C_R\delta^3,
\qquad M\asymp\delta^{-4}.
}
\tag{10}
\]

This is a statement about the auxiliary product trace. A network source can have a different weighting after nonunitary reshuffling, so (10) alone does not discard its contribution to a correlation. For a bounded operator $O$ in the original tracial tensor product, however, the elementary estimate $\|P_{j\leq J}O\|_2^2\leq\|O\|_{\rm op}^2\tau(P_{j\leq J})$ is available.

Grouping instead into blocks of $M\asymp\delta^{-2}$ would produce the desired typical spin $j\asymp\delta^{-1}$. It leaves order $\delta^{-2}$ such blocks and still requires their internal coherent dynamics, because (4) shows that auxiliary total spin is not locally preserved. Fixed-label, fixed-family Brownian convergence covers neither of these growing compositions automatically.

## What the temporal-transfer literature supplies

[Claeys, Herzog-Arbeitman and Lamacraft, arXiv:2106.00640v3, Sections 2.4–2.5 and Appendix A.2](https://arxiv.org/html/2106.00640v3) give an exact infinite-temperature correlation transfer representation for rational brick-wall circuits. Its Bethe construction retains a combinatorial family of contracted vacua; coincident inhomogeneities generate Jordan chains. The spin insertion selects total adjoint spin one, which still has exponential multiplicity. This provides a coherent alternative to maximal-spin truncation, but requires source overlaps and generalized eigenvectors. Their gate circuit is not automatically the commuting boundary-transform product used here; identifying the two transfer networks needs a separate derivation. Their Section 4 explicitly leaves KPZ asymptotics unresolved.

[Vilkoviskiy and Matirko, arXiv:2508.13883v3, Sections 2–4](https://arxiv.org/html/2508.13883v3) construct a commuting temporal-transfer family for XXZ Floquet influence matrices, with four inhomogeneities and reducible fusion modules. Their latest revision is dated 7 September 2026. Equations (2.11) and (3.10) identify the physical temporal transfer as $\mathcal T=T(0)T(u)$ with characteristic polynomial $(x-1)x^{2^{4N}-1}$: apart from the stationary vector, its spectral sector is nilpotent. The proposed singular Bethe-vector formula for the influence matrix could avoid a full spectral sum, but its exactness is explicitly conjectural in the abstract and the footnote to equations (4.8)–(4.10). The detailed Jordan classification is at the free-fermion point. This source supplies neither the isotropic critical-time limit nor a uniform estimate for the growing fundamental product. Its simple eigenvalue set does not determine source contractions through the nilpotent sector.

## Remaining source problem

The local calculation (4) and scale estimate (10) explain why a representation-theoretic decomposition alone does not bridge the controlled fundamental product to a fixed positive giant label. The appropriate next object is the full spin-one source contraction in a coherent auxiliary representation, retaining transitions between fusion sectors and any generalized-eigenvector contribution. A successful reduction must provide a bound uniform in the growing number of factors and in the small real rapidity step. The present calculation gives a concrete obstruction to a shortcut, while preserving that transfer-matrix direction.
