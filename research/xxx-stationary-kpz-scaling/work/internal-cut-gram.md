# Internal cut residual

Date: 2026-10-29. Status: exact local auxiliary algebra and finite-transfer Gram identities, not independently reviewed. No numerical computation was performed.

## Result

The transverse scalar cut insertion from [the internal-gauge note](internal-current-gauge.md) has an explicit two-site residual depending only on differences of its auxiliary-spin weights. The unweighted cut family cannot improve the midpoint current because of the [reflection/time-reversal obstruction](internal-gauge-parity.md). A cut-position-antisymmetric family survives that obstruction. Its density Gram reduces to a finite singlet-matrix expression below; no long Pauli-word expansion is needed.

The separate [low-weight current calculation](antisymmetric-cut-current.md) subsequently rules out an \(O(a^{-2})\) full-current norm for this entire linear cut-position family, including arbitrary scalar Casimir weights. The formulas below remain exact: they supply the local residual and finite Gram data for more general internal constructions, without requiring an unnecessary optimization of a family already excluded by one output sector.

## Auxiliary convention

Let \(s=a-1/2\), \(\tau=-(\lambda^2+a^2)\), and define

\[
\boldsymbol J=\boldsymbol s_1+\boldsymbol s_2,
\qquad \boldsymbol D=\boldsymbol s_1-\boldsymbol s_2,
\qquad U=\boldsymbol J^2.
\]

Use the right-vacuum ordering of the local paired Lax product. Its physical Pauli coefficients are

\[
X^0=I+\frac{U}{2\tau},
\qquad
X^a=\frac1\tau\left(\frac14[U,D^a]-\frac12D^a+i\lambda J^a\right).
\tag{1}
\]

Here \(\tfrac14[U,D^a]=i(\boldsymbol s_1\times\boldsymbol s_2)^a\). The spin-zero auxiliary vector is annihilated by every \(X^a\), \(a=x,y,z\). Exchanging the paired rows gives the opposite endpoint convention; the following formulas use (1) consistently.

For the common spectral derivative with the normalization held fixed,

\[
Y^0=\frac{2i\lambda}{\tau}I,
\qquad Y^a=\frac1\tau J^a.
\tag{2}
\]

The local Sutherland identity in the task's normalization is

\[
i[h_{12},X_1X_2]
=\frac i2(X_1Y_2-Y_1X_2).
\tag{3}
\]

Take \(A=f(U)\), with real values \(f_j=f(j(j+1))\), and put

\[
K^\alpha=[X^\alpha,A].
\tag{4}
\]

Then \(K^0=0\), \([Y^\alpha,A]=0\), and \(\boldsymbol K\cdot\boldsymbol J=0\). The last equality follows because \(\sum_aX^aJ^a=i\lambda U/\tau\), which commutes with \(A\).

## Explicit spin transition

Let \(P_j\) project onto total auxiliary spin \(j\). On the nonvacuum sector \(j=1,\ldots,2a-1\), \(\boldsymbol D\) connects only neighboring spins. Equation (1) gives

\[
P_{j+1}X^aP_j=\frac{j}{2\tau}P_{j+1}D^aP_j,
\qquad
P_{j-1}X^aP_j=-\frac{j+1}{2\tau}P_{j-1}D^aP_j,
\]

\[
P_jX^aP_j=\frac{i\lambda}{\tau}P_jJ^aP_j.
\tag{5}
\]

Therefore

\[
\boxed{
\begin{aligned}
P_{j+1}K^aP_j
&=\frac{j(f_j-f_{j+1})}{2\tau}P_{j+1}D^aP_j,\\
P_{j-1}K^aP_j
&=-\frac{(j+1)(f_j-f_{j-1})}{2\tau}P_{j-1}D^aP_j,\\
P_jK^aP_j&=0.
\end{aligned}
}
\tag{6}
\]

Thus the optimization involves only nearest-neighbor differences of the scalar sequence \(f_j\), with known SU(2) vector matrix elements. Two simple choices reduce further:

\[
A=U:\qquad K^a=-\frac1\tau D^aU,
\tag{7}
\]

\[
A=U^{-1}\text{ on }\operatorname{ran}(1-P_0):
\qquad (1-P_0)K^a(1-P_0)
=\frac1\tau U^{-1}(1-P_0)D^a(1-P_0).
\tag{8}
\]

For (8), set \(f_0=0\). The exceptional transition into spin zero is irrelevant to the endpoint contractions: once the right-vacuum transfer enters spin zero, it cannot return to the nonvacuum endpoint. Both choices have polynomially bounded auxiliary norm.

## Two-site residual

Define

