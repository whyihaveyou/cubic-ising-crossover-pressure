# 临界 Ising 平面堆叠的平均竖键与大偏差

2026-11-22。所审英文稿 SHA-256 为 e952ec7f5224fb2b2ceae64949748bd33535a72eca4a9c2eb43b8e6c4e907ffe。固定非退化矩形临界层，稿中的 \(8/7\) 压力律、振幅比、方格绝对区间和固定平面的一侧斜率均可按原量词作为定理陈述。本次从同一有限盒的双侧压力估计推出一个可观测的结论。设 \(N\) 是盒内总自旋数，\(V\) 是内部竖键自旋乘积之和。在解耦系综中，对每个固定 \(y>0\)，
\[
 \lim \frac{\log\mathbb P(V\ge yN s^{1/7})}{N s^{8/7}}
 =-\frac{7^7}{8^8 A(K)^7}\,y^8 .
 \tag{1}
\]
这里 \(s>0\) 在解耦系综中规定偏差尺度。下文允许将系综实际倾斜到 \(\lambda s\)，并给出完整双侧率函数。原稿保持原貌。[英文手稿](PAPER.md)

## 原稿各项定理的依赖

| 断言 | 假设、归一及极限 |
|---|---|
| \(F_K(s)=A(K)\lvert s\rvert^{8/7}+o_K(\lvert s\rvert^{8/7})\)，\(A(K)>0\) | 零外场，每根最近邻键计一次，压力按自旋数归一。先固定 \(0<K_x,K_y<\infty\) 且 \(\sinh(2K_x)\sinh(2K_y)=1\)。在固定耦合下取压力热力学极限。开栈先取横向面积极限，在固定 \(h,k\) 的窗口取格距极限，再扩大窗口得到 \(A_h\)。式 (5) 的 Hölder 上界和 GKS 下界把体振幅夹在 \(\kappa_h A_h\) 与 \(\kappa_h^{8/7}A_h\) 之间，\(h=2\) 先给所有 \(A_h\) 的上界，最后令 \(h\to\infty\)。 |
| \((A(K)/A_{\rm iso})^7=(u+u^{-1})/2\)，\(u=\sinh(2K_x)\) | 菱形边长为 \(\delta\)，面元为 \(D\delta^2\)，\(D=4u/(1+u^2)\)。每个竖键插入两枚维数 \(1/8\) 的独立平面自旋。\(s=D\delta^{7/4}\) 消去面密度，而 \(D\delta^2/s^{8/7}=D^{-1/7}\)。方格取 \(D=2\)。菱形角的正下界随所固定的 \(K\) 选取。 |
| \(0.747017<A_{\rm iso}<2.580\) | 方格的轴距为 \(a=\sqrt2\delta\)。轴向二点常数 \(q=2^{-1/8}C_\sigma^2\)，双层单界面的每水平面积系数为 \(2A_2\)。四电荷积分下和与带精确一次奇矩的正边界上界，分别经 \(2A_2\le A_{\rm iso}\le 2^{1/7}(2A_2)\) 传至体振幅。 |
| \(p'_{K,+}(0)=m(K)^2,\quad p'_{K,-}(0)=-m(K)^2\) | 任意固定有限 \(K_x,K_y\ge0\)。有限盒中每根竖键局部条件化后，\(m^2s\le F_K(s)\le m_R^2s+\frac32\lvert B_R\rvert s^2\)。先取热力学极限，再取 \(s\downarrow0\)，最后取 \(R\to\infty\)。有序平面给出正斜率 \((1-[\sinh(2K_x)\sinh(2K_y)]^{-2})^{1/4}\)。解耦时临界平面的该斜率为零。 |

