# The full-passage phase and spatial martingale

Date: 2026-11-01. Status: explicit phase transfer and vector-representation martingale theorem for the limiting directional passage model; its comparison with a stopped actual power-window segment is a separate step. Not independently reviewed. No numerical computation was performed.

The phase retained by one directional defect has an explicit update between successive balanced crossovers. In an intrinsic spin frame, the new background tag is uniform but the phase is carried deterministically. The averaged frame rotation has transverse multiplier of modulus at most $1/2$ and zero longitudinal multiplier. This gives an exact spatial martingale plus a bounded frame coboundary for any square-integrable vector impulse, without renewing the phase.

The statement permits an arbitrary initial frame and invariant distribution, including the true incoming flux bias. The fresh initial tags must remain independent of the chosen invariant. For the actual selected chain this means freezing the comparison invariant from the local original source coordinates, rather than conditioning on the exact open-window spectral zero.

## Matching convention

Consider a right-moving defect. At a balanced adjacent-gap section use the notation of [the crossover flux law](crossover-flux-law.md):

\[
C=h+i\ell=\varrho e^{i\vartheta},\qquad h<0,
\qquad t=-\frac\ell h=\frac{P_y}{P_x}.
\tag{1}
\]

The common cylinder momentum is $P=h-i\ell$. In the tangent plane of the encountered background tag $p$, write

\[
X=\sqrt\varrho e^{-r/2}e^{i\alpha(r)},\qquad
Y=\sqrt\varrho e^{r/2}e^{i(\alpha(r)+\vartheta)}.
\]

The exact leading crossover equations give

\[
\alpha(r)=\alpha_j+\frac t2r,
\tag{2}
\]

where $\alpha_j$ is the phase at the balanced section $r=0$. A right-moving passage leaves this crossover through negative $r$ and enters the next crossover through positive $r$. The physical small parameter in both crossings is the same $\epsilon$.

Let $w$ be the next initial background tag. Choose normalized spinors with the oriented complementary spinor fixed by the usual $SU(2)$ convention, and write

\[
a=\langle p|w\rangle,\qquad
d=|a|^2=\frac{1+p\cdot w}{2}.
\tag{3}
\]

For example, relative to the $p$ spinor basis,

\[
|w\rangle=a|p\rangle+b|-p\rangle,
\qquad |-w\rangle=-\bar b|p\rangle+\bar a|-p\rangle.
\]

Consequently $\langle-w|-p\rangle=a$. Use the oriented cylinder coordinate

\[
\zeta=\log\frac{\langle p|u\rangle}{\langle-w|u\rangle}
=x+iy,\qquad y=tx+\chi.
\tag{4}
\]

Its real part is $\frac12\log[(1+p\cdot u)/(1-w\cdot u)]$, and its orientation obeys $\partial_yu=u\times\partial_xu$.

Near the incoming puncture $-p$, write $|u\rangle\propto|-p\rangle+z|p\rangle$. The physical tangent vector in the $p$ frame has complex coordinate $2\bar z$. Near the outgoing puncture $w$, write $|u\rangle\propto|w\rangle+\eta|-w\rangle$; its tangent coordinate in the $w$ frame is $2\eta$. Thus

\[
e^\zeta\sim z/a\quad(u\to-p),
\qquad e^\zeta\sim a/\eta\quad(u\to w).
\tag{5}
\]

On the outgoing side of the left crossover, $u+p\sim\sqrt\epsilon X$, so

\[
z\sim\frac{\sqrt{\epsilon\varrho}}2
e^{-r/2-i\alpha_j-it r/2}.
\tag{6}
\]

At the incoming side of the right crossover, $u-w\sim-\sqrt\epsilon Y$, hence

\[
\eta\sim-\frac{\sqrt{\epsilon\varrho}}2
e^{r/2+i\alpha_{j+1}+i\vartheta+it r/2}.
\tag{7}
\]

Substituting (6) and (7) into the common constant $\chi=y-tx$ in (4) gives

\[
\chi=-\alpha_j-\arg a
-t\log\frac{\sqrt{\epsilon\varrho}}{2|a|},
\]

\[
\chi=\arg a-\pi-\alpha_{j+1}-\vartheta
+t\log\frac{\sqrt{\epsilon\varrho}}{2|a|}.
\]

The matching phase is therefore

\[
\boxed{
\alpha_{j+1}
=\alpha_j+2\arg a-\pi-\vartheta
+t\log\frac{\epsilon\varrho}{4d}
\pmod{2\pi}.
}
\tag{8}
\]

