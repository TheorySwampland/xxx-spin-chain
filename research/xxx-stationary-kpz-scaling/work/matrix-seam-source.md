# A positive multiplicity-matrix evolution for the seam source

Date: 2026-11-01. Status: exact positive recurrence, integrable ordering identity and controlled rank cutoff, not independently reviewed. No numerical computation was performed.

The multiple-carrier seam source admits a closed positive evolution if each total-spin rank retains a matrix on its representation multiplicity space. The scalar probabilities alone do not close. The recurrence below preserves those matrices, has only nearest-neighbor transitions in total rank, and reproduces the complete counting function. Its column maps commute under a common physical rapidity shift by the exact unitary RLL relation.

A positive path decomposition gives a controlled cutoff on ranks visited at intermediate columns, including paths which later return. The cutoff error is independent of carrier number and auxiliary dimensions. The multiplicity matrices within the retained ranks remain the central unresolved source dynamics.

## Composite column and its Kraus coefficient

Let the auxiliary space be $\mathcal A=\bigotimes_{j=1}^NV_{s_j}$, with normalized trace, and put $a_j=s_j+1/2$. A fresh physical qubit traverses the carrier column

\[
W(u)=U_N(u-\nu_N)\cdots U_1(u-\nu_1),
\qquad
U_j(\lambda)=\frac{1/2+i\lambda+\sigma\cdot S_j}
{\sqrt{a_j^2+\lambda^2}}.
\tag{1}
\]

The fixed $\nu_j$ and the column parameter $u$ are real. Expand in the orthonormal physical Pauli basis:

\[
\boxed{W(u)=I\otimes A_0(u)+\sum_{\alpha=x,y,z}\sigma^\alpha\otimes A_\alpha(u).}
\tag{2}
\]

Global spin invariance makes $A_0$ a scalar and $A_\alpha$ a vector under auxiliary conjugation. Unitarity gives both

\[
\sum_{\mu=0,x,y,z}A_\mu^*A_\mu=I,
\qquad
\sum_{\mu=0,x,y,z}A_\mu A_\mu^*=I.
\tag{3}
\]

The ordinary auxiliary channel and its adjoint are

\[
\mathcal E_u(X)=\sum_\mu A_\mu^*XA_\mu,
\qquad
\mathcal E_u^*(X)=\sum_\mu A_\mu XA_\mu^*.
\tag{4}
\]

All coefficient matrices are fixed by a short exact recursion. If the next vertex is $bI+\sigma\cdot v$, with $b=(1/2+i\lambda)/\sqrt{a^2+\lambda^2}$ and $v=S/\sqrt{a^2+\lambda^2}$ on its new factor, then

\[
A_0'=bA_0+v\cdot A,
\qquad
A'=bA+vA_0+i\,v\times A,
\tag{5}
\]

starting at $(A_0,A)=(I,0)$. This gives the exact finite coefficients without dropping any physical or auxiliary rank.

## Positive operator-state evolution

On the normalized Hilbert–Schmidt space $\mathscr H=\operatorname{End}(\mathcal A)$, define

\[
\Phi_u(\rho)=\sum_\mu L_{A_\mu(u)}\rho L_{A_\mu(u)}^*,
\qquad \rho_0=|I\rangle\langle I|.
\tag{6}
\]

This is a completely positive trace-preserving map on operator-state density matrices. The left multiplication operators act on the underlying auxiliary ket factor, so $\Phi_u$ is equivalently $\mathcal E_u^*\otimes\mathrm{id}$ after vectorization. Its successive states retain the full product-Kraus covariance, including interference between tensor-rank paths.

Let $K=\sum_jS_j$ be total auxiliary spin. Under $X\mapsto gXg^*$, $g=e^{i\theta\cdot K}$, write

\[
\mathscr H=\bigoplus_{\ell\geq0}V_\ell\otimes\mathcal M_\ell.
\tag{7}
\]

The spaces $\mathcal M_\ell$ include all carrier-coupling and operator-rank multiplicities. Each state in (6) is SU(2) invariant, and hence has the unique form

\[
\boxed{
\rho_x=\bigoplus_\ell\frac{I_{V_\ell}}{2\ell+1}\otimes R_\ell^{(x)},
\qquad R_\ell^{(x)}\geq0,
\qquad\sum_\ell\operatorname{Tr}R_\ell^{(x)}=1.
}
\tag{8}
\]

