# Coherent fusion defect and rational transfer vertex

Date: 2026-10-29. Status: exact local algebra and controlled source-weight asymptotic, not independently reviewed. No numerical computation was performed.

The rank-one doubled fusion-path channel can be recoupled exactly into a local \(0\oplus1\) rung basis. Its local generator has an explicit rational Yang–Baxter vertex. This removes global descendant sums from the representation while retaining coherence. The vertex fixes the identity vacuum, but a spin defect branches into an antisymmetric pair. Neither the vacuum cancellation nor large total spin closes a single-defect propagation equation.

The [thermal resolvent note](thermal-resolvent.md) already constructs the resulting Pauli-weight block fraction and its cutoff bounds. The new information here is the local defect vertex, its exact integrable relation, and the unsuppressed adjacent-spin source weight.

## Exact recoupling to local rung spin

In the tracial operator Hilbert space, use the orthonormal one-site basis

\[
|0\rangle=I,\qquad |a\rangle=\sigma^a,\quad a=1,2,3,
\qquad \langle A,B\rangle=\tfrac12\operatorname{Tr}(A^\dagger B).
\]

Under SU(2) conjugation this is \(V_0\oplus V_1\). Recoupling the ket and bra spin at each site first is a unitary change from the doubled fusion basis in [the path note](fusion-path-dynamics.md). Equivalently, after the standard conjugate-spin identification, the identity is a rung singlet and the three Pauli operators are rung triplets.

Let \(\mathcal L=[H,\cdot]=\sum_i\ell_i\), with
\(\ell_i=[\boldsymbol S_i\cdot\boldsymbol S_{i+1},\cdot]\).
For a chosen Cartesian component \(a\), define normalized two-rung vectors

\[
|B_a\rangle=\frac{|a0\rangle+|0a\rangle}{\sqrt2},\qquad
|D_a\rangle=\frac{|a0\rangle-|0a\rangle}{\sqrt2},
\]

\[
|A_a\rangle=\frac1{\sqrt2}
\sum_{b,c}\epsilon_{abc}|bc\rangle.
\tag{1}
\]

Direct Pauli commutation gives

\[
\boxed{
\ell_i|D_a\rangle=i|A_a\rangle,\qquad
\ell_i|A_a\rangle=-i|D_a\rangle,\qquad
\ell_i|B_a\rangle=0.
}
\tag{2}
\]

The vacuum \(|00\rangle\) and the spin-zero and spin-two combinations of two triplets are also annihilated. For example,

\[
\ell_i|a0\rangle
=\frac i2\sum_{b,c}\epsilon_{abc}|bc\rangle,
\qquad
\ell_i|bc\rangle
=\frac i2\epsilon_{bca}(|0a\rangle-|a0\rangle).
\]

Thus \(\ell_i\) has eigenvalues \(0,+1,-1\), with multiplicities \(10,3,3\), and

\[
\ell_i^3=\ell_i.
\tag{3}
\]

It is not a Temperley–Lieb generator: the difference of the two ket/bra TL actions has three eigenvalues rather than the TL projector's two.

Let \(|x,a\rangle\) contain a single triplet at \(x\), and identities elsewhere. Then

\[
\boxed{
4C_L(x-y,t)=
\langle y,a|e^{it\mathcal L}|x,a\rangle.
}
\tag{4}
\]

All total-spin and descendant sums in the previous reduced trace are contained in this local recoupling. The entire evolution stays in total adjoint spin one, but it does not stay in the one-triplet subspace.

## Rational Yang–Baxter vertex

Let \(P_i^{\rm L}\) and \(P_i^{\rm R}\) denote left and right multiplication by the physical nearest-neighbor swap \(P_i\). They commute with one another and separately satisfy the permutation relations. Since the scalar bond offset cancels in a commutator,

\[
\ell_i=\frac12(P_i^{\rm L}-P_i^{\rm R}).
\]

For real \(u\), define the unitary local vertex

\[
\boxed{
\check{\mathbb R}_i(u)
=\frac{(I-iuP_i^{\rm L})(I+iuP_i^{\rm R})}{1+u^2}
=\frac{I-iu\ell_i}{I+iu\ell_i}.
}
\tag{5}
\]

The last quotient denotes multiplication by the inverse. Using (3), it is explicitly

\[
\check{\mathbb R}_i(u)
=I-\frac{2iu}{1+u^2}\ell_i
-\frac{2u^2}{1+u^2}\ell_i^2
=e^{-2i\arctan(u)\ell_i}.
\tag{6}
\]

Each factor in (5) is a normalized rational permutation \(R\)-matrix, with opposite spectral parameters in the two copies. The permutation braid relation proves the additive braided Yang–Baxter identity