The factor $4$ comes from the conversion between the small spinor coefficient and the physical tangent displacement. The overlap phase is the tangent-frame connection. Gauge changes alter the two coordinate phases and $2\arg a$ together, leaving (8) invariant. For $p=w$, $t=0$, and $C<0$, the update is the identity modulo $2\pi$.

The logarithm of $\epsilon$ and the invariant phase have not been averaged. Formula (8) is the exact matching law of the leading cylinder/crossover model. The errors of the actual finite matching are controlled by the local estimates in [power-window defect tracking](power-window-defect-tracking.md).

## Intrinsic frame transfer

Let $g_j\in SO(3)$ have third axis $p$ and first axis the physical direction of $X$ at the balanced section. Express the fresh tag in this frame as

\[
g_j^{-1}w=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta),
\qquad d=\frac{1+\cos\theta}{2}.
\]

The spinor

\[
|w\rangle=(\cos(\theta/2),e^{i\phi}\sin(\theta/2))
\]

has positive overlap with the north-pole spinor. Its tangent frame is obtained by the minimal rotation $R_z(\phi)R_y(\theta)R_z(-\phi)$. In this gauge the overlap phase in (8) vanishes. Put

\[
\psi(d)=\psi_0-t\log d,
\qquad
\psi_0=-\pi-\vartheta+t\log(\epsilon\varrho/4).
\tag{9}
\]

The full frame update is

\[
\boxed{
g_{j+1}=g_jR(d_j,\phi_j),\qquad
R(d,\phi)=R_z(\phi)R_y(\theta)R_z(\psi(d)-\phi).
}
\tag{10}
\]

This is a deterministic update given the old frame, the invariant, and the next tag. There is no independent angle draw. If the laboratory tags are iid uniform and independent of the starting data, rotational invariance nevertheless makes $(d_j,\phi_j)$ iid with measure $dd\,d\phi/(2\pi)$ conditional on the starting data: the previous frame is measurable with respect to previous tags.

The complementary physical incoming-phase convention used for [the full current impulse](full-passage-current-impulse.md) has incoming puncture $A=-p$ and oriented tangent basis $(e,A\times e)$. If $\varphi$ is defined by

\[
u-A\sim r_A e^{i(t\log r_A+\varphi)},
\]

then (6) gives

\[
\boxed{\varphi=-\alpha_j-\frac t2\log(\epsilon\varrho).}
\tag{11}
\]

The $A$ and $p$ tangent complex coordinates are conjugate. In the intrinsic frame $\alpha_j=0$, so $\varphi_0=-\frac t2\log(\epsilon\varrho)$. This conversion is needed when using an evaluated impulse mean in (10).

## Evaluated vector kernel

Average (10) first in the azimuth. The transverse block of $\mathbb E_\phi R$ is $dR_z(\psi(d))$, and its longitudinal entry is $2d-1$. Averaging $d\in[0,1]$ gives

\[
K:=\mathbb E R
=\begin{pmatrix}
\operatorname{Re}\lambda&-\operatorname{Im}\lambda&0\\
\operatorname{Im}\lambda&\operatorname{Re}\lambda&0\\
0&0&0
\end{pmatrix},
\]

\[
\boxed{
\lambda=e^{i\psi_0}\int_0^1d^{1-it}\,dd
=\frac{e^{i\psi_0}}{2-it},
\qquad
\|K\|=\frac1{\sqrt{4+t^2}}\leq\frac12.
}
\tag{12}
\]

The bound is uniform in the invariant, including its large retained phase shear. It is a contraction on the three-dimensional vector representation, not a claim that the full deterministic transfer operator contracts every function of the retained state.

## Martingale and bounded coboundary

Let $J(d,\phi)\in\mathbb R^3$ be any square-integrable vector reward in the intrinsic frame. For the current problem this is the complete signed bond impulse, with the invariant and $\epsilon$ fixed. Rotational covariance makes the laboratory reward $I_j=g_jJ(d_j,\phi_j)$. Define

\[
m=\mathbb EJ,\qquad v=(I-K)^{-1}m.
\tag{13}
\]

By (12), $\|v\|\leq2\|m\|\leq2(\mathbb E|J|^2)^{1/2}$. With the filtration generated by the initial data and the successive initial tags, put

\[
D_j=g_j[J(d_j,\phi_j)+R(d_j,\phi_j)v-v].
\tag{14}
\]

Then $\mathbb E(D_j\mid\mathcal F_j)=0$ exactly, and

\[
\boxed{
\sum_{j=0}^{n-1}I_j
=\sum_{j=0}^{n-1}D_j+g_0v-g_nv.
}
\tag{15}
\]

