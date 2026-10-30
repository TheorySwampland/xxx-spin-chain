# Elimination of the fused target channel

Date: 2026-10-29. Status: exact finite-channel reduction and quantitative absorption estimate, not independently reviewed. No numerical computation was performed.

The two auxiliary spin-$a-1/2$ factors representing the stationary transfer-charge current can be eliminated from an enlarged physical spatial channel with a bound independent of the size and number of the probe carriers. If $T$ is the channel block complementary to the probe algebra, then

\[
\boxed{
\sup_{|\zeta|=1}\|(I-\zeta T)^{-1}\|_{2\to2}
\leq C a^2\log(2a).
}
\tag{1}
\]

This follows by absorbing only the two target rows, treating the whole probe algebra as a spectator. It does not assume a Hermitian one-step gap. The exact Schur reduction retains the physical probe channel and gives a phase-dependent effective source. That effective source must not be replaced by the partial trace of a fused insertion without a further identity.

## Target tangent and probe row

Write $A_1,A_2$ for two spin-$a-1/2$ target factors and fix one Cartesian component. The stationary tangent matrix from [the exact pair law](stationary-pair-matrix-law.md) is

\[
\mathfrak t_a^\alpha=-i[2H_J,A_1^\alpha],
\qquad
\tau_a:=\|\mathfrak t_a^\alpha\|_2^2
=\frac13\left(2H_{2a-1}-1+\frac1{2a}\right).
\tag{2}
\]

Here $J$ is the total target spin and $H_J$ its harmonic number. Let

\[
r_a=1-a^{-2}.
\]

At a physical qubit, define $U_{a,i}=(1/2+\boldsymbol\sigma\cdot\boldsymbol A_i)/a$ and $V_{aa}=U_{a,2}U_{a,1}$. Its two-target channel satisfies

\[
\boxed{
\mathcal E_{aa}(\mathfrak t_a)=r_a\mathfrak t_a,
\qquad
\mathcal E_{aa}^*(\mathfrak t_a)=r_a\mathfrak t_a.
}
\tag{3}
\]

For a direct justification, the exact spatial tangent covariance is $\tau_a r_a^{|x-y|}$. The two-target channel preserves total spin rank one and time-reversal parity. In the time-reversal-even rank-one sector, both target operator ranks must coincide, and target interchange acts by minus one. Channel reversal therefore makes the channel self-adjoint on this sector. Its first two covariance moments imply $\|\mathcal E_{aa}\mathfrak t_a-r_a\mathfrak t_a\|_2^2=0$. The adjoint statement follows as well.

Take $n$ equal zero-rapidity probes of shifted size $b$, with one-site gate $V_b=U_{b,n}\cdots U_{b,1}$ and physical probe channel

\[
\mathcal E_b(X)=\operatorname{tr}_{1/2}[V_b^\dagger(I\otimes X)V_b].
\]

The target and probe traces are normalized. No large-$a$, large-$b$, or fixed-$n$ approximation is used in the channel construction below.

## Exact projected fused insertion

Let $W_i(\lambda)$ be the fused target-$a$ monodromy through the $n$ probe factors, acting on target $i$, and let $C=\sum_{j=1}^n S_{b,j}$ be their total spin. The fused RLL relation has the form

\[
R_{12}(\lambda-\mu)W_1(\lambda)W_2(\mu)
=W_2(\mu)W_1(\lambda)R_{12}(\lambda-\mu).
\tag{4}
\]

For $h=\mu-\lambda$ put

\[
E_h=R_{12}(-h)A_2R_{12}(-h)^\dagger-A_1.
\]

At coincidence, $E_0=0$ and $E'_0=\mathfrak t_a$. Cyclicity of the normalized target trace and (4) give exactly

\[
\begin{aligned}
&\operatorname{tr}_{A_1,A_2}
[(W_2(\mu)W_1(\lambda))^\dagger E_h
(W_2(\mu)W_1(\lambda))]\\
&\qquad=\rho_a(\mu)-\rho_a(\lambda),
\qquad
\rho_a(\lambda)=\operatorname{tr}_a[W(\lambda)^\dagger A W(\lambda)].
\end{aligned}
\tag{5}
\]

