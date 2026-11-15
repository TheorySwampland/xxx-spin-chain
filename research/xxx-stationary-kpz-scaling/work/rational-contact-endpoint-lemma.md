# Multitrain contact endpoint lemma

Date: 2026-11-15. Status: analytic derivation, not independently reviewed. This records the first-determinant endpoint and source-cancellation detail needed for the transport of one promoted top-gap train among ordinary free spectator trains. It includes the singleton endpoint without assuming two distinct physical endpoints.

## Configuration

There is one selected physical train of length $L\geq1$, top $v$, and bottom $u=v-L+1$, with top-gap parameter $h\geq1$. Its mesh is

\[
X_*=(u-1,u,\ldots,v-1,v+h,v+h+1).
\]

All other trains are ordinary and have free tops $V_\beta$ on $\Re V_\beta=1/2$. Assume initially generic spectator positions and separated source circles inside $|q|<\epsilon_0<c<1/2$. Spectator phases and their source denominators are retained. Let

\[
A(x)=\prod_i(x-a_i),\qquad B(x)=\prod_j(x-b_j),\qquad Q(x)=A(x)B(x-1).
\]

The first-determinant train residue and second dressed factor are exactly those of [the first-determinant formula](rational-multitrain-first-determinant.md), equations (7)–(8), and [the decorated source formula](rational-decorated-train-collision.md), equation (8). The resulting integrated transport theorem is recorded in [the free-spectator note](rational-free-spectator-transport.md).

## Simple first-determinant endpoint

The complete first-determinant residue has a factorization

\[
\boxed{
\operatorname*{Res}_{\mathcal T}\det M_\kappa
=\frac{\Delta(z)}{Q(v)}\mathcal G_\kappa(v;z),
}
\tag{1}
\]

where $\mathcal G_\kappa$ is holomorphic in $v$ and all source coordinates on the indicated small disks, for fixed generic spectators. It is polynomial in $\kappa$.

For $L\geq2$, this follows directly from the compressed formula: its only selected endpoint denominator inside the moving root disk is $Q(v)$. The other endpoint $Q(v-L+1)$ is separated by a nonzero integer shift. Every entry of the compressed matrix $\mathsf K$ is polynomial in the source coordinates because the interpolation weight is $Q(w_i)/P_{\rm row}'(w_i)$, with a source-independent denominator. Every remaining first-determinant denominator involving $v$ occurs at $v=V_\beta+j$ for an integer $j$, hence has real part equal to a half-integer and stays outside $|v|<c$.

For $L=1$, the normalization contains $Q(v)^{-2}$, so treating the two endpoint factors as distinct would give the wrong apparent order. The compressed matrix row for this singleton has the exact common factor

\[
q_* =\frac{Q(v)}{P_{\rm row}'(v)}.
\]

Indeed,

\[
\mathsf K_{*\beta}=q_*\sum_{j\in\beta}q_j
\left[\frac1{v-w_j-1}-\frac{\kappa}{v-w_j+1}\right],
\]

\[
\mathsf K_{**}=q_*\left\{(\kappa-1)-\sum_{\beta\ne *}\sum_{j\in\beta}q_j
\left[\frac1{v-w_j-1}-\frac{\kappa}{v-w_j+1}\right]\right\}.
\tag{2}
\]

Factoring this row cancels one endpoint denominator exactly. The remaining matrix has no source denominator. Equation (1) therefore holds also for a singleton. In particular, no derivative of the physical phase is created at its source contact.

## Dressed second factor

The complete top-gap dressed second factor can be written

\[
\boxed{
\mathcal U_X(v;a,b)
=\frac{\Delta(q)B(v)}{\mathcal D(a,b)}\mathcal V(v;q),
}
\tag{3}
\]

where $\mathcal V$ is holomorphic on the same moving-root/source polydisks for fixed generic spectators. The numerator $B(v)$ is the actual surviving scalar dressing and is essential.

There is no hidden source denominator in the moment determinant. Each moment is

\[
T_j^\alpha=\sum_{x\in X_\alpha}\frac{x^jP_q(x)}{R_X'(x)}.
\]

Its numerator is polynomial in the sources and its denominator contains spectral-node differences only. Moving-node collisions with spectator nodes require $v=V_\beta+j$, again outside the disk. The selected endpoint denominators in the dressed expression have nonzero integer shifts $v+h$, $v+h+1$, and $v-L$; spectator endpoint denominators occur at the half-integer real parts already described. This proves the claimed source holomorphy of $\mathcal V$, including $L=1$.

## Universal contact factor

At $v=a=a_i$, the product of (1) and (3) has the source factor

\[
\frac{\Delta(z)\Delta(q)}{\mathcal D(a,b)}
\frac{B(a)}{A'(a)B(a-1)}.
\tag{4}
\]

Let $a^-$ omit $a$, and define $\mathscr S_{\ell,r}=\Delta(z)\Delta(q)/\mathcal D$. Its exact factorization gives

\[
\boxed{
\mathscr S_{\ell,r}(a,b)\frac{B(a)}{A'(a)B(a-1)}
=-\mathscr S_{\ell-1,r}(a^-,b)
\prod_{a_j\in a^-}\frac{a-a_j}{1-(a-a_j)^2}.
}
\tag{5}
\]

To obtain (5), $B(a)$ cancels one of each mixed squared denominator, the common-source alternant cancels the other, and the original-source mixed factor $\prod_j(1+b_j-a)$ cancels $B(a-1)$ with sign $(-1)^r$. The remaining sign is $-1$. The two unshifted alternants leave precisely the numerator in (5) after the residue denominator $A'(a)$ is removed. Thus the contact variable has no mixed-source pole, including at $a=b_j$, and no same-family pole at $a=a_j$.

The physical row at $v=a$ cancels the original unshifted source phase exactly. If $L\geq2$, the remaining selected row phase is the train with top $a-1$ and bottom $a-L+1$, whose spatial factor and energy are

\[
\frac{a-1}{a-L},\qquad \frac{L-1}{2(a-L)(a-1)}.
\tag{6}
\]

They and the reciprocal spatial factor are holomorphic in the source disk. If $L=1$, no selected row phase remains. All spectator phases are independent of $a$. Combining (1), (3), (5), and (6) proves that each crossed contact is holomorphic in its own source coordinate for every integer separation, finite time, and counting parameter near one. Its source contour integral therefore vanishes individually.

## Intersection and scope

The selected source contact cannot coincide with a physical or spectral spectator-root divisor in this chamber: the contact lies in $|a|<\epsilon_0$, whereas every such divisor lies at $a=V_\beta+j$ with half-integer real part. Thus no non-normal intersection involving the moving contact is hidden in (1).

Spectator-spectator coincidences can make individual compressed factors singular, but the source-contact identity holds on their generic complement and extends as an identity of meromorphic spectator functions for the complete density. This observation does not introduce an absolute improper integral or permit changing the existing grouped vertical-cutoff prescription. It only shows that those spectator loci introduce no new denominator involving the contact coordinate.

The conclusion does not extend as stated to spectator anchor circles, references to the deleted source, or general confluent spectral blocks. Those can place additional root divisors inside the moving disk and require separate residues.
