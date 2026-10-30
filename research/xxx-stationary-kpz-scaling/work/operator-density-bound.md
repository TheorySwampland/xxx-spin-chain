# A uniform operator bound for transfer densities

Date: 2026-10-29. Status: analytic finite-interval operator identity and bound, not independently reviewed. No numerical computation was performed.

The canonical anchored partial density of $Q_a=aX_{a-1/2}(a)$ obeys an operator-norm bound independent of both the truncation range and the auxiliary spin:

\[
\boxed{
\left\|\sum_{r=2}^Rq_{a,r}\right\|_{\rm op}
\leq\frac12+\frac1{4a}\leq\frac34,
\qquad
\|q_{a,r}\|_{\rm op}\leq1+\frac1{2a}\leq\frac32.
}
\tag{1}
\]

Reflection-odd projection, with reanchoring of each exact span, preserves these bounds. They complement the exponential Hilbert–Schmidt tail in [the locality-rate calculation](charge-locality-rate.md). In the tracial representation the full anchored density is therefore a bounded operator, obtained as a strong-operator limit. An operator-norm-summable tail is not asserted.

## Unitary local Lax matrix

Let $s=a-1/2$, $a\geq1$, and use the rational Lax matrix

\[
L_x(z)=zI+\boldsymbol\sigma_x\cdot\boldsymbol s,
\qquad
z_\pm=\pm\frac12+i\lambda,
\qquad d=a^2+\lambda^2.
\]

The operator $\boldsymbol\sigma\cdot\boldsymbol s$ has eigenvalues $s$ and $-s-1$ on total spin $s+1/2$ and $s-1/2$, respectively. Hence $L(z_+)$ has eigenvalues $a+i\lambda$ and $-a+i\lambda$, both of modulus $\sqrt d$. Therefore

\[
\boxed{U_x=d^{-1/2}L_x(z_+)\ \text{is unitary}.}
\tag{2}
\]

The monodromy $U_I=\prod_{x\in I}^{\longrightarrow}U_x$ is unitary on the physical interval and one auxiliary spin, for every finite interval $I$. Its factors share an auxiliary space, but a product of unitaries remains unitary without commutativity.

## Singlet crossing of the doubled tensor

Let $|0\rangle\in V_s\otimes V_s$ be the normalized auxiliary singlet, and let $\vartheta$ denote auxiliary transpose followed by spin time reversal. Thus $\vartheta(s^\alpha)=-s^\alpha$. For a single local Lax matrix,

\[
\vartheta(L_x(z_-))=-L_x(z_+)^\dagger.
\tag{3}
\]

The singlet is maximally entangled, so contracting an operator on its two auxiliary factors is a normalized auxiliary trace with $\vartheta$ applied to the first factor. When those first-factor matrices belong to distinct physical sites, their physical coefficients commute; auxiliary transpose then reverses their order. Consequently, with $|I|=R$ and the lower row fixed,

\[
\boxed{
\begin{aligned}
Z_I(w)
&:=(-d)^{-R}\langle0|
\prod_{x\in I}^{\longrightarrow}
L_{1,x}(z_-)L_{2,x}(w)|0\rangle\\
&=\frac1{2s+1}\operatorname{Tr}_{\rm aux}
\left[U_I^\dagger d^{-R/2}
\prod_{x\in I}^{\longrightarrow}L_x(w)\right].
\end{aligned}}
\tag{4}
\]

Moving first-row and second-row factors past one another at distinct physical sites is legitimate because they act on different auxiliary factors as well. At $w=z_+$, equation (4) gives $Z_I(z_+)=I$ exactly.

This is a finite-interval identity. It does not use a thermodynamic inversion approximation, a full four-auxiliary spectral gap, or a long-time limit.

## Bounded interval charge

Differentiate only the upper spectral row and hold the normalization $d$ fixed. Define

\[
K_I=\left.\partial_w Z_I(w)\right|_{w=z_+}
=\frac1{2s+1}\operatorname{Tr}_{\rm aux}
\left[U_I^\dagger d^{-R/2}
\left.\partial_w\prod_{x\in I}L_x(w)\right|_{z_+}\right].
\tag{5}
\]

The derivative is a sum of $R$ terms. Since $\partial_wL_x=I$, each term after normalization is a product of unitaries with one factor $I/\sqrt d$. Its operator norm is $1/\sqrt d$. Normalized auxiliary partial trace is a unital completely positive map and is contractive in operator norm. Thus

\[
\boxed{\|K_I\|_{\rm op}\leq\frac R{\sqrt d}.}
\tag{6}
\]

The physical trace of $K_I$ is $Rz_-/(-d)$. The centered interval charge is therefore

\[
F_I=K_I-R\frac{z_-}{-d}I.
\tag{7}
\]

It is precisely the restriction of the infinite-volume transfer charge to Pauli words whose support is contained in $I$:

\[
\boxed{
F_I=\sum_{r=2}^{R}\sum_{x:[x,x+r-1]\subseteq I}\tau_x(q_{X,r}).
}
\tag{8}
\]

Here $q_{X,r}$ is the canonical density of $X_s(\lambda)$ before multiplication by $a$.