The last term is bounded by $2\|v\|$, independently of the number of passages. Since rotations preserve length,

\[
\mathbb E|D_j|^2\leq C\mathbb E|J|^2.
\]

The vector-valued $L^2$ martingale inequality consequently gives

\[
\boxed{
\mathbb E\max_{0\leq n\leq N}
\left|\sum_{j=0}^{n-1}I_j\right|^2
\leq C(N+1)\mathbb E|J|^2.
}
\tag{16}
\]

This maximum also bounds the sum at any random index bounded by $N$, even if that index is selected later using the actual trajectory and is not a stopping time for the ideal tag filtration. No optional-stopping assertion about such an index is needed.

## Uniform impulse cost

The current impulse of the leading cylinder is

\[
I=-\kappa^{-1}\int_{-\infty}^{\infty}u\times(u_x+tu_y)\,dx.
\tag{17}
\]

Let $H^2=|u_x|^2=|u_y|^2=cAB$, where $A=1+p\cdot u$, $B=1-w\cdot u$, $c=1/d$, and $A/B=e^{2x}$. The normalized Möbius spinor formula gives, for a constant gauge phase $y_*$,

\[
H(x,y)=\frac{\sqrt d}{\cosh x-\sqrt{1-d}\cos(y-y_*)}
\leq\frac{\sqrt d}{\cosh x-\sqrt{1-d}}.
\]

Writing $q=\sqrt{1-d}$, the elementary substitution $z=\tanh(x/2)$ gives

\[
\int_{\mathbb R}\frac{\sqrt d\,dx}{\cosh x-q}
=4\arctan\sqrt{\frac{1+q}{1-q}}
\leq2\pi.
\]

Therefore the full signed impulse, including its phase dependence, obeys the uniform estimate

\[
\boxed{|I|\leq\frac{2\pi}{\kappa}\sqrt{1+t^2}.}
\tag{18}
\]

This holds for every noncoincident puncture pair and every incoming phase. In particular the full reward in (13) is square integrable without a background-gap cutoff, and

\[
\boxed{
\mathbb E|J|^2\leq\frac{4\pi^2}{\kappa^2}(1+t^2),
\qquad
\|v\|\leq\frac{4\pi}{\kappa}\sqrt{1+t^2}.
}
\tag{19}
\]

One can stop the physical comparison at the first bad tag while leaving the ideal group chain and its reward defined for every tag. The number of completed good passages is bounded by the deterministic maximum in (16), including when that number is chosen from the actual evolution. There is no need to replace the full transition kernel by a kernel conditioned on every new tag being good. If a source requires a reward cut off at $d\geq b$, the same martingale construction applies to that reward with the unchanged full kernel and the same bound in (19).

The leading directional coarea law has the actual invariant-angle density

\[
\frac{dt}{2(1+t^2)^{3/2}}.
\tag{20}
\]

It comes from the incoming $|h|/(h^2+\ell^2)$ flux, as computed in [the crossover law](crossover-flux-law.md). Thus integration of the factor $1+t^2$ in (19) over a retained range $|t|\leq T$ costs only $\operatorname{arsinh}T$, rather than a power of $T$. This logarithmic improvement applies when the relevant source density retains that flux factor; other source restrictions must stay in the measure.

## Finite-coefficient bound

The spatial bound also holds for arbitrary deterministic coefficients, rather than only for unweighted prefixes. Write $\sigma^2=\mathbb E|J|^2$. For $j>i$, the common left frame cancels from the scalar product and independence of the unused tag increments gives the exact Gram entry

\[
\mathbb E[I_i\cdot I_j]
=\mathbb E\left[J_i\cdot R_iK^{j-i-1}m\right],
\qquad m=\mathbb EJ.
\tag{21}
\]

Thus $|\mathbb E[I_i\cdot I_j]|\leq\sigma^2 2^{-(j-i-1)}$. The diagonal entry is $\sigma^2$. The absolute row sum of this Gram majorant is at most $5\sigma^2$. For every finitely supported real or complex deterministic sequence $(a_i)$,

\[
\boxed{
\mathbb E\left|\sum_i a_i I_i\right|^2
\leq5\sigma^2\sum_i|a_i|^2
\leq\frac{20\pi^2}{\kappa^2}(1+t^2)\sum_i|a_i|^2.
}
\tag{22}
\]

Here the squared norm for complex coefficients is the Hermitian norm of the complexified vector. Formula (21) is an uncentered Gram identity; it does not require subtracting a stationary mean or averaging the initial frame. All statements hold conditionally on the retained invariant and any initial frame independent of the future tags. Coefficients measurable with respect to that initial data may therefore also be used conditionally.

