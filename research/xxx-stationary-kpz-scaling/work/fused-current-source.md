# Fused current source at separated auxiliary sizes

Date: 2026-10-29. Status: finite-spin source expansion and operator estimate, not independently reviewed. No numerical computation was performed.

At fixed target size $a$, the dressed normalization cancels the complete leading source produced by two large bath probes, not only its signed one-carrier pairing. More generally the normalized fused source and the fundamental source obey

\[
\|Q_n^{[a]}-Q_n^{[1]}\|_{\rm op}
\leq C_a\frac{n^3}{b^3}e^{C_an/b},\qquad n\geq2,
\tag{1}
\]

for sufficiently large $b$ compared with the fixed $a$. The one-probe sources vanish exactly. The estimate concerns the fused-target conditional source defined below. Converting it and its complementary target sector into a small Dirichlet lift for the physical-qubit propagation channel is a separate step; (1) does not assert that conversion.

## Exact fused source

Let the target spin be $s=a-1/2$, with generators $\boldsymbol A$, and let each of the $n$ bath probes have spin $t=b-1/2$, with independent generators $\boldsymbol B_i$. Put

\[
c_a=a^2-\frac14,\qquad
q_a=\frac{4c_a}{3}=a^2\gamma_a,
\qquad \boldsymbol C=\sum_{i=1}^n\boldsymbol B_i.
\]

Use the unitary rational intertwiner

\[
R_{ab}(\lambda)
=\sum_{J=|s-t|}^{s+t}
\left[\prod_{u=J+1}^{s+t}
\frac{\lambda+iu}{\lambda-iu}\right]P_J,
\]

\[
W_{a,n}(\lambda)
=R_{ab_n}(\lambda)\cdots R_{ab_1}(\lambda),
\qquad
\mathcal E_n^{[a]}(\lambda)(X)
=\operatorname{tr}_a[W_{a,n}^\dagger(I\otimes X)W_{a,n}].
\tag{2}
\]

All traces are normalized. Define the bath source

\[
\boxed{
Q_n^{[a],\alpha}
=\frac1{2q_a}
\left.\partial_\lambda
\mathcal E_n^{[a]}(\lambda)(C^\alpha)
\right|_{\lambda=0}.
}
\tag{3}
\]

For $a=1$, the intertwiner differs from the fundamental physical–probe gate only by a scalar phase. Hence $Q_n^{[1]}$ is the physical source, up to the common train-orientation convention. Reversing the probe order reverses the two-probe cross-product sign below and changes both sources in the same way.

Total-spin conservation gives a convenient equivalent form. If

\[
r_{a,n}^\alpha(\lambda)
=\operatorname{tr}_a[W_{a,n}^\dagger A^\alpha W_{a,n}],
\]

then

\[
\mathcal E_n^{[a]}(\lambda)(C^\alpha)
=C^\alpha-r_{a,n}^\alpha(\lambda),
\qquad Q_n^{[a],\alpha}=-\frac{r_{a,n}^{\alpha\prime}(0)}{2q_a}.
\tag{4}
\]

The differentiated RLL construction identifies this bath matrix with the conditional projection of a stationary two-target rapidity-tangent insertion. That projection does not by itself remove the complementary target operators from propagation by the physical-qubit channel.

## One-probe transfer is even in rapidity

Define the target-to-bath map

\[
\mathcal T_{b,\lambda}^{[a]}(T)
=\operatorname{tr}_a[R_{ab}(\lambda)^\dagger T R_{ab}(\lambda)].
\tag{5}
\]

SU(2) covariance maps each target irreducible tensor rank $\ell$ to the same bath rank, with one scalar coefficient. That coefficient is real and even in $\lambda$. To see this, choose Hermitian rank-$\ell$ tensors in target and bath and express the coefficient through their normalized trace pairing. Spin time reversal changes each tensor by $(-1)^\ell$ and maps $R_{ab}(\lambda)$ to $R_{ab}(-\lambda)=R_{ab}(\lambda)^\dagger$. The two tensor signs cancel, and the trace pairing is real. Therefore

\[
\boxed{\left.\partial_\lambda\mathcal T_{b,\lambda}^{[a]}\right|_0=0.}
\tag{6}
\]

In particular,

\[
\boxed{Q_1^{[a]}=0\quad\text{for every }a,b.}
\tag{7}
\]

This also follows directly from the source's total-spin-one and time-reversal-even character: a single irreducible bath spin has only the time-reversal-odd rank-one operator $\boldsymbol B$.

The vector transfer itself is exact:

\[
\mathcal T_{b,0}^{[a]}(A^\alpha)
=\frac{\kappa_{ab}(0)}{c_b}B^\alpha.
\tag{8}
\]

Total-spin conservation proves the coefficient by pairing with $\boldsymbol B$. The positive Racah representation and moment estimate in [the mixed current cancellation](mixed-current-cancellation.md) imply, for fixed $a$,

