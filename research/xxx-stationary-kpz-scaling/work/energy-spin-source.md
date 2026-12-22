# A bounded energy-spin source and its cross-flow defect

Date: 2026-11-01. Status: exact source Gram, physical-spin contact, and actual cross-flow product identity, not independently reviewed. No numerical computation was performed.

A centered bond energy multiplied by the sum of its two endpoint spins gives a bounded vector source. Its nonlinear correction is white across bonds, its long-wave physical-spin fraction is \(2/3\), and it has an explicit component outside the entire transported-\(W\) source span. The proved chiral filter preserves its physical contact.

Scalar cross-flow smoothing regularizes one part of its Ishimori derivative with norm \(O(\sqrt\eta)\). The remaining part is an exact vector product commutator involving exterior bond currents. Its \(L^2\) norm is not supplied by scalar spectral isotropy. The construction therefore gives a concrete additional source and a precise domain-lift target, rather than a completed slow vector mode.

The read-only [current-spectrum attempt](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/linear-current-gauge.md), adopted through [the input guide](../input/README.md), already proves the finite-cylinder domain obstruction and the optimum of deterministic linear current gauges. Those results are used as prior information. The calculation here concerns a nonlinear energy-spin source and the extra term created by averaging it along the other actual commuting flow.

## Bounded bond source

Let

\[
u_j=\frac{1+n_j\cdot n_{j+1}}2,\qquad
e_j=-\log u_j,\qquad h_j=e_j-1,
\qquad S_j=n_j+n_{j+1}.
\tag{1}
\]

In the iid uniform state, \(u_j\) is uniform on \([0,1]\), while \(e_j\) is exponential with mean one. Define

\[
\boxed{E_j=-S_jh_j.}
\tag{2}
\]

This vector is bounded despite the unbounded energy:

\[
|E_j|=2\sqrt{u_j}\,|-\log u_j-1|\leq2.
\tag{3}
\]

For \(e\leq1\) the bound is immediate. For \(e\geq1\), the maximum of
\(2e^{-e/2}(e-1)\) occurs at \(e=3\) and is less than two.

The elementary moments needed below are

\[
\mathbb Eh=0,\qquad \mathbb Eh^2=1,\qquad
\mathbb E[uh]=-\frac14,\qquad
\mathbb E[uh^2]=\frac14.
\tag{4}
\]

In particular, for two independent sphere spins \(a,b\), with
\(h=-\log[(1+a\cdot b)/2]-1\),

\[
\mathbb E[a h\mid b]=-\frac b2,\qquad
\mathbb E[h\mid b]=0.
\tag{5}
\]

Let \(P_1\) be the physical one-spin projection. Equation (5) gives

\[
\boxed{P_1E_j=\frac{n_j+n_{j+1}}2.}
\tag{6}
\]

The simpler source \(n_jh_j\) has projection \(-n_{j+1}/2\). Using both endpoints in (2) improves the packet contact and cancels the internal antipodal factor in its norm.

## Exact spatial Gram

The full vector covariance is

\[
\boxed{
\mathbb E[E_j\cdot E_\ell]
=\delta_{j\ell}
+\frac14\bigl(\delta_{\ell,j-1}+\delta_{\ell,j+1}\bigr).
}
\tag{7}
\]

At equal sites, \(|S_j|^2=4u_j\), so (4) gives
\(\mathbb E|E_j|^2=1\). On adjacent bonds, condition on their shared spin. The two remaining endpoint spins are independent, and (5) makes each conditional source mean one half of the shared spin. The covariance is therefore \(1/4\). Disjoint bonds are independent and each vector has mean zero.

Define the orthogonal correction

\[
R_j=E_j-\frac{n_j+n_{j+1}}2.
\]

It has zero conditional mean after integrating either endpoint spin. Consequently

\[
\boxed{
P_1R_j=0,\qquad
\mathbb E[R_j\cdot R_\ell]=\frac12\delta_{j\ell}.
}
\tag{8}
\]

For any square-summable complex packet \(f\), put
\[
E_f=\sum_jf_jE_j,\qquad
g_j=\frac{f_j+f_{j-1}}2,\qquad
N_g=\sum_jg_jn_j.
\]
Then