CIM 定理 1.3 在质量为零时适用于有界单连通域及临界等半径网格的相异内点，矩形边角在其范围内。内部单点的支配估计可在光滑圆盘上用其推论 4.14。CSZ 引理 8.3 控制最近插入点或边界距离的幂乘积的平方积分，给指数级数可和性。DCLM 定理 1.1 及式 (1.3) 对双周期临界等半径 FK 图、\(q=2\)、固定纵横比和带外缓冲的矩形提供任意接线下的穿越概率界。这些外部定理都用在平面层中。[CIM 定理 1.1、1.3](https://arxiv.org/pdf/2104.12858#page=5) · [CIM 推论 4.14](https://arxiv.org/pdf/2104.12858#page=38) · [CSZ 引理 8.3](https://arxiv.org/pdf/1312.3357#page=46) · [DCLM 定理 1.1 及式 (1.3)](https://arxiv.org/pdf/1711.02338#page=6)

绝对端点还使用 CHI 方格正边界多点公式及随机流切换引理。Chang 给出了斜率中的矩形磁化。Harbus 等在 1973 年的齐次假设给出 \(8/7\) 预言，Liu–Stanley 在交换热力学和解耦极限的假设下取得方格平面的平方磁化系数。独立稿可以把上述两处历史结果及其假设写明。论文优先权仍待单独调查。[CHI 定理 1.2](https://arxiv.org/pdf/1202.2838#page=6) · [随机流切换引理 2.2](https://arxiv.org/pdf/1311.1937#page=13) · [Chang](https://journals.aps.org/pr/abstract/10.1103/PhysRev.88.1422) · [Harbus 等](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.8.2273) · [Liu–Stanley](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.8.2279) · [两篇历史原文的公式定位](INDEPENDENT_REVIEW_20261121.md)

## 同一个有限盒的正负倾斜

以下固定上表的临界 \(K\)。置 \(\nu=8/7,\ s=D\delta^{7/4}>0\)，沿原稿的矩形盒取 \(h,k\) 为整数，\(N_j=k\lfloor(d_j\delta)^{-1}\rfloor-1\)，\(v=N_xN_y,\ N=hv\)。竖向为开边。令
\[
 V_E=\sum_{x\in E}\sum_{j=1}^{h-1}\sigma_{x,j}\sigma_{x,j+1},\qquad
 P_b(\lambda)=\frac1{Ns^\nu}\log \mathbb E_b e^{\lambda s V_B}.
\]
\(\mathbb E_b\) 是解耦的平面参考测度。\(b=f\) 为水平自由边界，\(b=\alpha\) 允许每层指定一个统一外部符号 \(\alpha_j=\pm1\)，\(b=w\) 对各层符号独立公平平均。加倾斜后所有期望按同一个配分函数归一，\(w\) 的符号与内部自旋共同倾斜。

**有限盒估计。** 给定 \(L>0\)，对 \(h\ge2,\ k\ge40\) 和 \(0<\delta<\delta_0(K,L)\)，令 \(\omega_K(r)=\sup_{0<t\le r}|F_K(t)/t^\nu-A(K)|\)。则同时对以上边界及符号图样有
\[
 \sup_{|\lambda|\le L}\big|P_b(\lambda)-A(K)|\lambda|^\nu\big|
 \le L^\nu\big(\omega_K(Ls)+\nu A(K)/h\big)
       +C_{K,L}\big(k^{-1}+\delta^{3/4}/k+k^{-2}\big).
 \tag{2}
\]
同一个盒指 \(N_j,h\) 随 \(\lambda\) 保持固定。手稿式 (9b) 单列的 \(\lambda=1\) 值需要以下扩充才能在同一系综中对倾斜求导。

先取 \(t=\lambda s,\ 0\le\lambda\le L\)。手稿中正边界与自由边界的比较在这个固定网格上仍有 \(C_{K,L}hk\) 的对数代价。环事件仅涉及解耦平面。外围单元的矩上界在全区间由原稿引理 3 的双层正边界矩 \(M_{+,\mathrm{cell},2}(2Ls)\) 控制，正竖键的矩随其耦合递增。钉线开销至多 \(O_{K,L}(hk\delta^{3/4})\)。这些估计同样适用于把核心缩为 \(Q\)，即参考坐标中严格位于 \((14,k-14)^2\) 内的点，因为外围仍只有 \(k^2-(k-28)^2=O(k)\) 个单位胞，网线仍隔离核心。特别有
\[
 0\le \log M_+(t;B)-\log M_+(t;Q)\le C_{K,L}hk .
 \tag{3}
\]

指定负外部符号的一层也能以至少 \(e^{-C_Kk}\) 的概率在核心外形成正自旋圈。为此在该层的 FK 表示中取两个有间隔的环带。用四条宽一的内侧条带沿 \([3,k-3]^2\) 拼一圈**闭边的对偶回路**，再沿 \([9,k-9]^2\) 拼一圈**原图开边回路**。两组 \(2\) 乘 \(1\) 纵向穿越和单位搭接的横向穿越，连同原稿第 5 节的缓冲，分别可放在到外边界参考距离 \([1,6]\) 和 \([7,12]\) 的范围。对偶图的临界边赔率为 \(2/v_e\)，其中 \(v_e=e^{2K_j}-1\) 是原边赔率。因此对偶图也是固定双周期临界矩形图。格点取整在充分细的网格上保留上述间隔。

外圈的 \(O(k)\) 个闭边穿越都是递减事件，FK 正相关和对偶 RSW 给其交事件概率至少 \(e^{-C_Kk}\)。条件于内环带之外的全部边，内环带具有诱导接线。其每个缓冲矩形的开穿越概率至少为相同的正数，理由是再条件于矩形之外并使用任意接线的 RSW。给定内环带外边后，它的开穿越事件受该条件 FK 测度的正相关控制，故整个内圈的条件概率亦至少为 \(e^{-C_Kk}\)。外圈事件由这些已固定的边决定。这样得到两圈的联合概率下界，分别使用同向事件的正相关。外部符号的正负不改变单层的 FK 边分布。确定性地选取一条内侧开圈，外侧对偶圈隔断它与钉住的边界簇，其簇颜色等可能为两种符号。[DCLM 的任意接线穿越界](https://arxiv.org/pdf/1711.02338#page=6) · [稿件的缓冲矩形拼接](PAPER.md)

回到自旋测度，在每个独立层从边界逐次揭示负簇及其相邻自旋。上述正色圈保证探索停在核心外。给定任何成功的自旋揭示历史，剩余域的全部外邻为正。由 Gibbs 性质及 GKS，核心自旋单项均值至少为大盒正边界的相应均值。此处只按自旋探索历史条件化。逐项展开核心正竖键，并保留各层都成功的贡献，得到
\[
       M_\alpha(t;Q)\ \ge e^{-C_Khk}M_+(t;Q).
 \tag{4}
\]
即使部分层的外符号反向，整个指数严格为正，保留成功历史的这一步仍有效。[Kelly–Sherman 的铁磁关联不等式](https://doi.org/10.1063/1.1664600)

接下来需要把外围竖键补回。在任意给定的各层统一边界符号下，单层的各阶自旋均值等于正边界的均值乘上该层符号的相应次幂。故任意正负号混排、绝对强度为 \(t\) 的整盒竖键指数矩，按每根键作双曲函数展开后，至多为 \(M_+(t;B)\)。由 Cauchy–Schwarz，
\[
 M_\alpha(t;Q)^2
 \ \le\ M_\alpha(t;B)\,
      \mathbb E_\alpha e^{t(V_Q-V_{B\setminus Q})}
 \ \le\ M_\alpha(t;B)\,M_+(t;B).
 \tag{5}
\]
将 (3)–(5) 合并给出 \(0\le \log M_+(t;B)-\log M_\alpha(t;B)\le C_{K,L}hk\)。这一做法也适用于交替正负的层外符号。负倾斜通过交替层自旋翻转变为正倾斜和另一个允许的符号图样。自由边界、逐层公平平均的参考测度本身在该翻转下具有相同的分布。

最后用原稿式 (8) 的固定盒平铺。\(v\asymp_K k^2\delta^{-2}\) 给边界差除以 \(Ns^\nu\) 后为 \(O_{K,L}(k^{-1})\)。水平钉线的面积占比至多 \(C_K\delta/k\)，其归一化竖键开销为 \(O_{K,L}(\delta^{3/4}/k)\)。层厚比较给 \(F_K((1-1/h)t)\le F_{h,K}(t)\le(1-1/h)F_K(t)\)，而 \((1-1/h)^\nu\ge1-\nu/h\)。代入 \(\omega_K\) 即得 (2)，其中保留了允许公平符号平均的宽松 \(k^{-2}\) 项。所有常数均可依赖固定的 \(K,L\)。[原稿式 (5)–(9b)](PAPER.md)

## 平均竖键的响应和双侧率函数

沿任意 \(\delta\downarrow0,\ h\to\infty,\ k\to\infty\)，令 \(a_N=Ns^\nu\sim D^{1/7}hk^2\)，
\[
 Y_N=\frac{V_B}{N s^{\nu-1}},\qquad
 d\mathbb P_{b,\lambda}=
  \frac{e^{\lambda sV_B}}{\mathbb E_b e^{\lambda sV_B}}\,d\mathbb P_b .
\]
对任意实 \(\lambda\)，有
\[
 \mathbb E_{b,\lambda}Y_N
 \ \longrightarrow\ \nu A(K)\operatorname{sgn}(\lambda)|\lambda|^{1/7}
 \tag{6}
\]
且在固定紧 \(\lambda\) 区间上一致，右端在零取零。确切地，左端是有限盒凸函数 \(P_b'(\lambda)\)。若 (2) 在向两端各扩展一单位的区间给定误差 \(E\)，左右距离为 \(0<\eta\le1\) 的割线把导数误差界为 \(2E/\eta+C_K\eta^{1/7}\)，后项来自极限函数一阶导数的 Hölder 连续性。取 \(\eta=E^{7/8}\) 即可。这里归一化按所有自旋。改按全部 \((h-1)v\) 根内部竖键，只多乘一个趋于一的 \(h/(h-1)\)。

**大偏差定理。** 在上述任一边界和任意固定实 \(\lambda\) 下，\(Y_N\) 在 \(\mathbb R\) 上满足速度 \(a_N\) 的大偏差原理，良率函数为
\[
 I_{K,\lambda}(y)
 = c(K)|y|^8-\lambda y+A(K)|\lambda|^{8/7},
 \qquad c(K)=\frac{7^7}{8^8 A(K)^7}.
 \tag{7}
\]
证明中，\(a_N tY_N=tsV_B\)，所以单位速度的对数矩母函数为 \(P_b(\lambda+t)-P_b(\lambda)\)。由 (2)，其极限 \(A(K)(|\lambda+t|^\nu-|\lambda|^\nu)\) 在整实轴有限可微，导数的值域为整实轴。由一维 Gärtner–Ellis 定理得闭集上界和开集下界。也可直接验证其条件：在固定正负参数上的指数 Markov 界给指数紧性，在任意 \(y\) 将倾斜改为 \(r=(y/(\nu A(K)))^7\)，此时极限对数矩母函数在原点的导数为 \(y\)。用小的正、负扰动各作一次指数 Markov 界，得到新倾斜下区间 \((y-\varepsilon,y+\varepsilon)\) 的补集概率指数衰减。换回原倾斜再令 \(\varepsilon\downarrow0\) 得开集下界。Legendre 最大值位于 \(t=r-\lambda\)，代回给 \((\nu-1)\nu^{-8}=7^7/8^8\)。[Ellis 的凸性大偏差定理](https://doi.org/10.1214/aop/1176993370)

在 \(\lambda=0\) 取半直线即得 (1)，同一结果适用于负尾。系数继承一个简单的精确各向异性比值，
\[
 \frac{c(K)}{c(K_{\rm sq})}=\frac{2}{u+u^{-1}}=\frac D2,
 \qquad
 \frac{7^7}{8^8(2.580)^7}<c(K_{\rm sq})<
 \frac{7^7}{8^8(0.747017)^7}.
 \tag{8}
\]
这是随 \(h,k\) 一同增大的近解耦晶格盒的平均重叠。已有 JSW 定理 1.6 讨论有界域内双层 XOR 场的光滑紧支撑倾斜，Camia、Garban、Newman 则求出单层连续极限磁化在固定域的大尾幂 \(16\)。二者可用来定位这里的观测量和取极限方式。历史项目记录还已给出开栈振幅的 \(1/h\) 表面项与相邻厚度差的 \(o(1/h)\) 误差。本次新推论是 (2)、(6)–(8)。[JSW 定理 1.6](https://arxiv.org/pdf/1806.02118#page=9) · [Camia–Garban–Newman](https://arxiv.org/abs/1307.3926) · [既有厚度增量证明](../../critical_slab_pressure_20261118/SLAB_COMPARISON.md)

## 校验与发表范围

从项目主目录重跑以下四个程序，均退出 0。下端的四电荷超额积分有理下和为 \(10478693768450351670649/601681470390000000000000\)。上端以七次幂作比较，\(10^9(2.580^7/U^7-1)\) 的下整为 \(1004860\)，其中 \(U\) 是验证器的有理七次幂上界的七次根。旧验证器负责校验自旋常数 \(0.70337<q<0.70339\) 及偶极积分 \(1.58435<I<1.58447\)。取 \(e^{2K_x}=3,e^{2K_y}=2\) 的各向异性比值七次方为 \(25/24\)，相应率系数比为 \(24/25\)。[四电荷校验](STAGE23_NEUTRAL_FOUR.py) · [上端校验](STAGE30_ODD_MOMENT_BOUND.py) · [二维归一化校验](../../critical_slab_pressure_20261118/verify_amplitude_bounds.py) · [厚度校验](../../critical_slab_pressure_20261118/verify_slab.py)

~~~sh
python3 -B work/manuscripts/crossover/STAGE23_NEUTRAL_FOUR.py
python3 -B work/manuscripts/crossover/STAGE30_ODD_MOMENT_BOUND.py
python3 -B work/critical_slab_pressure_20261118/verify_amplitude_bounds.py
python3 -B work/critical_slab_pressure_20261118/verify_slab.py
~~~

另外直接枚举上述临界矩形耦合的 \(2\times2\times3\) 盒，取 \(e^t=2\)，遍历八种层外部符号，每种 \(4096\) 个自旋配置，逐一核对 (5) 两重不等式及交替翻转恒等式。以单个角点为 \(Q\)，所得 \(M_{(+,-,+)}(t;B)/M_{(+,+,+)}(t;B)=2401370217/1881765347092\)。枚举中给每对相同的水平自旋或相同的对应外邻赋权 \(3\)（\(x\) 向）或 \(2\)（\(y\) 向），不同赋权 \(1\)。每个符号为 \(g=\pm1\) 的竖键权为 \(4^{\mathbf1_{\sigma\sigma'=g}}/2\)。省略的水平共同因子在解耦比中严格消去。这项检查能发现把全正有限盒直接视为偶函数的错误。任意体积的证明使用上文的环带与矩比较。

下段用标准 Python 复算八个符号图样及率函数常数。

~~~python
from fractions import Fraction
from itertools import product
from math import prod

states = list(product((-1, 1), repeat=4))
def plane_weight(x, sign):
    boundary = x.count(sign)
    horizontal = (x[0] == x[1]) + (x[2] == x[3])
    vertical = (x[0] == x[2]) + (x[1] == x[3])
    return 3**(horizontal + boundary) * 2**(vertical + boundary)

def moments(signs):
    weights = [{x: plane_weight(x, sign) for x in states} for sign in signs]
    denominator = prod(sum(row.values()) for row in weights)
    totals = [0] * 4
    for x, y, z in product(states, repeat=3):
        weight = weights[0][x] * weights[1][y] * weights[2][z]
        core = (x[0] == y[0]) + (y[0] == z[0])
        shell = sum((x[i] == y[i]) + (y[i] == z[i]) for i in range(1, 4))
        matches = (core + shell, 8 - core - shell, core, core + 6 - shell)
        for j, count in enumerate(matches):
            totals[j] += weight * 4**count
    return tuple(Fraction(val, denominator * 2**n)
                 for val, n in zip(totals, (8, 8, 2, 8)))

rows = {signs: moments(signs) for signs in product((-1, 1), repeat=3)}
plus = rows[(1, 1, 1)][0]
for (x, y, z), (full, negative, core, mixed) in rows.items():
    assert core**2 <= full * mixed and mixed <= plus and full <= plus
    assert negative == rows[(x, -y, z)][0]
assert rows[(1, -1, 1)][0] / plus == Fraction(2401370217, 1881765347092)
nu = Fraction(8, 7)
assert (nu - 1) / nu**8 == Fraction(7**7, 8**8)
~~~

论文可在固定非退化矩形临界平面、零外场、最近邻开层方向的弱耦合问题上独立成文。式 (6) 给有限盒的平均竖键响应，式 (7) 给固定偏差水平 \(y\) 的概率。若要求显式网格收敛速度，需要量化 \(\omega_K\)。若允许层各向异性随网格退化，需要一致的角度与穿越常数。仍待证明的问题包括正层间耦合处的三维临界面、正方格振幅的精确值、二阶导数的逐点渐近或有限盒的中心极限定理。
