# A current resolvent comparison for commuting charge flows

Date: 2026-10-29. Status: exact current identity, joint-spectral reduction, and finite-rank Schur calculation; not independently reviewed. No numerical computation was performed.

The physical Hamiltonian and a dressed-normalized transfer charge have compatible microscopic spin currents. Their two resolvents can be compared through one common spectral filter, or through a $2\times2$ current-memory matrix evolved by the mean generator. Neither criterion requires the unfiltered generator difference to tend to zero. The required filtered-current estimate remains open.

## Microscopic current and Ward identity

Write $\delta_L=i[L,\cdot]$, $Q_a=aX_{a-1/2}(0)$, and

\[
K_a=\frac{Q_a}{2a^3\gamma_a},
\qquad
\gamma_a=\frac{4a^2-1}{3a^2}.
\tag{1}
\]

Thus $Q_1=2H$, $\gamma_1=1$, and $K_1=H$. Let $\theta_a=\theta_{a,0}$ be the zero-rapidity spin transformation and define its centered boundary tangent by

\[
D_{a,x}
=\left.\theta_a^{-1}\partial_\lambda B_{a,\lambda;x}\right|_{\lambda=0}.
\]

The [spin exchange and charge derivative identities](boundary-spin-transform.md) give

\[
\theta_{a,\lambda}(S_x)=S_x+B_{a,\lambda;x+1}-B_{a,\lambda;x},
\qquad
\theta_a^{-1}\left.\partial_\lambda\theta_{a,\lambda}\right|_0
=-\frac1a\delta_{Q_a}.
\]

Consequently the exact $K_a$ spin current is

\[
\boxed{
j_{K_a,x}=\frac{D_{a,x+1}}{2a^2\gamma_a},
\qquad
\delta_{K_a}S_x=j_{K_a,x-1}-j_{K_a,x}.
}
\tag{2}
\]

Its Pauli-current normalization is $J_{K_a}=2j_{K_a}$. At $a=1$, $B_{1,0;x}=S_x$, $\partial_\lambda B_{1,\lambda;x}|_0=2j_{H,x}$, and $\theta_1$ shifts one site to the right. Thus $D_{1,x}=2j_{H,x-1}$, and (2) gives $j_{K_1,x}=j_{H,x}$ with no anchor ambiguity.

The [exact Hamiltonian evolution of the boundary spin](boundary-spin-time-law.md) is

\[
\delta_H B_{a,\lambda;x}
=j_{H,x-1}-\theta_{a,\lambda}(j_{H,x-1}).
\]

Differentiate at zero rapidity and apply $\theta_a^{-1}$. The transformation commutes with the Hamiltonian flow, and its centered derivative is the charge derivation above. This gives

\[
\delta_H D_{a,x}
=\frac1a\delta_{Q_a}j_{H,x-1}.
\]

Therefore the two spin currents obey the pointwise compatibility identity

\[
\boxed{\delta_H j_{K_a,x}=\delta_{K_a}j_{H,x}.}
\tag{3}
\]

This fixes the possible spatially constant current term that would remain if one differentiated only the two continuity equations. It is an identity for the specified centered-tangent current, not a choice of an unidentified gauge.

At each fixed finite $a$, the stationary boundary derivative has the bounded finite-matrix realization in [the stationary quantum tangent theorem](stationary-quantum-tangent.md). Equations (2)–(3) can first be read on finite trains or a joint smooth core and then in the established fixed-$a$ tracial graph limit. No estimate uniform in $a$ is inferred by differentiation.

## Joint spectral setting

Let $A,B$ be strongly commuting skew-adjoint generators on the tracial Hilbert space, and let $f$ be a spin packet with $\|f\|^2=\chi$. The application is

\[
A=\delta^{-3}\delta_H,
\qquad B=\delta^{-3}\delta_{K_a}.
\tag{4}
\]

The microscopic charge groups commute by the transfer-charge construction. Strong commutation is needed here; merely having a vanishing formal commutator on an unspecified domain would not suffice.