\[
\boxed{
P_1E_f=N_g,\qquad
\|E_f\|_2^2=\|g\|_{\ell^2}^2+\frac12\|f\|_{\ell^2}^2.
}
\tag{9}
\]

These are vector norms; each fixed Cartesian component has one third of the displayed squared norm. In a Fourier fiber the full Gram is
\(1+\tfrac12\cos k\), while the physical one-spin part has Gram
\(\cos^2(k/2)\).

For \(f_{\delta,j}=\delta f(\delta^2j)\), with a nonzero Schwartz profile,
\(\|g_\delta-f_\delta\|_{\ell^2}=O(\delta^2)\). Thus the physical-spin fraction of the source packet tends to

\[
\boxed{
\frac{\|P_1E_{f_\delta}\|_2^2}{\|E_{f_\delta}\|_2^2}
\longrightarrow\frac23.
}
\tag{10}
\]

If an exact one-spin packet rather than its adjacent average is desired, the averaging multiplier can be inverted on a fixed Fourier neighborhood of zero. No inversion near the zero at \(k=\pi\) is needed for long-wave packets.

## A component beyond the transported source span

The source (2) is not another deterministic linear filter of the compensated \(W\) fields. A direct test detects an additional sector. Let

\[
H_j=n_{j+1}P_3(n_j\cdot n_{j+1}),
\tag{11}
\]

where \(P_3\) is the degree-three Legendre polynomial. This is a reverse martingale difference at \(j\), with fresh-spin harmonic degree three. Every \(W_j(\lambda,\zeta)\) has fresh-spin degree at most two. Sources \(W_\ell\) at a different anchor are orthogonal to \(H_j\) by conditional expectation. Thus \(H_j\) is orthogonal to the entire closed span of translated \(W\) fields, at all deterministic labels and regulators.

For \(\ell\geq1\), elementary integration gives
\[
\frac12\int_{-1}^1
\left[-\log\frac{1+c}2-1\right]P_\ell(c)\,dc
=\frac{(-1)^\ell}{\ell(\ell+1)}.
\]
Using \(cP_3=(4P_4+3P_2)/7\), one obtains
\[
\frac12\int_{-1}^1(1+c)
\left[-\log\frac{1+c}2-1\right]P_3(c)\,dc
=\frac1{60}.
\]
Therefore

\[
\boxed{
\langle E_j,H_j\rangle=-\frac1{60},\qquad
\|H_j\|_2^2=\frac17.
}
\tag{12}
\]

The squared norm of the part of \(E_j\) outside that transported-source span is at least \(7/3600\). This is a static Hilbert-space statement. It does not assign a slow temporal spectrum to the new component.

## Chiral filtering preserves the physical contact

Let \(\mathsf A,\mathsf B\) be the actual commuting Ishimori and chiral generators, with common clock \(\kappa\), and put

\[
Q_\eta=\eta(\eta-\mathsf B)^{-1},\qquad \eta>0.
\tag{13}
\]

The [commuting-flow current gauge](commuting-flow-current-gauge.md) proves for the physical packet \(N_{g_\delta}\)

\[
d_{\delta,\eta}:=
\|(I-Q_\eta)N_{g_\delta}\|_2^2
\leq C_f\frac{\kappa\delta^2}{\eta}
\sqrt{\log(e+\kappa/\eta)}.
\tag{14}
\]

Since \(\|E_{f_\delta}\|_2\) is uniformly bounded, moving the filter to the physical packet gives

\[
\boxed{
\left|
\langle N_{g_\delta},Q_\eta E_{f_\delta}\rangle
-\|N_{g_\delta}\|_2^2
\right|
\leq\sqrt{d_{\delta,\eta}}\,
\|E_{f_\delta}\|_2.
}
\tag{15}
\]

Also \(\|Q_\eta E_{f_\delta}\|_2\leq\|E_{f_\delta}\|_2\). Thus any width satisfying
\[
\frac{\delta^2}{\eta_\delta}
\sqrt{\log(e+\kappa/\eta_\delta)}\longrightarrow0
\]
retains an order-one physical contact in this bounded nonlinear source family. Equation (15) uses the actual chiral group and requires no factorization of energy and spin dynamics.

## The scalar-smoothed term

