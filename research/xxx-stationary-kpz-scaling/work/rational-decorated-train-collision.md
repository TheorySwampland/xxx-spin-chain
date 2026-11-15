# Rational decorated train collision

Date: 2026-11-15. Status: exact local divisor, confluence and attachment theorem, not independently reviewed. Four exact rational determinant checks were used to check the confluence sign; no simulation or quadrature was performed. The result identifies a necessary enlargement of the state space for transporting roots after source deletion. It does not prove cancellation after the complete source integration or a KPZ asymptotic.

The [anchor-chain recurrence](rational-anchor-chain.md) replaces ordinary second-kernel rows by variable-mesh second differences. Their collision zeros depend on shared **spectral nodes**, whereas the first determinant continues to depend on **physical row positions**. This mismatch leaves genuine overlap poles. In particular, a train with one deleted anchor has a new overlap pole when its top is one unit above an ordinary train's top, provided its physical length is at least two and the two bottoms do not coincide. Its residue is a confluent spectral kernel, not an ordinary longer train.

The calculation below retains the actual source dressing, normalization, first-determinant zeros and promoted source contour. It gives scalar endpoint attachment when that operation closes on one spectral mesh and an explicit confluence rule otherwise.

## Complete decorated density

Let the remaining order be $n=\ell+r$, with original sources $z=(a,1+b)$ and common sources $q=(a,b)$. Set

\[
A(x)=\prod_i(x-a_i),\qquad B(x)=\prod_j(x-b_j),\qquad P_q(x)=A(x)B(x),
\]

\[
\mathcal D(a,b)=\prod_{i,i'}(a_i-a_{i'}-1)
\prod_{j,j'}(b_j-b_{j'}-1)\prod_{i,j}(b_j-a_i)^2.
\tag{1}
\]

Physical train $\alpha$ has rows $u_\alpha,\ldots,v_\alpha$, where $v_\alpha=u_\alpha+s_\alpha-1$. Its spectral mesh $X_\alpha=(x_{\alpha,0},\ldots,x_{\alpha,s_\alpha+1})$ consists of $s_\alpha+2$ distinct ordered nodes, translating rigidly with that train root. Define

\[
G(X)=\prod_{j=1}^{|X|-1}(x_j-x_{j-1}),
\qquad C_X(q)_j=\frac1{x_j-q},
\]

\[
(D_X f)_j=\frac12\left[
\frac{f(x_{j+1})-f(x_j)}{x_{j+1}-x_j}
-\frac{f(x_j)-f(x_{j-1})}{x_j-x_{j-1}}
\right].
\tag{2}
\]

Write $K_X$ for the square matrix formed by stacking the rows $D_{X_\alpha}C_{X_\alpha}(q)$, in physical train-block order. Physical phases and scalar row factors stay at the physical positions, irrespective of their spectral meshes.

The [first-determinant argument](rational-train-pair-factor.md) gives

\[
\det M_\kappa(w;z)=\frac{\Delta(w)}{E(w)}H_{1,\kappa}(w;z),
\qquad E(w)=\prod_{i<j}[(w_i-w_j)^2-1],
\tag{3}
\]

where $H_{1,\kappa}$ is symmetric and holomorphic across every row divisor away from source divisors. Only one Vandermonde is extracted in (3). In particular, its zeros are retained rather than canceled against an assumed ordinary second determinant.

Put $\Gamma_s=\prod_{j=1}^{s-1}j!$, $J_s=1/(s\Gamma_s)$. For train blocks $\alpha$ before $\beta$, set $d=u_\alpha-u_\beta$ and

\[
\Psi_{s,t}(d)=(-1)^{st}
\frac{d(d+s-t)}{(d-t)(d+s)
\prod_{i=0}^{s-1}\prod_{j=0}^{t-1}(d+i-j)}.
\tag{4}
\]

The complete generating density after the physical internal-train residues is exactly

\[
\begin{aligned}
\mathcal I_{\mathcal T,X}={}&
\frac{\kappa^{m-\ell}(-1)^{\ell r}}{2^n(n!)^2\mathcal D(a,b)}
\frac{\prod_w b_{m,t}(w)}{\prod_a b_{m,t}(a)\prod_b b_{m,t}(1+b)}
\prod_w A(w-1)B(w)\\
&\times\left(\prod_\alpha J_{s_\alpha}\right)
\left(\prod_{\alpha<\beta}\Psi_{s_\alpha,s_\beta}(u_\alpha-u_\beta)\right)
H_{1,\kappa}(w_{\mathcal T};z)\det K_X.
\end{aligned}
\tag{5}
\]

