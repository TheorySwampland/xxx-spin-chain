# Anchor transport with free spectator train

Date: 2026-11-15. Status: analytic derivation, not independently reviewed. This extends complete-train inherited-circle transport to one top-gap decorated train with arbitrary ordinary spectator trains on the common vertical top line. It does not cover anchored spectators or centered spectator lines whose physical or spectral nodes approach the source disk.

The [endpoint lemma](rational-contact-endpoint-lemma.md) isolates its first-determinant and source-factor cancellation, while [the complete-train theorem](rational-anchor-contour-transport.md) is the no-spectator specialization. The [fixed-order integrability theorem](rational-chamber-absolute-integrability.md) includes the compact decorated-root extension needed for the ordinary spectator lines below.

## Statement

Fix total remaining order $n=\ell+r$ and sources $q=(a,b)$, $z=(a,1+b)$ on distinct small circles. Let the distinguished physical train have length $L\geq1$, top $v$, bottom $u=v-L+1$, and a top-gap second kernel with $h\geq1$ deleted consecutive anchors. Its spectral nodes are

\[
X_0=(v-L,v-L+1,\ldots,v-1,v+h,v+h+1).
\tag{1}
\]

Every other train is ordinary, has any positive length, and has free top $V_\beta$ on $\Re V_\beta=1/2$. All its physical and spectral nodes therefore have real parts in $1/2+\mathbb Z$. No spectator is an old or new source anchor, and no additional factor or reference depends on a deleted source coordinate. Retain the full normalized generating density $\mathcal I_{\mathcal T,X}$ of the decorated collision note, including both determinants, all scalar source dressing, the physical phases, and any source-independent accumulated anchor scalar.

Choose source radii below $\epsilon_0$, with $\epsilon_0<c<1/2$, and let the inherited $v$ circle have radius $\rho$ smaller than every unshifted source radius. Then, for fixed generic spectator tops,

\[
\boxed{
\oint_{a,b}\oint_{|v|=\rho}\mathcal I_{\mathcal T,X}\frac{dv}{2\pi i}
=\oint_{a,b}\oint_{|v|=c}\mathcal I_{\mathcal T,X}\frac{dv}{2\pi i}.
}
\tag{2}
\]

The relative order of the inherited circle and the remaining shifted source circles is arbitrary. Each crossed contact has zero integral in its own unshifted source variable, holding every other source and every spectator fixed. This holds for integer generating separation, counting parameter near one, and every finite complex time, also after the full counting Hessian, spatial difference, and exact time subtraction.

The identity can be integrated over every finite spectator cutoff. The compact-decorated-root extension of the fixed-order integrability theorem also permits the full ordinary spectator lines and absolute Fubini. No estimate uniform in order or time is asserted here.

## First determinant at the contact

Write $A(x)=\prod_i(x-a_i)$, $B(x)=\prod_j(x-b_j)$, $Q(x)=A(x)B(x-1)$. Use the exact multitrain first-determinant formula

\[
\mathop{\rm Res}_{\mathcal T}\det M_\kappa
=\frac{\Delta(z)}{\Delta(w)}
\prod_\alpha\frac{[(s_\alpha-1)!]^2P_{{\rm out},\alpha}(u_\alpha)P_{{\rm out},\alpha}(v_\alpha)}{Q(u_\alpha)Q(v_\alpha)}
\det\mathsf K(\kappa).
\tag{3}
\]

Every entry of $\mathsf K$ is polynomial in the source coordinates, with denominators only in physical row differences and shifted physical row differences. This formula already includes the entire non-normal internal-train contact, so the argument does not isolate an unfused row cofactor.

If $L\geq2$, the only source denominator in (3) whose $v$ divisor lies inside $|v|<c$ is the simple factor $A(v)$ in $Q(v)$. The distinguished lower endpoint has $u=v-L+1$, and all spectator endpoints have real part in $1/2+\mathbb Z$. At $v=a_i$, every physical row denominator involving a spectator stays nonzero throughout the small $a_i$ disk.

If $L=1$, (3) appears to have $Q(v)^{-2}$. This is removable to a simple pole before taking the residue. For the singleton label $0$, let