The centered energy \(h_j\) is globally rotation invariant and fixed by the spatial twist. The [twist-invariant spectral theorem](twist-invariant-spectrum.md) supplies a finite first radial moment \(C_h\) and the actual estimate

\[
\boxed{
\|Q_\eta\mathsf Ah_j\|_2^2
\leq C_h\eta.
}
\tag{16}
\]

Since \(|S_j|\leq2\),

\[
\boxed{
\|S_jQ_\eta\mathsf Ah_j\|_2
\leq2\sqrt{C_h\eta}.
}
\tag{17}
\]

This is a genuine \(O(\sqrt\eta)\) gain for one vector-valued term. It does not yet estimate the derivative of the filtered source \(Q_\eta(S_jh_j)\).

## Exact vector product defect

Use right-bond currents

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}}.
\]

The two endpoint sums obey

\[
\boxed{
\mathsf AS_j=\kappa(g_{j+1}-g_{j-1}),\qquad
\mathsf BS_j=\kappa(a_{j-1}-a_{j+1}).
}
\tag{18}
\]

The internal bond cancels in both equations. Let \(M_{S_j}\) denote multiplication by the bounded vector \(S_j\). Product differentiation and the commutation of the two actual flows give the safe identity

\[
\boxed{
\mathsf A Q_\eta(S_jh_j)
=S_jQ_\eta\mathsf Ah_j+\mathcal D_{j,\eta},
}
\tag{19}
\]

\[
\boxed{
\mathcal D_{j,\eta}
=Q_\eta[(\mathsf AS_j)h_j]
+[Q_\eta,M_{S_j}]\,\mathsf Ah_j.
}
\tag{20}
\]

All terms are defined in \(L^q\), \(1<q<2\). The energy derivative belongs to these spaces, and products of the exterior currents with \(h_j\) have finite \(q\)-moments by conditioning on the shared endpoint and using the independent fresh spin. Stationary path integration then justifies the product derivative and the generator-domain statement in \(L^q\).

Equation (17) controls the first term in (19). Consequently

\[
\boxed{
Q_\eta(S_jh_j)\in D(\mathsf A_{L^2})
\quad\Longleftrightarrow\quad
\mathcal D_{j,\eta}\in L^2.
}
\tag{21}
\]

Indeed the filtered source is in \(L^2\) and in the \(L^q\) generator domain. If its \(L^q\) derivative is in \(L^2\), the integrated group identity has an \(L^2\) right side, and strong continuity gives the \(L^2\) derivative. The converse is immediate. Thus (20) isolates the precise additional domain estimate needed by this source.

For a finite packet, or a summable packet at fixed \(\delta\), the same identity holds after summing its translates. The first term is then in \(L^2\) by the triangle inequality. A useful hydrodynamic bound needs its spatial Gram as well: scalar isotropy controls \(Q_\eta\mathsf A\sum_jf_jh_j\), whereas the random vector multipliers \(S_j\) in \(\sum_jf_jS_jQ_\eta\mathsf Ah_j\) cannot be pulled outside that estimate.

## The unresolved bilinear term is not an ordinary \(L^1\) product

Formally, the resolvent commutator in (20) is

\[
[Q_\eta,M_{S_j}]\mathsf Ah_j
=\eta(\eta-\mathsf B)^{-1}
\left[(\mathsf BS_j)(\eta-\mathsf B)^{-1}\mathsf Ah_j\right].
\tag{22}
\]

This display needs a regularized interpretation. The current \(\mathsf BS_j\) is in weak \(L^2\), while scalar smoothing only puts
\((\eta-\mathsf B)^{-1}\mathsf Ah_j\) in \(L^2\). These two facts alone do not put their product in \(L^1\).

One rigorous meaning is obtained by joint Gaussian time smoothing. Set
\[
h_j^{(\epsilon)}
=e^{-\epsilon(H_A^2+H_B^2)}h_j,
\qquad \mathsf A=iH_A,\quad\mathsf B=iH_B.
\]
The Gaussian average contracts every \(L^p\), and its time derivatives have every finite \(L^p\) norm because \(h_j\) does. The product on the right of (22), with \(h_j^{(\epsilon)}\), is therefore in some \(L^p\), \(p>1\), and the ordinary resolvent product rule proves the identity. As \(\epsilon\downarrow0\), its left side converges in \(L^q\) to the commutator in (20), since
\(\mathsf Ah_j^{(\epsilon)}\to\mathsf Ah_j\) there. This defines the limit of the Abel images on the right. It does not prove convergence or integrability of the unaveraged bilinear products.