To verify (8), expand the paired tensor in physical Pauli matrices. Its identity component preserves the auxiliary singlet, and its nonidentity components obey the one-sided singlet annihilation identity. Depending on the paired-row ordering, this selects the corresponding occupied endpoint for the transverse derivative. The remaining coefficient is the spin-one endpoint matrix-product formula in [Ilievski–Medenjak–Prosen, equations (15) and (19)](https://arxiv.org/html/1506.05049v2), with the row order and spectral sign chosen consistently with (4). All identity sites outside the word contribute the singlet eigenvalue one. The identity Pauli coefficient is removed by (7). In the present convention the three-site chirality coefficient has the positive spectral sign fixed by $X'_{1/2}(0)=4Q_3$.

For example, at $s=1/2$ and $\lambda=0$, $U_x$ is the physical–auxiliary swap. Directly, $K_{[1,2]}=P_{12}+I/2$, so $F_{[1,2]}=P_{12}-I/2=\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2/2$, consistent with the normalization used in the charge construction.

## Telescoping the anchored partial density

The unitary derivative in (5) has a particularly simple centered form. Since

\[
\frac{U_x^\dagger}{\sqrt d}
=\frac{(1/2-i\lambda)I+\boldsymbol\sigma_x\cdot\boldsymbol s}{d},
\]

the scalar term cancels (7), leaving

\[
\boxed{
F_{[1,R]}=\frac1{2s+1}\operatorname{Tr}_{\rm aux}
\sum_{x=1}^{R}
U_{x+1:R}^\dagger
\frac{\boldsymbol\sigma_x\cdot\boldsymbol s}{d}
U_{x+1:R}.
}
\tag{9}
\]

Here $U_{x+1:R}=U_{x+1}\cdots U_R$ and an empty product is the identity. Subtracting $F_{[2,R]}$ cancels every term with $x\geq2$ exactly. By (8), the same subtraction retains exactly the Pauli words with left endpoint at site one. Therefore

\[
\boxed{
q_{X,\leq R}:=\sum_{r=2}^{R}q_{X,r}
=\frac1{2s+1}\operatorname{Tr}_{\rm aux}
\left[U_{2:R}^\dagger
\frac{\boldsymbol\sigma_1\cdot\boldsymbol s}{d}
U_{2:R}\right].
}
\tag{10}
\]

The initial $R=1$ expression has zero normalized auxiliary trace. Since $\|\boldsymbol\sigma\cdot\boldsymbol s\|_{\rm op}=s+1$, unitary conjugation and contractivity of normalized partial trace give

\[
\boxed{\|q_{X,\leq R}\|_{\rm op}\leq\frac{s+1}{a^2+\lambda^2}.}
\tag{11}
\]

Multiplying by $a$ and choosing $\lambda=a$ gives the first bound in (1). Taking the difference of two successive anchored partial densities gives its exact-span bound. Thus neither estimate grows with the support size.

For comparison, direct inclusion–exclusion also gives

For $r\geq2$, inclusion–exclusion on the two endpoints of $I=[1,r]$ gives

\[
q_{X,r}
=F_{[1,r]}-F_{[1,r-1]}-F_{[2,r]}+F_{[2,r-1]},
\tag{12}
\]

where each shorter-interval operator is embedded into $I$ with identities outside its interval and the empty-interval term is zero. All words missing either endpoint cancel. The scalar subtraction in (7) cancels too, because $r-2(r-1)+(r-2)=0$. Thus (9) holds with every $F$ replaced by $K$.

Equation (6) alone would give the weaker preliminary estimate, for arbitrary real $\lambda$,

\[
\boxed{
\|q_{X,r}\|_{\rm op}
\leq\frac{r+2(r-1)+(r-2)}{\sqrt{a^2+\lambda^2}}
=\frac{4(r-1)}{\sqrt{a^2+\lambda^2}}.
}
\tag{13}
\]

The suffix cancellation in (9)–(11) removes this unnecessary range factor.

For the partial-density bound, use the exact reflection identity on each canonical span, $\mathcal Rq_{a,r}(\lambda)=q_{a,r}(-\lambda)$, with reflection followed by reanchoring. Hence the reflection-even and reflection-odd anchored sums are the half-sum and half-difference of the two partial densities at $\lambda$ and $-\lambda$. Equation (11) bounds both equally and proves (1) for these sectors too. This argument avoids applying a common interval reflection to words of different spans.

For fixed $a$, the HS locality estimate makes $q_{a,\leq R}$ Cauchy in the tracial $L^2$ norm. The uniform operator bound in (1) then gives a bounded limit $q_a$ in the finite tracial von Neumann algebra, with the same operator bound, and strong-operator convergence in its tracial representation. Indeed $L^2$ convergence implies convergence on bounded-operator vectors, a dense subset of the tracial Hilbert space; uniform boundedness extends it to every vector. This does not upgrade the tail to convergence in operator norm.

## Contact estimate and scope

For any physical operator $A$ and every finite-range truncation $q_{a,\leq R}$, the normalized tracial Hilbert–Schmidt norm obeys

\[
\left\|\frac12\{A,q_{a,\leq R}\}\right\|_2
\leq\|q_{a,\leq R}\|_{\rm op}\|A\|_2
\leq\frac34\|A\|_2.
\tag{14}
\]

Thus physical $L^2$ contact multiplication incurs no range penalty for this explicit family. This is stronger than the generic conversion $\|q\|_{\rm op}\leq2^{R/2}\|q\|_2$. A sum of $n$ selected charges has the same bound multiplied by $n$, or by the $\ell^1$ norm of its coefficients. The bounded tracial limit obeys (14) as well.

Equation (14) is a bound in the physical tracial $L^2$ space. Passing to the zero-momentum susceptibility quotient requires additional care. If an overlapping scalar cluster is annihilated by multiplication, distinct original separation labels can become translates of the same surviving spin word; they then add coherently in the quotient. A bounded scalar operator norm alone does not control that multiplicity for an unrestricted spin-cluster span. The bound directly helps finite-span contact truncations; it does not by itself extend the separated-cluster isometry across arbitrary contact.

The exponential HS tail remains necessary when $R\to\infty$: the uniform span bound is not summable by itself and does not prove operator-norm quasilocality of the entire density series. Nor does it reduce the full continuity-current norm. It supplies a concrete contact bound that can be combined with the independent HS locality estimate and exact continuity equations.
