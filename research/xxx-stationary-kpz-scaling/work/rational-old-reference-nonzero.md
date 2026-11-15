# Nonzero integrated old-reference overlap

Date: 2026-11-15. Status: exact directed coefficient calculation with an analytic residue and grading derivation, not independently reviewed. This calculation answers whether the old-reference overlap loop can simply be dropped after source integration. It cannot: its fully source-integrated, time-subtracted spin source already has a nonzero quadratic time coefficient in the minimal surviving overlap.

## Result and convention

Take one physical train of length three, top $v$, with a single deleted top anchor, and one ordinary singleton with top $V$. The remaining order is $n=4$, the row order is the three-row block followed by the singleton, and the density $\mathcal I_{3,1}^{\rm dec}$ includes exactly the remaining-order normalization

\[
\frac1{2^4(4!)^2}.
\]

It does not include the preceding positive-anchor coefficient, original-order source choices, train-history multiplicity, or its chamber crossing sign. Define the positive spectator residue

\[
\mathcal O_\kappa(M,t;v,a,b)
=\operatorname*{Res}_{V=v-1}\mathcal I_{3,1}^{\rm dec}(M,t;v,V,a,b).
\tag{1}
\]

The residue is in the variable $V$, not in the oppositely oriented displacement $v-V-1$. Use the admissible lowest shifted-source rank:

\[
|v|=\rho<\min_j|b_j|\leq\max_j|b_j|<\min_i|a_i|\leq\max_i|a_i|<\epsilon_0<\frac12,
\tag{2}
\]

with all source radii distinct. Empty families are omitted from this convention. Integrate $v$ first, then shifted sources, then unshifted sources. Compact contours and the stated strict nesting make this an allowed order. No claim of rank independence is needed below.

For one labelled source sector with $\ell=3,r=1$, let $B_{3,1}(M,t;\kappa)$ be the integral of (1) over $v$ and all four remaining sources. Then

\[
\boxed{
[t^2]B_{3,1}(0,t;\kappa)
=\frac5{1024}\kappa^{-3}(\kappa-1)(\kappa^2-20\kappa+39),
}
\tag{3}
\]

while its quadratic coefficients at generating separations $M=1,2$ vanish. Hence the physical spin operation at separation one gives

\[
\boxed{
[t^2]\,2\Delta_M\left.\partial_\kappa^2B_{3,1}(M,t;\kappa)\right|_{\kappa=1,M=1}
=-\frac{195}{128}.
}
\tag{4}
\]

All other remaining source sectors have zero quadratic spin coefficient in this radius prescription. Summing the four possible positions of the sole shifted source multiplies (4) by $\binom41=4$, giving $-195/32$. This source-sector factor is separate from every earlier deleted-source or train-history multiplicity. Exact subtraction of $t=0$ leaves (3)–(4) unchanged.

## Complete overlap density

At $V=v-1$ the physical rows are

\[
(v-2,v-1,v;v-1).
\tag{5}
\]

Write $G_x=(g(x-q_j))_j$. The actual second-kernel rows become

\[
G_{v-2},\quad G_{v-1}+\tfrac12G_v,\quad
G_{v+1}+\tfrac12G_v,\quad G_{v-1}.
\]

Subtracting the last row from the second and then the resulting second row from the third proves the exact determinant identity

\[
\det K_X\big|_{V=v-1}
=\frac12\det(G_{v-2},G_{v-1},G_v,G_{v+1}).
\tag{6}
\]

The last row moves into the second position by two transpositions, so the sign in (6) is positive. The ordinary four-row product formula therefore gives

\[
\det K_X\big|_{V=v-1}
=1080\frac{\Delta(q)}{\prod_{j=-3}^{2}P_q(v+j)}.
\tag{7}
\]

The physical scalar dressing, with the repeated physical position in (5), is

\[
A(v-3)A(v-2)^2A(v-1)
B(v-2)B(v-1)^2B(v).
\]

It cancels the appropriate factors in (7). Define the holomorphic first-determinant quotient near the small source/root disk by