\[
\check{\mathbb R}_i(u)
\check{\mathbb R}_{i+1}(u+v)
\check{\mathbb R}_i(v)
=
\check{\mathbb R}_{i+1}(v)
\check{\mathbb R}_i(u+v)
\check{\mathbb R}_{i+1}(u).
\tag{7}
\]

Indeed, the identity holds separately for \(I-iuP_i^{\rm L}\) and \(I+iuP_i^{\rm R}\); the two copies commute, and the scalar normalization products agree. This is a direct algebraic proof, not an assumption that the doubled local algebra is TL.

In operator language, (5) is conjugation by
\(V_i(u)=(I-iuP_i)/\sqrt{1+u^2}\).
It therefore fixes the two-rung identity vacuum. Its action on a single defect is more informative:

\[
\boxed{
\check{\mathbb R}_i(u)|a0\rangle
=\frac{|a0\rangle+u^2|0a\rangle+\sqrt2u|A_a\rangle}
{1+u^2},
}
\tag{8}
\]

\[
\check{\mathbb R}_i(u)|0a\rangle
=\frac{u^2|a0\rangle+|0a\rangle-\sqrt2u|A_a\rangle}
{1+u^2}.
\]

The three terms in (8) are coherent amplitudes. Pair creation is order \(u\), while the direct one-defect hop is order \(u^2\). The relative minus sign for the reversed input is essential.

This yields a local Ward identity for a defect wave packet. Its branching amplitude on bond \(i\) is proportional to \(f_i-f_{i+1}\). A spatially constant spin source has no branch and is conserved. A nonzero-momentum source does branch.

The continuous-time propagator is recovered by the fixed-time Trotter limit of alternating even and odd products of
\(\check{\mathbb R}_i(-\delta/2)=I+i\delta\ell_i+O(\delta^2)\).
A fixed nonzero Trotter step is a different discrete-time evolution. No uniform long-time replacement is assumed.

## What the vacuum cancellation does not remove

The identity vacuum is a product of rung singlets. Folding a forward and backward gate onto that vacuum cancels by unitarity. Equation (8) is the exact defect version of the same contraction: instead of cancelling, it produces an antisymmetric pair.

There is no nontrivial SU(2)-scalar additive on-site defect count conserved by this vertex. Such an on-site observable must be
\(w_0\Pi_0+w_1\Pi_1\).
The nonzero one-to-two-triplet amplitude in (8) would require
\(w_0+w_1=2w_1\), hence \(w_0=w_1\). This excludes an occupation-conserving interpretation of the local singlet/triplet label. It does not exclude nonlocal conserved charges or a different integrable quasiparticle basis.

Repeated vertices access arbitrarily many triplets while keeping total adjoint spin one. This is precisely the sector retained by the block resolvent in [the thermal note](thermal-resolvent.md). A Yang–Baxter reordering preserves these amplitudes; it does not delete the pair channel. A closed defect-line equation would need a further identity contracting that whole channel with the tracial boundary state.

For scale, let
\[
|k,a\rangle=L^{-1/2}\sum_xe^{-ikx}|x,a\rangle,\qquad
|A_{k,a}\rangle=L^{-1/2}\sum_xe^{-ikx}|A_{x,a}\rangle.
\]
Then (2) gives exactly

\[
\mathcal L|k,a\rangle
=\frac{i(1-e^{-ik})}{\sqrt2}|A_{k,a}\rangle,
\qquad
\|\mathcal L|k,a\rangle\|^2=1-\cos k.
\tag{9}
\]

The small parameter is the external momentum, not a small triplet-pair interaction. At \(k=0\), the adjacent-pair source itself satisfies, for a sufficiently large periodic chain,

\[
\mathcal L|A_{0,a}\rangle
=\frac{i}{2\sqrt{2L}}\sum_{x,b\ne a}
\left(
|a_xb_{x+1}b_{x+2}\rangle
-|b_xb_{x+1}a_{x+2}\rangle
\right),
\]

\[
\boxed{\|\mathcal L|A_{0,a}\rangle\|^2=\frac12.}
\tag{10}
\]

The four Pauli strings per position in (10) are orthogonal. Hence the pair couples to three-defect states with a finite norm even at zero external momentum. This is a local datum for the next resolvent block, rather than a claimed low-frequency approximation.

## Exact adjoint transfer family