\[
q_0=\frac{Q(v)}{P_{\rm row}'(v)}.
\]

Its entire compressed matrix row factors $q_0$:

\[
\mathsf K_{0\beta}=q_0\sum_{j\in\beta}q_{\beta j}
\left[\frac1{v-w_{\beta j}-1}-\frac{\kappa}{v-w_{\beta j}+1}\right],
\qquad \beta\ne0,
\tag{4}
\]

\[
\mathsf K_{00}=q_0\left[(\kappa-1)-\sum_{\beta\ne0,j\in\beta}q_{\beta j}
\left(\frac1{v-w_{\beta j}-1}-\frac{\kappa}{v-w_{\beta j}+1}\right)\right].
\tag{5}
\]

After factoring this row, its quotient has no source denominator. Thus one $Q(v)$ cancels exactly, and there is again only a simple source contact. In particular, taking the contact differentiates neither the physical phase nor another scalar factor.

Equations (3)–(5) imply that the first-determinant contact has the form

\[
\operatorname*{Res}_{v=a_i}\mathop{\rm Res}_{\mathcal T}\det M_\kappa
=\frac{\Delta(z)}{A'(a_i)B(a_i-1)}\,F_i(a,b,V;\kappa),
\tag{6}
\]

where $F_i$ is holomorphic as a function of $a_i$ throughout its source disk, with all other sources and generic spectator tops fixed. Its other source poles, independent of the chosen contact variable, are retained. The source alternant in (6) is the original $\Delta(z)$, not the common-source alternant.

## Second determinant and source cancellation

The complete decorated second factor is

\[
\mathcal U_X=\frac{(-1)^{\ell r}}{\mathcal D(a,b)}
\prod_w A(w-1)B(w)\det K_X,
\tag{7}
\]

where $K_X$ stacks the mesh half-Laplacians applied to the Cauchy columns $1/(x-q)$. The physical top contributes the actual scalar factor $B(v)$ in (7). It has not been canceled: the distinguished spectral mesh (1) has no node at $v$.

At $v=a_i$, every distinguished spectral node is $a_i$ plus a nonzero integer. Every spectator spectral node has half-integer real part. Consequently the matrix entries of $K_X$ are holomorphic in all small source coordinates locally along the entire contact disk, including the simultaneous equalities $a_i=a_j$ and $a_i=b_j$. For example, a distinguished denominator involving another source has modulus bounded away from zero by $1-2\epsilon_0$; a spectator denominator involving $a_i$ has real-part separation at least $1/2-\epsilon_0$.

Before substituting $v=a_i$, the determinant is alternating in the common source columns. Thus it is divisible by $\Delta(q)$ with a jointly holomorphic quotient wherever its Cauchy node/source denominators are nonzero. This property continues to the contact. Extracting $B(v)$ from (7) gives

\[
\mathcal U_X\big|_{v=a_i}
=\frac{\Delta(q)B(a_i)}{\mathcal D(a,b)}\,G_i(a,b,V),
\tag{8}
\]

with $G_i$ holomorphic in the contact variable throughout its source disk. This argument uses the original kernel determinant and avoids any apparent spectral interpolation denominator. Equivalently, in the decorated endpoint formula the moment determinant is polynomial in source coordinates and its node-difference denominators stay away from the contact disk.

Combining (6) and (8), the complete rational contact contains exactly the potentially singular factor

\[
\frac{\Delta(z)\Delta(q)B(a_i)}{\mathcal D(a,b)A'(a_i)B(a_i-1)}.
\tag{9}
\]

For $a=a_i$ and $a^-$ the remaining unshifted source list, the established source factorization gives the exact identity

\[
\boxed{
\frac{\Delta(z)\Delta(q)B(a)}{\mathcal D(a,b)A'(a)B(a-1)}
=-\frac{\Delta(z^-)\Delta(q^-)}{\mathcal D(a^-,b)}
\prod_{a_j\in a^-}\frac{a-a_j}{1-(a-a_j)^2}.
}
\tag{10}
\]

Therefore both powers of every mixed denominator involving $a$ are removed, one by the common-source alternant and one by $B(a)$. The remaining mixed numerator is $\prod_j(1+b_j-a)=(-1)^rB(a-1)$ and cancels the displayed first-determinant endpoint factor as well. The original-source and common-source same-family alternants also remove $A'(a)$. The remaining factors in (10) are holomorphic throughout the contact source disk. No source sector or contact-label sum is needed.

## Phase and contour

At $v=a$, the physical top row coincides with the original unshifted source. Their factors $b_{m,t}(v)/b_{m,t}(a)$ cancel exactly. The distinguished physical rows which remain are

\[
a-L+1,\ldots,a-1,
\tag{11}
\]

and there are none when $L=1$. All their positions stay away from the phase singularities $0,1$ as $a$ moves through its source disk. The spectator physical phases are independent of $a$. Hence the full contact phase is holomorphic in $a$, including for arbitrary integer spatial exponent and every finite complex time.

The complete contact is therefore holomorphic in its selected source variable, by (6), (8), (10), and (11). Thus

\[
\boxed{\oint_{a_i}\operatorname*{Res}_{v=a_i}\mathcal I_{\mathcal T,X}\frac{da_i}{2\pi i}=0.}
\tag{12}
\]

Within $|v|<c$, the only crossed divisors are precisely these simple contacts. The promoted root's phase singularity at zero remains inside both root circles. The decorated spectral source poles have nonzero integer shifts. All root interactions with a spectator occur at $v=V_\beta+$ integer and consequently lie outside the disk. The top-gap factor $B(v)$ prevents a contact at a remaining shifted source $v=b_j$.

For generic fixed spectators, one-variable contour deformation now gives the outer-minus-inner difference as the sum of (12). Compact source cycles permit integrating each contact first in its own source variable, proving (2). Ordinary spectator collisions are handled by the meromorphic continuation of the complete density, rather than individual compressed factors; alternatively the identity holds first at generic points and then under the prescribed grouped cutoff integration. The source-contact argument introduces no additional spectator denominator or residue.

All operations are locally uniform in counting parameter and finite time. The complete physical counting/spatial mark and static subtraction therefore preserve (2).

## Scope

This proves transport with ordinary free spectators on the common top line $\Re V=1/2$, for arbitrary fixed lengths and top-gap size. It keeps the decorated kernel and every cross-train factor. It does not prove that those factors simplify to ordinary shorter-train densities.

An old source anchor can place a spectator physical or spectral node inside the contact source disk, so the argument above then fails at the asserted holomorphy of $F_i$ or $G_i$. Certain separately centered spectator lines can also place nodes on the source band. The theorem neither transports those histories nor cancels their genuine decorated overlap residues.