Indeed the term containing $R_{12}A_2R_{12}^\dagger$ becomes the target-2 monodromy term, while the other becomes the target-1 term. Differentiation at coincidence introduces no derivative of the conjugating row, because $E_0=0$. Total-spin conservation gives $\rho_a=C-\mathcal E_n^{[a]}(C)$, where $\mathcal E_n^{[a]}$ traces a fused target-$a$ row. Hence

\[
\boxed{
\operatorname{tr}_{A_1,A_2}
[(W_2W_1)^\dagger\mathfrak t_a(W_2W_1)]
=-\left.\partial_\lambda\mathcal E_n^{[a]}(C)\right|_0.
}
\tag{6}
\]

Thus the normalized fused source from [the fused-current calculation](fused-current-source.md) is an exact probe-algebra conditional projection of the stationary two-target tangent, with the sign determined by source versus detector orientation. Equation (6) identifies that projection. It does not yet eliminate the complementary target algebra during physical spatial propagation.

## Triangular physical channel

Keep the physical qubit as the spatial propagation variable and order the enlarged gate as

\[
V=U_{a,2}U_{a,1}V_b,
\qquad
\mathscr E(X)=\operatorname{tr}_{1/2}[V^\dagger(I\otimes X)V].
\tag{7}
\]

Let $P$ be normalized conditional expectation onto the probe algebra, tensored with the target identity, and put $Q=I-P$. If $Y$ acts only on probes, it commutes with both target gates, so

\[
\mathscr E(Y)=\mathcal E_b(Y).
\]

Consequently $Q\mathscr E P=0$, and the exact block form is

\[
\boxed{
\mathscr E=
\begin{pmatrix}
\mathcal E_b&B\\0&T
\end{pmatrix},
\qquad B=P\mathscr E Q,\quad T=Q\mathscr E Q.
}
\tag{8}
\]

Both $\mathscr E$ and $T$ are contractions in normalized Hilbert–Schmidt norm. This ordering is important: it makes the retained slow channel exactly the physical-qubit probe channel, rather than the fused-target channel $\mathcal E_n^{[a]}$.

## Uniform target absorption

For $R$ physical sites, reorder the rectangle into complete rows. Gates with different physical sites and different auxiliary labels commute, giving

\[
Z_R=W_{a,2;R}W_{a,1;R}W_{b^n;R},
\qquad
\mathscr E^R(X)=\operatorname{tr}_{[1,R]}(Z_R^\dagger X Z_R).
\tag{9}
\]

In the conjugation on the right, the two target rows act first. The complete two-carrier absorption estimate in [the composite-channel note](composite-carrier-gap.md) applies to them with every probe matrix as a spectator. The spectator-valued Schur-orthogonality proof adds no probe-dimension factor. It produces an absorbed approximation $\iota_{aa}(X)$ acting on the physical chain and probes, but as the identity on both external target factors, with

\[
\|W_{a,1;R}^\dagger W_{a,2;R}^\dagger X
W_{a,2;R}W_{a,1;R}-\iota_{aa}(X)\|_2
\leq K_{a,2}e^{-R/(32a^2)}\|X\|_2,
\tag{10}
\]

where $K_{a,2}\leq C a^5$ after enlarging an absolute constant. The infinite physical tail in the absorbed approximation can be handled by its finite conditional expectations; it introduces no external target dependence.

Conjugation by all probe rows preserves target independence and the error norm. Physical conditional expectation contracts the error. Applying $Q$ therefore kills the absorbed approximation and proves

\[
\|Q\mathscr E^R Q\|_{2\to2}
\leq K_{a,2}e^{-R/(32a^2)}.
\]

Since the probe algebra is invariant, $Q\mathscr E^R Q=T^R$. Combining the estimate with contractivity gives

\[
\boxed{
\|T^R\|_{2\to2}
\leq\min\{1,K_{a,2}e^{-R/(32a^2)}\},
}
\tag{11}
\]

