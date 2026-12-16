# The pressure of weakly coupled critical Ising planes

*Research manuscript · 22 November 2026*

## Abstract

Consider the dimensionless thermodynamic pressure per spin of the zero-field nearest-neighbour Ising ferromagnet on the simple cubic lattice. Fix the planar couplings \(K_x,K_y\) on the rectangular Ising critical curve and send the interplane coupling \(s\) to zero. The \(8/7\) power predicted by Harbus, Hankey, Stanley and Chang has a finite, strictly positive lattice amplitude \(A(K_x,K_y)\). Its seventh power, relative to the square-plane value, is \((\sinh 2K_x+\sinh 2K_y)/2\). For square critical planes \(0.747017<A_{\rm iso}<2.580\). The proof compares finite stacks with the bulk and controls the change of horizontal boundary condition on the scale \(|s|^{-4/7}\). At every fixed finite pair of ferromagnetic planar couplings, a local bond estimate gives the two one-sided pressure derivatives at \(s=0\). They equal the signed square of the planar spontaneous magnetization. The same squared coefficient appears in Liu and Stanley’s calculation for square planes under an interchange of limits.

## Note on independent work (added 16 December 2026)

While this manuscript was being prepared for public archiving, Y. Shmalo independently proved the 8/7 excess-pressure law for **square** critical planes joined by a weak vertical coupling, with the amplitude represented through planar spin correlations: *The cubic Ising pressure: determinants, weakly coupled planes and a certified expansion*, Zenodo, DOI 10.5281/zenodo.25201154, deposited 14 December 2026. The present manuscript was completed on **22 November 2026** (the stage audits archived in `reviews/` are dated 21–22 November 2026). Beyond the common exponent, the present paper treats anisotropic rectangular critical planes, establishes the seventh-power anisotropy relation for the lattice amplitude with the finite enclosure `0.747017 < A_iso < 2.580`, covers every finite open-stack height, and proves the one-sided decoupling derivatives `p'_{K,±}(0) = ±m(K)²`.

## 1. The pressure and the direction of approach

For spins \(\sigma_v\in\{-1,1\}\), let
\[
 Z_\Lambda(K_x,K_y,s)=\sum_\sigma
 \exp\!\left(\sum_{j=1}^3 K_j\sum_{v:\,(v,v+e_j)\in E_\Lambda}
               \sigma_v\sigma_{v+e_j}\right),\qquad(K_1,K_2,K_3)=(K_x,K_y,s).
\]
Each undirected bond occurs once. Write \(K=(K_x,K_y)\), let \(p_K(s)\) denote the thermodynamic limit of \(|\Lambda|^{-1}\log Z_\Lambda\), and put \(F_K(s)=p_K(s)-p_K(0)\). Standard rectangular boxes tending to infinity give the same limit with free, fixed or periodic boundary, by the surface bond estimate and tiling. Indeed cutting bonds of total absolute strength \(b\) changes \(\log Z\) by at most \(b\). For fixed \(h\), let \(F_{h,K}(s)\) be the increment for \(h\) layers with open top and bottom, with horizontal area tending to infinity and the logarithm divided by \(h\) times that area. At \(s=0\) the pressure in either geometry is the single-plane pressure. Flipping alternate layers in a box of even periodic height gives \(F_K(-s)=F_K(s)\). For open stacks every height permits this change of variables.

