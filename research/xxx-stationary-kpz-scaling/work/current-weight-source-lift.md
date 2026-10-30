# A physical-channel lift with a canceled quadratic source

Date: 2026-10-29. Status: exact Pauli-sector identity and finite-range source estimate, not independently reviewed. No numerical computation was performed.

Fix a finite auxiliary size $a$ and put

\[
K_a=\frac{Q_a(0)}{2a^3\gamma_a},\qquad
\gamma_a=\frac{4a^2-1}{3a^2},\qquad
D_a=H-K_a.
\]

The corrected difference current has an exact cancellation in its Pauli-weight-two source for the physical composite probe channel. Its full source and reversed detector admit physical-trace-zero lifts satisfying

\[
\boxed{
\|F_{a,b,n}\|_2
\leq C_{a,P}\left[
\frac{n^{5/2}}{b^3}
+e^{-c_a(b/n)^{2/3}}\right],
\qquad |k|\leq P/b^2,\quad1\leq n\leq b.
}
\tag{0}
\]

The resulting signed probe-resolvent pairing is bounded by $C_{a,P}[n^5/b^6+e^{-2c_a(b/n)^{2/3}}]$. In particular it is $O_{a,P}(n^5/b^6)$ when $b/n$ is larger than a sufficiently large $a$-dependent multiple of $(\log b)^{3/2}$.

The finite-range estimate underlying this result is useful separately. After retaining higher Pauli weights up to spatial range $R$, the lift obeys

\[
\boxed{
\|F_{a,b,n,R}\|_2
\leq C_{a,P}\frac{n^{5/2}R^4}{b^3}
+C_a e^{-c_aR}\frac{\sqrt n}{b},
\qquad |k|\leq P/b^2,
}
\tag{1}
\]

provided $nR^{3/2}/b$ is sufficiently small. Consequently their signed probe-resolvent pairing is bounded by

\[
C_{a,P}\frac{n^5R^8}{b^6}
+C_a e^{-2c_aR}\frac n{b^2}.
\tag{2}
\]

These estimates concern the nonoverlap source–detector part. The spatial overlap/contact term of the current covariance remains separate. The result does not by itself bound the whole current-average norm or prove freezing of the difference flow.

The estimate uses the actual physical-qubit channel throughout. It does not replace the target Poisson correction by a fused partial trace; that distinction is recorded in [the target-channel elimination](target-channel-elimination.md).

## Current anchoring and finite range

Use physical-spin currents, with $j_H=(\sigma_x\times\sigma_{x+1})^\alpha/4$. Reanchor each nonzero Pauli word of the $D_a$ cut current so that its leftmost occupied site is zero. Denote the resulting density by $j_a^{\rm an}$. At zero spatial momentum it is the same susceptibility vector as the original current.

For fixed finite $a$, the charge-density locality bound and the finite range moments of its current imply

\[
\|j_a^{\rm an}\|_2\leq C_a,
\qquad
\sup_k\|j_a^{\rm an}(k)-j_{a,R}^{\rm an}(k)\|_k
\leq C_a e^{-c_aR}.
\tag{3}
\]

Polynomial factors in $R$ can be absorbed by decreasing the positive constant $c_a$. Here $j_{a,R}^{\rm an}$ retains anchored spans at most $R$. The bounds follow from [fixed-charge exponential locality](charge-locality-rate.md), with the additional finite powers of the span introduced by cut-current formation and reanchoring. Constants may depend on the fixed target size $a$.

At zero rapidity these scalar charges are invariant under spin time reversal. Their spin currents are even under that antiunitary symmetry, so their Pauli expansion has only even weights. There is no weight-zero spin vector. Thus the first possible sectors are weights two and four.

## Exact quadratic cancellation

Let $r_a=1-a^{-2}$. The [exact quadratic charge kernel](giant-local-charge-kernel.md) simplifies after the corrected clock:

\[
K_a^{[2]}
=\frac1{4a^4}\sum_x\sum_{d\geq1}
r_a^{d-1}\,\sigma_x\cdot\sigma_{x+d}.
\]

