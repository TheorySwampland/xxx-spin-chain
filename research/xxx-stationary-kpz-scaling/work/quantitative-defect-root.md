# Uniform isolation of a single defect zero

Date: 2026-11-01. Status: deterministic quantitative finite-ring theorem, not independently reviewed. No numerical computation was performed.

The [finite-ring defect invariant](defect-spectral-invariant.md) has a uniform version on polynomially growing rings. Its proof uses relative projector expansions, so small regular overlaps produce a cost per inserted projector rather than a product over the entire background. The resulting conserved local momentum has exponentially small error when the defect size is exponential in a shell index and all other cutoffs are polynomial.

This result does not identify a conserved local marker for the actual infinite chain. Its source-sensitive refinement covers an adjacent two-gap crossover, but does not prove persistence of the surrounding regularity conditions.

## Statement

Write $S_n=n\cdot\sigma$ and $L_n(q)=qI+S_n$. In a ring of $N=M+2\geq3$ spins, distinguish adjacent spins $u,v$ and write

\[
\tau(q)=\operatorname{tr}\bigl(R(q)L_v(q)L_u(q)\bigr),
\qquad R(q)=L_{r_M}(q)\cdots L_{r_1}(q).
\tag{1}
\]

The reduced ring consists of $r_1,\ldots,r_M$. For $M=1$ its single closing overlap is one. Suppose all its cyclic neighboring overlaps obey

\[
|\langle r_{j+1}|r_j\rangle|^2
=\frac{1+r_{j+1}\cdot r_j}{2}\geq b,
\qquad 0<b\leq1.
\tag{2}
\]

In particular this includes the bond joining the two exterior spins after removing $u,v$. Put $\eta=|u+v|$. There are absolute constants $c_0,c_1,C>0$ such that, if

\[
\frac{M\eta}{b^{3/2}}\leq c_0,
\tag{3}
\]

then $\tau$ has exactly one zero, counted with multiplicity, in

\[
|q-1|<c_1\frac bM.
\tag{4}
\]

This zero $q_*$ is simple. With

\[
K=\frac{\tau(1)}{\operatorname{tr}R(1)},
\tag{5}
\]

it satisfies

\[
\boxed{
|q_*-1|\leq C\frac\eta{\sqrt b},
\qquad
|2(1-q_*)-K|\leq C\frac{M\eta^2}{b^2}.
}
\tag{6}
\]

The ratio in (5) is local despite its trace notation. In the exterior-spin convention of the [defect note](defect-spectral-invariant.md),

\[
\boxed{K=4\frac{\langle w|v\rangle\langle v|u\rangle
\langle u|p\rangle}{\langle w|p\rangle}.}
\tag{7}
\]

All arbitrary spinor phases cancel. Its absolute value is at most $2\eta/\sqrt b$.

When $K$ is smaller than that upper bound, a sharper source-sensitive version is

\[
\boxed{
|q_*-1|\leq C|K|,
\qquad
|2(1-q_*)-K|
\leq C\left[\frac M b|K|^2+
\frac{M\eta}{b^{3/2}}|K|\right].
}
\tag{7a}
\]

This refinement retains the additional cancellation at an adjacent two-gap crossover.

## Relative projector expansion

Let $P_j=(I+S_{r_j})/2$ and $Q_j=I-P_j$. For $s=q-1$ and $z=s/(2+s)$,

\[
L_{r_j}(q)=(q+1)(P_j+zQ_j),
\qquad \mathcal R_z=\prod_{j=M}^{1}(P_j+zQ_j),
\qquad r_0=\operatorname{tr}\mathcal R_0\ne0.
\tag{8}
\]

Replacing projectors on a set of $k$ sites changes at most $2k$ overlaps in the cyclic rank-one trace. Each changed numerator overlap has modulus at most one, and each original denominator has modulus at least $\sqrt b$. Consequently

\[
\left|\frac{\operatorname{tr}\mathcal R_z}{r_0}-1\right|
\leq\left(1+\frac{|z|}{b}\right)^M-1.
\tag{9}
\]

For an arbitrary fixed matrix $A$, opening the cyclic overlap at its insertion gives the companion bounds

\[
\left|\frac{\operatorname{tr}(\mathcal R_zA)}{r_0}\right|
\leq\frac{\|A\|}{\sqrt b}
\left(1+\frac{|z|}{b}\right)^M,
\tag{10}
\]

\[
\left|\frac{\operatorname{tr}((\mathcal R_z-\mathcal R_0)A)}{r_0}\right|
\leq\frac{\|A\|}{\sqrt b}
\left[\left(1+\frac{|z|}{b}\right)^M-1\right].
\tag{11}
\]