The ordinary XXX transfer matrices commute; the regular transfer construction is described in [Faddeev's algebraic Bethe ansatz treatment](https://arxiv.org/pdf/hep-th/9605187). Normalize an invertible family near the regular point as

\[
s(u)=t(u)t(0)^{-1},\qquad s(0)=I,\qquad
s'(0)=cH+dI.
\]

The associated adjoint transfer operators

\[
\mathcal T(u)A=s(u)As(u)^{-1}
\]

obey the exact relations

\[
[\mathcal T(u),\mathcal T(v)]=0,\qquad
\mathcal T(u)I=I,\qquad
\mathcal T'(0)=c[H,\cdot].
\tag{11}
\]

This is another way to retain integrability through the rung recoupling. It should not be confused with claiming that an auxiliary row built from (5) has a triangular Bethe reference state: a physical rung singlet is not a highest-weight state of the two independent leg symmetries.

If \(t(u)|m\rangle=\Lambda_m(u)|m\rangle\), then the eigenoperators of (11) are \(|m\rangle\langle n|\), with eigenvalue
\([\Lambda_m(u)/\Lambda_m(0)]/[\Lambda_n(u)/\Lambda_n(0)]\).
Its triplet source overlaps remain the local spin form factors \(\langle m|S_x^a|n\rangle\). Thus (11) is a usable exact transfer identity, but does not yet sum the thermal rank-one defect weights.

Existing scalar TL correlation formulas do not fill that gap. [Fukai et al., Sections 4–5](https://arxiv.org/pdf/2309.07472), concern diagonal eigenstate means of local TL polynomials and associated factorization conjectures. [Hinrichsen et al., equations (1.4)–(1.7)](https://arxiv.org/pdf/hep-th/9310119), give scalar two-point operator recurrences; their dynamical Section 5 treats a different root-of-unity, ground-state Majorana regime. Neither supplies the tracial \(q=1\) rank-one resolvent in (4).

## Adjacent total-spin sectors remain macroscopic

The exact endpoint insertion in the fusion basis permits a controlled large-spin statement. For a prefix of spin \(j\), put \(a=2j+1\). The local \(S_L^z\) matrix has diagonal entries \(M/a,-M/a\) and adjacent-sector entry

\[
-\frac{\sqrt{(j+\tfrac12)^2-M^2}}a.
\]

Average its squared entries over all \(2a\) states obtained by adjoining the last spin to this fixed prefix. The same-total-spin and different-total-spin contributions to the normalized Hilbert–Schmidt norm are

\[
w_{\rm same}(a)=\frac1{12}+\frac1{6a^2},\qquad
w_{\rm adjacent}(a)=\frac16\left(1-\frac1{a^2}\right).
\tag{12}
\]

For example, the first formula follows by summing
\(M^2/a^2\) over \(S_+=a/2\) and \(S_-=a/2-1\), then dividing by \(2a\). Their sum is \(1/4\), the exact one-site spin norm.

Under the tracial prefix distribution, \(a\) diverges in probability as \(L\to\infty\); this follows from the explicit multiplicity law or the spatial Bessel limit. Since \(a^{-2}\leq1\), dominated convergence gives

\[
\boxed{
\|S_x^z\|_{\rm same}^2\longrightarrow\frac1{12},\qquad
\|S_x^z\|_{\rm adjacent}^2\longrightarrow\frac16.
}
\tag{13}
\]

Site permutation preserves the global-spin projections, so the result holds at any site. Thus one third of the local source norm lies in \(S'=S\), while two thirds lies in \(S'=S\pm1\), even though typical total spin grows as \(\sqrt L\).

The same conclusion is visible in critical-cell coordinates:
\(j\sim r/h,\ M\sim w/h\) gives an off-diagonal amplitude
\(-\sqrt{r^2-w^2}/(2r)\), which is of order one in the interior \(|w|<r\). The full descendant law is not concentrated at the extreme weights.

At exactly zero momentum, the adjacent-sector sources cancel because the total spin preserves \(S\). That cancellation does not make their local norm small. It is another reason not to exchange the large-volume and small-momentum limits without control.

Equation (13) is a source-weight asymptotic, not a proof that the adjacent sectors dominate or vanish in the long-time scaling window. In particular, near equality of the large numbers \(S,S\pm1\) does not make their multiplicity-space Hamiltonians interchangeable. On a spatial scale \(R\), (9) only gives a short-time expansion parameter of order \(t/R\); at \(t\asymp R^{3/2}\) it grows as \(R^{1/2}\). No controlled semiclassical propagation on that time scale follows from large spin alone.

## Remaining dynamic identity

The local rational vertex (5)–(8) and the adjoint transfer family (11) preserve all coherence and make the integrable structure explicit. The unresolved step is a contraction identity or asymptotic for the rank-one defect with the tracial singlet boundary that sums the pair and higher-defect channels at \(k\sim t^{-2/3}\), \(z\sim t^{-1}\).

The vacuum contraction closes exactly, and the uniform spin defect closes by conservation. A finite-momentum spin defect does neither. Establishing its projected self-energy, or a transfer relation that determines its averaged resolvent, remains necessary to select the stationary KPZ shape. The formulas here do not prove or disprove that shape.
