# Ishimori Euler freezing from a horizontal corrector

Date: 2026-11-01. Status: analytic quantitative theorem for the selected commuting classical flows, not independently reviewed. No numerical computation was performed.

The selected Ishimori flow leaves long spin packets frozen on the Euler time scale. The horizontal label current has exactly zero conserved-spin contact. Its relative large-carrier rotation estimate has the same uniformity as the radial current, so the established full-tail iteration removes its logarithmic susceptibility on a shrinking rapidity sequence. A quantitative horizontal tangent estimate then passes from that discrete sequence to the selected continuous flow.

Use unit clocks and the normalized spin packet

\[
Z_N(f)=\sqrt{\frac3N}\sum_jf(j/N)n_j^z.
\]

For every Schwartz profile and finite $T_0$,

\[
\boxed{
\sup_{|t|\leq T_0}\sup_{s\in\mathbb R}
\|G_A(Nt)G_B(s)Z_N(f)-G_B(s)Z_N(f)\|_2
\leq C_{f,T_0}[\log(e+N)]^{-1/8}
}
\tag{1}
\]

for all sufficiently large $N$. The statement also holds for the full vector packet. It concerns the actual selected stationary groups of [the hierarchy construction](twist-hierarchy.md). It does not determine their longer Ishimori time scale or the stationary KPZ profile.

## Horizontal step and exact current

Let $T=\mathcal T_{1,0}$, so $Tn_j=n_{j+1}$. For $0<h\leq1/2$, put

\[
M_{h,j}=N_{1,h}(T^jW),
\qquad D_{h,j}=\frac{M_{h,j}-n_j}{h},
\qquad U_h=\mathcal T_{1,h}T^{-1},
\qquad \partial=I-T^{-1}.
\]

The exact companion and exchange identities give

\[
\boxed{
M_{h,j}
=\frac{2(1+x)n_j+h^2m+2h\,n_j\times m}{2(1+x)+h^2},
\qquad m=M_{h,j+1},\quad x=n_j\cdot m,
}
\tag{2}
\]

\[
\boxed{U_hn_0-n_0=h\partial D_{h,0}.}
\tag{3}
\]

The current at $h=0$ is $g_j=n_j\times n_{j+1}/(1+n_j\cdot n_{j+1})$, and $An_j=g_j-g_{j-1}$. Thus the centered horizontal step has tangent $+A$ in this convention.

## Exact spatial Gram and zero drift

Define

\[
L_h=\log\frac{4+h^2}{h^2},
\qquad
\boxed{
\kappa_h=\frac{h^2}{2}
\left[-1+\left(1+\frac{h^2}{4}\right)L_h\right].
}
\tag{4}
\]

Averaging (2) over its fresh unit spin gives

\[
\mathbb E[M_{h,j}\mid M_{h,j+1}]=\kappa_hM_{h,j+1},
\qquad
\mathbb E[n_j\cdot M_{h,j}]=1-\kappa_h.
\tag{5}
\]

For example, the first coefficient is

\[
\kappa_h=\frac{h^2}{2}\int_{-1}^1
\frac{1-x}{2(1+x)+h^2}\,dx,
\]

which evaluates to (4). Repeated fresh-spin conditioning therefore yields

\[
\mathbb E[M_{h,j}\cdot M_{h,l}]=\kappa_h^{|j-l|},
\qquad
\mathbb E[n_j\cdot M_{h,l}]
=(1-\kappa_h)\kappa_h^{j-l}\mathbf1_{\{l\leq j\}}.
\tag{6}
\]

Writing $D_h=D_{h,0}$, its full vector covariance and spin contact are

\[
\boxed{
\mathbb E|D_h|^2=\frac{2\kappa_h}{h^2},
\qquad
\mathbb E[D_h\cdot T^rD_h]
=\frac{\kappa_h^{|r|+1}}{h^2}\quad(r\ne0),
\qquad
\sum_j\mathbb E[D_h\cdot n_j]=0.
}
\tag{7}
\]

In particular, for the index susceptibility and its spatial spectral density,

\[
\boxed{
\chi(D_h)=\frac{2\kappa_h}{h^2(1-\kappa_h)}
=2\log(2/h)+O(1),
\qquad
\sup_kK_{D_h}(k)\leq C\log(e/h).
}
\tag{8}
\]

All off-diagonal covariances in (7) are nonnegative, so their sum itself bounds the density. Unlike the radial step, no one-spin drift needs to be subtracted from this current.

## The horizontal tangent rate

Set $g(n,m)=n\times m/(1+n\cdot m)$. Equation (2) gives

\[
D_{h,j}
=\frac{h(m-n)+2n\times m}{2d+h^2},
\qquad n=n_j,\quad m=M_{h,j+1},\quad d=1+n\cdot m.
\]

For independent uniform $n,m$,