## Finite tag memory

Rotation-equivariant source restrictions can depend on finitely many neighboring initial tags. They need not reduce to a one-step reward. The convenient formulation is to anchor the reward at its leftmost required frame. Let

\[
Y_i=g_i F_i(\xi_i,\ldots,\xi_{i+L-1}),
\qquad \xi_j=(d_j,\phi_j),
\qquad \sigma_i^2=\mathbb E|F_i|^2<\infty,
\tag{23}
\]

where $L$ is fixed. The functions $F_i$ may differ deterministically with $i$ and may depend on the fixed invariant and source parameters. A reward originally attached to $g_j$ and using at most $r$ past tags and $s$ future tags has this form after shifting its index to the leftmost required tag and absorbing the intervening product of rotations into $F_i$. This changes neither its vector norm nor the number of required increments. The important restriction is a fixed finite block of initial tags and rotation covariance. An arbitrary return history or an arbitrary temporal stopping rule is not automatically a reward of this form.

For $j-i\geq L$, put $Q_i=R_i\cdots R_{i+L-1}$ and $m_j=\mathbb EF_j$. The disjoint future reward block and the intervening unused tags give

\[
\boxed{
\mathbb E[Y_i\cdot Y_j]
=\mathbb E\left[F_i\cdot Q_iK^{j-i-L}m_j\right].
}
\tag{24}
\]

The correlation between $F_i$ and the rotations in its own block is retained in this formula. For overlapping blocks, use Cauchy–Schwarz instead. Therefore

\[
|\mathbb E[Y_i\cdot Y_j]|
\leq\sigma_i\sigma_j q_L(|j-i|),
\qquad
q_L(d)=
\begin{cases}
1,&0\leq d<L,\\
2^{-(d-L)},&d\geq L.
\end{cases}
\tag{25}
\]

The row sum of $q_L$ on the integer line is $2L+3$. Applying this convolution majorant to the sequence $|a_i|\sigma_i$ yields the finite-memory coefficient bound

\[
\boxed{
\mathbb E\left|\sum_i a_iY_i\right|^2
\leq(2L+3)\sum_i|a_i|^2\sigma_i^2.
}
\tag{26}
\]

In particular, multiplying the full impulse by any rotation-invariant indicator bounded by one, and depending on a fixed number of neighboring tags, preserves the linear coefficient bound with $\sigma_i^2\leq4\pi^2(1+t^2)/\kappa^2$. The same holds for a scalar mask of absolute value at most one inside the passage integral: it may depend on the current cylinder position and a fixed neighboring tag block, because (18) bounds the integral of the absolute current before cancellation. This includes a finite tag restriction such as the original local exterior-geometry cutoff or the amplitude-shell mask, once represented in the initial-tag comparison model. It does not condition the transition law on the cutoff being satisfied.

The true initial source bias is compatible with (26). If it changes only the initial frame and invariant, apply the theorem conditionally. If it additionally involves the first $B$ future tags, start the iid calculation after that fixed initial block; a reward using past tags must start far enough to have its leftmost anchor beyond the block. There are only finitely many omitted rewards. For them,

\[
\mathbb E\left|\sum_{i\in\mathcal B}a_iY_i\right|^2
\leq|\mathcal B|\sum_{i\in\mathcal B}|a_i|^2\mathbb E|Y_i|^2.
\tag{27}
\]

Combining (26) and (27) costs a constant depending only on the fixed memory and source-block sizes, and the actual conditional moments of that finite block. For the complete current impulse, the uniform pointwise bound (18) supplies these moments even under a biased source law. No restriction involving all future tags is absorbed into the initial conditioning.

## Weighted maximum

The frame contraction gives a stronger maximal estimate than a general dyadic argument based only on (26): no factor depending on $N$ is necessary. For the possibly nonidentical finite-block rewards (23), and arbitrary deterministic coefficients,

\[
\boxed{
\mathbb E\max_{0\leq n\leq N}
\left|\sum_{i=0}^{n-1}a_iY_i\right|^2
\leq(27+4L)
\sum_{i=0}^{N-1}|a_i|^2\sigma_i^2.
}
\tag{28}
\]

Here is a direct proof retaining the finite memory. Let $\mathcal F_j$ contain the initial data and $\xi_0,\ldots,\xi_{j-1}$. Put $m_j=\mathbb EF_j$ and

\[
\Delta_{j,l}
=\mathbb E[Y_j\mid\mathcal F_{j+l+1}]
-\mathbb E[Y_j\mid\mathcal F_{j+l}],
\qquad 0\leq l<L.
\]

