# A generating two-time spin field

Date: 2026-11-01. Status: exact local differential identity, stationary first-derivative law, and measurable reconstruction for the selected classical chain, not independently reviewed. No numerical computation was performed.

At one fixed lattice site, the two commuting spin times give a continuous-plane spin field satisfying a traveling-wave Landau–Lifshitz equation. Its spin and two first derivatives determine the two neighboring spins explicitly. Iterating this relation shows that the joint-time germ of one spin generates the entire iid-chain probability space. The conditional law of the first derivatives is also explicit: two linear combinations are independent planar Cauchy variables.

The relation between the Ablowitz–Ladik hierarchy and traveling-wave two-dimensional Landau–Lifshitz fields is established in [Pritula–Vekslerchik, equations (1.5), (1.11), and Section 2](https://arxiv.org/pdf/nlin/0009043v2). The calculation below fixes it directly in this unit's selected physical-spin convention, without removing a temporal frame. The stationary derivative law and reconstruction concern the actual iid ensemble used here. No soliton-gas law or stationary KPZ profile is inferred from the continuum equation.

## Two physical time derivatives

Use the actual commuting selected fields with a common coefficient $\kappa>0$,

\[
An_j=\kappa(g_j-g_{j-1}),\qquad
Bn_j=\kappa(a_{j-1}-a_j),
\]

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}}.
\tag{1}
\]

At site $j$, write $n=n_j$, and let $J_n v=n\times v$ on the tangent plane. Define the two stereographic neighbor tangents

\[
T_-=
\frac{n_{j-1}-(n_{j-1}\cdot n)n}{1+n_{j-1}\cdot n},\qquad
T_+=
\frac{n_{j+1}-(n\cdot n_{j+1})n}{1+n\cdot n_{j+1}}.
\tag{2}
\]

The pair equations give exactly

\[
\boxed{An=\kappa J_n(T_-+T_+),\qquad
Bn=\kappa(T_--T_+).}
\tag{3}
\]

Every quantity in (2)–(3) belongs to $L^p$ for $p<2$. These are genuine first derivatives of the bounded spin under the selected groups; an $L^2$ generator domain is not being assumed.

Inverting (3) yields

\[
\boxed{
T_- =\frac{Bn-J_nAn}{2\kappa},\qquad
T_+ =\frac{-Bn-J_nAn}{2\kappa}.}
\tag{4}
\]

The neighboring spins are then recovered by the bounded rational formula

\[
\boxed{
n_{j\pm1}=
\frac{(1-|T_\pm|^2)n_j+2T_\pm}{1+|T_\pm|^2}.}
\tag{5}
\]

Indeed $|T_\pm|^2=(1-n_j\cdot n_{j\pm1})/(1+n_j\cdot n_{j\pm1})$, so (5) is the inverse stereographic map based at $n_j$. It retains both orientation and the choice of spatial direction.

## Closed local equation on the time plane

Use the stereographic coordinate $z=(n^x+in^y)/(1+n^z)$, with

\[
n(z)=\frac{(2\operatorname{Re}z,2\operatorname{Im}z,1-|z|^2)}{1+|z|^2}.
\]

Put $D_+=B+iA$, $D_-=B-iA$. The action of $J_n$ on this complex tangent coordinate is multiplication by $i$. The tangent gradient of the right bond has coordinate

\[
T_+^z=\frac{1+|z_j|^2}{2}
\frac{z_{j+1}-z_j}{1+\overline z_jz_{j+1}}.
\]

Consequently (3) becomes the exact directed pair

\[
\boxed{
D_+z_j=-\kappa(1+|z_j|^2)
\frac{z_{j+1}-z_j}{1+\overline z_jz_{j+1}},\qquad
D_-z_j=\kappa(1+|z_j|^2)
\frac{z_{j-1}-z_j}{1+\overline z_jz_{j-1}}.
}
\tag{6}
\]

The common time generators commute. Differentiate the first equation by $D_-$ and use the second equation at site $j+1$. To display the cancellation, let $z=z_j$, $w=z_{j+1}$, $N=1+|z|^2$, $d=1+\overline zw$, and

\[
f=-\kappa N\frac{w-z}{d}=D_+z.
\]

Its three partial derivatives are

\[
f_z=\kappa+\frac{2\overline z}{N}f,\qquad
f_{\overline z}=\kappa\frac{(w-z)^2}{d^2},\qquad
f_w=-\kappa\frac{N^2}{d^2}.
\tag{7}
\]

Now $D_-\overline z=\overline f$ and
$D_-w=-\kappa(1+|w|^2)(w-z)/\overline d$. The identity

\[
(1+|z|^2)(1+|w|^2)-|w-z|^2=|d|^2
\]

reduces the last two chain-rule terms to $-\kappa f$. Hence

\[
D_-D_+z-
\frac{2\overline z}{1+|z|^2}(D_-z)(D_+z)
=\kappa(D_-z-D_+z)=-2i\kappa Az.
\tag{8}
\]

The coordinate-invariant form is

\[
\boxed{
(A^2+B^2)n_j+
\bigl(|An_j|^2+|Bn_j|^2\bigr)n_j
+2\kappa n_j\times An_j=0.
}
\tag{9}
\]

Equivalently,

\[
\boxed{2\kappa An_j=n_j\times(A^2+B^2)n_j.}
\tag{10}
\]

