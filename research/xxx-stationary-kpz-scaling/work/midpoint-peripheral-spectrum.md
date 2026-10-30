# Uniform midpoint-current coercivity of the transfer-charge family

Date: 2026-10-29. Status: analytic consequence of the endpoint identities and exact shell metric, not independently reviewed. No numerical computation was performed.

## Result

Let \(\mathcal K_N\) be the closed susceptibility span of all real spectral parameters and auxiliary spins \(s=1/2,1,\ldots,N/2\), and put \(\mathcal K=\overline{\bigcup_N\mathcal K_N}\). There is a constant \(d_*>0\), independent of auxiliary-spin cutoff, spectral smearing and charge combination, such that the full midpoint-gauge current obeys

\[
\boxed{
\|j_{\mathrm{mid}}(q)\|^2\geq d_*\|q\|^2
\qquad(q\in\mathcal K).
}
\tag{1}
\]

The proof combines a spectral exclusion at every finite cutoff with [the vanishing operator norm on the full high-spin tail](cross-shell-current-bound.md). It includes arbitrary combinations of different shells and the reflection-odd sector. The same lower bound holds for every real constant affine mixture of left- and right-endpoint gauges of a given combined charge. Thus this endpoint-gauge class does not produce a vanishing current-to-charge norm ratio anywhere in the transfer family. The constant is not optimized. More general density gauges, or conserved directions outside this transfer span, remain outside the theorem.

## Current compression and defect

Let \(\mathcal M\) be either \(\mathcal K_N\) or the closed full transfer-charge span, and let \(P\) project onto \(\mathcal M\). Put

\[
B=-iT^\dagger|_{\mathcal M},\qquad \|B\|\leq\frac1{\sqrt2}.
\]

The transfer endpoint identities in [the full-current calculation](slow-charge-current.md) make \(\mathcal M\) invariant under \(T^\dagger\), and give \(U^\dagger=-T^\dagger\) on \(\mathcal M\). Here and below \(B^\dagger\) is the adjoint within \(\mathcal M\), rather than the unrestricted endpoint-creation map. With \(A=T-U\), one has

\[
A^\dagger|_{\mathcal M}=2iB,
\qquad PA|_{\mathcal M}=-2iB^\dagger.
\]

Since \(j_{\mathrm{mid}}=i(A-A^\dagger)/2\), its projection onto this charge span is

\[
\boxed{Pj_{\mathrm{mid}}(q)=(B+B^\dagger)q.}
\tag{2}
\]

The projection in (2) is onto the specified transfer-charge span; no completeness claim about all conserved operators is required. The endpoint overlap also gives

\[
\|Aq\|^2=\|q\|^2+2\|Bq\|^2+\|P_2q\|^2,
\]

where \(P_2\) projects onto exact span two. Orthogonal decomposition of the current yields

\[
\boxed{
\|(I-P)j_{\mathrm{mid}}(q)\|^2
=\frac14\|q\|^2+\frac12\|Bq\|^2
+\frac14\|P_2q\|^2-\|B^\dagger q\|^2.
}
\tag{3}
\]

This is nonnegative but is not automatically bounded below by a positive multiple of \(\|q\|^2\).

## Necessary condition for a vanishing current

Suppose \(\|q_r\|=1\) and \(D_r=\|j_{\mathrm{mid}}(q_r)\|^2\to0\). Put

\[
h_r=(B+B^\dagger)q_r,
\qquad \|h_r\|\leq\sqrt{D_r}.
\]

Combining (2) and (3), or rearranging the full midpoint Gram, gives the exact identity

\[
D_r=\frac14-\frac12\|Bq_r\|^2
+\frac14\|P_2q_r\|^2
+2\operatorname{Re}(h_r,Bq_r).
\tag{4}
\]

The first two displayed nonnegative terms in (4) are \(1/4-\|Bq_r\|^2/2\) and \(\|P_2q_r\|^2/4\). The last term tends to zero because \(B\) is bounded. Therefore

\[
\|Bq_r\|\longrightarrow\frac1{\sqrt2},
\qquad \|P_2q_r\|\longrightarrow0,
\qquad \|B^\dagger q_r\|\longrightarrow\frac1{\sqrt2}.
\tag{5}
\]

The last limit uses \(B^\dagger q_r=h_r-Bq_r\). Since \(0\leq I/2-BB^\dagger\leq I/2\),

\[
\left\|\left(\frac12I-BB^\dagger\right)q_r\right\|^2
\leq\frac12\left[\frac12-\|B^\dagger q_r\|^2\right]
\longrightarrow0.
\]

Consequently

\[
\boxed{
\left(B^2+\frac12I\right)q_r
=Bh_r+\left(\frac12I-BB^\dagger\right)q_r
\longrightarrow0.
}
\tag{6}
\]

Thus \(-1/2\) must belong to the approximate point spectrum of \(B^2\). At least one of \(i/\sqrt2\) and \(-i/\sqrt2\) must belong to the approximate point spectrum of \(B\): if both factors \(B\mp iI/\sqrt2\) were bounded below, their commuting product would be bounded below as well. In particular, bounded invertibility of both factors is sufficient for strict midpoint-current coercivity on \(\mathcal M\).

