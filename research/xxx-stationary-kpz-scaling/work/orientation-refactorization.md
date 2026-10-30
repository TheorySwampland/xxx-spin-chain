# Refactorization of the orientation noise transformation

Date: 2026-10-29. Status: explicit continuum algebra and stochastic construction, with a focused internal algebra check; not independently reviewed outside this exploration. No numerical computation was performed.

The Gaussian-noise transformations carried by the sphere orientation commute. An explicit rational map on two spheres exchanges their order, preserves the independent carrier law at a cut, and satisfies the parametric Yang–Baxter identity. A companion formula expresses both transformed carriers in terms of the two distinct original carriers driven by the same input. Its angle change reproduces the coupled stationary density already obtained from the joint diffusion.

The proof takes place directly in the continuum stochastic model. It does not require an interchange of two microscopic large-spin limits. Its parameter is the backward spatial coordinate, not Hamiltonian time.

## Transformation and carrier convention

For a label \(i=(\xi_i,y_i)\), with \(\xi_i>0\), set

\[
D_i=\xi_i^2+y_i^2,
\qquad
p_i=\xi_iN_i,
\qquad
R_pv=v\times p.
\]

The [orientation noise transformation](orientation-noise-transform.md) associates to two-sided Brownian input increments \(W\) the unique stationary causal sphere carrier \(N_i(W)\) and output

\[
\mathcal T_iW=W-2(p_i-p_i(0)).
\tag{1}
\]

Equalities of two-sided noises below mean equalities of increments; the additive anchoring constant is immaterial.

The carrier equation has the Stratonovich form

\[
\boxed{
dp_i=F_i(p_i)\circ dW,
\qquad
F_i(p)=\frac{\xi_i^2I-pp^{\mathsf T}+y_iR_p}{D_i}.
}
\tag{2}
\]

Its Itô correction is \(-p_i\,du/D_i\), so (2) agrees with the equation in the linked note. The coefficients are smooth on \(|p|=\xi_i\).

For two successive transformations define

\[
Y=\mathcal T_iW,\qquad Z=\mathcal T_jY,
\]

\[
\boxed{
p=\xi_iN_i(W),\qquad
q=\xi_jN_j(Y).
}
\tag{3}
\]

Thus \(q\) is driven by the transformed input \(Y\). It is not \(\xi_jN_j(W)\). At every cut, the Burke factorization makes \(p\) and \(q\) independent uniform sphere variables. They are also independent of the future input increments. Indeed \(p\) is independent of the entire past of \(Y\), while \(q\) is measurable from that past.

The desired reversed order will have carriers

\[
q'=\xi_jN_j(W),\qquad
p'=\xi_iN_i(\mathcal T_jW).
\tag{4}
\]

## Darboux matrix

Introduce a complex spectral variable \(z\), distinct from the physical coordinate, and define

\[
G_i(z;p)=(z-y_i)I+i\boldsymbol p\cdot\boldsymbol\sigma,
\qquad
A_z(dw)=-\frac{i}{2z}\,dw\cdot\boldsymbol\sigma.
\tag{5}
\]

The Pauli matrices here are fixed numerical \(2\times2\) matrices. The carrier \(p\) is a classical real vector.

If \(dY=dW-2dp\), equation (2) is equivalent to the Stratonovich identity

\[
\boxed{
dG_i=A_z(dY)G_i-G_iA_z(dW).
}
\tag{6}
\]

To verify it, use \((a\cdot\sigma)(b\cdot\sigma)=a\cdot b\,I+i(a\times b)\cdot\sigma\) and \(p\cdot dp=0\). The vector coefficient reduces to

\[
(y_iI+R_p)dp=R_p\circ dW.
\tag{7}
\]

On the tangent plane, \(R_p^2=-\xi_i^2I\). Multiplying (7) by \(y_iI-R_p\) gives precisely (2). This remains valid at \(y_i=0\), because \(R_p\) is invertible on that tangent plane.

For the sequential carriers (3), the product \(G_j(q)G_i(p)\) therefore satisfies

\[
d(G_jG_i)=A_z(dZ)G_jG_i-G_jG_iA_z(dW).
\tag{8}
\]

Stratonovich calculus is useful here because ordinary matrix differentiation and the product rule apply. All processes can be viewed in the common input filtration. In that filtration \(Y\) is a continuous semimartingale with bounded drift and a Brownian martingale part; it need not be Brownian in that enlarged filtration.

## Explicit two-sphere map

Let

\[
\tau=y_i-y_j,\qquad S=p+q,
\qquad |p|=\xi_i,\quad |q|=\xi_j.
\]

