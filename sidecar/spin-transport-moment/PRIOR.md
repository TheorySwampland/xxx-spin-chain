# Prior work and scope · 先行工作与范围

Checked on 12 December 2026 (UTC). The comparison concerns the continuous-time, unit-exchange spin-$1/2$ XXX chain in the full normalized trace. The microscopic question, the two moment laws, and identification of the exact stationary profile are distinct claims. This is a bounded comparison with accessible sources. It does not establish priority.

核对截至 2026 年 12 月 12 日（UTC）。比较对象是交换系数为一、自旋为 $1/2$、无限温度全迹下的连续时间 XXX 链。对照时区分了原始微观体系、两个矩的渐近律和指定平稳剖面的识别。检索有范围，不能据此断言首创。

## Question · 题面

Problem 98 of the *Theoretical Physics Research Atlas*, “Stationary KPZ two-point scaling in the isotropic XXX chain”, asks for **one** positive scale independent of time and test function, with convergence against **every** complex Schwartz function. The scale uses the unit-variance rescaling of [Prähofer and Spohn, version 2][ps], equations (1.8) and (3.27)–(3.42). This is the spatial two-point density. The question does not ask for the one-point height law. The question is cited by title and version. The manuscript gives its mathematical statement in full in §15. The snapshot is `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`. The entry itself was last changed at `eb4ebec9ae173e165f84626d1c5d55e6ce439015`. Searches of the issue and pull request index for “98”, “XXX” and “stationary KPZ” did not return an amendment to this entry.

题面要求先作热力学极限，一个固定的正尺度对所有复 Schwartz 测试同时成立。两个空间矩的权函数都不属于这一测试类。论文另证矩的常数极限，在第 15 节给出唯一可能尺度。与目标函数是否相等仍未判定。题面按名称、题号和版本注明，原题的数学内容见正文第 15 节，目标剖面的公开出处见 [Prähofer 与 Spohn][ps]。

## Comparison · 成果对照

| Source / 来源 | What it establishes or studies / 对象与结论 | Boundary relevant here / 比较边界 |
| --- | --- | --- |
| [Steinigeweg, Wichterich and Gemmer][swg] (15)–(17), [Mendl and Spohn][ms] (2.20)–(2.23), [Doyon and Spohn][ds] (4.53) | Continuity-equation sum rules, spatial moments and integrated-current fluctuations. 连续性方程的矩与流求和关系。 | These identities have precedents. Here (2.9) is derived with the precise quantum full-trace factors. 需另证长时间界。 |
| [Žnidarič][zn], [Ljubotina et al. 2017][lzp17] and [2019][lzp19], [Takeuchi et al.][takeuchi] Figs. 3 and 6 | Boundary driving, quenches, profile comparisons and transfer variance. 边界驱动、淬火及两点函数与转移方差的数值研究。 | These works motivate the exponents and the comparison with KPZ. Numerical agreement at accessible times does not give estimates for every sufficiently large real time. |
| [Prosen][prosen] (7), [Carmelo and Prosen][cp], [Ilievski et al.][super] (4)–(5), (9)–(12) | Lower bounds, ballistic weight and a divergent diffusion bound. 涉及扩散下界、弹道权重以及流体理论中的发散下界。 | A zero Drude weight and a divergence lower bound do not determine the two growth exponents. These results are not hypotheses of the proof. |
| [Gopalakrishnan and Vasseur][gv] (9)–(10), [Ilievski et al.][uni] around (27), [De Nardis et al.][stability] (2)–(3) | Kinetic and hydrodynamic predictions for $D(t)$ of order $t^{1/3}$, $z=3/2$, and a conductivity exponent $-1/3$. 这些输运指数已有明确的先行预测。 | The paper treats integrated spectral mass and the Laplace transform. It does not assume a real-frequency density, a thermal quasiparticle cutoff or a screening time. |
| [Doyon][doyon] Theorem 5.3 A | Hydrodynamic projection under additional clustering and coupling hypotheses. 额外聚类与耦合条件下的超扩散限制。 | A fully diagonal spin coupling cannot simply be presumed. At zero field a spin flip makes the spin current odd and the squared longitudinal spin charge even. |
| [Two-mode theory][nlfh] (7)–(10), [magnetization transfer experiment][exp], [coupled KPZ equations][coupled] | Effective equations, two-point profiles and higher statistics. 有效方程与高阶统计可提出不同检验。 | Statements about full counting statistics or a discrete-time experiment do not decide the specified continuous-time two-point identity. |
| [Soliton gas mapping][soliton] v3, [multispecies gas][gas] v1 | Effective models for anomalous diffusion and superdiffusion. The versions checked are dated 7 December and 24 November 2026, respectively. | A time-dependent cutoff in a gas model is not an input to the present microscopic estimates. 本文不假定有效气体与量子链等价。 |
| [Folded XXZ][folded], [infinite-repulsion Hubbard dynamics][hubbard], [chaotic circuits][circuit] | Exact or effective accounts of anomalous transport in related systems. | The dynamical systems differ. 强各向异性、无限斥力及离散时间电路均不能直接替代本题的哈密顿量。 |

## Operator method · 算子方法