This condition concerns the approximate spectrum, not the real eigenvalues of individual transfer charges. A nonnormal operator can have real generating eigenvalues while possessing additional approximate spectrum.

## Finite-cutoff spectral exclusion

Use the orthogonal shell decomposition

\[
\mathcal K_N=\bigoplus_{n=1}^N\mathcal E_n,
\qquad \mathcal E_n=\mathcal K_n\ominus\mathcal K_{n-1}.
\]

The operator \(B\) preserves every \(\mathcal K_n\), so it is triangular in this finite decomposition. Its diagonal compression \(B_n\) is the spectral multiplier

\[
c_a(\lambda)=\frac{\lambda}{\lambda^2+a^2},
\qquad a=\frac{n+1}{2},
\]

in the coefficient-space metric

\[
\|q_g\|^2=\mathrm{const.}\int
|\widehat g(k)|^2w_n(k)\,dk,
\qquad
w_n(k)=e^{-|k|}\frac{D_{n+1}(e^{-|k|})}{D_n(e^{-|k|})}.
\tag{7}
\]

The [shell calculation](shell-current-bound.md#multiplier-estimate) proves

\[
\sqrt{\frac{w_n(k)}{w_n(p)}}
\leq\sqrt{R_n}\,e^{|k-p|/2},\qquad R_n\leq\frac65.
\tag{8}
\]

Take \(z=i/\sqrt2\). The reciprocal multiplier is

\[
r_{a,z}(\lambda)=\frac1{c_a(\lambda)-z}
=\frac{\lambda^2+a^2}{\lambda-z(\lambda^2+a^2)}.
\tag{9}
\]

It is a constant plus a rational function with two simple poles at \(\lambda=iy_\pm\), where

\[
y_\pm=-\frac1{\sqrt2}\pm\sqrt{a^2+\frac12}.
\]

Both poles lie strictly outside the strip \(|\operatorname{Im}\lambda|\leq1/2\). Indeed,

\[
y_+\geq\sqrt{\frac32}-\frac1{\sqrt2}>\frac12,
\qquad |y_-|>y_+.
\]

The Fourier transform of the nonconstant part of (9) is a sum of one-sided exponentials whose decay rates exceed \(1/2\). Equation (8) and the weighted Young inequality therefore make \(r_{a,z}\) a bounded multiplier in (7). Multiplication by \(r_{a,z}\) is the inverse of \(B_n-z\) on smooth coefficient functions and hence on the completed shell. Complex conjugation gives the same conclusion for \(z=-i/\sqrt2\).

Every diagonal block \(B_n-z\) is thus boundedly invertible. A finite triangular operator with boundedly invertible diagonal blocks has a bounded inverse by finite backward substitution. Therefore

\[
\left.B\right|_{\mathcal K_N}\mp\frac{i}{\sqrt2}I
\quad\hbox{are boundedly invertible for every finite }N.
\tag{10}
\]

Equations (6) and (10) prove strict midpoint-current coercivity at every fixed finite cutoff. The argument permits arbitrary real spectral smearing and completion within that cutoff. Finite triangular inversion alone gives no uniform bound as the cutoff increases; the following tail estimate supplies the missing step.

## Inverse on the entire transfer span

Choose an integer \(N\geq8\), and decompose

\[
\mathcal K=\mathcal K_{N-1}\oplus\mathcal H_{\geq N},
\qquad \mathcal H_{\geq N}=\mathcal K\ominus\mathcal K_{N-1}.
\]

The [cross-shell estimate](cross-shell-current-bound.md#tail-schur-estimate) proves

\[
\|B_{\geq N}\|\leq\frac{419}{N},
\qquad B_{\geq N}=P_{\geq N}B|_{\mathcal H_{\geq N}}.
\tag{11}
\]

Fix \(N\) so large that \(419/N<1/\sqrt2\), for example \(N=600\). Invariance of \(\mathcal K_{N-1}\) gives the bounded block operator

\[
B-zI=
\begin{pmatrix}
B_<-zI&E\\
0&B_{\geq N}-zI
\end{pmatrix},
\qquad z=\pm\frac{i}{\sqrt2},
\tag{12}
\]

where \(B_<=B|_{\mathcal K_{N-1}}\) and \(E=P_<B|_{\mathcal H_{\geq N}}\). The lower-cutoff inverse \(R_<=(B_<-zI)^{-1}\) exists by (10). The tail inverse \(R_{\geq N}=(B_{\geq N}-zI)^{-1}\) exists by a norm-convergent Neumann series and satisfies

\[
\|R_{\geq N}\|\leq
\left(\frac1{\sqrt2}-\frac{419}{N}\right)^{-1}.
\]

The exact inverse of (12) is therefore

\[
\boxed{
(B-zI)^{-1}=
\begin{pmatrix}
R_<&-R_<ER_{\geq N}\\
0&R_{\geq N}
\end{pmatrix}.
}
\tag{13}
\]

All entries are bounded. The cutoff is now fixed, so possible growth of the finite-cutoff inverse with \(N\) is irrelevant to the existence of the full inverse. Applying (13) at both signs proves that

\[
\boxed{R=\left(B^2+\frac12I\right)^{-1}\quad\hbox{is bounded on }\mathcal K.}
\tag{14}
\]

If the uniform bound (1) failed, there would be a normalized sequence with midpoint-current norm tending to zero. Equation (6) would then contradict (14). This proves (1) on the entire closed transfer span, including combinations whose low- and high-spin components both remain nonzero.

## Quantitative implication of the inverse

The inverse also gives an explicit functional lower bound, without estimating its possibly large norm. For arbitrary \(q\in\mathcal K\), write

\[
C=\|q\|^2,\qquad D=\|j_{\mathrm{mid}}(q)\|^2,
\qquad h=(B+B^\dagger)q,\qquad S=\frac12I-BB^\dagger.
\]

Equation (3) gives

\[
(q,Sq)=2D-3\|h\|^2-\frac12\|P_2q\|^2
+2\operatorname{Re}(h,B^\dagger q)
\leq2D+\sqrt{2CD}.
\]

Since \(0\leq S\leq I/2\), \(\|h\|\leq\sqrt D\), and \(B^2+I/2=B(B+B^\dagger)+S\),

\[
\boxed{
\left\|\left(B^2+\frac12I\right)q\right\|
\leq\frac{\sqrt D}{\sqrt2}
+\sqrt{D+\frac1{\sqrt2}\sqrt{CD}}.
}
\tag{15}
\]

Let \(M=\|R\|\) and \(d=D/C\) for \(C>0\). Equations (14)–(15) imply

\[
1\leq M\left[\sqrt{\frac d2}
+\sqrt{d+\sqrt{d/2}}\right].
\tag{16}
\]

For example, putting

\[
\gamma=\frac1{\sqrt2}+\sqrt{1+\frac1{\sqrt2}},
\qquad
d_* =\min\left\{1,(\gamma M)^{-4}\right\}>0
\]

is sufficient in (1): for \(d\leq1\), the bracket in (16) is at most \(\gamma d^{1/4}\), while \(d>1\) already implies \(D\geq d_*C\). This estimate is deliberately crude; the theorem requires only positivity of \(d_*\).

## Constant affine endpoint gauge

The midpoint minimizes the full current norm among constant real affine mixtures of the endpoint gauges for every combined charge \(q\in\mathcal K\), not only for each individual transfer eigenvector. To see this, put \(b=T^\dagger q\in\mathcal K\). Then

\[
j_L=i(Tq-b),\qquad j_R=-i(Uq+b),
\]

and invariance of \(\mathcal K\) gives

\[
(Uq,b)=(q,U^\dagger b)=-(q,T^\dagger b)=-(Tq,b).
\]

Since \(\|Tq\|^2=\|Uq\|^2=C/2\), this proves \(\|j_L\|=\|j_R\|\). Consequently, for every real constant \(\theta\),

\[
\boxed{
\|(1-\theta)j_L+\theta j_R\|^2
=\|j_{\mathrm{mid}}\|^2
+\left(\theta-\frac12\right)^2\|j_R-j_L\|^2
\geq d_*\|q\|^2.
}
\tag{17}
\]

The constant \(\theta\) applies to the complete combined charge. Giving different constituent charges different endpoint-mixing parameters is a more general density gauge and is not covered by (17).

## Sharp endpoint norm and scope

A smaller global bound \(\|B\|<1/\sqrt2\) is unavailable. It is already saturated by the fundamental-family derivative. For \(a=1\), the rescaled charge has Gram

\[
(Y_1(\lambda),Y_1(\mu))=\frac{3}{4[1+(\lambda-\mu)^2]}.
\]

At \(\lambda=0\), differentiating \(BY_1(\lambda)=c_1(\lambda)Y_1(\lambda)\) gives

\[
BY_1'(0)=Y_1(0),
\qquad
\|Y_1(0)\|^2=\frac34,
\qquad
\|Y_1'(0)\|^2=\frac32.
\]

Hence \(\|BY_1'(0)\|^2=\|Y_1'(0)\|^2/2\), proving \(\|B\|=1/\sqrt2\). This norm saturation does not create a small midpoint current: \(B^2Y_1'(0)=0\), which is incompatible with (6).

The full inverse (14) resolves the broad-family question in this fixed gauge: cross-shell cancellation cannot turn the entire scalar transfer family into a sequence of slow full midpoint currents. Static contact optimization, arbitrarily fine spectral smearing, and increasing auxiliary spin therefore cannot supply the desired vanishing relative current cost while retaining this density gauge. A successful slow-current construction must change the density gauge, introduce additional dynamical control, or use directions outside the specified transfer span. This obstruction does not itself establish or refute the stationary KPZ two-point limit.