**Theorem 1.** Fix \(0<K_x,K_y<\infty\) with \(\sinh(2K_x)\sinh(2K_y)=1\). Let \(K_{\rm sq}=\frac12\log(1+\sqrt2)\) and \(A_{\rm iso}=A(K_{\rm sq},K_{\rm sq})\). Then
\[
 F_K(s)=A(K)|s|^{8/7}+o_K(|s|^{8/7}),\qquad
 \left(\frac{A(K)}{A_{\rm iso}}\right)^7
       =\frac{\sinh(2K_x)+\sinh(2K_y)}{2},
 \qquad 0.747017<A_{\rm iso}<2.580.                                      \tag{1}
\]
Every open stack of fixed height \(h\ge2\) has a positive amplitude \(A_h(K)\) with the same anisotropy ratio. With \(\kappa_h=h/(h-1)\),
\[
 \kappa_h A_h(K)\le A(K)\le\kappa_h^{8/7}A_h(K).
                                                                         \tag{2}
\]
In particular \(A_h(K)\to A(K)\). For \(s\downarrow0\), either one-sided derivative at \(s>0\) satisfies \(p'_{K,\pm}(s)\sim(8/7)A(K)s^{1/7}\).

**Theorem 2.** For every fixed finite \(K_x,K_y\ge0\), let \(m(K)\) be the zero-field spontaneous magnetization of one plane in its plus state. Then
\[
 p'_{K,+}(0)=m(K)^2,\qquad p'_{K,-}(0)=-m(K)^2.
                                                                         \tag{3}
\]
For \(\eta=\sinh(2K_x)\sinh(2K_y)>1\), the positive slope is \((1-\eta^{-2})^{1/4}\). It vanishes for \(\eta\le1\). The evaluation uses the rectangular-lattice magnetization formula. [C. H. Chang (1952)](https://journals.aps.org/pr/abstract/10.1103/PhysRev.88.1422)

The exponent in (1) concerns a specific direction in coupling space. At the decoupled critical point each spin has planar scaling dimension \(1/8\). A product from two independent planes has dimension \(1/4\), giving a coupling dimension \(7/4\) and the candidate pressure exponent \(2/(7/4)\). Dimension counting does not provide a lattice amplitude. The proof below constructs it in the thermodynamic pressure and keeps its absolute lattice normalization. The thermal displacement of the three-dimensional critical surface and the critical exponents of the isotropic cubic lattice are separate questions.

Harbus, Hankey, Stanley and Chang studied this stack in 1973. Their homogeneity hypothesis for the singular Gibbs potential assigns scaling power \(7/8\) to the ratio of interplane to in-plane coupling. At the decoupled planar critical temperature and zero fields, it predicts the \(8/7\) in (1). Theorem 1 obtains the corresponding limit for the lattice pressure, its dependence on the critical rectangular layer, and absolute bounds in square-lattice units. [Harbus et al., p. 2277, equations (8)–(11)](https://doi.org/10.1103/PhysRevB.8.2273)

Liu and Stanley had also identified the squared magnetization in (3) for square planes. They write \(R=J_z/J\) and \(G_1=\partial G/\partial R\), with dimensional Gibbs potential \(G\) and \(N\) sites. Their (2.14) reads \(G_1(0)=-NJ\langle\sigma\rangle_d^2\). Since \(s=\beta JR\) and \(p=-\beta G/N\), its coefficient in the present pressure units is \(\langle\sigma\rangle_d^2\). Their model allows a uniform field. After (2.9b) they explicitly assume commutation of the thermodynamic and \(R\to0\) limits in the factorization (2.6). At zero field, Section 2 proves both one-sided limits directly for fixed rectangular planes. [Liu and Stanley, pp. 2281–2282, equations (2.5)–(2.6), (2.9b), (2.12)–(2.14)](http://polymer.bu.edu/hes/articles/ls73b.pdf#page=4)

LeClair, Ludwig and Mussardo studied coupled continuum conformal theories, including two magnetically coupled Ising layers. Junnila, Saksman and Webb identified the scaling field of the product of two critical Ising spins and its magnetic perturbation in bounded domains. In a stack, adjacent interface observables share a spin plane. The thickness comparison in Section 3 accounts for this dependence. [LeClair, Ludwig and Mussardo (1998)](https://arxiv.org/abs/hep-th/9707159) · [Junnila, Saksman and Webb (2020), Theorem 1.6](https://arxiv.org/abs/1806.02118)

## 2. One-sided derivatives on the decoupling plane

Write \(m_R\) for the centre magnetization of \(B_R=[-R,R]^2\cap\mathbb Z^2\) with exterior nearest neighbours fixed to \(+\). Domain comparison for the plus state gives \(m_R\downarrow m(K)\). In any finite plus domain, the magnetization at any site is at least \(m(K)\). Both assertions follow by conditioning in a larger domain and using monotonicity in the boundary spins.

For the lower bound use horizontal plus boundary and even vertical period. At \(s=0\) the layers are independent and every vertical bond has expectation at least \(m(K)^2\). The finite-volume pressure lies above its tangent. For the upper bound use a torus of horizontal sides at least \(2R+3\) and vertical period even and at least four. The homogeneous finite-volume derivative is the mean of all vertical bond expectations. For a given bond \(e\), condition on the exterior of a copy of \(B_R\) in each of its two endpoint layers. In this conditional law replace the coupling of all vertical bonds meeting the two copies by \(v\). There are \(3|B_R|\) such bonds. At \(v=0\) the two local laws factorize and each central conditional mean lies in \([-m_R,m_R]\), for every exterior. The derivative in \(v\) of the bond expectation is a sum of \(3|B_R|\) covariances, each of absolute value at most one. At \(v=t\), averaging against the actual exterior marginal at coupling \(t\) gives \(\langle\sigma_e\rangle_t\le m_R^2+3|B_R|t\), with \(\sigma_e\) the product of the two spins. This is a separate conditional estimate for each term in the pressure derivative. Integrating in \(t\) and taking the thermodynamic limit gives
\[
 m(K)^2s\ \le F_K(s)\le m_R^2s+\tfrac32|B_R|s^2\qquad(s\ge0).          \tag{4}
\]
First take \(s\downarrow0\) with \(R\) fixed, then \(R\to\infty\). Evenness completes the proof of (3). The order can matter even for the first derivative. On every even-height torus with periodic boundary, alternating the layer signs makes its pressure an even analytic function of \(s\). Its derivative at zero is exactly zero at every size. For ordered planes the infinite-volume right derivative in (3) is strictly positive. Inequality (4) handles this case by first bounding a pressure increment and taking its thermodynamic limit.

## 3. A comparison which survives the thickness limit

For \(s\ge0\) and \(h\ge2\) we claim
\[
 \kappa_h F_{h,K}(s)\le F_K(s)\le F_{h,K}(\kappa_hs).                  \tag{5}
\]
Use a finite horizontal torus and a periodic stack of height \(H\) divisible by both \(h\) and \(h-1\), with \(H\) large. At zero vertical coupling the reference probability is the product of \(H\) planar laws. Write \(V_j\) for the sum of the vertical spin products in interface \(j\). For any offset \(r\) modulo \(h\), delete the interfaces \(j\equiv r\bmod h\). Each of the \(h\) retained sums omits one offset. The original exponential \(\exp(s\sum_jV_j)\) is the geometric mean of the \(h\) corresponding exponentials with coupling \(\kappa_hs\). Hölder's inequality and factorization across deleted interfaces give the upper bound. For the lower bound partition the interfaces into consecutive segments of \(h-1\) interfaces. Opening a segment in the presence of the earlier segments gives at least its increment with all earlier couplings zero. This follows by interpolating the new bonds and applying the second Griffiths inequality to their expected spin products. With earlier couplings zero the segment contributes precisely the open \(h\)-layer log ratio. Segments may share their endpoint layer. Divide by \(H\) times area and pass to infinite volume. For the right side, \(h\) layers contain \(h-1\) interfaces. For the left side, \(H/(h-1)\) segments account for all \(H\) interfaces. [Kelly and Sherman (1968)](https://doi.org/10.1063/1.1664600)

## 4. Planar scaling in a bounded window

Put \(u=\sinh(2K_x)\), \(\theta_j=2\arctan(\tanh K_j)\) for \(j=x,y\), and
\[
 d_x=2\cos\theta_x=\frac{2}{\sqrt{1+u^2}},\qquad
 d_y=2\cos\theta_y=\frac{2u}{\sqrt{1+u^2}},\qquad
 D=d_xd_y=\frac{4u}{1+u^2}.
\]
Use the planar rectangular lattice with steps \(d_x\delta,d_y\delta\). The rhombus side in its isoradial embedding is \(\delta\). Its area per spin is \(D\delta^2\). In the convention of Chelkak, Izyurov and Mahfouf take physical spins on white vertices. The half angle at black vertices for direction \(j\) is \(\pi/2-\theta_j\), so its critical low-temperature weight is \(\tan((\pi/2-\theta_j)/2)=e^{-2K_j}\). The fixed pair \(K\) gives a strictly positive lower bound on the rhombus angles. [CIM, equations (1.1)–(1.4) and Theorems 1.1, 1.3](https://arxiv.org/pdf/2104.12858#page=3)

Let \(s=D\delta^{7/4}\), \(M_j=\lfloor(d_j\delta)^{-1}\rfloor\), \(N_j=kM_j-1\), and \(B=\{1,\ldots,N_x\}\times\{1,\ldots,N_y\}\). Here \(k\) is a fixed positive integer and \(\delta\) is sufficiently small. Write \(\Omega_k=(0,k)^2\). For \(E\subset B\) set
\[
 V_E=\sum_{v\in E}\sum_{j=1}^{h-1}\sigma_{v,j}\sigma_{v,j+1},\qquad
 M_b(s;E)=\mathbb E_{B,b}^{\otimes h}\exp(sV_E).
\]
Here \(b=f,+,w\) denotes free boundary, exterior neighbours pinned plus, or a single fair exterior sign independently chosen for each layer. The product expectation always uses *decoupled* layers. Wiring the exterior face of the finite black grid gives \(w\) on the physical white sites. Each boundary edge, including both exterior edges of a corner, has its ordinary directional coupling. Spin products of even degree in a wired layer have precisely their plus-boundary means, while odd degrees have mean zero. For \(s\ge0\),
\[
 2^{1-h}M_+(s;E)\le M_w(s;E)\le M_+(s;E).                              \tag{6}
\]
For the first inequality retain the two all-equal choices of exterior signs. For the second, transform the layer signs to plus and expand the vertical factors as \(\cosh(s)(1+\tanh(s)\sigma\sigma')\). Sign changes in individual terms leave their absolute values unchanged. The Griffiths inequalities give nonnegative coefficients under plus boundary.

**Lemma 3.** At fixed \(h,k\), \(\mathbb E_w[\exp(\lambda D\delta^{7/4}V_B)]\) converges locally uniformly in complex \(\lambda\) to a function \(W_{h,k}(\lambda)\) common to all the rectangular critical layers. In particular the plus-boundary two-layer moment at \(2s\) is bounded uniformly in small \(\delta\) for \(k=1\).

*Proof.* Give every ordered insertion \(i\) a point and an interface label in \(\{1,\ldots,h-1\}\). The \(n\)-th moment is a sum over the interface labels and positions, each summand a product of planar correlation functions. In reference coordinates \(x=(i/M_x,j/M_y)\) the grid cells have area \(1/(M_xM_y)\). Put \(\ell_j=d_j\delta M_j\). Each lattice sum with its factor \(D\delta^{7/4}\) is a Riemann sum with prefactor \(\ell_x\ell_y\delta^{-1/4}\). Each insertion belongs to exactly two layers, giving \(\delta^{-1/8}\) per spin. The physical map of reference coordinates is \((X,Y)\mapsto(\ell_xX,\ell_yY)\), tending to the identity. The exterior face approximates the boundary of \(\Omega_k\) to \(O_K((k+1)\delta)\) and the approximants are simply connected. For distinct interior positions the even correlations in each layer converge to the universal continuum functions, with a universal \(C_\sigma\) per spin, by the mass-zero case of CIM Theorem 1.3. Odd moment factors vanish in a wired layer.

Here are the estimates permitting integration and summation. Let \(r_i\) be the distance of an insertion to the other marked positions or the boundary in \(\Omega_k\). Uniformly in the mesh, the plus-boundary central magnetization in an interior box of physical radius \(r\ge c_K\delta\) is at most \(C_K(\delta/r)^{1/8}\). To see this, put a smaller disc inside the box, with the centre site and a second interior site at distance comparable to \(r\) exchanged by a half turn about the disc centre. Use the lattice faces in a slightly shrunken disc centred at their midpoint. The choice can be made half-turn symmetric and its boundary is within \(O_K(\delta)\) of the target circle. Magnetization increases on shrinking the plus domain. The product of the two equal disc magnetizations is at most the wired two-point function by positive association. Scaling the disc to fixed radius, the separated-point two-point theorem gives \(O_K((\delta/r)^{1/4})\). Radii with \(r/\delta\) bounded follow from \(|\sigma|\le1\). [CIM, Corollary 4.14](https://arxiv.org/pdf/2104.12858#page=38)

Within each layer take small disjoint, nonadjacent boxes about the rounded marked sites for which \(r_i>C_K\delta\). Choose their radii as a sufficiently small fixed fraction of \(r_i\). They contain no other marked sites. Condition on their exterior and on the sign of the outer face. Each centre has absolute conditional mean bounded by its plus-boundary magnetization. For \(r_i\le C_K\delta\) use \(|\sigma|\le1\). This includes coincident lattice labels. The absolute normalized product in the Riemann embedding is at most \(C_K^{2n}\prod_{i=1}^n r_i^{-1/4}\). The geometric estimate of Caravenna, Sun and Zygouras is
\[
 \int_{\Omega_k^n}\prod_{i=1}^n r_i^{-1/4}\,d^{2n}x
        \le C_k^n(n!)^{1/4}.
\]
Set the integrand to zero in any unfilled boundary cells. Dominated convergence now applies to every moment. Including all interface labels gives a bound \(C_{h,k,K}^n(n!)^{1/4}\), summable after multiplication by \(|\lambda|^n/n!\). The resulting power series depends on the continuum window, \(h\) and the common \(C_\sigma\). Equation (6) gives the last assertion. [CSZ, Lemma 8.3, equations (8.15)–(8.18)](https://arxiv.org/pdf/1312.3357#page=46)

## 5. Uniform control of the horizontal boundary

**Lemma 4.** With \(s=D\delta^{7/4}\), for \(k\ge12\), \(h\ge2\) and all sufficiently small \(\delta\),
\[
      0\le\log M_+(s;B)-\log M_f(s;B)\le C_K h k .                      \tag{7}
\]
The constant is independent of \(k,h,\delta\) with the planar couplings fixed.

*Proof.* In reference coordinates take as core the sites \(Q\) strictly inside \((4,k-4)^2\). In a free layer the probability of a positive-spin circuit separating \(Q\) from the boundary at a distance of at least one lattice step is at least \(e^{-C_K k}\). Here are the details. The FK representation has cluster weight two and open-bond odds \(e^{2K_j}-1\). The isoradial angle at the face centre is \(\Theta_j=\pi-2\theta_j\), so the canonical critical random-cluster odds at \(q=2\) are
\[
  \sqrt2\frac{\sin((\pi-\Theta_j)/4)}{\sin(\Theta_j/4)}
       = e^{2K_j}-1.
\]
Use four strips of unit reference width along the inside of \([2,k-2]^2\). Along each strip require longitudinal open crossings of overlapping rectangles of size \(2\) by \(1\), and transverse crossings of their unit-square overlaps. The corner overlaps glue the four resulting paths. For sufficiently small \(\delta\), \(\ell_j\in[0.9,1]\). A physical rectangle of length \(5/2\) and width \(1/2\), with its long direction aligned to the desired crossing, extends across the two end lines with room to spare and stays within the transverse sides. Choose the nearest lattice translate of its centre. Strong RSW with aspect ratio five at scale \(\lfloor1/(4\delta)\rfloor\) supplies the crossing inside the rectangle, with its specified outer buffer of size \(3\) by \(1\) still inside the large box. Errors from rounding are \(O_K(\delta)\). Restricting the path between the target end lines gives the required crossing. The statement holds for arbitrary wiring on the larger rectangle, including the wiring induced by conditioning on its exterior. Apply FK positive association to these \(O(k)\) increasing crossing events. The glued path winds once around the core and contains a simple surrounding circuit. Given the FK configuration in a free layer, a deterministically chosen such circuit has positive cluster colour with probability \(1/2\). This proves the claimed lower bound. [Duminil-Copin, Li and Manolescu, Theorem 1.1 and (1.3)](https://arxiv.org/pdf/1711.02338#page=6)

To use this event, first reveal all spins on the inner boundary of \(B\). From every revealed negative spin reveal all of its unseen neighbours in a fixed order, and stop when none remain. The unseen set \(U\) has all exterior neighbours positive. Every successful circuit leaves \(Q\subset U\). Given the reveal history, the Gibbs law on \(U\) has ordinary plus exterior neighbours, since the history depends only on revealed spins. Perform the procedure in all \(h\) independent layers. The probability that all cores remain unseen is at least \(e^{-C_K hk}\). For each such history the spin-product means in \(Q\) are at least their means in the large box with plus boundary. Indeed pin all of \(B\setminus U\) to plus in that large box and apply the second Griffiths inequality. Conditioning gives the same law on \(U\). Multiplication over layers and the nonnegative vertical-bond expansion give a conditional \(Q\)-moment at least \(M_+(s;Q)\). Integrating over the success histories yields
\[
 M_f(s;B)\ \ge M_f(s;Q)\ \ge e^{-C_K hk}M_+(s;Q).
\]
The first inequality follows by increasing the omitted ferromagnetic vertical couplings. The circuit estimates supplied the probability of the history event. No conditioning on a chosen open circuit in the coupled stack is involved.

It remains to pay for the vertical tilt on \(B\setminus Q\). Leave the core tilt at \(s\), interpolate the surrounding vertical couplings from \(0\) to \(s\), and place a field \(H\ge0\) on all sites of the surrounding region for which either horizontal index is a multiple of its \(M_j\). The derivative of \(\log Z\) in the interpolated coupling is increasing in \(H\), by the second Griffiths inequality. Thus the cost is at most the integrated derivative after sending \(H\to\infty\). The pinned lines disconnect the core, whose contributions cancel at the endpoints. The remaining \(k^2-(k-8)^2\) cells each have the \(k=1\) plus geometry. There are \(O(k(M_x+M_y))\) pinned sites per layer, at a total cost \(O_K(hk\delta^{3/4})\). In each cell, splitting the interfaces into odd and even matchings and applying Cauchy–Schwarz bounds its moment by \(M_{+,\mathrm{cell},2}(2s)^{(h-1)/2}\). Lemma 3 bounds the logarithm of the latter two-layer factor uniformly. This gives a total \(O_K(hk)\) cost. Finally \(M_f\le M_+\) follows by adding nonnegative boundary fields in the vertical-bond expansion. This proves (7).

## 6. The thermodynamic amplitude

Delete the horizontal bonds between \(N_x\) by \(N_y\) boxes for a lower bound. For an upper bound pin the horizontal grid lines with periods \(N_x+1,N_y+1\) to plus. Both comparisons follow from Griffiths monotonicity of the pressure derivative while opening the vertical bonds from zero to \(s\). For fixed \(s,k,h\), take horizontal tori with sides divisible by the corresponding periods and pass to infinite area. One obtains
\[
 \frac{\log M_f(s;B)}{hN_xN_y}\ \le F_{h,K}(s)\le
 \frac{\log M_+(s;B)+(h-1)s(N_x+N_y+1)}
              {h(N_x+1)(N_y+1)}.                                        \tag{8}
\]
As \(s\downarrow0\), \(N_xN_yD\delta^2\to k^2\), and \(D\delta^2=D^{-1/7}s^{8/7}\). The line term in (8), divided by \(D\delta^2\), is \(O_K(\delta^{3/4}/k)\). Set \(b_{h,k}=(hk^2)^{-1}\log W_{h,k}(1)\). Equations (6)–(8) give
\[
 b_{h,k}-C_K/k
 \le \liminf_{s\downarrow0}D^{1/7}F_{h,K}(s)/s^{8/7}
 \le \limsup_{s\downarrow0}D^{1/7}F_{h,K}(s)/s^{8/7}
 \le b_{h,k}+\log(2)/k^2 .                                               \tag{9}
\]
Any one \(k\) bounds the limsup. Letting \(k\to\infty\) first closes the limsup–liminf gap and then shows \(D^{1/7}A_h(K)=\lim_{k\to\infty}b_{h,k}\). The right side is common to all fixed critical \(K\). The square case has \(D=2\), giving the anisotropy factor \((2/D)^{1/7}\).

To see strict positivity, take square critical planes, \(h=2\) and a unit window. Inside it fix a disc \(U\) and two disjoint closed discs \(E,H\) of positive area strictly inside \(U\). Use a free discrete approximation \(U_\delta\) contained in the window. Write \(G^f_{U_\delta}(v,w)\) for its two-point function and \(V=\sum_v\sigma_{v,1}\sigma_{v,2}\) for the overlap in the window. Flipping one free layer gives \(M_f=\mathbb E\cosh(sV)\). Independence and adding planar bonds therefore give
\[
 M_f\ \ge\ 1+\tfrac12s^2\!\!\sum_{v\in E_\delta,\,w\in H_\delta}
                         G^f_{U_\delta}(v,w)^2 .
\]
Here \(E_\delta,H_\delta\) denote the lattice sites in the two discs. For \(s=D\delta^{7/4}\), the prefactor per two grid cells is \(s^2/[2(D\delta^2)^2]=\delta^{-1/2}/2\). The free two-point theorem gives a strictly positive \(\delta^{-1/4}\)-scaled limit at separated interior points. Fatou's lemma gives a strictly positive lower bound on the limit inferior of the displayed second term. In particular \(M_f\ge 1+c\) for some \(c>0\) and all small \(\delta\). The free tiling in (8) implies \(A_2(K_{\rm sq})\ge \tfrac12D^{-1/7}\log(1+c)>0\). [CHI, pp. 4–5, equations (1.2)–(1.3) and Theorem 1.1](https://arxiv.org/pdf/1202.2838#page=5)

Equation (5) with \(h=2\) bounds the bulk limsup by \(2^{8/7}A_2(K)<\infty\). Its lower bound at arbitrary \(h\) then bounds \(A_h(K)\) uniformly in \(h\). The bulk liminf and limsup lie between \(\kappa_h A_h(K)\) and \(\kappa_h^{8/7}A_h(K)\) for each \(h\). Their difference tends to zero, proving (2) and \(A(K)=\lim_h A_h(K)\). The common anisotropy factor gives \(A_2(K)>0\) for each fixed critical \(K\). Retaining one interface yields \(hF_{h,K}(s)\ge2F_{2,K}(s)\), so \(A_h(K)>0\) for every \(h\ge2\) and (2) gives \(A(K)>0\). Finally \(2/D=(u+u^{-1})/2\). For derivatives use the secants between \((1-\epsilon)s,s,(1+\epsilon)s\) on either side of a subgradient of the convex pressure. Taking \(s\downarrow0\) and then \(\epsilon\downarrow0\) gives the derivative asymptotic in Theorem 1.

**Remark (finite continuum windows).** Let \(B=D^{1/7}A(K)\) and \(B_h=D^{1/7}A_h(K)\). For integers \(h\ge2,\ k\ge12\),
\[
 \left|\frac{\log W_{h,k}(1)}{hk^2}-B\right|
       \le C'_K\left(\frac1k+\frac1{h-1}\right).                         \tag{9a}
\]
Indeed, (9) bounds \(|b_{h,k}-B_h|\) by \(C_K/k+\log(2)/k^2\). By (5), \(B_h\le B\le2^{8/7}B_2\) and \(0\le B-B_h\le(\kappa_h^{8/7}-1)B_h\). The mean value theorem gives \(\kappa_h^{8/7}-1\le(8/7)2^{1/7}/(h-1)\). The mesh limit defining \(W_{h,k}\) is taken at fixed \(h,k\), after which the height and side length of these continuum windows may then grow together. For square planes \(D=2\) and the axis spacing is \(a=\sqrt2\,\delta\). On the same lattice the tilt \(a^{7/4}\) used below is \(2^{-1/8}\) times \(2\delta^{7/4}\). Raising this ratio to the \(8/7\) power gives the factor \(2^{-1/7}\) converting \(B\) to \(A_{\rm iso}\).

**Corollary (simultaneous limit for finite lattice stacks).** Fix positive finite planar couplings \(K=(K_x,K_y)\) on the rectangular critical curve. Set \(\nu=8/7\), \(s=D\delta^{7/4}>0\), and take \(h\) layers with open ends and horizontal sides \(N_j=k\lfloor(d_j\delta)^{-1}\rfloor-1\), \(j=x,y\), as in Section 4. Use free or plus horizontal boundary, or choose an independent fair exterior sign in each reference layer as in (6). For any sequences \(\delta\downarrow0\), \(h\to\infty\), and \(k\to\infty\), the normalized log moment \(\log M_b(s;B)/(hN_xN_y s^\nu)\) converges to \(A(K)\). Here \(k\) measures side length in units of the crossover length, which is proportional to \(s^{-4/7}\) in lattice spacings at fixed \(K\).

More precisely, write \(\epsilon_K(s)=\sup_{s/2\le t\le s}|F_K(t)/t^\nu-A(K)|\). For all integers \(h\ge2,\ k\ge12\) and \(0<\delta<\delta_0(K)\),
\[
 \left|\frac{\log M_b(s;B)}{hN_xN_y s^\nu}-A(K)\right|
 \le \epsilon_K(s)+\frac{\nu A(K)}h+
 C_K\left(\frac1k+\frac{\delta^{3/4}}k+\frac1{k^2}\right).                 \tag{9b}
\]
Theorem 1 gives \(\epsilon_K(s)\to0\) without an explicit rate.

*Proof.* Put \(v=N_xN_y,\ u=(N_x+1)(N_y+1)\) and \(g_b=(hv)^{-1}\log M_b(s;B)\). Equations (6)–(8) give \(g_f\le F_{h,K}(s)\le g_++s(u-v)/u\), \(0\le g_+-g_f\le C_K k/v\), and \(0\le g_+-g_w\le(\log2)/v\). Here \(g_+\ge0\) by Jensen's inequality. Since \(v\ge c_K k^2\delta^{-2}\) and \((u-v)/u\le C_K\delta/k\), division by \(s^\nu=D^\nu\delta^2\) gives the three terms in parentheses in (9b). The mesh threshold in (7) is uniform because the rectangles used for the circuit and the bounded two-layer cell moment each have fixed local size. Finally (5) gives \(F_K(s/\kappa_h)\le F_{h,K}(s)\le F_K(s)/\kappa_h\). Apply the definition of \(\epsilon_K\) at both arguments and use \(\kappa_h^{-\nu}=(1-1/h)^\nu\ge1-\nu/h\). [Finite-window verification, 22 November 2026](STAGE28_PUBLICATION_AUDIT.md)

## 7. Absolute bounds on the square-lattice amplitude

In this section let \(a\) be the physical *axis* spacing of the square lattice, set \(s=a^{7/4}\), and use a single two-layer interface. The rhombus side is \(a/\sqrt2\). The full-plane spin two-point normalization in axis units is
\[
 q=\lim_{n\to\infty}n^{1/4}\langle\sigma_0\sigma_{ne_x}\rangle
 =2^{-1/8}C_\sigma^2=2^{5/24}e^{3\zeta'(-1)} .
\]
Each scaled spin thus contributes \(\sqrt q\) times the continuum spin normalized to two-point function \(|x-y|^{-1/4}\). [CIM, Theorems 1.1 and 4.13](https://arxiv.org/pdf/2104.12858#page=36)

Let \(Q_L=(0,L)^2\), and let \(\Xi_L\) be the limiting exponential moment for the product of two independent full-plane spins integrated over \(Q_L\). For precision take the tilt supported in \(Q_L\), first send the mesh to zero in a larger containing plus disc, then send its radius to infinity. The finite positive vertical expansion places this moment between the free and plus moments of the smaller box. The moment bound in Lemma 3 on the smaller plus box supplies a summable dominating function at each fixed \(L\), including as the disc grows. For positive terms this bound also follows by pinning the exterior of \(Q_L\). The planar multi-point formulas in the disc give the limit coefficientwise. The boundary estimate (7) holds in axis units at this normalization, by the same proof with \(M_x=M_y=\lfloor 1/a\rfloor\) and unit-block moment at any fixed parameter bounded by Lemma 3 (and (6)). Changing a fixed macroscopic side length by \(O(a)\) has no effect on the finite-window moment limit, by its integrable majorant. The tiling bounds (8) and the \(O(L)\) boundary log difference then give
\[
                         2A_2=\lim_{L\to\infty}L^{-2}\log\Xi_L.         \tag{10}
\]
In detail, fix an integer \(L\ge12\). Let \(M_{R,a}\) be the two-layer plus-disc moment with tilt restricted to \(Q_L\) in a containing disc of radius \(R\). In the mesh approximation \(M_f\le M_{R,a}\le M_+\) by monotonicity under bond addition and positive boundary fields. Equation (8) places \(2F_{2,K_{\rm sq}}(a^{7/4})/a^2\) between \(L^{-2}\log M_f\) and \(L^{-2}\log M_+\) up to errors tending to zero with \(a\). Indeed \(a^2N^2\to L^2\), the fixed-window moments are bounded by Lemma 3 and the pinned-line term divided by \(a^2\) vanishes. By (7) the two bounds differ by at most \(C/L\), uniformly in the mesh. Sending the mesh to zero and then \(R\) to infinity gives \(\big|L^{-2}\log\Xi_L-2A_2\big|\le C/L\). Every real \(L\to\infty\) is squeezed between neighbouring integers by monotonicity of the moment when the tilt is added on more sites. The factor \(2\) converts pressure per spin to pressure per planar site for the one interface.

The square of the limiting plus-boundary \(m\)-point function in an expanding disc has the following full-plane form. Apply the half-plane spin formula to \(\varphi_R(z)=iR(R+z)/(R-z)\) after centring the disc of radius \(R\) at zero. Factors involving the heights and conformal derivatives contribute \(R^{-m/4}(1+o(1))\) to the square, and the modulus of each difference-to-reflected-difference ratio is \((|x_i-x_j|/R)(1+o(1))\). With signs \(\epsilon_i=\pm1\) the net power of \(R\) is \(-(\sum_i\epsilon_i)^2/4\). Only neutral assignments survive, so odd moments vanish. For \(m=2n\), the square including lattice normalization equals
\[
 q^{2n}2^{-n}\sum_{\sum_i\epsilon_i=0}
                 \prod_{i<j}|x_i-x_j|^{\epsilon_i\epsilon_j/2}.          \tag{11}
\]
At \(n=1\) this gives \(q^2|x-y|^{-1/2}\). Equation (11) also follows immediately by squaring the published full-plane spin formula. [Chelkak, Hongler and Izyurov, pp. 5–6, equations (1.4)–(1.6) and Theorem 1.2](https://arxiv.org/pdf/1202.2838#page=6)

For the unit square \(Q\) define \(Z_0=1\) and
\[
 Z_n=\int_{Q^{2n}}\!
 \frac{\prod_{i<j}|x_i-x_j|^{1/2}|y_i-y_j|^{1/2}}
      {\prod_{i,j}|x_i-y_j|^{1/2}}\,\prod_i d^2x_i\,d^2y_i .
\]
Integrability follows from the positive finite sum in (11) and the moment domination in Lemma 3. Scaling the square and counting assignments yield
\[
 \Xi_L=\sum_{n\ge0}
      \frac{(q^2/2)^n L^{7n/2}}{(n!)^2} Z_n .                            \tag{12}
\]

Equation (12) is the neutral grand partition series of a two-dimensional two-component logarithmic plasma, with coupling \(1/2\) and fugacity \(q/\sqrt2\) for each charge. Šamaj and Travěnec obtained continuum thermodynamic formulas by mapping this plasma to sine-Gordon theory. In a stack of three or more planes neighbouring interfaces share a spin field. Equations (2) and (10) specify the comparison with the one-interface pressure used here. [Šamaj and Travěnec (2000)](https://arxiv.org/abs/cond-mat/0004021)

### 7.1. A lower bound from neutral pairs

Tile \(Q_{kL}\) by \(k^2\) squares and restrict (12) to configurations neutral in each square. At fixed occupation numbers, distributing the labels cancels the large factorials against the appropriate multinomial factors. Independently exchange the signs of all charges in each square with probability one half. Internal weights and integration domains are invariant. The logarithm of the cross-square interaction is a sum of terms proportional to products of two independent fair signs and therefore has zero mean. Jensen's inequality gives \(\Xi_{kL}\ge\Xi_L^{k^2}\), whence \(2A_2\ge L^{-2}\log\Xi_L\) for every \(L>0\). Similarly pair the positive and negative charges by their labels in \(Z_n\) and flip these pairs independently. This gives \(Z_n\ge I^n\), with
\[
 I=\int_{Q^2}|x-y|^{-1/2}\,d^2x\,d^2y
   =32\int_0^1(1/15-t/35)(1+t^2)^{-1/4}\,dt .
\]
For the last identity use the triangular densities of the two coordinate differences and the substitution \(v=ut\) on \(0\le v\le u\le1\). 

Four charges improve this bound. Group the \(n\) labelled pairs into groups of two, allowing one unpaired dipole. Flipping all charges in each group independently leaves its internal weights invariant and averages the cross-group log interaction to zero. Jensen's inequality gives \(Z_n\ge Z_2^{\lfloor n/2\rfloor}I^{n\bmod2}\). In \(Q^4\) write
\[
 W=|x_1-y_1|^{-1/2}|x_2-y_2|^{-1/2},\qquad
 X=\tfrac12\log\frac{|x_1-x_2||y_1-y_2|}{|x_1-y_2||y_1-x_2|}.
\]
Exchanging \(x_2,y_2\) gives \(Z_2-I^2=\int W(\cosh X-1)\). We certify
\[
                         Z_2-I^2\ge 17415/10^6 .                         \tag{12a}
\]

Divide each axis of \(Q\) into \(N=10\) intervals. For two cells \(i,j\) whose indices differ by \(d_1,d_2\) in absolute value, put \(b_{ij}=\sum_\nu(d_\nu-1)_+^2\), \(B_{ij}=\sum_\nu(d_\nu+1)^2\). These bound \(N^2|x-y|^2\) for every \(x\in i,y\in j\). Index the cells of \(x_1,y_1,x_2,y_2\) by \(i,j,k,l\). The test \(b_{ik}b_{jl}\ge t^4B_{il}B_{jk}\) certifies \(e^X\ge t\). Weight each passing quadruple by \(N/(B_{ij}B_{kl})^{1/4}\), rounded down to a multiple of \(10^{-4}\). This bounds \(W\) from below. Sum over \(t=9/8,10/8,\ldots,32/8,9/2,5,6,8\), multiplying each weighted count by \(v(t)-v(t_{\rm prev})\), where \(v(t)=(t+t^{-1})/2-1\) and the initial \(t_{\rm prev}=1\). Multiplication by \(2N^{-8}\) accounts for the equally weighted disjoint event \(e^{-X}\ge t\) and the cell volume. The resulting rational lower sum exceeds \(0.017415\). [Four-charge lower sum and independent small-grid check](STAGE23_NEUTRAL_FOUR.py)

Set \(g=1+(17415/10^6)/(1.58447)^2\). The upper bound on \(I\) in Section 7.3 gives \(g\le Z_2/I^2\). Choose \(q^2 I L^{7/2}/2=52\) and keep the first 20 positive terms. Equations (2), (10) and (12) imply
\[
 A_{\rm iso}\ge 2A_2\ge
       (q^2I/104)^{4/7}\log\left(\sum_{j=0}^{19}\frac{52^j\,g^{\lfloor j/2\rfloor}}{(j!)^2}\right).
                                                                         \tag{13}
\]

### 7.2. An upper bound from the plus-boundary second moment

Let \(G(x,y)\) be the axis-normalized plus-boundary planar two-point function on \(Q\). The corresponding one-point value at the centre of a plus disc of radius \(b\) is \(2^{1/4}\sqrt q\, b^{-1/8}\), by the explicitly normalized planar one-point formula. Let \(d_x=\operatorname{dist}(x,\partial Q)\), \(r=|x-y|/2\). Around \(x,y\) choose two discs of radii \((1-\epsilon)\min(d_x,r),(1-\epsilon)\min(d_y,r)\). The interiors are conditionally independent given their exterior in fine lattice approximations. Bound each absolute centre magnetization by the plus value and first send \(a\to0\), then \(\epsilon\downarrow0\). This gives
\[
 G(x,y)^2\le 2q^2\min(d_x,r)^{-1/4}\min(d_y,r)^{-1/4}.
\]
After the arithmetic–geometric mean inequality and exchanging \(x,y\), integrating the right side reduces to \(2q^2\int_{Q^2}\max(d_x^{-1/2},\sqrt2|x-y|^{-1/2})\,d^2x\,d^2y\). Extending the positive difference to the full disc of radius \(2d_x\) gives \((4\pi/3)d_x^{3/2}\). The half-plane beyond a nearest side of \(Q\) lies outside the actual domain of integration. In normal and tangential coordinates scaled by \(d_x\), subtracting the contribution of that half-plane saves \(C_{\rm cap}d_x^{3/2}\), where
\[
 C_{\rm cap}=2\int_1^2\int_0^2
        \bigl(\sqrt2(u^2+v^2)^{-1/4}-1\bigr)_+\,dv\,du .
\]
With \(\int_Q d_x^{-1/2}=8\sqrt2/3\) and \(\int_Q d_x^{3/2}=2\sqrt2/35\), we obtain
\[
 \int_{Q^2}G(x,y)^2\,d^2x\,d^2y\le S_*=
       2q^2\sqrt2\left(\frac83+\frac{8\pi}{105}-\frac{2C_{\rm cap}}{35}\right).       \tag{14}
\]
On \(Q_L\) the integral scales by \(L^{7/2}\). The discrete sums times \(a^{7/2}\) converge to these integrals by the two-insertion domination in Lemma 3. [Planar plus one-point function, equations (1.2)–(1.3)](https://arxiv.org/pdf/1202.2838#page=5)

For completeness let \(S_{\rm lat}=\sum_{x,y}\langle\sigma_x\sigma_y\rangle_+^2\) in the discrete window and \(V=\sum_x\sigma_x\tau_x\). The random-current switching lemma gives a paired upper bound on each even spin moment. In a current with source set \(D\) together with a sourceless current, the component containing any \(i\in D\) contains another source by parity. Take the union bound over this partner \(j\), switch on \(\{i,j\}\), and drop its connectivity event on the switched side. This gives \(\langle\sigma_D\rangle\le\sum_{j\in D\setminus\{i\}}\langle\sigma_i\sigma_j\rangle\langle\sigma_{D\setminus\{i,j\}}\rangle\). Iterate, pairing repeated labels first and using \(\sigma_x^2=1\). Plus-boundary even moments agree with the zero-field graph having a single extra spin coupled to all sites with boundary fields. Applying Cauchy–Schwarz to the square of the pairing sum for the two independent layers yields
\[
 \mathbb E_+ V^{2n}\le [(2n-1)!!]^2 S_{\rm lat}^n.
\]
Indeed, each squared pairing sums to \(S_{\rm lat}^n\). Choose a fixed side \(L>0\), \(N=\lfloor L/a\rfloor\), \(s=a^{7/4}\), and set \(w_a=s\sqrt{S_{\rm lat}}\). For \(w_a<1\), the even terms in \(M_+\) sum to at most \((1-w_a^2)^{-1/2}\). For the odd terms of degree \(2n+1\ge3\), Cauchy–Schwarz bounds their absolute moments by the geometric mean of the adjacent even moments. After division by \((2n+1)!\), their contribution is at most \(\binom{2n}{n}w_a^{2n+1}/4^n\). The linear term is exactly \(s\mathbb E_+V=s\sum_i\langle\sigma_i\rangle_+^2\). Summing gives
\[
 M_+(s;B)\le f(w_a)+s\mathbb E_+V,\qquad
 f(w)=\sqrt{\frac{1+w}{1-w}}-w .                                      \tag{15}
\]
The function \(f\) is increasing on \([0,1)\). [Random-current switching, Aizenman, Duminil-Copin and Sidoravicius, Lemma 2.2](https://arxiv.org/pdf/1311.1937#page=13)

To bound the linear term, use the one-point function \(m_Q(x)=2^{1/4}\sqrt q\,\operatorname{rad}_Q(x)^{-1/8}\) in axis units, where \(\operatorname{rad}\) is the conformal radius. By symmetry it suffices to take \(x=(e,d)\), \(0<d<e<1/2\). The open disc of radius \(e\) centered at \((e,e)\) is contained in \(Q\). Its conformal radius at \(x\) equals \(2d-d^2/e\). Domain monotonicity of the conformal radius (Schwarz's lemma) and integration over the eight triangular sectors give
\[
 \int_Q m_Q(x)^2\,d^2x\le T_*=
 8\sqrt2\,q\int_0^{1/2}\int_0^e (2d-d^2/e)^{-1/4}\,dd\,de
 =\frac{8\sqrt2\,q}7\sum_{j\ge0}
     \frac{(1/4)_j}{j!\,2^j(j+3/4)} .
\]
Here \((1/4)_j\) is the rising factorial. The last identity follows by setting \(d=e u\) and expanding \((1-u/2)^{-1/4}\). The plus one-point limit on a fixed square follows from the planar multipoint theorem at one insertion. Its square is dominated in the lattice sum by the integrable boundary-distance power in Lemma 3. Dilation to \(Q_L\) multiplies the integral by \(L^{7/4}\), hence \(\limsup_{a\downarrow0}s\mathbb E_+V\le L^{7/4}T_*\). [Chelkak, Hongler and Izyurov, equations (1.4)–(1.5) and Theorem 1.2](https://arxiv.org/pdf/1202.2838#page=5)

Put \(\ell=L^{7/4}=4/25\) and \(w=\ell\sqrt{S_*}<1\). Equation (14) gives \(\limsup w_a\le w\). The horizontal grid-line term in (8) vanishes after division by \(a^2\) at this fixed \(L\), so \(2A_2\le L^{-2}\log[f(w)+\ell T_*]\). The upper slab comparison (2) yields
\[
 A_{\rm iso}\le 2^{1/7}\ell^{-8/7}\log[f(w)+\ell T_*].                \tag{15a}
\]

### 7.3. Rounding the endpoints

For \(I\), the alternating binomial expansion of \((1+t^2)^{-1/4}\) through degrees 63 and 64 in \(t^2\) bounds the integrand from below and above after multiplying by the positive weight. Termwise integration gives \(1.58435<I<1.58447\). For \(q\), Euler–Maclaurin at \(s=-1\) gives
\[
 \zeta'(-1)=-\sum_{j=1}^{m-1}j\log j+
 ((m^2-m)/2+1/12)\log m-m^2/4+1/12+\epsilon_m,\qquad
       0\le\epsilon_m\le(360m^2)^{-1}.
\]
Indeed the derivative of the \(B_4\) term is \(1/(720m^2)\). The differentiated integral remainder has absolute value at most the same amount, by \(|B_4(\{x\})|\le1/30\) and \((s(s+1)(s+2)(s+3))'|_{s=-1}=-2\). Take \(m=32\). Range-reduce each positive logarithm by powers of two and use \(2\sum_{j=0}^{23}v^{2j+1}/(2j+1)\) for \(\log x\), \(v=(x-1)/(x+1)\), \(1\le x\le2\). The remainder lies between zero and \(2v^{49}/[49(1-v^2)]\). This gives \(0.70337<q<0.70339\). We use \(\pi<22/7\) and outward rational square roots in (14) and (15a). For \(C_{\rm cap}\), partition its rectangle into squares of side \(1/256\). At each upper right corner \((i/256,j/256)\), round \((4\cdot256^2/(i^2+j^2))^{1/4}\) down to a multiple of \(10^{-6}\), subtract one, take the positive part and sum with the cell area and the factor two. Monotonicity in both coordinates gives \(C_{\rm cap}\ge 4832140629/16384000000\). In the series for \(T_*\), the coefficients \(c_j=(1/4)_j/j!\) decrease. The tail from \(j=24\) is at most \(c_{24}/[2^{23}(24+3/4)]\) before multiplication by \(8\sqrt2\,q/7\), giving \(T_*<1.620\). With the upper logarithm evaluated by the same positive series and tail, the seventh power of (15a) is strictly below \(2.580^7\). The lower endpoint follows from (13). [Planar normalization arithmetic](../../critical_slab_pressure_20261118/verify_amplitude_bounds.py) · [Circular-segment sum and endpoint comparisons](STAGE20_REFEREE_AUDIT.md) · [Four-charge endpoint arithmetic](STAGE23_NEUTRAL_FOUR.py) · [Odd-moment upper endpoint](STAGE30_ODD_MOMENT_BOUND.py)

## 8. Parameter checks and remaining questions

Exchanging the two axes sends \(u\) to \(1/u\) and preserves (1). At \(u=1\) the factor is one. For \(e^{2K_x}=3,e^{2K_y}=2\) it gives \(A(K)^7/A_{\rm iso}^7=25/24\). At \(s=0\) the underlying planes factorize exactly. With \(K_x=K_y=0\), independent vertical chains give \(F(s)=\log\cosh s\) and slope zero, as in Theorem 2. In the separate general-derivative check with both fixed planar couplings sent to infinity, the slope in (3) tends to one, the number of vertical bonds per site. This parameter check is not a limit along the rectangular critical curve. The thermodynamic pressure is independent of the auxiliary boundary conditions used in the proof. Uniformity when a planar coupling approaches zero or infinity on the critical curve would require estimates with unbounded aspect ratio. Computing the absolute amplitude to high precision and controlling thermal displacements of the critical surface remain open within this treatment.

## References

- M. Aizenman, H. Duminil-Copin and V. Sidoravicius. *Random currents and continuity of Ising model's spontaneous magnetization*. Communications in Mathematical Physics **334** (2015). [Article](https://doi.org/10.1007/s00220-014-2093-y)
- F. Caravenna, R. Sun and N. Zygouras. *Polynomial chaos and scaling limits of disordered systems*. Journal of the European Mathematical Society **19** (2017). [Article](https://doi.org/10.4171/JEMS/660)
- C. H. Chang. *The spontaneous magnetization of a two-dimensional rectangular Ising model*. Physical Review **88** (1952). [Article](https://doi.org/10.1103/PhysRev.88.1422)
- D. Chelkak, C. Hongler and K. Izyurov. *Conformal invariance of spin correlations in the planar Ising model*. Annals of Mathematics **181** (2015). [Article](https://doi.org/10.4007/annals.2015.181.3.5)
- D. Chelkak, K. Izyurov and R. Mahfouf. *Universality of spin correlations in the Ising model on isoradial graphs*. Annals of Probability **51** (2023). [Article](https://doi.org/10.1214/22-AOP1595)
- H. Duminil-Copin, J.-H. Li and I. Manolescu. *Universality for the random-cluster model on isoradial graphs*. Electronic Journal of Probability **23** (2018). [Article](https://doi.org/10.1214/18-EJP223)
- F. Harbus, A. Hankey, H. E. Stanley and T. S. Chang. *System exhibiting a critical point of order four. Ising planes with variable interplanar interactions*. Physical Review B **8** (1973). [Article](https://doi.org/10.1103/PhysRevB.8.2273)
- J. Junnila, E. Saksman and C. Webb. *Imaginary multiplicative chaos. Moments, regularity and connections to the Ising model*. Annals of Applied Probability **30** (2020). [Article](https://doi.org/10.1214/19-AAP1553)
- D. G. Kelly and S. Sherman. *General Griffiths' inequalities on correlations in Ising ferromagnets*. Journal of Mathematical Physics **9** (1968). [Article](https://doi.org/10.1063/1.1664600)
- A. LeClair, A. Ludwig and G. Mussardo. *Integrability of coupled conformal field theories*. Nuclear Physics B **512** (1998). [Article](https://arxiv.org/abs/hep-th/9707159)
- L. L. Liu and H. E. Stanley. *Quasi-one-dimensional and quasi-two-dimensional magnetic systems. Determination of crossover temperature and scaling with anisotropy parameters*. Physical Review B **8** (1973). [Article](https://doi.org/10.1103/PhysRevB.8.2279)
- L. Šamaj and I. Travěnec. *Thermodynamic properties of the two-dimensional two-component plasma* (2000). [Article](https://arxiv.org/abs/cond-mat/0004021)