\[
\mathcal G_\kappa(v;z)
=\frac{Q(v)}{\Delta(z)}
\operatorname*{Res}_{V=v-1}\operatorname*{Res}_{\text{length-three train}}\det M_\kappa,
\qquad Q(x)=A(x)B(x-1).
\tag{8}
\]

The remaining first-determinant endpoints are at nonzero integer shifts, so (8) is holomorphic when $v$ and the common source coordinates tend to zero. Combining both complete factors gives

\[
\begin{aligned}
\mathcal O_\kappa(M,t)
={}&\frac{(-1)^{\ell r}1080}{2^4(4!)^2}
\kappa^{M-\ell}\mathscr S_{\ell,r}(a,b)\mathcal G_\kappa(v;z)\\
&\times\frac{A(v-2)}{A(v)^2A(v+1)A(v+2)B(v-3)B(v+1)B(v+2)}
W^M e^{itE},
\end{aligned}
\tag{9}
\]

where $\mathscr S=\Delta(z)\Delta(q)/\mathcal D$ is the full mixed source factor and

\[
W=\frac{v(v-1)}{(v-3)(v-2)}\prod_i h(a_i)^{-1}\prod_jh(1+b_j)^{-1},
\]

\[
E=\sum_i e(a_i)+\sum_j e(1+b_j)-e(v-2)-2e(v-1)-e(v).
\tag{10}
\]

In particular the repeated physical phase is retained. Formula (9) happens to have no $v=b_j$ divisor in this minimal overlap. This special cancellation is not used to extend the chosen radius prescription.

## Leading counting polynomial

For the sector $\ell=3,r=1$, only the value of (8) at $v=0$, $a_1=a_2=a_3=b=0$ is needed. Its original-source polynomial is then

\[
Q(x)=x^3(x-1).
\]

The two-train first-determinant compression computes this value without assigning a value to either singular determinant separately. Set the selected physical rows to $(-2,-1,0)$, leave $V$ generic, and write the interpolation weights as

\[
q_0=-\frac{12}{V+2},\qquad q_1=\frac2{V+1},\qquad q_2=0,
\qquad q_* =\frac{V^2(V-1)}{(V+2)(V+1)}.
\tag{11}
\]

Put $S_1=q_0+\kappa q_1$ and

\[
K_{12}=q_*\left[q_0\left(-\frac1{V+3}+\frac\kappa{V+1}\right)
+\kappa q_1\left(-\frac1{V+2}+\frac\kappa V\right)\right],
\]

\[
K_{21}=q_*\left[q_0\left(\frac1{V+1}-\frac\kappa{V+3}\right)
+q_1\left(\frac1V-\frac\kappa{V+2}\right)\right].
\tag{12}
\]

The diagonal row-sum identity gives

\[
\det K=(\kappa-1)^2S_1q_*-(\kappa-1)(S_1K_{21}+q_*K_{12}).
\]

After multiplying the scalar first-determinant normalization by $Q(v)$ and dividing by $\Delta(z)$, its value at $v=0$ is

\[
\mathcal NQ_{\rm top}=\frac{(V+1)(V+2)^2}{12V^4(V-1)^2}.
\]

The required rational residue is therefore

\[
\boxed{
\mathcal G_\kappa(0;0,0,0,1)
=\operatorname*{Res}_{V=-1}(\mathcal NQ_{\rm top}\det K)
=\frac{(\kappa-1)(\kappa^2-20\kappa+39)}6.
}
\tag{13}
\]

Equations (11)–(13) are also evaluated by the accompanying [exact SymPy script](rational-old-reference-coefficient.py). It performs rational simplification and finite polynomial coefficient extraction, with no numerical simulation or quadrature.

## Source and time residue

At $M=0$, the only quadratic time term that can supply both the $v$ residue and the sole shifted-source residue has one pole from $-e(v)$ and one from $e(1+b)$:

\[
-e(v)=\frac1{2v}+O(1),\qquad e(1+b)=\frac1{2b}+O(1),
\qquad [t^2]e^{itE}\big|_{v^{-1}b^{-1}}=-\frac1{4vb}.
\tag{14}
\]

