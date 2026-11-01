# A finite mixed-spin source network for the fundamental comparison

Date: 2026-11-01. Status: exact finite-source representation and quantitative time-discretization reduction, not independently reviewed. No numerical computation was performed.

The joint fundamental-Hamiltonian and calibrated-charge covariance can be represented by a finite auxiliary network retaining both the physical spin-$1/2$ source and the giant-spin factors. This provides a static target for the signed scalar-resolvent comparison. The network does not yet have a controlled large-size asymptotic. In particular the previously proved all-large-spin polynomial argument does not apply to its extensive fundamental-spin sector.

## Two centered words

Write $\theta_{b,\lambda}$ for the carrier transformation of shifted size $b$, and abbreviate

\[
T_0=\theta_{1,0}=\tau_1,\quad
T_\lambda=\theta_{1,\lambda},\quad
A_0=\theta_{a,0},\quad A_\mu=\theta_{a,\mu}.
\]

All four automorphisms commute. Define the centered words

\[
U=T_\lambda T_0^{-1},\qquad
V=A_\mu A_0^{-1}.
\tag{1}
\]

Let the Pauli source at the fundamental cut be $q_0=2B_{1,0}=\sigma_0^z$, so $q_j=T_0^jq_0$. Initially take packet coefficient sequences $c_j,d_j$ supported on $|j|\leq M$, and put $X_c=\sum_jc_jq_j$, $X_d=\sum_jd_jq_j$. For integers $m,n\geq0$, the object to represent is

\[
\boxed{\langle X_c,U^mV^nX_d\rangle_\tau.}
\tag{2}
\]

Applying the same trace-preserving map $T_0^{m+M}A_0^n$ to both source factors rewrites each marked pair as

\[
\left\langle
A_0^nT_0^{m+M+j}q_0,
T_\lambda^mA_\mu^nT_0^{M+l}q_0
\right\rangle_\tau.
\tag{3}
\]

This identity fixes the source positions without shifting only one of the two histories.

## Finite extraction word

Use the four carrier labels

\[
b_0=(1,0),\quad b_\lambda=(1,\lambda),
\qquad a_0=(a,0),\quad a_\mu=(a,\mu),
\]

and put $K=m+2M+1$. Choose the extraction word

\[
W=b_\lambda^m\,a_\mu^n\,b_0^K\,a_0^n.
\tag{4}
\]

Its sequential cut factors have independent normalized product trace. Their dimensions are two for each $b$ factor and $2a$ for each $a$ factor. Sort this word to

\[
W'=a_0^n\,b_0^K\,b_\lambda^m\,a_\mu^n.
\tag{5}
\]

An adjacent exchange is the exact fused RLL change of cut. For unequal dimensions it is naturally a unitary from the ordered tensor product before the exchange to the ordered tensor product after it, with the spin label following its factor. Equivalently one may compose the fused $R$ matrix with the tensor-factor swap. Normalized product trace is preserved by these unitary identifications.

Move the last $a_0$ block to the front, then move the $b_0$ block past the two remaining preceding blocks. This gives a specified network with

\[
\boxed{
L=2m+2n+2M+1\quad\hbox{auxiliary factors},
\qquad
G=n(m+n+K)+K(m+n)\quad\hbox{adjacent exchanges}.
}
\tag{6}
\]

Coincident-label swaps may be canceled; (6) is a valid count for the displayed sorting sequence without such simplifications.

In the initial word (4), the second marked source in (3) is the fundamental factor at zero-based position

\[
s_l=m+n+M+l.
\]

In the sorted word (5), the first source is the fundamental factor at position

\[
r_j=m+n+M+j.
\]