For a pair interaction at separation $d$, the cut current has $d$ crossing translates. Hence its anchored difference-current coefficients are

\[
\boxed{
(j_a^{\rm an})^{[2]}
=\sum_{d\geq1}c_{a,d}
(\sigma_0\times\sigma_d)^\alpha,
\qquad
c_{a,d}=\frac{\mathbf1_{d=1}}4
-\frac{d\,r_a^{d-1}}{4a^4}.
}
\tag{4}
\]

Their two elementary sums are

\[
\boxed{
\sum_{d\geq1}c_{a,d}=0,
\qquad
\sum_{d\geq1}|c_{a,d}|(d-1)=\frac{a^2-1}{2}.
}
\tag{5}
\]

The first uses $\sum_{d\geq1}d r_a^{d-1}=(1-r_a)^{-2}=a^4$. At $a=1$, all coefficients vanish individually. Equation (5) is a cancellation of the actual quadratic current, before any norm estimate.

## Composite physical channel

Let $V=U_{b,n}\cdots U_{b,1}$ be the one-site physical-qubit gate through $n$ independent size-$b$ probes. Define

\[
\mathcal E(X)=\operatorname{tr}_{1/2}[V^\dagger(I\otimes X)V],
\qquad
\mathcal T_\beta(X)=\operatorname{tr}_{1/2}
[V^\dagger(\sigma^\beta\otimes X)V],
\qquad R^\beta=\mathcal T_\beta(I).
\]

The exact affine-source norm is

\[
\|R^\beta\|_2^2=1-t_b^n\leq Cn/b^2,
\qquad
t_b=1-\frac4{3b^2}+\frac1{3b^4}.
\tag{6}
\]

Each probe factor of $R^\beta$ has auxiliary operator rank at most two. The [low-local-rank physical-channel estimates](physical-channel-rank-bound.md) give

\[
\|\mathcal T_\beta X\|_2
\leq\frac{Cn(K+1)}b\|X\|_2,
\qquad
\|(\mathcal E-I)X\|_2
\leq\frac{Cn^2(K+1)^2}{b^2}\|X\|_2
\tag{7}
\]

when every probe factor of $X$ has rank at most $K$. A channel step increases that bound by at most two. Combining (6)–(7), rather than using the weaker operator-norm estimate on $R$, yields

\[
\boxed{\|(\mathcal E-I)R^\beta\|_2
\leq Cn^{5/2}/b^3.}
\tag{8}
\]

For clarity, the mechanism in (7) is finite-dimensional. The identity-to-identity block of one gate is
$I-\operatorname{Casimir}/(2b^2)$; its deviation costs $(K+1)^2/b^2$. An identity-to-vector or vector-to-identity block costs $(K+1)/b$. In a product of $n$ gate conjugations, a physical scalar return through the vector block needs two such transitions. Contractive block recursion gives the factor $n^2$ without an exponential in $n$. A physical Pauli insertion needs only one transition. No spectral gap is used.

## A common physical divergence lift

For a Pauli word with leftmost occupied site zero, physical contraction through the probe train gives a product of $\mathcal T$ insertions separated by powers of $\mathcal E$. Keep its first physical Pauli matrix untraced. This writes its source as

\[
q=\operatorname{tr}_{1/2}(V^\dagger F V),
\qquad\operatorname{tr}_{1/2}F=0.
\tag{9}
\]

The same representation holds for a linear combination of words, before applying Cauchy–Schwarz. For every unit phase $\zeta$,

\[
|\langle q,X\rangle|^2
\leq2\|F\|_2^2
\operatorname{Re}\langle X,(I-\zeta\mathcal E)X\rangle.
\tag{10}
\]

This is the exact unitary-dilation subtraction in [the physical source Dirichlet bound](current-source-dirichlet.md). It uses the same channel $\mathcal E$ that propagates the physical spatial tail.

For the quadratic current in (4), one can take, for component $\alpha=z$ and one source orientation,