No derivative in $v$ or $b$ is needed for this term. In the prescribed $|b|<|a_i|$ chamber the exact mixed source factor is

\[
\mathscr S_{3,1}
=\frac{\Delta(a)^2}{\prod_{i<i'}[1-(a_i-a_{i'})^2]}
\prod_{i=1}^3\frac{1+b-a_i}{b-a_i}.
\tag{15}
\]

After taking the $b$ residue in (14), (15) is evaluated at $b=0$. Its leading homogeneous term is $-\Delta(a)^2/(a_1a_2a_3)$. Thus no mixed pole has been discarded or replaced by an opposite contour expansion.

At $v=b=0$, the analytic endpoint ratio in (9) has constant value

\[
\frac{A(-2)}{A(1)A(2)B(-3)B(1)B(2)}\longrightarrow\frac16.
\tag{16}
\]

The sign $(-1)^{\ell r}=-1$ cancels the leading minus sign from (15). Together with $A(0)^{-2}$, the complete leading rational source factor is

\[
\frac5{256}\,\kappa^{-3}\mathcal G_\kappa(0;0,0,0,1)
\frac{\Delta(a)^2}{a_1^3a_2^3a_3^3}.
\tag{17}
\]

It is homogeneous of total source degree $-3$. Every omitted analytic correction has positive total degree and cannot contribute to the three source residues. The exact Vandermonde coefficient is

\[
\oint_{a_1,a_2,a_3}\frac{\Delta(a)^2}{a_1^3a_2^3a_3^3}=-6.
\tag{18}
\]

Multiplying (17) by the time factor $-1/4$ and (18), then substituting (13), proves (3).

## Quadratic source-sector exclusion

The exclusion of other sectors retains the same nesting. For fixed nonzero unshifted sources, the rational factor (9) is holomorphic in every shifted source $b_j$ near zero: all mixed poles $b_j=a_i$ remain outside its circle, and all shifted endpoint denominators are at nonzero integer shifts. The spatial source factor supplies $b_j^M$. Therefore its residue requires at least $M+1$ powers from that source's time phase. Likewise, with all sources fixed, the physical top factor supplies $v^M$ and its origin residue requires at least $M+1$ row-time powers. A sector with $r$ shifted sources consequently requires time order at least

\[
(r+1)(M+1).
\tag{19}
\]

At quadratic order this excludes every $r\geq2$, excludes $r=1$ at $M=1,2$, and excludes $M=2$ even when $r=0$.

It remains to exclude the all-unshifted sector $\ell=4$ at $M=0,1$. Its source factor is $\Delta(a)^2$ of degree $12$, times $A(v)^{-2}$ and an analytic function. The spatial source factors contribute $\prod a_i^{-M}$. If $p$ row-time powers and $k-p$ source-time powers are used at total order $k\leq2$, the $v$ residue requires at most $d=p-M-1$ derivatives in $v$. Those derivatives can add at most $d$ to the inverse total source degree, while the source-time factors add at most $k-p$. Hence every possible source term has total degree at least

\[
12-8-4M-d-(k-p)=5-3M-k.
\tag{20}
\]

For $k=2$ this is $3$ at $M=0$ and $0$ at $M=1$, both strictly above the degree $-4$ required for four source residues. The all-unshifted quadratic coefficient is therefore zero. This proves that (3) is the only labelled source-sector contribution needed for the spin coefficient at $m=1$.

Finally,

\[
\left.\partial_\kappa^2\left[\kappa^{-3}(\kappa-1)(\kappa^2-20\kappa+39)\right]\right|_{\kappa=1}=-156.
\]

The $M=1,2$ quadratic generating terms vanish by the preceding argument, so the factor $2\Delta_M$ contributes twice the $M=0$ value and yields (4).

The nonzero result rules out deleting this old-reference overlap after the complete remaining-source integration, even with the spin mark and static subtraction. It does not show that the overlap survives a larger signed contour/history sum; the joint compact/merged regrouping supplies precisely other terms with which it can combine.