On a finite ring the selected two-time field is smooth and (9)–(10) are classical equations everywhere on its nonsingular configuration orbit. If $x$ and $y$ denote its $A$ and $B$ time coordinates, respectively, it is a Landau–Lifshitz traveling-wave profile with velocity $(-2\kappa,0)$ in the convention $S_\tau=S\times\Delta S$.

For the infinite selected chain, (6)–(10) are local rational differential identities at nonsingular configurations, and the actual one-direction second derivatives at each fixed time have those expressions. The second derivatives and quadratic first-derivative terms need not be integrable in probability. No joint sample regularity on the entire uncountable time plane, and no unqualified interchange with expectation, is asserted. The measurable result below uses only the established first $L^p$ derivatives, not such an interchange.

## Exact stationary first-derivative law

Conditional on $n_j=n$, its two neighbors are independent uniform spins. In any oriented orthonormal frame of $T_nS^2$, the two tangents in (2) are therefore independent with density

\[
\boxed{\frac{d^2t}{\pi(1+|t|^2)^2}.}
\tag{11}
\]

The conditional distribution is independent of the chosen central spin, once its tangent plane is identified with $\mathbb R^2$. This is the elementary stereographic area formula. It is a first-derivative distribution at one time, not independent noise at successive times.

For $U=An_j$ and $V=Bn_j$, the linear transformation (3) has absolute real Jacobian $4\kappa^4$. Thus the conditional joint density is

\[
\boxed{
p(U,V\mid n)=\frac1{4\pi^2\kappa^4}
\left(1+\frac{|V-J_nU|^2}{4\kappa^2}\right)^{-2}
\left(1+\frac{|V+J_nU|^2}{4\kappa^2}\right)^{-2}.
}
\tag{12}
\]

In particular the two time derivatives are not independent planar variables. Their independent coordinates are precisely the two combinations in (4), which reconstruct the independent left and right neighbor. The finite moments below order two and the divergent second moments agree with the adopted short-time cusp theorem.

There is also an exact signed area relation,

\[
\boxed{
n_j\cdot(An_j\times Bn_j)
=\kappa^2\bigl(|T_+|^2-|T_-|^2\bigr)
=\kappa^2\bigl(e^{e_j}-e^{e_{j-1}}\bigr),
}
\tag{13}
\]

where $e_j=-\log[(1+n_j\cdot n_{j+1})/2]$. The scalar variables $|T_+|^2$ and $|T_-|^2$ are independent with tail $(1+x)^{-1}$. Their difference is generally not $L^1$; subtracting them does not turn (13) into an integrable stationary Ward identity. This is the same critical endpoint that appears in the [two-time energy Toda equation](two-time-energy-toda.md).

## The single-spin joint-time germ generates the chain

For any $\epsilon>0$, let $\mathcal O_\epsilon$ be the completed sigma-algebra generated by

\[
\{n_0\circ G_A(t)G_B(s):
t,s\in\mathbb Q,\ |t|,|s|<\epsilon\}.
\tag{14}
\]

Then

\[
\boxed{\mathcal O_\epsilon=\sigma\{n_j:j\in\mathbb Z\}
\quad\text{modulo null sets, for every }\epsilon>0.}
\tag{15}
\]

To prove this, first work at a rational interior point of the time square. The difference quotients of its central spin along either rational time direction converge in $L^p$, $1<p<2$, to $An_0$ and $Bn_0$ evaluated at that point. Their limits in probability are $\mathcal O_\epsilon$-measurable. Formulas (4)–(5) therefore make the two neighboring spins measurable throughout a smaller rational time square. Their first derivatives are obtained in the same way, giving the next neighbors on a still smaller square. After any fixed finite number of steps the square has positive width, and time zero lies in it. Hence every $n_j$ at time zero is measurable in $\mathcal O_\epsilon$.

Only countably many rational points, sites, and difference-quotient sequences are needed. Strong continuity of the selected groups supplies the limits at each point, and completion handles the resulting null sets. The reverse inclusion is automatic because the entire deterministic time orbit is a measurable function of the initial spin configuration.

The argument does not assume that a sample has a smooth joint-time germ as a function on an open set. It is a statement about countable orbit observations and their first-derivative limits in probability. It also does not give a stable inverse estimate: remote spins require repeated differentiation on shrinking windows. Thus (15) is compatible with small or decaying two-point correlations and supplies no propagation-speed bound.

## Consequence and remaining statistical question

The selected stationary chain can therefore be viewed through one generating random traveling-wave spin field. Its spatial neighbors are actual Bäcklund-type differential transforms of that field, with the iid stationary first-derivative law (11). This gives a source-preserving connection to the continuous-plane Landau–Lifshitz formulation, rather than identifying only spectral eigenvalues or dropping orientation data.

The continuum equation alone does not select its random solution, and its first-derivative law alone does not determine all multi-time distributions. The generating construction retains the full original iid-chain law, including arbitrarily high derivative information. An explicit solution theory for this stationary random field, with uniform control of its differentiated spatial iterates, would be needed to evaluate the long-time spin profile through this route. The fixed-site temporal limit remains the common invariant projection from [the ordered-frame theorem](frame-corrector-mixing.md); its value and the KPZ scaling limit are not determined here.
