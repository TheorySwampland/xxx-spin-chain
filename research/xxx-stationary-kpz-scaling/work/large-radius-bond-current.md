# A large-radius contraction for a truncated bond current

Date: 2026-11-01. Status: exact bond transformation and quantitative lattice-susceptibility estimate, not independently reviewed. No numerical computation was performed.

A zero-rapidity Bäcklund transformation with large carrier radius acts on a singular bond current as a common half-turn plus a relative error of order the inverse radius. The error remains relative to the current even at an arbitrarily nearly antipodal bond. For a conditionally centered smooth cutoff of the drift-subtracted chiral current, this gives a uniform contraction in lattice susceptibility. The complete remote spatial tail is included through an exact rank-one propagation formula.

This is a statement about a local cutoff current in the iid spin chain. It is not yet an estimate for the normalized finite-radius current in physical Gaussian-noise susceptibility, nor a contraction theorem for arbitrary iterated correctors. Those identifications remain necessary before using the result to exchange the chiral Euler limits.

## Local map and bond denominator

Write $\mathcal T_R$ for the zero-rapidity positive-label map of radius $R\geq3$ on the unit-radius cut chain. Let $M_j$ be its future carrier, and let $n'_j$ denote its output spins. The exact companion and vector exchange from [the hierarchy construction](twist-hierarchy.md) are

\[
M_j=\frac{2(R+n_j\cdot M_{j+1})n_j+(R^2-1)M_{j+1}}
{1+R^2+2R n_j\cdot M_{j+1}},
\qquad
n'_j=n_j+R(M_{j+1}-M_j).
\tag{1}
\]

Put

\[
A_j=I+R M_j\cdot\sigma,
\qquad
D_j=1+R^2+2R n_j\cdot M_{j+1},
\qquad
d_{j+1}=1+n_j\cdot n_{j+1}.
\]

The rank-one value of the Darboux identity gives

