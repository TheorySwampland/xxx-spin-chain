# Reflection and time reversal of an internal gauge

Date: 2026-10-29. Status: exact auxiliary-algebra obstruction, not independently reviewed. No numerical computation was performed.

The real scalar one-cut gauge in [the internal-current construction](internal-current-gauge.md), summed uniformly over all cuts of each word, cannot reduce the midpoint full-current norm. Its correction is exactly orthogonal to that current:

\[
\boxed{\operatorname{Re}(j_{\rm mid},\delta b_A)_0=0,
\qquad \delta=i[H,\cdot].}
\tag{1}
\]

This holds for every auxiliary Casimir insertion $A=f(J^2)$, after taking a Hermitian density component. It therefore holds for any finite family and any real coefficients:

\[
\boxed{
\left\|j_{\rm mid}-\sum_\alpha c_\alpha\delta b_{A_\alpha}\right\|_0^2
=D_{\rm mid}
+\left\|\sum_\alpha c_\alpha\delta b_{A_\alpha}\right\|_0^2
\geq D_{\rm mid}.
}
\tag{2}
\]

An antisymmetric cut weight avoids this particular obstruction. Its first sector that could change the reflection-odd charge's leading even-weight current is a five-spin density with intermediate auxiliary spin two. Only the difference $f(6)-f(2)$ enters that first sector. This identifies a concrete next family, without claiming a reduced current norm for it.

## Auxiliary order and transpose

Fix the auxiliary ordering in which the normalized doubled tensor satisfies the right-vacuum condition $\mathbb X^\alpha|0\rangle=0$ for $\alpha=x,y,z$. The density matrix product has spin-one endpoints. Put

\[
\tau=-(\lambda^2+a^2),\qquad
J=S_1+S_2,\qquad D=S_1-S_2,
\]

and let $P_j$ project onto total auxiliary spin $j$. The vector tensor's reduced blocks in this order are

\[
P_j\mathbb X^\alpha P_j
=\frac{i\lambda}{\tau}P_jJ^\alpha P_j,
\]

\[
P_{j+1}\mathbb X^\alpha P_j
=\frac{j}{2\tau}P_{j+1}D^\alpha P_j,
\qquad
P_{j-1}\mathbb X^\alpha P_j
=-\frac{j+1}{2\tau}P_{j-1}D^\alpha P_j.
\tag{3}
\]

The identity component is $\mathbb X^0=I-\nu J^2/2$, with $\nu=(\lambda^2+a^2)^{-1}$. These are the local doubled-tensor blocks underlying [the internal-current note](internal-current-gauge.md), in the stated right-vacuum orientation. Reversing the auxiliary order exchanges the endpoint convention and reciprocates the intertwiner below; mixing those conventions would give incorrect intermediate signs.

Let $t$ be the transpose associated with the SU(2)-invariant bilinear form on $V_s\otimes V_s$. It reverses products and obeys

\[
(S_i^\alpha)^t=-S_i^\alpha,
\qquad (J^\alpha)^t=-J^\alpha,
\qquad (D^\alpha)^t=-D^\alpha,
\qquad P_j^t=P_j.
\]

This transpose is linear, rather than a Hermitian adjoint. On the nonvacuum subspace define

\[
\boxed{G=\sum_{j=1}^{2s}(-1)^j j(j+1)P_j.}
\tag{4}
\]

It is invertible there. Applying $t$ to (3) gives the exact reversal identity

\[
\boxed{
(\mathbb X^0)^t=\mathbb X^0,
\qquad
(\mathbb X^\alpha)^t=-G\mathbb X^\alpha G^{-1}
\quad(\alpha=x,y,z).
}
\tag{5}
\]

For example, the upward block of the transposed tensor is $(j+2)D_{j+1,j}/(2\tau)$. The same block on the right of (5) is

\[
-\frac{G_{j+1}}{G_j}\frac j{2\tau}D_{j+1,j}
=\frac{j+2}{2\tau}D_{j+1,j},
\]

since $G_{j+1}/G_j=-(j+2)/j$. The diagonal block follows from $(J^\alpha)^t=-J^\alpha$. This proves (5) without a large-spin limit.

Only the nonvacuum restriction is needed. An internal path reaching auxiliary spin zero cannot return to the left spin-one endpoint: identities preserve zero, and a later vector tensor annihilates it. Such paths have zero density coefficient. The same statement holds with $A=f(J^2)$ and $f(0)=0$ inserted at a cut.

## Reversal of the cut insertion

For a physical word of exact span $r$, write the cut coefficient from the internal-current note as

\[
b_{A;r,j}^{\alpha_1\ldots\alpha_r}
=a\langle\psi_{\alpha_1}|
\mathbb X^{\alpha_2}\cdots\mathbb X^{\alpha_j}
A
\mathbb X^{\alpha_{j+1}}\cdots\mathbb X^{\alpha_{r-1}}
|\psi_{\alpha_r}\rangle,
\quad 1\leq j\leq r-1.
\tag{6}
\]

The endpoints are nonidentity; let $n$ be the total number of nonidentity physical labels in the word. For a scalar Casimir insertion,

\[
A^t=A,\qquad [A,G]=0.
\tag{7}
\]

Transpose the auxiliary matrix element in (6), use (5), and cancel neighboring factors of $G$ and $G^{-1}$. Both endpoints lie in the same spin-one sector, where $G=-2I$, so the remaining endpoint factors cancel as well. Each of the $n-2$ nonidentity internal matrices supplies one minus sign. The two endpoint transformations supply no net sign because the invariant spin-one pairing is symmetric. Thus