* [Ilievski, Medenjak and Prosen][imp], (3)–(9), use the higher-spin XXX Lax matrix and periodic transfer matrices. The unitary in (3.2) uses the same algebra at spectral parameter $1/2+i\lambda$ divided by $\sqrt{a^2+\lambda^2}$. 本文重证半链吸收、逆变换和时间导数。
* [Zadnik et al.][zadnik], (4)–(7), give a fused spin matrix. With their spectral parameter set to $-(\lambda-\mu)$ and the largest-spin eigenvalue divided out, the Gamma recursion gives (3.24). The [publisher correction][zcor] concerns the third scaled cumulant in §IV C 1 and (D11). The v3 arXiv record also notes the addition of (D17). The interchange formula used here is in the main text. 勘误不涉及所用的融合矩阵公式。
* [Pozsgay][poz] (11), (13)–(21) uses segmented monodromy matrices and auxiliary insertions for current operators. [Krajnik et al.][fish] §1.1 and (2.7)–(2.10) provide a related classical sweep construction. 论文第 4、5 节所需的是有界张量阶上的一致估计和同一切口反序源的消去。第 12 节再将估计延至动量平方商的零点。

## Public collection · 公开资料

The following are pinned public snapshots. The inspection concerns statements and source text, with no new compilation or verification of any external code. The institutional affiliation of a collection does not imply endorsement of this manuscript.

* **OpenAI**　[Manuscript list][oai] and [formalization catalog][oaif] at `231fff3d84657fd4e36282e32c099d048bbe6b68`. The [Heisenberg model][model] sums interior bonds of boxes with the ferromagnetic sign. [Thermodynamic dynamics][thermo] includes `dynamics_converges` and `dynamics_locallyUniform`. These are relevant to fixed-time dynamics. The manuscript collection also covers spin-one gaps and thermodynamics of ferromagnets. No corresponding late-time moment or fixed-profile theorem was located. 开放盒的热力学动力学和静态磁性结论各有自己的模型及极限次序。
* **Anthropic**　[Published project list][ant] at `6bb031d7ecd6f25331359cd20e5d4333f389da9b`. The indexed projects include analytic number theory, complexity, lattice problems and a Hilbert-space invariant subspace result. No entry was identified for this spin-chain transport problem. 未将目录中未命中解释为对未公开工作的判断。
* **Google DeepMind**　[Formal Papers and PaperLib][gdm] at `6fbdced1be1cb1154052f19f5ca64052e32dc819`. [XXXBetheAnsatz][bethe] gives the action of a finite transfer operator on a Bethe vector under hypotheses. [LiebRobinson][gdlr] treats nearest-neighbor propagation. [KPZSpaces][kpz] concerns height functions, kernels and KPZ constructions. These are separate from a derivation of long-time quantum full-trace transport. 有限链作用公式、传播界和 KPZ 相关定义没有给出两者的尺度对应。
* **Hexagon**　[Pei Wu, 2611.01358v1][wu] studies periodic XXX Bethe root counts through intersection multiplicities, with conditional and unresolved singular-root issues. [Guillaume Barraquand, 2611.00983v1][qssep] treats a single particle with Brownian driving on a different moving spatial window. 所查的 Bethe 计数和随机单粒子动力学均不能给出指定全迹两点函数的晚时极限。

The review compared the public records under Heisenberg, isotropic XXX, superdiffusion, spin transport, KPZ, current fluctuations and the cited papers' version histories. The precise object of comparison was the combination of the microscopic dynamics, normalization, quantifiers and conclusions. No claim is made that the search is exhaustive.

[ps]: https://arxiv.org/pdf/cond-mat/0212519v2
[swg]: https://arxiv.org/pdf/0906.2113v2
[ms]: https://arxiv.org/pdf/1412.4609v1
[ds]: https://arxiv.org/pdf/1705.08141v3
[zn]: https://arxiv.org/abs/1103.4094v2
[lzp17]: https://arxiv.org/abs/1702.04210v2
[lzp19]: https://arxiv.org/abs/1903.01329v2
[takeuchi]: https://arxiv.org/pdf/2406.07150v3
[prosen]: https://arxiv.org/pdf/1310.8629v1
[cp]: https://arxiv.org/abs/1611.08582v1
[super]: https://arxiv.org/pdf/1806.03288v3
[gv]: https://arxiv.org/pdf/1812.02701v2
[uni]: https://arxiv.org/pdf/2009.08425v2
[stability]: https://arxiv.org/pdf/2102.02219v3
[doyon]: https://arxiv.org/pdf/1912.01551v2
[nlfh]: https://arxiv.org/pdf/2212.03696v5
[exp]: https://arxiv.org/abs/2306.09333v2
[coupled]: https://arxiv.org/abs/2504.04162v2
[soliton]: https://arxiv.org/abs/2603.02171v3
[gas]: https://arxiv.org/abs/2611.33274v1
[folded]: https://arxiv.org/abs/2609.37512v2
[hubbard]: https://arxiv.org/abs/2602.24008v3
[circuit]: https://arxiv.org/abs/2610.07143v1
[imp]: https://arxiv.org/pdf/1506.05049v2
[zadnik]: https://arxiv.org/pdf/2406.01571v3
[zcor]: https://journals.aps.org/prxquantum/abstract/10.1103/PRXQuantum.5.030356
[poz]: https://arxiv.org/pdf/2005.06242v1
[fish]: https://arxiv.org/pdf/2411.08030v4
[oai]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md
[oaif]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml
[model]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/MathematicalPhysics/Heisenberg/Model.lean
[thermo]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/MathematicalPhysics/Heisenberg/ThermodynamicDynamics.lean
[ant]: https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md
[gdm]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md
[bethe]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Algebra/QuantumGroup/XXXBetheAnsatz.lean#L892-L902
[gdlr]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/SpinChain/LiebRobinson.lean
[kpz]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Probability/SpinGlassConformalKPZ/KPZSpaces.lean
[wu]: https://hexagonmath.org/2611.01358v1
[qssep]: https://hexagonmath.org/2611.00983v1