Define \(\mathscr R_{ij}(p,q)=(p',q')\) by

\[
\boxed{
p'
=\frac{(\tau^2-|S|^2)p+2(p\cdot S)S+2\tau\,p\times q}
{\tau^2+|S|^2},
\qquad
q'=S-p'.
}
\tag{9}
\]

For distinct labels its denominator is bounded away from zero on the complete sphere product:

\[
\tau^2+|S|^2\geq(y_i-y_j)^2+(\xi_i-\xi_j)^2>0.
\tag{10}
\]

The map preserves both radii and the total vector, and it solves the exact matrix identity

\[
\boxed{
G_j(z;q)G_i(z;p)
=G_i(z;p')G_j(z;q').
}
\tag{11}
\]

Here the label remains attached to its vector: \(p,p'\) have radius \(\xi_i\), while \(q,q'\) have radius \(\xi_j\).

For a direct verification, put \(C_Sv=S\times v\). The coefficient of \(z\) in (11) imposes \(p'+q'=S\). The constant vector coefficient imposes

\[
(\tau I+C_S)p'=(\tau I-C_S)p.
\tag{12}
\]

The fixed radii also give \(p'\cdot S=p\cdot S\). Solving these equations yields (9). Equivalently, both vectors undergo the same rotation about \(S\), with

\[
\cos\vartheta=\frac{\tau^2-|S|^2}{\tau^2+|S|^2},
\qquad
\sin\vartheta=-\frac{2\tau|S|}{\tau^2+|S|^2}.
\tag{13}
\]

This proves the radius and scalar-product invariance as well as (11).

For identical labels, (9) reduces to \((p',q')=(q,p)\) away from \(q=-p\). At that antipodal set the matrix product is scalar and refactorization alone is nonunique. Define \(\mathscr R_{ii}\) to be the flip everywhere. This is the continuous extension in the two sphere variables at the fixed identical label. There is no joint continuity in label and sphere variables at that exceptional configuration.

The inverse is the opposite rotation. In standard slot notation,

\[
\boxed{\mathscr R_{ij}^{-1}=P\mathscr R_{ji}P,}
\tag{14}
\]

where \(P\) exchanges the two slots and their attached radii.

## Preservation of the cut law

The map (9) preserves the product of the uniform probability measures on \(|p|=\xi_i\) and \(|q|=\xi_j\). One way to see this is to condition the product measure on the total vector \(S\). The remaining circle angle is uniform, and (13) translates that angle by a quantity depending only on \(|S|\).

There is also a Hamiltonian verification. Use the product sphere brackets

\[
\{p_\alpha,p_\beta\}=\epsilon_{\alpha\beta\gamma}p_\gamma,
\qquad
\{q_\alpha,q_\beta\}=\epsilon_{\alpha\beta\gamma}q_\gamma,
\qquad \{p_\alpha,q_\beta\}=0.
\]

For \(\tau\ne0\), the Hamiltonian

\[
H_\tau(r)
=-2r\arctan(r/\tau)+\tau\log(1+r^2/\tau^2),
\qquad r=|p+q|,
\tag{15}
\]

has derivative \(-2\arctan(r/\tau)\). Its time-one flow rotates both vectors by (13). The expression is smooth in \(r^2\) at zero. At \(\tau=0\), distinct radii keep \(r>0\), and \(H=\pi r\) generates the required half-turn. The identical-label flip also preserves the product law.

Since \(S\) is preserved, the same map preserves every common-drift product density

\[
e^{2\mu\cdot p}e^{2\mu\cdot q}\,d\omega_{\xi_i}(p)\,d\omega_{\xi_j}(q).
\tag{16}
\]

This is consistent with the tilted sphere marginals of the drifted Burke identity. The zero-drift two-sided transformations are sufficient for the commutation result below.

## Transport of the stochastic equation

Apply (9) pointwise to the sequential stationary carriers (3). The resulting processes are smooth functions of \((p,q)\) for distinct labels, so the Stratonovich chain rule applies. Define

\[
dY'=dW-2dq'.
\]

Conservation of \(p+q\) gives

\[
dZ=dW-2d(p+q)=dY'-2dp'.
\tag{17}
\]

The refactored carriers satisfy

\[
\boxed{
dq'=F_j(q')\circ dW,
\qquad
dp'=F_i(p')\circ dY'.
}
\tag{18}
\]

This follows from the matrix identity without a lengthy coordinate differentiation. Define the residual vector differentials