To justify (10), a term with $k$ changed sites has at most $2k$ changed internal overlaps; its remaining closing matrix element is bounded by $\|A\|$, at the cost of the one original closing overlap. Summing the binomial majorant proves the assertion. The same proof works when every site is changed, and for $M=1$ directly.

## Root estimate

Set $\delta=u+v$ and $B=L_v(1)L_u(1)=4P_vP_u$. Exactly,

\[
\|B\|=2\eta,
\qquad
L_v(1+s)L_u(1+s)=B+s(2I+S_\delta)+s^2I.
\tag{12}
\]

After dividing by the nonzero factor $(q+1)^Mr_0$, the trace is

\[
F(s)=(2s+s^2)\frac{\operatorname{tr}\mathcal R_z}{r_0}
+\frac{\operatorname{tr}[\mathcal R_z(B+sS_\delta)]}{r_0}.
\tag{13}
\]

Here $F(0)=K$. On $|s|\leq c b/M$, with $c$ a sufficiently small absolute constant, equations (9)–(11) show that the first term differs from $2s$ by at most $C c|s|$, while the insertion term is bounded by $C\eta/\sqrt b$. Choose $c_1$ small first and then $c_0$ small relative to it. On $|s|=c_1b/M$, the difference from $2s$ is strictly smaller than $2|s|$. Rouché's theorem gives exactly one zero in (4).

The same argument on $|s|=C\eta/\sqrt b$, using (3) and an absolute $C$ sufficiently large, localizes that zero as in (6). In this smaller disk, the binomial remainder is at most $C M|s|/b$. Substitution in (13) yields

\[
|F(s)-(2s+K)|
\leq C\left[
|s|^2+\frac{M|s|^2}{b}
+\frac{\eta|s|}{\sqrt b}
+\frac{M\eta|s|}{b^{3/2}}
\right]
\leq C\frac{M\eta^2}{b^2}.
\tag{14}
\]

Evaluating at the zero proves the second bound in (6). If $\eta=0$, equation (12) factors out $q^2-1$ exactly, and (9) proves the same assertion with $q_*=1$.

For (7a), use the first inequality in (14) on $|s|=C|K|$. The linear remainder is at most a small constant times $|s|$ by (3), and the quadratic remainder has the same property because $|K|\leq2\eta/\sqrt b$. Rouché again localizes the same zero. Substitution of $|s_*|\leq C|K|$ in that inequality proves (7a). If $K=0$, equation (13) gives the exact zero $s_*=0$ and the statement follows without a limiting argument.

## Polynomial shell consequence

Let $\epsilon_n=2^{-n}$, $M\leq n^D$, $b\geq n^{-K_0}$, and $\eta\leq\epsilon_n n^{K_1}$, where the exponents are fixed. Condition (3) then holds for all sufficiently large $n$, and

\[
\boxed{
\left|\frac{2(1-q_*)}{\epsilon_n}-\frac K{\epsilon_n}\right|
\leq C\epsilon_n n^{D+2K_1+2K_0}.
}
\tag{15}
\]

The zero is separated from every other trace zero by a polynomial neighborhood of the rank-one label. Whenever a trajectory of this same periodic ring satisfies these hypotheses, its unique zero in that neighborhood is the same conserved zero. The estimate is pointwise at each such time and therefore does not accumulate an error per visit. A longitudinal component of $K/\epsilon_n$ separated from zero by more than the right side cannot reverse between two such configurations.

Under the local regularity assumptions in the earlier defect note, $K/\epsilon_n$ is the cylinder momentum plus its controlled local expansion error. Thus the formerly volume-dependent invariant now has an explicit polynomial-window error.

The sharper version also covers a crossover where the removed pair has $\eta\leq\sqrt{\epsilon_n}\,n^{K_1}$ but $|K|\leq\epsilon_n n^{K_2}$. If the reduced ring is still regular, (7a) gives

\[
\left|\frac{2(1-q_*)-K}{\epsilon_n}\right|
\leq C\left[
\epsilon_n n^{D+K_0+2K_2}
+\sqrt{\epsilon_n}\,n^{D+3K_0/2+K_1+K_2}
\right].
\tag{16}
\]

The [adjacent-gap calculation](adjacent-gap-transfer.md) gives precisely this extra local cancellation: both consecutive spinor overlaps in (7) have size $O(\sqrt\epsilon)$, while the denominator remains regular. Removing either suitable adjacent pair leaves the same trace polynomial, so its unique zero is unchanged by that choice. This controls the spectral marker through a two-gap crossover whenever its reduced-ring bounds hold.

The conclusion is still restricted to the same finite periodic dynamics. Applying it to an interval of the infinite chain requires a boundary-error estimate; replacing its exterior by a periodic closure is not free. It does not prove that the required regular reduced background persists under the dynamics. Those issues remain necessary for the actual rapid-return estimate in [the roof criterion](pulse-return-roof.md).
