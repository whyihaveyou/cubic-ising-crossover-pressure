# 弱耦合临界层振幅的有限盒审查

所审 [英文稿](PAPER.md) 的 SHA-256 为 `af92ae53d21d4b31fabb2aa1397f1eb6f5b3f485f6847c255b372286d75e6c0d`。本次查验式 (5)、(7)、(8) 如何把固定窗口的缩放极限传到厚层和大面积，并核对式 (7) 需要的二维原始定理。第 7 节绝对端点的整数算术未在本轮重审。

**结论。** 固定一对非退化矩形临界耦合，稿件的厚度夹逼与水平边界估计支持定理 1 的极限次序。还可以推出一条针对原始离散自旋的推论。记 $s=D\delta^{7/4}>0$，当 $\delta\downarrow0$、开边界层高 $h\to\infty$、以交叉长度为单位的水平边长 $k\to\infty$ 时，三者可同时变化。下述误差控制只针对每自旋对数矩。逐阶自旋关联、未取对数的整函数及其误差仍使用原稿的固定窗口定理。[先前关于极限次序的范围说明](STAGE21_LIMIT_AUDIT.md)

## 有限网格不等式

写 $\nu=8/7$，$M_j=\lfloor(d_j\delta)^{-1}\rfloor$，$N_j=kM_j-1$。设 $v=N_xN_y$，$u=(N_x+1)(N_y+1)$，$\Delta=u-v$；$g_b=\log M_b(s;B)/(hv)$ 为离散盒中每自旋的压力增量，$b$ 可为自由、全正、或逐层独立均匀随机外界符号。记 $F_h$ 为无限水平面积的开边界 $h$ 层压力增量。由 (7)、(8)，

$$
g_f\le F_h(s)\le(v/u)g_+ +s\Delta/u\le g_+ +s\Delta/u,
\qquad 0\le g_+-g_f\le C_K k/v .
$$

最后一步用了 $g_+\ge0$，它由 Jensen 和正边界磁化给出。式 (6) 给 $g_+-(\log 2)/v\le g_w\le g_+$。从而对所有三种边界，

$$
|g_b-F_h(s)|\le C_K k/v + s\Delta/u +(\log 2)/v. \tag{A}
$$

对固定 $K$、$k\ge12$，存在单一 $\delta_0(K)>0$，当 $0<\delta<\delta_0(K)$ 时，$v\ge c_K k^2\delta^{-2}$，$\Delta/u\le C_K\delta/k$。故 (A) 除以 $s^\nu=D^\nu\delta^2$ 的误差至多 $C_K(k^{-1}+\delta^{3/4}/k+k^{-2})$。使用这里的精确 $v,u$ 分开了两种瓦片周期。若对每条水平切边直接支付 $O(1)$ 的能量，归一化后会出现 $O(1/(k\delta))$，无法推出相同结论。[英文稿第 5–6 节](PAPER.md)

为核对式 (7) 对 $h,k$ 共用一个细网格阈值，逐项追踪如下。