Sector multiplicities, history multiplicities, differentials and contour-crossing signs are external to (5). Equation (5) includes the coefficient normalization but not an accumulated anchor-chain scalar. That scalar, when applicable, is precisely the one in the anchor-chain theorem.

To prove the scalar in (4), divide the ordinary pair factor by the cross-row Vandermonde. To prove $J_s$, divide the internal ordinary residue $1/s$ by the train Vandermonde $\Gamma_s$. All these operations are performed before specializing two train roots to a collision. Consequently (5) preserves the complete first determinant even at a non-normal overlap intersection.

## Actual source dressing

The [multitrain moment reduction](rational-multitrain-dressed-determinant.md) extends verbatim to these meshes, with one additional factor $\prod_\alpha G(X_\alpha)^{-1}$. Namely, define the block moments and reduced matrix $Z_X$ exactly as there, using the present spectral nodes. For $k$ spectral blocks,

\[
\det K_X=
\frac{(-1)^{n(n-1)/2+k+1}}{2^n\prod_\alpha G(X_\alpha)}
\frac{\Delta(q)\Delta(X)\det Z_X}{\prod_{x\in X}P_q(x)}.
\tag{6}
\]

For one block $\det Z_X=1$. The proof uses $\ker D_X=\operatorname{span}(1,x)$. Its complementary-minor normalization is $2^{-s}/G(X)$; the remaining interpolation proof is unchanged. Coincident spectral nodes require continuation of the whole right side, so apparent moment denominators do not create new poles.

For $h_\alpha$ consecutive deleted top anchors,

\[
X_\alpha=\{u_\alpha-1,u_\alpha,\ldots,v_\alpha-1,
 v_\alpha+h_\alpha,v_\alpha+h_\alpha+1\},
\qquad G(X_\alpha)=h_\alpha+1.
\tag{7}
\]

Multiplying (6) by the actual scalar row dressing yields

\[
\begin{aligned}
\mathcal U_X={}&
\frac{(-1)^{\ell r+n(n-1)/2+k+1}}
{2^n\prod_\alpha(h_\alpha+1)}
\frac{\Delta(q)\Delta(X)\det Z_X}{\mathcal D(a,b)}\\
&\times\prod_\alpha
\frac{B(v_\alpha)}{
A(v_\alpha+h_\alpha)A(v_\alpha+h_\alpha+1)
B(u_\alpha-1)B(v_\alpha+h_\alpha)B(v_\alpha+h_\alpha+1)}.
\end{aligned}
\tag{8}
\]

At $h_\alpha=0$, $B(v_\alpha)$ cancels its matching denominator and (8) is the ordinary endpoint formula. At $h_\alpha\geq1$, this numerator must be retained.

After a shifted-source deletion, its coordinate becomes the shortened physical top $v$ and carries its original source circle. Its old source factors have already canceled in the anchor theorem; they must not be reintroduced. The remaining phase is the physical shorter-train phase, with no source factor attached to this promoted root.

For generic spectator roots and source circles inside $|v|<c<1/2$, a top-gap mesh with $h\geq1$ has the following local source behavior:

* Crossing $v=a_i$ encounters the simple first-determinant top-source pole. Its residue need not vanish pointwise.
* At $v=b_j$, the second dressing has the zero $B(v)$, while the first determinant is regular. There is no same-family shifted-source contact there.
* The new spectral poles $v=q_j-h$ and $v=q_j-h-1$, and the lower endpoint $v=b_j+s$, lie outside this small root disk.

The other first-determinant endpoint bands likewise stay outside, except that a singleton's two physical endpoints are the same simple pole. These statements exclude intersecting spectator-root divisors. They concern the promoted root's transport through the source-circle band and do not identify that circle with a standard row contour.

## Divisor classification

Consider two physical trains of lengths $s,t$, with the first translating by $\epsilon$ through $d=k$. Their physical overlap multiplicity and endpoint correction are

\[
m(k)=\max\{0,\min(k+s,t)-\max(k,0)\},
\qquad e(k)=\mathbf1_{k=0}+\mathbf1_{k=t-s}.
\tag{9}
\]