Since $\mathbb E[Y_j\mid\mathcal F_j]=g_jm_j$ and $Y_j$ is $\mathcal F_{j+L}$-measurable,

\[
Y_j=g_jm_j+\sum_{l=0}^{L-1}\Delta_{j,l},
\qquad
\sum_l\mathbb E|\Delta_{j,l}|^2=\sigma_j^2-|m_j|^2.
\tag{29}
\]

For each fixed $l$, the sequence $\Delta_{j,l}$ is a martingale difference under the shifted filtration $\mathcal F_{j+l+1}$. Its weighted maximal $L^2$ norm is therefore at most $2(\sum_j|a_j|^2\mathbb E|\Delta_{j,l}|^2)^{1/2}$. Minkowski followed by Cauchy–Schwarz in $l$ bounds the maximum of the total innovation term by $2\sqrt L\,V$, where

\[
V^2=\sum_j|a_j|^2(\sigma_j^2-|m_j|^2).
\]

For the predictable part, write $q=\|K\|\leq1/2$. Iteration of the exact frame equation gives

\[
g_j=g_0K^j+
\sum_{s=0}^{j-1}g_s(R_s-K)K^{j-s-1}.
\tag{30}
\]

The deterministic initial term in $\sum_{j<n}a_jg_jm_j$ has maximum at most $(1-q^2)^{-1/2}M$, where $M^2=\sum_j|a_j|^2|m_j|^2$. For each fixed lag $l=j-s-1$, the remaining partial sum is the martingale

\[
\sum_{0\leq s<n-l-1}
a_{s+l+1}g_s(R_s-K)K^l m_{s+l+1}.
\tag{31}
\]

Orthogonality of rotations gives the exact conditional variance identity

\[
\mathbb E[|(R_s-K)v|^2\mid\mathcal F_s]
=|v|^2-|Kv|^2\leq|v|^2.
\]

Hence the maximal $L^2$ norm of (31) is at most $2q^lM$. Sum the geometric series by Minkowski. The predictable part has maximal $L^2$ norm at most

\[
\left[(1-q^2)^{-1/2}+\frac2{1-q}\right]M
\leq\left(\frac2{\sqrt3}+4\right)M.
\tag{32}
\]

Combining this with the innovation estimate and using $M^2+V^2=\sum_j|a_j|^2\sigma_j^2$ proves (28), since $(2/\sqrt3+4)^2<27$. This proof allows deterministic variation in $F_j$ and $m_j$; it does not require a common reward or a common Poisson corrector.

With a finite source-biased initial block, increase the constant in (28) using the finite-prefix estimate (27); the constant remains independent of $N$. If $n_*$ is any random index in $\{0,\ldots,N\}$, its weighted sum is bounded pointwise by the maximum in (28), even if $n_*$ uses future tags, a fine-window regularity event, or the actual stopped evolution. This gives the required route for a controlled actual-prefix comparison without a stopping-time hypothesis or logarithmic maximal loss.

## Relation to actual source data

The original incoming pulse density depends on finitely many nearby spins and the local cylinder coordinates. Initial tags beyond that finite source neighborhood remain iid under this biased density. The frame and invariant at the start of the ideal comparison may have any distribution and may be correlated with the finitely many source tags. Absorb those tags into a finite initial passage layer, then apply (16) conditionally on all of that initial data. This preserves the true source bias.

There is one necessary distinction about the invariant. The exact open-window zero $P_*$ depends on the entire physical window, including tags not yet encountered. Conditioning on $P_*$ would spoil the required future product law. Instead freeze the ideal $C$ from the local source momentum, which has finite support. The source-sensitive marker estimate gives $|P_*-P_{\rm local}|$ as a positive power of $\epsilon$ times retained cutoff factors. Derivatives of (8) in the retained invariant cost only inverse momentum, inverse longitudinal momentum, and logarithms. On a sufficiently small power segment, a deterministic comparison can therefore retain the iid law in the ideal chain and carry the difference as an actual error. That comparison, including accumulated impulse error, must be stated explicitly before (16) is transferred to the actual trajectory.

Likewise, initial fine-window regularity is an event on the original product configuration, not a new product law obtained by conditioning all transitions to be regular. The maximal estimate in (16) can be used before inserting that event. The result established here is an evaluated spatial cancellation mechanism and a linear-in-passage positive bound for the ideal retained-phase cocycle. It does not by itself control arbitrarily late returns, sum every pulse family in a stationary time window, or prove the full filtered-current susceptibility.
