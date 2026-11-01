# A two-carrier source coherence and its exact counting spread

Date: 2026-11-01. Status: exact finite-network identity and explicit multiplicity calculation, not independently reviewed. No numerical computation was performed.

Two carrier columns can have identical one-column source-spin probabilities and different next-column Casimir means. The missing information is an explicit imaginary coherence between two copies of the rank-one representation. For two equal spin-$s$ carriers at zero rapidity, keeping that coherence gives the complete two-column counting identity

\[
\boxed{
\chi_{\rm same}(\eta)-\chi_{\rm opp}(\eta)
=d_a[\cos(4\eta)-1],\qquad
d_a=\frac{c^2(4c-1)}{9a^8},\quad
c=a^2-\frac14.
}
\tag{1}
\]

The first network has two columns in the same carrier order; the second reverses the first column and keeps the second fixed. Equation (1) is a positive mean-preserving spread of the transferred magnetization from zero to $\pm4$. It supplies a concrete signed source comparison and shows why a scalar source-rank recurrence cannot replace the multiplicity matrices once several carriers are retained.

The result concerns these finite networks. Repeated contacts in the full mixed-flow network are not assumed independent.

## Column and source convention

Let $S_1,S_2$ be independent spin-$s$ auxiliary factors, with

\[
a=s+\frac12\geq1,\qquad c=s(s+1),\qquad
\chi_a=\frac c3.
\]

At one physical qubit put

\[
U_i=\frac{1/2+\sigma\cdot S_i}{a},\qquad
V=U_2U_1,\qquad V^{\rm rev}=U_1U_2=V^*.
\tag{2}
\]

The two untwisted auxiliary channels are

\[
\mathcal E(X)=\operatorname{tr}_{1/2}[V^*(I\otimes X)V],
\qquad
\mathcal E^{\rm rev}=\mathcal E^*.
\tag{3}
\]

Here the last adjoint is in normalized Hilbert–Schmidt space. Let $\Pi$ interchange the two auxiliary factors and also denote the induced unitary on their operator space. Then

\[
\boxed{\mathcal E^*=\Pi\mathcal E\Pi.}
\tag{4}
\]

Write $K=S_1+S_2$, $X=S_1\cdot S_2$, and $C=S_1\times S_2$. The Pauli expansion of the column is exactly

\[
V=I\otimes A+\sum_\alpha\sigma^\alpha\otimes B_-^\alpha,
\]

\[
\boxed{
A=\frac{1/4+X}{a^2},\qquad
B_\mp^\alpha=\frac{K^\alpha/2\mp iC^\alpha}{a^2}.
}
\tag{5}
\]

Reversing the column replaces $B_-$ by $B_+$ and leaves $A$ unchanged. These are Kraus operators of the channels in (3); they retain the coherent scalar and vector terms inside each operator.

On normalized auxiliary operator Hilbert space, the one-column source density is

\[
\rho_\mp=|A\rangle\langle A|
+\sum_\alpha|B_\mp^\alpha\rangle\langle B_\mp^\alpha|.
\tag{6}
\]

Each has trace one. The scalar $A$ has rank zero, and the $B$ family has rank one under simultaneous auxiliary rotations. Since $K$ and $C$ are orthogonal in tracial inner product,

\[
\boxed{
p_0^{(1)}=\frac{1/16+c^2/3}{a^4},\qquad
p_1^{(1)}=\frac{c/2+2c^2/3}{a^4},\qquad
p_r^{(1)}=0\quad(r\geq2),
}
\tag{7}
\]

for both orientations. Nevertheless the source densities differ:

\[
\boxed{
\rho_- -\rho_+
=\frac{i}{a^4}\sum_\alpha
\left(|K^\alpha\rangle\langle C^\alpha|
-|C^\alpha\rangle\langle K^\alpha|\right).
}
\tag{8}
\]

Thus the earliest difference is a multiplicity coherence entirely within total source rank one. Changing scalar rank probabilities cannot record it.

## Reflection identity for the complete counting field