At an overlap $1-s\leq k\leq t-1$, the first universal factor (4) has pole order

\[
p_0=m-e.
\tag{10}
\]

A negative order denotes a zero. The two disjoint endpoint attachments $k=t,-s$ have $p_0=1$.

Let $X,Y$ be the spectral node sets at the collision, let $c=|X\cap Y|$, and put

\[
r=\max(c-2,0).
\tag{11}
\]

Then the second determinant vanishes to order at least $r$, and to exactly $r$ for generic remaining sources. Hence the complete generating density has the generic pole order

\[
\boxed{p=p_0-\max(c-2,0).}
\tag{12}
\]

It is holomorphic when $p\leq0$. Any further zero of $H_{1,\kappa}$ or of the physical source specialization is retained in (5) and can only reduce this pole order.

For generic source coordinates, these orders are sharp as identities in the counting parameter. At $\kappa=0$, the quotient $H_{1,0}$ is a nonzero scalar row product times a confluent Cauchy-difference determinant divided by the row Vandermonde. The rational row functions associated to repeated physical levels and their derivatives are independent: inspect the highest-order pole at the lowest occupied endpoint, remove that level and repeat. Thus no additional row divisor divides $H_{1,\kappa}$ identically in $\kappa$. This argument asserts generic generating-density poles; a particular spin-marked coefficient may have extra cancellation.

There is no new row-origin pole merely because spectral nodes collide. The entries of $K_X$ are regular across such a collision away from sources. Formula (12) therefore gives the full pair-divisor list: the original physical endpoint and overlap locations, with precisely their surviving multiplicities.

## Confluence proof and coefficient

The rowspace of $D_XC_X(q)$, as a space of rational functions of $q$, is

\[
\mathscr W_X=\left\{\sum_{x\in X}\frac{c_x}{x-q}:
\sum_xc_x=\sum_xxc_x=0\right\}.
\tag{13}
\]

The intersection $\mathscr W_X\cap\mathscr W_Y$ is supported on $S=X\cap Y$ and has dimension $\max(|S|-2,0)$. At a root collision, exactly these coincident functions produce the forced determinant zero. Translating the first block differentiates each of these functions. Its derivative has double Cauchy poles, so it is independent of every remaining simple-pole row; the derivatives themselves remain independent. This proves both the lower bound and generic exactness in (11), also with any generic spectator meshes present.

The coefficient is explicit. Suppose $c\geq2$, put $S=X\cap Y$, $Z=X\cup Y$, and use increasing node orders. Then

\[
\boxed{
\det K_X(\epsilon)
=\epsilon^{c-2}\sigma\,
\frac{G(Z)G(S)}{G(X)G(Y)}
\det\begin{bmatrix}
D_Z C_Z(q)\\
\partial D_S C_S(q)\\
\text{spectator kernel row}
\end{bmatrix}
+O(\epsilon^{c-1}).
}
\tag{14}
\]

Here $\partial$ translates every node in $S$, so $\partial(x-q)^{-1}=-(x-q)^{-2}$. The derivative block is empty for $c=2$. Place the two colliding blocks first before using this formula, with the same row permutation in the first determinant. Spectators are untouched.

The sign $\sigma$ has an explicit combinatorial prescription. Set $a=\min S$, $b=\max S$. In the ordered list $X\setminus\{a,b\}$, label nodes in $S\setminus\{a,b\}$ as derivative rows and all other nodes as simple rows. Append $Y\setminus\{a,b\}$, all labeled simple. The sign is that of the permutation into the increasing simple list $Z\setminus\{a,b\}$ followed by the increasing derivative list $S\setminus\{a,b\}$.

For a proof of the prefactor, use the common-endpoint basis

\[
h_x(q)=\frac1{x-q}
-\frac{b-x}{b-a}\frac1{a-q}
-\frac{x-a}{b-a}\frac1{b-q}.
\tag{15}
\]

On each mesh, these rows for $x\ne a,b$ form a basis of (13). The determinant of their change of basis from $D_X$ is its complementary minor

\[
(-1)^{i_a+i_b-1}\frac{b-a}{2^{|X|-2}G(X)}.
\tag{16}
\]