The unsolved term therefore involves the actual exterior spin motion and its correlation with the scalar energy response. Replacing it by a product of separately averaged factors would discard exactly the temporal-frame information absent from the scalar isotropy theorem.

## Positive exterior-force coefficient

The special endpoint sum in (2) removes an additional internal singularity, but does not remove its exterior force. This can be quantified without repeating the prior finite-cylinder obstruction.

Write \(a=n_j\), \(b=n_{j+1}\), \(p=n_{j-1}\), \(c=a\cdot b\), and
\[
G=\frac{p\times a}{1+p\cdot a},\qquad d=1+c.
\]
For \(F_j=S_jh_j=-E_j\), the reverse martingale component of its derivative at the fresh site \(j-1\) is

\[
\boxed{
\mathsf D_{j-1}\mathsf AF_j
=-\kappa\left[h_jG-\frac{(a+b)(G\cdot b)}d\right].
}
\tag{23}
\]

Condition on \(a,b\). The fresh current has uniform tangent azimuth. Since \(|a+b|^2=2d\),
\[
\mathbb E_{\rm azimuth}
\left|h_jG-\frac{(a+b)(G\cdot b)}d\right|^2
=|G|^2\left[h_j^2+(1-h_j)(1-c)\right].
\]
The average of the bracket over \(u=(1+c)/2\) is \(3/2\), by (4). If
\(u_-=(1+p\cdot a)/2\), the exact cutoff energy is therefore

\[
\boxed{
\mathbb E\!\left[
\mathbf1_{\{u_-\geq\epsilon\}}
|\mathsf D_{j-1}\mathsf AF_j|^2
\right]
=\frac{3\kappa^2}{2}
\left[\log(1/\epsilon)-1+\epsilon\right].
}
\tag{24}
\]

For one fixed Cartesian component the coefficient is divided by three. In contrast, differentiating the one-endpoint source \(n_jh_j\) produces a coefficient
\[
h_j^2+\frac{1-u_j}{2u_j},
\]
whose average over the internal bond diverges as well. The symmetric source avoids that second logarithm. Equation (24) still leaves a genuine exterior singularity, consistent with the need for the nonlocal temporal correction (20).

## A block-magnetization alternative

Multiplication by a vector conserved under both flows would eliminate both terms in (20), leaving only the scalar-smoothed derivative. A finite block magnetization is not conserved; its derivatives are exterior currents as in (18).

Its static cost is explicit. Let \(I\) contain the two endpoints of bond \(j\), let \(|I|=N\geq2\), and put
\[
M_I=\sum_{r\in I}n_r,\qquad Z_{I,j}=M_Ih_j.
\]
Independence of the other \(N-2\) spins and (4)–(5) give

\[
\boxed{
\|Z_{I,j}\|_2^2=N-1,\qquad
P_1Z_{I,j}=-\frac{n_j+n_{j+1}}2.
}
\tag{25}
\]

Thus the fraction of its variance in the physical one-spin subspace is
\[
\frac1{2(N-1)}.
\]
Making this block large while keeping one local energy factor loses the local source capacity. This is a restriction on this specific block construction, not on optimized sums of energy-spin blocks or on all nonlocal vector observables.

## Remaining estimate

The bounded source (2) supplies a controlled physical packet and introduces genuine complementary angular content. The actual chiral filter preserves its contact in the window (14)–(15). Scalar isotropy supplies the gain (17), but the vector defect (20) and its spatial covariance remain uncontrolled.

The [complete scalar-filter capacity](scalar-cross-flow-capacity.md) shows why a small scalar-smoothed derivative alone is not a source-preserving lift: its Abel-filtered scalar contact can vanish. Here the preserved contact is instead with the slowly filtered physical spin packet, as proved in (15). That distinction repairs the source bookkeeping, while leaving the additional vector derivative in (20) as a separate requirement.

A successful lift through this route must estimate that defect under the actual joint flow, including the regularized bilinear term (22). Neither the scalar radial spectral theorem nor the exact static source Gram supplies this missing vector response. The stationary KPZ profile remains unresolved.