\[
D_{h,j}-g(n,m)
=\frac{h(m-n)}{2d+h^2}
-\frac{h^2(n\times m)}{d(2d+h^2)}.
\]

The variable $d$ is uniform on $[0,2]$, and $|n\times m|\leq\sqrt{2d}$. The first term integrates to $O(h\log(e/h))$ and the second to $O(h)$. Hence the regularized quotient differs from $g(n,m)$ in $L^1$ by at most $Ch\log(e/h)$.

The remaining replacement uses the actual coupled future pair. For fixed $m,m'$ with $r=|m-m'|$, the spherical kernel obeys

\[
\int|g(n,m)-g(n,m')|\,d\omega(n)
\leq Cr\log(e/r).
\tag{9}
\]

Its proof is the same cap decomposition used for the tangent kernel in [the radial-step estimate](radial-step-discretization.md): the integral over antipodal caps of radius $O(r)$ is $O(r)$, while the differentiated kernel outside those caps is bounded by $Cr/|n+m|^2$ and integrates to the logarithm.

The [stationary two-carrier law](joint-boundary-spin-law.md), for labels $h+i$ and $i$, gives the exact distance density

\[
\mathbb P(|M_{h,j+1}-n_{j+1}|\in dr)
=\frac{h^2(4+h^2)r}{2(h^2+r^2)^2}\,dr,
\qquad0<r<2.
\tag{10}
\]

It implies $\mathbb E[r\log(e/r)]\leq Ch\log(e/h)$. The fresh spin $n_j$ is independent of this whole future pair. Conditioning on the pair in (9), and combining the two errors, proves

\[
\boxed{
\|D_{h,j}-g_j\|_1\leq Ch\log(e/h),
\qquad \sup_{0<h\leq1/2}\|D_{h,j}\|_1<\infty.
}
\tag{11}
\]

The distance law also gives the weak second-moment tail $\mathbb P(|D_h|>R)\leq C/(1+R^2)$ and $|D_h|\leq2/h$. Consequently, with $H=\log(e/h)$,

\[
\|D_h\|_{2+H^{-1}}\leq C\sqrt H.
\tag{12}
\]

## The same controlled corrector iteration

Here are the horizontal inputs needed to apply the existing iteration; its unchanged contraction and localization proofs are not repeated. For an auxiliary radius $S\geq4$ let $m=N_{S,0}$. The same-input companion relation acts on a carrier $v=N_{1,h}$ through

\[
\mathcal C_{h,v-Sm}v
=\frac{(h^2-|v-Sm|^2)v+2[(v-Sm)\cdot v](v-Sm)
+2h(v-Sm)\times v}{h^2+|v-Sm|^2}.
\]

After subtracting $O_mv$, its derivatives in $h$ and $v$ are bounded by $C/S$, uniformly for $|h|\leq1/2$. The denominator is at least $(S-1)^2$. Subtract the carriers at labels $h+i$ and $i$ before dividing by $h$. This gives the displacement-uniform estimate

\[
\boxed{
|\mathcal T_SD_h-O_mD_h|\leq\frac C S(1+|D_h|).
}
\tag{13}
\]

Equations (8), (12), and (13), together with future measurability and zero spin contact, are precisely the special-source inputs of [the full-tail contraction theorem](iterated-current-contraction.md). They remain valid after the commuting averages $\mathcal M_R=(I+\mathcal T_R)/2$. The finite-word reconstruction in [the chiral Euler iteration](chiral-euler-iteration.md) likewise applies with original labels $i,h+i,iR_0,\ldots,iR_{k-1}$: the new auxiliary radius is separated from each preceding label, the companion substitutions have uniformly bounded first derivatives, and the initial quotient has Lipschitz constant $C/h$. Thus its conditional localization error is bounded by

\[
\frac{C^{k+1}(k+2)}h\,e^{-cL/r_k^2}.
\tag{14}
\]

There is no coalescing-label companion in these substitutions. The weak second-moment tail in (12) provides the same Hölder exponent as in the radial proof.

Use exactly its quantitative choices

\[
r_0=2,\quad L_i=\lceil C_0r_i^2H\rceil,
\quad R_i=H^8L_i,\quad r_{i+1}=R_i,
\quad k_h=\left\lceil\frac54\log_3H\right\rceil,
\]

\[
P_i=\mathcal M_{R_{i-1}}\cdots\mathcal M_{R_0},
\qquad D_{h,k}=P_kD_h.
\]

The full-tail estimate, exact contact removal in the local approximation, and spatial-fiber localization consequently give

\[
\boxed{
\chi(D_{h,k_h})\leq CH^{-1/4},
\qquad
\log r_{k_h}=O\!\left(H^{(5/4)\log_3 2}\log H\right)=o(H).
}
\tag{15}
\]

The same finite-packet lemma then proves, for $h_N=N^{-\beta}$ with any fixed $\beta>0$,

\[
\boxed{
\left\|\frac1{\sqrt N}\sum_j f(j/N)T^jD_{h_N,k_{h_N}}\right\|_2
\leq C_fH^{-1/8}+N^{-1+o(1)}.
}
\tag{16}
\]

This is the nonzero-momentum packet estimate, not an identification of susceptibility with a finite packet. It is uniform over a fixed bounded Schwartz family of profiles.

## Exact horizontal rectangle and discrete freezing

Let $b_R=R\,T N_{R,0}$, so $\mathcal T_Rn_0-n_0=\partial b_R$. Commutation with $U_h$ and (3) give the exact ordinary-$L^2$ rectangle identity

\[
\boxed{(I-\mathcal T_R)D_h=h^{-1}(I-U_h)b_R.}
\tag{17}
\]

The possible index-constant remainder is zero by iid shift ergodicity and centering. All finite-$h$ sources in this identity are bounded. Unlike the radial identity, (17) has no spin-subtraction correction at nonzero momentum.

Put

\[
C_k=\frac12\sum_{i<k}P_i b_{R_i},
\qquad \widetilde n=n_0+\partial C_k.
\]

Telescoping (17) yields

\[
\boxed{
D_h-D_{h,k}=h^{-1}(I-U_h)C_k,
\qquad
U_h\widetilde n-\widetilde n=h\partial D_{h,k}.
}
\tag{18}
\]

The carrier primitive has the same bound as in the chiral iteration:

\[
\left\|\frac1{\sqrt N}\sum_j f(j/N)T^j\partial C_k\right\|_2
\leq\frac{C_f}N\sum_{i<k}R_i^2
=N^{-1+o(1)}
\tag{19}
\]

on every fixed power sequence $h_N=N^{-\beta}$. Telescope (18) over $|m|\leq NT_0/h_N+1$, use (16) with the normalized finite-difference profile, and remove the two endpoint correctors by (19). Unitarity of $U_h$ handles either sign of $m$. The result is

\[
\boxed{
\sup_{|t|\leq T_0}
\|U_{h_N}^{\lfloor Nt/h_N\rfloor}Z_N(f)-Z_N(f)\|_2
\leq C_{f,T_0}H^{-1/8}+N^{-1+o(1)}.
}
\tag{20}
\]

The comparison map here is the identity, so no spatial phase approximation is required.

## Quantitative passage to the selected Ishimori group

Summation by parts in (3) and the actual tangent rate (11) give

\[
\left\|\frac{U_h-I}{h}Z_N(f)-AZ_N(f)\right\|_1
\leq C_fN^{-1/2}h\log(e/h),
\qquad
\left\|\frac{U_h-I}{h}Z_N(f)\right\|_1\leq C_fN^{-1/2}.
\tag{21}
\]

The commuting Poisson-semigroup and deterministic-step comparison used in [the radial-step theorem](radial-step-discretization.md) therefore gives, with the horizontal sign fixed by (3),

\[
\boxed{
\sup_{|t|\leq T_0}
\|G_A(Nt)Z_N(f)-U_h^{\lfloor Nt/h\rfloor}Z_N(f)\|_2
\leq C_{f,T_0}
\left[\sqrt N h\log(e/h)+\sqrt h+h/\sqrt N\right]^{1/3}.
}
\tag{22}
\]

For clarity, Duhamel's formula in $L^1$ first costs $t\|(U_h-I)Z_N/h-AZ_N\|_1$. Removing the Poisson randomization costs $(\sqrt{th}+h)\|(U_h-I)Z_N/h\|_1$. The two evolved spin packets have uniformly bounded fourth moments, so interpolation upgrades their $L^1$ difference to its one-third power in $L^2$. The existing coordinate generator equation in $L^p$, $p>1$, and its summable packet tails justify this argument without an $L^2$ cylinder core.

Choose $h_N=N^{-1}$ in both (20) and (22). The latter error is $O(N^{-1/6}\log(e+N)^{1/3})$, and the former is $O([\log(e+N)]^{-1/8})$. This proves (1) at $s=0$ on one common rapidity sequence. Every approximating map, corrector, and selected $A$ group commutes with $G_B(s)$, so applying the common $G_B(s)$ preserves the error norm exactly. This gives the full supremum in (1).

As an immediate spectral consequence, for each fixed $\alpha>0$, $Q_{\alpha/N}^AZ_N(f)-Z_N(f)\to0$ in $L^2$, uniformly after common $B$ evolution. This follows by the Abel integral of (1), first on a compact Euler-time interval and then by the uniform packet norm bound on its exponential tail. Together with chiral speed two, the selected spin source therefore has Euler-scale joint frequency $(\omega_A,\omega_B)=(0,2p)$. Its distribution on the longer Ishimori scale remains unresolved.