Put $\mathsf X=-iA$ and $\mathsf Y=-iB$. Their joint spectral measure in the vector $f$ is $\mu_f(dx\,dy)$, with total mass $\chi$. The even resolvents are

\[
R_A^{\rm ev}(z)
=\frac12[(z-A)^{-1}+(z+A)^{-1}]
=\frac{z}{z^2+\mathsf X^2},
\qquad z>0,
\tag{5}
\]

and similarly for $B$. In the reflection-even, zero-field scalar spin sector, the stationary spectral law is symmetric in frequency, so its usual scalar resolvent equals the expectation of (5). Keeping the even notation makes the following identity valid without using that symmetry in its proof.

## Exact comparison through a common filter

Define

\[
\mathcal F_z
=[(z^2+\mathsf X^2)(z^2+\mathsf Y^2)]^{-1/2},
\qquad h=\mathsf Xf,\quad k=\mathsf Yf.
\]

For $f$ in the first-generator domains, joint spectral calculus gives

\[
\boxed{
\langle f,[R_A^{\rm ev}(z)-R_B^{\rm ev}(z)]f\rangle
=-z\langle\mathcal F_z(h-k),\mathcal F_z(h+k)\rangle.
}
\tag{6}
\]

The right side is real. The filtered factors extend to bounded functions of $(\mathsf X,\mathsf Y)$ applied to every $f$, so the identity does not require unfiltered generator-domain control once the filter is retained.

The elementary inequalities

\[
(z^2+x^2)(z^2+y^2)-z^2(x\pm y)^2
=(xy\mp z^2)^2\geq0
\]

give

\[
\|\mathcal F_z(h\pm k)\|\leq\frac{\sqrt\chi}{z}.
\]

Hence

\[
\boxed{
\left|\langle f,[R_A^{\rm ev}-R_B^{\rm ev}]f\rangle\right|
\leq\sqrt\chi\,
\min\{\|\mathcal F_z(h-k)\|,\|\mathcal F_z(h+k)\|\}.
}
\tag{7}
\]

The minus choice is appropriate for matching the two physical clocks. The plus choice records that an even covariance is insensitive to reversing a generator. More generally, the signed pairing in (6) is the exact scalar comparison target and is weaker than either norm condition in (7).

For the minus choice there is also an exact strong-resolvent identity:

\[
\boxed{
\|[(z-A)^{-1}-(z-B)^{-1}]f\|^2
=\|\mathcal F_z(h-k)\|^2
=\int\frac{(x-y)^2}{(z^2+x^2)(z^2+y^2)}\,d\mu_f.
}
\tag{8}
\]

At a nonzero lattice momentum $k_{\rm sp}$, choose the Fourier convention for which the continuity multiplier is $d(k_{\rm sp})=e^{-ik_{\rm sp}}-1$. With a Pauli-spin density vector $f$, (2) gives

\[
(A-B)f
=\delta^{-3}d(k_{\rm sp})(J_H-J_{K_a}).
\tag{9}
\]

Thus (8) requires only the current difference after the common filter $\mathcal F_z$. At $k_{\rm sp}=\delta^2p$, its prefactor has size $|p|/\delta$. Any useful estimate must retain that prefactor, but need not estimate the unfiltered current norm. Modes with both $|x|$ and $|y|$ large are suppressed in (6)–(8); a mode slow for one flow and fast for the other is not silently discarded.

## Filter from the mean flow

There is a sufficient condition involving only one flow. Set

\[
C=\frac{A+B}{2},\qquad D=A-B.
\]

Since

\[
(z^2+x^2)(z^2+y^2)
\geq z^2\left[z^2+\left(\frac{x+y}{2}\right)^2\right],
\]

equation (8) implies

\[
\boxed{
\|[(z-A)^{-1}-(z-B)^{-1}]f\|
\leq\frac1z\|(z-C)^{-1}Df\|.
}
\tag{10}
\]