Initially only rank zero is present, but $R_0^{(0)}$ is the rank-one projector onto the identity operator inside $\mathcal M_0$, rather than the identity on that multiplicity space.

The scalar source weights are $p_\ell^{(x)}=\operatorname{Tr}R_\ell^{(x)}$. The complete seam echo after $L$ columns is

\[
\boxed{
\chi_L(\eta)
=\sum_\ell\operatorname{Tr}R_\ell^{(L)}
\frac{\sin((2\ell+1)\eta)}{(2\ell+1)\sin\eta}.
}
\tag{9}
\]

This follows by the product-Kraus expansion of the [endpoint-twist formula](fusion-seam-contact.md#exact-endpoint-twist-for-a-composite-train), or directly by tracing $\rho_L\operatorname{Ad}_{e^{-2i\eta K^z}}$. These are the positive source probabilities from [the nonabelian seam identity](nonabelian-seam-source.md). They are independent of the counting field.

## Exact matrix-valued rank recurrence

Choose spherical components $A_q$, $q=-1,0,1$, by a unitary change of the Cartesian components. Fix orthonormal coupled bases $|\ell m;\alpha\rangle$, with $\alpha$ in $\mathcal M_\ell$. Define reduced matrices by

\[
\langle\ell m;\beta|L_{A_0}|\ell m';\alpha\rangle
=\delta_{mm'}(S_\ell)_{\beta\alpha},
\]

\[
\langle\ell'm';\beta|L_{A_q}|\ell m;\alpha\rangle
=C^{\ell'm'}_{\ell m,1q}(B_{\ell'\ell})_{\beta\alpha},
\tag{10}
\]

and put

\[
\widehat B_{\ell'\ell}
=\sqrt{\frac{2\ell'+1}{2\ell+1}}\,B_{\ell'\ell}.
\]

Wigner–Eckart selection allows only $\ell'\in\{\ell-1,\ell,\ell+1\}$. Summing the Clebsch–Gordan coefficients over the input magnetic index and physical spherical component yields the closed recurrence

\[
\boxed{
R_{\ell'}^{(x+1)}
=S_{\ell'}R_{\ell'}^{(x)}S_{\ell'}^*
+\sum_{\ell:\,|\ell'-\ell|\leq1}
\widehat B_{\ell'\ell}R_\ell^{(x)}
\widehat B_{\ell'\ell}^*.
}
\tag{11}
\]

All matrices in a step use that column's parameter $u$. Equation (3) supplies the exact normalization

\[
\boxed{
S_\ell^*S_\ell+
\sum_{\ell':\,|\ell'-\ell|\leq1}
\widehat B_{\ell'\ell}^*\widehat B_{\ell'\ell}
=I_{\mathcal M_\ell}.
}
\tag{12}
\]

Equations (5), (10) and (11) specify a finite positive evolution with no unidentified kernel. The scalar source probabilities do not obey a closed birth–death equation unless the effects in (12) are scalar on the occupied multiplicity state. For one irreducible carrier all multiplicities are one, and (11) reduces exactly to [the previously evaluated scalar recurrence](fusion-seam-contact.md#closed-positive-recurrence-for-the-source-spin).

The first Casimir moment obeys

\[
\mathsf C_x=\sum_\ell\ell(\ell+1)\operatorname{Tr}R_\ell^{(x)},
\]

\[
\boxed{
\mathsf C_{x+1}-\mathsf C_x
=\sum_\ell\operatorname{Tr}(R_\ell^{(x)}\mathsf D_\ell),
\quad
\mathsf D_\ell=
2(\ell+1)\widehat B_{\ell+1,\ell}^*\widehat B_{\ell+1,\ell}
-2\ell\widehat B_{\ell-1,\ell}^*\widehat B_{\ell-1,\ell}.
}
\tag{13}
\]

Thus off-diagonal multiplicity entries can affect the actual source variance through the Hermitian effect $\mathsf D_\ell$. Setting those entries to zero is an additional approximation, not a consequence of positivity or rotation invariance.

## An exact drift identity retaining the physical emission

There is a basis-free form of (13). Let $J_i=\operatorname{ad}_{K_i}$ on $\mathscr H$, $\mathbb C=\sum_iJ_i^2$, and define auxiliary operators

\[
Q=\sum_{\alpha=x,y,z}A_\alpha^*A_\alpha,
\qquad
\mathcal R_i=\operatorname{tr}_{1/2}[W^*\sigma^iW].
\tag{14}
\]

The exact physical-vector part of $W^*W=I$ gives

\[
i\sum_{\alpha,\beta}\epsilon_{i\alpha\beta}A_\alpha^*A_\beta
=-(A_0^*A_i+A_i^*A_0)
=-\frac12\mathcal R_i.
\]

Since $[J_i,L_A]=L_{[K_i,A]}$, scalar/vector covariance then yields

\[
\boxed{\Phi_u^*(\mathbb C)-\mathbb C
=2L_Q-\sum_iL_{\mathcal R_i}J_i.}
\tag{15}
\]

For example the second commutator of a vector $A_\alpha$ contributes $2A_\alpha$, while that of $A_0$ vanishes. The first-commutator cross term is exactly the emission term in (15). Its sum is self-adjoint: $\mathcal R$ is a Hermitian vector, and $\sum_i[K_i,\mathcal R_i]=0$.

Both reduced density matrices of $\rho_x$ on the auxiliary ket and bra factors remain maximally mixed by (3). In particular $\operatorname{Tr}(\rho_xL_Q)=\operatorname{tr}_{\mathcal A}Q$. Total-spin conservation also gives

\[
\mathcal E_u(K_i)=K_i-\frac12\mathcal R_i,
\qquad
2\operatorname{tr}_{\mathcal A}Q
=\sum_i\operatorname{tr}_{\mathcal A}(\mathcal R_iK_i).
\tag{16}
\]

For identical successive columns, taking the expectation of (15) in the product-Kraus state consequently gives

\[
\boxed{
\mathsf C_{x+1}-\mathsf C_x
=\sum_i\langle K_i,\mathcal E_u^x(\mathcal R_i)\rangle
=3\langle K_z,\mathcal E_u^x(\mathcal R_z)\rangle.
}
\tag{17}
\]

Equivalently,

\[
\boxed{
\mathsf C_x=6\left[\|K_z\|_2^2
-\langle K_z,\mathcal E_u^xK_z\rangle\right].}
\tag{18}
\]

The factor $4/3$ converts this Casimir mean into the interval counting variance, as before. Equation (18) agrees with the complete endpoint-twist curvature, and (15) specifies which multiplicity effect carries its nonclosed evolution. The emission $\mathcal R_i$ is the actual composite physical-spin source, not a source obtained after separately tracing the carriers.

## Exact ordering cancellation from RLL

The common column rapidity produces a commuting family even with unequal auxiliary spins and fixed inhomogeneities. Let $p,q$ be two fresh physical qubits. The fused RLL relation is

\[
R_{pq}(u-v)W_p(u)W_q(v)
=W_q(v)W_p(u)R_{pq}(u-v).
\tag{19}
\]

For real $u,v$, its $R$ matrix is unitary. The two products of column unitaries are therefore conjugate by a unitary acting only on the two traced physical factors. The auxiliary observable commutes with that unitary, and the normalized two-qubit trace is invariant under it. Taking the physical traces of the two complete conjugations proves

\[
\boxed{\mathcal E_u\mathcal E_v=\mathcal E_v\mathcal E_u.}
\tag{20}
\]

This proof uses the complete channels; it does not move a trace through an untraced matrix coefficient. Their adjoints commute as well, and $\Phi_u=\mathcal E_u^*\otimes\mathrm{id}$ implies

\[
\boxed{\Phi_u\Phi_v=\Phi_v\Phi_u.}
\tag{21}
\]

Consequently the positive matrix recurrence (11) has commuting column maps. Its full seam source is exactly invariant under arbitrary reordering of the common physical rapidities $u_1,\ldots,u_L$. This extends the one-carrier ordering cancellation without assuming that the multiplicity matrices are diagonal. It does not assert invariance under changing one rapidity's sign: that stronger one-carrier property need not survive the composite channel.

The finite family may be nonnormal and may have Jordan blocks. Commutation alone is not an orthogonal diagonalization or a source-weight bound. The retained multiplicity recurrence avoids requiring such a diagonalization.

## Controlled cutoff on all visited ranks

The recurrence (11) has a genuine positive rank-history expansion. At every step the full operator-state is block diagonal in $\ell$, so inserting the nonselective rank projections does not change that state. Conditioned on a rank history, the internal state is still a positive matrix on its current multiplicity space. Thus one may remove histories which ever exceed a cutoff $J$, while retaining all coherent multiplicity dynamics within the allowed ranks.

Let $\rho_L^{[J]}$ be this unnormalized, trace-decreasing evolution, and let $\chi_L^{[J]}$ be its source trace as in (9). A prefix of $x$ physical columns is itself a conserving unitary interaction with $x$ fresh fundamental spins. The [uniform nonabelian source tail](nonabelian-seam-source.md) therefore gives

\[
\mathbb P(\ell_x>J)\leq4e^{-J^2/(8x)}.
\]

A union bound over the actual positive rank histories yields

\[
\boxed{
0\leq1-\operatorname{Tr}\rho_L^{[J]}
\leq\min\{1,4L e^{-J^2/(8L)}\}.
}
\tag{22}
\]

The bound is independent of the number and dimensions of the carriers, the real rapidities, and the multiplicity dimensions. It controls paths which cross the cutoff and later return; a final-rank tail estimate alone would not do that.

Normalized characters have modulus at most one, so

\[
\boxed{\sup_{\eta\in\mathbb R}|\chi_L(\eta)-\chi_L^{[J]}(\eta)|
\leq4L e^{-J^2/(8L)}.}
\tag{23}
\]

Starting at rank zero, one column changes rank by at most one, so every final source rank is at most $L$. The lost curvature is nonnegative and obeys

\[
\boxed{
0\leq\frac{-\chi_L''(0)+\chi_L^{[J]}{}''(0)}L
\leq C L^2e^{-J^2/(8L)}.
}
\tag{24}
\]

For every fixed $q>0$, the choice

\[
J=\left\lceil\sqrt{8(2+q)L\log(e+L)}\right\rceil
\tag{25}
\]

makes the normalized curvature error $O(L^{-q})$ and the entire real-field echo error $O(L^{-1-q})$. A cutoff exceeding the maximum auxiliary operator rank simply gives the exact evolution. The retained ranks still carry their full multiplicity matrices; no estimate in (22)–(25) permits removing those coherences.

These cutoff statements concern the composite-column seam contraction (4), (9). A different mixed-orientation network must first be placed in this exact contraction with its correct boundary source. They are not a license to replace a generic coherent circuit by fresh rank measurements.

## A nonzero coherent return

The [two-carrier source calculation](two-carrier-source-coherence.md) evaluates a simple return which the matrix recurrence retains. For two equal zero-rapidity carriers, let $\Pi$ exchange them, $P_-=(I-\Pi)/2$, and $g=e^{-2i\eta K_z}$. Channel reversal gives $\mathcal E^*=\Pi\mathcal E\Pi$, while $\Pi g=g$. Thus for every $r\geq1$,

\[
\langle g,\mathcal E^{2r}g\rangle
-\langle g,(\mathcal E^*)^r\mathcal E^rg\rangle
=-2\|P_-\mathcal E^rg\|_2^2.
\tag{26}
\]

At two carriers and $r=1$, that note evaluates the complete difference as $d_a(\cos4\eta-1)$, with $d_a=c_a^2(4c_a-1)/(9a^8)>0$. The two first-column scalar rank laws agree, but their multiplicity states carry different relative phases. This proves that the missing matrices in (11) affect the actual source, rather than merely recording an unused basis degeneracy.

## Remaining comparison

Equations (11)–(13) give an exact positive matrix evolution for the multiple-carrier source; (20)–(21) supply a nontrivial integrable ordering cancellation; and (22)–(25) permit a controlled cutoff without losing large-rank excursions and returns. These statements go beyond the scalar one-carrier recurrence while preserving its positive interpretation.

The remaining task is to estimate the multiplicity effects $\mathsf D_\ell$ against the actual positive states on the source band selected by the nonabelian seam bound, or to control the corresponding reversed-return norm in (26). No estimate here proves equality of the fundamental and calibrated Casimir means. The positive current-scheduling frontier from the later research-atlas-cache attempt is unchanged; this construction retains signed coherent information outside that certificate rather than repeating its optimization.