Both source blocks therefore occupy the same numbered interval of fundamental factors in their respective orderings. Let $\mathcal V_{W\to W'}$ denote the ordered RLL identification, with its orientation chosen to express the sorted factors in the initial product algebra. If $Y_c,Y_d$ are the corresponding linear combinations of fundamental Pauli coordinates, then

\[
\boxed{
\langle X_c,U^mV^nX_d\rangle_\tau
=\operatorname{tr}_{W}
\left[(\mathcal V_{W\to W'}Y_c\mathcal V_{W\to W'}^\dagger)^*Y_d\right].
}
\tag{7}
\]

The proof is the adjacent-source exchange argument in [the finite rapidity network](finite-rapidity-network.md), now with the spin labels retained. The prefix transformations before a swapped pair agree, the RLL identity gives its two new factors, and the transformations after that pair agree by commutativity. Iterating proves (7). No spatial tail estimate is used after invoking the established exact cut factorization.

The retained spin-$1/2$ insertions in (7) are essential. Replacing them by classical sphere coordinates would change the source and its susceptibility.

## Approximation of the actual two-flow covariance

Let $L_\delta=\delta^{-2}$ and use the normalized physical Pauli packet $X_\delta(f)=\delta\sum_xf(\delta^2x)\sigma_x^z$. Let $a=a_\delta$ lie on the explicit calibrated-charge matching diagonal from [the spatial-channel comparison](spatial-channel-comparison.md), and put

\[
N_\delta=\frac{L_\delta}{v_a},\qquad
v_a=a^2\gamma_a,\qquad
K_a=\frac{Q_a}{2a^3\gamma_a}.
\]

For $t,s\geq0$, the actual joint source covariance is

\[
\mathcal C_\delta(t,s;f,g)
=\left\langle X_\delta(f),
\alpha^H_{t\delta^{-3}}\alpha^{K_a}_{s\delta^{-3}}
X_\delta(g)\right\rangle.
\tag{8}
\]

Choose the two rapidity mesh sizes

\[
h_H=L_\delta^{-6}=\delta^{12},
\qquad h_K=N_\delta^{-6},
\]

\[
\lambda=-h_H,\quad \mu=-a h_K,
\qquad
m(t)=\left\lfloor\frac{t\delta^{-3}}{2h_H}\right\rfloor,
\quad
n(s)=\left\lfloor
\frac{s\delta^{-3}}{2a^3\gamma_a h_K}\right\rfloor.
\tag{9}
\]

The negative rapidities implement the positive Hamiltonian convention, because $\theta_{b,bh}\theta_{b,0}^{-1}$ has tangent $-i[Q_b,\cdot]$ and $Q_1=2H$.

The [uniform packet discretization](uniform-rapidity-discretization.md) gives

\[
\sup_{0\leq t\leq T_0}
\|\alpha^H_{t\delta^{-3}}X_\delta(g)-U^{m(t)}X_\delta(g)\|_2
\leq C_g\delta^{2/15}.
\tag{10}
\]

For the calibrated flow, first use strong growing-spin source reconstruction, then the same discretization at cut length $N_\delta$. If its static source error is denoted $e_\delta(g)\to0$, the result is

\[
\sup_{0\leq s\leq S_0}
\|\alpha^{K_a}_{s\delta^{-3}}X_\delta(g)-V^{n(s)}X_\delta(g)\|_2
\leq2e_\delta(g)+C_gN_\delta^{-1/15}.
\tag{11}
\]

All exact and approximate constituent flows commute and are isometries. Their joint approximation error is therefore the sum of (10) and (11), rather than a quantity multiplied by either iteration count. In particular,

\[
\boxed{
\sup_{\substack{0\leq t\leq T_0\\0\leq s\leq S_0}}
\left|\mathcal C_\delta(t,s;f,g)
-\langle X_\delta(f),U^{m(t)}V^{n(s)}X_\delta(g)\rangle\right|
\leq C_f\left[\delta^{2/15}+N_\delta^{-1/15}+e_\delta(g)\right].
}
\tag{12}
\]

Compact profiles have $M=O(\delta^{-2})$ and therefore admit the finite network (7) directly. Truncating a Schwartz profile in $L^2$ has an error uniform in both flows and both word lengths, so the same representation-by-approximation applies to arbitrary Schwartz packets. Negative time arguments use the inverse words and the same estimates.

For $f=g$, the exact joint kernel (8) is the Fourier transform of a positive joint frequency measure, while the centered words have a positive joint unit-circle spectral measure because $U,V$ commute. Thus the reduction retains the positivity available in [the joint-charge resolvent criterion](joint-charge-resolvent.md). It makes no positivity assertion about individual spatial spin correlations or individual terms of the tensor contraction.

## The weaker scalar comparison as a static source target

Let $\mathcal N_\delta(t,s;f,g)$ denote the finite-network quantity (7) with the clocks (9). Uniform covariance bounds control Laplace tails. Equation (12) therefore gives the exact limiting equivalence

\[
\boxed{
\mathcal R_{\delta,H}(f,g;z)-\mathcal R_{\delta,a}(f,g;z)\longrightarrow0
\quad\Longleftrightarrow\quad
\int_0^\infty e^{-zT}
\left[\mathcal N_\delta(T,0;f,g)-
\mathcal N_\delta(0,T;f,g)\right]dT\longrightarrow0.
}
\tag{13}
\]

The right side is a signed difference of two source-weighted finite auxiliary traces. It is the scalar target; it does not require the joint spectral measure to concentrate on equal signed frequencies or the difference flow to freeze. The mixed network additionally represents tests of the common-filter joint measure, should an estimate use those rather than only its two marginals.

## What the size estimate does and does not permit

On bounded nonzero time intervals, the clocks in (9) have the scales

\[
\boxed{m_H=O(\delta^{-15}),\qquad
n_K=O(N_\delta^{15/2}),\qquad
M=O(\delta^{-2}).}
\tag{14}
\]

For the explicit diagonal, $N_\delta$ grows only as an iterated logarithm. The displayed network therefore has $O(\delta^{-15})$ factors and $O(\delta^{-30})$ gates, with a growing fundamental-spin sector.

This is outside the mechanism used in [the all-large-spin comparison](growing-spin-classical-comparison.md). That argument compares traces by a factor $1/a$ only when every relevant spin factor becomes large. The fundamental factors in (7) remain two-dimensional. Even a naive use of its worst-case polynomial substitution cost on the large factors would require a size far exceeding $a_\delta\asymp\delta^{-1}/\sqrt{N_\delta}$. These facts rule out that particular direct extension of the previous estimate. They do not prove that a source-sensitive resummation of the mixed network is impossible, or that the scalar limit in (13) fails.

## A separate restriction on local source replacement

There is an exact obstruction to replacing the recoded fundamental source by a short cut-chain observable. Let $P$ be a centered, time-reversal-even physical operator supported on the first $\ell$ sites to the right of the chosen cut, and let $E_{\mathcal C_r}$ be conditional expectation onto its first $r$ extracted spin-$s$ factors. The cut embedding and tracial duality identify this expectation with the full auxiliary source of $r$ carrier rows:

\[
E_{\mathcal C_r}P=\iota_r\Gamma_{r,a,I}(P).
\]

The [exact parity source bound](parity-source-contraction.md) consequently gives

\[
\boxed{
\|E_{\mathcal C_r}P\|_2^2
\leq C\ell^5\frac{r^2}{a^4}\|P\|_2^2,
\qquad
\inf_{Y\in L^2(\mathcal C_r)}\|P-Y\|_2^2
\geq\left(1-C\ell^5r^2/a^4\right)\|P\|_2^2.
}
\tag{15}
\]

This applies to a physical energy bond and to a physical spin-current bond. Their one-factor projections vanish exactly: in the two-site formula (8) of the parity note, both the scalar contraction and the antisymmetric contraction vanish. Hence these fixed physical sources retain essentially their entire norm outside every $r=o(a^2)$ initial cut window, despite the strong reconstruction of coarse spin sums on much shorter index scales.

Equation (15) is an obstruction to an unfiltered local replacement only. The common frequency filters in the scalar criterion may remove much of the omitted source. No bound on that filtered remainder, and no large-network asymptotic proving (13), has been obtained here.