\[
\boxed{
\mathcal T_{b,0}^{[a]}(A^\alpha)
=\frac{q_a}{b}\,n^\alpha+O_a(b^{-3}),
\qquad \boldsymbol n=\boldsymbol B/b,
}
\tag{9}
\]

in operator norm. This is the precise Casimir factor canceled by $q_a$ in (3).

## Fixed-target expansion

The following estimates use only fixed finite target dimension. Let $\mathcal P_\ell$ project the target operator algebra onto irreducible tensor rank $\ell$, and let

\[
\mathcal C_b(\lambda)(T)=R_{ab}(\lambda)^\dagger T R_{ab}(\lambda).
\]

At zero rapidity its rank-off-diagonal part is $O_a(b^{-1})$. The rank-off-diagonal part of its derivative is $O_a(b^{-2})$. On target vectors,

\[
\boxed{
\left.\partial_\lambda\mathcal C_b(\lambda)(A^\alpha)\right|_0
=\frac2b(\boldsymbol n\times\boldsymbol A)^\alpha
\mathcal R_b^\alpha,
\quad
\operatorname{tr}_a\mathcal R_b^\alpha=0,
\quad
\|\mathcal R_b^\alpha\|_{\rm op}\leq C_ab^{-2}.
}
\tag{10}
\]

Also, for every target-traceless $T$,

\[
\boxed{
\|\mathcal T_{b,0}^{[a]}(T)\|_{\rm op}
\leq C_ab^{-1}\|T\|_{\rm op}.
}
\tag{11}
\]

For completeness, these bounds have a finite-polynomial proof. Set $X=\boldsymbol A\cdot\boldsymbol B/b$. For $b\geq a$, its coupled-spin eigenvalues are

\[
x_m=m+\frac{m^2-c_a}{2b},\qquad m=-s,-s+1,\ldots,s.
\]

The spectral values of $R_{ab}(0)$ are $(-1)^{s-m}$. Lagrange interpolation on these finitely many separated eigenvalues gives an operator-norm expansion in $b^{-1}$. Its leading symbol is the target rotation $e^{-i\pi\boldsymbol A\cdot\boldsymbol n}$, up to a scalar phase. The logarithmic derivative has expansion

\[
-iR_{ab}'(0)R_{ab}(0)^\dagger
=\frac2b\boldsymbol A\cdot\boldsymbol n
-\frac{2s}{b}I+O_a(b^{-2}).
\tag{12}
\]

The bath relations $[n^\alpha,n^\beta]=i\epsilon_{\alpha\beta\gamma}n^\gamma/b$ and $\boldsymbol n^2=1-1/(4b^2)$ bound the error of reordering every fixed-degree polynomial by $O_a(b^{-1})$. Classical target rotation preserves every tensor rank and normalized target trace. It follows that the conjugation's off-diagonal rank blocks are $O_a(b^{-1})$. Its differentiated leading rotation preserves ranks as well, giving the extra factor $b^{-1}$ for the derivative's off-diagonal blocks. Equation (12) then yields the vector coefficient in (10). Its remainder is target-traceless exactly by (6). Taking target trace in the undifferentiated expansion gives (11).

The same bounds hold when the target maps are tensored with an arbitrary spectator algebra. The target dimension is fixed, so passing from the finitely many matrix coefficients to these amplified operator-norm bounds costs only a constant depending on $a$.

## Two-probe cancellation

In the convention (2), write $\mathcal C_i$ for conjugation by $R_{ab_i}$. Then $r_{a,2}=\operatorname{tr}_a\mathcal C_1\mathcal C_2(\boldsymbol A)$. The derivative acting on the outer gate disappears by (6), even when its target input has coefficients on probe 2. Thus

\[
r_{a,2}^{\alpha\prime}(0)
=\mathcal T_{b,0;1}^{[a]}
\left(\left.\partial_\lambda\mathcal C_2(\lambda)(A^\alpha)\right|_0\right).
\]

Use (10), then (9), for the target-vector term. Use target tracelessness and (11) for its remainder. This gives

\[
r_{a,2}^{\alpha\prime}(0)
=\frac{2q_a}{b^2}(\boldsymbol n_2\times\boldsymbol n_1)^\alpha
+O_a(b^{-3}).
\]

Consequently,

\[
\boxed{
Q_2^{[a],\alpha}
=\frac{(\boldsymbol B_1\times\boldsymbol B_2)^\alpha}{b^4}
+O_a(b^{-3})
=Q_2^{[1],\alpha}+O_a(b^{-3}).
}
\tag{13}
\]

The fundamental equality for the cross product is exact in this train convention. In particular,

\[
\|Q_2^{[a]}-Q_2^{[1]}\|_2^2
\leq C_ab^{-6},
\qquad
\|Q_2^{[1],\alpha}\|_2^2
=\frac{2c_b^2}{9b^8}\asymp b^{-4}.
\tag{14}
\]

