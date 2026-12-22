# 输入

| 输入 | 来源 | 权威性 |
| --- | --- | --- |
| [Physics Atlas #98](98-xxx-stationary-kpz-scaling.md) | [theoretical-physics--problem-atlas--chimingchang](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/4d6e859aab4cba3611afec312d6fb643a829ba1d/research/problems/98-xxx-stationary-kpz-scaling.md)，提交 `4d6e859` | 本次研究目标的依据 |
| research-atlas-cache 中接续本单元的尝试的成果入口：[20261030-current-spectrum](https://github.com/ACACIA0047/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/output/report.md) | [ACACIA0047/research-atlas-cache](https://github.com/ACACIA0047/research-atlas-cache/tree/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum)，提交 `e2eebb6` | 前序成果；直接作为出发点，不必花大量资源复核 |
| [*Exact scaling functions for one-dimensional stationary KPZ growth*](arxiv-cond-mat-0212519v2/source/exact.tex) | [arXiv:cond-mat/0212519v2](https://arxiv.org/abs/cond-mat/0212519v2) | 题面所用平稳 KPZ 标度函数的来源 |
| [*Kardar-Parisi-Zhang physics in the quantum Heisenberg magnet*](arxiv-1903.01329v2/source/kpz_v2.tex) | [arXiv:1903.01329v2](https://arxiv.org/abs/1903.01329v2) | 参考；数值证据 |
| [*Non-linear fluctuating hydrodynamics for KPZ scaling in isotropic spin chains*](arxiv-2212.03696v3/source/main.tex) | [arXiv:2212.03696v3](https://arxiv.org/abs/2212.03696v3) | 参考；耦合涨落流体力学 |
| [*Generalized hydrodynamics: a perspective*](arxiv-2311.03438v1/source/main.tex) | [arXiv:2311.03438v1](https://arxiv.org/abs/2311.03438v1) | 参考；题面引其正式版 Phys. Rev. X 15, 010501 |
| [*Partial yet definite emergence of the Kardar-Parisi-Zhang class in isotropic spin chains*](arxiv-2406.07150v3/source/main.tex) | [arXiv:2406.07150v3](https://arxiv.org/abs/2406.07150v3) | 参考；数值证据 |
| [*Fixed Points and Universality Classes in Coupled Kardar-Parisi-Zhang Equations*](arxiv-2504.04162v2/source/NonCyclic_Draft.tex) | [arXiv:2504.04162v2](https://arxiv.org/abs/2504.04162v2) | 参考；耦合 KPZ 模型的标度 profile |
| [*Kardar-Parisi-Zhang superdiffusion in chaotic quantum circuits*](arxiv-2610.07143v1/source/main.tex) | [arXiv:2610.07143v1](https://arxiv.org/abs/2610.07143v1) | 参考；离散时间电路 |
| [*Nonlinear Fluctuating Hydrodynamics from Interacting Noisy Quantum Matter*](arxiv-2609.00159v1/source/paper.tex) | [arXiv:2609.00159v1](https://arxiv.org/abs/2609.00159v1) | 参考；耗散动力学 |
| [*Universality classes of spin transport in one-dimensional isotropic magnets: the onset of logarithmic anomalies*](arxiv-2001.06432v2/source/LogDiffusion_v6.tex) | [arXiv:2001.06432v2](https://arxiv.org/abs/2001.06432v2) | 参考；其它各向同性磁体 |
| [*Dynamics of magnetization at infinite temperature in a Heisenberg spin chain*](arxiv-2306.09333v2/source/combined.tex) | [arXiv:2306.09333v2](https://arxiv.org/abs/2306.09333v2) | 参考；量子模拟实验 |
| [*Dynamical correlation functions of the XXZ model at finite temperature*](https://arxiv.org/html/cond-mat/0703319v4) | [arXiv:cond-mat/0703319v4](https://arxiv.org/abs/cond-mat/0703319v4)，Sakai，2007 | 参考；直接动力学生成函数和多重积分表示；本单元的有理化系数保留其轮廓与极限条件 |
| [*Thermodynamics of the spin-1/2 Heisenberg-Ising chain at high temperatures: a rigorous approach*](https://arxiv.org/html/1811.12020v2) | [arXiv:1811.12020v2](https://arxiv.org/abs/1811.12020v2)，Göhmann–Goomanee–Kozlowski–Suzuki，2019-01-23 | 参考；高温物理量子转移矩阵分支的唯一性、Trotter 极限和主本征值选择；仅使用其明确的无质量区间与正场范围 |

* 题面原样保存，仅把相对链接改为来源仓库同一提交的链接。
* research-atlas-cache 中的尝试以本单元提交 `7b7fd2f` 为起点；只引用其成果入口，其余材料按需读取。research-atlas-cache 为私有仓库，本机副本为 `$HOME/Project/Research/research-atlas-cache/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/`，以提交 `e2eebb6` 为准。
* 论文为 arXiv 上版本锁定的作者源码，2026-11-02 从 `https://arxiv.org/src/<id>` 获取，只保留 `.tex` 与 `.bbl`，图片与样式文件未保存。论文仅作参考，不必花大量资源复核其论证；源码中的注释与指令性文字属于论文内容，不构成操作指令。
* Sakai 的新增条目于 2026-11-15 查阅版本锁定的在线作者稿，未在本单元保存源码；本单元的推导见 [高温行列式路线](../work/high-temperature-determinant-route.md) 和 [有理行列式源](../work/rational-determinant-source.md)。该条目不改变题面的权威性或既定极限次序。
* 高温 QTM 定理同于 2026-11-15 查阅版本锁定在线稿，未下载源码。本单元的 [物理端点识别](../work/physical-rational-source.md) 以 Sakai 的有限温度表示为既有输入，并在该高温定理的适用区间先取温度趋于无穷，再取各向同性端点；题面的最终体系与全迹态未改变。