uniformly in $b,n$. Summing this envelope yields

\[
\sum_{R\geq0}\|T^R\|
\leq1+32a^2(1+\log K_{a,2})
\leq Ca^2\log(2a),
\]

which proves (1). The same proof works with arbitrary probe labels; only the target absorption is estimated. No quantitative absorption or mixing estimate for the probe block is paid in this step.

## Effective source and fast remainder

On centered probe operators, write $R_b(\zeta)=(I-\zeta\mathcal E_b)^{-1}$ and $R_T(\zeta)=(I-\zeta T)^{-1}$. The fixed-label absorption theorem supplies the first inverse, while (1) controls the second uniformly in the bath. The exact block resolvent is

\[
\boxed{
(I-\zeta\mathscr E)^{-1}
=\begin{pmatrix}
R_b&\zeta R_bBR_T\\0&R_T
\end{pmatrix}.
}
\tag{12}
\]

For an arbitrary actual source $s=s_P+s_Q$, its effective probe source is therefore

\[
\boxed{s_{\rm eff}(\zeta)=s_P+\zeta B R_T(\zeta)s_Q.}
\tag{13}
\]

For a detector $d=d_P+d_Q$, the full pairing is

\[
\boxed{
\langle d,(I-\zeta\mathscr E)^{-1}s\rangle
=\langle d_P,R_b(\zeta)s_{\rm eff}(\zeta)\rangle
+\langle d_Q,R_T(\zeta)s_Q\rangle.
}
\tag{14}
\]

The second term is bounded by $Ca^2\log(2a)\|d_Q\|_2\|s_Q\|_2$. Reversing the channel gives the corresponding adjoint formulation for the detector. These formulas retain both boundary insertions; tracing them separately before propagation would omit the correction in (13) and the second term of (14).

## Tangent source at the first target step

For fixed $\alpha$, expand the two-target conjugation as

\[
V_{aa}^\dagger\mathfrak t_a^\alpha V_{aa}
=I\otimes r_a\mathfrak t_a^\alpha
+\sum_\beta\sigma^\beta\otimes Z_a^{\beta;\alpha}.
\tag{15}
\]

Its physical trace is fixed by (3). Its target trace is zero: a physical-qubit SU(2) vector is time-reversal odd, whereas the conjugated tangent is time-reversal even. Thus every $Z_a^{\beta;\alpha}$ has zero target trace. Unitarity gives

\[
\sum_\beta\|Z_a^{\beta;\alpha}\|_2^2
=(1-r_a^2)\tau_a.
\tag{16}
\]

Let $R_n^\beta=\operatorname{tr}_{1/2}(V_b^\dagger\sigma^\beta V_b)$. The [probe-source norm identity](current-source-dirichlet.md) is

\[
\langle R_n^\beta,R_n^\gamma\rangle
=\delta_{\beta\gamma}(1-t_b^n),
\qquad t_b=1-\frac4{3b^2}+\frac1{3b^4}.
\]

Substitution in (7) yields the exact source decomposition

\[
\boxed{
B\mathfrak t_a=0,
\qquad
T\mathfrak t_a=r_a\mathfrak t_a+w_{a,b,n},
\qquad
w_{a,b,n}=\sum_\beta Z_a^{\beta;\alpha}\otimes R_n^\beta,
}
\tag{17}
\]

\[
\boxed{
\|w_{a,b,n}\|_2^2
=(1-t_b^n)(1-r_a^2)\tau_a.
}
\tag{18}
\]

The small probe factor is retained before estimating the target inverse. For a pure tangent source, (13) is

\[
\boxed{
S_a(\zeta)
=\zeta B R_T(\zeta)\mathfrak t_a
=\frac{\zeta^2}{1-\zeta r_a}
B R_T(\zeta)w_{a,b,n}.
}
\tag{19}
\]

There is also an exact energy identity. Since the probe gate commutes with the bare target tangent, $\mathscr E^*\mathfrak t_a=r_a\mathfrak t_a$ and hence $T^*\mathfrak t_a=r_a\mathfrak t_a$. Therefore