\[
F_a^{[2]}
=\sigma^y\otimes\sum_dc_{a,d}\mathcal E^{d-1}R^x
-\sigma^x\otimes\sum_dc_{a,d}\mathcal E^{d-1}R^y.
\tag{11}
\]

The scalar coefficient operator has the exact geometric form

\[
\sum_dc_{a,d}\mathcal E^{d-1}
=\frac14\left[I-a^{-4}(I-r_a\mathcal E)^{-2}\right].
\]

Because its coefficients sum to zero, (5), contraction of $\mathcal E$, and (8) prove

\[
\left\|\sum_dc_{a,d}\mathcal E^{d-1}R^\beta\right\|_2
\leq\frac{a^2-1}{2}\|(\mathcal E-I)R^\beta\|_2
\leq C_a\frac{n^{5/2}}{b^3}.
\tag{12}
\]

Reanchoring the other spatial orientation introduces factors $\zeta^{d-1}$. Replace $\mathcal E$ by $\zeta\mathcal E$ in the telescoping step to obtain the bound

\[
C_a\left[\frac{n^{5/2}}{b^3}
+|1-\zeta|\frac{\sqrt n}{b}\right].
\tag{13}
\]

Thus both orientations obey the claimed $b^{-3}$ lift estimate on $\zeta=e^{ik}$, $|k|\leq P/b^2$. Truncating (4) at span $R$ adds at most $C_a e^{-c_aR}\sqrt n/b$; this is the second term in (1).

## Higher even weight

Expand $j_{a,R}^{\rm an}$ in the orthonormal Pauli-word basis. At weight $w$, there are at most $3^w\binom Rw$ words, so the sum of absolute coefficients is bounded by

\[
3^{w/2}\binom Rw^{1/2}\|P_wj_{a,R}^{\rm an}\|_2.
\]

The lift of a weight-$w$ word keeps the first Pauli matrix. Its last insertion supplies $R^\beta$, whose norm is $O(\sqrt n/b)$. The remaining $w-2$ insertions use (7). All intervening identity channels are contractions. Throughout a span-$R$ word, the probe rank is at most $2R$, giving

\[
\|F_{\rm word}\|_2
\leq\frac{C\sqrt n}{b}
\left(\frac{CnR}{b}\right)^{w-2}.
\tag{14}
\]

Using (3), the even-weight sum starting at $w=4$ is therefore bounded by

\[
\boxed{
\|F_a^{[\geq4]}\|_2
\leq C_a\frac{n^{5/2}R^4}{b^3},
\qquad \frac{nR^{3/2}}b\leq c.
}
\tag{15}
\]

The condition makes the successive weight factors summable. There is no $4^R$ loss: coefficient counting is performed separately at each Pauli weight. Equations (12)–(15) prove (1).

## Full fixed-size current

The logarithmic range cutoff can be removed from the source estimate itself. Decompose the higher-weight anchored current into exact-span pieces,

\[
P_{\geq4}j_a^{\rm an}=\sum_{R\geq1}A_{a,R},
\qquad \|A_{a,R}\|_2\leq C_a e^{-c_aR},
\]

again absorbing finite powers of $R$ into $c_a$. The estimate (15), before replacing the current norm by $C_a$, gives

\[
\|F[A_{a,R}]\|_2
\leq C\frac{n^{5/2}R^4}{b^3}\|A_{a,R}\|_2
\quad\text{when }nR^{3/2}/b\leq c.
\]

There is also the unconditional contraction estimate

\[
\boxed{\|F[A_{a,R}]\|_2\leq\|A_{a,R}\|_2.}
\tag{15a}
\]

Indeed the lift keeps the first physical Pauli site and contracts every remaining physical site by unitary conjugation followed by normalized partial trace. This is a Hilbert–Schmidt contraction on the whole range-$R$ operator; it does not sum absolute Pauli coefficients.

