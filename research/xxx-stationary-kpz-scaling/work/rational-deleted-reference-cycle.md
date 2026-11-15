# Deleted-source joint contour identity

Date: 2026-11-15. Status: analytic fixed-order identity, not independently reviewed. The result transports a promoted root jointly with the complete signed operation of one ordinary spectator, including the old negative anchor referring to the deleted source. It retains the nonzero overlap block and all its phase singularities. No simulation or time expansion was performed.

## Configuration

After one positive shifted-source deletion, let the distinguished decorated train have physical length $L\geq2$, top $v$, and top-gap parameter $h=1$. Let one ordinary spectator have length $t\geq1$ and top $V$. The remaining order is $N=L+t$, with common sources $q=(a,b)$ and original sources $z=(a,1+b)$. Denote the complete normalized joint density by $\mathcal I_{L,t}^{\rm dec}(v,V;q)$. It includes both determinants, the full source dressing and physical phase, and all counting dependence. Any source-independent normalization from the original positive-anchor operation multiplies every identity below unchanged.

The promoted root $v$ is the deleted shifted source coordinate. It has no remaining source phase or source column. Nevertheless the old spectator operation still remembers that deleted source through its loop about $V=v-1$.

Choose all remaining source radii below $\epsilon$, with $\epsilon<c<1/2$, and let the inherited promoted-root circle $C_\rho$ lie inside every unshifted source circle. Let $C=\{|x|=c\}$, and let $\mathcal V$ denote the common upward line $\Re x=1/2$. The initial source circles, including the deleted-source circle, are mutually separated as prescribed by the chamber construction.

For fixed generic $v$ on either $C_\rho$ or $C$, define the positive loop operations

\[
\mathcal A^-_q=\oint_{V=q-1}\frac{dV}{2\pi i},
\qquad
\mathcal A^-_v=\oint_{V=v-1}\frac{dV}{2\pi i},
\tag{1}
\]

with small radii separating the indicated divisors. The inherited and ordinary remaining-source operations are

\[
\mathcal T_{\rm old}(v;q)=\mathcal V_V-\sum_{q_j\in q}\mathcal A^-_{q_j}-\mathcal A^-_v,
\qquad
\mathcal T_{\rm new}(q)=\mathcal V_V-\sum_{q_j\in q}\mathcal A^-_{q_j}.
\tag{2}
\]

These act on the complete density, and the loops are kept as actual loops until the stipulated root operations are performed.

## Exact joint operation

Let $\mathcal I_{L+t}^{\rm dec}(v;q)$ be the complete density of the merged length-$L+t$ train obtained by appending the ordinary spectator below the distinguished train. It has the same physical top $v$, the same top gap $h=1$, the same remaining sources, and the same normalization $1/[2^N(N!)^2]$. Then

\[
\boxed{
\mathcal T_{\rm old}(v;q)\mathcal I_{L,t}^{\rm dec}(v,V;q)
=\oint_C\mathcal I_{L,t}^{\rm dec}(v,V;q)\frac{dV}{2\pi i}
-\mathcal I_{L+t}^{\rm dec}(v;q).
}
\tag{3}
\]

This is an equality of meromorphic functions of $v$ and the remaining sources, first on separated cycles. It does not set the old-reference loop to zero.

For the proof, deform the ordinary spectator top from $C$ to $\mathcal V$, closing to the left. The actual crossed divisors are:

* Every remaining-source old anchor $V=q_j-1$.
* The lower attachment $V=v-L$.
* The decorated overlap $V=v-1$, when its residue is nonzero.

The complete decorated collision theorem gives no other root divisor. Its sole $h=1$ overlap pole is simple at $v=V+1$ and is removable when $t=L-1$. Including a zero loop in (2) causes no change. The upper attachment $V=v+t$ lies to the right of $\mathcal V$. The essential point $V=0$ stays inside $C$ and the left closure, while $V=t$ stays to the right. For $v$ on either prescribed root circle, $V=v-L$ and $V=v-1$ lie outside $C$ and strictly to the left of $\mathcal V$; they are distinct because $L\geq2$.

The ordinary spectator retains the one-center $O(|V|^{-3t})$ decay: its moving first-determinant and bare second-kernel minors have the same divided-difference bounds with the fixed decorated block treated as a spectator. Thus the closing arc vanishes, with other variables on fixed compact cycles. Cauchy's theorem gives

\[
\oint_C\mathcal I_{L,t}^{\rm dec}\frac{dV}{2\pi i}
=\mathcal V_V\mathcal I_{L,t}^{\rm dec}
-\sum_{q_j}\mathcal A^-_{q_j}\mathcal I_{L,t}^{\rm dec}
-\mathcal A^-_v\mathcal I_{L,t}^{\rm dec}
-\operatorname*{Res}_{V=v-L}\mathcal I_{L,t}^{\rm dec}.
\tag{4}
\]

Appending an ordinary train below a decorated train of length at least two preserves its top-gap mesh with coefficient one. The lower-attachment orientation is

\[
\operatorname*{Res}_{V=v-L}\mathcal I_{L,t}^{\rm dec}
=-\mathcal I_{L+t}^{\rm dec}.
\tag{5}
\]

Substitution in (4) proves (3), including its minus sign and its unchanged order normalization. This derivation retains the actual first determinant at the non-normal overlap; its local residue is the one already supplied by the decorated collision theorem.

## Integrated promoted-root transport

The exact consequence of (3) is

\[
\boxed{
\oint_q\oint_{C_\rho}\frac{dv}{2\pi i}\,
\mathcal T_{\rm old}(v;q)\mathcal I_{L,t}^{\rm dec}
=\oint_q\oint_C\frac{dv}{2\pi i}\,
\mathcal T_{\rm old}(v;q)\mathcal I_{L,t}^{\rm dec}.
}
\tag{6}
\]