Subtract the equal $Y$ row from each common $X$ row. The latter becomes $\epsilon\partial h_x+O(\epsilon^2)$. Reorder the resulting simple and derivative rows as prescribed. The ratios of (16) for $X,Y,Z,S$ cancel their powers of two, endpoint distances and complementary signs, leaving $G(Z)G(S)/[G(X)G(Y)]$. This proves (14) without a determinant quotient or division at a source-dependent zero.

Formula (14) is an analytic collision rule: a surviving overlap replaces the two spectral blocks by one union mesh and a derivative mesh on their shared nodes. The physical row multiset, including its repeated positions, remains the one entering (5). In particular, its phase need not be the phase of a single ordinary train.

## Exact residue rule

Let $\widehat K(\epsilon)=\epsilon^{-r}\det K_X(\epsilon)$, continued holomorphically across zero. Isolate the selected pair factor $\Psi$ in (5), and call all remaining scalar factors, including $H_{1,\kappa}$ and every phase, $R(\epsilon)$. Thus

\[
\mathcal I(\epsilon)=\epsilon^r\Psi(k+\epsilon)R(\epsilon)\widehat K(\epsilon).
\]

For $p=p_0-r\geq1$, the full residue is

\[
\boxed{
\operatorname*{Res}_{\epsilon=0}\mathcal I
=\frac1{(p-1)!}
\left.\partial_\epsilon^{p-1}
\left[\epsilon^{p_0}\Psi(k+\epsilon)
R(\epsilon)\widehat K(\epsilon)\right]\right|_{\epsilon=0}.
}
\tag{17}
\]

At a simple pole, (14) evaluates $\widehat K(0)$ explicitly and no derivative of the physical scalar is needed. At a double pole, one derivative in (17) acts on all factors, including the physical phase and the first-determinant quotient. Dropping those terms would change the complete source.

Higher coefficients of $\widehat K$ follow by Taylor expanding the translated common-endpoint rows (15); the Taylor coefficient of $(x+\epsilon-q)^{-1}$ is $(-1)^j(x-q)^{-j-1}$. Thus the local residue operation closes on a finite set of confluent Cauchy rows and finite derivatives of the retained physical source. This is larger than the class of ordinary or top-gap trains, but introduces no unidentified rational function or omitted source factor.

## One decorated train against an ordinary train

Let the decorated physical train have top $v$, length $s$, and top-gap parameter $h\geq1$. Let the ordinary train have length $t$, top $V$, and augmented spectral interval $Y=[V-t,V+1]\cap(V+\mathbb Z)$. At a physical overlap set

\[
a=|\{v,v+1\}\cap Y|,
\qquad b=|\{v+h,v+h+1\}\cap Y|.
\tag{18}
\]

The two ordinary augmented intervals would share $m+2$ nodes. Therefore $c=m+2-a+b$, and (12) becomes

\[
\boxed{p=\min(m,a-b)-e.}
\tag{19}
\]

In particular, every overlap pole has order at most two, independently of the lengths and of $h$. Negative values again denote zeros.

For a single deleted anchor, $h=1$ and

\[
a-b=\mathbf1_{v\in Y}-\mathbf1_{v+2\in Y}.
\]

This is positive only at the two top boundary levels. At $v=V$, the first-determinant endpoint zero $e\geq1$ cancels it. At $v=V+1$, physical overlap requires $s\geq2$. The remaining bottom-endpoint zero cancels it when $t=s-1$, exactly the case of coincident physical bottoms. Hence

\[
\boxed{h=1:\quad\text{a new overlap pole survives exactly at }v=V+1,
\quad s\geq2,\quad t\ne s-1.}
\tag{20}
\]

At this pole, $m=\min(s-1,t)$, $c=m+1$, and the derivative mesh in (14) has $m-1$ rows. This explicitly includes the case $m=1$, where no derivative row is needed but the physical overlap still survives. These poles are generically nonzero before the counting specialization.

For a concrete minimal example, take a decorated length-three train and an ordinary singleton, with physical rows $(V-1,V,V+1;V)$ at the collision. Their spectral meshes are

\[
X=(V-2,V-1,V,V+2,V+3),\qquad Y=(V-1,V,V+1).
\]

They share exactly two nodes. Formula (14) has positive sign and coefficient $1/2$, and its union mesh is the ordinary four-row mesh centered at the spectral row positions $V-1,V,V+1,V+2$. With $d=-1+\epsilon$,