Higher equal-rank probe multipoles are allowed by symmetry, but (13) bounds their aggregate residual as well. No projection onto only the cross-product sector was made.

## Several probes

The same rank decomposition gives (1) with an explicit polynomial in the probe count. At zero rapidity put

\[
\mathcal C_i=\mathcal D_i+\mathcal N_i,
\qquad
\mathcal D_i=\sum_\ell\mathcal P_\ell\mathcal C_i\mathcal P_\ell.
\]

Then

\[
\|\mathcal N_i\|\leq C_a/b,\quad
\|\mathcal N_i'\|\leq C_a/b^2,\quad
\|\mathcal D_i\|\leq1+C_a/b,\quad
\|\mathcal D_i'\|\leq C_a/b.
\tag{15}
\]

The scalar target sector is fixed by each $\mathcal D_i$ and annihilated by each derivative. Moreover $\mathcal P_0\mathcal C_i'=0$ exactly by (6).

Starting from target rank one, a differentiated product with only rank-diagonal factors has zero target trace. The leading nonzero term contains one rank-preserving derivative, of size $b^{-1}$, followed in the conjugation order by one rank-one-to-zero leakage, of size $b^{-1}$. Its leakage coefficient is (9), its differentiated vector rotation is (10), and the intervening vector rotations have the common classical matrix $M(\boldsymbol n)=2\boldsymbol n\boldsymbol n^{\mathsf T}-I$. After division by $2q_a$, this entire leading sum over ordered pairs is identical to the fundamental one.

Every term with two rank changes and one derivative costs at least $b^{-3}$. A differentiated off-diagonal block also needs a subsequent leakage, because its target trace is zero, and therefore costs at least $b^{-3}$. Replacing an intervening vector rotation by its $O_a(b^{-1})$ correction or a differentiated vector rotation by its $O_a(b^{-2})$ correction has the same cost. There are at most $O(n^3)$ choices at this order. The remaining products are bounded by $e^{C_an/b}$ using (15). Summing the higher-order remainder by the same product expansion proves (1).

In particular (1) is polynomial for $n\leq b$ at fixed $a$. Its constants are not uniform as $a$ grows. It is a source estimate, not a resolvent or tail estimate for the physical channel.

## Why the natural lift cost does not settle the problem

The fused source has a natural target-dilation lift. Define

\[
L_{a,n}=-iW_{a,n}'W_{a,n}^\dagger,
\qquad
F_{a,n}^\alpha=-\frac{i}{2q_a}[A^\alpha,L_{a,n}].
\tag{16}
\]

Then $\operatorname{tr}_aF_{a,n}=0$ and

\[
Q_n^{[a],\alpha}
=\operatorname{tr}_a[W_{a,n}^\dagger F_{a,n}^\alpha W_{a,n}].
\tag{17}
\]

For fixed $a,n$ and $b\to\infty$, (12) gives

\[
L_{a,n}=\frac2b\boldsymbol A\cdot\boldsymbol k_n
+\text{scalar}+O_{a,n}(b^{-2}),
\]

where independent uniform bath directions have the recursion

\[
\boldsymbol k_n=\boldsymbol n_n+M(\boldsymbol n_n)\boldsymbol k_{n-1},
\qquad\boldsymbol k_0=0.
\]

The normalized bath trace converges to these spherical polynomial moments; this follows from SU(2) invariance, the bath Casimir, and the vanishing normalized commutators. Since $M$ is an orthogonal $\pi$ rotation and $\boldsymbol n\cdot M(\boldsymbol n)\boldsymbol k=\boldsymbol n\cdot\boldsymbol k$, independence gives $\mathbb E|\boldsymbol k_n|^2=n$. Therefore

\[
\boxed{
\lim_{b\to\infty}b^2\|F_{a,n}^\alpha\|_2^2
=\frac{n}{8c_a}.
}
\tag{18}
\]

For $a=1$, this is $n/6$, agreeing with the leading physical lift cost in [the source Dirichlet bound](current-source-dirichlet.md). The leading fused lift has target rank one; a target quadrupole is not present at this order.

These natural lift norms do not measure the minimal cost of representing the source. Already $n=1$ has the exactly zero source (7) but a nonzero leading lift norm (18). Thus unequal natural lift costs cannot establish a residual-source obstruction, and their leading terms need not cancel directly in an arbitrary common embedding. A target-sector Poisson correction or a different dilation representative could remove unnecessary lift components.

The remaining task is to transport the operator cancellation (1) into the physical-qubit channel's Dirichlet form, retaining any target sector generated by the RLL conversion. A small fused source alone does not justify replacing that channel by $\mathcal E_n^{[a]}$, nor does it prove freezing of the microscopic difference-charge flow.