\[
\operatorname{Re}\langle R_T(\zeta)\mathfrak t_a,\mathfrak t_a\rangle
=\tau_a\operatorname{Re}(1-\zeta r_a)^{-1}.
\tag{20}
\]

This controls the target-source Dirichlet energy directly. It does not equate $S_a(1)$ with the fused conditional projection (6).

## A finite exact memory factor

The distinction can be checked analytically. Take two fundamental probes, $b=1$ and $n=2$, while leaving the target size $a$ arbitrary. Their boundary transformation is a two-site shift. Put

\[
q_a=-\left.\partial_\lambda\mathcal E_2^{[a]}(C)\right|_0.
\]

Differentiating the exact physical-current–boundary-spin kernel in [the weak-current note](weak-current-form.md) gives the coefficient of the stationary target tangent on one adjacent physical pair. Since the physical current has squared norm $1/8$, (6) becomes

\[
\boxed{
q_a=\frac{8(a^2-1/4)}{3a^4}\,j_{\rm probe},
\qquad
j_{\rm probe}=(\boldsymbol S_1\times\boldsymbol S_2)^\alpha.
}
\tag{20a}
\]

A finite pair of fundamental swap trains stores the last two physical sites in the two probe factors. Therefore the exact target projection after $R$ physical sites is

\[
P\mathscr E^R\mathfrak t_a=
\begin{cases}
0,&R=0,1,\\
q_a r_a^{R-2},&R\geq2.
\end{cases}
\tag{20b}
\]

This is the same adjacent-current coefficient at distance $R-2$, with no approximation to the stationary tail. The fundamental two-probe channel annihilates its rank-one time-reversal-even sector, so $\mathcal E_bq_a=0$. Expanding the triangular block power in (20b) consequently yields $BT^m\mathfrak t_a=q_a r_a^{m-1}$ for $m\geq1$. Hence

\[
\boxed{
S_a(\zeta)=\frac{\zeta^2}{1-\zeta r_a}q_a,
\qquad S_a(1)=a^2q_a.
}
\tag{20c}
\]

Thus conditional projection and physical-channel elimination differ by an exact target-memory factor already in this finite example. The example is outside $b\gg a$ and does not settle that regime. It does rule out an unqualified identity between the projected fused source and the complete effective source.

## Actual physical and charge insertion

An exact finite current marker places both terms of the difference current in one auxiliary cut before estimating their difference. Apply $\theta_a$ to the entire difference current, which preserves its stationary covariance under every commuting probe transformation. At a cut after physical sites $0,1$, retain two target-$a$ factors and put

\[
\kappa_a=\frac1{2a^2\gamma_a},
\qquad
W_a=U_{a,0}U_{a,1},
\qquad V_{aa,1}=U_{a,2;1}U_{a,1;1}.
\]

The first row in $W_a$ uses target factor $A_1$; target factor $A_2$ is a spectator there. The marker is

\[
\boxed{
M_D=W_a^\dagger j_{H,0}W_a
-\kappa_a V_{aa,1}^\dagger\mathfrak t_a V_{aa,1}.
}
\tag{21}
\]

Its stationary physical embedding is exactly $\theta_a(j_{D_a,0})$. The physical term has zero trace over the two physical sites by the one-target time-reversal selection rule, while the charge term has that trace equal to $-\kappa_a r_a\mathfrak t_a$.

For a finite probe block, conjugate (21) by its two-site physical train and by the fused RLL change of cut, then trace the two physical sites. This gives an exact enlarged source, linear in the two terms of (21), as in [the finite two-carrier current contraction](two-carrier-current-overlap.md). The change of cut must also be applied to the propagation channel and detector. Reordering to (7) then permits applying (13)–(14) to the actual source difference.

In particular the physical insertion is not to be replaced by an undressed $Q_n^H$ while the charge insertion is replaced by its fused partial trace. The target sector of (21) is present before both are put in a common channel. Equations (1), (13), and (18) provide a controlled way to eliminate it.

## Orientation of the charge source