\[
\Psi_{3,1}(d)=-\frac1{\epsilon(\epsilon^2-4)},
\qquad J_3J_1\operatorname*{Res}_{\epsilon=0}\Psi_{3,1}=\frac1{24}.
\]

Let $R_{\rm phys}$ be the first line of (5), including its complete normalization, source dressing and phase. The full residue is therefore

\[
\boxed{
\operatorname*{Res}_{v=V+1}\mathcal I
=\frac1{48}R_{\rm phys}\big|_{(V-1,V,V+1;V)}
H_{1,\kappa}(V-1,V,V+1,V;z)
\det[g(V-1+j-q_a)]_{j=0,\ldots,3;\,a=1,\ldots,4}.
}
\tag{20a}
\]

The physical phase has the repeated factor $b_{m,t}(V)^2$, while the second determinant has four distinct spectral row positions. It is generically nonzero. By contrast, decorated length two against an ordinary singleton has coincident bottoms at this candidate collision and is regular. This distinction is precisely why the first-determinant endpoint zeros must be kept.

For general gap-decorated meshes on both trains, use (12) directly. It covers unequal deletion histories and, in particular, possible collisions between two promoted source-circle roots. The spectral intersection count must be recomputed rather than inherited from physical interval overlap.

## Endpoint attachment

At a disjoint physical endpoint attachment, the first determinant still has the ordinary orientation rule. With the first block root difference $d=u_\alpha-u_\beta$, the complete density has sign $+$ at $d=t$ and sign $-$ at $d=-s$, after putting the second-kernel rows in the merged physical bottom-to-top order.

If the attached spectral meshes share exactly two nodes, (14) has no derivative block. The new physical train carries the union spectral mesh and the additional scalar

\[
\sigma\frac{G(X\cup Y)G(X\cap Y)}{G(X)G(Y)}.
\tag{21}
\]

This is a closed mesh attachment rule, including its source-independent coefficient. If they share three or more nodes, their second-determinant zero cancels the simple physical attachment pole. If they share zero or one node, the residue exists but generally carries two spectral blocks on the merged physical train. Their union has too many nodes to be the ordinary single-mesh second difference; treating it as such would discard independent affine constraints.

For one top-gap decorated train, two useful scalar specializations follow immediately:

* Append an ordinary train below a decorated train of length $s\geq2$. The union retains the decorated top gap, the shared nodes are adjacent, and (21) is $1$.
* Append an ordinary length-$t$ train above a decorated train with gap parameter $h\leq t$. The ordinary train supplies the missing spectral nodes; the union mesh is completely ordinary and (21) is $1/(h+1)$.

For $h=1$, both endpoint directions therefore close whenever the decorated train has length at least two: the upper decoration persists when the ordinary train is below, and is absorbed with factor $1/2$ when the ordinary train is above. A decorated singleton, or a gap longer than the train appended above it, can instead retain multiple spectral blocks.

## Contour consequence

All identities hold with source variables generic and retain the induced contour order. The promoted root is initially on its deleted source circle. Enlarging it can cross the unshifted contacts described after (8), the ordinary endpoint attachments, and the new overlap poles in (12) or (20). Their residues are present even though the original undeleted row density had no overlap pole.

The counting Hessian, full centered spatial difference and static subtraction commute with these finite local residue identities. They must act on the complete source in (5) and, for a higher pole, on every derivative term in (17). They do not restore the ordinary double-alternant argument automatically.

Thus a transport scheme restricted to ordinary trains and top-gap trains is not closed. Its next local extension must retain physical row multisets together with spectral mesh blocks and their confluent derivatives, source prefactors and root-cycle ancestry. The theorem supplies this first collision operation and its complete coefficients. It does not classify arbitrary subsequent collisions of already confluent blocks. Whether the new overlap terms cancel in the fully integrated anchor-history sum remains an independent question. The separate [complete-train contour transport](rational-anchor-contour-transport.md) does not encounter a spectator train and therefore does not remove this multitrain obstruction.

The [joint source-anchor theorem](rational-joint-source-anchor.md) subsequently identifies the single-anchor overlap with the old negative anchor of the deleted source. It proves the normal-case mixed-residue identity, the exceptional length-two join correction, and a marked-source deletion formula in which at most one spectator retains that deleted-source marker. These identities preserve the joint contour history; they do not make the individual mixed block zero.