The grouping in $\mathcal T_{\rm old}$ is essential. Its individual small loops can collide as $v$ crosses a remaining source circle. Equation (3) evaluates the entire group separately on the inner and outer promoted-root cycles, so it does not require transporting those small loops one at a time through a collision.

To prove (6), first consider the compact spectator term on the right of (3). For $|V|=c$, every possible shifted root divisor $v=V+k$, with nonzero integer $k$, lies outside $|v|\leq c$, since $|V+k|\geq1-c>c$. The unshifted coincidence $v=V$ is removable. Indeed, for $h=1$ and coincident tops the physical overlap multiplicity is $m=\min(L,t)$, the first-determinant endpoint correction is $e=1+\mathbf1_{L=t}$, and the spectral intersection has $m+1$ nodes. The actual total pole order is at most

\[
(m-e)-(m-1)=1-e\leq0.
\tag{7}
\]

Hence the coincident-radius product $C\times C$ is legitimate for the complete density. The only crossed promoted-root source poles are the simple contacts $v=a_i$.

The free-spectator contact proof applies with $V$ on $C$: every spectator physical or spectral node is $V$ plus an integer and stays away from the contact source disk. The exact first-determinant contact retains $\Delta(z)/[A'(a_i)B(a_i-1)]$ times a function holomorphic in $a_i$; the second factor retains $\Delta(q)B(a_i)/\mathcal D$ times another such function. With $a=a_i$ and $a^-$ omitting it, their full source cancellation is

\[
\frac{\Delta(z)\Delta(q)B(a)}{\mathcal D(a,b)A'(a)B(a-1)}
=-\frac{\Delta(z^-)\Delta(q^-)}{\mathcal D(a^-,b)}
\prod_{a_j\in a^-}\frac{a-a_j}{1-(a-a_j)^2}.
\tag{8}
\]

The physical top row phase cancels its unshifted source phase exactly. The remaining distinguished rows end at $a-1$, and the spectator phase is independent of $a$. Thus each contact is holomorphic in its own source disk and its integral vanishes. Compact Fubini permits that integral to be done first. This transports the compact spectator term in (3).

The other term in (3) is one complete top-gap train. Its integrated transport is the established complete-train theorem. Applying these two identities to (3) proves (6).

The proof holds for every integer generating separation, counting parameter near one, and every finite complex time. It also holds after the complete counting Hessian, spatial difference, and exact static subtraction. It asserts no estimate uniform in time or remaining order.

## Retained overlap block

Deleting the old reference from the lower-order root operation changes the result. Define its actual joint block by

\[
\mathcal B_{L,t}^{\rm old}(\Gamma)
=\oint_q\oint_\Gamma\frac{dv}{2\pi i}\,
\mathcal A^-_v\mathcal I_{L,t}^{\rm dec}(v,V;q),
\qquad \Gamma=C_\rho\text{ or }C.
\tag{9}
\]

For example, (6) gives the exact lower-order expression

\[
\oint_q\oint_{C_\rho}\frac{dv}{2\pi i}\,
\mathcal T_{\rm old}\mathcal I_{L,t}^{\rm dec}
=\oint_q\oint_C\frac{dv}{2\pi i}\,
\mathcal T_{\rm new}\mathcal I_{L,t}^{\rm dec}
-\mathcal B_{L,t}^{\rm old}(C).
\tag{10}
\]

The local block is generally nonzero when $t\ne L-1$. In the positive orientation $dV$, it is the negative of the decorated overlap residue taken in $dv$. The parent two-anchor calculation identifies it with the old negative anchor of the same shifted source deleted by the positive anchor. The crossing products in the two possible parent orders have the same sign; no cancellation follows merely from exchanging those orders.

The complete overlap phase is retained explicitly. Since the $h=1$ overlap is simple, no phase derivative enters its residue, and its row-phase factor is

\[
\boxed{
B_L(v)B_t(v-1)
=\exp\!\left[-\frac{i\tau L}{2v(v-L)}-\frac{i\tau t}{2(v-1)(v-t-1)}\right]
\left[\frac{v(v-1)}{(v-L)(v-t-1)}\right]^m.
}
\tag{11}
\]

Here $\tau$ denotes physical time, to distinguish it from the spectator length $t$. All remaining source phases still divide (11), and the rational/counting coefficient is the complete overlap residue, not a bare pair factor. Its phase has possible essential points at $v=0,L,1,t+1$. In the minimal nonzero case $L=3,t=1$, these include $v=1,2$. Neither (3) nor (6) crosses these points: both promoted-root cycles lie inside $|v|<1/2$, and the spectator contour deformation keeps its own essential points on their original sides. Therefore no global-residue argument discarding the old block has been used.

## Scope

Equations (3), (6), and (10) hold for arbitrary fixed $L\geq2$ and $t\geq1$, with every remaining source integration and the actual old-reference loop retained. They resolve the joint contour transport for this two-train block. They do not remove the old-reference overlap block from an ordinary lower-order partition sum. The separate [directed overlap calculation](rational-old-reference-nonzero.md) proves that the block's time-subtracted spin source can remain nonzero after every source integration.

The restriction $L\geq2$ is the natural one after deleting a positive anchor from a train of length at least three. At $L=1$, the lower attachment $V=v-L$ coincides with the old-reference loop $V=v-1$, so counting them separately as in (4) would be incorrect; that case is not covered by (3).

Additional spectator trains require their own attachment terms when a spectator contour is deformed. The present identity does not silently discard those terms or assert a cancellation of arbitrary old-anchor histories. A subsequent resummation may use (3) as a local signed-operation replacement, with those additional attachments retained explicitly.