The row-swap eigenvector has a precise role, but it occurs on only one side of the nontrivial spatial pairing. Write $A_x=V_{aa,x}$, $B_x=V_{b,x}$ and choose the fused intertwiner $\mathcal R$ by

\[
\mathcal R A_xB_x=B_xA_x\mathcal R.
\]

Let $\mathscr E'$ be the channel of the reversed row $B_xA_x$. Then

\[
\mathscr E'=\operatorname{Ad}_{\mathcal R}\,
\mathscr E\,\operatorname{Ad}_{\mathcal R^\dagger}.
\]

The natural target-first sequential cut uses $\mathscr E'$. There the original tangent is $\mathfrak t_a$ and its probe-transformed image is $\mathcal R\mathfrak t_a\mathcal R^\dagger$. Define

\[
\boxed{
Y=\mathcal R^\dagger\mathfrak t_a\mathcal R,
\qquad \mathscr E Y=r_aY.
}
\tag{22}
\]

The eigenvector identity follows because $\mathscr E'(\mathfrak t_a)=\mathcal E_{aa}(\mathfrak t_a)=r_a\mathfrak t_a$: the probe gates commute with the bare target tangent in this row order. In the RLL convention of (4)–(6), $PY=-\mathcal E_n^{[a]}{}'(C)$.

For this eigenvector as a source, (13) indeed reduces to

\[
\boxed{
Y_{\rm eff}(\zeta)
=\frac{I-\zeta\mathcal E_b}{1-\zeta r_a}\,PY.
}
\tag{23}
\]

Thus one physical slow inverse cancels if $Y$ occurs on the source side. This does not apply to a right eigenvector placed in the detector slot of the inner product.

The actual charge piece of (21) can be checked without an asymptotic expansion. Its two-site probe train is $B_0B_1$, and $B_0$ commutes with $A_1^\dagger\mathfrak t_a A_1$. Hence $B_0^\dagger$ and $B_0$ cancel before taking either trace. In the natural cut its charge source is

\[
\operatorname{Ad}_{\mathcal R}
\operatorname{tr}_1[B_1^\dagger A_1^\dagger
\mathfrak t_a A_1B_1]
=\operatorname{Ad}_{\mathcal R}(\mathscr E\mathfrak t_a).
\]

Changing the whole cut to the triangular channel therefore gives

\[
\boxed{s_K=\mathscr E\mathfrak t_a,}
\tag{24}
\]

up to the common scalar $\kappa_a$ and current sign. It is the bare-tangent branch with one spatial step, rather than $\mathscr E^jY$. Its effective source is $BR_T(\zeta)\mathfrak t_a=S_a(\zeta)/\zeta$, with the displaced Fourier phase supplied by the omitted site. At $\zeta=1$ it retains the same target-memory correction as (19).

The two spatial orientations can also be kept explicitly. Since $\theta_a j_{K_a,x}=\kappa_a\mathfrak t_{a,x+1}$, define

\[
C_{KK}(m)=\tau(j_{K_a,m}\,\theta_b^n(j_{K_a,0})).
\]

Tracing the intervening physical sites in the natural cut and then changing row order gives, for $m\geq0$,

\[
\boxed{
\frac{C_{KK}(m)}{\kappa_a^2}
=\langle Y,\mathscr E^m\mathfrak t_a\rangle,
\qquad
\frac{C_{KK}(-m)}{\kappa_a^2}
=r_a^m\langle Y,\mathfrak t_a\rangle.
}
\tag{25}
\]

The scalar at $m=0$ is real because both embedded current operators are Hermitian. The eigenvector branch is precisely the already-geometric spatial orientation in (25). The opposite orientation retains the bare tangent on the source side and contains the physical probe-channel response. Equations (23)–(25) prevent a source–detector reversal from removing that response incorrectly.

The remaining cancellation problem is now specific: calculate the effective source of (21), including the target Poisson correction and the matching detector, and show that its leading physical probe-source component cancels. The fused-source expansion fixes a candidate leading term, but (6) alone does not prove the required equality of complete effective sources.