Split the range sum at $R_0=\lfloor c_0(b/n)^{2/3}\rfloor$, with small fixed $c_0$. The first part is bounded by
$Cn^{5/2}b^{-3}\sum_RR^4\|A_{a,R}\|_2\leq C_an^{5/2}/b^3$.
Equation (15a) bounds the remainder by $C_ae^{-c_a(b/n)^{2/3}}$. If $R_0<1$, the latter term simply controls the full sum after adjusting the constant. Adding the exact quadratic estimate (12)–(13) proves (0), with no logarithmic prefactor in its first term.

Each exact-span piece acquires only one unit phase under reflection and reanchoring. The same full-range argument therefore applies to the detector. Both full lifts exist as absolutely convergent Hilbert–Schmidt sums.

## Source, detector, and contact term

The reversed-probe relation is $\mathcal E^*=\Pi\mathcal E\Pi$. Spatial reflection reverses each physical word; reanchoring multiplies its coefficient by a unit Fourier phase. It preserves the weight count in (14), and its quadratic coefficients are controlled by (13). The detector therefore has a lift with the same bound as the source.

Applying (10) to $X=(I-\zeta\mathcal E)^{-1}q$ and then to the detector gives

\[
\left|\langle q_{\rm det},
(I-\zeta\mathcal E)^{-1}q_{\rm src}\rangle\right|
\leq2\|F_{\rm det}\|_2\|F_{\rm src}\|_2.
\tag{16}
\]

This proves (2), and insertion of the full lift (0) gives the full-current estimate stated after that equation. The centered inverse exists at fixed finite parameters by complete auxiliary absorption; its norm does not enter the estimate.

For a finite-range current, the full Fourier covariance splits exactly into the nonoverlap contributions represented by (16), in the two spatial orientations, and a finite overlap/contact polynomial. This partition is made between exact-span pieces before combining different spans. It prevents a reanchoring phase from silently discarding a short spatial overlap. For the full current, the overlap sector remains an absolutely convergent sum: its absolute value is bounded by $C\sum_{R,S}(R+S)\|A_R\|_2\|A_S\|_2$, with the quadratic pieces included in this range decomposition. The contact term is retained as an explicit remaining quantity; no $b^{-6}$ bound for it is asserted here.

Choosing $R=C_a\log b$ with a sufficiently large fixed coefficient makes the omitted current small in every momentum fiber by (3). Since the probe transformations are fiber isometries, replacing the current by this truncation changes each orbit Gram entry by $O_a(e^{-c_aR})$, uniformly in the probe iteration number. The same error control holds for a Cesàro current average. This is the appropriate way to restore the infinite current; it does not estimate an inverse channel acting on an uncontrolled tail.

## Restoring the physical current

At finite momentum, reanchoring is a spatial density gauge:

\[
j_{D_a}^{\rm phys}(k)
=j_a^{\rm an}(k)+d(k)g_a(k),
\qquad d(k)=e^{-ik}-1,
\qquad \sup_k\|g_a(k)\|_k\leq C_a.
\tag{17}
\]

The bound uses one more finite range moment in (3). Let $G_J(k,\eta)$ be the full positive current resolvent form for the difference flow, and set $\rho_J=4|d(k)|^2G_J/\eta$, using spin susceptibility $1/4$. The weighted-norm triangle inequality gives

\[
\boxed{
\sqrt{\rho_{\rm phys}}
\leq\sqrt{\rho_{\rm an}}
+\frac{2C_a|d(k)|^2}{\eta}.
}
\tag{18}
\]

At $k=\delta^2p$, $\eta=\delta^3z$, the additional term is $O_{a,p,z}(\delta)$. Thus the anchoring used for the exact source cancellation is compatible with the critical resolvent comparison for fixed $a$. A slowly growing diagonal choice of $a$ would additionally have to control the displayed $a$-dependent constants.

For fixed $n$, or more generally $n/b\to0$ fast enough to absorb the exponential remainder in (0), the full-current bound improves the original $n/b^2$ physical-current source estimate by the factor $(n/b)^4$. No improvement is claimed when $n$ is comparable with $b$. The remaining transport task includes the overlap/contact term and the primitive cost in the full current gauge. Neither is replaced by the small source lift proved here.