\[
P_{n'_j}A_j=A_{j+1}P_{n_j},
\qquad P_n=(I+n\cdot\sigma)/2.
\tag{2}
\]

If $v_j$ is a unit spinor for $n_j$, unit spinors for the output can consequently be chosen so that

\[
w_j=\frac{A_{j+1}v_j}{\sqrt{D_j}}
=\sqrt{D_j}\,A_j^{-1}v_j.
\]

The two expressions use the same phase. Taking the overlap of the first expression at $j$ and the second at $j+1$ proves the exact bond law

\[
\boxed{
d'_{j+1}=d_{j+1}\frac{D_{j+1}}{D_j}.
}
\tag{3}
\]

Every $D_j$ lies between $(R-1)^2$ and $(R+1)^2$. Thus

\[
\left(\frac{R-1}{R+1}\right)^2
\leq\frac{d'_{j+1}}{d_{j+1}}
\leq\left(\frac{R+1}{R-1}\right)^2,
\qquad
\left|\frac{d'_{j+1}}{d_{j+1}}-1\right|\leq\frac CR.
\tag{4}
\]

These bounds are uniform down to every positive bond denominator. They do not estimate a small denominator by an additive error.

## Exact transformation of the two bond currents

For the bond $(n_j,n_{j+1})$, set

\[
Q=\frac{n_j+n_{j+1}}{d_{j+1}},
\qquad
g=\frac{n_j\times n_{j+1}}{d_{j+1}},
\qquad
m=M_{j+1},
\qquad O_m=2mm^{\mathsf T}-I.
\]

The complex spinor matrix element is $h=Q-ig$. Equation (2) shows that its transformed version is obtained from

\[
\frac{\langle v_j,A_{j+1}\boldsymbol\sigma A_{j+1}^{-1}v_{j+1}\rangle}
{\langle v_j,v_{j+1}\rangle}.
\]

Using $(m\cdot\sigma)^2=I$ yields

\[
\boxed{
\begin{aligned}
Q'&=O_mQ-\frac{2}{R^2-1}(I-mm^{\mathsf T})Q
+\frac{2R}{R^2-1}m\times g,\\
g'&=O_mg-\frac{2}{R^2-1}(I-mm^{\mathsf T})g
-\frac{2R}{R^2-1}m\times Q.
\end{aligned}
}
\tag{5}
\]

In particular $|g|\leq|Q|$ gives

\[
|Q'-O_mQ|+|g'-O_mg|\leq\frac C R|Q|.
\tag{6}
\]

The shared-cut carrier in (5) need not be independent of the bond. There is a useful independent replacement. From (1), with $x=n_j\cdot M_{j+1}$,

\[
|M_j-M_{j+1}|^2
=\frac{4(1-x^2)}{1+R^2+2Rx}
\leq\frac4{(R-1)^2}.
\tag{7}
\]

Consequently (6) remains true, with a changed constant, after replacing $m$ by $M_{j+2}$. The [sequential Burke factorization](sequential-carrier-reconstruction.md) makes this latter carrier uniform and independent of $(n_j,n_{j+1})$.

The individual output spins also satisfy

\[
|n'_j-O_{M_{j+2}}n_j|
+|n'_{j+1}-O_{M_{j+2}}n_{j+1}|\leq\frac C R.
\tag{8}
\]

For the second spin this follows directly from (1); for the first use (7) to change its carrier to the same future carrier. Thus the singular current and its bounded endpoint correction have a common independent rotation to the required precision.

## A conditionally centered local cutoff

For independent uniform spins $p,q$, define the drift-subtracted current

\[
r(p,q)=\frac{p+q}{1+p\cdot q}-p-q.
\]

The [chiral-current identity](chiral-euler-source.md) gives

\[
\mathbb E[r\mid p]=\mathbb E[r\mid q]=0,
\qquad
|r|^2=\frac2d-4+2d,
\quad d=1+p\cdot q.
\tag{9}
\]

Fix a smooth cutoff $\chi$ equal to one on $[0,1]$ and zero on $[2,\infty)$, with $0\leq\chi\leq1$. For $K\geq2$, rotational covariance and exchange symmetry define a scalar $a_K$ by

\[
\mathbb E[\chi(|r|/K)r\mid p]=a_Kp,
\qquad
\mathbb E[\chi(|r|/K)r\mid q]=a_Kq.
\]

Set

\[
\boxed{
F_K(p,q)=\chi(|r(p,q)|/K)r(p,q)-a_K(p+q).
}
\tag{10}
\]

Then each endpoint conditional mean is zero. Since $r\cdot p=1-d$, the discarded part of the bounded scalar $1-d$ is supported where $d=O(K^{-2})$; hence $|a_K|\leq CK^{-2}$. The current tail and (9) give

\[
\sup_{K\geq2}\mathbb E|F_K|\leq C,
\qquad
v_K:=\mathbb E|F_K|^2=2\log K+O(1).
\tag{11}
\]

The same first-moment bound holds after conditioning on either fixed endpoint, uniformly in that endpoint. All vector components are included in $v_K$; one component has variance $v_K/3$.

For the bond at zero write $F_{K,0}=F_K(n_0,n_1)$. With $m=M_2$, equations (6)–(8), smoothness of the radial cutoff, and $|Q|\leq C(1+|r|)$ imply

\[
\boxed{
\mathcal T_R F_{K,0}=O_mF_{K,0}+E_{R,K},
\qquad
\|E_{R,K}\|_1\leq\frac C R,
\qquad
\|E_{R,K}\|_2\leq\frac C R\sqrt{1+\log K}.
}
\tag{12}
\]

Here and below $\mathcal T_R$ also denotes its Koopman action. To check the cutoff estimate pointwise, the raw residual difference is at most $C(1+|r|)/R$. The radial cutoff map has a derivative bounded independently of $K$. For $R$ above a fixed absolute constant, both cutoffs vanish whenever $|r|>C_0K$, so its squared error only integrates the truncated second moment. The remaining compact range $3\leq R\leq R_0$ obeys (12), with enlarged constants, by the two marginal cutoff norms. The centering term contributes at most $C|a_K|/R$ in the large-$R$ range.

Independence of $m$ and the input bond, together with $\mathbb EO_m=-I/3$, now gives the contact estimate

\[
\boxed{
\left|\mathbb E[F_{K,0}\cdot\mathcal T_RF_{K,0}]
+\frac13v_K\right|
\leq\frac C R(1+\log K).
}
\tag{13}
\]

The remote terms below are needed before interpreting this as a susceptibility estimate.

## Exact remote propagation

For clarity suppress $K$ in the next formulas. The local refactorization preserves the product law:

\[
(n_0,n_1,M_2)\quad\longmapsto\quad(n'_0,n'_1,M_0)
\]

has three independent uniform marginals on either side. Rotational covariance therefore gives a scalar source coefficient $\alpha_R$ with

\[
\mathbb E[\mathcal T_RF_0\mid M_2=m]=\alpha_Rm.
\]

Define also the detector coefficient

\[
\beta_R=\mathbb E[F_0\cdot M_0].
\tag{14}
\]

Both have the uniform bound

\[
\boxed{|\alpha_R|+|\beta_R|\leq C R^{-2}.}
\tag{15}
\]

Here is the cancellation retaining the complete dependence on the exterior carrier. Summing the two exchanges in (1) gives

\[
n'_0+n'_1=n_0+n_1+R(M_2-M_0).
\tag{16}
\]

Endpoint centering gives $\mathbb E[F_0\cdot(n_0+n_1)]=0$ and its output counterpart. Independence of $M_0$ from the output block and of $M_2$ from the input block then gives

\[
R\alpha_R=-\mathbb E[(\mathcal T_RF_0)\cdot(n_0+n_1)],
\qquad
R\beta_R=-\mathbb E[F_0\cdot(n'_0+n'_1)].
\tag{17}
\]

In the first identity substitute (12); in the second substitute (8). The leading term in each vanishes after averaging the independent $O_{M_2}$ and using endpoint centering. The errors are $O(R^{-1})$ by the uniform first moment in (11)–(12), proving (15).

The carrier's backward one-step conditional mean is

\[
\mathbb E[M_j\mid M_{j+1}]=\kappa_RM_{j+1},
\qquad
1-\kappa_R=\int_{-1}^1
\frac{1-x^2}{1+R^2+2Rx}\,dx.
\tag{18}
\]

Equation (1) proves this by direct averaging of $x=n_j\cdot M_{j+1}$. For $R\geq3$, $0<\kappa_R<1$, and

\[
\frac4{3(R+1)^2}\leq1-\kappa_R
\leq\frac4{3(R-1)^2}.
\tag{19}
\]

For every integer $k\geq2$, integrate the source's two input spins first and then propagate the carrier through the independent gap. This gives the exact tail

\[
\boxed{
\mathbb E[F_k\cdot\mathcal T_RF_0]
=\alpha_R\beta_R\kappa_R^{k-2}.
}
\tag{20}
\]

Thus the entire remote sum is $\alpha_R\beta_R/(1-\kappa_R)$, whose absolute value is at most $CR^{-2}$. Keeping this sum is essential: a long correlation length of order $R^2$ remains, although the two endpoint coefficients suppress its total weight here.

Every term with $k\leq-1$ vanishes. For $k=-1$, condition the original $F_{-1}$ on its shared endpoint $n_0$; for more negative $k$ independence suffices. There is one remaining adjacent term, $k=1$. Conditional on the future cut data, $n'_1$ is fixed and the distribution of $n'_0$ has sphere density

\[
w_R(u;m)=\frac{(R^2-1)^2}{(R^2+1-2R m\cdot u)^2},
\qquad m=M_1,
\qquad
\|w_R-1\|_\infty\leq\frac C R.
\tag{21}
\]

This is the projective pushforward of uniform $n_0$ by $I+Rm\cdot\sigma$. Endpoint centering and the conditional first-moment bound in (11) therefore make $|\mathbb E[\mathcal T_RF_0\mid\text{future after }n_0]|\leq C/R$. Multiplying by $F_1$ gives

\[
\left|\mathbb E[F_1\cdot\mathcal T_RF_0]\right|\leq\frac C R.
\tag{22}
\]

## Quantitative lattice-susceptibility contraction

For the fields in this note define

\[
(X,Y)_{\mathrm{lat}}=\sum_{k\in\mathbb Z}
\mathbb E[X_0\cdot Y_k].
\tag{23}
\]

All needed mixed sums converge absolutely by (20)–(22). The original $F_k$ have zero covariance at every distinct pair of bonds, including adjacent bonds, by the endpoint conditional cancellation. Hence $\|F_K\|_{\mathrm{lat}}^2=v_K$. Measure preservation and commutation with index shifts give the same norm for $\mathcal T_RF_K$.

The exact mixed susceptibility is

\[
\boxed{
(F_K,\mathcal T_RF_K)_{\mathrm{lat}}
=\mathbb E[F_{K,0}\cdot\mathcal T_RF_{K,0}]
+\mathbb E[F_{K,1}\cdot\mathcal T_RF_{K,0}]
+\frac{\alpha_R\beta_R}{1-\kappa_R}.
}
\tag{24}
\]

Combining (13), (15), (19), and (22) proves

\[
\boxed{
\left|(F_K,\mathcal T_RF_K)_{\mathrm{lat}}+\frac13v_K\right|
\leq\frac C R(1+\log K).
}
\tag{25}
\]

Finally set $\mathcal M_R=(I+\mathcal T_R)/2$. Polarization gives

\[
\boxed{
\left|\|\mathcal M_RF_K\|_{\mathrm{lat}}^2-\frac13v_K\right|
\leq\frac C R(1+\log K).
}
\tag{26}
\]

Since $v_K$ is comparable to $1+\log K$ for $K\geq2$, one may choose a fixed sufficiently large $R_0$, independent of $K$, so that

\[
\boxed{
\|\mathcal M_RF_K\|_{\mathrm{lat}}^2
\leq\frac5{12}\|F_K\|_{\mathrm{lat}}^2,
\qquad R\geq R_0,quad K\geq2.
}
\tag{27}
\]

This is a genuine one-step contraction with a bound uniform in the singular-current cutoff. The susceptibility is along the sequential spin index. It must not be identified without proof with the physical-space Gaussian-noise susceptibility used by the [continuum carrier Euler theorem](continuum-carrier-drift.md).

## The coalescing current retains a uniform rotation error

There is also a direct bound for the actual coalescing-carrier current, before any local cutoff or conditional approximation. Put $\eta=1+\epsilon$, $0<\epsilon\leq1/2$, and at one cut write

\[
n=N_{1,0}(W),\qquad M=N_{\eta,0}(W),\qquad
h_\epsilon=\frac{\eta(M-\eta n)}\epsilon.
\tag{28}
\]

This current differs from the uncentered quotient in [the radial-step note](radial-step-discretization.md) by an explicit bounded one-spin term. For a separate auxiliary radius $S\geq4$, let $m=N_{S,0}(W)$. The same-input companion map in [the refactorization note](orientation-refactorization.md) gives, for a lower carrier of radius $a$ and direction $v$,

\[
\mathcal T_SN_{a,0}=\mathcal F(a/S,N_{a,0},m),
\qquad
\mathcal F(r,v,m)=
\frac{(r^2-1)v+2(v\cdot m-r)m}{1+r^2-2r v\cdot m}.
\tag{29}
\]

For $|r|\leq1/2$ this is smooth in all variables, uniformly on the two spheres. Its expansion is

\[
\mathcal F(r,v,m)=O_mv+r\mathcal K(v,m)+r^2\mathcal L(r,v,m),
\]

\[
\mathcal K(v,m)=-2(v\cdot m)v+
[4(v\cdot m)^2-2]m,
\tag{30}
\]

where $\mathcal L$ and its first derivatives are uniformly bounded. In the difference defining $h_\epsilon$, the two terms linear in $S^{-1}$ have the same coefficient $\eta^2/S$. Their remaining difference is proportional to $\mathcal K(M,m)-\mathcal K(n,m)$. The second-order terms likewise differ by at most $CS^{-2}(\epsilon+|M-n|)$ before division by $\epsilon$. Since

\[
\frac{|M-n|}\epsilon\leq1+\frac{|h_\epsilon|}\eta,
\]

one obtains the pointwise estimate

\[
\boxed{
|\mathcal T_Sh_\epsilon-O_mh_\epsilon|
\leq\frac C S(1+|h_\epsilon|).
}
\tag{31}
\]

The constant is independent of the coalescing displacement $\epsilon$. In particular there is no factor $\epsilon^{-1}$ in the rotation error. The cancellation uses the coefficient $\eta^2$ of the unit-radius spin in (28).

For $m_L=N_{S,0}(T^LW)$, where $T=\mathcal T_{1,0}$, (7) gives $|m-m_L|\leq2L/(S-1)$. Hence, for any $p\geq1$ for which the current has a finite $p$th moment,

\[
\boxed{
\|\mathcal T_Sh_\epsilon-O_{m_L}h_\epsilon\|_p
\leq\frac{C(1+L)}S(1+\|h_\epsilon\|_p).
}
\tag{32}
\]

Let $F_{\epsilon,L}=\mathbb E[h_\epsilon\mid n_0,\ldots,n_{L-1}]$ and $\delta_{p,\epsilon,L}=\|h_\epsilon-F_{\epsilon,L}\|_p$. Isometry of $\mathcal T_S$ and the orthogonality of $O_{m_L}$ imply

\[
\boxed{
\|\mathcal T_SF_{\epsilon,L}-O_{m_L}F_{\epsilon,L}\|_p
\leq2\delta_{p,\epsilon,L}
+\frac{C(1+L)}S(1+\|h_\epsilon\|_p).
}
\tag{33}
\]

Now $m_L$ is independent of the retained input block. Equations (31)–(33) therefore provide an ordinary-probability-space rotation bound for the actual finite-displacement current and its finite-range conditional approximation. They do not by themselves sum its spatial covariance or control iterated correctors.

The exact finite-step current is quasilocal and has a different regulator from (10). Neither its matching to (10) in susceptibility nor a uniform extension of (27) to repeated transformed residuals has been established here. The ordinary rotation estimate (33) does not supply those missing covariance bounds automatically. These results improve the available large-radius mechanism but do not yet supply the required shrinking-radius discrete Euler theorem.