\[
Z_A=i[h_{12},X_1AX_2]
-\frac i2(X_1AY_2-Y_1AX_2).
\tag{9}
\]

Because \([Y,A]=0\), equation (3) gives the equivalent expressions

\[
\boxed{
Z_A=i[h_{12},K_1X_2]-\frac i2K_1Y_2
=-i[h_{12},X_1K_2]-\frac i2Y_1K_2.
}
\tag{10}
\]

Write \(Z_A=\sum_{\alpha,\beta}Z_A^{\alpha\beta}\sigma_1^\alpha\sigma_2^\beta\). Direct Pauli commutation, followed by (3), yields

\[
\boxed{
\begin{aligned}
Z_A^{00}&=0,\\
Z_A^{a0}&=\frac\lambda\tau K^a
+\frac12\sum_{b,c}\epsilon_{bca}K^bX^c,\\
Z_A^{0a}&=-\frac12\sum_{b,c}\epsilon_{bca}K^bX^c,\\
Z_A^{ab}&=-\frac12\sum_c\epsilon_{abc}K^cX^0
-\frac{i}{2\tau}K^aJ^b.
\end{aligned}
}
\tag{11}
\]

All auxiliary products have the displayed order. In particular no commutation of \(K\) with \(X\) or \(J\) is assumed.

For an irreducible physical decomposition, write

\[
Z_A=\boldsymbol V_+\cdot(\boldsymbol\sigma_1+\boldsymbol\sigma_2)
+\boldsymbol V_-\cdot(\boldsymbol\sigma_1-\boldsymbol\sigma_2)
+\boldsymbol W\cdot(\boldsymbol\sigma_1\times\boldsymbol\sigma_2)
+\sum_{a,b}Q_{ab}\mathcal Q_{ab},
\]

\[
\mathcal Q_{ab}=\frac{\sigma_1^a\sigma_2^b+\sigma_1^b\sigma_2^a}{2}
-\frac{\delta_{ab}}3\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2.
\]

Then

\[
\boxed{
\begin{aligned}
V_+^a&=\frac\lambda{2\tau}K^a,\\
V_-^a&=\frac\lambda{2\tau}K^a
+\frac12(\boldsymbol K\times\boldsymbol X)^a,\\
W^a&=-\frac12K^aX^0
-\frac{i}{4\tau}(\boldsymbol K\times\boldsymbol J)^a,\\
Q_{ab}&=-\frac{i}{4\tau}(K^aJ^b+K^bJ^a).
\end{aligned}
}
\tag{12}
\]

The rank-two coefficient is traceless because \(\boldsymbol K\cdot\boldsymbol J=0\). Both physical scalar channels, \(I\) and \(\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2\), vanish. This identifies the exact local residual sectors; their presence alone is not a lower bound on the complete gauge-modified current, since different placements can interfere.

## Antisymmetric cut position

For a word of exact span \(r\), let

\[
C_{A;r,j}=a\langle\psi_{\alpha_1}|
X^{\alpha_2}\cdots X^{\alpha_j}A
X^{\alpha_{j+1}}\cdots X^{\alpha_{r-1}}
|\psi_{\alpha_r}\rangle,
\qquad 1\leq j\leq r-1.
\]

Define the new gauge coefficient

\[
\boxed{b^-_{A;r}=\sum_{j=1}^{r-1}(2j-r)C_{A;r,j}.}
\tag{13}
\]

Reflection reverses the cut weight. This changes the reflection/time-reversal parity that obstructs the unweighted family. Hermitian and the appropriate reflection projections can be imposed when selecting a gauge for the reflection-odd charge.

A discrete summation by parts removes the cut sum in favor of one vector insertion:

\[
\boxed{
b^-_{A;r}
=a\sum_{\ell=2}^{r-1}(\ell-1)(r-\ell)
\langle\psi_{\alpha_1}|
X^{\alpha_2}\cdots K^{\alpha_\ell}\cdots X^{\alpha_{r-1}}
|\psi_{\alpha_r}\rangle.
}
\tag{14}
\]

Indeed, moving \(A\) past the \(\ell\)-th tensor changes its insertion by \(K^{\alpha_\ell}\), and the coefficient of each cut is the adjacent difference of \((\ell-1)(r-\ell)\). Constants \(f_j\) on the nonvacuum sector give zero. One may therefore subtract \(f_1\) without changing (13).

The range bound from the internal-gauge note gives, on \(\lambda=a\),

\[
\|b^-_{A;r}\|_2
\leq \frac{r^2}{2}\sqrt{p_{a,2}}\,\|A\|
(1-\gamma_a)^{(r-2)/2}.
\tag{15}
\]