\[
K_j=(y_jI+R_{q'})dq'-R_{q'}\circ dW,
\]

\[
K_i=(y_iI+R_{p'})dp'-R_{p'}\circ dY'.
\]

Differentiating (11), using (8) and (17), says that the corresponding two matrix residuals cancel in the product. Their coefficient of \(z\) gives \(K_i+K_j=0\); their constant vector coefficient gives \((\tau I+C_S)K_j=0\). Each residual is tangent to its own sphere. Hence \(K_j\) is orthogonal to both \(p'\) and \(q'\), and therefore to \(S\).

If \(\tau\ne0\), the displayed linear map is invertible. If \(\tau=0\) and \(S\ne0\), its kernel is the span of \(S\), which tangency excludes. Thus both residuals vanish. This proves (18), including \(\tau=0\) for distinct labels. Identical labels with the flip prescription are immediate from the original two equations.

## Identification of the correct second carrier

Equation (18) alone is not enough to identify a canonical two-sided carrier: the second output noise is not Brownian in the enlarged original input filtration. The cut law supplies the missing information.

Both \(p'\) and \(q'\) are stationary and measurable from the past of \(W\). The first equation in (18), together with synchronization for the \(j\)-carrier, therefore identifies

\[
q'=\xi_jN_j(W),\qquad Y'=\mathcal T_jW.
\tag{19}
\]

At any cut, (3) and preservation of the product sphere measure make \(p'\) and \(q'\) independent uniform variables. Future input increments are independent of both. The future path of \(Y'\) is a function only of \(q'\) at the cut and those future input increments. Consequently \(p'\) at the cut is independent of the entire future path of \(Y'\), which is Brownian by the one-carrier Burke identity.

The second equation in (18) therefore has the ordinary Brownian initialization in that interval. Smooth-coefficient semimartingale uniqueness identifies its solution with the strong sphere flow driven by that \(Y'\) and its initial value. Start a second \(i\)-carrier from a deterministic direction at a remote cut \(-T\). The synchronous contraction gives, at time zero,

\[
\mathbb E\left|p'(0)-p_{i,-T}^{\mathrm{det}}(0;Y')\right|
\leq2\xi_i\exp\!\left[-\frac{\xi_i^2}{2D_i^2}T\right].
\tag{20}
\]

Thus \(p'\) is measurable from the past of \(Y'\) and is its unique stationary causal \(i\)-carrier. This proves the second identification in (4), with the appropriate transformed input rather than the original one.

Combining (17)–(20) proves the pathwise equality of noise increments

\[
\boxed{
\mathcal T_j\mathcal T_iW
=\mathcal T_i\mathcal T_jW
\quad\text{almost surely}.
}
\tag{21}
\]

The statement holds for each fixed finite collection of labels, as equality of their Gaussian-measure-preserving transformations modulo null sets. It does not assert a common null set for every label in an uncountable continuum without a separate parameter-regularity argument.

Iterating the Burke factorization gives the full two-carrier cut:

\[
\mathcal F_u^W
=\sigma(p(u))\vee\sigma(q(u))\vee\mathcal F_u^Z,
\tag{22}
\]

with the three factors independent. The reversed order gives the same final output \(Z\) and replaces the two product carrier factors by \((q',p')\). Equation (9) is precisely the measure-preserving change of coordinates between these two cut decompositions.

## Transformed carrier from the original pair

There is a useful second form of the result that starts with the two carriers of the same original noise. For distinct labels, put

\[
p=\xi_iN_i(W),\qquad b=\xi_jN_j(W),
\qquad d=p-b,\qquad \tau=y_i-y_j.
\]

Define the rotation

\[
\boxed{
\mathcal C_{\tau,d}v
=\frac{(\tau^2-|d|^2)v+2(d\cdot v)d+2\tau\,d\times v}
{\tau^2+|d|^2}.
}
\tag{23}
\]

Its denominator is again bounded below by
\((y_i-y_j)^2+(\xi_i-\xi_j)^2>0\). The transformed carriers are

\[
\boxed{
N_i(\mathcal T_jW)=\mathcal C_{\tau,d}N_i(W),
\qquad
N_j(\mathcal T_iW)=\mathcal C_{\tau,d}N_j(W).
}
\tag{24}
\]

To derive this, set \(q'=b\) in (11), so \(p'=p+q-b=d+q\). Coefficient comparison gives

\[
(\tau I-C_d)q=(\tau I+C_d)b,
\qquad d\cdot q=d\cdot b,
\]

where \(C_dv=d\times v\). Its solution is \(q=\mathcal C_{\tau,d}b\), and the invariant axis \(d\) then gives \(p'=\mathcal C_{\tau,d}p\). This proves (24).

The associated vector Bianchi identity is

\[
\boxed{
\xi_iN_i(W)+\xi_jN_j(\mathcal T_iW)
=\xi_jN_j(W)+\xi_iN_i(\mathcal T_jW).
}
\tag{25}
\]

Differentiating (25) is another direct way to see equality of the two final noise outputs.

The restriction to distinct labels is essential for (23)–(24). At identical labels the two original carriers coincide, so \(d=0\) and \(\tau=0\) throughout their joint law. A single original orientation at a cut does not determine the next carrier of the twice-transformed noise. The sequential map (9) remains well-defined by its flip prescription, but the same-input companion formula does not.

## Coupled angle law from independent cut carrier

The refactorization explains how the independent sequential pair becomes the correlated original pair. In (3), let

\[
A=\xi_i\xi_j,\qquad
B=\xi_i^2+\xi_j^2+(y_i-y_j)^2,
\]

\[
w=\frac{p\cdot q}{A},\qquad
z=\frac{p\cdot q'}A=N_i(W)\cdot N_j(W).
\]

Independence and uniformity of \(p,q\) make \(w\) uniform on \([-1,1]\). Taking the scalar product of (9) with \(p\) gives the exact fractional-linear relation

\[
\boxed{
z=\frac{2A+Bw}{B+2Aw},
\qquad
w=\frac{Bz-2A}{B-2Az}.
}
\tag{26}
\]

For distinct labels \(B>2A\), and the map is an increasing bijection of \([-1,1]\). Its Jacobian yields

\[
\boxed{
\rho_{ij}(z)
=\frac12\frac{dw}{dz}
=\frac{B^2-4A^2}{2(B-2Az)^2}.
}
\tag{27}
\]

This is the stationary angle density in [the joint boundary law](joint-boundary-spin-law.md), now obtained algebraically from the Burke product cut. Global rotation covariance fixes the rest of the two-sphere distribution. For identical labels, (26) collapses to \(z=1\) almost surely, and the angle law is \(\delta_1\).

The companion map (23) rotates both original vectors by the same rotation and preserves their scalar product. It is equivariant under global rotations. On every fixed-angle orbit, the unique rotationally invariant probability measure is therefore preserved. Consequently it preserves the full coupled stationary pair law (27), whereas (9) preserves the independent sequential pair law. These are two different coordinate descriptions and two different measures.

## Yang–Baxter identity

The refactorization map has the standard parametric Yang–Baxter property. For three pairwise distinct labels, attach \(\mathscr R_{ij}\) to the corresponding two slots. Then, with composition read from right to left,

\[
\boxed{
\mathscr R_{12}\mathscr R_{13}\mathscr R_{23}
=\mathscr R_{23}\mathscr R_{13}\mathscr R_{12}.
}
\tag{28}
\]

The proof is uniqueness of an ordered matrix factorization. One has

\[
\det G_i(z;p)=(z-y_i)^2+\xi_i^2.
\]

For pairwise distinct upper-half-plane labels \(y_i+i\xi_i\), these determinant root pairs are disjoint. Given a matrix product with prescribed rightmost label \(i\), evaluate it at \(z=y_i+i\xi_i\). Every factor to the left is invertible there, so the kernel is exactly the kernel of the rightmost \(G_i\). If \(P_K\) is the rank-one orthogonal projection onto that kernel, then

\[
p\cdot\sigma=\xi_i(I-2P_K).
\tag{29}
\]

Thus the rightmost vector is uniquely recovered; cancel that factor and repeat. Both sides of (28) reverse the order of \(G_3G_2G_1\), so they must give the same uniquely determined final vectors.

With \(\mathscr R_{ii}=P\), repeated-label instances follow from permutation conjugacy and reversibility (14). No continuity in the spectral parameters at an identical-label antipode is used. The identity concerns the product-cut refactorization map (9); the companion formula (23) is a different coordinate arrangement of the same two-factor relation.

## Relation to the microscopic transformation

The exact [boundary-spin transformations](boundary-spin-transform.md) commute by the fused rational RLL identity. The Darboux matrices in (5) and their factorization are the continuum classical algebra naturally associated with that exchange. The present proof, however, establishes (21), (24), and (28) directly from the continuum carrier SDE and its Burke law. It does not claim a separate uniform semiclassical convergence theorem for the full quantum fused \(R\)-matrix.

The result organizes a commuting family of equilibrium spatial noise transformations and their transformed cut orientations. It supplies neither a physical-time generator for the Gaussian field nor an identification of its stationary KPZ scaling profile.