Let $g_\eta=e^{2i\eta K^z}$. The [endpoint-twist identity](fusion-seam-contact.md#exact-endpoint-twist-for-a-composite-train) gives, for two fresh physical sites,

\[
\chi_{\rm same}(\eta)
=\langle g_\eta^*,\mathcal E^2g_\eta^*\rangle,
\qquad
\chi_{\rm opp}(\eta)
=\langle g_\eta^*,\mathcal E^*\mathcal Eg_\eta^*\rangle.
\tag{9}
\]

These are the actual tracial echoes counting the sum of the two physical Pauli magnetizations. The second formula corresponds to an initially reversed column followed by the fixed forward column. Both are positive endpoint-counting characteristic functions.

Because $\Pi g_\eta=g_\eta$, put $Y_\eta=\mathcal E(g_\eta^*)$ and $P_-=(I-\Pi)/2$. Equations (4) and (9) imply

\[
\boxed{
\chi_{\rm same}(\eta)-\chi_{\rm opp}(\eta)
=\langle\Pi Y_\eta,Y_\eta\rangle-\|Y_\eta\|_2^2
=-2\|P_-Y_\eta\|_2^2\leq0.
}
\tag{10}
\]

This reflection identity is more general than the explicit two-carrier evaluation. For any zero-rapidity equal-carrier train with $\mathcal E_N^*=\Pi\mathcal E_N\Pi$, and any positive integer $q$,

\[
\boxed{
\langle g^*,\mathcal E_N^{2q}g^*\rangle
-\langle g^*,(\mathcal E_N^*)^q\mathcal E_N^qg^*\rangle
=-2\|P_-\mathcal E_N^qg^*\|_2^2.
}
\tag{11}
\]

Here $g=e^{2i\eta\sum_iS_i^z}$ is reversal invariant. The pointwise characteristic-function ordering in (11) is exact. By itself it is not a general convex-order theorem; the explicit law (1) below supplies that stronger conclusion for two carriers and two columns.

Let $\mathfrak C$ denote the source Casimir mean, so the transferred-charge variance equals $4\mathfrak C/3$. Since $g_\eta^*=I-2i\eta K^z+O(\eta^2)$, (10) gives

\[
\boxed{
\mathfrak C_{\rm same}-\mathfrak C_{\rm opp}
=12\|P_-\mathcal E(K^z)\|_2^2.
}
\tag{12}
\]

Thus the signed curvature difference is already a positive finite-channel norm. It is not inferred from an unfiltered generator estimate.

## Explicit antisymmetric return

Let $r_a=1-a^{-2}$ and introduce the traceless quadrupole on carrier $i$,

\[
Q_i^{\alpha\beta}
=\frac12\{S_i^\alpha,S_i^\beta\}-\chi_a\delta_{\alpha\beta}I.
\]

A direct one-site trace gives

\[
\mathcal E(S_1^\alpha)=r_aS_1^\alpha,
\]

\[
\mathcal E(S_2^\alpha)
=r_aS_2^\alpha+
\frac{2c}{a^4}S_1^\alpha
-\frac1{a^4}\sum_\beta
S_1^\beta\{S_2^\beta,S_2^\alpha\}.
\]

Consequently

\[
\boxed{
\mathcal E(K^\alpha)
=r_aK^\alpha+\frac{4\chi_a}{a^4}S_1^\alpha
-\frac2{a^4}\sum_\beta S_1^\beta Q_2^{\alpha\beta}.
}
\tag{13}
\]

This is also the first endpoint action of the exact two-carrier channel in [the residual-channel calculation](residual-carrier-channel.md). Taking its part antisymmetric under carrier reversal gives

\[
P_-\mathcal E(K^\alpha)
=\frac1{a^4}\left[
2\chi_a(S_1^\alpha-S_2^\alpha)
-\sum_\beta
(S_1^\beta Q_2^{\alpha\beta}-Q_1^{\alpha\beta}S_2^\beta)
\right].
\tag{14}
\]

The four terms in brackets have local tensor-rank pairs $(1,0),(0,1),(1,2),(2,1)$, so they are mutually orthogonal. The needed norms are

\[
\|S_1^\alpha-S_2^\alpha\|_2^2=2\chi_a,
\qquad
\left\|\sum_\beta S_1^\beta Q_2^{\alpha\beta}\right\|_2^2
=\frac{c^2(4c-3)}{54}.
\tag{15}
\]

For the second identity, rotational invariance and the spin fourth moment give

\[
\operatorname{tr}_s(Q^{\alpha\beta}Q^{\gamma\delta})
=\frac{c(4c-3)}{60}
\left(\delta_{\alpha\gamma}\delta_{\beta\delta}
+\delta_{\alpha\delta}\delta_{\beta\gamma}
-\frac23\delta_{\alpha\beta}\delta_{\gamma\delta}\right).
\]

Contract with $\operatorname{tr}_s(S^\beta S^\gamma)=\chi_a\delta_{\beta\gamma}$ to obtain (15). Inserting these norms in (14) proves

\[
\boxed{
\|P_-\mathcal E(K^\alpha)\|_2^2
=\frac{c^2(4c-1)}{9a^8}=d_a.
}
\tag{16}
\]

It follows that

\[
\boxed{
\mathfrak C_{\rm same}-\mathfrak C_{\rm opp}=12d_a,
\qquad
V_{\rm same}-V_{\rm opp}=16d_a.
}
\tag{17}
\]

The individual same-orientation mean is also elementary:

\[
\mathfrak C_{\rm same}
=12\chi_a(1-r_a^2)-\frac{48r_a\chi_a^2}{a^4},
\qquad
\mathfrak C_{\rm opp}=\mathfrak C_{\rm same}-12d_a.
\tag{18}
\]

Indeed $\langle K,\mathcal E^2K\rangle
=\langle\Pi\mathcal EK,\mathcal EK\rangle
=2\chi_ar_a^2+8r_a\chi_a^2/a^4$ by the same orthogonal rank decomposition, while $\mathfrak C=6[2\chi_a-\operatorname{Re}\langle K,\mathcal E^2K\rangle]$.

## Complete counting spread

To determine the whole difference in (1), not merely its curvature, resolve the two-column source into ranks zero, one and two. Those are the only possible source ranks because each physical column contributes scalar and vector Kraus operators.

The rank-zero output weight is particularly simple. Products containing one $A$ and one $B$ have rank one. The scalar part of a product of two vector Kraus operators is obtained by its Cartesian contraction. Hence

\[
\begin{aligned}
p_{0,\rm same}^{(2)}
&=\|A^2\|_2^2+
\frac13\left\|\sum_\alpha B_-^\alpha B_-^\alpha\right\|_2^2,\\
p_{0,\rm opp}^{(2)}
&=\|A^2\|_2^2+
\frac13\left\|\sum_\alpha B_-^\alpha B_+^\alpha\right\|_2^2.
\end{aligned}
\tag{19}
\]

The exact scalar identities

\[
K\cdot C=C\cdot K=0,\qquad
C^2=c^2-X^2-X,\qquad K^2=2c+2X
\]

give

\[
\sum_\alpha B_-^\alpha B_-^\alpha
=\frac{F(X)}{a^4},\quad
F(X)=X^2+\frac32X+\frac c2-c^2,
\]

\[
\sum_\alpha B_-^\alpha B_+^\alpha
=\frac{G(X)}{a^4},\quad
G(X)=-X^2-\frac12X+\frac c2+c^2.
\tag{20}
\]

Since $F+G=X+c$ and $F-G=-2C^2$, the difference of their squared norms only needs the first three moments of $X$. Product spin trace gives

\[
\tau(X)=0,\qquad \tau(X^2)=\frac{c^2}{3},\qquad
\tau(X^3)=-\frac{c^2}{6},
\]

\[
\tau[(X+c)C^2]=\frac{c^2(4c-1)}6.
\]

Therefore (19) yields

\[
\boxed{p_{0,\rm same}^{(2)}-p_{0,\rm opp}^{(2)}=-d_a.}
\tag{21}
\]

Normalization and the Casimir difference (17) now determine the other two source weights:

\[
\boxed{
\Delta p_0=-d_a,\qquad
\Delta p_1=-\frac32d_a,\qquad
\Delta p_2=\frac52d_a,
}
\tag{22}
\]

where $\Delta$ means same minus opposite orientation. Insert (22) into the normalized SU(2) character expansion. Using the characters $1$, $1+2\cos(2\eta)$, and $1+2\cos(2\eta)+2\cos(4\eta)$ gives exactly (1).

Let $\mathsf P_{\rm same},\mathsf P_{\rm opp}$ be the physical two-measurement laws of the transferred Pauli magnetization. Fourier uniqueness gives the stronger probability-law statement

\[
\boxed{
\mathsf P_{\rm same}-\mathsf P_{\rm opp}
=\frac{d_a}{2}\left(\delta_4+\delta_{-4}-2\delta_0\right).
}
\tag{23}
\]

For every convex test $\varphi$, its expectation therefore increases by $\frac{d_a}{2}[\varphi(4)+\varphi(-4)-2\varphi(0)]\geq0$. This is an exact convex-order comparison. Every even counting moment changes by $4^{2q}d_a$ at order $2q$, and every odd moment remains zero.

## Smallest dephasing example

At $a=1$, the two auxiliary spins are qubits and $d_a=1/8$. Both one-column source distributions have $(p_0,p_1)=(1/4,3/4)$, but (18) gives

\[
\boxed{\mathfrak C_{\rm same}=3,\qquad
\mathfrak C_{\rm opp}=\frac32.}
\tag{24}
\]

The complete echoes are $\cos^4\eta$ and $\cos^2\eta$, respectively, in agreement with the exact swap circuits and (1). These two actual unitary histories, followed by the same second column, already prove that the scalar source-rank probabilities do not determine the next source probabilities.

For an explicit multiplicity-dephasing calculation, write auxiliary Pauli vectors as $\tau_1,\tau_2$. Use the normalized scalar basis $I$, $\tau_1\cdot\tau_2/\sqrt3$, and vector copies

\[
f_1^\alpha=\tau_1^\alpha,\qquad
f_2^\alpha=\tau_2^\alpha,\qquad
f_3^\alpha=(\tau_1\times\tau_2)^\alpha/\sqrt2.
\]

The one-column Kraus coefficients are

\[
A=\frac{I+\tau_1\cdot\tau_2}{4},\qquad
B_-^\alpha=\frac{f_1^\alpha+f_2^\alpha-i\sqrt2f_3^\alpha}{4}.
\tag{25}
\]

Let $\Phi$ be the operator-state channel of the next forward column and $\mathcal G=\Phi^*(J^2)$ its Casimir observable. A complete dephasing between these multiplicity copies retains the following diagonal data:

| Copy | Aggregated weight | Diagonal value of $\mathcal G$ |
| --- | --- | --- |
| Scalar $I$ | $1/16$ | $3/2$ |
| Scalar $\tau_1\cdot\tau_2/\sqrt3$ | $3/16$ | $3/2$ |
| Vector $f_1$ | $3/16$ | $7/2$ |
| Vector $f_2$ | $3/16$ | $3/2$ |
| Vector $f_3$ | $6/16$ | $5/2$ |

To obtain these values directly, the swap channel obeys $\mathcal E(K)=S_1$ and $\mathcal E(K^2)=3I/2$. Thus

\[
\mathcal G=\frac32I+R_{K^2}-2L_{S_1}\cdot R_K.
\]

On local tensor ranks $(r_1,r_2)$ coupled to total rank $r$, its diagonal is

\[
\frac32+\frac12r_1(r_1+1)
-\frac12r_2(r_2+1)+\frac12r(r+1).
\tag{26}
\]

The weighted sum in the table is $9/4$. The only off-diagonal term needed for the difference is

\[
\langle f_3^\alpha,\mathcal Gf_1^\alpha\rangle=-i\sqrt2.
\]

Its contraction with the coherence in (25) adds $1/4$ per component, hence $3/4$ in total. Reversing the first column changes that sign. Therefore

\[
\boxed{
\mathfrak C_{\rm dephased}=\frac94,\qquad
\mathfrak C_{\rm same}=\frac94+\frac34,\qquad
\mathfrak C_{\rm opp}=\frac94-\frac34.
}
\tag{27}
\]

The dephased state is an illustrative positive operator-state modification; it need not itself be the Choi state of a physical unital channel. The two undephased orientation histories are physical unitary networks, so the nonclosure conclusion does not rely on treating that artificial dephasing as a microscopic dynamics. Their equal mixture also retains valid channel marginals and has mean $9/4$.

## Large-spin order and remaining use

The exact coefficient has the large-spin behavior

\[
\boxed{d_a=\frac4{9a^2}+O(a^{-4}).}
\tag{28}
\]

Thus a single two-column orientation interference is small at large $a$, but its coefficient and sign are explicit. The two genuine inputs have equal one-column scalar source probabilities and different rank-one multiplicity matrices, and the fixed next column distinguishes them. A rank-only Markov extension of the one-carrier recurrence cannot reproduce both.

The reflection norm (11) remains available for longer or larger equal-carrier trains. Evaluating or bounding its antisymmetric return with the full multiplicity sector retained is a concrete continuation target. Equation (28) cannot be multiplied by an uncontrolled number of network vertices: later contacts share carriers and source coherences. No long-time Hamiltonian comparison or stationary KPZ profile is inferred from this finite convex-order identity.