Thus (13) remains an admissible HS-quasilocal gauge with polynomial range moments whenever \(\|A\|\) grows polynomially in \(a\).

For a finite product of ordinary \(X\) tensors with an interior \(K\) insertion at site \(\ell\), (10) makes all commutators away from that site telescope. The two adjacent bonds leave \(+Z_A\) to its right and \(-Z_A\) to its left, together with the ordinary outer \(Y\) boundary terms. For weighted insertions \(w_\ell K_\ell\), the bulk coefficient at bond \(n,n+1\) is therefore

\[
(w_n-w_{n+1})Z_A.
\tag{16}
\]

For the weights in (14), \(w_n-w_{n+1}=2n-r\). The endpoint terms must be retained when applying this identity to the charge-density series; dropping them would discard part of the full current.

## Finite-matrix Gram

The complete density Gram of (13) can be calculated without resolving individual words. First give the cut after \(\ell\) of the \(n=r-2\) interior tensors the weight \(u^\ell v^{n-\ell}\), and denote the resulting gauge by \(b_A(u,v)\). Then

\[
b_A^-=(u\partial_u-v\partial_v)b_A(u,v)\big|_{u=v=1}.
\tag{17}
\]

On the ray \(\lambda=a\), let \(T=\mathbb T_a\) be the positive \((2a-1)\)-dimensional nonvacuum singlet transfer from the locality-rate note, let \(e=e_1\), and put

\[
R(x)=(I-xT)^{-1},
\qquad F_A=\operatorname{diag}(f_1,\ldots,f_{2a-1}),
\qquad p_2=\frac{(a^2-1/4)^2}{12a^6}.
\]

For real generating variables near one, the exact cross Gram is

\[
\boxed{
\begin{aligned}
G_{AB}(u,v;u',v')=p_2e^{\mathsf T}R(uu')
\big[&F_AF_B
+F_A(vu'T)R(vu')F_B\\
&+F_B(uv'T)R(uv')F_A\big]
R(vv')e.
\end{aligned}
}
\tag{18}
\]

The three terms correspond to coincident cuts, the first cut lying to the left, and the second cut lying to the left. For example, a positive separation of \(m\) interior tensors contributes \((vu'T)^m\), whose sum is \((vu'T)R(vu')\). A scalar insertion on either copy acts diagonally in this singlet basis, which is why no enlarged auxiliary representation is needed.

Set

\[
R=(I-T)^{-1},\qquad R_1=R^2-R,
\qquad R_2=2R^3-3R^2+R,
\]

\[
H_{AB}=F_ARF_B+F_BRF_A-F_AF_B.
\]

Applying the two antisymmetric derivatives in (17) to (18) gives the explicit finite-matrix answer

\[
\boxed{
\begin{aligned}
(b_A^-,b_B^-)_0=p_2e^{\mathsf T}\big[&
R_2H_{AB}R+RH_{AB}R_2-2R_1H_{AB}R_1\\
&-R(F_AR_2F_B+F_BR_2F_A)R
\big]e.
\end{aligned}
}
\tag{19}
\]

As a check built into the derivation, substituting either constant sequence \(F=cI\) makes its corresponding antisymmetric gauge zero, and (19) vanishes. The same ordered-cut construction applies to mixed rapidities by using the corresponding mixed density transfer. Such mixed terms are needed when forming the reflection projection; a same-rapidity Gram alone must not be substituted for that projected norm.

## Full-current implication

The exact gauge-modified current is

\[
j_A=j_{\rm mid}-\delta b_A^-,
\qquad
\|j_A\|_0^2
=\|j_{\rm mid}\|_0^2
-2\operatorname{Re}(j_{\rm mid},\delta b_A^-)_0
+\|\delta b_A^-\|_0^2.
\tag{20}
\]

Equations (6), (11), and (16) give its local auxiliary source, including its physical tensor channels. Equation (19) controls the gauge density, not the last two terms of (20). Those require the residual and endpoint insertions in the Gram contractions. A cancellation claim cannot follow from the density Gram alone.

The separate low-weight calculation instead resolves the required negative conclusion without evaluating the whole of (20). It proves a strictly positive asymptotic lower bound on the optimized full current throughout (13), using only an explicit weight-four output sector. In that sector all choices of \(f\), including (7)–(8), enter through \(f_2-f_1\). Thus a global optimization within (13) cannot attain the requested \(a^{-2}\) scale.

A next construction must add physical cut-position dependence beyond \(2j-r\), or additional internal insertions. The generating-variable method in (17)–(19) extends to higher cut moments by taking more derivatives, while (11) continues to supply the local one-cut residual. A proof of a small full current and a finite-momentum modulus for such an enlarged class remains open.