\[
\boxed{
b_{A;r,r-j}^{\alpha_r\ldots\alpha_1}
=(-1)^n b_{A;r,j}^{\alpha_1\ldots\alpha_r}.
}
\tag{8}
\]

After summing over all cuts, reflection $\mathsf R$ therefore acts on the Pauli-weight-$n$ component by

\[
\boxed{\mathsf R b_A^{[n]}=(-1)^n b_A^{[n]}.}
\tag{9}
\]

The same identity applies to the transfer charge without the insertion. It also holds for any cut weight symmetric under $j\leftrightarrow r-j$.

## Hermitian component and time reversal

Physical spin time reversal $\Theta$ is antiunitary and sends every Pauli spin to its negative. A Hermitian operator has real coefficients in the Hermitian Pauli-word basis. On its weight-$n$ component,

\[
\Theta b^{[n]}=(-1)^n b^{[n]}.
\tag{10}
\]

Equations (9) and (10) imply

\[
\boxed{\mathsf R\Theta b_A=b_A}
\tag{11}
\]

for every Hermitian density extracted from (6). No unproved assumption that the raw local cut formula is Hermitian is needed: both $(b_A+b_A^\dagger)/2$ and $(b_A-b_A^\dagger)/(2i)$ inherit (9). Thus multiplying a raw insertion by an imaginary coefficient before taking its Hermitian component cannot change the conclusion. Complex scalar $f$ likewise yields no escape after separating its physical Hermitian components.

The Hamiltonian is invariant under both reflection and spin time reversal. Reflection commutes with $\delta$, while antiunitarity gives $\Theta\delta=-\delta\Theta$. Therefore

\[
\boxed{\mathsf R\Theta(\delta b_A)=-\delta b_A.}
\tag{12}
\]

The midpoint current is instead $\mathsf R\Theta$ even. One can see this from its explicit endpoint formula in [the slow-charge note](slow-charge-current.md): reflection reverses the current orientation and exchanges the two endpoint gauges, while time reversal reverses the sign of $i[H,\cdot]$. The two signs cancel. Equivalently, the midpoint density and the charge satisfy $\mathsf R\Theta q=q$, and the centered continuity equation fixes the same combined symmetry for its full current.

The susceptibility Hilbert space of Hermitian densities is a real Hilbert space. On it $\mathsf R\Theta$ is an isometric involution, so its two eigenspaces are orthogonal. This proves (1) and the full Gram optimization statement (2). The polynomial locality and generator-domain estimates in the internal-current note justify the commutators; the symmetry itself is exact for every finite auxiliary spin.

## Low-weight form

The first few Pauli weights make the obstruction concrete. Let $f_1=f(2)$. A two-spin word and a three-spin word can only carry auxiliary spin one between their endpoints. The uniform cut sum therefore gives

\[
b_A^{[2]}(w)=f_1(r-1)q^{[2]}(w),
\qquad
b_A^{[3]}(w)=f_1(r-1)q^{[3]}(w).
\tag{13}
\]

In particular the three-spin density remains a reflection-odd chirality kernel, just as the original charge. Its derivative is also reflection odd, and it cannot cancel the reflection-even weight-four current sector of the odd charge. Higher choices of $f(6),f(12),\ldots$ do not repair this mismatch: equation (9) applies at every weight.

This statement concerns the current correction itself, including all higher-weight terms. It is stronger than a failed truncation to three-spin densities or than a vanishing overlap with one selected current coefficient.

## An antisymmetric cut weight survives

The symmetry obstruction is avoided by the concrete modified insertion

\[
\boxed{
b_A^{\rm asym}
=\sum_{r\geq2}\sum_{j=1}^{r-1}(2j-r)b_{A;r,j}.
}
\tag{14}
\]

Equation (8) now gives

\[
\mathsf R(b_A^{\rm asym})^{[n]}
=-(-1)^n(b_A^{\rm asym})^{[n]},
\qquad
\mathsf R\Theta b_A^{\rm asym}=-b_A^{\rm asym}
\tag{15}
\]

for its Hermitian component. Thus $\delta b_A^{\rm asym}$ is combined-symmetry even and can have a nonzero midpoint-current cross Gram. The extra cut weight costs only a polynomial span factor in the established locality estimate.

If $A$ is constant on the nonvacuum space, (14) vanishes identically: the coefficient is independent of the cut, and $\sum_{j=1}^{r-1}(2j-r)=0$. The same cancellation removes its two- and three-spin sectors for every scalar $A$, because those sectors only carry spin one.

The first nonzero term can occur at Pauli weight four. For the odd charge's even-weight current, however, a correction must come from an odd-weight density, so the first relevant possibility is Pauli weight five. Three internal vector insertions can visit only auxiliary spins one and two before returning to the spin-one endpoint. Thus the first relevant coefficient is proportional to

\[
\boxed{f_2-f_1=f(6)-f(2).}
\tag{16}
\]

There is an explicit geometric form of that factor. Anchor a word at zero with right endpoint $R=r-1$. For one auxiliary path that enters spin two at occupied position $u$ and returns to spin one at occupied position $v>u$, the insertion differs from its constant-spin-one value only on the cuts between $u$ and $v$. Their antisymmetric cut weight sums to

\[
\sum_{\ell=u}^{v-1}(2\ell+1-R)
=(v-u)(u+v-R).
\]

Hence this path's contribution to (14) is its ordinary matrix-product amplitude multiplied by

\[
\boxed{[f(6)-f(2)](v-u)(u+v-R).}
\tag{17}
\]

For $A=J^2$, the difference in (16) is $4$. Formula (17) supplies a specific five-spin source for the next full-current calculation. It is not a claim that its derivative cancels the midpoint sector, and the remaining current norm cannot be inferred from this coefficient alone.