The two generators commute, so the order of $D$ and the mean-flow resolvent can be exchanged on their natural domain. The vector on the right is a relative-current response under the mean charge flow. In particular, a large generator discrepancy at a still larger common frequency can vanish after this filter. Equation (10) is sufficient for strong resolvent agreement on the packet; it is stronger than the scalar condition (6).

## Schur criterion for two currents

Normalize $e=f/\sqrt\chi$, and assume $\langle e,Ae\rangle=\langle e,Be\rangle=0$, as holds in the scalar spin sector. Put

\[
P=|e\rangle\langle e|,\qquad Q=I-P,
\qquad U=Ce,\quad V=De,\quad T=QCQ.
\]

Then $U,V\in Q\mathcal H$. The compression $T$ is the skew-adjoint orthogonal generator defined by removing the bounded finite-rank coupling through $e$. For $a,b\in\{U,V\}$, define a single $2\times2$ current-memory matrix by

\[
m_{ab}(z)=\langle a,(z-T)^{-1}b\rangle.
\tag{11}
\]

All four entries use the same orthogonal dynamics $T$. A block inversion of $z-C$ gives

\[
\langle e,(z-C)^{-1}e\rangle
=\frac1{z+m_{UU}},
\]

\[
\boxed{
\mathcal N_D(z):=\langle V,(z-C)^{-1}V\rangle
=m_{VV}-\frac{m_{VU}m_{UV}}{z+m_{UU}}.
}
\tag{12}
\]

Commutativity gives the additional reciprocity $m_{UV}=m_{VU}$. One way to prove it without taking a second generator derivative is to use the joint spectral law to obtain
$\langle U,(z-C)^{-1}V\rangle=\langle V,(z-C)^{-1}U\rangle$. The same block inversion expresses these two entries as $zm_{UV}/(z+m_{UU})$ and $zm_{VU}/(z+m_{UU})$.

The squared mixed entry in (12) is an ordinary product, not its absolute square. The memory matrix need not be Hermitian. Nevertheless its Schur remainder satisfies the exact positivity identity

\[
\boxed{
\operatorname{Re}\mathcal N_D(z)
=z\|(z-C)^{-1}V\|^2\geq0.
}
\tag{13}
\]

Combining (10)–(13) yields

\[
\boxed{
\|[(z-A)^{-1}-(z-B)^{-1}]e\|^2
\leq\frac1{z^3}\operatorname{Re}
\left[m_{VV}-\frac{m_{UV}^2}{z+m_{UU}}\right].
}
\tag{14}
\]

Thus convergence of this nonnegative Schur remainder to zero is a sufficient comparison criterion. It retains the feedback through the spin channel and the correlation of the two current sources. Estimating two independent orthogonal memories, or replacing the bracket by $m_{VV}$ without justification, would discard that information.

The vectors in (11) still depend on the microscopic parameters. Their norms may diverge. Equation (14) asks for a filtered quadratic form after the Schur subtraction, rather than a uniform bound on either unfiltered current.

## Compressed Ward defect

Let $u=Ae$, $v=Be$, $A_Q=QAQ$, and $B_Q=QBQ$. On a joint second-generator core, commutation and the one-spin projection give

\[
\boxed{
A_Qv=B_Qu,
\qquad
[A_Q,B_Q]=|u\rangle\langle v|-|v\rangle\langle u|.
}
\tag{15}
\]

For example,
$QAQBQ=QABQ-QAPBQ$, while $QAPBQ=-|u\rangle\langle v|$. Subtracting the reversed expression proves the second identity. The first is the projected form of $ABe=BAe$; microscopically it is supplied by the anchored current identity (3).

The full flows commute exactly, but their orthogonal generators generally do not. Their failure to commute is confined to the span of the two current vectors. This finite-rank term must be retained in any joint-memory approximation. Replacing $A_Q$ and $B_Q$ by commuting operators would impose the additional, generally false condition that the two current directions are collinear.

For $C,D$ above, (15) becomes

\[
[QCQ,QDQ]=|U\rangle\langle V|-|V\rangle\langle U|,
\qquad (QCQ)V=(QDQ)U.
\tag{16}
\]