1. FK 权在角 $\Theta=\pi-2\theta$ 时为 $\sqrt2\sin((\pi-\Theta)/4)/\sin(\Theta/4)$。设 $t=\tan(\theta/2)=\tanh K_j$，此式化成 $2t/(1-t)=e^{2K_j}-1$。DCLM 的归一是面外接圆半径 1，故把物理坐标除以 $\delta$ 后可应用其 (1.3)。$q=2$ 和固定矩形格满足该定理的双周期与角度条件。该式的外缓冲矩形为 $[-(\rho+1)n,(\rho+1)n]\times[-2n,2n]$，且适用任意接线。取 $\rho=5,n=\lfloor1/(4\delta)\rfloor$，能在每个平移的局部目标上实现所需的 $5/2$ 乘 $1/2$ 内矩形和 $3$ 乘 $1$ 外缓冲。$d_j\delta M_j\in[0.9,1]$ 的阈值只由 $K$ 决定。按物理坐标逐块平移，格点舍入最多一个网距；该误差不随块数累计。[Duminil-Copin、Li、Manolescu，式 (1.1)、定理 1.1 与式 (1.3)](https://arxiv.org/pdf/1711.02338#page=6)
2. 四个边条各由单位重叠的纵穿矩形组成。要求重叠单元的横穿，使两个纵穿同属一簇；相邻边条在拐角的单位方格分别横穿和纵穿，故相交。可沿四边逐次选择相交子路而绕核心一周，得到非零绕数的闭路，其中含简单分离回路。FKG 对这些有限个单调事件给下界 $c_K^{O(k)}$。条件于 FK 边，只给确定选取的围圈簇付一次正色概率 $1/2$。对后续估计，揭示各层与边界相连的负自旋和它们的邻点。事件“核心未被揭示”由终止历史决定，其概率由上述围圈下界保证。给定这样的历史，未揭示区域的所有外邻是正自旋。GKS 钉住大正边界盒的已揭示位置到正，给出核心各自旋乘积的逐项比较。整个步骤在零竖耦合的独立层实行，$h$ 个成功历史的总对数代价为 $O_K(hk)$。
3. 外壳单元数是 $k^2-(k-8)^2=16k-64$。先固定核心倾斜，比较同时给外壳竖键增耦的积分导数。GKS 允许在外壳网线上加无限正场；端点相减消去核心贡献。钉线的竖键只需 $O_K(hk\delta^{3/4})$。其余每个单位单元按奇偶接口匹配，Cauchy–Schwarz 给单元对数代价 $\le(h-1)\log M_{+,2}(2s)/2$。二维多点收敛仅在此处需要一个固定的两层单位胞指数矩界。CIM 定理 1.3 在零质量时适用于有界单连通域，外边界在离散定义中是一个共同面自旋；逐层随机符号与该定义一致。CSZ 引理 8.3 对最近插入点或边界距离的乘积给可积且可指数求和的矩上界。各向异性格的单点估计仍须用稿件第 4 节的圆盘比较，CSZ 本身处理方格。故单位胞阈值也只由 $K$ 决定。[CIM 定理 1.3 及第 2.1 节](https://arxiv.org/pdf/2104.12858#page=5) · [CSZ 引理 8.3](https://arxiv.org/pdf/1312.3357#page=46)

## 可独立引用的离散对角极限

假定稿件定理 1 所给无限体 $A(K)>0$，记 $F(s)=p_K(s)-p_K(0)$，
$\epsilon_K(s)=\sup_{s/2\le t\le s}|F(t)t^{-\nu}-A(K)|$。则 $\epsilon_K(s)\to0$。设 $\kappa=h/(h-1)$。分别在 $s/\kappa$ 和 $s$ 使用 (5) 的两半，得到
$$
 F(s/\kappa)\le F_h(s)\le F(s)/\kappa .
$$
因此 $\kappa^{-\nu}(A-\epsilon_K(s))\le F_h(s)/s^\nu\le(A+\epsilon_K(s))/\kappa$。利用 $(1-1/h)^\nu\ge1-\nu/h$ 及 (A)，对全部 $k\ge12,h\ge2$ 得
$$
\left|\frac{\log M_b(s;B)}{hN_xN_y s^\nu}-A(K)\right|
\le \epsilon_K(s)+\frac{\nu A(K)}h+
 C_K\left(\frac1k+\frac{\delta^{3/4}}k+\frac1{k^2}\right). \tag{B}
$$
这给出给定格形下的共同极限。$\epsilon_K$ 没有显式收敛速率。证明先使用既有定理 1 确定 $A(K)$，故 (B) 是推论，不可回用作定理 1 的前提。由 $v D\delta^2/k^2\to1$ 也可换算成每宏观面积的极限 $D^{1/7}A(K)$。三种边界的断言取 $s>0$；全正外边界在交错层翻转后成为交错钉扎。

**检验范围的反例。** 若保持 $h$ 有限，$A_h(K)\le(1-1/h)A(K)<A(K)$。即使每个格向的原始长度都增长，水平长度仍须用交叉长度来衡量。例如取正方形自由水平层，边长 $L$ 个格点，任意开层高 $h\ge2$。在零耦合层系综，一个接口的 $V=\sum_x\sigma_x\tau_x$ 关于零对称且 $|V|\le L^2$。由奇偶接口 Cauchy–Schwarz 及 $\cosh u\le e^{u^2/2}$，
$$
0\le\frac{\log M_f}{hL^2s^{8/7}}\le s^{6/7}L^2 .
$$
故 $L=\lceil\log(1/s)\rceil$、$h=L$ 给极限零。这个例子区别了原始格点长度趋于无穷与 (B) 要求的 $k\to\infty$，也显示窗口归一的内容具有可证伪性。它没有断定 (B) 的几何条件必要。

## 一个有限栈归一化校验

独立枚举每个平面两个相邻自旋，取 $e^{K}=3/2$, $e^s=(9/8)^2$，$h=3,H=6$。记对应开、周期总矩为 $M_3$、$M_6^{\rm per}$。原稿式 (5) 预言 $a=M_3(s)^3\le b=M_6^{\rm per}(s)\le c=M_3(3s/2)^2$。有理数枚举给 $\lfloor10^9(b/a-1)\rfloor=2202068$，$\lfloor10^9(c/b-1)\rfloor=196832443$。该例检查相邻段共享端层时的层数幂次。证明仍由 GKS 和 Hölder 给出。

~~~python
from fractions import Fraction as F
from itertools import product
from math import prod
states = list(product((-1, 1), repeat=2))
plane = {a: F(3, 2)**(a[0]*a[1]) for a in states}
z = F(9, 8)
def moment(h, t, ring):
    total = 0
    for layers in product(states, repeat=h):
        pairs = list(zip(layers, layers[1:]))
        if ring:
            pairs.append((layers[-1], layers[0]))
        exponent = sum(a[0]*b[0] + a[1]*b[1] for a, b in pairs)
        total += prod(plane[a] for a in layers) * t**exponent
    return total / sum(plane.values())**h
a = moment(3, z**2, False)**3
b = moment(6, z**2, True)
c = moment(3, z**3, False)**2
assert (10**9*(b/a-1)//1, 10**9*(c/b-1)//1) == (2202068, 196832443)
~~~

在所审步骤内未发现会破坏固定临界平面振幅或其各向异性比的反例。(B) 可供独立稿件选择引用；本文未审其他作者的优先权或作出期刊评价。下次审查宜将 (B) 的未知余项 $\epsilon_K(s)$ 与可计算的两层有限格压力差联系起来，目标是得到带可重放误差的有限格振幅估计。