This is the exact compatibility behind the common-flow matrix (11), rather than an assumption of independent current relaxation.

## Refinement with three acceleration vectors

When the real Gram matrix of $u,v$ is positive definite, make a real invertible linear recombination of the two commuting flows so that their images of $e$ are orthonormal vectors $e_1,e_2$. Denote the recombined generators in this paragraph by $\widetilde A,\widetilde B$. Then

\[
\widetilde A e=e_1,\quad \widetilde B e=e_2,
\qquad
R=I-P_{\{e,e_1,e_2\}},
\]

\[
a=R\widetilde A e_1,
\qquad m=R\widetilde A e_2=R\widetilde B e_1,
\qquad b=R\widetilde B e_2.
\tag{17}
\]

Only three acceleration vectors occur. For $L_{s,t}=s\widetilde A+t\widetilde B$, put

\[
j=\binom{s}{t},\qquad
W=(a,m,b),\qquad
\Gamma_{s,t}=\begin{pmatrix}s&0\\t&s\\0&t\end{pmatrix},
\]

\[
K_{s,t}=(\langle e_i,L_{s,t}e_j\rangle)_{i,j=1}^2,
\qquad
N_{s,t}(z)=W^\dagger(z-RL_{s,t}R)^{-1}W.
\]

Eliminating $R\mathcal H$ and then the two current directions gives the exact scalar reduction

\[
\boxed{
\langle e,(z-L_{s,t})^{-1}e\rangle
=\left[
z+j^{\mathsf T}
\left(zI_2-K_{s,t}+\Gamma_{s,t}^{\mathsf T}N_{s,t}(z)\Gamma_{s,t}\right)^{-1}j
\right]^{-1}.
}
\tag{18}
\]

When the joint frequency law is invariant under simultaneous sign reversal, its cubic moments vanish and $K_{s,t}=0$. Otherwise that finite skew block must be kept. The residual pair again has a rank-two commutator:

\[
\boxed{
[R\widetilde A R,R\widetilde B R]
=|a-b\rangle\langle m|-|m\rangle\langle a-b|.
}
\tag{19}
\]

Indeed the couplings from the removed current pair to $R\mathcal H$ are the two columns $(a,m)$ and $(m,b)$. Their antisymmetric product gives (19). The common mixed acceleration in (17) removes a fourth source channel, while (19) localizes the remaining noncommutativity.

Equation (18) is a three-source resolvent reduction, not a finite-dimensional dynamical closure: $N_{s,t}$ still contains the full residual evolution. If the initial current Gram has rank one, whitening is unnecessary. A real linear combination of the two original generators then annihilates $e$; strong commutation makes it vanish on the joint cyclic sector generated by $e$, giving an exact clock relation there. Rank zero means that the packet is conserved by both flows.

The second-generator statements (15)–(19) are exact in finite volume and on a common smooth core. Their thermodynamic use requires the indicated currents and acceleration vectors to lie in the relevant graph or quadratic-form limits. The fixed-$a$ current formula supplies the first mixed derivative on spin packets; these identities do not supply a bound uniform in $a$, $\delta$, or the acceleration norms. The bounded joint-spectral formulas (6)–(10) do not require this extra second-generator passage.

## Averaged comparison target

All scalar identities can be integrated against the nonnegative momentum tests used in [the averaged resolvent criterion](resolvent-criterion.md). Equivalently, realize that weighted momentum integral as one direct-integral vector and apply (6) or (14) there. Pointwise convergence at a single momentum is unnecessary.

For the critical comparison (4), the weakest exact target supplied here is the vanishing of the momentum-averaged signed pairing in (6). The common-filter current norm (8), or the mean-flow Schur remainder (14), is a stronger sufficient target. The local Ward identity (3) and the finite-rank reductions constrain these quantities and their possible approximations. No estimate proving their vanishing through the singular fundamental-spin boundary is obtained in this note, and no KPZ profile is inferred solely from commutation.
